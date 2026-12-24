@decision_rule(target="ma.schedulee2", kind="schedule")
def schedulee2(context):
    has_schedule_e_income = fact(
        context,
        "taxpayer.has_rental_royalty_or_pass_through_income",
        type="boolean",
        label="Do you have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss?",
    )
    if not has_schedule_e_income:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_e.section_0001",
                    "Personal income taxpayers who have rental, royalty and REMIC income\nor loss and farm rental income and expenses; income or loss from part-\nnerships and S corporations; and income or loss from grantortype trusts\nand non-Massachusetts estates or trusts are required to report income\nor loss from these sources on a Schedule E.",
                )
            ],
        )
    has_partnership_or_s_corp_income = fact(
        context,
        "taxpayer.has_partnership_or_s_corporation_income",
        type="boolean",
        label="Did you have partnership or S corporation income or loss?",
    )
    if has_partnership_or_s_corp_income:
        return outcome(
            "required",
            reason="Taxpayer has income or loss from partnerships or S corporations.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_e.section_0001",
                    "Form 1 and Form 1 NR/PY filers must use Schedule E-2 to report income\nand loss from partnerships and S corporations.",
                )
            ],
        )
    return outcome(
        "not_applicable",
        reason="Taxpayer does not have income or loss from partnerships or S corporations.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_e.section_0001",
                "Form 1 and Form 1 NR/PY filers must use Schedule E-2 to report income\nand loss from partnerships and S corporations.",
            )
        ],
    )
