@decision_rule(target="ma.formm8379", kind="schedule")
def form_m8379(context):
    joint_refund_applied_to_joint_debt = fact(
        context,
        "joint_refund_applied_to_joint_debt",
        type="boolean",
        label="Has your joint refund been or will it be applied to past due tax owed jointly to the Commonwealth of Massachusetts?",
    )
    if joint_refund_applied_to_joint_debt:
        return outcome(
            "not_applicable",
            reason="Form M-8379 cannot be filed if your joint refund has been or will be applied to past due tax owed jointly to Massachusetts.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "your joint refund has been or will be applied to past due tax owed jointly\nto the Commonwealth of Massachusetts;",
                )
            ],
        )

    liable_for_past_due_ma_tax = fact(
        context,
        "liable_for_past_due_ma_tax",
        type="boolean",
        label="Are you liable for any past due tax payments to the Commonwealth of Massachusetts?",
    )
    if liable_for_past_due_ma_tax:
        return outcome(
            "not_applicable",
            reason="Form M-8379 cannot be filed if you are liable for any past due tax payments to Massachusetts.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "you are liable for any past due tax payments to the Commonwealth of\nMassachusetts.",
                )
            ],
        )

    filed_joint_with_spouse_debt = fact(
        context,
        "filed_joint_with_spouse_debt",
        type="boolean",
        label="Did you file a joint Massachusetts tax return with an overpayment applied against the past due income tax debt of your spouse?",
    )
    if not filed_joint_with_spouse_debt:
        return outcome(
            "not_applicable",
            reason="Form M-8379 is only applicable if you filed a joint Massachusetts tax return with an overpayment applied against your spouse's past due income tax debt.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "you filed a joint Massachusetts tax return with an overpayment applied\nagainst the past due income tax debt of your spouse;",
                )
            ],
        )

    received_income = fact(
        context,
        "received_income",
        type="boolean",
        label="Did you receive income during the tax year at issue?",
    )
    if not received_income:
        return outcome(
            "not_applicable",
            reason="Form M-8379 is only applicable if you received income.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "you received income; and",
                )
            ],
        )

    made_tax_payments = fact(
        context,
        "made_tax_payments",
        type="boolean",
        label="Did you make tax payments through withholding or estimated tax payments?",
    )
    if not made_tax_payments:
        return outcome(
            "not_applicable",
            reason="Form M-8379 is only applicable if you made tax payments through withholding or estimated tax payments.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "you made tax payments through withholding or estimated tax payments.",
                ),
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "you, as an individual, filed jointly but made no tax payments for the tax\nyear at issue; or",
                ),
            ],
        )

    elect_m8379 = election(
        context,
        "elect_m8379",
        label="Do you elect to file Form M-8379 to claim your nondebtor spouse refund allocation?",
    )
    if elect_m8379:
        return outcome(
            "required",
            reason="You are eligible and have elected to file Form M-8379.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_8379.section_0003",
                    "You may file this form if:",
                )
            ],
        )

    return outcome(
        "optional",
        reason="You are eligible to file Form M-8379 to claim a nondebtor spouse refund allocation.",
        evidence=[
            instruction(
                "ma.source_documents.2025_form_m_8379.section_0003",
                "You may file this form if:",
            )
        ],
    )
