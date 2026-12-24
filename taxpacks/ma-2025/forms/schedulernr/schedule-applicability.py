@decision_rule(target="ma.schedulernr", kind="schedule")
def schedulernr(context):
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if is_full_year_resident:
        return outcome(
            "not_applicable",
            reason="Schedule R/NR does not apply to full-year Massachusetts residents.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A from\n"
                    "both Massachusetts and non-Massachusetts\n"
                    "sources that you received while a nonresident.",
                ),
            ],
        )

    residency = choice(
        context,
        "residency_status",
        label="Fill in one only. See instructions: Nonresident",
        options={
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )

    if residency == "both_nonresident_and_part_year_resident":
        return outcome(
            "required",
            reason="Schedule R/NR is required for taxpayers who were both a nonresident and a part-year resident during the tax year.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A that\n"
                    "you received while a Massachusetts resident.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                    "Enter the amount of income from column A from\n"
                    "both Massachusetts and non-Massachusetts\n"
                    "sources that you received while a nonresident.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule R/NR is only applicable to taxpayers who were both a nonresident and a part-year resident during the tax year.",
        evidence=[
            instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0001",
                "Enter the amount of income from column A from\n"
                "both Massachusetts and non-Massachusetts\n"
                "sources that you received while a nonresident.",
            ),
        ],
    )
