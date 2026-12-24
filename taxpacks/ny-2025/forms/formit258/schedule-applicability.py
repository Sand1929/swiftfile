@decision_rule(target="ny.formit258", kind="schedule")
def nursing_home_assessment_credit_form_it258(context):
    wants_credit = election(
        context,
        "claim_nursing_home_assessment_credit",
        label="Do you elect to claim the nursing home assessment credit?",
    )
    if not wants_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the nursing home assessment credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it258_2025_fill_in.section_0003",
                    "File Form IT‑258 and transfer the amount of credit to your tax return as instructed (if you are an individual and you directly paid the assessment imposed on a residential health care facility).",
                )
            ],
        )

    directly_paid = fact(
        context,
        "paid_nursing_home_assessment_directly",
        type="boolean",
        label="Did you directly pay the assessment imposed on a New York residential health care facility?",
    )
    if not directly_paid:
        return outcome(
            "not_applicable",
            reason="This credit is only available to individuals who directly paid the assessment.",
            evidence=[
                instruction(
                    "ny.source_documents.it258_2025_fill_in.section_0002",
                    "This credit is only available to individuals who directly paid the assessment.",
                )
            ],
        )

    paid_through_ineligible_means = fact(
        context,
        "nursing_home_assessment_paid_through_ineligible_means",
        type="boolean",
        label="Was the assessment paid through private health insurance, with public funds (such as Medicaid), or by a trust or other entity?",
    )
    if paid_through_ineligible_means:
        return outcome(
            "not_applicable",
            reason="The credit is not available if the assessment is paid through private health insurance, with public funds (such as medicaid), or by a trust or other entity.",
            evidence=[
                instruction(
                    "ny.source_documents.it258_2025_fill_in.section_0002",
                    "The credit is not available if the assessment is paid through private health insurance, with public funds (such as medicaid), or by a trust or other entity.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form IT-258 is required to claim the nursing home assessment credit.",
        evidence=[
            instruction(
                "ny.source_documents.it258_2025_fill_in.section_0003",
                "File Form IT‑258 and transfer the amount of credit to your tax return as instructed (if you are an individual and you directly paid the assessment imposed on a residential health care facility).",
            )
        ],
    )
