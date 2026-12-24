@decision_rule(target="md.form502b", kind="schedule")
def form502b_schedule(context):
    num_dependents = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Number of dependents",
    )

    if num_dependents is not None and num_dependents > 0:
        return outcome(
            "required",
            reason="Form 502B is required because you are claiming dependents.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0004",
                    "NOTE: Form 502B must be completed and attached to Form 505 if you are claiming dependents.",
                ),
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0004",
                    "Determine what exemptions you are entitled to and complete the appropriate area on the form, including the Social Security Numbers for children and other dependents on Form 502B.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form 502B is not applicable because you are not claiming dependents.",
        evidence=[
            instruction(
                "md.source_documents.2025_nonresident_booklet.section_0004",
                "NOTE: Form 502B must be completed and attached to Form 505 if you are claiming dependents.",
            ),
        ],
    )
