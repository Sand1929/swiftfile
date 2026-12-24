@decision_rule(target="ma.schedulesc", kind="schedule")
def schedule_sc_decision(context):
    claims_credit = election(
        context,
        "taxpayer.claims_septic_credit",
        label="Do you elect to claim the Title 5 Septic Credit on your Massachusetts return?",
    )
    if not claims_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not elect to claim the Title 5 Septic Credit.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_sc.section_0006",
                    "To claim the credit, you must complete and enclose Schedule SC with\nyour return.",
                )
            ],
        )

    is_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Can you be claimed as a dependent on another taxpayer's 2025 tax return?",
    )
    if is_dependent:
        return outcome(
            "not_applicable",
            reason="Taxpayer may not be the dependent of another taxpayer to claim the Septic Credit.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_sc.section_0003",
                    "• May not be the dependent of another taxpayer.",
                )
            ],
        )

    is_owner = fact(
        context,
        "taxpayer.is_massachusetts_residential_property_owner",
        type="boolean",
        label="Are you the owner of residential property located in Massachusetts?",
    )
    if not is_owner:
        return outcome(
            "not_applicable",
            reason="Taxpayer must be the owner of the residential property located in Massachusetts.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_sc.section_0003",
                    "• Must be the owner of the residential property located in Massachusetts;",
                )
            ],
        )

    is_principal_residence = fact(
        context,
        "taxpayer.occupies_property_as_principal_residence",
        type="boolean",
        label="Do you occupy the property as your principal residence?",
    )
    if not is_principal_residence:
        return outcome(
            "not_applicable",
            reason="Taxpayer must occupy the property as their principal residence.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_sc.section_0003",
                    "• Must occupy the property as your principal residence; and",
                )
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for and elects to claim the Title 5 Septic Credit, and must enclose Schedule SC with their return.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_sc.section_0006",
                "To claim the credit, you must complete and enclose Schedule SC with\nyour return.",
            )
        ],
    )
