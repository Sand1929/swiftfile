@decision_rule(target="ny.formit257", kind="schedule")
def claim_of_right_credit(context):
    if fact(
        context,
        "elected_federal_claim_of_right_deduction",
        type="boolean",
        label="Did you elect to take the federal deduction instead of the credit for claim of right income?",
    ):
        return outcome(
            "not_applicable",
            reason="Taxpayers who elect the federal deduction cannot claim the credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it257i_2025.section_0002",
                    "If you have federal claim of right income but elect to take the federal deduction instead of the credit, you cannot claim a credit for New York State, New York City, Yonkers, or MCTMT. Do not complete this form.",
                )
            ],
        )

    if not election(
        context,
        "claim_claim_of_right_credit",
        label="Do you elect to claim the claim of right credit?",
    ):
        return outcome(
            "not_applicable",
            reason="Taxpayer did not elect to claim the claim of right credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it257i_2025.section_0003",
                    "File Form IT-257 if you are an individual or estate or trust that qualifies for the claim of right credit.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for and elects to claim the claim of right credit.",
        evidence=[
            instruction(
                "ny.source_documents.it257i_2025.section_0003",
                "File Form IT-257 if you are an individual or estate or trust that qualifies for the claim of right credit. Complete all sections of this form that apply to you. You must submit Form IT-257 with your return.",
            )
        ],
    )
