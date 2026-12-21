@decision_rule(target="federal.form8606", kind="schedule")
def form8606_required(context):
    nondeductible = (fact(
        context,
        "nondeductible_contributions_traditional_iras",
        type="money",
        label="Enter your nondeductible contributions to traditional IRAs for 2025, including those made for 2025 from January 1, 2026, through April 15, 2026. See instructions",
    ) or dollars(0))
    contributions_cite = instruction(
        "federal.source_documents.i8606.section_0007",
        "You made nondeductible contributions to a traditional IRA for 2025.",
    )
    if nondeductible > dollars(0):
        return outcome(
            "required",
            reason="You made nondeductible contributions to a traditional IRA for the year.",
            evidence=[contributions_cite],
        )

    inherited_trad_basis = fact(
        context,
        "received_inherited_traditional_ira_distribution_with_basis",
        type="boolean",
        label="Did you receive a distribution in 2025 from an inherited traditional IRA that has basis?",
    )
    inherited_roth_nonqual = fact(
        context,
        "received_nonqualified_inherited_roth_ira_distribution",
        type="boolean",
        label="Did you receive a nonqualified distribution in 2025 from an inherited Roth IRA?",
    )
    if inherited_trad_basis or inherited_roth_nonqual:
        return outcome(
            "required",
            reason="You received a distribution from an inherited traditional IRA with basis or a nonqualified distribution from an inherited Roth IRA.",
            evidence=[contributions_cite],
        )

    traditional_distributions = (fact(
        context,
        "traditional_ira_distributions_in_current_year",
        type="money",
        label="Enter your distributions from traditional IRAs in 2025. Do not include rollovers (but do include certain 2025 retirement plan distribution repayments treated as rollovers (see instructions)). Also, do not include qualified charitable distributions; a one-time distribution to fund an HSA; conversions to a Roth IRA; certain returned contributions; or recharacterizations of traditional IRA contributions. See instructions",
    ) or dollars(0))
    distribution_cite = instruction(
        "federal.source_documents.i8606.section_0007",
        "You received distributions from a traditional IRA in 2025 and your basis in these IRAs is more than zero.",
    )
    if traditional_distributions > dollars(0):
        only_repaid_special = fact(
            context,
            "traditional_ira_distributions_only_fully_repaid_special_2025",
            type="boolean",
            label="Were your only 2025 traditional IRA distributions qualified birth/adoption, emergency personal expense, domestic abuse, or terminal illness distributions that were repaid in full in 2025?",
        )
        if not only_repaid_special:
            rollover = (fact(
                context,
                "nontaxable_qualified_plan_rollover_to_traditional_ira",
                type="money",
                label="Nontaxable qualified plan rollover to a traditional IRA",
            ) or dollars(0))
            filed_before = fact(
                context,
                "previously_filed_form_8606",
                type="boolean",
                label="Have you filed Form 8606 for a prior year?",
            )
            basis = rollover
            if filed_before:
                chart_amount = (fact(
                    context,
                    "prior_form_8606_total_basis_chart_amount",
                    type="money",
                    label="Amount from your last Form 8606 named by the Total Basis Chart",
                ) or dollars(0))
                basis = basis + chart_amount
                last_year = fact(
                    context,
                    "last_form_8606_filed_year",
                    type="whole_number",
                    label="Tax year of the last Form 8606 you filed",
                )
                if last_year is not None and last_year == 2024:
                    line_6 = (fact(
                        context,
                        "prior_line_15c_worksheet_line_6",
                        type="money",
                        label="Line 6 of your prior Line 15c Worksheet",
                    ) or dollars(0))
                    basis = basis + line_6
            excess_returned = fact(
                context,
                "traditional_ira_withdrawn_excess_contributions_basis_reduction",
                type="money",
                label="Withdrawn excess traditional IRA contributions reducing basis",
            ) or dollars(0)
            divorce_adj = fact(
                context,
                "traditional_ira_divorce_basis_adjustment",
                type="money",
                label="Net traditional IRA basis received (+) or transferred (-) incident to divorce or separation",
            ) or dollars(0)
            basis = max(dollars(0), basis - abs(excess_returned) + divorce_adj)
            if basis > dollars(0):
                return outcome(
                    "required",
                    reason="You received traditional IRA distributions and your basis in traditional IRAs (line 2) is more than zero.",
                    evidence=[distribution_cite],
                )

    divorce_transfer = fact(
        context,
        "traditional_ira_transfer_incident_to_divorce_changed_basis",
        type="boolean",
        label="Did you or your spouse transfer all or part of a traditional, SEP, or SIMPLE IRA to the other in 2025 under a divorce or separation agreement, where the transfer changed the basis of either spouse's IRA?",
    )
    divorce_cite = instruction(
        "federal.source_documents.i8606.section_0007",
        "You or your spouse transferred all or part of their traditional IRA in 2025 to the other spouse under a divorce or separation agreement where the transfer resulted in a change in the basis of the IRA of either spouse.",
    )
    if divorce_transfer:
        return outcome(
            "required",
            reason="A traditional IRA transfer incident to divorce or separation changed the basis of either spouse's IRA.",
            evidence=[divorce_cite],
        )

    converted = (fact(
        context,
        "net_amount_converted_from_traditional_to_roth_iras",
        type="money",
        label="Enter the net amount you converted from traditional IRAs to Roth IRAs in 2025. Also, enter this amount on line 16",
    ) or dollars(0))
    conversion_cite = instruction(
        "federal.source_documents.i8606.section_0007",
        "You converted an amount from a traditional IRA to a Roth IRA in 2025.",
    )
    if converted > dollars(0):
        return outcome(
            "required",
            reason="You converted an amount from a traditional IRA to a Roth IRA.",
            evidence=[conversion_cite],
        )

    roth_distributions = (fact(
        context,
        "total_nonqualified_distributions_roth_iras",
        type="money",
        label="Enter your total nonqualified distributions from Roth IRAs in 2025, including any qualified first-time homebuyer distributions, and any 2025 retirement plan distributions whose repayments are treated as rollovers. See instructions",
    ) or dollars(0))
    roth_cite = instruction(
        "federal.source_documents.i8606.section_0007",
        "You received distributions from a Roth IRA in 2025",
    )
    if roth_distributions > dollars(0):
        return outcome(
            "required",
            reason="You received distributions from a Roth IRA that must be reported.",
            evidence=[roth_cite],
        )

    return outcome(
        "not_applicable",
        reason="None of the Who Must File conditions for Form 8606 apply.",
        evidence=[
            instruction(
                "federal.source_documents.i8606.section_0007",
                "File 2025 Form 8606 if any of the following apply.",
            )
        ],
    )
