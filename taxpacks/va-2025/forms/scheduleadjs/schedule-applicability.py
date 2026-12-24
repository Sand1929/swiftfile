@decision_rule(target="va.scheduleadjs", kind="schedule")
def schedule_adjs_requirement(context):
    adj_760_additions_cite = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "Schedule ADJ, use the supplemental Schedule ADJS",
    )
    adj_760_subtractions_cite = instruction(
        "va.source_documents.2025_form_760_instructions.section_0007",
        "Schedule ADJ, use the supplemental Schedule ADJS",
    )
    adj_760_deductions_cite = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Schedule ADJ, use the supplemental Schedule ADJS",
    )
    adj_763_subtractions_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0002",
        "If you have more than 3 subtractions, use the supplemental",
    )
    adj_763_deductions_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0003",
        "3 deductions on Lines 8a-8c of Schedule 763 ADJ, use",
    )

    part_year_vagi = semantic_value(
        context,
        "part_year_virginia_adjusted_gross_income",
        type="money",
    )
    spouse_part_year_vagi = semantic_value(
        context,
        "spouse_virginia_adjusted_gross_income",
        type="money",
    )
    if part_year_vagi is not None or spouse_part_year_vagi is not None:
        return outcome(
            "not_applicable",
            reason="Form 760PY part-year resident filers use Schedule PY ADJS rather than Schedule ADJS, which applies only to Schedule ADJ (Form 760) and Schedule 763 ADJ (Form 763).",
            evidence=[
                adj_760_additions_cite,
                adj_760_subtractions_cite,
                adj_760_deductions_cite,
                adj_763_subtractions_cite,
                adj_763_deductions_cite,
            ],
        )

    adjs_used_760 = semantic_value(
        context,
        "schedule_adj_schedule_adjs_used",
        type="boolean",
    )
    adjs_attached_763 = semantic_value(
        context,
        "schedule_adjs_attached",
        type="boolean",
    )

    if adjs_used_760 is not None and adjs_used_760:
        return outcome(
            "required",
            reason="Schedule ADJ indicates supplemental Schedule ADJS is used for Form 760, so Schedule ADJS must be enclosed with your return.",
            evidence=[
                adj_760_additions_cite,
                adj_760_subtractions_cite,
                adj_760_deductions_cite,
            ],
        )

    if adjs_attached_763 is not None and adjs_attached_763:
        return outcome(
            "required",
            reason="Schedule 763 ADJ indicates supplemental Schedule ADJS is used for Form 763, so Schedule ADJS must be enclosed with your return.",
            evidence=[adj_763_subtractions_cite, adj_763_deductions_cite],
        )

    zero = dollars(0)
    add_1 = fact(context, "schedule_adjs.additions.addition_1.amount", type="money", label="Addition 1 dollar amount") or zero
    add_2 = fact(context, "schedule_adjs.additions.addition_2.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_3 = fact(context, "schedule_adjs.additions.addition_3.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_4 = fact(context, "schedule_adjs.additions.addition_4.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_5 = fact(context, "schedule_adjs.additions.addition_5.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_6 = fact(context, "schedule_adjs.additions.addition_6.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_7 = fact(context, "schedule_adjs.additions.addition_7.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_8 = fact(context, "schedule_adjs.additions.addition_8.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_9 = fact(context, "schedule_adjs.additions.addition_9.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero
    add_10 = fact(context, "schedule_adjs.additions.addition_10.amount", type="money", label="Additions to Federal Adjusted Gross Income - Dollar Amount") or zero

    sub_1 = fact(context, "schedule_adjs.subtractions.subtraction_1.amount", type="money", label="Subtraction 1 dollar amount") or zero
    sub_2 = fact(context, "schedule_adjs.subtractions.subtraction_2.amount", type="money", label="Subtraction 2 dollar amount") or zero
    sub_3 = fact(context, "schedule_adjs.subtractions.subtraction_3.amount", type="money", label="Subtraction 3 dollar amount") or zero
    sub_4 = fact(context, "schedule_adjs.subtractions.subtraction_4.amount", type="money", label="Subtraction 4 dollar amount") or zero
    sub_5 = fact(context, "schedule_adjs.subtractions.subtraction_5.amount", type="money", label="Subtraction 5 dollar amount") or zero
    sub_6 = fact(context, "schedule_adjs.subtractions.subtraction_6.amount", type="money", label="Subtraction 6 dollar amount") or zero
    sub_7 = fact(context, "schedule_adjs.subtractions.subtraction_7.amount", type="money", label="Subtraction 7 dollar amount") or zero
    sub_8 = fact(context, "schedule_adjs.subtractions.subtraction_8.amount", type="money", label="Subtraction 8 dollar amount") or zero
    sub_9 = fact(context, "schedule_adjs.subtractions.subtraction_9.amount", type="money", label="Subtraction 9 dollar amount") or zero
    sub_10 = fact(context, "schedule_adjs.subtractions.subtraction_10.amount", type="money", label="Subtraction 10 dollar amount") or zero

    ded_1 = fact(context, "schedule_adjs.deductions.deduction_1.amount", type="money", label="Deduction 1 dollar amount") or zero
    ded_2 = fact(context, "schedule_adjs.deductions.deduction_2.amount", type="money", label="Deduction 2 dollar amount") or zero
    ded_3 = fact(context, "schedule_adjs.deductions.deduction_3.amount", type="money", label="Deduction 3 dollar amount") or zero
    ded_4 = fact(context, "schedule_adjs.deductions.deduction_4.amount", type="money", label="Deduction 4 dollar amount") or zero
    ded_5 = fact(context, "schedule_adjs.deductions.deduction_5.amount", type="money", label="Deduction 5 dollar amount") or zero
    ded_6 = fact(context, "schedule_adjs.deductions.deduction_6.amount", type="money", label="Deduction 6 dollar amount") or zero
    ded_7 = fact(context, "schedule_adjs.deductions.deduction_7.amount", type="money", label="Deduction 7 dollar amount") or zero
    ded_8 = fact(context, "schedule_adjs.deductions.deduction_8.amount", type="money", label="Deduction 8 dollar amount") or zero
    ded_9 = fact(context, "schedule_adjs.deductions.deduction_9.amount", type="money", label="Deduction 9 dollar amount") or zero
    ded_10 = fact(context, "schedule_adjs.deductions.deduction_10.amount", type="money", label="Deduction 10 dollar amount") or zero

    loss_1 = fact(context, "schedule_adjs.deductions.deduction_1.is_loss", type="boolean", label="Deduction 1 is a loss")
    loss_2 = fact(context, "schedule_adjs.deductions.deduction_2.is_loss", type="boolean", label="Deduction 2 is a loss")
    loss_3 = fact(context, "schedule_adjs.deductions.deduction_3.is_loss", type="boolean", label="Deduction 3 is a loss")
    loss_4 = fact(context, "schedule_adjs.deductions.deduction_4.is_loss", type="boolean", label="Deduction 4 is a loss")
    loss_5 = fact(context, "schedule_adjs.deductions.deduction_5.is_loss", type="boolean", label="Deduction 5 is a loss")
    loss_6 = fact(context, "schedule_adjs.deductions.deduction_6.is_loss", type="boolean", label="Deduction 6 is a loss")
    loss_7 = fact(context, "schedule_adjs.deductions.deduction_7.is_loss", type="boolean", label="Deduction 7 is a loss")
    loss_8 = fact(context, "schedule_adjs.deductions.deduction_8.is_loss", type="boolean", label="Deduction 8 is a loss")
    loss_9 = fact(context, "schedule_adjs.deductions.deduction_9.is_loss", type="boolean", label="Deduction 9 is a loss")
    loss_10 = fact(context, "schedule_adjs.deductions.deduction_10.is_loss", type="boolean", label="Deduction 10 is a loss")

    has_additions = (
        add_1 != zero or add_2 != zero or add_3 != zero or add_4 != zero or add_5 != zero
        or add_6 != zero or add_7 != zero or add_8 != zero or add_9 != zero or add_10 != zero
    )
    has_subtractions = (
        sub_1 != zero or sub_2 != zero or sub_3 != zero or sub_4 != zero or sub_5 != zero
        or sub_6 != zero or sub_7 != zero or sub_8 != zero or sub_9 != zero or sub_10 != zero
    )
    has_deductions = (
        ded_1 != zero or ded_2 != zero or ded_3 != zero or ded_4 != zero or ded_5 != zero
        or ded_6 != zero or ded_7 != zero or ded_8 != zero or ded_9 != zero or ded_10 != zero
        or loss_1 is True or loss_2 is True or loss_3 is True or loss_4 is True or loss_5 is True
        or loss_6 is True or loss_7 is True or loss_8 is True or loss_9 is True or loss_10 is True
    )

    if has_additions or has_subtractions or has_deductions:
        return outcome(
            "required",
            reason="Schedule ADJS reports supplemental additions, subtractions, or deductions, so Schedule ADJS must be enclosed with your return.",
            evidence=[
                adj_760_additions_cite,
                adj_760_subtractions_cite,
                adj_760_deductions_cite,
                adj_763_subtractions_cite,
                adj_763_deductions_cite,
            ],
        )

    return outcome(
        "not_applicable",
        reason="Neither Schedule ADJ nor Schedule 763 ADJ indicates supplemental Schedule ADJS is used, and no supplemental additions, subtractions, or deductions are reported on Schedule ADJS.",
        evidence=[
            adj_760_additions_cite,
            adj_760_subtractions_cite,
            adj_760_deductions_cite,
            adj_763_subtractions_cite,
            adj_763_deductions_cite,
        ],
    )
