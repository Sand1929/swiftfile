@decision_rule(target="va.schedulea", kind="schedule")
def schedule_a_filing_requirement(context):
    federal_itemized_claimed = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )

    if federal_itemized_claimed:
        return outcome(
            "required",
            reason="You must enclose Virginia Schedule A because you claim itemized deductions on your return.",
            evidence=[
                instruction(
                    "va.source_documents.2025_schedule_a_instructions.section_0002",
                    "You must claim the same type of deductions\n(standard or itemized) on your Virginia return as you claimed\non your federal return.",
                ),
                instruction(
                    "va.source_documents.2025_schedule_a_instructions.section_0002",
                    "Be sure to enclose Virginia\nSchedule A with your return if you claim itemized deductions.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="You may not claim itemized deductions on your Virginia return if you claimed the standard deduction on your federal return.",
        evidence=[
            instruction(
                "va.source_documents.2025_schedule_a_instructions.section_0002",
                "As a result, you may not claim itemized\ndeductions on your Virginia return if you claimed the standard\ndeduction on your federal return.",
            ),
        ],
    )
