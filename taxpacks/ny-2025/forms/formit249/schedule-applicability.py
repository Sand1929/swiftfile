@decision_rule(target="ny.formit249", kind="schedule")
def formit249(context):
    is_s_corp = fact(
        context,
        "is_s_corporation",
        type="boolean",
        label="Are you a New York S corporation?",
    )
    if is_s_corp:
        return outcome(
            "not_applicable",
            reason="A New York S corporation does not file Form IT-249.",
            evidence=[
                instruction(
                    "ny.source_documents.it249i_2025.section_0004",
                    "A New York S corporation does not file Form IT-249. It must file Form CT-249, Claim for Long-Term Care Insurance Credit.",
                )
            ],
        )

    claim_credit = election(
        context,
        "claim_long_term_care_credit",
        label="Do you elect to claim the long-term care insurance credit?",
    )
    if claim_credit:
        return outcome(
            "required",
            reason="Taxpayer elects to claim the long-term care insurance credit and must submit Form IT-249.",
            evidence=[
                instruction(
                    "ny.source_documents.it249i_2025.section_0004",
                    "Individuals must submit Form IT-249 with their personal income tax return.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer does not elect to claim the long-term care insurance credit.",
        evidence=[
            instruction(
                "ny.source_documents.it249i_2025.section_0002",
                "If you pay premiums for qualified long-term care insurance policies, you may claim a credit against your personal income tax.",
            )
        ],
    )
