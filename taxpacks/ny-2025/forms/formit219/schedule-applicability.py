@decision_rule(target="ny.formit219", kind="schedule")
def form_it219(context):
    claim_credit = election(
        context,
        "claim_nyc_ubt_credit",
        label="Do you elect to claim the New York City unincorporated business tax (UBT) credit?",
    )
    if not claim_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the New York City unincorporated business tax credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it219i_2025.section_0004",
                    "To claim the credit for New York City UBT you must:",
                ),
            ],
        )

    is_nyc_resident = fact(
        context,
        "is_nyc_resident_or_part_year",
        type="boolean",
        label="Were you a resident individual, estate or trust, or a part-year resident individual or trust of New York City for the tax year?",
    )
    if not is_nyc_resident:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not a resident or part-year resident individual, estate, or trust of New York City for the tax year.",
            evidence=[
                instruction(
                    "ny.source_documents.it219i_2025.section_0003",
                    "To claim this credit, you must be a resident individual, estate or\ntrust, or a part-year resident individual or trust of New York City\nfor the tax year, and you must be:",
                ),
            ],
        )

    is_ubt_qualifying_entity = fact(
        context,
        "is_ubt_qualifying_entity",
        type="boolean",
        label="Were you the owner of a business, a beneficiary of an estate or trust, or a partner in a partnership whose business, estate or trust, or partnership is subject to the New York City UBT?",
    )
    if not is_ubt_qualifying_entity:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not an owner of a business, beneficiary of an estate or trust, or partner in a partnership subject to the New York City UBT.",
            evidence=[
                instruction(
                    "ny.source_documents.it219i_2025.section_0003",
                    "whose business, estate or trust, or partnership is subject to the\nNew York City UBT.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer is eligible and elects to claim the New York City unincorporated business tax credit, which requires submitting Form IT-219.",
        evidence=[
            instruction(
                "ny.source_documents.it219i_2025.section_0004",
                "To claim the credit for New York City UBT you must:",
            ),
        ],
    )
