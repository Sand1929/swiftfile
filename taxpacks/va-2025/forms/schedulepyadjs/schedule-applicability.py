@decision_rule(target="va.schedulepyadjs", kind="schedule")
def schedulepyadjs(context):
    form760_vagi = semantic_value(
        context,
        "virginia_adjusted_gross_income",
        type="money",
    )
    form763_vagi = semantic_value(
        context,
        "nonresident_virginia_adjusted_gross_income",
        type="money",
    )
    additions_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "Schedule PY ADJS to provide the code and amount",
    )
    if form760_vagi is not None or form763_vagi is not None:
        py_schedule_rule = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0002",
            "Schedule 760PY ADJ, use the supplemental Schedule PY",
        )
        return outcome(
            "not_applicable",
            reason="Schedule PY ADJS applies only to Form 760PY returns; Form 760 and Form 763 filers use Schedule ADJS instead.",
            evidence=[py_schedule_rule, additions_rule],
        )
    zero = dollars(0)
    tp_add_1 = fact(context, "taxpayer_addition_amount.addition_1", type="money", label="Your addition 1 amount") or zero
    tp_add_2 = fact(context, "taxpayer_addition_amount.addition_2", type="money", label="Your supplemental addition 2 amount") or zero
    tp_add_3 = fact(context, "taxpayer_addition_amount.addition_3", type="money", label="Your supplemental addition 3 amount") or zero
    tp_add_4 = fact(context, "taxpayer_addition_amount.addition_4", type="money", label="Your supplemental addition 4 amount") or zero
    tp_add_5 = fact(context, "taxpayer_addition_amount.addition_5", type="money", label="Your supplemental addition 5 amount") or zero

    sp_add_1 = fact(context, "spouse_addition_amount.addition_1", type="money", label="Spouse addition 1 amount") or zero
    sp_add_2 = fact(context, "spouse_addition_amount.addition_2", type="money", label="Spouse supplemental addition 2 amount") or zero
    sp_add_3 = fact(context, "spouse_addition_amount.addition_3", type="money", label="Spouse supplemental addition 3 amount") or zero
    sp_add_4 = fact(context, "spouse_addition_amount.addition_4", type="money", label="Spouse supplemental addition 4 amount") or zero
    sp_add_5 = fact(context, "spouse_addition_amount.addition_5", type="money", label="Spouse supplemental addition 5 amount") or zero

    tp_sub_1 = fact(context, "taxpayer_subtraction_amount.subtraction_1", type="money", label="Your supplemental subtraction 1 amount") or zero
    tp_sub_2 = fact(context, "taxpayer_subtraction_amount.subtraction_2", type="money", label="Your supplemental subtraction 2 amount") or zero
    tp_sub_3 = fact(context, "taxpayer_subtraction_amount.subtraction_3", type="money", label="Your supplemental subtraction 3 amount") or zero
    tp_sub_4 = fact(context, "taxpayer_subtraction_amount.subtraction_4", type="money", label="Your supplemental subtraction 4 amount") or zero
    tp_sub_5 = fact(context, "taxpayer_subtraction_amount.subtraction_5", type="money", label="Your supplemental subtraction 5 amount") or zero

    sp_sub_1 = fact(context, "spouse_subtraction_amount.subtraction_1", type="money", label="Spouse supplemental subtraction 1 amount") or zero
    sp_sub_2 = fact(context, "spouse_subtraction_amount.subtraction_2", type="money", label="Spouse supplemental subtraction 2 amount") or zero
    sp_sub_3 = fact(context, "spouse_subtraction_amount.subtraction_3", type="money", label="Spouse supplemental subtraction 3 amount") or zero
    sp_sub_4 = fact(context, "spouse_subtraction_amount.subtraction_4", type="money", label="Spouse supplemental subtraction 4 amount") or zero
    sp_sub_5 = fact(context, "spouse_subtraction_amount.subtraction_5", type="money", label="Spouse supplemental subtraction 5 amount") or zero

    tp_ded_1 = fact(context, "taxpayer_deduction_amount.deduction_1", type="money", label="Your supplemental deduction 1 amount") or zero
    tp_ded_2 = fact(context, "taxpayer_deduction_amount.deduction_2", type="money", label="Your supplemental deduction 2 amount") or zero
    tp_ded_3 = fact(context, "taxpayer_deduction_amount.deduction_3", type="money", label="Your supplemental deduction 3 amount") or zero
    tp_ded_4 = fact(context, "taxpayer_deduction_amount.deduction_4", type="money", label="Your supplemental deduction 4 amount") or zero
    tp_ded_5 = fact(context, "taxpayer_deduction_amount.deduction_5", type="money", label="Your supplemental deduction 5 amount") or zero

    sp_ded_1 = fact(context, "spouse_deduction_amount.deduction_1", type="money", label="Spouse supplemental deduction 1 amount") or zero
    sp_ded_2 = fact(context, "spouse_deduction_amount.deduction_2", type="money", label="Spouse supplemental deduction 2 amount") or zero
    sp_ded_3 = fact(context, "spouse_deduction_amount.deduction_3", type="money", label="Spouse supplemental deduction 3 amount") or zero
    sp_ded_4 = fact(context, "spouse_deduction_amount.deduction_4", type="money", label="Spouse supplemental deduction 4 amount") or zero
    sp_ded_5 = fact(context, "spouse_deduction_amount.deduction_5", type="money", label="Spouse supplemental deduction 5 amount") or zero

    enclose = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "Schedule PY ADJS with your return.",
    )
    subtractions_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "ADJS to provide the code and amount for each subtraction",
    )
    deductions_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "ADJS to provide the code and amount for each deduction",
    )
    has_additions = (
        tp_add_1 != zero or tp_add_2 != zero or tp_add_3 != zero or tp_add_4 != zero or tp_add_5 != zero
        or sp_add_1 != zero or sp_add_2 != zero or sp_add_3 != zero or sp_add_4 != zero or sp_add_5 != zero
    )
    has_subtractions = (
        tp_sub_1 != zero or tp_sub_2 != zero or tp_sub_3 != zero or tp_sub_4 != zero or tp_sub_5 != zero
        or sp_sub_1 != zero or sp_sub_2 != zero or sp_sub_3 != zero or sp_sub_4 != zero or sp_sub_5 != zero
    )
    has_deductions = (
        tp_ded_1 != zero or tp_ded_2 != zero or tp_ded_3 != zero or tp_ded_4 != zero or tp_ded_5 != zero
        or sp_ded_1 != zero or sp_ded_2 != zero or sp_ded_3 != zero or sp_ded_4 != zero or sp_ded_5 != zero
    )
    if has_additions or has_subtractions or has_deductions:
        return outcome(
            "required",
            reason="Schedule PY ADJS reports nonzero supplemental additions, subtractions, or deductions and must be enclosed with the return.",
            evidence=[additions_rule, subtractions_rule, deductions_rule, enclose],
        )
    additions_limit = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines",
    )
    subtractions_limit = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of",
    )
    deductions_limit = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of",
    )
    return outcome(
        "not_applicable",
        reason="All Schedule PY ADJS totals for additions, subtractions, and deductions are zero, so Schedule PY ADJS is not applicable.",
        evidence=[additions_limit, subtractions_limit, deductions_limit, additions_rule],
    )
