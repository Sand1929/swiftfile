@decision_rule(target="ma.schedulex", kind="schedule")
def schedulex_filing_requirement(context):
    form1_personal = semantic_value(
        context, "return.exemptions.personal", type="money"
    )
    nrpy_personal = semantic_value(
        context, "personal_exemption_amount", type="money"
    )
    part_year_ratio = semantic_value(
        context, "part_year_residency_ratio", type="rate"
    )
    is_pure_nonresident = (
        form1_personal is None
        and nrpy_personal is not None
        and (part_year_ratio is None or part_year_ratio <= 0)
    )

    line_1 = dollars(0)
    line_2 = dollars(0)
    if not is_pure_nonresident:
        alimony = fact(
            context,
            "schedule_x.taxable_alimony_received",
            type="money",
            label="Taxable alimony received (U.S. Form 1040, Schedule 1, line 2a)",
        )
        if alimony is not None:
            line_1 = alimony

        tp_line_1 = fact(
            context,
            "taxpayer.ira_keogh.total_distributions",
            type="money",
            label="Taxpayer's total 2025 IRA/Keogh, qualified charitable IRA, and Roth IRA conversion distributions",
        )
        tp_line_7 = dollars(0)
        if tp_line_1 is not None and tp_line_1 > dollars(0):
            tp_line_2_raw = fact(
                context,
                "taxpayer.ira_keogh.previously_taxed_contributions",
                type="money",
                label="Taxpayer's IRA/Keogh contributions previously taxed by Massachusetts",
            )
            tp_line_3_raw = fact(
                context,
                "taxpayer.ira_keogh.prior_year_distributions",
                type="money",
                label="Taxpayer's total IRA/Keogh distributions received in previous years",
            )
            tp_line_6_raw = fact(
                context,
                "taxpayer.ira_keogh.qualified_charitable_distributions",
                type="money",
                label="Taxpayer's 2025 qualified charitable IRA distributions included in total distributions",
            )
            tp_line_2 = tp_line_2_raw if tp_line_2_raw is not None else dollars(0)
            tp_line_3 = tp_line_3_raw if tp_line_3_raw is not None else dollars(0)
            tp_line_6 = tp_line_6_raw if tp_line_6_raw is not None else dollars(0)
            tp_line_4 = max(dollars(0), tp_line_2 - tp_line_3)
            tp_line_5 = max(dollars(0), tp_line_1 - tp_line_4)
            tp_line_7 = max(dollars(0), tp_line_5 - tp_line_6)

        if form1_personal is not None:
            active_personal_exemption = form1_personal
        else:
            active_personal_exemption = nrpy_personal
        is_mfj = (
            active_personal_exemption is not None
            and active_personal_exemption == dollars(8800)
        )
        sp_line_7 = dollars(0)
        if is_mfj:
            sp_line_1 = fact(
                context,
                "spouse.ira_keogh.total_distributions",
                type="money",
                label="Spouse's total 2025 IRA/Keogh, qualified charitable IRA, and Roth IRA conversion distributions",
            )
            if sp_line_1 is not None and sp_line_1 > dollars(0):
                sp_line_2_raw = fact(
                    context,
                    "spouse.ira_keogh.previously_taxed_contributions",
                    type="money",
                    label="Spouse's IRA/Keogh contributions previously taxed by Massachusetts",
                )
                sp_line_3_raw = fact(
                    context,
                    "spouse.ira_keogh.prior_year_distributions",
                    type="money",
                    label="Spouse's total IRA/Keogh distributions received in previous years",
                )
                sp_line_6_raw = fact(
                    context,
                    "spouse.ira_keogh.qualified_charitable_distributions",
                    type="money",
                    label="Spouse's 2025 qualified charitable IRA distributions included in total distributions",
                )
                sp_line_2 = sp_line_2_raw if sp_line_2_raw is not None else dollars(0)
                sp_line_3 = sp_line_3_raw if sp_line_3_raw is not None else dollars(0)
                sp_line_6 = sp_line_6_raw if sp_line_6_raw is not None else dollars(0)
                sp_line_4 = max(dollars(0), sp_line_2 - sp_line_3)
                sp_line_5 = max(dollars(0), sp_line_1 - sp_line_4)
                sp_line_7 = max(dollars(0), sp_line_5 - sp_line_6)
        line_2 = max(dollars(0), tp_line_7 + sp_line_7)

    winnings = fact(
        context,
        "schedule_x.other_gambling_winnings",
        type="money",
        label="Other gambling winnings (sources other than Massachusetts state lottery)",
    )
    line_3 = max(dollars(0), winnings) if winnings is not None else dollars(0)

    fees_other = fact(
        context,
        "schedule_x.fees_and_other_income",
        type="money",
        label="Fees and other 5.0% income",
    )
    line_4 = max(dollars(0), fees_other) if fees_other is not None else dollars(0)

    pfml = fact(
        context,
        "schedule_x.pfml_taxable_distributions",
        type="money",
        label="PFML taxable distributions",
    )
    line_5 = pfml if pfml is not None else dollars(0)

    ebl = fact(
        context,
        "schedule_x.excess_business_loss_adjustment",
        type="money",
        label="Excess business loss adjustment",
    )
    line_6 = ebl if ebl is not None else dollars(0)

    total_other_income = max(
        dollars(0), line_1 + line_2 + line_3 + line_4 + line_5 + line_6
    )
    if total_other_income > dollars(0):
        return outcome(
            "required",
            reason="Schedule X is required because you have other taxable income to report.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0006",
                    "Be sure to enclose with Form 1.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                    "Be sure to enclose with Form 1-NR/PY.",
                ),
            ],
        )
    return outcome(
        "not_applicable",
        reason="Schedule X is not applicable because you have no other taxable income to report.",
        evidence=[
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0006",
                "Be sure to enclose with Form 1.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0005",
                "Be sure to enclose with Form 1-NR/PY.",
            ),
        ],
    )
