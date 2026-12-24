@decision_rule(target="ma.scheduleec", kind="schedule")
def scheduleec(context):
    cost = fact(
        context,
        "solar_wind_energy_property_cost",
        type="money",
        label="Cost of renewable solar and/or wind energy property installed in your principal Massachusetts residence in 2025. Enclose a statement describing the nature of the expenditures",
    )
    carryover_2022 = fact(
        context,
        "unused_energy_credit_carryover_2022",
        type="money",
        label="7a Enter 2022 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)",
    )
    carryover_2023 = fact(
        context,
        "unused_energy_credit_carryover_2023",
        type="money",
        label="7b Enter 2023 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)",
    )
    carryover_2024 = fact(
        context,
        "unused_energy_credit_carryover_2024",
        type="money",
        label="7c Enter 2024 unused Massachusetts Energy Credit (from 2024 Schedule EC, line 11, col. c)",
    )

    if (
        (cost is not None and cost > dollars(0))
        or (carryover_2022 is not None and carryover_2022 > dollars(0))
        or (carryover_2023 is not None and carryover_2023 > dollars(0))
        or (carryover_2024 is not None and carryover_2024 > dollars(0))
    ):
        is_dependent = fact(
            context,
            "taxpayer.is_dependent_of_another_taxpayer",
            type="boolean",
            label="Are you the dependent of another taxpayer?",
        )
        eligibility_rule = instruction(
            "ma.source_documents.2025_schedule_ec.section_0001",
            "Massachusetts General Laws, Chapter 62, section 6(d) allows any owner\nor tenant of residential property located in Massachusetts, who is not a\ndependent of another taxpayer and who occupies the property as his/\nher principal residence, a credit equal to 15% of the net expenditure for\nrenewable energy source property (installed on or after January 1, 1979)\nor $1,000, whichever is less.",
        )
        if is_dependent:
            return outcome(
                "not_applicable",
                reason="Schedule EC is not applicable because a dependent of another taxpayer is not eligible for the Massachusetts Solar and Wind Energy Credit.",
                evidence=[eligibility_rule],
            )
        return outcome(
            "required",
            reason="Schedule EC is required to claim the Massachusetts Solar and Wind Energy Credit or carryover.",
            evidence=[
                eligibility_rule,
                instruction(
                    "ma.source_documents.2025_schedule_ec.section_0003",
                    "Note: You must complete and enclose Schedule EC with your return.\nFailure to do so will result in this credit being disallowed on your tax return\nand an adjustment of your reported tax.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule EC is not applicable because there are no renewable energy property costs or unused credit carryovers.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_ec.section_0002",
                "Lines 5 through 8. Complete all appropriate lines to determine the\namount of credit available this year.",
            )
        ],
    )
