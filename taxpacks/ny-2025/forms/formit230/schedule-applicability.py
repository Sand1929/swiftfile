@decision_rule(target="ny.formit230", kind="schedule")
def formit230(context):
    used_4972 = choice(
        context,
        "used_federal_form_4972",
        label="Part 1 – Did you use federal Form 4972 to figure your federal tax on lump-sum distributions? Yes",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )

    if used_4972 == "yes":
        return outcome(
            "required",
            reason="Taxpayer used federal Form 4972 to calculate tax on lump-sum distributions and must file Form IT-230.",
            evidence=[
                instruction(
                    "ny.source_documents.it230i_2025.section_0005",
                    "If you answered Yes, complete Form IT-230, using federal Form 4972 and the Part 2 and Part 3 instructions. Submit Form IT-230 and a copy of federal Form 4972 with Form IT-201, Form IT-203, or Form IT-205.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer did not use federal Form 4972 to figure tax on lump-sum distributions.",
        evidence=[
            instruction(
                "ny.source_documents.it230i_2025.section_0005",
                "If you answered No, do not complete the rest of Form IT-230.",
            ),
        ],
    )
