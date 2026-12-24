@decision_rule(target="ny.formit241", kind="schedule")
def clean_heating_fuel_credit_schedule(context):
    is_s_corp = fact(
        context,
        "is_s_corporation",
        type="boolean",
        label="Are you a New York S corporation?",
    )
    if is_s_corp:
        return outcome(
            "not_applicable",
            reason="S corporations must file Form CT-241 rather than Form IT-241.",
            evidence=[
                instruction(
                    "ny.source_documents.it241i_2025.section_0005",
                    "S corporation: Do not file Form IT-241. You must file\nForm CT-241, Claim for Clean Heating Fuel Credit.",
                ),
            ],
        )

    claim_credit = election(
        context,
        "claim_clean_heating_fuel_credit",
        label="Do you elect to claim the clean heating fuel credit?",
    )
    if not claim_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the clean heating fuel credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it241i_2025.section_0003",
                    "You claim the credit in the tax year you purchased\nqualifying bioheating fuel.",
                ),
            ],
        )

    purchased_fuel = fact(
        context,
        "purchased_clean_heating_fuel",
        type="boolean",
        label="Did you purchase bioheating fuel used for space heating or hot water production for residential purposes within New York State?",
    )
    has_passthrough = fact(
        context,
        "has_passthrough_clean_heating_fuel_credit",
        type="boolean",
        label="Did you receive a share of the clean heating fuel credit from a partnership, New York S corporation, or estate or trust?",
    )

    if not purchased_fuel and not has_passthrough:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not purchase qualifying bioheating fuel and did not receive a share of the credit from a pass-through entity.",
            evidence=[
                instruction(
                    "ny.source_documents.it241i_2025.section_0002",
                    "The clean heating fuel credit is available to taxpayers for the\npurchase of bioheating fuel used for space heating or hot water\nproduction for residential purposes within New York State.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for and elects to claim the clean heating fuel credit, requiring Form IT-241.",
        evidence=[
            instruction(
                "ny.source_documents.it241i_2025.section_0002",
                "The clean heating fuel credit is available to taxpayers for the\npurchase of bioheating fuel used for space heating or hot water\nproduction for residential purposes within New York State.",
            ),
            instruction(
                "ny.source_documents.it241i_2025.section_0003",
                "You claim the credit in the tax year you purchased\nqualifying bioheating fuel.",
            ),
        ],
    )
