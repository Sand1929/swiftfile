@decision_rule(target="federal.schedule8812", kind="schedule")
def schedule8812_requirement(context):
    num_qualifying_children = (fact(
        context,
        "qualifying_children_under_17_count",
        type="whole_number",
        label="Number of qualifying children under age 17 with the required social security number",
    ) or 0)
    num_other_dependents = (fact(
        context,
        "other_dependents_count",
        type="whole_number",
        label="Number of other dependents, including any qualifying children who are not under age 17 or who do not have the required social security number",
    ) or 0)

    if num_qualifying_children > 0 or num_other_dependents > 0:
        return outcome(
            "required",
            reason="Schedule 8812 is required to figure the child tax credit, credit for other dependents, or additional child tax credit.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040s8.section_0005",
                    "Use Schedule 8812 (Form 1040) to figure your child tax credit\n(CTC), credit for other dependents (ODC), and additional child\ntax credit (ACTC).",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule 8812 is not applicable because the taxpayer has no qualifying children or other dependents for the credits.",
        evidence=[
            instruction(
                "federal.source_documents.i1040s8.section_0005",
                "Use Schedule 8812 (Form 1040) to figure your child tax credit\n(CTC), credit for other dependents (ODC), and additional child\ntax credit (ACTC).",
            )
        ],
    )
