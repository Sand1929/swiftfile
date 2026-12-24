@decision_rule(target="ma.scheduley", kind="schedule")
def scheduley(context):
    form1_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0003",
        "Be sure to enclose with Form 1.",
    )
    nrpy_cite = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0002",
        "Be sure to enclose with Form 1-NR/PY.",
    )

    is_fy_res = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    form1_personal_exemption = semantic_value(
        context, "return.exemptions.personal", type="money"
    )
    nrpy_total_5_pct = semantic_value(
        context, "total_5_percent_income", type="money"
    )
    is_nrpy = False
    if is_fy_res is False:
        is_nrpy = True
    elif (
        is_fy_res is None
        and form1_personal_exemption is None
        and nrpy_total_5_pct is not None
    ):
        is_nrpy = True

    residency = None
    proration_ratio = None
    if is_nrpy:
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
        if residency == "nonresident_composite_return":
            return outcome(
                "not_applicable",
                reason="Nonresident composite return filers cannot claim Schedule Y deductions.",
                evidence=[form1_cite, nrpy_cite],
            )
        if residency == "both_nonresident_and_part_year_resident":
            rnr_total = (
                semantic_value(context, "penalty_early_savings_withdrawal_total", type="money", blank="zero")
                + semantic_value(context, "deductible_alimony_paid_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "incapacitated_firefighter_police_income_total", type="money", blank="zero")
                + semantic_value(context, "exempt_under_tax_treaty_total", type="money", blank="zero")
                + semantic_value(context, "moving_expenses_armed_forces_total", type="money", blank="zero")
                + semantic_value(context, "medical_savings_account_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "self_employed_health_insurance_total", type="money", blank="zero")
                + semantic_value(context, "health_savings_accounts_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "jury_duty_and_other_deductions_total", type="money", blank="zero")
                + semantic_value(context, "unlawful_discrimination_claims_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "qualified_performing_arts_expenses_total", type="money", blank="zero")
                + semantic_value(context, "charitable_contributions_deduction_total", type="money", blank="zero")
                + semantic_value(context, "student_loan_interest_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "undergraduate_student_loan_interest_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "qualified_contributory_pension_income_total", type="money", blank="zero")
                + semantic_value(context, "claim_of_right_deduction_total", type="money", blank="zero")
                + semantic_value(context, "commuter_deduction_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "certain_gambling_losses_deduction_total", type="money", blank="zero")
                + semantic_value(context, "prepaid_tuition_college_savings_total_adjusted", type="money", blank="zero")
                + semantic_value(context, "student_loan_repayment_assistance_total_adjusted", type="money", blank="zero")
            )
            if rnr_total > dollars(0):
                return outcome(
                    "required",
                    reason="Schedule Y is required because the taxpayer is claiming other deductions from Schedule R/NR.",
                    evidence=[form1_cite, nrpy_cite],
                )
            return outcome(
                "not_applicable",
                reason="Schedule Y is not applicable because no other deductions are claimed.",
                evidence=[form1_cite, nrpy_cite],
            )
        if residency == "part_year_resident":
            proration_ratio = semantic_value(
                context, "part_year_residency_ratio", type="rate"
            )
        elif residency == "nonresident":
            proration_ratio = semantic_value(
                context, "nonresident_deduction_and_exemption_ratio", type="rate"
            )

    ma_filing_status = choice(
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

    line_2_raw = fact(
        context,
        "penalty_early_savings_withdrawal_from_us_form_1040_schedule_1",
        type="money",
        label="Penalty on early savings withdrawal from U.S. Form 1040, Schedule 1, line 18",
    )
    line_2 = line_2_raw if line_2_raw is not None else dollars(0)

    alimony_raw = fact(
        context,
        "deductible_alimony_paid_from_us_form_1040_schedule_1",
        type="money",
        label="Deductible alimony paid from U.S. Form 1040, Schedule 1, line 19a",
    )
    line_3 = dollars(0)
    if alimony_raw is not None:
        if is_nrpy and residency == "part_year_resident":
            nr_alimony_raw = fact(
                context,
                "alimony_paid_while_nonresident",
                type="money",
                label="Deductible alimony paid while a nonresident",
            )
            nr_alimony = nr_alimony_raw if nr_alimony_raw is not None else dollars(0)
            line_3 = max(dollars(0), alimony_raw - nr_alimony)
        elif is_nrpy and residency == "nonresident":
            if proration_ratio is not None:
                line_3 = alimony_raw * proration_ratio
        elif not is_nrpy:
            line_3 = alimony_raw

    line_4a_raw = fact(
        context,
        "firefighter_police_officer_excludible_income_from_form_w2",
        type="money",
        label="Excludible firefighter or police officer income from Form W-2",
    )
    line_4a = line_4a_raw if line_4a_raw is not None else dollars(0)

    line_4b_raw = fact(
        context,
        "income_exempt_under_us_tax_treaty_from_form_w2_or_1042_s",
        type="money",
        label="Income exempt under U.S. tax treaty from Form W-2 or Form 1042-S",
    )
    line_4b = line_4b_raw if line_4b_raw is not None else dollars(0)

    line_5 = dollars(0)
    if is_nrpy:
        if residency in ("part_year_resident", "nonresident"):
            mv_1 = fact(
                context,
                "moving_expenses_armed_forces_transportation_and_storage",
                type="money",
                label="Transportation and storage of household goods and personal effects in 2025",
            )
            mv_2 = fact(
                context,
                "moving_expenses_armed_forces_travel_and_lodging",
                type="money",
                label="Travel (including lodging) from old home to new home (excluding meals)",
            )
            if mv_1 is not None or mv_2 is not None:
                mv_4 = fact(
                    context,
                    "moving_expenses_armed_forces_government_payments",
                    type="money",
                    label="Government payments for moving expenses (Form W-2, box 12, code P)",
                )
                mv_3 = (mv_1 if mv_1 is not None else dollars(0)) + (
                    mv_2 if mv_2 is not None else dollars(0)
                )
                line_5 = max(
                    dollars(0), mv_3 - (mv_4 if mv_4 is not None else dollars(0))
                )
    else:
        mv_raw = fact(
            context,
            "moving_expenses_armed_forces_from_us_form_1040_schedule_1",
            type="money",
            label="Moving expenses for members of the Armed Forces from U.S. Form 1040, Schedule 1, line 14",
        )
        if mv_raw is not None:
            line_5 = mv_raw

    msa_raw = fact(
        context,
        "medical_savings_account_from_us_form_1040_schedule_1",
        type="money",
        label="Medical Savings Account deduction from U.S. Form 1040, Schedule 1, line 23 (MSA)",
    )
    line_6 = dollars(0)
    if msa_raw is not None:
        if is_nrpy:
            if proration_ratio is not None:
                line_6 = msa_raw * proration_ratio
        else:
            line_6 = msa_raw

    sehi_raw = fact(
        context,
        "self_employed_health_insurance_from_us_form_1040_schedule_1",
        type="money",
        label="Self-employed health insurance deduction from U.S. Form 1040, Schedule 1, line 17",
    )
    line_7 = sehi_raw if sehi_raw is not None else dollars(0)

    hsa_raw = fact(
        context,
        "health_savings_accounts_from_us_form_1040_schedule_1",
        type="money",
        label="Health savings accounts deduction from U.S. Form 1040, Schedule 1, line 13",
    )
    line_8 = dollars(0)
    if hsa_raw is not None:
        if is_nrpy:
            if proration_ratio is not None:
                line_8 = hsa_raw * proration_ratio
        else:
            line_8 = hsa_raw

    other_9a = fact(
        context,
        "us_schedule_1_other_line_9a_qualified_deductions",
        type="money",
        label="Other qualifying deductions from U.S. Form 1040, Schedule 1 (lines 11, 24a, 24b, 24c, 24d, 24e, 24g, 24i, and 24z)",
    )
    udc_9a = fact(
        context,
        "us_schedule_1_line_24h_unlawful_discrimination_fees",
        type="money",
        label="Attorney fees and court costs for unlawful discrimination claims from U.S. Form 1040, Schedule 1, line 24h",
    )
    medicaid_9a = fact(
        context,
        "us_schedule_1_line_8s_medicaid_waiver_payments",
        type="money",
        label="Medicaid waiver payments (U.S. Form 1040, Schedule 1, line 8s)",
    )
    udc_amt = dollars(0)
    if udc_9a is not None:
        if is_nrpy and residency == "nonresident":
            if proration_ratio is not None:
                udc_amt = udc_9a * proration_ratio
        else:
            udc_amt = udc_9a
    line_9a = (
        (other_9a if other_9a is not None else dollars(0))
        + udc_amt
        + (max(dollars(0), medicaid_9a) if medicaid_9a is not None else dollars(0))
    )

    line_9b = dollars(0)
    allow_9b = True
    if ma_filing_status is not None and ma_filing_status != "married_filing_jointly":
        filed_joint_federal = fact(
            context,
            "filed_joint_federal_return",
            type="boolean",
            label="Filed a joint federal income tax return",
        )
        if filed_joint_federal is True:
            allow_9b = False
    if allow_9b:
        s1_12 = fact(
            context,
            "business_expenses_us_schedule_1_line_12",
            type="money",
            label="Certain business expenses from U.S. Form 1040, Schedule 1, line 12",
        )
        imp_16 = fact(
            context,
            "impairment_related_work_expenses_us_schedule_a_line_16",
            type="money",
            label="Qualifying impairment-related work expenses from U.S. Form 1040, Schedule A, line 16",
        )
        line_9b = (s1_12 if s1_12 is not None else dollars(0)) + (
            imp_16 if imp_16 is not None else dollars(0)
        )

    charitable_raw = fact(
        context,
        "qualifying_charitable_contributions_us_schedule_a_line_14",
        type="money",
        label="Qualifying charitable contributions from U.S. Form 1040, Schedule A, line 14",
    )
    line_9c = dollars(0)
    if charitable_raw is not None:
        if is_nrpy:
            if proration_ratio is not None:
                line_9c = charitable_raw * proration_ratio
        else:
            line_9c = charitable_raw

    sli_raw = fact(
        context,
        "student_loan_interest_from_us_form_1040_schedule_1",
        type="money",
        label="Student loan interest deduction from U.S. Form 1040, Schedule 1, line 21",
    )
    line_10 = dollars(0)
    if sli_raw is not None:
        capped_sli = max(dollars(0), min(sli_raw, dollars(2500)))
        if is_nrpy:
            if proration_ratio is not None:
                line_10 = capped_sli * proration_ratio
        else:
            line_10 = capped_sli

    line_11 = dollars(0)
    if not is_nrpy:
        tuition_raw = fact(
            context,
            "college_tuition_payments",
            type="money",
            label="Qualified 2025 college tuition payments",
        )
        if tuition_raw is not None:
            aid_raw = fact(
                context,
                "college_tuition_scholarships_grants_aid",
                type="money",
                label="Scholarships, grants, or financial aid received in 2025",
            )
            reimb_raw = fact(
                context,
                "college_tuition_insurer_reimbursements",
                type="money",
                label="Insurer reimbursements or refunds of tuition (Form 1098-T, box 10)",
            )
            net_tuition = (
                tuition_raw
                - (aid_raw if aid_raw is not None else dollars(0))
                - (reimb_raw if reimb_raw is not None else dollars(0))
            )
            if net_tuition > dollars(0):
                f1_5pct = semantic_value(
                    context, "return.total_5_percent_income", type="money", blank="zero"
                )
                f1_5pct_loss = semantic_value(
                    context, "return.total_5_percent_income_is_loss", type="boolean"
                )
                e_abandoned = semantic_value(
                    context,
                    "abandoned_building_renovation_deduction",
                    type="money",
                    blank="zero",
                )
                c_net = semantic_value(context, "net_profit_or_loss", type="money")
                c_abandoned = dollars(0)
                if c_net is not None and c_net != dollars(0):
                    c_ab_raw = fact(
                        context,
                        "schedule_c_abandoned_building_renovation_deduction",
                        type="money",
                        label="Schedule C, line 30 Abandoned Building Renovation Deduction",
                    )
                    if c_ab_raw is not None:
                        c_abandoned = abs(c_ab_raw)
                line_10_signed = (
                    dollars(0) - abs(f1_5pct) if f1_5pct_loss is True else f1_5pct
                )
                ws_1 = max(
                    dollars(0), line_10_signed + abs(e_abandoned) + c_abandoned
                )
                ws_2 = (
                    line_2
                    + line_3
                    + line_4a
                    + line_4b
                    + line_5
                    + line_6
                    + line_7
                    + line_8
                    + line_9a
                    + line_9b
                    + line_10
                )
                ws_3 = max(dollars(0), ws_1 - ws_2)
                ws_5 = max(
                    dollars(0),
                    semantic_value(
                        context,
                        "adjusted_gross_interest_dividends_and_certain_capital_gains",
                        type="money",
                        blank="zero",
                    ),
                )
                is_filing_d_is = fact(
                    context,
                    "return.is_filing_schedule_d_is",
                    type="boolean",
                    label="Filing Schedule D-IS, Installment Sales",
                )
                dis_p1 = semantic_value(
                    context, "subtotal_subtract_line_21_from_line_20", type="money"
                )
                dis_a = semantic_value(
                    context, "subtotal_subtract_line_6_from_line_5_col_a", type="money"
                )
                dis_b = semantic_value(
                    context, "subtotal_subtract_line_6_from_line_5_col_b", type="money"
                )
                dis_c = semantic_value(
                    context, "subtotal_subtract_line_6_from_line_5_col_c", type="money"
                )
                dis_d = semantic_value(
                    context, "subtotal_subtract_line_6_from_line_5_col_d", type="money"
                )
                dis_e = semantic_value(
                    context, "subtotal_subtract_line_6_from_line_5_col_e", type="money"
                )
                dis_f = semantic_value(
                    context, "subtotal_subtract_line_6_from_line_5_col_f", type="money"
                )
                has_dis = (
                    dis_p1 is not None
                    or dis_a is not None
                    or dis_b is not None
                    or dis_c is not None
                    or dis_d is not None
                    or dis_e is not None
                    or dis_f is not None
                )
                if is_filing_d_is is True or has_dis:
                    ws_6 = max(
                        dollars(0),
                        (dis_p1 if dis_p1 is not None else dollars(0))
                        + (dis_a if dis_a is not None else dollars(0))
                        + (dis_b if dis_b is not None else dollars(0))
                        + (dis_c if dis_c is not None else dollars(0))
                        + (dis_d if dis_d is not None else dollars(0))
                        + (dis_e if dis_e is not None else dollars(0))
                        + (dis_f if dis_f is not None else dollars(0)),
                    )
                else:
                    ws_6 = max(
                        dollars(0),
                        semantic_value(
                            context,
                            "capital_gains_subtotal_line_19_amount",
                            type="money",
                            blank="zero",
                        ),
                    )
                ma_agi = ws_3 + ws_5 + ws_6
                if net_tuition > ma_agi * 0.25:
                    line_11 = net_tuition - ma_agi * 0.25

    ug_sli_raw = record(
        context,
        "undergraduate_student_loan_interest_paid",
        type="money",
        label="Qualified undergraduate student loan interest paid, from your loan payment records",
    )
    line_12 = dollars(0)
    if ug_sli_raw is not None:
        if is_nrpy:
            if proration_ratio is not None:
                line_12 = ug_sli_raw * proration_ratio
        else:
            line_12 = ug_sli_raw

    pension_raw = fact(
        context,
        "qualified_contributory_pension_income_other_state_from_form_1099_r",
        type="money",
        label="Qualified contributory pension income from another state (from Form 1099-R)",
    )
    line_13 = pension_raw if pension_raw is not None else dollars(0)

    claim_raw = record(
        context,
        "claim_of_right_repayment_paid",
        type="money",
        label="Claim of right income repaid in 2025, from your repayment records",
    )
    line_14 = claim_raw if claim_raw is not None else dollars(0)

    tp_tolls = fact(
        context,
        "taxpayer.commuter.ez_pass_tolls_paid",
        type="money",
        label="Taxpayer's 2025 E-ZPass tolls paid",
    )
    tp_commute = fact(
        context,
        "taxpayer.commuter.other_qualified_commuting_costs_paid",
        type="money",
        label="Taxpayer's 2025 qualified commuting costs paid",
    )
    tp_commute_total = (tp_tolls if tp_tolls is not None else dollars(0)) + (
        tp_commute if tp_commute is not None else dollars(0)
    )
    tp_commute_ded = min(dollars(750), max(dollars(0), tp_commute_total - dollars(150)))
    commute_base = tp_commute_ded
    if ma_filing_status == "married_filing_jointly":
        sp_tolls = fact(
            context,
            "spouse.commuter.ez_pass_tolls_paid",
            type="money",
            label="Spouse's 2025 E-ZPass tolls paid",
        )
        sp_commute = fact(
            context,
            "spouse.commuter.other_qualified_commuting_costs_paid",
            type="money",
            label="Spouse's 2025 qualified commuting costs paid",
        )
        sp_commute_total = (sp_tolls if sp_tolls is not None else dollars(0)) + (
            sp_commute if sp_commute is not None else dollars(0)
        )
        sp_commute_ded = min(
            dollars(750), max(dollars(0), sp_commute_total - dollars(150))
        )
        commute_base = tp_commute_ded + sp_commute_ded
    if is_nrpy:
        if proration_ratio is not None:
            line_15 = commute_base * proration_ratio
        else:
            line_15 = dollars(0)
    else:
        line_15 = commute_base

    line_16 = dollars(0)
    if not is_nrpy:
        organ_travel = fact(
            context,
            "human_organ_donation_travel_expenses",
            type="money",
            label="Human organ donation travel expenses",
        )
        organ_lodging = fact(
            context,
            "human_organ_donation_lodging_expenses",
            type="money",
            label="Human organ donation lodging expenses",
        )
        organ_wages = fact(
            context,
            "human_organ_donation_lost_wages",
            type="money",
            label="Human organ donation lost wages",
        )
        line_16 = (
            (max(dollars(0), organ_travel) if organ_travel is not None else dollars(0))
            + (
                max(dollars(0), organ_lodging)
                if organ_lodging is not None
                else dollars(0)
            )
            + (
                min(max(dollars(0), organ_wages), dollars(10000))
                if organ_wages is not None
                else dollars(0)
            )
        )

    gambling_losses = fact(
        context,
        "qualifying_ma_gambling_and_sports_wagering_losses",
        type="money",
        label="Qualifying Massachusetts gambling and sports wagering losses",
    )
    line_17 = dollars(0)
    if gambling_losses is not None:
        gambling_winnings = fact(
            context,
            "qualifying_ma_gambling_and_sports_wagering_winnings",
            type="money",
            label="Qualifying Massachusetts gambling and sports wagering winnings included in gross income",
        )
        if gambling_winnings is not None and gambling_winnings > dollars(0):
            line_17 = max(dollars(0), min(gambling_losses, gambling_winnings))

    contrib_529 = fact(
        context,
        "massachusetts_prepaid_tuition_or_529_contributions",
        type="money",
        label="Qualifying Massachusetts prepaid tuition or 529 college savings program contributions",
    )
    line_18a = dollars(0)
    if contrib_529 is not None:
        cap_529 = (
            dollars(2000)
            if ma_filing_status == "married_filing_jointly"
            else dollars(1000)
        )
        capped_529 = max(dollars(0), min(contrib_529, cap_529))
        if is_nrpy:
            if proration_ratio is not None:
                line_18a = capped_529 * proration_ratio
        else:
            line_18a = capped_529

    tp_assist = fact(
        context,
        "employer_student_loan_repayment_assistance_irc_221",
        type="money",
        label="Employer-provided student loan repayment assistance under IRC § 221",
    )
    tp_assist_allow = (
        max(dollars(0), tp_assist - dollars(5250))
        if tp_assist is not None
        else dollars(0)
    )
    assist_allow = tp_assist_allow
    if ma_filing_status == "married_filing_jointly":
        sp_assist = fact(
            context,
            "spouse_employer_student_loan_repayment_assistance_irc_221",
            type="money",
            label="Spouse's employer-provided student loan repayment assistance under IRC § 221",
        )
        sp_assist_allow = (
            max(dollars(0), sp_assist - dollars(5250))
            if sp_assist is not None
            else dollars(0)
        )
        assist_allow = tp_assist_allow + sp_assist_allow
    if is_nrpy:
        if proration_ratio is not None:
            line_18b = assist_allow * proration_ratio
        else:
            line_18b = dollars(0)
    else:
        line_18b = assist_allow

    total_deductions = (
        line_2
        + line_3
        + line_4a
        + line_4b
        + line_5
        + line_6
        + line_7
        + line_8
        + line_9a
        + line_9b
        + line_9c
        + line_10
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
        + line_16
        + line_17
        + line_18a
        + line_18b
    )

    if total_deductions > dollars(0):
        return outcome(
            "required",
            reason="Schedule Y is required because the taxpayer is claiming other deductions.",
            evidence=[form1_cite, nrpy_cite],
        )

    return outcome(
        "not_applicable",
        reason="Schedule Y is not applicable because no other deductions are claimed.",
        evidence=[form1_cite, nrpy_cite],
    )
