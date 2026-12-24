@decision_rule(target="ny.formnyc210", kind="schedule")
def formnyc210_eligibility(context):
    claim_type = choice(
        context,
        "taxpayer.claim_type",
        label="Single (complete lines 1, 2, and 5)",
        options={
            "single": "Single",
            "married_filing_combined": "Married filing combined claim",
            "married_filing_separately": "Married filing separate claim",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )

    if claim_type == "married_filing_combined":
        taxpayer_dependent = choice(
            context,
            "taxpayer_can_be_claimed_as_dependent",
            label="1 Can you be claimed as a dependent on another taxpayer’s 2025 federal return? Yes",
            options={
                "no": "No",
                "yes": "Yes",
            },
        )
        taxpayer_months = (fact(
            context,
            "taxpayer.nyc_resident_months",
            type="whole_number",
            label="2 Enter, in the box to the right, the number of months during 2025 that you lived in New York City (see Note above; also see instructions)",
        ) or 0)
        spouse_dependent = choice(
            context,
            "spouse_can_be_claimed_as_dependent",
            label="3 Can your spouse be claimed as a dependent on another taxpayer’s 2025 federal return? Yes",
            options={
                "no": "No",
                "yes": "Yes",
            },
        )
        spouse_months = (fact(
            context,
            "spouse.nyc_resident_months",
            type="whole_number",
            label="4 Enter, in the box to the right, the number of months during 2025 your spouse lived in New York City (see Note above; also see instructions)",
        ) or 0)

        taxpayer_eligible = (taxpayer_dependent == "no") and (taxpayer_months > 0)
        spouse_eligible = (spouse_dependent == "no") and (spouse_months > 0)

        if taxpayer_eligible and spouse_eligible:
            evidence_both = instruction(
                "ny.source_documents.nyc210i_2025.section_0005",
                "Married taxpayers should file a combined claim by marking an X in box b and completing lines 1 through 5 if they want to receive one credit amount for their combined claim.",
            )
            return outcome(
                "required",
                reason="Both spouses are eligible for the New York City school tax credit on a combined claim.",
                evidence=[evidence_both],
            )

        if taxpayer_eligible or spouse_eligible:
            evidence_one = instruction(
                "ny.source_documents.nyc210i_2025.section_0005",
                "If only one spouse is eligible for the credit, a combined claim you may still file for the credit amount of the eligible spouse.",
            )
            return outcome(
                "required",
                reason="One spouse is eligible for the New York City school tax credit on a combined claim.",
                evidence=[evidence_one],
            )

        evidence_dependent = instruction(
            "ny.source_documents.nyc210i_2025.section_0003",
            "However, you cannot claim this credit if another taxpayer can claim you as a dependent on their federal return.",
        )
        evidence_months = instruction(
            "ny.source_documents.nyc210i_2025.section_0003",
            "To claim the New York City (NYC) school tax credit, you must have lived in NYC for all or part of 2025.",
        )
        return outcome(
            "not_applicable",
            reason="Neither spouse qualifies for the New York City school tax credit.",
            evidence=[evidence_dependent, evidence_months],
        )

    taxpayer_dependent = choice(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        label="1 Can you be claimed as a dependent on another taxpayer’s 2025 federal return? Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if taxpayer_dependent == "yes":
        evidence_dependent = instruction(
            "ny.source_documents.nyc210i_2025.section_0003",
            "However, you cannot claim this credit if another taxpayer can claim you as a dependent on their federal return.",
        )
        return outcome(
            "not_applicable",
            reason="You cannot claim the NYC school tax credit because another taxpayer can claim you as a dependent on their federal return.",
            evidence=[evidence_dependent],
        )

    taxpayer_months = (fact(
        context,
        "taxpayer.nyc_resident_months",
        type="whole_number",
        label="2 Enter, in the box to the right, the number of months during 2025 that you lived in New York City (see Note above; also see instructions)",
    ) or 0)
    if taxpayer_months <= 0:
        evidence_months = instruction(
            "ny.source_documents.nyc210i_2025.section_0003",
            "To claim the New York City (NYC) school tax credit, you must have lived in NYC for all or part of 2025.",
        )
        return outcome(
            "not_applicable",
            reason="You cannot claim the NYC school tax credit because you did not live in New York City for all or part of 2025.",
            evidence=[evidence_months],
        )

    evidence_qualify = instruction(
        "ny.source_documents.nyc210i_2025.section_0003",
        "If you qualify for the NYC school tax credit and are not filing a tax return on Form IT-201 or IT-203 for 2025, use Form NYC-210 to claim your NYC school tax credit.",
    )
    return outcome(
        "required",
        reason="You qualify for the New York City school tax credit and must use Form NYC-210 to claim it.",
        evidence=[evidence_qualify],
    )
