@decision_rule(target="md.formpv", kind="schedule")
def formpv_schedule(context):
    pay_by_check = election(
        context,
        "pay_by_check_or_money_order",
        label="Are you paying by check or money order?",
    )
    if not pay_by_check:
        return outcome(
            "not_applicable",
            reason="Form PV is not needed if you are paying electronically or not sending a payment.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_pv.section_0001",
                    "You do not need to complete\nthis form if you are paying electronically (not sending a\ncheck or money order) for your balance due.",
                ),
                instruction(
                    "md.source_documents.2025_pv_worksheet.section_0024",
                    "If filing and paying electronically or by credit card, do not submit Form PV.",
                ),
            ],
        )

    ptype = choice(
        context,
        "payment_type",
        label="Payment type",
        options={
            "estimated_payment_502d": "Estimated Payment/Quarterly (502D)",
            "extension_payment_502e": "Extension Payment (502E)",
            "resident_return_502": "Payment with resident return (502)",
            "nonresident_return_505": "Payment with nonresident return (505)",
        },
    )

    if ptype == "resident_return_502":
        due_502 = semantic_value(context, "total_amount_due", type="money")
        if due_502 is not None and due_502 <= dollars(0):
            return outcome(
                "not_applicable",
                reason="Form PV should never be mailed without a payment, and there is no balance due on Form 502.",
                evidence=[
                    instruction(
                        "md.source_documents.2025_pv_worksheet.section_0015",
                        "When should Form PV be mailed without a payment?\nNever.",
                    )
                ],
            )

    if ptype == "nonresident_return_505":
        due_505 = semantic_value(context, "nonresident_total_amount_due", type="money")
        if due_505 is not None and due_505 <= dollars(0):
            return outcome(
                "not_applicable",
                reason="Form PV should never be mailed without a payment, and there is no balance due on Form 505.",
                evidence=[
                    instruction(
                        "md.source_documents.2025_pv_worksheet.section_0015",
                        "When should Form PV be mailed without a payment?\nNever.",
                    )
                ],
            )

    return outcome(
        "required",
        reason="Form PV is required to accompany a check or money order for payment of Maryland tax balance due, estimated tax, or extension.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_pv.section_0001",
                "The Form PV is a payment voucher you will send with your check\nor money order for any balance due in the “Total Amount Due”\nline of your Forms 502 and 505, Estimated Tax Payments\nand Extension Payments.",
            )
        ],
    )
