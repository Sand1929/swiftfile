@decision_rule(target="ma.schedulee3", kind="schedule")
def schedule_e3_filing_decision(context):
    schedule_e_scope = instruction(
        "ma.source_documents.2025_schedule_e.section_0001",
        "Personal income taxpayers who have rental, royalty and REMIC income\nor loss and farm rental income and expenses; income or loss from part-\nnerships and S corporations; and income or loss from grantortype trusts\nand non-Massachusetts estates or trusts are required to report income\nor loss from these sources on a Schedule E.",
    )
    schedule_e3_rule = instruction(
        "ma.source_documents.2025_schedule_e.section_0001",
        "Form 1 and Form 1 NR/PY filers must use Schedule E-3 to report income\nand loss from estates, trusts, REMICs and farms. Separate Schedule(s)\nE-3 must be filed for each individual entity.",
    )

    has_pass_through_income = fact(
        context,
        "taxpayer.has_rental_royalty_or_pass_through_income",
        type="boolean",
        label="Do you have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss?",
    )
    if not has_pass_through_income:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have rental, royalty, REMIC, partnership, S corporation, estate, trust, or farm rental income or loss.",
            evidence=[schedule_e_scope, schedule_e3_rule],
        )

    has_estate_trust_income = fact(
        context,
        "taxpayer.has_estate_trust_remic_or_farm_income",
        type="boolean",
        label="Do you have income or loss from estates, trusts, REMICs, or farm rentals (from U.S. Form 4835)?",
    )
    if not has_estate_trust_income:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have income or loss from estates, trusts, REMICs, or farm rentals (from U.S. Form 4835).",
            evidence=[schedule_e_scope, schedule_e3_rule],
        )

    return outcome(
        "required",
        reason="Taxpayer has income or loss from estates, trusts, REMICs, or farm rentals (from U.S. Form 4835) and must file Schedule E-3.",
        evidence=[schedule_e_scope, schedule_e3_rule],
    )
