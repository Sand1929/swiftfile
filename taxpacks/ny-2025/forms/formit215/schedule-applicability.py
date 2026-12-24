@decision_rule(target="ny.formit215", kind="schedule")
def formit215(context):
    claimed_fed_eic = choice(
        context,
        "claimed_federal_eic",
        label="Did you claim the federal EIC?",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if claimed_fed_eic != "yes":
        return outcome(
            "not_applicable",
            reason="You must have claimed the federal earned income credit to claim the New York State and New York City EIC.",
            evidence=[
                instruction(
                    "ny.source_documents.it215i_2025.section_0003",
                    "You must have claimed the federal earned income tax credit\nto claim the New York State and New York City EIC.",
                ),
            ],
        )

    investment_income_over_limit = choice(
        context,
        "investment_income_greater_than_limit",
        label="Is your investment income greater than $11,950? (see instructions)",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if investment_income_over_limit == "yes":
        return outcome(
            "not_applicable",
            reason="You cannot claim the New York State and New York City EIC if your investment income is more than $11,950.",
            evidence=[
                instruction(
                    "ny.source_documents.it215i_2025.section_0003",
                    "If your investment income is more than $11,950, you cannot\nclaim the New York State and New York City EIC.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="You qualify for the earned income credit and must complete Form IT-215 to claim it.",
        evidence=[
            instruction(
                "ny.source_documents.it215i_2025.section_0002",
                "Generally, if you claimed the federal earned income tax credit, you\nqualify for the New York State earned income credit (EIC).",
            ),
            instruction(
                "ny.source_documents.it215i_2025.section_0002",
                "To claim the New York State or New York City EIC, you must:\n• complete Form IT-215 using the information from your federal:\nreturn, worksheets, and income tax credit line instructions, and\n• file it with your New York State income tax return.",
            ),
        ],
    )
