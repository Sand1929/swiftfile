@field_rule(target="ma.source_documents.2025_schedule_d_is.page_1.field_1", type="text", mode="copied")
def schedule_d_is_taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="First name")
    if val is None:
        return no_value(evidence=[embedded("FIRST NAME")])
    return value(val, evidence=[embedded("FIRST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_d_is.page_1.field_2", type="text", mode="copied")
def schedule_d_is_taxpayer_middle_initial(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="Middle initial")
    if val is None:
        return no_value(evidence=[embedded("M.I.")])
    return value(val, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_schedule_d_is.page_1.field_3", type="text", mode="copied")
def schedule_d_is_taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Last name")
    if val is None:
        return no_value(evidence=[embedded("LAST NAME")])
    return value(val, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_d_is.page_1.field_4", type="text", mode="copied")
def schedule_d_is_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    if val is None:
        return no_value(evidence=[embedded("SOCIAL SECURITY NUMBER")])
    return value(val, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_5",
    type="boolean",
    mode="user_entry",
)
def long_term_gain_loss_us_lines_8a_8b_is_loss(context):
    val = fact(
        context,
        "long_term_gain_loss_us_lines_8a_8b_is_loss",
        type="boolean",
        label="U.S. Schedule D, lines 8a and 8b loss indicator",
    )
    if val is None:
        return no_value(evidence=[embedded("If showing a loss, mark an X in box at left")])
    return value(val, evidence=[embedded("If showing a loss, mark an X in box at left")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_6",
    type="money",
    mode="user_entry",
)
def long_term_gain_loss_us_lines_8a_8b(context):
    val = fact(
        context,
        "long_term_gain_loss_us_lines_8a_8b",
        type="money",
        label="Amounts included in U.S. Schedule D, lines 8a and 8b, column h",
    )
    if val is None:
        return no_value(
            evidence=[embedded("1 Enter amounts included in U.S. Sch. D, lines 8a and 8b, col. h")]
        )
    return value(
        val,
        evidence=[embedded("1 Enter amounts included in U.S. Sch. D, lines 8a and 8b, col. h")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_7",
    type="boolean",
    mode="user_entry",
)
def long_term_gain_loss_us_line_9_is_loss(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_9_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 9 loss indicator",
    )
    if val is None:
        return no_value(evidence=[embedded("If showing a loss, mark an X in box at left")])
    return value(val, evidence=[embedded("If showing a loss, mark an X in box at left")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_8",
    type="money",
    mode="user_entry",
)
def long_term_gain_loss_us_line_9(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_9",
        type="money",
        label="Amounts included in U.S. Schedule D, line 9, column h",
    )
    if val is None:
        return no_value(
            evidence=[embedded("2 Enter amounts included in U.S. Sch. D, line 9, col. h.")]
        )
    return value(
        val,
        evidence=[embedded("2 Enter amounts included in U.S. Sch. D, line 9, col. h.")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_9",
    type="boolean",
    mode="user_entry",
)
def long_term_gain_loss_us_line_10_is_loss(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_10_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 10 loss indicator",
    )
    if val is None:
        return no_value(evidence=[embedded("If showing a loss, mark an X in box at left")])
    return value(val, evidence=[embedded("If showing a loss, mark an X in box at left")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_10",
    type="money",
    mode="user_entry",
)
def long_term_gain_loss_us_line_10(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_10",
        type="money",
        label="Amounts included in U.S. Schedule D, line 10, column h",
    )
    if val is None:
        return no_value(
            evidence=[embedded("3 Enter amounts included in U.S. Sch. D, line 10, col. h.")]
        )
    return value(
        val,
        evidence=[embedded("3 Enter amounts included in U.S. Sch. D, line 10, col. h.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_11",
    type="boolean",
    mode="user_entry",
)
def long_term_gain_loss_us_line_11_is_loss(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_11_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 11 loss indicator",
    )
    if val is None:
        return no_value(evidence=[embedded("If showing a loss, mark an X in box at left")])
    return value(val, evidence=[embedded("If showing a loss, mark an X in box at left")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_12",
    type="money",
    mode="user_entry",
)
def long_term_gain_loss_us_line_11(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_11",
        type="money",
        label="Amounts included in U.S. Schedule D, line 11, column h",
    )
    if val is None:
        return no_value(
            evidence=[embedded("4 Enter amounts included in U.S. Sch. D, line 11, col. h.")]
        )
    return value(
        val,
        evidence=[embedded("4 Enter amounts included in U.S. Sch. D, line 11, col. h.")],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_13",
    type="boolean",
    mode="user_entry",
)
def long_term_gain_loss_us_line_12_is_loss(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_12_is_loss",
        type="boolean",
        label="U.S. Schedule D, line 12 loss indicator",
    )
    if val is None:
        return no_value(evidence=[embedded("If showing a loss, mark an X in box at left")])
    return value(val, evidence=[embedded("If showing a loss, mark an X in box at left")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_14",
    type="money",
    mode="user_entry",
)
def long_term_gain_loss_us_line_12(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_12",
        type="money",
        label="Amounts included in U.S. Schedule D, line 12, column h",
    )
    if val is None:
        return no_value(
            evidence=[embedded("5 Enter amounts included in U.S. Sch. D, line 12, col. h.")]
        )
    return value(
        val,
        evidence=[embedded("5 Enter amounts included in U.S. Sch. D, line 12, col. h.")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_15",
    type="money",
    mode="user_entry",
)
def long_term_gain_loss_us_line_13_or_1040_line_7(context):
    val = fact(
        context,
        "long_term_gain_loss_us_line_13_or_1040_line_7",
        type="money",
        label="Amounts included in U.S. Schedule D, line 13, column h or Form 1040, line 7",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "6 Enter amounts included in U.S. Sch. D, line 13, col. h. If U.S. Schedule D not filed, enter the amount"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "6 Enter amounts included in U.S. Sch. D, line 13, col. h. If U.S. Schedule D not filed, enter the amount"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def ma_long_term_capital_gains_losses_form_4797_is_loss(context):
    val = fact(
        context,
        "ma_long_term_capital_gains_losses_form_4797_is_loss",
        type="boolean",
        label="Massachusetts long-term capital gains and losses from U.S. Form 4797 loss indicator",
    )
    if val is None:
        return no_value(evidence=[embedded("If showing a loss, mark an X in box at left")])
    return value(val, evidence=[embedded("If showing a loss, mark an X in box at left")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_17",
    type="money",
    mode="user_entry",
)
def ma_long_term_capital_gains_losses_form_4797(context):
    val = fact(
        context,
        "ma_long_term_capital_gains_losses_form_4797",
        type="money",
        label="Massachusetts long-term capital gains and losses from U.S. Form 4797, Part II",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "7 Massachusetts long-term capital gains and losses included in U.S. Form 4797, Part II (not included"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "7 Massachusetts long-term capital gains and losses included in U.S. Form 4797, Part II (not included"
            )
        ],
    )

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_18', type='boolean', mode='calculated', provides='carryover_losses_prior_years_is_loss')
def carryover_losses_prior_years_is_loss(context):
    line_8 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_19', type='money', blank='zero')
    evidence = [embedded('8 Carryover losses from prior years.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0001', 'Note: If showing a loss, be sure to mark over the “X” in the box to the left.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If you have a carryover loss from a prior year, enter in line 8 the total amount\nof carryover losses from your 2024 Schedule D, line 23.')]
    if line_8 > dollars(0):
        return value(boolean(True), evidence=[embedded('8 Carryover losses from prior years.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0001', 'Note: If showing a loss, be sure to mark over the “X” in the box to the left.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If you have a carryover loss from a prior year, enter in line 8 the total amount\nof carryover losses from your 2024 Schedule D, line 23.')])
    return value(boolean(False), evidence=[embedded('8 Carryover losses from prior years.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0001', 'Note: If showing a loss, be sure to mark over the “X” in the box to the left.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If you have a carryover loss from a prior year, enter in line 8 the total amount\nof carryover losses from your 2024 Schedule D, line 23.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_19', type='money', mode='user_entry')
def carryover_losses_prior_years(context):
    val = fact(context, 'carryover_losses_prior_years', type='money', label='Carryover losses from prior years', description='Total amount of carryover losses from your 2024 Schedule D, line 23')
    evidence = [embedded('8 Carryover losses from prior years.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If you have a carryover loss from a prior year, enter in line 8 the total amount\nof carryover losses from your 2024 Schedule D, line 23.')]
    if val is None:
        return no_value(evidence=[embedded('8 Carryover losses from prior years.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If you have a carryover loss from a prior year, enter in line 8 the total amount\nof carryover losses from your 2024 Schedule D, line 23.')])
    return value(val, evidence=[embedded('8 Carryover losses from prior years.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If you have a carryover loss from a prior year, enter in line 8 the total amount\nof carryover losses from your 2024 Schedule D, line 23.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_20', type='boolean', mode='calculated', provides='combine_lines_1_through_8_is_loss')
def combine_lines_1_through_8_is_loss(context):
    line_1_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_5', type='boolean')
    line_1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_6', type='money', blank='zero')
    line_2_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_7', type='boolean')
    line_2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_8', type='money', blank='zero')
    line_3_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_9', type='boolean')
    line_3 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_10', type='money', blank='zero')
    line_4_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_11', type='boolean')
    line_4 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_12', type='money', blank='zero')
    line_5_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_13', type='boolean')
    line_5 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_14', type='money', blank='zero')
    line_6 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_15', type='money', blank='zero')
    line_7_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_16', type='boolean')
    line_7 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_17', type='money', blank='zero')
    line_8_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_18', type='boolean')
    line_8 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_19', type='money', blank='zero')
    signed_1 = dollars(0) - abs(line_1) if line_1_is_loss else line_1
    signed_2 = dollars(0) - abs(line_2) if line_2_is_loss else line_2
    signed_3 = dollars(0) - abs(line_3) if line_3_is_loss else line_3
    signed_4 = dollars(0) - abs(line_4) if line_4_is_loss else line_4
    signed_5 = dollars(0) - abs(line_5) if line_5_is_loss else line_5
    signed_6 = line_6
    signed_7 = dollars(0) - abs(line_7) if line_7_is_loss else line_7
    signed_8 = dollars(0) - abs(line_8) if line_8_is_loss else line_8
    total = signed_1 + signed_2 + signed_3 + signed_4 + signed_5 + signed_6 + signed_7 + signed_8
    evidence = [embedded('9 Combine lines 1 through 8.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0001', 'Note: If showing a loss, be sure to mark over the “X” in the box to the left.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine lines 1 through 8 and enter the result in line 9.')]
    if total < dollars(0):
        return value(boolean(True), evidence=[embedded('9 Combine lines 1 through 8.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0001', 'Note: If showing a loss, be sure to mark over the “X” in the box to the left.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine lines 1 through 8 and enter the result in line 9.')])
    return value(boolean(False), evidence=[embedded('9 Combine lines 1 through 8.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0001', 'Note: If showing a loss, be sure to mark over the “X” in the box to the left.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine lines 1 through 8 and enter the result in line 9.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_21', type='money', mode='calculated', provides='combine_lines_1_through_8')
def combine_lines_1_through_8(context):
    line_1_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_5', type='boolean')
    line_1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_6', type='money', blank='zero')
    line_2_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_7', type='boolean')
    line_2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_8', type='money', blank='zero')
    line_3_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_9', type='boolean')
    line_3 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_10', type='money', blank='zero')
    line_4_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_11', type='boolean')
    line_4 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_12', type='money', blank='zero')
    line_5_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_13', type='boolean')
    line_5 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_14', type='money', blank='zero')
    line_6 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_15', type='money', blank='zero')
    line_7_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_16', type='boolean')
    line_7 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_17', type='money', blank='zero')
    line_8_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_18', type='boolean')
    line_8 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_19', type='money', blank='zero')
    signed_1 = dollars(0) - abs(line_1) if line_1_is_loss else line_1
    signed_2 = dollars(0) - abs(line_2) if line_2_is_loss else line_2
    signed_3 = dollars(0) - abs(line_3) if line_3_is_loss else line_3
    signed_4 = dollars(0) - abs(line_4) if line_4_is_loss else line_4
    signed_5 = dollars(0) - abs(line_5) if line_5_is_loss else line_5
    signed_6 = line_6
    signed_7 = dollars(0) - abs(line_7) if line_7_is_loss else line_7
    signed_8 = dollars(0) - abs(line_8) if line_8_is_loss else line_8
    total = signed_1 + signed_2 + signed_3 + signed_4 + signed_5 + signed_6 + signed_7 + signed_8
    return value(abs(total), evidence=[embedded('9 Combine lines 1 through 8.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine lines 1 through 8 and enter the result in line 9.')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def massachusetts_adjustments_is_loss(context):
    val = fact(
        context,
        "massachusetts_adjustments_is_loss",
        type="boolean",
        label="Massachusetts adjustments loss indicator",
    )
    line_ev = embedded("10 a. Massachusetts adjustments. See instructions.")
    loss_ev = embedded("If showing a loss, mark an X in box at left")
    if val is None:
        return no_value(evidence=[line_ev, loss_ev])
    return value(val, evidence=[line_ev, loss_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_23",
    type="money",
    mode="user_entry",
)
def massachusetts_adjustments(context):
    val = fact(
        context,
        "massachusetts_adjustments",
        type="money",
        label="Massachusetts adjustments",
        description="Differences between gains or losses reportable for Massachusetts tax purposes and U.S. gains or losses reported in lines 1 through 8",
    )
    line_ev = embedded("10 a. Massachusetts adjustments. See instructions.")
    if val is None:
        return no_value(evidence=[line_ev])
    return value(val, evidence=[line_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def part_year_nonresidents_adjustments_is_loss(context):
    form_1_exemptions = semantic_value(context, "return.exemptions.total", type="money")
    form_1_nrpy_exemptions = semantic_value(context, "total_exemptions_amount", type="money")
    line_ev = embedded("b. Part-year/Nonresidents only. See instructions")
    loss_ev = embedded("If showing a loss, mark an X in box at left")
    if form_1_exemptions is not None and form_1_nrpy_exemptions is None:
        return no_value(evidence=[line_ev, loss_ev])
    val = fact(
        context,
        "part_year_nonresidents_adjustments_is_loss",
        type="boolean",
        label="Part-year/Nonresidents adjustments loss indicator",
    )
    if val is None:
        return no_value(evidence=[line_ev, loss_ev])
    return value(val, evidence=[line_ev, loss_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_25",
    type="money",
    mode="user_entry",
)
def part_year_nonresidents_adjustments(context):
    form_1_exemptions = semantic_value(context, "return.exemptions.total", type="money")
    form_1_nrpy_exemptions = semantic_value(context, "total_exemptions_amount", type="money")
    line_ev = embedded("b. Part-year/Nonresidents only. See instructions")
    if form_1_exemptions is not None and form_1_nrpy_exemptions is None:
        return no_value(evidence=[line_ev])
    val = fact(
        context,
        "part_year_nonresidents_adjustments",
        type="money",
        label="Part-year/Nonresidents adjustments",
    )
    if val is None:
        return no_value(evidence=[line_ev])
    return value(val, evidence=[line_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_26",
    type="boolean",
    mode="calculated",
    provides="combine_lines_10a_and_10b_is_loss",
)
def combine_lines_10a_and_10b_is_loss(context):
    line_10a_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_22",
        type="boolean",
    )
    line_10a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10b_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_24",
        type="boolean",
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_25",
        type="money",
        blank="zero",
    )
    signed_10a = dollars(0) - abs(line_10a) if line_10a_is_loss else line_10a
    signed_10b = dollars(0) - abs(line_10b) if line_10b_is_loss else line_10b
    total = signed_10a + signed_10b
    line_ev = embedded("c. Combine lines 10a and 10b. See instructions.")
    loss_ev = embedded("If showing a loss, mark an X in box at left")
    instr_ev = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Enter the amount from line 10a.",
    )
    if total < dollars(0):
        return value(boolean(True), evidence=[line_ev, loss_ev, instr_ev])
    return value(boolean(False), evidence=[line_ev, loss_ev, instr_ev])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_27",
    type="money",
    mode="calculated",
    provides="combine_lines_10a_and_10b",
)
def combine_lines_10a_and_10b(context):
    line_10a_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_22",
        type="boolean",
    )
    line_10a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10b_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_24",
        type="boolean",
    )
    line_10b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_25",
        type="money",
        blank="zero",
    )
    signed_10a = dollars(0) - abs(line_10a) if line_10a_is_loss else line_10a
    signed_10b = dollars(0) - abs(line_10b) if line_10b_is_loss else line_10b
    total = signed_10a + signed_10b
    line_ev = embedded("c. Combine lines 10a and 10b. See instructions.")
    instr_ev = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Enter the amount from line 10a.",
    )
    return value(abs(total), evidence=[line_ev, instr_ev])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_28",
    type="boolean",
    mode="calculated",
    provides="adjusted_capital_gains_and_losses_is_loss",
)
def adjusted_capital_gains_and_losses_is_loss(context):
    l9 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_21",
        type="money",
        blank="zero",
    )
    l9_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_20",
        type="boolean",
    )
    l10c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_27",
        type="money",
        blank="zero",
    )
    l10c_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_26",
        type="boolean",
    )
    v9 = -l9 if l9_loss else l9
    v10c = -l10c if l10c_loss else l10c
    net = v9 - v10c
    form_line = embedded("11 Adjusted capital gains and losses. See instructions.")
    loss_box = embedded("If showing a loss, mark an X in box at left")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Exclude/subtract line 10c from line 9 and enter the result in line 11.",
    )
    if net < 0:
        return value(True, evidence=[form_line, loss_box, instr])
    return value(False, evidence=[form_line, loss_box, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_29",
    type="money",
    mode="calculated",
    provides="adjusted_capital_gains_and_losses",
)
def adjusted_capital_gains_and_losses(context):
    l9 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_21",
        type="money",
        blank="zero",
    )
    l9_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_20",
        type="boolean",
    )
    l10c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_27",
        type="money",
        blank="zero",
    )
    l10c_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_26",
        type="boolean",
    )
    v9 = -l9 if l9_loss else l9
    v10c = -l10c if l10c_loss else l10c
    net = v9 - v10c
    form_line = embedded("11 Adjusted capital gains and losses. See instructions.")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Exclude/subtract line 10c from line 9 and enter the result in line 11.",
    )
    return value(abs(net), evidence=[form_line, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_30",
    type="money",
    mode="user_entry",
)
def long_term_gains_collectibles_pre_1996_installment_sales(context):
    val = fact(
        context,
        "long_term_gains_collectibles_pre_1996_installment_sales_amount",
        type="money",
        label="Long-term gains on collectibles and pre-1996 installment sales",
        description="Long-term gains on collectibles and pre-1996 installment sales classified as capital gain income for Massachusetts purposes that are included in line 11.",
    )
    source = embedded(
        "12 Long-term gains on collectibles and pre-1996 installment sales. See instructions. Also enter amount"
    )
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_31",
    type="money",
    mode="calculated",
    provides="long_term_gain_installment_sales_1996_through_2002",
)
def long_term_gain_installment_sales_1996_through_2002(context):
    col_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    col_e = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_2",
        type="money",
        blank="zero",
    )
    col_f = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_3",
        type="money",
        blank="zero",
    )
    total = col_a + col_b + col_c + col_d + col_e + col_f
    form_line = embedded(
        "13 Long-term capital gain on installment sales from January 1, 1996 through December 31, 2002."
    )
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Enter in line 13 the amount of long-term gain on installment sales",
    )
    if total > 0:
        return value(total, evidence=[form_line, instr])
    return no_value(evidence=[form_line, instr])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_32', type='boolean', mode='calculated', provides='subtotal_subtract_lines_12_and_13_from_line_11_is_loss')
def subtotal_subtract_lines_12_and_13_from_line_11_is_loss(context):
    l11 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_29', type='money', blank='zero')
    l11_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_28', type='boolean')
    l12 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_30', type='money', blank='zero')
    l13 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_31', type='money', blank='zero')
    v11 = -l11 if l11_loss else l11
    tot = v11 - (l12 + l13)
    evidence = [embedded('14 Subtotal. Subtract the total of lines 12 and 13 from line 11. See instructions.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Subtract the total of lines 12 and 13 from line 11 and enter the result\nin line 14.')]
    if tot < 0:
        return value(True, evidence=[embedded('14 Subtotal. Subtract the total of lines 12 and 13 from line 11. See instructions.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Subtract the total of lines 12 and 13 from line 11 and enter the result\nin line 14.')])
    return value(False, evidence=[embedded('14 Subtotal. Subtract the total of lines 12 and 13 from line 11. See instructions.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Subtract the total of lines 12 and 13 from line 11 and enter the result\nin line 14.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_33', type='money', mode='calculated', provides='subtotal_subtract_lines_12_and_13_from_line_11')
def subtotal_subtract_lines_12_and_13_from_line_11(context):
    l11 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_29', type='money', blank='zero')
    l11_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_28', type='boolean')
    l12 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_30', type='money', blank='zero')
    l13 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_31', type='money', blank='zero')
    v11 = -l11 if l11_loss else l11
    tot = v11 - (l12 + l13)
    evidence = [embedded('14 Subtotal. Subtract the total of lines 12 and 13 from line 11. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Subtract the total of lines 12 and 13 from line 11 and enter the result\nin line 14.')]
    return value(abs(tot), evidence=[embedded('14 Subtotal. Subtract the total of lines 12 and 13 from line 11. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Subtract the total of lines 12 and 13 from line 11 and enter the result\nin line 14.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_34', type='money', mode='calculated', provides='long_term_capital_losses_applied_against_long_term_capital_gains')
def long_term_capital_losses_applied_against_long_term_capital_gains(context):
    l14_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_32', type='boolean')
    omit_evidence = instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'If Schedule D-IS, Part 1, line 14 is ‘”0” or greater, omit Schedule D-IS,\nPart 1, line 15 and enter the amount from Schedule D-IS, Part 1, line 14\nin line 16.')
    if not l14_is_loss:
        return no_value(evidence=[omit_evidence])
    col_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_5', type='money', blank='zero')
    col_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_7', type='money', blank='zero')
    col_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_8', type='money', blank='zero')
    col_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_10', type='money', blank='zero')
    col_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_5', type='money', blank='zero')
    col_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_7', type='money', blank='zero')
    total = col_a + col_b + col_c + col_d + col_e + col_f
    calc_evidence = [embedded('15 Long-term capital losses applied against long-term capital gains. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Enter as a positive amount the total of long-term capital losses applied\nagainst installment sales from Schedule D-IS, Part 2, line 2, columns A\nthrough F.')]
    if total > 0:
        return value(total, evidence=[embedded('15 Long-term capital losses applied against long-term capital gains. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Enter as a positive amount the total of long-term capital losses applied\nagainst installment sales from Schedule D-IS, Part 2, line 2, columns A\nthrough F.')])
    return no_value(evidence=[embedded('15 Long-term capital losses applied against long-term capital gains. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Enter as a positive amount the total of long-term capital losses applied\nagainst installment sales from Schedule D-IS, Part 2, line 2, columns A\nthrough F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean', mode='calculated', provides='subtotal_combine_line_14_and_line_15_is_loss')
def subtotal_combine_line_14_and_line_15_is_loss(context):
    l14 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_33', type='money', blank='zero')
    l14_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_32', type='boolean')
    l15 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_34', type='money', blank='zero')
    v14 = -l14 if l14_loss else l14
    tot = v14 + l15
    evidence = [embedded('16 Subtotal. Combine line 14 and line 15. See instructions.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine line 14 and 15.')]
    if tot < 0:
        return value(True, evidence=[embedded('16 Subtotal. Combine line 14 and line 15. See instructions.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine line 14 and 15.')])
    return value(False, evidence=[embedded('16 Subtotal. Combine line 14 and line 15. See instructions.'), embedded('If showing a loss, mark an X in box at left'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine line 14 and 15.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_1.field_36', type='money', mode='calculated', provides='subtotal_combine_line_14_and_line_15')
def subtotal_combine_line_14_and_line_15(context):
    l14 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_33', type='money', blank='zero')
    l14_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_32', type='boolean')
    l15 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_34', type='money', blank='zero')
    v14 = -l14 if l14_loss else l14
    tot = v14 + l15
    evidence = [embedded('16 Subtotal. Combine line 14 and line 15. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine line 14 and 15.')]
    return value(abs(tot), evidence=[embedded('16 Subtotal. Combine line 14 and line 15. See instructions.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0003', 'Combine line 14 and 15.')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_37",
    type="money",
    mode="calculated",
    provides="capital_losses_applied_against_capital_gains",
)
def capital_losses_applied_against_capital_gains(context):
    l16_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_35",
        type="boolean",
    )
    l16 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_36",
        type="money",
        blank="zero",
    )
    form_line = embedded(
        "17 Capital losses applied against capital gains. See instructions."
    )
    if not l16_loss and l16 > 0:
        b21 = semantic_value(
            context,
            "available_short_term_losses",
            type="money",
            blank="zero",
        )
        b21_loss = semantic_value(
            context,
            "available_short_term_losses_is_loss",
            type="boolean",
        )
        instr_pos = instruction(
            "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
            "If Schedule D-IS, Part 1, line 16 is a positive amount and Schedule B, line\n21 is a loss, enter the smaller of Schedule D-IS, Part 1, line 16 or Schedule\nB, line 21 (considered as a positive amount) in Schedule D-IS, Part 1, line\n17 and in Schedule B, line 22.",
        )
        if b21_loss is True and b21 > 0:
            return value(min(l16, b21), evidence=[form_line, instr_pos])
        return no_value(evidence=[form_line, instr_pos])
    if l16_loss and l16 > 0:
        b24 = semantic_value(
            context,
            "short_term_gains_and_long_term_gains_on_collectibles",
            type="money",
            blank="zero",
        )
        instr_loss = instruction(
            "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
            "If Schedule D-IS, Part 1, line 16 is a loss and Schedule B, line 24 is a posi\u00ad\ntive amount, enter the smaller of Schedule D-IS, Part 1, line 16 (considered\nas a positive amount) or Schedule B, line 24 in Schedule D-IS, Part 1, line\n17 and in Schedule B, line 25.",
        )
        if b24 > 0:
            return value(min(l16, b24), evidence=[form_line, instr_loss])
        return no_value(evidence=[form_line, instr_loss])
    return no_value(evidence=[form_line])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_38",
    type="boolean",
    mode="calculated",
    provides="subtotal_after_capital_losses_applied_is_loss",
)
def subtotal_after_capital_losses_applied_is_loss(context):
    l16 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_36",
        type="money",
        blank="zero",
    )
    l16_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_35",
        type="boolean",
    )
    l17 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_37",
        type="money",
        blank="zero",
    )
    v16 = -l16 if l16_loss else l16
    if v16 > 0:
        net = v16 - l17
    elif v16 < 0:
        net = v16 + l17
    else:
        net = v16
    form_line = embedded(
        "18 Subtotal. If line 16 is greater than \u201c0,\u201d subtract line 17 from line 16. If line 16 is less than \u201c0,\u201d"
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If line 16 is greater than \u201c0,\u201d subtract line 17 from line 16. If line 16 is less\nthan \u201c0,\u201d combine lines 16 and 17.",
    )
    if net < 0:
        return value(True, evidence=[form_line, loss_box, instr])
    return value(False, evidence=[form_line, loss_box, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_39",
    type="money",
    mode="calculated",
    provides="subtotal_after_capital_losses_applied",
)
def subtotal_after_capital_losses_applied(context):
    l16 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_36",
        type="money",
        blank="zero",
    )
    l16_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_35",
        type="boolean",
    )
    l17 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_37",
        type="money",
        blank="zero",
    )
    v16 = -l16 if l16_loss else l16
    if v16 > 0:
        net = v16 - l17
    elif v16 < 0:
        net = v16 + l17
    else:
        net = v16
    form_line = embedded(
        "18 Subtotal. If line 16 is greater than \u201c0,\u201d subtract line 17 from line 16. If line 16 is less than \u201c0,\u201d"
    )
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If line 16 is greater than \u201c0,\u201d subtract line 17 from line 16. If line 16 is less\nthan \u201c0,\u201d combine lines 16 and 17.",
    )
    return value(abs(net), evidence=[form_line, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_40",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_interest_and_dividends",
)
def long_term_capital_losses_applied_against_interest_and_dividends(context):
    l18_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_38",
        type="boolean",
    )
    l18_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_39",
        type="money",
        blank="zero",
    )
    form_line = embedded(
        "19 Long-term capital losses applied against interest and dividends. See instructions"
    )
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 18 is a loss, and Schedule B, line 24 is \u201c0\u201d or\ngreater and Schedule B, line 31 is a positive amount, complete a pro-forma\nversion of the Long-Term Capital Losses Applied Against Interest and Div\u00ad\nidends Worksheet for Schedule B, Line 32 and Schedule D, Line 16 found\nin the 2025 Form 1 Instructions booklet.",
    )
    if l18_loss is not True or l18_amount <= 0:
        return no_value(evidence=[form_line, instr])
    b31 = semantic_value(
        context,
        "subtotal_interest_and_dividends",
        type="money",
    )
    if b31 is None or b31 <= 0:
        return no_value(evidence=[form_line, instr])
    ws_line_1 = semantic_value(
        context,
        "net_interest_and_dividends_part_3",
        type="money",
    )
    if ws_line_1 is None:
        ws_line_1 = semantic_value(
            context,
            "net_interest_and_dividend_income",
            type="money",
            blank="zero",
        )
    ws_line_2 = min(ws_line_1, dollars(2000))
    ws_line_3 = semantic_value(
        context,
        "short_term_losses_applied_against_interest_and_dividends_part_3",
        type="money",
    )
    if ws_line_3 is None:
        ws_line_3 = semantic_value(
            context,
            "short_term_losses_applied_against_interest_and_dividends",
            type="money",
            blank="zero",
        )
    ws_line_4 = ws_line_2 - ws_line_3
    if ws_line_4 <= 0:
        return no_value(evidence=[form_line, instr])
    return value(min(ws_line_4, l18_amount), evidence=[form_line, instr])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_41",
    type="boolean",
    mode="calculated",
    provides="subtotal_combine_line_18_and_line_19_is_loss",
)
def subtotal_combine_line_18_and_line_19_is_loss(context):
    l18 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_39",
        type="money",
        blank="zero",
    )
    l18_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_38",
        type="boolean",
    )
    l19 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_40",
        type="money",
        blank="zero",
    )
    v18 = -l18 if l18_loss else l18
    net = v18 + l19
    form_line = embedded("20 Subtotal. Combine line 18 and line 19. See instructions")
    loss_box = embedded("If showing a loss, mark an X in box at left")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Combine line 18 and line 19.",
    )
    if net < 0:
        return value(True, evidence=[form_line, loss_box, instr])
    return value(False, evidence=[form_line, loss_box, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_42",
    type="money",
    mode="calculated",
    provides="subtotal_combine_line_18_and_line_19",
)
def subtotal_combine_line_18_and_line_19(context):
    l18 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_39",
        type="money",
        blank="zero",
    )
    l18_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_38",
        type="boolean",
    )
    l19 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_40",
        type="money",
        blank="zero",
    )
    v18 = -l18 if l18_loss else l18
    net = v18 + l19
    form_line = embedded("20 Subtotal. Combine line 18 and line 19. See instructions")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Combine line 18 and line 19.",
    )
    return value(abs(net), evidence=[form_line, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_43",
    type="money",
    mode="copied",
)
def allowable_deductions_from_trade_or_business_line_21(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    l20 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_42",
        type="money",
        blank="zero",
    )
    form_line = embedded(
        "21 Allowable deductions from your trade or business (from Schedule C-2). See instructions"
    )
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26",
    )
    zero_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, line 20 is “0,” enter “0” in\nlines 21 through 26",
    )
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Enter in line 21\nthe appropriate amount from Schedule C-2.",
    )
    if l20_loss:
        return no_value(evidence=[form_line, omit_instr])
    if l20 == 0:
        return value(dollars(0), evidence=[form_line, zero_instr])
    deduction = semantic_value(
        context,
        "allowable_deduction_against_long_term_capital_gains",
        type="money",
        blank="zero",
    )
    return value(deduction, evidence=[form_line, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_44",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_21_from_line_20",
)
def subtotal_subtract_line_21_from_line_20(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    l20 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_42",
        type="money",
        blank="zero",
    )
    l21 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_43",
        type="money",
        blank="zero",
    )
    form_line = embedded("22 Subtotal. Subtract line 21 from line 20. Not less than “0”")
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26",
    )
    zero_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, line 20 is “0,” enter “0” in\nlines 21 through 26",
    )
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Subtract line 21 from line 20 and enter the result in line 22. Not less than “0.”",
    )
    if l20_loss:
        return no_value(evidence=[form_line, omit_instr])
    if l20 == 0:
        return value(dollars(0), evidence=[form_line, zero_instr])
    return value(max(dollars(0), l20 - l21), evidence=[form_line, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_45",
    type="money",
    mode="calculated",
    provides="excess_exemptions_schedule_d_is",
)
def excess_exemptions_schedule_d_is(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    l20 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_42",
        type="money",
        blank="zero",
    )
    form_line = embedded(
        "23 Excess exemptions (only if single, head of household or married filing jointly). See instructions"
    )
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26",
    )
    zero_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, line 20 is “0,” enter “0” in\nlines 21 through 26",
    )
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Note: This deduction is only allowed for taxpayers filing either Form 1\nor Form 1-NR/Y. Taxpayers filing Form 2 or 3M are NOT eligible for this\ndeduction.",
    )
    if l20_loss:
        return no_value(evidence=[form_line, omit_instr])
    if l20 == 0:
        return value(dollars(0), evidence=[form_line, zero_instr])
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(evidence=[form_line, elig_instr])
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(evidence=[form_line, ws_instr])
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    l22 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_44",
        type="money",
        blank="zero",
    )
    if remaining_ee > 0 and l22 > 0:
        return value(min(l22, remaining_ee), evidence=[form_line, ws_instr])
    return value(dollars(0), evidence=[form_line, ws_instr])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_46",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_23_from_line_22",
)
def subtotal_subtract_line_23_from_line_22(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    l20 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_42",
        type="money",
        blank="zero",
    )
    form_line = embedded(
        "24 Subtotal. Subtract line 23 from line 22. Not less than “0”"
    )
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26",
    )
    zero_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, line 20 is “0,” enter “0” in\nlines 21 through 26",
    )
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "Subtract line 23 from line 22 and enter the result in line 24. Not less than\n“0.”",
    )
    if l20_loss:
        return no_value(evidence=[form_line, omit_instr])
    if l20 == 0:
        return value(dollars(0), evidence=[form_line, zero_instr])
    l22 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_44",
        type="money",
        blank="zero",
    )
    l23 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), l22 - l23), evidence=[form_line, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_47",
    type="money",
    mode="user_entry",
)
def taxable_qualified_small_business_stock_gains_line_25(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    l20 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_42",
        type="money",
        blank="zero",
    )
    l24 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_46",
        type="money",
    )
    form_line = embedded(
        "25 Taxable Qualified Small Business Stock gains included in line 24. Enter here and on Schedule D-IS, Part 3, line 26B, column. 1. See instructions"
    )
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26",
    )
    zero_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, line 20 is “0,” enter “0” in\nlines 21 through 26",
    )
    qsbs_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "the definition of qualified small business stock under IRC § 1202 (c), other\nthan the requirement that the stock be stock of a C corporation.",
    )
    if l20_loss is True:
        return no_value(evidence=[form_line, omit_instr])
    if l20 == 0:
        return value(dollars(0), evidence=[form_line, zero_instr])
    if l24 is None or l24 <= 0:
        return value(dollars(0), evidence=[form_line])
    val = fact(
        context,
        "taxable_qualified_small_business_stock_gains_included_in_line_24",
        type="money",
        label="Taxable Qualified Small Business Stock gains included in line 24",
        description="Taxable gains from the sale of qualified small business stock in certain Massachusetts-based start-up corporations included in Schedule D-IS, Part 1, line 24.",
    )
    if val is None:
        return no_value(evidence=[form_line, qsbs_instr])
    return value(max(dollars(0), min(val, l24)), evidence=[form_line, qsbs_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_1.field_48",
    type="money",
    mode="calculated",
    provides="taxable_long_term_capital_gains",
)
def taxable_long_term_capital_gains_line_26(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    l20 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_42",
        type="money",
        blank="zero",
    )
    form_line = embedded(
        "26 Taxable long-term capital gains. Subtract line 25 from line 24. Not less than “0”. Enter here and on Schedule D-IS, Part 3, line 26 column 1. See instructions"
    )
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26",
    )
    zero_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, line 20 is “0,” enter “0” in\nlines 21 through 26",
    )
    if l20_loss:
        return no_value(evidence=[form_line, omit_instr])
    if l20 == 0:
        return value(dollars(0), evidence=[form_line, zero_instr])
    l24 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_46",
        type="money",
        blank="zero",
    )
    l25 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_47",
        type="money",
        blank="zero",
    )
    return value(max(dollars(0), l24 - l25), evidence=[form_line])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_d_is_page_2_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    if val is None:
        return no_value(evidence=[embedded("SOCIAL SECURITY NUMBER")])
    return value(val, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_2",
    type="money",
    mode="user_entry",
)
def long_term_gain_installment_sales_1996_through_2002_col_a(context):
    val = fact(
        context,
        "long_term_gain_installment_sales_1996_through_2002_col_a",
        type="money",
        label="Long-term gain on installment sale from 1/1/1996 through 12/31/2002, held more than 1 but not more than 2 years",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1 Long-term gain on installment sale from January 1, 1996"),
                embedded("A. Held more than one year"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1 Long-term gain on installment sale from January 1, 1996"),
            embedded("A. Held more than one year"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_3",
    type="money",
    mode="user_entry",
)
def long_term_gain_installment_sales_1996_through_2002_col_b(context):
    val = fact(
        context,
        "long_term_gain_installment_sales_1996_through_2002_col_b",
        type="money",
        label="Long-term gain on installment sale from 1/1/1996 through 12/31/2002, held more than 2 but not more than 3 years",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1 Long-term gain on installment sale from January 1, 1996"),
                embedded("B. Held more than two years"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1 Long-term gain on installment sale from January 1, 1996"),
            embedded("B. Held more than two years"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_4",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_a_is_loss",
)
def long_term_capital_losses_applied_against_installment_sales_col_a_is_loss(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("A. Held more than one year")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    if not l14_is_loss or l14_amount <= 0:
        return value(False, evidence=[loss_box, form_line, col_label, instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    if applied_a > 0:
        return value(True, evidence=[loss_box, form_line, col_label, instr])
    return value(False, evidence=[loss_box, form_line, col_label, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_5",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_a",
)
def long_term_capital_losses_applied_against_installment_sales_col_a(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("A. Held more than one year")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    cap_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: The amount entered in Schedule D-IS, Part 2, line 2, columns A\nthrough F, considered as a positive amount, cannot exceed the amount",
    )
    if not l14_is_loss or l14_amount <= 0:
        return no_value(evidence=[form_line, col_label, instr, cap_instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    if applied_a > 0:
        return value(applied_a, evidence=[form_line, col_label, instr, cap_instr])
    return no_value(evidence=[form_line, col_label, instr, cap_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_6",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_b_is_loss",
)
def long_term_capital_losses_applied_against_installment_sales_col_b_is_loss(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("B. Held more than two years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    if not l14_is_loss or l14_amount <= 0:
        return value(False, evidence=[loss_box, form_line, col_label, instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining)
    if applied_b > 0:
        return value(True, evidence=[loss_box, form_line, col_label, instr])
    return value(False, evidence=[loss_box, form_line, col_label, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_7",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_b",
)
def long_term_capital_losses_applied_against_installment_sales_col_b(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("B. Held more than two years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    cap_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: The amount entered in Schedule D-IS, Part 2, line 2, columns A\nthrough F, considered as a positive amount, cannot exceed the amount",
    )
    if not l14_is_loss or l14_amount <= 0:
        return no_value(evidence=[form_line, col_label, instr, cap_instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining)
    if applied_b > 0:
        return value(applied_b, evidence=[form_line, col_label, instr, cap_instr])
    return no_value(evidence=[form_line, col_label, instr, cap_instr])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_8', type='money', mode='calculated', provides='subtotal_combine_line_1_and_line_2_col_a')
def subtotal_combine_line_1_and_line_2_col_a(context):
    l1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_2', type='money', blank='zero')
    l2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_5', type='money', blank='zero')
    subtotal = max(dollars(0), l1 - l2)
    evidence = [embedded('A. Held more than one year'), embedded('but not more than two years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column A with line 2, column A and enter the result in line 3,\ncolumn A. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('A. Held more than one year'), embedded('but not more than two years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column A with line 2, column A and enter the result in line 3,\ncolumn A. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_9', type='money', mode='calculated', provides='subtotal_combine_line_1_and_line_2_col_b')
def subtotal_combine_line_1_and_line_2_col_b(context):
    l1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_3', type='money', blank='zero')
    l2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_7', type='money', blank='zero')
    subtotal = max(dollars(0), l1 - l2)
    evidence = [embedded('B. Held more than two years'), embedded('but not more than three years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column B with line 2, column\nB and enter the result in line 3, column B. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('B. Held more than two years'), embedded('but not more than three years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column B with line 2, column\nB and enter the result in line 3, column B. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', mode='calculated', provides='short_term_capital_losses_applied_against_installment_sales_col_a')
def short_term_capital_losses_applied_against_installment_sales_col_a(context):
    evidence = [embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')]
    b21 = semantic_value(context, 'available_short_term_losses', type='money', blank='zero')
    b21_loss = semantic_value(context, 'available_short_term_losses_is_loss', type='boolean')
    if not b21_loss or b21 == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l16_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean')
    l17 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_37', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l16_loss else l17
    available_loss = max(dollars(0), b21 - used_in_part_1)
    if available_loss == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l3_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_8', type='money', blank='zero')
    if l3_a == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    loss_a = min(l3_a, available_loss)
    if loss_a > 0:
        return value(loss_a, evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_11', type='money', mode='calculated', provides='short_term_capital_losses_applied_against_installment_sales_col_b')
def short_term_capital_losses_applied_against_installment_sales_col_b(context):
    evidence = [embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')]
    b21 = semantic_value(context, 'available_short_term_losses', type='money', blank='zero')
    b21_loss = semantic_value(context, 'available_short_term_losses_is_loss', type='boolean')
    if not b21_loss or b21 == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l16_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean')
    l17 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_37', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l16_loss else l17
    available_loss = max(dollars(0), b21 - used_in_part_1)
    loss_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', blank='zero')
    remaining_loss = max(dollars(0), available_loss - loss_a)
    if remaining_loss == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l3_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_9', type='money', blank='zero')
    if l3_b == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    loss_b = min(l3_b, remaining_loss)
    if loss_b > 0:
        return value(loss_b, evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_12', type='money', mode='calculated', provides='subtotal_subtract_line_4_from_line_3_col_a')
def subtotal_subtract_line_4_from_line_3_col_a(context):
    line_3_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_8', type='money', blank='zero')
    line_4_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', blank='zero')
    subtotal = max(dollars(0), line_3_a - line_4_a)
    evidence = [embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_13', type='money', mode='calculated', provides='subtotal_subtract_line_4_from_line_3_col_b')
def subtotal_subtract_line_4_from_line_3_col_b(context):
    line_3_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_9', type='money', blank='zero')
    line_4_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_11', type='money', blank='zero')
    subtotal = max(dollars(0), line_3_b - line_4_b)
    evidence = [embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_14', type='money', mode='calculated', provides='allowable_deductions_from_trade_or_business_col_a')
def allowable_deductions_from_trade_or_business_col_a(context):
    evidence = [embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')]
    c2 = semantic_value(context, 'allowable_deduction_against_long_term_capital_gains', type='money')
    if c2 is None:
        c2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money')
    if c2 is None or c2 == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l20_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_41', type='boolean')
    l20 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_42', type='money', blank='zero')
    l21 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l20_is_loss or l20 == 0 else min(l20, l21)
    available_deduction = max(dollars(0), c2 - used_in_part_1)
    if available_deduction == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l5_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_12', type='money', blank='zero')
    if l5_a == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    deduction_a = min(l5_a, available_deduction)
    if deduction_a > 0:
        return value(deduction_a, evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('A. Held more than one year'), embedded('but not more than two years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_15', type='money', mode='calculated', provides='allowable_deductions_from_trade_or_business_col_b')
def allowable_deductions_from_trade_or_business_col_b(context):
    evidence = [embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')]
    c2 = semantic_value(context, 'allowable_deduction_against_long_term_capital_gains', type='money')
    if c2 is None:
        c2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money')
    if c2 is None or c2 == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l20_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_41', type='boolean')
    l20 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_42', type='money', blank='zero')
    l21 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l20_is_loss or l20 == 0 else min(l20, l21)
    available_deduction = max(dollars(0), c2 - used_in_part_1)
    deduction_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_14', type='money', blank='zero')
    remaining_deduction = max(dollars(0), available_deduction - deduction_a)
    if remaining_deduction == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l5_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_13', type='money', blank='zero')
    if l5_b == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    deduction_b = min(l5_b, remaining_deduction)
    if deduction_b > 0:
        return value(deduction_b, evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('B. Held more than two years'), embedded('but not more than three years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_16",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_6_from_line_5_col_a",
)
def subtotal_subtract_line_6_from_line_5_col_a(context):
    line_5_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_6_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_14",
        type="money",
        blank="zero",
    )
    subtotal = max(dollars(0), line_5_a - line_6_a)
    form_line = embedded(
        "7 Subtotal. Subtract line 6 from line 5. Not less than “0”. . . . . . . . . 7"
    )
    col_header_1 = embedded("A. Held more than one year")
    col_header_2 = embedded("but not more than two years")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Subtract line 6 from line 5. Not less than “0.”",
    )
    return value(subtotal, evidence=[form_line, col_header_1, col_header_2, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_17",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_6_from_line_5_col_b",
)
def subtotal_subtract_line_6_from_line_5_col_b(context):
    line_5_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_6_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_15",
        type="money",
        blank="zero",
    )
    subtotal = max(dollars(0), line_5_b - line_6_b)
    form_line = embedded(
        "7 Subtotal. Subtract line 6 from line 5. Not less than “0”. . . . . . . . . 7"
    )
    col_header_1 = embedded("B. Held more than two years")
    col_header_2 = embedded("but not more than three years")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Subtract line 6 from line 5. Not less than “0.”",
    )
    return value(subtotal, evidence=[form_line, col_header_1, col_header_2, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_18",
    type="money",
    mode="calculated",
    provides="excess_exemptions_col_a",
)
def excess_exemptions_col_a(context):
    form_line_1 = embedded(
        "8 Excess exemptions (only if single, head of household or married"
    )
    form_line_2 = embedded(
        "filing jointly). See instructions . . . . . . . . . . . . . . . . . . . . . . 8"
    )
    col_header_1 = embedded("A. Held more than one year")
    col_header_2 = embedded("but not more than two years")
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: This deduction is only allowed for taxpayers filing either Form 1or\nForm 1-NR/PY. Taxpayer filing Forms 2 or 3M are NOT eligible for this\ndeduction.",
    )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(
                evidence=[form_line_1, form_line_2, col_header_1, col_header_2, elig_instr]
            )
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
        )
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    used_part_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    available_ee = max(dollars(0), remaining_ee - used_part_1)
    line_7_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_16",
        type="money",
        blank="zero",
    )
    applied_a = min(line_7_a, available_ee)
    if applied_a > 0:
        return value(
            applied_a,
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr],
        )
    return no_value(
        evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_2.field_19",
    type="money",
    mode="calculated",
    provides="excess_exemptions_col_b",
)
def excess_exemptions_col_b(context):
    form_line_1 = embedded(
        "8 Excess exemptions (only if single, head of household or married"
    )
    form_line_2 = embedded(
        "filing jointly). See instructions . . . . . . . . . . . . . . . . . . . . . . 8"
    )
    col_header_1 = embedded("B. Held more than two years")
    col_header_2 = embedded("but not more than three years")
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: This deduction is only allowed for taxpayers filing either Form 1or\nForm 1-NR/PY. Taxpayer filing Forms 2 or 3M are NOT eligible for this\ndeduction.",
    )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(
                evidence=[form_line_1, form_line_2, col_header_1, col_header_2, elig_instr]
            )
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
        )
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    used_part_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    used_col_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_18",
        type="money",
        blank="zero",
    )
    available_ee = max(dollars(0), remaining_ee - used_part_1 - used_col_a)
    line_7_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_17",
        type="money",
        blank="zero",
    )
    applied_b = min(line_7_b, available_ee)
    if applied_b > 0:
        return value(
            applied_b,
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr],
        )
    return no_value(
        evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
    )

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_20', type='money', mode='calculated', provides='taxable_long_term_capital_gains_col_a')
def taxable_long_term_capital_gains_col_a(context):
    line_7_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_16', type='money', blank='zero')
    line_8_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_18', type='money', blank='zero')
    result = max(dollars(0), line_7_a - line_8_a)
    evidence = [embedded('A. Held more than one year'), embedded('but not more than two years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')]
    return value(result, evidence=[embedded('A. Held more than one year'), embedded('but not more than two years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_2.field_21', type='money', mode='calculated', provides='taxable_long_term_capital_gains_col_b')
def taxable_long_term_capital_gains_col_b(context):
    line_7_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_17', type='money', blank='zero')
    line_8_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_19', type='money', blank='zero')
    result = max(dollars(0), line_7_b - line_8_b)
    evidence = [embedded('B. Held more than two years'), embedded('but not more than three years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')]
    return value(result, evidence=[embedded('B. Held more than two years'), embedded('but not more than three years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_1', type='text', mode='copied')
def schedule_d_is_page_3_taxpayer_first_name(context):
    val = fact(context, 'taxpayer_first_name', type='text', label='First name')
    if val is None:
        return no_value(evidence=[embedded('FIRST NAME')])
    return value(val, evidence=[embedded('FIRST NAME')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_2', type='text', mode='copied')
def schedule_d_is_page_3_taxpayer_middle_initial(context):
    val = fact(context, 'taxpayer_middle_initial', type='text', label='Middle initial')
    if val is None:
        return no_value(evidence=[embedded('M.I.')])
    return value(val, evidence=[embedded('M.I.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_3', type='text', mode='copied')
def schedule_d_is_page_3_taxpayer_last_name(context):
    val = fact(context, 'taxpayer_last_name', type='text', label='Last name')
    if val is None:
        return no_value(evidence=[embedded('LAST NAME')])
    return value(val, evidence=[embedded('LAST NAME')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_4",
    type="text",
    mode="copied",
)
def schedule_d_is_page_3_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    if val is None:
        return no_value(evidence=[embedded("SOCIAL SECURITY NUMBER")])
    return value(val, evidence=[embedded("SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_5",
    type="money",
    mode="user_entry",
)
def long_term_gain_installment_sales_1996_through_2002_col_c(context):
    val = fact(
        context,
        "long_term_gain_installment_sales_1996_through_2002_col_c",
        type="money",
        label="Long-term gain on installment sale from January 1, 1996 through December 31, 2002, held more than 3 but not more than 4 years",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1 Long-term gain on installment sale from January 1, 1996"),
                embedded("C. Held more than three years"),
                embedded("but not more than four years"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1 Long-term gain on installment sale from January 1, 1996"),
            embedded("C. Held more than three years"),
            embedded("but not more than four years"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_6",
    type="money",
    mode="user_entry",
)
def long_term_gain_installment_sales_1996_through_2002_col_d(context):
    val = fact(
        context,
        "long_term_gain_installment_sales_1996_through_2002_col_d",
        type="money",
        label="Long-term gain on installment sale from January 1, 1996 through December 31, 2002, held more than 4 but not more than 5 years",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("1 Long-term gain on installment sale from January 1, 1996"),
                embedded("D. Held more than four years"),
                embedded("but not more than five years"),
            ]
        )
    return value(
        val,
        evidence=[
            embedded("1 Long-term gain on installment sale from January 1, 1996"),
            embedded("D. Held more than four years"),
            embedded("but not more than five years"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_7",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_c_is_loss",
)
def long_term_capital_losses_applied_against_installment_sales_col_c_is_loss(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("C. Held more than three years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    if not l14_is_loss or l14_amount <= 0:
        return value(False, evidence=[loss_box, form_line, col_label, instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    if applied_c > 0:
        return value(True, evidence=[loss_box, form_line, col_label, instr])
    return value(False, evidence=[loss_box, form_line, col_label, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_8",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_c",
)
def long_term_capital_losses_applied_against_installment_sales_col_c(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("C. Held more than three years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    cap_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: The amount entered in Schedule D-IS, Part 2, line 2, columns A\nthrough F, considered as a positive amount, cannot exceed the amount",
    )
    if not l14_is_loss or l14_amount <= 0:
        return no_value(evidence=[form_line, col_label, instr, cap_instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    if applied_c > 0:
        return value(applied_c, evidence=[form_line, col_label, instr, cap_instr])
    return no_value(evidence=[form_line, col_label, instr, cap_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_9",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_d_is_loss",
)
def long_term_capital_losses_applied_against_installment_sales_col_d_is_loss(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("D. Held more than four years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    if not l14_is_loss or l14_amount <= 0:
        return value(False, evidence=[loss_box, form_line, col_label, instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    remaining_after_c = max(dollars(0), remaining_after_b - applied_c)
    applied_d = min(max(dollars(0), col_d_line_1), remaining_after_c)
    if applied_d > 0:
        return value(True, evidence=[loss_box, form_line, col_label, instr])
    return value(False, evidence=[loss_box, form_line, col_label, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_10",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_d",
)
def long_term_capital_losses_applied_against_installment_sales_col_d(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("D. Held more than four years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    cap_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: The amount entered in Schedule D-IS, Part 2, line 2, columns A\nthrough F, considered as a positive amount, cannot exceed the amount",
    )
    if not l14_is_loss or l14_amount <= 0:
        return no_value(evidence=[form_line, col_label, instr, cap_instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    remaining_after_c = max(dollars(0), remaining_after_b - applied_c)
    applied_d = min(max(dollars(0), col_d_line_1), remaining_after_c)
    if applied_d > 0:
        return value(applied_d, evidence=[form_line, col_label, instr, cap_instr])
    return no_value(evidence=[form_line, col_label, instr, cap_instr])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_11', type='money', mode='calculated', provides='subtotal_combine_line_1_and_line_2_col_c')
def subtotal_combine_line_1_and_line_2_col_c(context):
    l1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_5', type='money', blank='zero')
    l2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_8', type='money', blank='zero')
    subtotal = max(dollars(0), l1 - l2)
    evidence = [embedded('C. Held more than three years'), embedded('but not more than four years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line\n1, column C with line 2, column C and enter the result in line 3, column C.\nNot less than “0.”')]
    return value(subtotal, evidence=[embedded('C. Held more than three years'), embedded('but not more than four years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line\n1, column C with line 2, column C and enter the result in line 3, column C.\nNot less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_12', type='money', mode='calculated', provides='subtotal_combine_line_1_and_line_2_col_d')
def subtotal_combine_line_1_and_line_2_col_d(context):
    l1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_6', type='money', blank='zero')
    l2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_10', type='money', blank='zero')
    subtotal = max(dollars(0), l1 - l2)
    evidence = [embedded('D. Held more than four years'), embedded('but not more than five years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column D with line 2, column D and enter\nthe result in line 3, column D. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('D. Held more than four years'), embedded('but not more than five years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column D with line 2, column D and enter\nthe result in line 3, column D. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_13', type='money', mode='calculated', provides='short_term_capital_losses_applied_against_installment_sales_col_c')
def short_term_capital_losses_applied_against_installment_sales_col_c(context):
    evidence = [embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')]
    b21 = semantic_value(context, 'available_short_term_losses', type='money', blank='zero')
    b21_loss = semantic_value(context, 'available_short_term_losses_is_loss', type='boolean')
    if not b21_loss or b21 == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l16_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean')
    l17 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_37', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l16_loss else l17
    available_loss = max(dollars(0), b21 - used_in_part_1)
    loss_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', blank='zero')
    loss_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_11', type='money', blank='zero')
    remaining_loss = max(dollars(0), available_loss - loss_a - loss_b)
    if remaining_loss == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l3_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_11', type='money', blank='zero')
    if l3_c == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    loss_c = min(l3_c, remaining_loss)
    if loss_c > 0:
        return value(loss_c, evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_14', type='money', mode='calculated', provides='short_term_capital_losses_applied_against_installment_sales_col_d')
def short_term_capital_losses_applied_against_installment_sales_col_d(context):
    evidence = [embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')]
    b21 = semantic_value(context, 'available_short_term_losses', type='money', blank='zero')
    b21_loss = semantic_value(context, 'available_short_term_losses_is_loss', type='boolean')
    if not b21_loss or b21 == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l16_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean')
    l17 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_37', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l16_loss else l17
    available_loss = max(dollars(0), b21 - used_in_part_1)
    loss_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', blank='zero')
    loss_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_11', type='money', blank='zero')
    loss_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_13', type='money', blank='zero')
    remaining_loss = max(dollars(0), available_loss - loss_a - loss_b - loss_c)
    if remaining_loss == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l3_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_12', type='money', blank='zero')
    if l3_d == 0:
        return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    loss_d = min(l3_d, remaining_loss)
    if loss_d > 0:
        return value(loss_d, evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    return no_value(evidence=[embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . 4'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_15', type='money', mode='calculated', provides='subtotal_subtract_line_4_from_line_3_col_c')
def subtotal_subtract_line_4_from_line_3_col_c(context):
    line_3_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_11', type='money', blank='zero')
    line_4_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_13', type='money', blank='zero')
    subtotal = max(dollars(0), line_3_c - line_4_c)
    evidence = [embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_16', type='money', mode='calculated', provides='subtotal_subtract_line_4_from_line_3_col_d')
def subtotal_subtract_line_4_from_line_3_col_d(context):
    line_3_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_12', type='money', blank='zero')
    line_4_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_14', type='money', blank='zero')
    subtotal = max(dollars(0), line_3_d - line_4_d)
    evidence = [embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_17', type='money', mode='calculated', provides='allowable_deductions_from_trade_or_business_col_c')
def allowable_deductions_from_trade_or_business_col_c(context):
    evidence = [embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')]
    c2 = semantic_value(context, 'allowable_deduction_against_long_term_capital_gains', type='money')
    if c2 is None:
        c2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money')
    if c2 is None or c2 == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l20_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_41', type='boolean')
    l20 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_42', type='money', blank='zero')
    l21 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l20_is_loss or l20 == 0 else min(l20, l21)
    available_deduction = max(dollars(0), c2 - used_in_part_1)
    deduction_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_14', type='money', blank='zero')
    deduction_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_15', type='money', blank='zero')
    remaining_deduction = max(dollars(0), available_deduction - deduction_a - deduction_b)
    if remaining_deduction == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l5_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_15', type='money', blank='zero')
    if l5_c == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    deduction_c = min(l5_c, remaining_deduction)
    if deduction_c > 0:
        return value(deduction_c, evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('C. Held more than three years'), embedded('but not more than four years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_18', type='money', mode='calculated', provides='allowable_deductions_from_trade_or_business_col_d')
def allowable_deductions_from_trade_or_business_col_d(context):
    evidence = [embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')]
    c2 = semantic_value(context, 'allowable_deduction_against_long_term_capital_gains', type='money')
    if c2 is None:
        c2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money')
    if c2 is None or c2 == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l20_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_41', type='boolean')
    l20 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_42', type='money', blank='zero')
    l21 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l20_is_loss or l20 == 0 else min(l20, l21)
    available_deduction = max(dollars(0), c2 - used_in_part_1)
    deduction_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_14', type='money', blank='zero')
    deduction_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_15', type='money', blank='zero')
    deduction_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_17', type='money', blank='zero')
    remaining_deduction = max(dollars(0), available_deduction - deduction_a - deduction_b - deduction_c)
    if remaining_deduction == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l5_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_16', type='money', blank='zero')
    if l5_d == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    deduction_d = min(l5_d, remaining_deduction)
    if deduction_d > 0:
        return value(deduction_d, evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . 6'), embedded('D. Held more than four years'), embedded('but not more than five years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_19",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_6_from_line_5_col_c",
)
def subtotal_subtract_line_6_from_line_5_col_c(context):
    line_5_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_6_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_17",
        type="money",
        blank="zero",
    )
    subtotal = max(dollars(0), line_5_c - line_6_c)
    form_line = embedded(
        "7 Subtotal. Subtract line 6 from line 5. Not less than “0”. . . . . . . . . 7"
    )
    col_header_1 = embedded("C. Held more than three years")
    col_header_2 = embedded("but not more than four years")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Subtract line 6 from line 5. Not less than “0.”",
    )
    return value(subtotal, evidence=[form_line, col_header_1, col_header_2, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_20",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_6_from_line_5_col_d",
)
def subtotal_subtract_line_6_from_line_5_col_d(context):
    line_5_d = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_6_d = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_18",
        type="money",
        blank="zero",
    )
    subtotal = max(dollars(0), line_5_d - line_6_d)
    form_line = embedded(
        "7 Subtotal. Subtract line 6 from line 5. Not less than “0”. . . . . . . . . 7"
    )
    col_header_1 = embedded("D. Held more than four years")
    col_header_2 = embedded("but not more than five years")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Subtract line 6 from line 5. Not less than “0.”",
    )
    return value(subtotal, evidence=[form_line, col_header_1, col_header_2, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_21",
    type="money",
    mode="calculated",
    provides="excess_exemptions_col_c",
)
def excess_exemptions_col_c(context):
    form_line_1 = embedded(
        "8 Excess exemptions (only if single, head of household or married"
    )
    form_line_2 = embedded("filing jointly). See instructions")
    col_header_1 = embedded("C. Held more than three years")
    col_header_2 = embedded("but not more than four years")
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: This deduction is only allowed for taxpayers filing either Form 1or\nForm 1-NR/PY. Taxpayer filing Forms 2 or 3M are NOT eligible for this\ndeduction.",
    )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(
                evidence=[form_line_1, form_line_2, col_header_1, col_header_2, elig_instr]
            )
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
        )
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    used_part_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    used_col_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_18",
        type="money",
        blank="zero",
    )
    used_col_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_19",
        type="money",
        blank="zero",
    )
    available_ee = max(dollars(0), remaining_ee - used_part_1 - used_col_a - used_col_b)
    line_7_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_19",
        type="money",
        blank="zero",
    )
    applied_c = min(line_7_c, available_ee)
    if applied_c > 0:
        return value(
            applied_c,
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr],
        )
    return no_value(
        evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_3.field_22",
    type="money",
    mode="calculated",
    provides="excess_exemptions_col_d",
)
def excess_exemptions_col_d(context):
    form_line_1 = embedded(
        "8 Excess exemptions (only if single, head of household or married"
    )
    form_line_2 = embedded("filing jointly). See instructions")
    col_header_1 = embedded("D. Held more than four years")
    col_header_2 = embedded("but not more than five years")
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: This deduction is only allowed for taxpayers filing either Form 1or\nForm 1-NR/PY. Taxpayer filing Forms 2 or 3M are NOT eligible for this\ndeduction.",
    )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(
                evidence=[form_line_1, form_line_2, col_header_1, col_header_2, elig_instr]
            )
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
        )
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    used_part_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    used_col_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_18",
        type="money",
        blank="zero",
    )
    used_col_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_19",
        type="money",
        blank="zero",
    )
    used_col_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_21",
        type="money",
        blank="zero",
    )
    available_ee = max(
        dollars(0),
        remaining_ee - used_part_1 - used_col_a - used_col_b - used_col_c,
    )
    line_7_d = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_20",
        type="money",
        blank="zero",
    )
    applied_d = min(line_7_d, available_ee)
    if applied_d > 0:
        return value(
            applied_d,
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr],
        )
    return no_value(
        evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
    )

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_23', type='money', mode='calculated', provides='taxable_long_term_capital_gains_col_c')
def taxable_long_term_capital_gains_col_c(context):
    line_7_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_19', type='money', blank='zero')
    line_8_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_21', type='money', blank='zero')
    result = max(dollars(0), line_7_c - line_8_c)
    evidence = [embedded('C. Held more than three years'), embedded('but not more than four years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')]
    return value(result, evidence=[embedded('C. Held more than three years'), embedded('but not more than four years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_3.field_24', type='money', mode='calculated', provides='taxable_long_term_capital_gains_col_d')
def taxable_long_term_capital_gains_col_d(context):
    line_7_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_20', type='money', blank='zero')
    line_8_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_22', type='money', blank='zero')
    result = max(dollars(0), line_7_d - line_8_d)
    evidence = [embedded('D. Held more than four years'), embedded('but not more than five years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')]
    return value(result, evidence=[embedded('D. Held more than four years'), embedded('but not more than five years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_1', type='text', mode='copied')
def schedule_d_is_page_4_taxpayer_ssn(context):
    val = fact(context, 'taxpayer_ssn', type='text', label='Social Security number')
    if val is None:
        return no_value(evidence=[embedded('SOCIAL SECURITY NUMBER')])
    return value(val, evidence=[embedded('SOCIAL SECURITY NUMBER')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_2', type='money', mode='user_entry')
def long_term_gain_installment_sales_1996_through_2002_col_e(context):
    val = fact(context, 'long_term_gain_installment_sales_1996_through_2002_col_e', type='money', label='Long-term gain on installment sale from January 1, 1996 through December 31, 2002, held more than 5 but not more than 6 years')
    if val is None:
        return no_value(evidence=[embedded('1 Long-term gain on installment sale from January 1, 1996'), embedded('E. Held more than five years'), embedded('but not more than six years')])
    return value(val, evidence=[embedded('1 Long-term gain on installment sale from January 1, 1996'), embedded('E. Held more than five years'), embedded('but not more than six years')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_3', type='money', mode='user_entry')
def long_term_gain_installment_sales_1996_through_2002_col_f(context):
    val = fact(context, 'long_term_gain_installment_sales_1996_through_2002_col_f', type='money', label='Long-term gain on installment sale from January 1, 1996 through December 31, 2002, held more than 6 years')
    if val is None:
        return no_value(evidence=[embedded('1 Long-term gain on installment sale from January 1, 1996'), embedded('F. Held more'), embedded('than six years')])
    return value(val, evidence=[embedded('1 Long-term gain on installment sale from January 1, 1996'), embedded('F. Held more'), embedded('than six years')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_4",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_e_is_loss",
)
def long_term_capital_losses_applied_against_installment_sales_col_e_is_loss(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    col_e_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_2",
        type="money",
        blank="zero",
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("E. Held more than five years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    if not l14_is_loss or l14_amount <= 0:
        return value(False, evidence=[loss_box, form_line, col_label, instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    remaining_after_c = max(dollars(0), remaining_after_b - applied_c)
    applied_d = min(max(dollars(0), col_d_line_1), remaining_after_c)
    remaining_after_d = max(dollars(0), remaining_after_c - applied_d)
    applied_e = min(max(dollars(0), col_e_line_1), remaining_after_d)
    if applied_e > 0:
        return value(True, evidence=[loss_box, form_line, col_label, instr])
    return value(False, evidence=[loss_box, form_line, col_label, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_5",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_e",
)
def long_term_capital_losses_applied_against_installment_sales_col_e(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    col_e_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_2",
        type="money",
        blank="zero",
    )
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("E. Held more than five years")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    cap_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: The amount entered in Schedule D-IS, Part 2, line 2, columns A\nthrough F, considered as a positive amount, cannot exceed the amount",
    )
    if not l14_is_loss or l14_amount <= 0:
        return no_value(evidence=[form_line, col_label, instr, cap_instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    remaining_after_c = max(dollars(0), remaining_after_b - applied_c)
    applied_d = min(max(dollars(0), col_d_line_1), remaining_after_c)
    remaining_after_d = max(dollars(0), remaining_after_c - applied_d)
    applied_e = min(max(dollars(0), col_e_line_1), remaining_after_d)
    if applied_e > 0:
        return value(applied_e, evidence=[form_line, col_label, instr, cap_instr])
    return no_value(evidence=[form_line, col_label, instr, cap_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_6",
    type="boolean",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_f_is_loss",
)
def long_term_capital_losses_applied_against_installment_sales_col_f_is_loss(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    col_e_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_2",
        type="money",
        blank="zero",
    )
    col_f_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_3",
        type="money",
        blank="zero",
    )
    loss_box = embedded("If showing a loss, mark an X in box at left")
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("F. Held more")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    if not l14_is_loss or l14_amount <= 0:
        return value(False, evidence=[loss_box, form_line, col_label, instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    remaining_after_c = max(dollars(0), remaining_after_b - applied_c)
    applied_d = min(max(dollars(0), col_d_line_1), remaining_after_c)
    remaining_after_d = max(dollars(0), remaining_after_c - applied_d)
    applied_e = min(max(dollars(0), col_e_line_1), remaining_after_d)
    remaining_after_e = max(dollars(0), remaining_after_d - applied_e)
    applied_f = min(max(dollars(0), col_f_line_1), remaining_after_e)
    if applied_f > 0:
        return value(True, evidence=[loss_box, form_line, col_label, instr])
    return value(False, evidence=[loss_box, form_line, col_label, instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_7",
    type="money",
    mode="calculated",
    provides="long_term_capital_losses_applied_against_installment_sales_col_f",
)
def long_term_capital_losses_applied_against_installment_sales_col_f(context):
    l14_is_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_32",
        type="boolean",
    )
    l14_amount = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_33",
        type="money",
        blank="zero",
    )
    col_a_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_2",
        type="money",
        blank="zero",
    )
    col_b_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_3",
        type="money",
        blank="zero",
    )
    col_c_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_5",
        type="money",
        blank="zero",
    )
    col_d_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_6",
        type="money",
        blank="zero",
    )
    col_e_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_2",
        type="money",
        blank="zero",
    )
    col_f_line_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_3",
        type="money",
        blank="zero",
    )
    form_line = embedded("Long-term capital losses applied against long-term")
    col_label = embedded("F. Held more")
    instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "beginning with the highest tax rate and applying any\nremaining loss against the next highest tax rate. For example, a 5.0% loss\nis first applied to 5% gains, any remaining loss is applied to 4% gains, any\nremaining loss is applied against 3% gains, any remaining loss is applied\nagainst 2% gains, any loss remaining is applied against 1% gains, then any\nremaining loss is applied against 0% gains. Report such losses in Schedule\nD-IS, Part 2, line 2, columns A through F.",
    )
    cap_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: The amount entered in Schedule D-IS, Part 2, line 2, columns A\nthrough F, considered as a positive amount, cannot exceed the amount",
    )
    if not l14_is_loss or l14_amount <= 0:
        return no_value(evidence=[form_line, col_label, instr, cap_instr])
    applied_a = min(max(dollars(0), col_a_line_1), l14_amount)
    remaining_after_a = max(dollars(0), l14_amount - applied_a)
    applied_b = min(max(dollars(0), col_b_line_1), remaining_after_a)
    remaining_after_b = max(dollars(0), remaining_after_a - applied_b)
    applied_c = min(max(dollars(0), col_c_line_1), remaining_after_b)
    remaining_after_c = max(dollars(0), remaining_after_b - applied_c)
    applied_d = min(max(dollars(0), col_d_line_1), remaining_after_c)
    remaining_after_d = max(dollars(0), remaining_after_c - applied_d)
    applied_e = min(max(dollars(0), col_e_line_1), remaining_after_d)
    remaining_after_e = max(dollars(0), remaining_after_d - applied_e)
    applied_f = min(max(dollars(0), col_f_line_1), remaining_after_e)
    if applied_f > 0:
        return value(applied_f, evidence=[form_line, col_label, instr, cap_instr])
    return no_value(evidence=[form_line, col_label, instr, cap_instr])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_8', type='money', mode='calculated', provides='subtotal_combine_line_1_and_line_2_col_e')
def subtotal_combine_line_1_and_line_2_col_e(context):
    l1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_2', type='money', blank='zero')
    l2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_5', type='money', blank='zero')
    subtotal = max(dollars(0), l1 - l2)
    evidence = [embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column E\nwith line 2, column E and enter the result in line 3, column E. Not less than\n“0.”')]
    return value(subtotal, evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column E\nwith line 2, column E and enter the result in line 3, column E. Not less than\n“0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_9', type='money', mode='calculated', provides='subtotal_combine_line_1_and_line_2_col_f')
def subtotal_combine_line_1_and_line_2_col_f(context):
    l1 = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_3', type='money', blank='zero')
    l2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_7', type='money', blank='zero')
    subtotal = max(dollars(0), l1 - l2)
    evidence = [embedded('F. Held more'), embedded('than six years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column F with line 2, column F and enter the result in\nline 3, column F. Not less than “0.')]
    return value(subtotal, evidence=[embedded('F. Held more'), embedded('than six years'), embedded('3 Subtotal. Combine line 1 and line 2. See instructions. . . . . . . . . 3'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Combine line 1, column F with line 2, column F and enter the result in\nline 3, column F. Not less than “0.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_10', type='money', mode='calculated', provides='short_term_capital_losses_applied_against_installment_sales_col_e')
def short_term_capital_losses_applied_against_installment_sales_col_e(context):
    evidence = [embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')]
    b21 = semantic_value(context, 'available_short_term_losses', type='money', blank='zero')
    b21_loss = semantic_value(context, 'available_short_term_losses_is_loss', type='boolean')
    if not b21_loss or b21 == 0:
        return no_value(evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l16_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean')
    l17 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_37', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l16_loss else l17
    available_loss = max(dollars(0), b21 - used_in_part_1)
    loss_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', blank='zero')
    loss_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_11', type='money', blank='zero')
    loss_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_13', type='money', blank='zero')
    loss_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_14', type='money', blank='zero')
    remaining_loss = max(dollars(0), available_loss - loss_a - loss_b - loss_c - loss_d)
    if remaining_loss == 0:
        return no_value(evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l3_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_8', type='money', blank='zero')
    if l3_e == 0:
        return no_value(evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    loss_e = min(l3_e, remaining_loss)
    if loss_e > 0:
        return value(loss_e, evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    return no_value(evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_11', type='money', mode='calculated', provides='short_term_capital_losses_applied_against_installment_sales_col_f')
def short_term_capital_losses_applied_against_installment_sales_col_f(context):
    evidence = [embedded('F. Held more'), embedded('than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')]
    b21 = semantic_value(context, 'available_short_term_losses', type='money', blank='zero')
    b21_loss = semantic_value(context, 'available_short_term_losses_is_loss', type='boolean')
    if not b21_loss or b21 == 0:
        return no_value(evidence=[embedded('F. Held more'), embedded('than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l16_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_35', type='boolean')
    l17 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_37', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l16_loss else l17
    available_loss = max(dollars(0), b21 - used_in_part_1)
    loss_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_10', type='money', blank='zero')
    loss_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_11', type='money', blank='zero')
    loss_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_13', type='money', blank='zero')
    loss_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_14', type='money', blank='zero')
    loss_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_10', type='money', blank='zero')
    remaining_loss = max(dollars(0), available_loss - loss_a - loss_b - loss_c - loss_d - loss_e)
    if remaining_loss == 0:
        return no_value(evidence=[embedded('F. Held more'), embedded('than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    l3_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_9', type='money', blank='zero')
    if l3_f == 0:
        return no_value(evidence=[embedded('F. Held more'), embedded('than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    loss_f = min(l3_f, remaining_loss)
    if loss_f > 0:
        return value(loss_f, evidence=[embedded('F. Held more'), embedded('than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])
    return no_value(evidence=[embedded('F. Held more'), embedded('than six years'), embedded('4 Short-term capital losses applied against long-term'), embedded('installment sales. See instructions. . . . . . . . . . . . . . . . . 4'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter all losses as positive amounts in\nSchedule D-IS, Part 2, line 4, columns A through F.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_12', type='money', mode='calculated', provides='subtotal_subtract_line_4_from_line_3_col_e')
def subtotal_subtract_line_4_from_line_3_col_e(context):
    line_3_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_8', type='money', blank='zero')
    line_4_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_10', type='money', blank='zero')
    subtotal = max(dollars(0), line_3_e - line_4_e)
    evidence = [embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_13', type='money', mode='calculated', provides='subtotal_subtract_line_4_from_line_3_col_f')
def subtotal_subtract_line_4_from_line_3_col_f(context):
    line_3_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_9', type='money', blank='zero')
    line_4_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_11', type='money', blank='zero')
    subtotal = max(dollars(0), line_3_f - line_4_f)
    evidence = [embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')]
    return value(subtotal, evidence=[embedded('5 Subtotal. subtract line 4 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . . 5'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 4 from line 3. Not less than “0.”')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_14', type='money', mode='calculated', provides='allowable_deductions_from_trade_or_business_col_e')
def allowable_deductions_from_trade_or_business_col_e(context):
    evidence = [embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')]
    c2 = semantic_value(context, 'allowable_deduction_against_long_term_capital_gains', type='money')
    if c2 is None:
        c2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money')
    if c2 is None or c2 == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l20_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_41', type='boolean')
    l20 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_42', type='money', blank='zero')
    l21 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l20_is_loss or l20 == 0 else min(l20, l21)
    available_deduction = max(dollars(0), c2 - used_in_part_1)
    deduction_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_14', type='money', blank='zero')
    deduction_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_15', type='money', blank='zero')
    deduction_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_17', type='money', blank='zero')
    deduction_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_18', type='money', blank='zero')
    remaining_deduction = max(dollars(0), available_deduction - deduction_a - deduction_b - deduction_c - deduction_d)
    if remaining_deduction == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l5_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_12', type='money', blank='zero')
    if l5_e == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    deduction_e = min(l5_e, remaining_deduction)
    if deduction_e > 0:
        return value(deduction_e, evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('E. Held more than five years'), embedded('but not more than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_15', type='money', mode='calculated', provides='allowable_deductions_from_trade_or_business_col_f')
def allowable_deductions_from_trade_or_business_col_f(context):
    evidence = [embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')]
    c2 = semantic_value(context, 'allowable_deduction_against_long_term_capital_gains', type='money')
    if c2 is None:
        c2 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money')
    if c2 is None or c2 == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l20_is_loss = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_41', type='boolean')
    l20 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_42', type='money', blank='zero')
    l21 = field(context, 'ma.source_documents.2025_schedule_d_is.page_1.field_43', type='money', blank='zero')
    used_in_part_1 = dollars(0) if l20_is_loss or l20 == 0 else min(l20, l21)
    available_deduction = max(dollars(0), c2 - used_in_part_1)
    deduction_a = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_14', type='money', blank='zero')
    deduction_b = field(context, 'ma.source_documents.2025_schedule_d_is.page_2.field_15', type='money', blank='zero')
    deduction_c = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_17', type='money', blank='zero')
    deduction_d = field(context, 'ma.source_documents.2025_schedule_d_is.page_3.field_18', type='money', blank='zero')
    deduction_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_14', type='money', blank='zero')
    remaining_deduction = max(dollars(0), available_deduction - deduction_a - deduction_b - deduction_c - deduction_d - deduction_e)
    if remaining_deduction == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    l5_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_13', type='money', blank='zero')
    if l5_f == 0:
        return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    deduction_f = min(l5_f, remaining_deduction)
    if deduction_f > 0:
        return value(deduction_f, evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])
    return no_value(evidence=[embedded('6 Allowable deductions from your trade or business'), embedded('(from Schedule C-2). See instructions. . . . . . . . . . . . . . . . . . . . . . . . 6'), embedded('F. Held more'), embedded('than six years'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Enter in line 6 the\nappropriate amount from Schedule C-2.')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_16",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_6_from_line_5_col_e",
)
def subtotal_subtract_line_6_from_line_5_col_e(context):
    line_5_e = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_12",
        type="money",
        blank="zero",
    )
    line_6_e = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_14",
        type="money",
        blank="zero",
    )
    subtotal = max(dollars(0), line_5_e - line_6_e)
    form_line = embedded(
        "7 Subtotal. Subtract line 6 from line 5. Not less than “0”. . . . . . . . . 7"
    )
    col_header_1 = embedded("E. Held more than five years")
    col_header_2 = embedded("but not more than six years")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Subtract line 6 from line 5. Not less than “0.”",
    )
    return value(subtotal, evidence=[form_line, col_header_1, col_header_2, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_17",
    type="money",
    mode="calculated",
    provides="subtotal_subtract_line_6_from_line_5_col_f",
)
def subtotal_subtract_line_6_from_line_5_col_f(context):
    line_5_f = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_13",
        type="money",
        blank="zero",
    )
    line_6_f = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_15",
        type="money",
        blank="zero",
    )
    subtotal = max(dollars(0), line_5_f - line_6_f)
    form_line = embedded(
        "7 Subtotal. Subtract line 6 from line 5. Not less than “0”. . . . . . . . . 7"
    )
    col_header_1 = embedded("F. Held more")
    col_header_2 = embedded("than six years")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Subtract line 6 from line 5. Not less than “0.”",
    )
    return value(subtotal, evidence=[form_line, col_header_1, col_header_2, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_18",
    type="money",
    mode="calculated",
    provides="excess_exemptions_col_e",
)
def excess_exemptions_col_e(context):
    form_line_1 = embedded(
        "8 Excess exemptions (only if single, head of household or married"
    )
    form_line_2 = embedded(
        "filing jointly). See instructions . . . . . . . . . . . . . . . . . . . . . . 8"
    )
    col_header_1 = embedded("E. Held more than five years")
    col_header_2 = embedded("but not more than six years")
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: This deduction is only allowed for taxpayers filing either Form 1or\nForm 1-NR/PY. Taxpayer filing Forms 2 or 3M are NOT eligible for this\ndeduction.",
    )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(
                evidence=[form_line_1, form_line_2, col_header_1, col_header_2, elig_instr]
            )
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
        )
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    used_part_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    used_col_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_18",
        type="money",
        blank="zero",
    )
    used_col_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_19",
        type="money",
        blank="zero",
    )
    used_col_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_21",
        type="money",
        blank="zero",
    )
    used_col_d = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_22",
        type="money",
        blank="zero",
    )
    available_ee = max(
        dollars(0),
        remaining_ee - used_part_1 - used_col_a - used_col_b - used_col_c - used_col_d,
    )
    line_7_e = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_16",
        type="money",
        blank="zero",
    )
    applied_e = min(line_7_e, available_ee)
    if applied_e > 0:
        return value(
            applied_e,
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr],
        )
    return no_value(
        evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_4.field_19",
    type="money",
    mode="calculated",
    provides="excess_exemptions_col_f",
)
def excess_exemptions_col_f(context):
    form_line_1 = embedded(
        "8 Excess exemptions (only if single, head of household or married"
    )
    form_line_2 = embedded(
        "filing jointly). See instructions . . . . . . . . . . . . . . . . . . . . . . 8"
    )
    col_header_1 = embedded("F. Held more")
    col_header_2 = embedded("than six years")
    ws_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Complete a pro-forma version of the Excess Exemption Worksheet found in\nthe 2025 Form 1 Instructions booklet.",
    )
    elig_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0004",
        "Note: This deduction is only allowed for taxpayers filing either Form 1or\nForm 1-NR/PY. Taxpayer filing Forms 2 or 3M are NOT eligible for this\ndeduction.",
    )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    if form1_exemptions is not None and form1_income is not None:
        exemptions = form1_exemptions
        income_after_deductions = form1_income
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
    else:
        nrpy_exemptions = semantic_value(
            context,
            "allowable_exemptions",
            type="money",
        )
        nrpy_income = semantic_value(
            context,
            "income_after_deductions_5_percent",
            type="money",
        )
        if nrpy_exemptions is not None and nrpy_income is not None:
            exemptions = nrpy_exemptions
            income_after_deductions = nrpy_income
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
        else:
            return no_value(
                evidence=[form_line_1, form_line_2, col_header_1, col_header_2, elig_instr]
            )
    if status not in ("single", "head_of_household", "married_filing_jointly"):
        return no_value(
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
        )
    total_excess = max(dollars(0), exemptions - income_after_deductions)
    sch_b_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    remaining_ee = max(dollars(0), total_excess - sch_b_36)
    used_part_1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_45",
        type="money",
        blank="zero",
    )
    used_col_a = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_18",
        type="money",
        blank="zero",
    )
    used_col_b = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_19",
        type="money",
        blank="zero",
    )
    used_col_c = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_21",
        type="money",
        blank="zero",
    )
    used_col_d = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_22",
        type="money",
        blank="zero",
    )
    used_col_e = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_18",
        type="money",
        blank="zero",
    )
    available_ee = max(
        dollars(0),
        remaining_ee
        - used_part_1
        - used_col_a
        - used_col_b
        - used_col_c
        - used_col_d
        - used_col_e,
    )
    line_7_f = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_17",
        type="money",
        blank="zero",
    )
    applied_f = min(line_7_f, available_ee)
    if applied_f > 0:
        return value(
            applied_f,
            evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr],
        )
    return no_value(
        evidence=[form_line_1, form_line_2, col_header_1, col_header_2, ws_instr]
    )

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_20', type='money', mode='calculated', provides='taxable_long_term_capital_gains_col_e')
def taxable_long_term_capital_gains_col_e(context):
    line_7_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_16', type='money', blank='zero')
    line_8_e = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_18', type='money', blank='zero')
    result = max(dollars(0), line_7_e - line_8_e)
    evidence = [embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')]
    return value(result, evidence=[embedded('E. Held more than five years'), embedded('but not more than six years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_4.field_21', type='money', mode='calculated', provides='taxable_long_term_capital_gains_col_f')
def taxable_long_term_capital_gains_col_f(context):
    line_7_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_17', type='money', blank='zero')
    line_8_f = field(context, 'ma.source_documents.2025_schedule_d_is.page_4.field_19', type='money', blank='zero')
    result = max(dollars(0), line_7_f - line_8_f)
    evidence = [embedded('F. Held more'), embedded('than six years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')]
    return value(result, evidence=[embedded('F. Held more'), embedded('than six years'), embedded('9 Taxable long-term capital gains. Subtract line 8 from line 7.'), instruction('ma.source_documents.2025_schedule_d_is_instructions.section_0004', 'Subtract line 8 from line 7. Not less than “0.” Enter result here and on\nSchedule D-IS, Part 3, line 26, column 1.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_5.field_1', type='text', mode='copied')
def schedule_d_is_page_5_taxpayer_first_name(context):
    val = fact(context, 'taxpayer_first_name', type='text', label='First name')
    if val is None:
        return no_value(evidence=[embedded('FIRST NAME')])
    return value(val, evidence=[embedded('FIRST NAME')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_5.field_2', type='text', mode='copied')
def schedule_d_is_page_5_taxpayer_middle_initial(context):
    val = fact(context, 'taxpayer_middle_initial', type='text', label='Middle initial')
    if val is None:
        return no_value(evidence=[embedded('M.I.')])
    return value(val, evidence=[embedded('M.I.')])

@field_rule(target='ma.source_documents.2025_schedule_d_is.page_5.field_3', type='text', mode='copied')
def schedule_d_is_page_5_taxpayer_last_name(context):
    val = fact(context, 'taxpayer_last_name', type='text', label='Last name')
    if val is None:
        return no_value(evidence=[embedded('LAST NAME')])
    return value(val, evidence=[embedded('LAST NAME')])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_4",
    type="text",
    mode="copied",
)
def schedule_d_is_page_5_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    if val is None:
        return no_value(evidence=[embedded("SOCIAL SECURITY NUMBER")])
    return value(val, evidence=[embedded("SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_5",
    type="money",
    mode="copied",
)
def part_3_line_26a_col_1_taxable_long_term_capital_gains(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_48",
        type="money",
    )
    form_line_1 = embedded(
        "26 A. Enter in col. 1 the amount from Schedule D-IS, Part 1, line"
    )
    form_line_2 = embedded(
        "26. Multiply by 0.05. Enter result in col. 2. Note: If choosing"
    )
    col_label = embedded("col. 1")
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26 and\nSchedule D-IS, Part 3, lines 26 and 27 and enter the amount from line 20 in\nSchedule D-IS, Part 3, line 28.",
    )
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 26A, column 1 the amount from Schedule D-IS, Part 1, line 26.",
    )
    if l20_loss is True:
        return no_value(evidence=[form_line_1, form_line_2, col_label, omit_instr])
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_6",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_line_26a",
)
def tax_on_long_term_capital_gains_line_26a(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_5",
        type="money",
    )
    form_line_1 = embedded(
        "26. Multiply by 0.05. Enter result in col. 2. Note: If choosing"
    )
    form_line_2 = embedded(
        "the optional 5.85% tax rate, multiply line 26 by .0585. . . . . . . . 26A"
    )
    col_label = embedded("col. 2")
    std_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply the amount by .05 (5%) and enter the result in column 2.",
    )
    opt_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "If choosing the optional 5.85%\ntax rate, multiply line 24 by .0585 and fill in the oval on Form 1, line 22.",
    )
    if col1 is None:
        return no_value(
            evidence=[form_line_1, form_line_2, col_label, std_instr, opt_instr]
        )
    form1_exemptions = semantic_value(
        context,
        "return.exemptions.total",
        type="money",
    )
    form1_income = semantic_value(
        context,
        "return.total_5_percent_income_after_deductions",
        type="money",
    )
    nrpy_exemptions = semantic_value(
        context,
        "allowable_exemptions",
        type="money",
    )
    nrpy_income = semantic_value(
        context,
        "income_after_deductions_5_percent",
        type="money",
    )
    form1_active = form1_exemptions is not None or form1_income is not None
    nrpy_active = nrpy_exemptions is not None or nrpy_income is not None
    if nrpy_active and not form1_active:
        optional_rate_elected = fact(
            context,
            "opt_for_optional_5_85_tax_rate",
            type="boolean",
            label="Choose optional 5.85% tax rate",
        )
    else:
        optional_rate_elected = fact(
            context,
            "return.is_optional_5_85_tax_rate_elected",
            type="boolean",
            label="Choose optional 5.85% tax rate",
        )
    if optional_rate_elected is True:
        return value(
            round_cents(col1 * 0.0585),
            evidence=[form_line_1, form_line_2, col_label, std_instr, opt_instr],
        )
    return value(
        round_cents(col1 * 0.05),
        evidence=[form_line_1, form_line_2, col_label, std_instr, opt_instr],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_7",
    type="money",
    mode="copied",
)
def part_3_line_26b_col_1_qualified_small_business_stock_gain(context):
    l20_loss = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_41",
        type="boolean",
    )
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_1.field_47",
        type="money",
    )
    form_line_1 = embedded("B. Enter in col. 1 the amount of qualified small business")
    form_line_2 = embedded(
        "stock gain from Schedule D-IS, Part 1, line 25. Multiply by .03."
    )
    col_label = embedded("col. 1")
    omit_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
        "If Schedule D-IS, Part 1, line 20 is a loss, omit lines 21 through 26 and\nSchedule D-IS, Part 3, lines 26 and 27 and enter the amount from line 20 in\nSchedule D-IS, Part 3, line 28.",
    )
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in\nline 26B, column 1 the amount from Schedule D-IS, Part 1 line 25.",
    )
    if l20_loss is True:
        return no_value(evidence=[form_line_1, form_line_2, col_label, omit_instr])
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_8",
    type="money",
    mode="calculated",
    provides="tax_on_qualified_small_business_stock_gain_line_26b",
)
def tax_on_qualified_small_business_stock_gain_line_26b(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_7",
        type="money",
    )
    form_line_1 = embedded(
        "stock gain from Schedule D-IS, Part 1, line 25. Multiply by .03."
    )
    form_line_2 = embedded(
        "Enter result in col. 2. . . . . . . . . . . . . . . . . . . . . 26B"
    )
    col_label = embedded("col. 2")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply\nthe amount by .03 (3%) and enter the result in column 2.",
    )
    if col1 is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, calc_instr])
    return value(
        round_cents(col1 * 0.03),
        evidence=[form_line_1, form_line_2, col_label, calc_instr],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_9",
    type="money",
    mode="copied",
)
def part_3_line_26c_col_1_taxable_long_term_capital_gains_col_a(context):
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_20",
        type="money",
    )
    form_line_1 = embedded("C. Enter in col. 1 the amount from Schedule D-IS, Part 2,")
    form_line_2 = embedded(
        "line 9, col. A. Multiply by .05. Enter result in col. 2. . . . . . . . . . . . . . . . 26C"
    )
    col_label = embedded("col. 1")
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 26C,\ncolumn 1 the amount from Schedule D-IS, Part 2, line 9, column A.",
    )
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_10",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_col_a_line_26c",
)
def tax_on_long_term_capital_gains_col_a_line_26c(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_9",
        type="money",
    )
    form_line = embedded(
        "line 9, col. A. Multiply by .05. Enter result in col. 2. . . . . . . . . . . . . . . . 26C"
    )
    col_label = embedded("col. 2")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply\nthe amount by .05 (5%) and enter the result in column 2.",
    )
    if col1 is None:
        return no_value(evidence=[form_line, col_label, calc_instr])
    return value(round_cents(col1 * 0.05), evidence=[form_line, col_label, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_11",
    type="money",
    mode="copied",
)
def part_3_line_26d_col_1_taxable_long_term_capital_gains_col_b(context):
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_2.field_21",
        type="money",
    )
    form_line_1 = embedded("D. Enter in col. 1 the amount from Schedule D-IS, Part 2,")
    form_line_2 = embedded(
        "line 9, col. B. Multiply by .04. Enter result in col. 2. . . . . . . . . . . . . . . . 26D"
    )
    col_label = embedded("col. 1")
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 26D,\ncolumn 1 the amount from Schedule D-IS, Part 2, line 9, column B.",
    )
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_12",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_col_b_line_26d",
)
def tax_on_long_term_capital_gains_col_b_line_26d(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_11",
        type="money",
    )
    rate_label = embedded("× .04")
    col_label = embedded("col. 2")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply\nthe amount by .04 (4%) and enter the result in column 2.",
    )
    if col1 is None:
        return no_value(evidence=[rate_label, col_label, calc_instr])
    return value(round_cents(col1 * 0.04), evidence=[rate_label, col_label, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_13",
    type="money",
    mode="copied",
)
def part_3_line_26e_col_1_taxable_long_term_capital_gains_col_c(context):
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_23",
        type="money",
    )
    form_line_1 = embedded("E. Enter in col. 1 the amount from Schedule D-IS, Part 2,")
    form_line_2 = embedded(
        "line 9, col. C. Multiply by .03. Enter result in col. 2 . . . . . . . . . . . . . . . 26E"
    )
    col_label = embedded("col. 1")
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 26E,\ncolumn 1 the amount from Schedule D-IS, Part 2, line 9, column C.",
    )
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_14",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_col_c_line_26e",
)
def tax_on_long_term_capital_gains_col_c_line_26e(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_13",
        type="money",
    )
    rate_label = embedded("× .03")
    col_label = embedded("col. 2")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply\nthe amount by .03 (3%) and enter the result in column 2.",
    )
    if col1 is None:
        return no_value(evidence=[rate_label, col_label, calc_instr])
    return value(round_cents(col1 * 0.03), evidence=[rate_label, col_label, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_15",
    type="money",
    mode="copied",
)
def part_3_line_26f_col_1_taxable_long_term_capital_gains_col_d(context):
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_3.field_24",
        type="money",
    )
    form_line_1 = embedded("F. Enter in col. 1 the amount from Schedule D-IS, Part 2,")
    form_line_2 = embedded(
        "line 9, col. D. Multiply by .02. Enter result in col. 2 . . . . . . . . . . . . . . . 26F"
    )
    col_label = embedded("col. 1")
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 26F,\ncolumn 1 the amount from Schedule D-IS, Part 2, line 9, column D.",
    )
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_16",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_col_d_line_26f",
)
def tax_on_long_term_capital_gains_col_d_line_26f(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_15",
        type="money",
    )
    rate_label = embedded("× .02")
    col_label = embedded("col. 2")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply\nthe amount by .02 (2%) and enter the result in column 2.",
    )
    if col1 is None:
        return no_value(evidence=[rate_label, col_label, calc_instr])
    return value(round_cents(col1 * 0.02), evidence=[rate_label, col_label, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_17",
    type="money",
    mode="copied",
)
def part_3_line_26g_col_1_taxable_long_term_capital_gains_col_e(context):
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_20",
        type="money",
    )
    form_line_1 = embedded("G. Enter in col. 1 the amount from Schedule D-IS, Part 2,")
    form_line_2 = embedded(
        "line 9, col. E. Multiply by .01. Enter result in col. 2. . . . . . . . . . . . . . . . 26G"
    )
    col_label = embedded("col. 1")
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 26G,\ncolumn 1 the amount from Schedule D-IS, Part 2, line 9, column E.",
    )
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_18",
    type="money",
    mode="calculated",
    provides="tax_on_long_term_capital_gains_col_e_line_26g",
)
def tax_on_long_term_capital_gains_col_e_line_26g(context):
    col1 = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_5.field_17",
        type="money",
    )
    rate_label = embedded("× .01")
    col_label = embedded("col. 2")
    calc_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Multiply\nthe amount by .01 (1%) and enter the result in column 2.",
    )
    if col1 is None:
        return no_value(evidence=[rate_label, col_label, calc_instr])
    return value(round_cents(col1 * 0.01), evidence=[rate_label, col_label, calc_instr])


@field_rule(
    target="ma.source_documents.2025_schedule_d_is.page_5.field_19",
    type="money",
    mode="copied",
)
def part_3_line_26h_col_1_taxable_long_term_capital_gains_col_f(context):
    val = field(
        context,
        "ma.source_documents.2025_schedule_d_is.page_4.field_21",
        type="money",
    )
    form_line_1 = embedded("H. Enter in col. 1 the amount from Schedule D-IS, Part 2,")
    form_line_2 = embedded(
        "line 9, col. F. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 26H"
    )
    col_label = embedded("col. 1")
    copy_instr = instruction(
        "ma.source_documents.2025_schedule_d_is_instructions.section_0005",
        "Enter in line 24H,\ncolumn 1 the amount from Schedule D-IS, Part 2, line 9, column F.",
    )
    if val is None:
        return no_value(evidence=[form_line_1, form_line_2, col_label, copy_instr])
    return value(val, evidence=[form_line_1, form_line_2, col_label, copy_instr])

@field_rule(target="ma.source_documents.2025_schedule_d_is.page_5.field_20", type="money", mode="calculated", provides="total_tax_on_long_term_capital_gains")
def schedule_d_is_line_27_total_tax(context):
    a = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_6", type="money", blank="zero")
    b = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_8", type="money", blank="zero")
    c = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_10", type="money", blank="zero")
    d = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_12", type="money", blank="zero")
    e = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_14", type="money", blank="zero")
    f = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_16", type="money", blank="zero")
    g = field(context, "ma.source_documents.2025_schedule_d_is.page_5.field_18", type="money", blank="zero")
    total = a + b + c + d + e + f + g
    return value(total, evidence=[
        embedded("27 Total tax on long-term capital gains. Add lines 26A, 26B, 26C, 26D, 26E, 26F and 26G of col. 2. Enter result"),
        instruction("ma.source_documents.2025_schedule_d_is_instructions.section_0005", "Add lines 26A, 26B, 26C, 26D, 26E, 26F and 26G of Schedule D-IS, Part 3,\ncolumn 2 and enter the result here and on Form 1, line 24; Form 1-NR/PY,\nline 28; or Form 3M, line 7."),
    ])


@field_rule(target="ma.source_documents.2025_schedule_d_is.page_5.field_21", type="boolean", mode="copied")
def schedule_d_is_line_28_loss_indicator(context):
    l20_loss = field(context, "ma.source_documents.2025_schedule_d_is.page_1.field_41", type="boolean")
    ev = instruction("ma.source_documents.2025_schedule_d_is_instructions.section_0005", "Enter the amount from Schedule D-IS, Part 1, line 20, only if it is a loss.")
    if l20_loss:
        return value(True, evidence=[ev, embedded("28 If showing a loss, mark an X in box at left")])
    return value(False, evidence=[ev])


@field_rule(target="ma.source_documents.2025_schedule_d_is.page_5.field_22", type="money", mode="copied")
def schedule_d_is_line_28_available_losses(context):
    l20_loss = field(context, "ma.source_documents.2025_schedule_d_is.page_1.field_41", type="boolean")
    ev = instruction("ma.source_documents.2025_schedule_d_is_instructions.section_0005", "Enter the amount from Schedule D-IS, Part 1, line 20, only if it is a loss.")
    if not l20_loss:
        return no_value(evidence=[ev])
    l20 = field(context, "ma.source_documents.2025_schedule_d_is.page_1.field_42", type="money")
    if l20 is None:
        return no_value(evidence=[ev])
    return value(l20, evidence=[ev, embedded("28 Available losses for carryover. Enter the amount from Schedule D-IS, Part 1, line 20, only if it is a loss.")])
