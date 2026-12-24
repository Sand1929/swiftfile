@decision_rule(target="ma.schedulelp", kind="schedule")
def schedule_lp_filing_requirement(context):
    claims_lead_paint_credit = election(
        context,
        "taxpayer.claims_lead_paint_credit",
        label="Do you elect to claim the Lead Paint Credit on your Massachusetts return?",
    )
    if claims_lead_paint_credit:
        return outcome(
            "required",
            reason="Taxpayers claiming the Lead Paint Credit must complete and enclose Schedule LP with their return.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_lp.section_0008",
                    "You must complete and enclose Schedule LP with your return. Failure to do so will result in this credit being disallowed on your tax return and an adjustment of your reported tax.",
                ),
            ],
        )
    return outcome(
        "not_applicable",
        reason="Taxpayer is not claiming the Lead Paint Credit.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_lp.section_0008",
                "You are entitled to claim a Lead Paint Credit in the taxable year in which compliance is certified or in the year in which the payment for the deleading occurs, whichever is later.",
            ),
        ],
    )
