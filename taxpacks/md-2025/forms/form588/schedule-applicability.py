@decision_rule(target="md.form588", kind="schedule")
def direct_deposit_multiple_accounts_decision(context):
    refund_502 = semantic_value(context, "refund_amount", type="money", blank="zero")
    refund_505 = semantic_value(context, "form_505_refund_amount", type="money", blank="zero")
    refund_515 = semantic_value(context, "form_515_refund_amount", type="money", blank="zero")
    total_refund = refund_502 + refund_505 + refund_515

    if total_refund < dollars(1):
        return outcome(
            "not_applicable",
            reason="Direct deposit to multiple accounts is not applicable because the taxpayer does not have a refund of at least $1.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_588.section_0005",
                    "Each deposit must be at least $1. The total of Lines 1a, 2a, and 3a must equal the total amount of your refund.",
                ),
            ],
        )

    wants_split = election(
        context,
        "split_refund_direct_deposit",
        label="Do you want to directly deposit your refund into more than one account?",
    )

    if wants_split:
        return outcome(
            "required",
            reason="Form 588 is required to directly deposit a refund into more than one account.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_588.section_0004",
                    "Attach your completed Form 588 if you entered code 588 on your tax return. We are unable to effect direct deposit of your refund to more than one account if you fail to enter code 588 and attach this form to your tax return.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Taxpayer did not elect to directly deposit the refund into more than one account.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_588.section_0004",
                "We are unable to effect direct deposit of your refund to more than one account if you fail to enter code 588 and attach this form to your tax return.",
            ),
        ],
    )
