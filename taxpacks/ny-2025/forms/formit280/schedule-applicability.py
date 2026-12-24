@decision_rule(target="ny.formit280", kind="schedule")
def formit280(context):
    has_spouse_debt_offset = choice(
        context,
        "joint_refund_applied_to_spouse_debt",
        label="Did or will you have your joint refund or refundable credit applied against your spouse's past-due debt?",
        options={
            "no": "No",
            "yes": "Yes. Complete this form.",
        },
    )

    if has_spouse_debt_offset == "yes":
        return outcome(
            "required",
            reason="Form IT-280 is required to disclaim your spouse's debt and protect your portion of the joint refund or refundable credit.",
            evidence=[
                instruction(
                    "ny.source_documents.it280i_2025.section_0003",
                    "Place the completed Form IT-280 in front of your original\nForm IT-201, IT-203, IT-214, or NYC-210.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-280 is not applicable because your joint refund or refundable credit will not be applied against a debt owed solely by your spouse.",
        evidence=[
            instruction(
                "ny.source_documents.it280i_2025.section_0004",
                "New York State Form IT-280 is used only to protect\nyour portion of a joint refund from being applied against a\ndebt owed solely by your spouse.",
            ),
        ],
    )
