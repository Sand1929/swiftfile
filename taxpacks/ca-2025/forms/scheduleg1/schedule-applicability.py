@decision_rule(target="ca.scheduleg1", kind="schedule")
def schedule_g1_lump_sum_distribution(context):
    nonresident_exclusion = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0001",
        "California does not impose tax on distributions from qualiﬁed retirement plans received by nonresidents after December 31, 1995.",
    )
    purpose = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0002",
        "If you received a qualiﬁed lump-sum distribution in 2025, and were born before January 2, 1936, you can use Schedule G-1, Tax on Lump-Sum Distributions, to ﬁgure your tax by special methods that may result in less tax.",
    )
    who_can_use = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0004",
        "If you received a qualiﬁed lump-sum distribution and were born before January 2, 1936, you can use Schedule G-1.",
    )
    beneficiary_rule = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0004",
        "If you received a qualifying distribution as a beneﬁciary after a participant’s death, the deceased must have been born before January 2, 1936, for you to use this form for that distribution.",
    )
    once_per_participant = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0008",
        "After 1986, use Schedule G‑1 only once for each plan participant.",
    )
    part_ii_choice = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0005",
        "Choose the 5.5% capital gain method by completing Part II.",
    )
    part_iii_choice = instruction(
        "ca.source_documents.2025_540_g_1_instructions.section_0005",
        "Choose the 10-year averaging method by completing Part III.",
    )

    received_distribution = fact(
        context,
        "received_lump_sum_distribution_2025",
        type="boolean",
        label="Did you receive a lump-sum distribution from a qualified retirement plan in 2025?",
    )
    if not received_distribution:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not receive a lump-sum distribution from a qualified retirement plan in 2025.",
            evidence=[purpose],
        )

    nonresident_at_distribution = fact(
        context,
        "ca_nonresident_when_distribution_received",
        type="boolean",
        label="Were you a California nonresident when you received the lump-sum distribution?",
    )
    if nonresident_at_distribution:
        return outcome(
            "not_applicable",
            reason="California does not impose tax on distributions from qualified retirement plans received by nonresidents after December 31, 1995.",
            evidence=[nonresident_exclusion],
        )

    entire_balance = choice(
        context,
        "distribution_of_entire_balance",
        label="Was this a distribution of a plan participant’s entire balance from all of an employer’s qualified plans of one kind (pension, profit-sharing, or stock bonus)? If “No,” do not use this form - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if entire_balance != "yes":
        return outcome(
            "not_applicable",
            reason="Distribution was not of the participant's entire balance, so it is not a qualified lump-sum distribution (Part I, line 1).",
            evidence=[who_can_use],
        )

    rolled_over = choice(
        context,
        "rolled_over_any_distribution",
        label="Did you roll over any part of the distribution? If “Yes,” do not use this form - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if rolled_over == "yes":
        return outcome(
            "not_applicable",
            reason="Part of the distribution was rolled over, so Schedule G-1 cannot be used (Part I, line 2).",
            evidence=[who_can_use],
        )

    beneficiary = choice(
        context,
        "beneficiary_of_participant_born_before_1936",
        label="Was this distribution paid to you as a beneficiary of a plan participant who was born before January 2, 1936? - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    participant = choice(
        context,
        "participant_qualifying_conditions_met",
        label="Were you (a) a plan participant who received this distribution, (b) born before January 2, 1936, and (c) a participant in the plan for at least 5 years before the year of distribution? - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if beneficiary == "no" and participant == "no":
        return outcome(
            "not_applicable",
            reason="Neither the beneficiary test nor the participant test is met (Part I, lines 3 and 4 both No).",
            evidence=[who_can_use, beneficiary_rule],
        )

    prior_use = choice(
        context,
        "prior_use_schedule_g1",
        label="Did you use Schedule G-1 in a prior year for any distribution received after 1986 for the same plan participant, including yourself, for whom the 2025 distribution was made? If “Yes,” do not use this form - Yes",
        options={"no": "No", "yes": "Yes"},
    )
    if prior_use == "yes":
        return outcome(
            "not_applicable",
            reason="Schedule G-1 was already used after 1986 for this plan participant (Part I, line 5).",
            evidence=[once_per_participant],
        )

    elect_capital_gain = election(
        context,
        "elect_part_ii_capital_gain",
        label="Make the 5.5% capital gain election (Part II)?",
    )
    elect_ten_year = election(
        context,
        "elect_part_iii_ten_year_averaging",
        label="Choose the 10-year averaging method (Part III)?",
    )
    if elect_capital_gain or elect_ten_year:
        return outcome(
            "required",
            reason="Taxpayer qualifies and elects the 5.5% capital gain method and/or 10-year averaging, so Schedule G-1 figures the lump-sum tax.",
            evidence=[part_ii_choice, part_iii_choice, purpose],
        )

    return outcome(
        "optional",
        reason="Taxpayer qualifies but elects neither special method; Schedule G-1 may be used but is not required.",
        evidence=[purpose, part_ii_choice, part_iii_choice],
    )
