@decision_rule(target="ny.formit182", kind="schedule")
def formit182(context):
    is_nonresident_or_part_year = fact(
        context,
        "is_nonresident_or_part_year_resident",
        type="boolean",
        label="Are you a nonresident or part-year resident individual, estate, or trust?",
    )
    if not is_nonresident_or_part_year:
        return outcome(
            "not_applicable",
            reason="Form IT-182 is only filed by nonresident or part-year resident individuals, estates, or trusts.",
            evidence=[
                instruction(
                    "ny.source_documents.it182_2025_fill_in.section_0002",
                    "Nonresident or part-year resident individuals, estates or trusts must file Form IT-182, Passive Activity Loss Limitations, to report the amount of allowed passive activity losses from New York sources for the current tax year.",
                )
            ],
        )

    has_ny_pal = fact(
        context,
        "has_ny_passive_activity_loss",
        type="boolean",
        label="Do you have passive activity losses from New York sources for the current tax year?",
    )
    if not has_ny_pal:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have passive activity losses from New York sources.",
            evidence=[
                instruction(
                    "ny.source_documents.it182_2025_fill_in.section_0002",
                    "Nonresident or part-year resident individuals, estates or trusts must file Form IT-182, Passive Activity Loss Limitations, to report the amount of allowed passive activity losses from New York sources for the current tax year.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Nonresident or part-year resident individuals, estates, or trusts with passive activity losses from New York sources must file Form IT-182.",
        evidence=[
            instruction(
                "ny.source_documents.it182_2025_fill_in.section_0002",
                "Nonresident or part-year resident individuals, estates or trusts must file Form IT-182, Passive Activity Loss Limitations, to report the amount of allowed passive activity losses from New York sources for the current tax year.",
            )
        ],
    )
