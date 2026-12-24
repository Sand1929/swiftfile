@decision_rule(target="ny.formit2", kind="schedule")
def it2_schedule_requirement(context):
    received_w2 = fact(
        context,
        "received_w2",
        type="boolean",
        label="Did you (and if filing jointly, your spouse) receive federal Form(s) W-2?",
    )
    if received_w2:
        return outcome(
            "required",
            reason="Form IT-2 is required because you received federal Form(s) W-2.",
            evidence=[
                instruction(
                    "ny.source_documents.it2_2025_fill_in.section_0001",
                    "You must complete Form IT-2, Summary of W-2 Statements, if you file a New York State (NYS) income tax return and you received federal Form(s) W-2, Wage and Tax Statement.",
                ),
            ],
        )

    received_foreign_earned_income = fact(
        context,
        "received_foreign_earned_income",
        type="boolean",
        label="Did you receive foreign earned income?",
    )
    if received_foreign_earned_income:
        return outcome(
            "required",
            reason="Form IT-2 is required because you received foreign earned income without a federal Form W-2.",
            evidence=[
                instruction(
                    "ny.source_documents.it2_2025_fill_in.section_0001",
                    "If you received foreign earned income but did not receive a federal Form W-2 you must also complete Form IT-2.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-2 is not required because you did not receive federal Form(s) W-2 or foreign earned income.",
        evidence=[
            instruction(
                "ny.source_documents.it2_2025_fill_in.section_0001",
                "You must complete Form IT-2, Summary of W-2 Statements, if you file a New York State (NYS) income tax return and you received federal Form(s) W-2, Wage and Tax Statement.",
            ),
        ],
    )
