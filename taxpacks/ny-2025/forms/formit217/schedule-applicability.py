@decision_rule(target="ny.formit217", kind="schedule")
def farmers_school_tax_credit(context):
    converted_to_nonqualified = fact(
        context,
        "qualified_agricultural_property_converted_to_nonqualified_use",
        type="boolean",
        label="F If all or part of your qualified agricultural property was converted to nonqualified use during the tax year, mark an X here (see instructions)",
    )
    if converted_to_nonqualified:
        recapture_credit = fact(
            context,
            "recapture_credit_claimed_previous_two_years",
            type="money",
            label="Part 6 Column D: Total credit claimed for the two previous tax years",
        )
        if recapture_credit is not None and recapture_credit > dollars(0):
            return outcome(
                "required",
                reason="You must file Form IT-217 to add back credit claimed in the previous two years because qualified agricultural property was converted to nonqualified use.",
                evidence=[
                    instruction(
                        "ny.source_documents.it217i_2025.section_0018",
                        "If all of your qualified agricultural property is converted to\nnonqualified use before the end of the second tax year following the\nyear that you first claimed this credit, you must add back the entire\ncredit you claimed on the converted property for the two previous\nyears when you file your tax return for the year of the conversion.",
                    )
                ],
            )

    had_prop = choice(
        context,
        "had_qualified_agricultural_property",
        label="A Did you have qualified agricultural property for the tax year? (see instructions)",
        options={"yes": "Yes", "no": "No"},
    )
    if had_prop != "yes":
        return outcome(
            "not_applicable",
            reason="You did not have qualified agricultural property for the tax year.",
            evidence=[
                instruction(
                    "ny.source_documents.it217i_2025.section_0003",
                    "paid eligible school district property taxes on qualified agricultural\nproperty.",
                )
            ],
        )

    taxes_paid = choice(
        context,
        "eligible_school_district_property_taxes_paid",
        label="B Were eligible school district property taxes paid on that property during the tax year? (see instructions)",
        options={"yes": "Yes", "no": "No"},
    )
    if taxes_paid != "yes":
        return outcome(
            "not_applicable",
            reason="Eligible school district property taxes were not paid on qualified agricultural property during the tax year.",
            evidence=[
                instruction(
                    "ny.source_documents.it217i_2025.section_0003",
                    "paid eligible school district property taxes on qualified agricultural\nproperty.",
                )
            ],
        )

    income_under_300k = choice(
        context,
        "item_c_worksheet_less_than_300000",
        label="C Complete Item C worksheet in the instructions. Is the amount shown on line 6 of Item C worksheet less than $300,000?",
        options={"yes": "Yes", "no": "No"},
    )
    if income_under_300k != "yes":
        return outcome(
            "not_applicable",
            reason="Your modified New York adjusted gross income is not less than $300,000.",
            evidence=[
                instruction(
                    "ny.source_documents.it217i_2025.section_0009",
                    "To qualify for this credit, the amount\nshown on line 6, must be less than $300,000.",
                )
            ],
        )

    two_thirds_farming = choice(
        context,
        "farming_income_two_thirds_excess_gross",
        label="D Is your federal gross income from farming at least two-thirds of your excess federal gross income for the year? (see instructions)",
        options={"yes": "Yes", "no": "No"},
    )
    if two_thirds_farming != "yes":
        return outcome(
            "not_applicable",
            reason="Your federal gross income from farming is not at least two-thirds of your excess federal gross income for the year.",
            evidence=[
                instruction(
                    "ny.source_documents.it217i_2025.section_0011",
                    "less than 0.6667 (66.67%), stop; you do not qualify for this credit.",
                )
            ],
        )

    return outcome(
        "optional",
        reason="You meet all eligibility requirements to claim the farmers' school tax credit.",
        evidence=[
            instruction(
                "ny.source_documents.it217i_2025.section_0003",
                "You are eligible for this credit if you or your business:\n• is an eligible farmer, and\n• paid eligible school district property taxes on qualified agricultural\nproperty.",
            )
        ],
    )
