@decision_rule(target="ma.schedulefaf", kind="schedule")
def schedule_faf_decision(context):
    is_primarily_engaged = fact(
        context,
        "taxpayer.is_primarily_engaged_in_agriculture_or_fishing",
        type="boolean",
        label="Are you primarily engaged in agriculture, farming or commercial fishing?",
    )
    if not is_primarily_engaged:
        return outcome(
            "not_applicable",
            reason="The Farming and Fisheries Credit only applies to taxpayers primarily engaged in agriculture, farming or commercial fishing.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_faf.section_0001",
                    "The new credit applies to\npersonal income taxpayers who are primarily engaged in agriculture,\nfarming or commercial fishing.",
                ),
            ],
        )

    has_qualifying_property_or_carryover = fact(
        context,
        "taxpayer.has_farming_fisheries_qualifying_property_or_carryover",
        type="boolean",
        label="Did you acquire, construct, erect, or lease qualifying property during the tax year, or do you have an unused credit carryover from a prior year?",
    )
    if not has_qualifying_property_or_carryover:
        return outcome(
            "not_applicable",
            reason="Taxpayer has no qualifying property acquired or leased during the tax year and no unused credit carryover.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_faf.section_0002",
                    "Qualifying property is defined as tangible personal property and other\ntangible property including buildings and structural components thereof\nwhich are located in Massachusetts, used solely in farming, agriculture or\nfishing, and are depreciable with a useful life of at least four years.",
                ),
                instruction(
                    "ma.source_documents.2025_schedule_faf.section_0005",
                    "If your farming and fisheries credit is greater than the amount you owe\nin personal income tax for the year, the balance of unused credit may be\ncarried over into the next tax year.",
                ),
            ],
        )

    claims_credit = election(
        context,
        "taxpayer.claims_farming_and_fisheries_credit",
        label="Do you elect to claim the Farming and Fisheries Credit on this return?",
    )
    if claims_credit:
        return outcome(
            "required",
            reason="Schedule FAF is required to claim the Farming and Fisheries Credit.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_faf.section_0001",
                    "The new credit applies to\npersonal income taxpayers who are primarily engaged in agriculture,\nfarming or commercial fishing.",
                ),
            ],
        )

    return outcome(
        "optional",
        reason="Claiming the Farming and Fisheries Credit is optional for an eligible taxpayer.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_faf.section_0001",
                "The new credit applies to\npersonal income taxpayers who are primarily engaged in agriculture,\nfarming or commercial fishing.",
            ),
        ],
    )
