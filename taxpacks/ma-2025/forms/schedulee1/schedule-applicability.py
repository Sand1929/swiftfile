@decision_rule(target="ma.schedulee1", kind="schedule")
def schedule_e_1_requirement(context):
    has_pass_through = fact(
        context,
        "taxpayer.has_rental_royalty_or_pass_through_income",
        type="boolean",
        label="Do you have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss?",
    )
    if not has_pass_through:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_e.section_0001",
                    "Personal income taxpayers who have rental, royalty and REMIC income\nor loss and farm rental income and expenses; income or loss from part-\nnerships and S corporations; and income or loss from grantortype trusts\nand non-Massachusetts estates or trusts are required to report income\nor loss from these sources on a Schedule E.",
                ),
            ],
        )

    has_rental_royalty = fact(
        context,
        "taxpayer.has_rental_real_estate_or_royalty_income",
        type="boolean",
        label="Do you have income or loss from rental real estate or royalties?",
    )
    if has_rental_royalty:
        return outcome(
            "required",
            reason="Taxpayer has income or loss from rental real estate or royalties and must file Schedule E-1.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_e.section_0001",
                    "Form 1 and Form 1 NR/PY filers must use Schedule E-1 to report income\nand loss from rental real estate and royalties. Separate Schedule(s) E-1\nmust be filed for each individual entity.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer does not have income or loss from rental real estate or royalties.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_e.section_0001",
                "Form 1 and Form 1 NR/PY filers must use Schedule E-1 to report income\nand loss from rental real estate and royalties. Separate Schedule(s) E-1\nmust be filed for each individual entity.",
            ),
        ],
    )
