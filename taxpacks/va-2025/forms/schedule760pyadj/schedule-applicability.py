@decision_rule(target="va.schedule760pyadj", kind="schedule")
def schedule_760pyadj(context):
    zero = dollars(0)

    # M3: Exclude Form 760 and Form 763 returns from Schedule 760PY ADJ
    py_vagi_chk = semantic_value(context, "part_year_virginia_adjusted_gross_income", type="money")
    sp_py_chk = semantic_value(context, "spouse_virginia_adjusted_gross_income", type="money")
    if py_vagi_chk is None and sp_py_chk is None:
        res_vagi_chk = semantic_value(context, "virginia_adjusted_gross_income", type="money")
        nr_vagi_chk = semantic_value(context, "nonresident_virginia_adjusted_gross_income", type="money")
        if res_vagi_chk is not None or nr_vagi_chk is not None:
            return outcome(
                "not_applicable",
                reason="Schedule 760PY ADJ applies only to Form 760PY part-year resident returns, not Form 760 or Form 763.",
                evidence=[
                    instruction(
                        "va.source_documents.2025_form_760py_instructions.section_0001",
                        "Add Lines 1 through 2c and enter the total in the box.",
                    )
                ],
            )

    additions_cite = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "Add Lines 1 through 2c and enter the total in the box.",
    )
    subtractions_cite = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "Enter the total of all subtractions on Line 7",
    )
    deductions_cite = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "Filing status 4 filers, enter the total for Column A and Column",
    )
    credit_cite = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0006",
        "the lower amount on Line 17. This is your Tax Credit.",
    )
    penalty_cite = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0007",
        "Enter the total of Lines 18 through 20.",
    )

    p_add_int = fact(context, "primary_interest_obligations_other_states", type="money", label="Your interest on obligations of other states (earned while a Virginia resident)") or zero
    s_add_int = fact(context, "spouse_interest_obligations_other_states", type="money", label="Spouse's interest on obligations of other states (earned while a Virginia resident)") or zero
    p_add_conf = fact(context, "primary_conformity_addition", type="money", label="Your conformity addition") or zero
    s_add_conf = fact(context, "spouse_conformity_addition", type="money", label="Spouse's conformity addition") or zero
    p_add_2b = fact(context, "primary_other_addition_amount_2b", type="money", label="Your other addition amount (Line 2b)") or zero
    s_add_2b = fact(context, "spouse_other_addition_amount_2b", type="money", label="Spouse's other addition amount (Line 2b)") or zero
    p_add_2c = fact(context, "primary_other_addition_amount_2c", type="money", label="Your other addition amount (Line 2c)") or zero
    s_add_2c = fact(context, "spouse_other_addition_amount_2c", type="money", label="Spouse's other addition amount (Line 2c)") or zero
    pyadjs_tp_add = semantic_value(context, "taxpayer_total_conformity_additions", type="money", blank="zero")
    pyadjs_sp_add = semantic_value(context, "spouse_total_conformity_additions", type="money", blank="zero")
    primary_additions = p_add_int + p_add_conf + p_add_2b + p_add_2c + pyadjs_tp_add
    spouse_additions = s_add_int + s_add_conf + s_add_2b + s_add_2c + pyadjs_sp_add

    if primary_additions != zero or spouse_additions != zero:
        return outcome(
            "required",
            reason="Schedule 760PY ADJ reports additions to federal adjusted gross income (Line 3).",
            evidence=[additions_cite],
        )

    p_sub_us = fact(context, "primary_us_obligations_income", type="money", label="Your income from U.S. obligations (received while a Virginia resident)") or zero
    s_sub_us = fact(context, "spouse_us_obligations_income", type="money", label="Spouse's income from U.S. obligations (received while a Virginia resident)") or zero
    p_sub_dis = fact(context, "primary_disability_income_wages", type="money", label="Your qualifying disability income (while a Virginia resident)") or zero
    s_sub_dis = fact(context, "spouse_disability_income_wages", type="money", label="Spouse's qualifying disability income (while a Virginia resident)") or zero
    p_sub_conf = fact(context, "primary_conformity_subtraction", type="money", label="Your conformity subtraction") or zero
    s_sub_conf = fact(context, "spouse_conformity_subtraction", type="money", label="Spouse's conformity subtraction") or zero
    p_sub_6b = fact(context, "primary_other_subtraction_amount_6b", type="money", label="Your other subtraction amount (Line 6b)") or zero
    s_sub_6b = fact(context, "spouse_other_subtraction_amount_6b", type="money", label="Spouse's other subtraction amount (Line 6b)") or zero
    p_sub_6c = fact(context, "primary_other_subtraction_amount_6c", type="money", label="Your other subtraction amount (Line 6c)") or zero
    s_sub_6c = fact(context, "spouse_other_subtraction_amount_6c", type="money", label="Spouse's other subtraction amount (Line 6c)") or zero
    p_sub_6d = fact(context, "primary_other_subtraction_amount_6d", type="money", label="Your other subtraction amount (Line 6d)") or zero
    s_sub_6d = fact(context, "spouse_other_subtraction_amount_6d", type="money", label="Spouse's other subtraction amount (Line 6d)") or zero
    pyadjs_tp_sub = semantic_value(context, "taxpayer_total_conformity_subtractions", type="money", blank="zero")
    pyadjs_sp_sub = semantic_value(context, "spouse_total_conformity_subtractions", type="money", blank="zero")
    primary_subtractions = p_sub_us + p_sub_dis + p_sub_conf + p_sub_6b + p_sub_6c + p_sub_6d + pyadjs_tp_sub
    spouse_subtractions = s_sub_us + s_sub_dis + s_sub_conf + s_sub_6b + s_sub_6c + s_sub_6d + pyadjs_sp_sub

    if primary_subtractions != zero or spouse_subtractions != zero:
        return outcome(
            "required",
            reason="Schedule 760PY ADJ reports subtractions from federal adjusted gross income (Line 7).",
            evidence=[subtractions_cite],
        )

    p_ded_8a = fact(context, "primary_deduction_amount_8a", type="money", label="Your deduction amount (Line 8a)") or zero
    s_ded_8a = fact(context, "spouse_deduction_amount_8a", type="money", label="Spouse's deduction amount (Line 8a)") or zero
    p_ded_8b = fact(context, "primary_deduction_amount_8b", type="money", label="Your deduction amount (Line 8b)") or zero
    s_ded_8b = fact(context, "spouse_deduction_amount_8b", type="money", label="Spouse's deduction amount (Line 8b)") or zero
    p_ded_8c = fact(context, "primary_deduction_amount_8c", type="money", label="Your deduction amount (Line 8c)") or zero
    s_ded_8c = fact(context, "spouse_deduction_amount_8c", type="money", label="Spouse's deduction amount (Line 8c)") or zero
    pyadjs_tp_ded = semantic_value(context, "taxpayer_total_conformity_deductions", type="money", blank="zero")
    pyadjs_sp_ded = semantic_value(context, "spouse_total_conformity_deductions", type="money", blank="zero")
    primary_deductions = p_ded_8a + p_ded_8b + p_ded_8c + pyadjs_tp_ded
    spouse_deductions = s_ded_8a + s_ded_8b + s_ded_8c + pyadjs_sp_ded

    if primary_deductions != zero or spouse_deductions != zero:
        return outcome(
            "required",
            reason="Schedule 760PY ADJ reports deductions from Virginia adjusted gross income (Line 9).",
            evidence=[deductions_cite],
        )

    total_tax = semantic_value(context, "total_tax", type="money", blank="zero")
    osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
    if total_tax > osc_credit:
        code_6b = fact(context, "other_subtraction_code_6b", type="text", label="Other subtraction code (Line 6b)")
        code_6c = fact(context, "other_subtraction_code_6c", type="text", label="Other subtraction code (Line 6c)")
        code_6d = fact(context, "other_subtraction_code_6d", type="text", label="Other subtraction code (Line 6d)")
        primary_age_blind = semantic_value(context, "prorated_exemptions.total_age_65_and_blind_count", type="whole_number", blank="zero")
        spouse_age_blind = semantic_value(context, "spouse.prorated_exemptions.total_age_65_and_blind_count", type="whole_number", blank="zero")
        f760py_a_age_65 = semantic_value(context, "form760py_exemptions_a_age_65", type="whole_number", blank="zero")
        f760py_a_blind = semantic_value(context, "form760py_exemptions_a_blind", type="whole_number", blank="zero")
        f760py_b_age_65 = semantic_value(context, "form760py_exemptions_b_age_65", type="whole_number", blank="zero")
        f760py_b_blind = semantic_value(context, "form760py_exemptions_b_blind", type="whole_number", blank="zero")
        primary_age_deduction = semantic_value(context, "qualifying_age_deduction", type="money", blank="zero")
        spouse_age_deduction = semantic_value(context, "spouse_qualifying_age_deduction", type="money", blank="zero")
        spouse_age_deduction_fs4 = semantic_value(context, "spouse_qualifying_age_deduction_filing_status_4", type="money", blank="zero")
        is_dependent = fact(context, "is_dependent_on_another_return", type="boolean", label="Dependent on another's return")
        disqualifying_item = fact(context, "low_income_credit_disqualifying_item_claimed", type="boolean", label="Disqualifying subtraction on Schedule PY ADJS or disqualifying item on spouse's return")

        disqualified = (
            code_6b in ("28", "38", "39")
            or code_6c in ("28", "38", "39")
            or code_6d in ("28", "38", "39")
            or primary_age_blind > whole_number(0)
            or spouse_age_blind > whole_number(0)
            or f760py_a_age_65 > whole_number(0)
            or f760py_a_blind > whole_number(0)
            or f760py_b_age_65 > whole_number(0)
            or f760py_b_blind > whole_number(0)
            or primary_age_deduction > zero
            or spouse_age_deduction > zero
            or spouse_age_deduction_fs4 > zero
            or is_dependent is True
            or disqualifying_item is True
        )

        if not disqualified:
            filing_status = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "single": "1 - Single",
                    "married_filing_jointly": "2 - Married filing jointly",
                    "married_filing_separately": "3 - Married filing separately",
                    "married_filing_combined": "4 - Married filing separately on a combined return",
                },
            )
            fed_eic = fact(context, "federal_earned_income_credit_amount", type="money", label="Earned Income Credit claimed on your federal return") or zero
            has_eic = False
            if fed_eic > zero:
                if filing_status == "married_filing_separately":
                    your_earned = fact(context, "primary_federal_eic_qualifying_earned_income", type="money", label="Your qualifying earned income for federal EIC")
                    combined_earned = fact(context, "combined_federal_eic_qualifying_earned_income", type="money", label="Combined qualifying earned income for federal EIC")
                    if your_earned is not None and combined_earned is not None and your_earned > zero and combined_earned > zero:
                        has_eic = True
                else:
                    has_eic = True
            if has_eic:
                return outcome(
                    "required",
                    reason="A Credit for Low-Income Individuals or Virginia Earned Income Credit is claimed (Line 17).",
                    evidence=[credit_cite],
                )

            primary_gi = fact(context, "primary_family_vagi_guideline_income", type="money", label="Your Guideline Income (Family VAGI)")
            spouse_gi = fact(context, "spouse_family_vagi_guideline_income", type="money", label="Spouse's Guideline Income (Family VAGI)")
            dep1_gi = fact(context, "dependent_1_family_vagi_guideline_income", type="money", label="Dependent 1 Guideline Income (Family VAGI)")
            dep2_gi = fact(context, "dependent_2_family_vagi_guideline_income", type="money", label="Family VAGI - Dependent 2 - Guideline Income")
            extra_gi = fact(context, "enclosed_schedule_additional_family_guideline_income", type="money", label="Guideline Income of additional family members on enclosed schedule")
            extra_ex = fact(context, "enclosed_schedule_additional_family_exemptions", type="whole_number", label="Number of additional exemptions on enclosed schedule")
            spouse_claiming_sep = False
            if filing_status == "married_filing_separately":
                spouse_claiming_sep = fact(
                    context,
                    "spouse_claiming_low_income_credit_separate_return",
                    type="boolean",
                    label="Spouse claiming Credit for Low-Income Individuals on a separate return",
                ) is True

            has_required_gi = primary_gi is not None and (
                filing_status == "single" or spouse_gi is not None
            )
            if has_required_gi and not spouse_claiming_sep:
                line_10 = (primary_gi or zero) + (spouse_gi or zero) + (dep1_gi or zero) + (dep2_gi or zero) + (extra_gi or zero)
                line_11 = whole_number(1)
                if filing_status in ("married_filing_jointly", "married_filing_separately", "married_filing_combined") or spouse_gi is not None:
                    line_11 = line_11 + whole_number(1)
                if dep1_gi is not None:
                    line_11 = line_11 + whole_number(1)
                if dep2_gi is not None:
                    line_11 = line_11 + whole_number(1)
                if extra_ex is not None and extra_ex > whole_number(0):
                    line_11 = line_11 + extra_ex
                if line_11 <= whole_number(8):
                    guideline = lookup(context, "va.schedule760pyadj.poverty_guidelines", keys=[line_11], type="money", column="poverty_guideline")
                else:
                    base_g = lookup(context, "va.schedule760pyadj.poverty_guidelines", keys=[whole_number(8)], type="money", column="poverty_guideline")
                    guideline = base_g + (line_11 - whole_number(8)) * dollars(5500) if base_g is not None else None
                if guideline is not None and line_10 <= guideline:
                    p_ex = semantic_value(context, "prorated_exemptions.total_personal_and_dependents_count", type="whole_number", blank="zero")
                    s_ex = semantic_value(context, "spouse.prorated_exemptions.total_personal_and_dependents_count", type="whole_number", blank="zero")
                    f_a_p = semantic_value(context, "form760py_exemptions_a_personal", type="whole_number", blank="zero")
                    f_a_d = semantic_value(context, "form760py_exemptions_a_dependents", type="whole_number", blank="zero")
                    f_b_p = semantic_value(context, "form760py_exemptions_b_personal", type="whole_number", blank="zero")
                    f_b_d = semantic_value(context, "form760py_exemptions_b_dependents", type="whole_number", blank="zero")
                    if p_ex + s_ex + f_a_p + f_a_d + f_b_p + f_b_d > whole_number(0):
                        return outcome(
                            "required",
                            reason="A Credit for Low-Income Individuals or Virginia Earned Income Credit is claimed (Line 17).",
                            evidence=[credit_cite],
                        )

    is_farmer = fact(context, "qualifying_farmer_fisherman_or_merchant_seaman", type="boolean", label="Qualifying farmer, fisherman or merchant seaman")
    if is_farmer:
        addition_to_tax_amt = semantic_value(context, "addition_to_tax_balance_due", type="money", blank="zero")
    else:
        addition_to_tax_amt = semantic_value(context, "addition_to_tax", type="money", blank="zero")
    penalty_amt = fact(context, "penalty_amount", type="money", label="Penalty amount (Line 19)") or zero
    interest_amt = fact(context, "interest_accrued", type="money", label="20. Interest (accrued on the tax you owe).") or zero
    penalties = addition_to_tax_amt + penalty_amt + interest_amt

    if penalties > zero:
        return outcome(
            "required",
            reason="Addition to tax, penalty, or interest is reported (Line 21).",
            evidence=[penalty_cite],
        )

    return outcome(
        "not_applicable",
        reason="No additions, subtractions, deductions, low-income/earned income credit, or addition to tax, penalty, or interest are reported on Schedule 760PY ADJ.",
        evidence=[additions_cite, subtractions_cite, deductions_cite, credit_cite, penalty_cite],
    )
