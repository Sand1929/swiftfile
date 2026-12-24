@decision_rule(target="ma.schedulentslnrpy", kind="schedule")
def schedule_nts_l_nrpy_decision(context):
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident:
        return outcome(
            "not_applicable",
            reason="Full-year Massachusetts residents do not file Form 1-NR/PY and do not use Schedule NTS-L-NR/PY.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                    "Also, enter 0 in line 36 and complete Form 1-NR/PY.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                    "If you qualify for this credit be sure to enclose Schedule NTS-L-NR/PY with your return.",
                ),
            ],
        )

    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident_composite_return": "Nonresident composite return",
        },
    )
    if residency is None or residency == "nonresident_composite_return":
        return outcome(
            "not_applicable",
            reason="Nonresident composite return filers waive No Tax Status and the Limited Income Credit and do not file Schedule NTS-L-NR/PY.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                    "If you qualify for No Tax Status, fill in the oval in line 31, enter 0 in line 32 and omit lines 33 through 35.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                    "If you qualify for this credit be sure to enclose Schedule NTS-L-NR/PY with your return.",
                ),
            ],
        )

    status = choice(
        context,
        "filing_status",
        label="1 FILING STATUS. Fill in only one filing status (See instructions) Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status == "married_filing_separately":
        return outcome(
            "not_applicable",
            reason="Taxpayers who are married filing separately do not qualify for No Tax Status or the Limited Income Credit.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                    "Note: If married filing separately you do not qualify for No Tax Status or the Limited Income Credit.",
                )
            ],
        )

    if status not in ("single", "married_filing_jointly", "head_of_household"):
        return outcome(
            "not_applicable",
            reason="No eligible filing status is selected for No Tax Status or the Limited Income Credit.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                    "If you qualify for No Tax Status, fill in the oval in line 31, enter 0 in line 32 and omit lines 33 through 35.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                    "If you qualify for this credit be sure to enclose Schedule NTS-L-NR/PY with your return.",
                ),
            ],
        )

    five_pct_raw = semantic_value(context, "total_5_percent_income", type="money")
    five_pct_is_loss = semantic_value(
        context, "total_5_percent_income_is_loss", type="boolean"
    )
    if (
        five_pct_raw is None
        or five_pct_is_loss is True
        or five_pct_raw < dollars(0)
    ):
        line_1 = dollars(0)
    else:
        line_1 = five_pct_raw

    y2 = semantic_value(
        context,
        "penalty_early_savings_withdrawal_deduction",
        type="money",
        blank="zero",
    )
    y3 = semantic_value(
        context,
        "deductible_alimony_paid",
        type="money",
        blank="zero",
    )
    y4a = semantic_value(
        context,
        "firefighter_police_officer_excludible_income",
        type="money",
        blank="zero",
    )
    y4b = semantic_value(
        context,
        "income_exempt_under_us_tax_treaty",
        type="money",
        blank="zero",
    )
    y5 = semantic_value(
        context,
        "moving_expenses_armed_forces_deduction",
        type="money",
        blank="zero",
    )
    y6 = semantic_value(
        context,
        "medical_savings_account_deduction",
        type="money",
        blank="zero",
    )
    y7 = semantic_value(
        context,
        "self_employed_health_insurance_deduction",
        type="money",
        blank="zero",
    )
    y8 = semantic_value(
        context,
        "health_savings_accounts_deduction",
        type="money",
        blank="zero",
    )
    y9a = semantic_value(
        context,
        "certain_qualified_deductions_from_us_form_1040",
        type="money",
        blank="zero",
    )
    y9b = semantic_value(
        context,
        "certain_business_expenses_from_us_form_1040",
        type="money",
        blank="zero",
    )
    y10 = semantic_value(
        context,
        "student_loan_interest_deduction",
        type="money",
        blank="zero",
    )
    line_2 = y2 + y3 + y4a + y4b + y5 + y6 + y7 + y8 + y9a + y9b + y10
    line_3 = max(dollars(0), line_1 - line_2)

    sched_b_line_35 = semantic_value(
        context,
        "adjusted_gross_interest_dividends_and_certain_capital_gains",
        type="money",
    )
    if sched_b_line_35 is not None:
        line_5 = max(dollars(0), sched_b_line_35)
    else:
        form_1_nrpy_line_24 = semantic_value(
            context,
            "taxable_interest_and_dividends",
            type="money",
        )
        if form_1_nrpy_line_24 is not None:
            line_5 = max(dollars(0), form_1_nrpy_line_24)
        else:
            divs = fact(
                context,
                "ordinary_dividends",
                type="money",
                label="Total ordinary dividends",
            )
            non_ma_int = fact(
                context,
                "total_interest_income",
                type="money",
                label="Total interest income",
            )
            line_5 = max(
                dollars(0),
                (divs if divs is not None else dollars(0))
                + (non_ma_int if non_ma_int is not None else dollars(0)),
            )

    dis_line_22 = semantic_value(
        context, "subtotal_subtract_line_21_from_line_20", type="money"
    )
    dis_col_a = semantic_value(
        context, "subtotal_subtract_line_6_from_line_5_col_a", type="money"
    )
    dis_col_b = semantic_value(
        context, "subtotal_subtract_line_6_from_line_5_col_b", type="money"
    )
    dis_col_c = semantic_value(
        context, "subtotal_subtract_line_6_from_line_5_col_c", type="money"
    )
    dis_col_d = semantic_value(
        context, "subtotal_subtract_line_6_from_line_5_col_d", type="money"
    )
    dis_col_e = semantic_value(
        context, "subtotal_subtract_line_6_from_line_5_col_e", type="money"
    )
    dis_col_f = semantic_value(
        context, "subtotal_subtract_line_6_from_line_5_col_f", type="money"
    )
    has_dis_values = (
        dis_line_22 is not None
        or dis_col_a is not None
        or dis_col_b is not None
        or dis_col_c is not None
        or dis_col_d is not None
        or dis_col_e is not None
        or dis_col_f is not None
    )
    use_dis = has_dis_values
    if not use_dis:
        filing_dis = fact(
            context,
            "return.is_filing_schedule_d_is",
            type="boolean",
            label="Filing Schedule D-IS, Installment Sales",
        )
        if filing_dis is True:
            use_dis = True
    if use_dis:
        total_dis = (
            (dis_line_22 if dis_line_22 is not None else dollars(0))
            + (dis_col_a if dis_col_a is not None else dollars(0))
            + (dis_col_b if dis_col_b is not None else dollars(0))
            + (dis_col_c if dis_col_c is not None else dollars(0))
            + (dis_col_d if dis_col_d is not None else dollars(0))
            + (dis_col_e if dis_col_e is not None else dollars(0))
            + (dis_col_f if dis_col_f is not None else dollars(0))
        )
        line_6 = max(dollars(0), total_dis)
    else:
        sched_d_line_19 = semantic_value(
            context,
            "capital_gains_subtotal_line_19_amount",
            type="money",
            blank="zero",
        )
        line_6 = max(dollars(0), sched_d_line_19)

    line_7_is_loss = fact(
        context,
        "income_not_included_lines_1_to_6_is_loss",
        type="boolean",
        label="Income/loss not included above in lines 1-6 while nonresident/part-year resident (fill in if loss)",
    )
    line_7_raw = fact(
        context,
        "income_not_included_lines_1_to_6",
        type="money",
        label="Income/loss not included above in lines 1-6 while nonresident/part-year resident",
    )
    line_7_amount = line_7_raw if line_7_raw is not None else dollars(0)
    if line_7_is_loss:
        line_8 = max(dollars(0), line_3 + line_5 + line_6 - line_7_amount)
    else:
        line_8 = max(dollars(0), line_3 + line_5 + line_6 + line_7_amount)

    line_9_raw = fact(
        context,
        "additional_adjustments_to_income",
        type="money",
        label="Additional adjustments to income while a nonresident/part-year resident",
    )
    line_9 = line_9_raw if line_9_raw is not None else dollars(0)
    agi = max(dollars(0), line_8 - line_9)

    dependent_exemption = semantic_value(
        context, "dependent_exemption_amount", type="money", blank="zero"
    )
    if status == "single":
        threshold = dollars(8000)
        lic_limit = dollars(14000)
    elif status == "married_filing_jointly":
        threshold = dollars(16400) + dependent_exemption
        lic_limit = dollars(28700) + (dependent_exemption / 1000) * 1750
    else:
        threshold = dollars(14400) + dependent_exemption
        lic_limit = dollars(25200) + (dependent_exemption / 1000) * 1750

    if agi <= threshold:
        return outcome(
            "required",
            reason="Taxpayer's Massachusetts AGI is at or below the No Tax Status threshold, requiring Schedule NTS-L-NR/PY.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                    "If you qualify for No Tax Status, fill in the oval in line 31, enter 0 in line 32 and omit lines 33 through 35.",
                )
            ],
        )

    if agi <= lic_limit:
        income_for_lic = agi - threshold
        tax_for_lic = income_for_lic * 0.10
        form_1_nrpy_line_32 = semantic_value(context, "total_tax", type="money")
        if form_1_nrpy_line_32 is not None:
            credit_recapture = semantic_value(
                context, "credit_recapture_amount", type="money", blank="zero"
            )
            additional_tax_installment = fact(
                context,
                "additional_tax_on_installment_sales",
                type="money",
                label="Additional tax on installment sales (Form 1-NR/PY, line 30)",
            )
            add_tax = (
                additional_tax_installment
                if additional_tax_installment is not None
                else dollars(0)
            )
            tax_before_adjustments = form_1_nrpy_line_32 - credit_recapture - add_tax
            if tax_before_adjustments > tax_for_lic:
                return outcome(
                    "required",
                    reason="Taxpayer qualifies for the Limited Income Credit, requiring Schedule NTS-L-NR/PY to be enclosed.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                            "If you qualify for this credit be sure to enclose Schedule NTS-L-NR/PY with your return.",
                        )
                    ],
                )

    return outcome(
        "not_applicable",
        reason="Taxpayer does not qualify for No Tax Status or the Limited Income Credit.",
        evidence=[
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                "If you qualify for No Tax Status, fill in the oval in line 31, enter 0 in line 32 and omit lines 33 through 35.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0007",
                "If you qualify for this credit be sure to enclose Schedule NTS-L-NR/PY with your return.",
            ),
        ],
    )
