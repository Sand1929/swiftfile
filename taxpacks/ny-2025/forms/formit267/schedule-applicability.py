@decision_rule(target="ny.formit267", kind="schedule")
def geothermal_energy_system_credit(context):
    has_expenditures = fact(
        context,
        "has_geothermal_expenditures",
        type="boolean",
        label="Did you incur qualified geothermal energy system expenditures for equipment installed at your residence in New York State?",
    )
    has_carryover = fact(
        context,
        "has_geothermal_carryover",
        type="boolean",
        label="Do you have a carryover of geothermal energy system credit from a preceding year?",
    )

    if not has_expenditures and not has_carryover:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not incur qualified geothermal energy system expenditures and has no carryover credit",
            evidence=[
                instruction(
                    "ny.source_documents.it267i_2025.section_0002",
                    "You may claim a credit for qualified geothermal energy system equipment and associated expenditures for equipment installed at residential property located in New York State. To qualify for the credit, the property where the geothermal system is installed must be your residence at the time the system is originally placed into service.",
                ),
            ],
        )

    property_rented = fact(
        context,
        "geothermal_property_rented",
        type="boolean",
        label="Was the residential property where the geothermal system was installed rented at any time during the tax year?",
    )
    if property_rented:
        return outcome(
            "not_applicable",
            reason="Residential property was rented during the year",
            evidence=[
                instruction(
                    "ny.source_documents.it267i_2025.section_0003",
                    "If the residential property is rented at any time during the year in which the credit is claimed, you may not claim this credit.",
                ),
            ],
        )

    claim_credit = election(
        context,
        "claim_geothermal_credit",
        label="Do you elect to claim the geothermal energy system credit?",
    )
    if not claim_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the geothermal energy system credit",
            evidence=[
                instruction(
                    "ny.source_documents.it267i_2025.section_0002",
                    "You may claim a credit for qualified geothermal energy system equipment and associated expenditures for equipment installed at residential property located in New York State. To qualify for the credit, the property where the geothermal system is installed must be your residence at the time the system is originally placed into service.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for and elects to claim the geothermal energy system credit",
        evidence=[
            instruction(
                "ny.source_documents.it267i_2025.section_0007",
                "To claim the credit, each of you must file Form IT-267 showing the calculation of the total credit and submit a statement detailing the amounts each of you paid.",
            ),
        ],
    )
