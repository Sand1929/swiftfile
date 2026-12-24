@decision_rule(target="ny.formit268", kind="schedule")
def form_it268(context):
    claim_credit = election(
        context,
        "claim_central_business_district_toll_credit",
        label="Do you elect to claim the Central Business District toll credit?",
    )
    if not claim_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the Central Business District toll credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it268_2025_fill_in.section_0001",
                    "You may be eligible for this credit if:",
                )
            ],
        )

    residence_in_cbd = fact(
        context,
        "primary_residence_in_cbd",
        type="boolean",
        label="Was your primary residence during the year in New York City’s Central Business District?",
    )
    if not residence_in_cbd:
        return outcome(
            "not_applicable",
            reason="Taxpayer's primary residence was not in the Central Business District during the year.",
            evidence=[
                instruction(
                    "ny.source_documents.it268_2025_fill_in.section_0001",
                    "your primary residence during the year was in New York City’s\nCentral Business District (also known as the Congestion Relief\nZone);",
                )
            ],
        )

    agi_under_60k = choice(
        context,
        "ny_agi_less_than_60000",
        label="Was your New York adjusted gross income less than $60,000? (amount from Form IT-201, line 33 or Form IT-203, line 32)",
        options={"yes": "Yes", "no": "No"},
    )
    if agi_under_60k != "yes":
        return outcome(
            "not_applicable",
            reason="New York adjusted gross income was not less than $60,000.",
            evidence=[
                instruction(
                    "ny.source_documents.it268_2025_fill_in.section_0001",
                    "you have a New York adjusted gross income of less than\n$60,000 for the year; and",
                )
            ],
        )

    paid_tolls = fact(
        context,
        "paid_central_business_district_tolls",
        type="boolean",
        label="Did you pay Central Business District tolls (Congestion Relief Zone tolls) during the year (excluding any tolls used as a trade or business expense)?",
    )
    if not paid_tolls:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not pay eligible Central Business District tolls during the year.",
            evidence=[
                instruction(
                    "ny.source_documents.it268_2025_fill_in.section_0001",
                    "you paid Central Business District tolls (Congestion Relief\nZone tolls) during the year (excluding any tolls used as a trade\nor business expense).",
                )
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer is eligible for and elects to claim the Central Business District toll credit.",
        evidence=[
            instruction(
                "ny.source_documents.it268_2025_fill_in.section_0001",
                "You may be eligible for this credit if:",
            ),
            instruction(
                "ny.source_documents.it268_2025_fill_in.section_0001",
                "your primary residence during the year was in New York City’s\nCentral Business District (also known as the Congestion Relief\nZone);",
            ),
            instruction(
                "ny.source_documents.it268_2025_fill_in.section_0001",
                "you have a New York adjusted gross income of less than\n$60,000 for the year; and",
            ),
            instruction(
                "ny.source_documents.it268_2025_fill_in.section_0001",
                "you paid Central Business District tolls (Congestion Relief\nZone tolls) during the year (excluding any tolls used as a trade\nor business expense).",
            ),
        ],
    )
