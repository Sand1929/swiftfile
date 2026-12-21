@decision_rule(target="ca.form5805f", kind="schedule")
def form5805f_filing_requirement(context):
    is_farmer = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="At least two-thirds of your 2024 or 2025 gross income is from farming or fishing",
    )
    if not is_farmer:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not a farmer or fisherman.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_5805_f_instructions.section_0004",
                    "You are a farmer or ﬁsherman if at least two-thirds of your 2024 or 2025 gross income is from farming or ﬁshing.",
                ),
                instruction(
                    "ca.source_documents.2025_5805_f_instructions.section_0004",
                    "If you determine that you are not a farmer or ﬁsherman, do not use this form. Instead, use form FTB 5805,\nUnderpayment of Estimated Tax by Individuals and Fiduciaries, to determine if you owe an estimated tax penalty.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Farmers and fishermen must attach Form FTB 5805F to Form 540, Form 540NR, or Form 541 even if they do not owe a penalty.",
        evidence=[
            instruction(
                "ca.source_documents.2025_5805_f_instructions.section_0004",
                "You are a farmer or ﬁsherman if at least two-thirds of your 2024 or 2025 gross income is from farming or ﬁshing.",
            ),
            instruction(
                "ca.source_documents.2025_5805_f_instructions.section_0009",
                "Important: Even if you do not owe a penalty, do both of the following:",
            ),
            instruction(
                "ca.source_documents.2025_5805_f_instructions.section_0009",
                "Attach this form to the back of your Form 540, Form 540NR, or Form 541.",
            ),
            instruction(
                "ca.source_documents.2025_5805_f_instructions.section_0009",
                "Check the box on Form 540, line 113; Form 540NR, line 123; or Form 541, line 45 if you are a farmer or a\nﬁsherman. This helps the Franchise Tax Board (FTB) identify you as a farmer or ﬁsherman and correctly process\nyour tax return.",
            ),
        ],
    )
