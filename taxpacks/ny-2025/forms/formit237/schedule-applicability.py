@decision_rule(target="ny.formit237", kind="schedule")
def historic_homeownership_rehabilitation_credit(context):
    has_recapture = fact(
        context,
        "has_historic_home_credit_recapture",
        type="boolean",
        label="Do you have to recapture all or a portion of the historic homeownership rehabilitation credit previously claimed?",
    )
    if has_recapture:
        return outcome(
            "required",
            reason="You must recapture all or a portion of the historic homeownership rehabilitation credit previously claimed.",
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0005",
                    "You will have to recapture all or a portion of the credit you\npreviously claimed if you move out of the qualified historic home\nbefore the end of a two-year period that begins on the later of\neither the date the final certification was issued, or the date you\npurchased the qualified historic home.",
                )
            ],
        )

    has_carryover = fact(
        context,
        "has_historic_home_credit_carryover",
        type="boolean",
        label="Do you have a carryover of the historic homeownership rehabilitation credit from a preceding year?",
    )
    if has_carryover:
        return outcome(
            "optional",
            reason="You may claim a carryover of the historic homeownership rehabilitation credit from a preceding year.",
            evidence=[
                instruction(
                    "ny.source_documents.it237i_2025.section_0005",
                    "The maximum credit you may claim is $25,000\nper year (plus any carryover from a preceding year).",
                )
            ],
        )

    qualifies_for_credit = fact(
        context,
        "qualifies_for_historic_home_credit",
        type="boolean",
        label="Did you own and reside in a qualified historic home in New York State and receive a Certificate of Completion, or purchase a qualified historic home that had been rehabilitated?",
    )
    if qualifies_for_credit:
        expenditures = fact(
            context,
            "qualified_rehabilitation_expenditures.property_1",
            type="money",
            label="Schedule B – Calculation of credit Property 1 A – Qualified rehabilitation expenditures",
        )
        expenditure_quote = instruction(
            "ny.source_documents.it237i_2025.section_0002",
            "You may be able to claim a credit on your New York State\nincome tax return for qualified expenditures of at least $5,000 for\nthe rehabilitation of a qualified historic home located in New York\nState.",
        )
        if expenditures is not None and expenditures >= dollars(5000):
            return outcome(
                "optional",
                reason="You are eligible to claim the historic homeownership rehabilitation credit for qualified expenditures of at least $5,000.",
                evidence=[
                    expenditure_quote,
                    instruction(
                        "ny.source_documents.it237i_2025.section_0003",
                        "To be eligible, you must:\n• own and reside in the historic home in the year for which you\nclaim the credit, and\n• receive a Certificate of Completion from the New York State\nOffice of Parks, Recreation and Historic Preservation.",
                    ),
                ],
            )
        else:
            return outcome(
                "not_applicable",
                reason="Qualified rehabilitation expenditures must be at least $5,000 to qualify for the credit.",
                evidence=[expenditure_quote],
            )

    return outcome(
        "not_applicable",
        reason="You did not own and reside in a qualified historic home, receive a Certificate of Completion, purchase a rehabilitated qualified historic home, or have a credit carryover or recapture.",
        evidence=[
            instruction(
                "ny.source_documents.it237i_2025.section_0003",
                "To be eligible, you must:\n• own and reside in the historic home in the year for which you\nclaim the credit, and\n• receive a Certificate of Completion from the New York State\nOffice of Parks, Recreation and Historic Preservation.",
            )
        ],
    )
