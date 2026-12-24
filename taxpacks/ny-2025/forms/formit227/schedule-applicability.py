@decision_rule(target="ny.formit227", kind="schedule")
def form_it227(context):
    wants_to_contribute = election(
        context,
        "make_voluntary_contributions",
        label="Do you want to make voluntary contributions to any of the funds listed on Form IT-227?",
    )

    if wants_to_contribute:
        return outcome(
            "required",
            reason="Form IT-227 is required because you chose to make voluntary contributions to one or more New York State funds.",
            evidence=[
                instruction(
                    "ny.source_documents.it227_2025_fill_in.section_0001",
                    "If you would like to make voluntary contributions to any of the funds listed in Part 1, you must complete Form IT-227 and submit it with your return (Form IT-201, Resident Income Tax Return, or Form IT-203, Nonresident and Part-Year Resident Income Tax Return).",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-227 is not applicable because you do not wish to make voluntary contributions.",
        evidence=[
            instruction(
                "ny.source_documents.it227_2025_fill_in.section_0001",
                "If you would like to make voluntary contributions to any of the funds listed in Part 1, you must complete Form IT-227 and submit it with your return (Form IT-201, Resident Income Tax Return, or Form IT-203, Nonresident and Part-Year Resident Income Tax Return).",
            ),
        ],
    )
