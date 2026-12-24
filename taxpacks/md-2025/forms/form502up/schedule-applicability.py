@decision_rule(target="md.form502up", kind="schedule")
def form502up(context):
    if fact(
        context,
        "attaching_form_502up",
        type="boolean",
        label="Check here if you are attaching Form 502UP.",
    ):
        return outcome(
            "required",
            reason="Taxpayer elected to complete and submit Form 502UP with their tax return.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502up.section_0002",
                    "If you believe you are liable for interest for one of the reasons outlined above, or if you believe you are not liable for interest due to an unequal distribution of income, complete and submit this form with your tax return.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer is not attaching Form 502UP; the Comptroller will calculate any interest due.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502up.section_0002",
                "If you want us to figure the interest for you, complete your return as usual. Do not file Form 502UP. You will be notified of any interest due.",
            ),
        ],
    )
