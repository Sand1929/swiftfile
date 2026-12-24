@decision_rule(target="va.scheduleadj", kind="schedule")
def schedule_adj_decision(context):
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
    nonresident_vagi = semantic_value(
        context,
        "nonresident_virginia_adjusted_gross_income",
        type="money",
    )
    if (
        part_year_vagi is not None
        or spouse_part_year_vagi is not None
        or nonresident_vagi is not None
    ):
        return outcome(
            "not_applicable",
            reason="Schedule ADJ applies only to Form 760 resident returns; Form 760PY filers use Schedule 760PY ADJ and Form 763 filers use Schedule 763 ADJ.",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0001",
                    "Line 3 Total Additions\nAdd Lines 1 through 2c and enter the total in the box. Enter\nthis amount on Line 2 of Virginia Form 760.",
                ),
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0002",
                    "Line 7 Total Subtractions: Add Lines 4 through 6d. Enter\nthe sum in the box to the right and on Line 7 of Form 760.",
                ),
            ],
        )

    zero = dollars(0)

    add_int = fact(context, "interest_obligations_other_states", type="money", label="Interest on obligations of other states") or zero
    add_conf = fact(context, "conformity_addition", type="money", label="CONFORMITY ADDITION - SEE INSTRUCTIONS.") or zero
    add_1 = fact(context, "other_addition_amount.addition_1", type="money", label="Other additions to federal adjusted gross income dollar amount") or zero
    add_2 = fact(context, "other_addition_amount.addition_2", type="money", label="Other additions to federal adjusted gross income dollar amount") or zero
    adjs_additions = semantic_value(context, "schedule_adjs.additions.total", type="money", blank="zero")
    total_additions = add_int + add_conf + add_1 + add_2 + adjs_additions
    if total_additions > zero:
        return outcome(
            "required",
            reason="Schedule ADJ is required to report Virginia additions to income.",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0001",
                    "Line 3 Total Additions\nAdd Lines 1 through 2c and enter the total in the box. Enter\nthis amount on Line 2 of Virginia Form 760.",
                )
            ],
        )

    sub_us = fact(context, "income_us_obligations_exempt_state_tax", type="money", label="Income from U.S. obligations exempt from state tax") or zero
    sub_dis_tp = fact(context, "taxpayer_disability_subtraction", type="money", label="Disability income subtraction (Yourself)") or zero
    sub_dis_sp = fact(context, "spouse_disability_subtraction", type="money", label="Disability income subtraction (Spouse)") or zero
    sub_conf = fact(context, "conformity_subtraction", type="money", label="CONFORMITY SUBTRACTION - SEE INSTRUCTIONS.") or zero
    sub_1 = fact(context, "other_subtraction_amount.subtraction_1", type="money", label="Other subtractions as provided in instructions dollar amount") or zero
    sub_2 = fact(context, "other_subtraction_amount.subtraction_2", type="money", label="Other subtractions as provided in instructions dollar amount") or zero
    sub_3 = fact(context, "other_subtraction_amount.subtraction_3", type="money", label="Other subtractions as provided in instructions dollar amount") or zero
    adjs_subtractions = semantic_value(context, "schedule_adjs.subtractions.total", type="money", blank="zero")
    total_subtractions = sub_us + sub_dis_tp + sub_dis_sp + sub_conf + sub_1 + sub_2 + sub_3 + adjs_subtractions
    if total_subtractions > zero:
        return outcome(
            "required",
            reason="Schedule ADJ is required to report Virginia subtractions from income.",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0002",
                    "Line 7 Total Subtractions: Add Lines 4 through 6d. Enter\nthe sum in the box to the right and on Line 7 of Form 760.",
                )
            ],
        )

    ded_1 = fact(context, "deduction_amount.deduction_1", type="money", label="Deduction amount (Line 8a)") or zero
    ded_2 = fact(context, "deduction_amount.deduction_2", type="money", label="Deduction amount (Line 8b)") or zero
    ded_3 = fact(context, "deduction_amount.deduction_3", type="money", label="Deduction amount (Line 8c)") or zero
    ded_loss_1 = fact(context, "deduction_is_loss.deduction_1", type="boolean", label="Line 8a deduction is a loss (Code 112)")
    ded_loss_2 = fact(context, "deduction_is_loss.deduction_2", type="boolean", label="Line 8b deduction is a loss (Code 112)")
    ded_loss_3 = fact(context, "deduction_is_loss.deduction_3", type="boolean", label="Line 8c deduction is a loss (Code 112)")
    adjs_deductions = semantic_value(context, "schedule_adjs.deductions.total", type="money", blank="zero")
    adjs_deductions_is_loss = semantic_value(context, "schedule_adjs.deductions.total.is_loss", type="boolean")
    if (
        ded_1 != zero
        or ded_2 != zero
        or ded_3 != zero
        or adjs_deductions != zero
        or ded_loss_1 is True
        or ded_loss_2 is True
        or ded_loss_3 is True
        or adjs_deductions_is_loss is True
    ):
        return outcome(
            "required",
            reason="Schedule ADJ is required to report Virginia deductions from income.",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0005",
                    "Line 9 Total Deductions:\nAdd Lines 8a through 8c and enter the total in the box. Enter\nthis amount on Line 13 of your Form 760.",
                )
            ],
        )

    age_deduction = semantic_value(context, "age_deduction_total", type="money", blank="zero")
    section_b_total = semantic_value(context, "exemptions_section_b_total", type="whole_number", blank="zero")
    sub_code_1 = fact(context, "other_subtraction_code.subtraction_1", type="text", label="Other Subtraction Code")
    sub_code_2 = fact(context, "other_subtraction_code.subtraction_2", type="text", label="Other Subtraction Code")
    sub_code_3 = fact(context, "other_subtraction_code.subtraction_3", type="text", label="Other Subtraction Code")
    claimed_as_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Dependent on another's return")
    other_disqualifying = fact(context, "low_income_credit_disqualifying_item_claimed", type="boolean", label="Disqualifying subtraction, exemption, or age deduction claimed")

    disqualified_for_credit = (
        age_deduction > zero
        or section_b_total > whole_number(0)
        or sub_code_1 in ("28", "38", "39")
        or sub_code_2 in ("28", "38", "39")
        or sub_code_3 in ("28", "38", "39")
        or claimed_as_dependent is True
        or other_disqualifying is True
    )

    if not disqualified_for_credit:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
            },
        )
        fed_eic = fact(context, "federal_earned_income_credit_amount", type="money", label="Earned Income Credit claimed on federal return") or zero
        has_eic_credit = False
        if fed_eic > zero:
            if filing_status == "married_filing_separately":
                primary_earned = fact(context, "primary_federal_eic_qualifying_earned_income", type="money", label="Your qualifying earned income for federal EIC")
                combined_earned = fact(context, "combined_federal_eic_qualifying_earned_income", type="money", label="Combined qualifying earned income for federal EIC")
                if (
                    primary_earned is not None
                    and combined_earned is not None
                    and primary_earned > zero
                    and combined_earned > zero
                ):
                    has_eic_credit = True
            else:
                has_eic_credit = True

        if has_eic_credit:
            return outcome(
                "required",
                reason="Schedule ADJ is required to claim the Credit for Low-Income Individuals or Virginia Earned Income Tax Credit.",
                evidence=[
                    instruction(
                        "va.source_documents.2025_form_760_instructions.section_0008",
                        "Enter your credit amount here\nand on Line 23 of Form 760.",
                    )
                ],
            )

        net_tax = semantic_value(context, "net_amount_of_tax", type="money", blank="zero")
        osc_credit = semantic_value(context, "total_credit", type="money", blank="zero")
        section_a_total = semantic_value(context, "exemptions_section_a_total", type="whole_number", blank="zero")
        spouse_claiming_sep = False
        if filing_status == "married_filing_separately":
            spouse_claiming_sep = fact(
                context,
                "spouse_claiming_low_income_credit_separate_return",
                type="boolean",
                label="Spouse claiming Credit for Low-Income Individuals on a separate return",
            ) is True

        if net_tax > osc_credit and section_a_total > whole_number(0) and not spouse_claiming_sep:
            res_vagi = semantic_value(context, "virginia_adjusted_gross_income", type="money")
            res_vagi_is_loss = semantic_value(context, "virginia_adjusted_gross_income_is_loss", type="boolean")
            sp_vagi = fact(context, "family_member_vagi.spouse", type="money", label="Spouse's Virginia Adjusted Gross Income (VAGI)")
            d1_vagi = fact(context, "family_member_vagi.dependent_1", type="money", label="Family VAGI Virginia Adjusted Gross Income (VAGI) Dependent 1")
            d2_vagi = fact(context, "family_member_vagi.dependent_2", type="money", label="Family VAGI Virginia Adjusted Gross Income (VAGI) Dependent 2")
            extra_vagi = fact(context, "family_vagi.additional_members.total_vagi", type="money", label="Total VAGI of additional family members on enclosed schedule")
            extra_count = fact(context, "family_vagi.additional_members_count", type="whole_number", label="Number of additional family members on enclosed schedule")

            if res_vagi is not None:
                signed_you_vagi = -abs(res_vagi) if res_vagi_is_loss is True else res_vagi
                family_vagi = signed_you_vagi + (sp_vagi or zero) + (d1_vagi or zero) + (d2_vagi or zero) + (extra_vagi or zero)
                table_exemptions = whole_number(1)
                if filing_status in ("married_filing_jointly", "married_filing_separately") or sp_vagi is not None:
                    table_exemptions = table_exemptions + whole_number(1)
                if d1_vagi is not None:
                    table_exemptions = table_exemptions + whole_number(1)
                if d2_vagi is not None:
                    table_exemptions = table_exemptions + whole_number(1)
                if extra_count is not None and extra_count > whole_number(0):
                    table_exemptions = table_exemptions + extra_count
                if table_exemptions <= whole_number(8):
                    guideline = lookup(
                        context,
                        "va.scheduleadj.poverty_guidelines",
                        keys=[table_exemptions],
                        type="money",
                        column="poverty_guideline",
                    )
                else:
                    base_guideline = lookup(
                        context,
                        "va.scheduleadj.poverty_guidelines",
                        keys=[whole_number(8)],
                        type="money",
                        column="poverty_guideline",
                    )
                    guideline = (
                        base_guideline + dollars(5500) * (table_exemptions - whole_number(8))
                        if base_guideline is not None
                        else None
                    )
                if guideline is not None and family_vagi <= guideline:
                    return outcome(
                        "required",
                        reason="Schedule ADJ is required to claim the Credit for Low-Income Individuals or Virginia Earned Income Tax Credit.",
                        evidence=[
                            instruction(
                                "va.source_documents.2025_form_760_instructions.section_0008",
                                "Enter your credit amount here\nand on Line 23 of Form 760.",
                            )
                        ],
                    )

    is_farmer = fact(context, "qualifying_farmer_fisherman_or_merchant_seaman", type="boolean", label="Qualifying farmer, fisherman or merchant seaman")
    if is_farmer:
        addition_to_tax_amt = semantic_value(context, "addition_to_tax_balance_due", type="money", blank="zero")
    else:
        addition_to_tax_amt = semantic_value(context, "addition_to_tax", type="money", blank="zero")
    penalty_amt = fact(context, "penalty_amount", type="money", label="Penalty") or zero
    interest_amt = fact(context, "interest_accrued_on_tax_owed", type="money", label="Interest (accrued on the tax you owe)") or zero
    total_addition_penalty_interest = addition_to_tax_amt + penalty_amt + interest_amt
    if total_addition_penalty_interest > zero:
        return outcome(
            "required",
            reason="Schedule ADJ is required to report Virginia addition to tax, penalty, and interest.",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760_instructions.section_0011",
                    "Line 21 Addition to Tax, Penalty, and Interest:\nAdd Lines 18 through 20. Enter here and on Form 760, Line 32.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule ADJ is not applicable because there are no additions, subtractions, deductions, qualifying low-income or earned income tax credits, or addition to tax, penalty, and interest to report.",
        evidence=[
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0001",
                "Line 3 Total Additions\nAdd Lines 1 through 2c and enter the total in the box. Enter\nthis amount on Line 2 of Virginia Form 760.",
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0002",
                "Line 7 Total Subtractions: Add Lines 4 through 6d. Enter\nthe sum in the box to the right and on Line 7 of Form 760.",
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0005",
                "Line 9 Total Deductions:\nAdd Lines 8a through 8c and enter the total in the box. Enter\nthis amount on Line 13 of your Form 760.",
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0008",
                "Enter your credit amount here\nand on Line 23 of Form 760.",
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0011",
                "Line 21 Addition to Tax, Penalty, and Interest:\nAdd Lines 18 through 20. Enter here and on Form 760, Line 32.",
            ),
        ],
    )
