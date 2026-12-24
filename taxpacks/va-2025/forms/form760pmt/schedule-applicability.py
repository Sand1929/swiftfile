@decision_rule(target="va.form760pmt", kind="schedule")
def form_760pmt_payment_coupon(context):
    applies = instruction(
        "va.source_documents.2025_form_760_pmt.section_0002",
        "If you filed a 2025 Form 760, Form 760PY, or Form 763 and owe tax, but did not submit payment with the return",
    )
    electronic = instruction(
        "va.source_documents.2025_form_760_pmt.section_0001",
        "electronically if any payment exceeds $1,500 or the sum of all payments is expected to exceed $6,000.",
    )
    payment_types = instruction(
        "va.source_documents.2025_form_760_pmt.section_0001",
        "includes estimated, extension, and return payments.",
    )
    enclosed_payment = instruction(
        "va.source_documents.2025_form_760_pmt.section_0003",
        "The amount of the enclosed payment.",
    )
    check_payment = instruction(
        "va.source_documents.2025_form_760_pmt.section_0003",
        "Make sure that your SSN is written on the check.",
    )

    resident_owe = semantic_value(context, "amount_you_owe", type="money", blank="zero")
    part_year_owe = semantic_value(context, "part_year_resident_amount_you_owe", type="money", blank="zero")
    nonresident_owe = semantic_value(context, "nonresident_amount_you_owe", type="money", blank="zero")

    balance_due = resident_owe > dollars(0) or part_year_owe > dollars(0) or nonresident_owe > dollars(0)
    if not balance_due:
        return outcome(
            "not_applicable",
            reason="No balance is due on a filed 2025 Form 760, 760PY, or 763.",
            evidence=[applies],
        )

    is_farmer_fisherman_or_seaman = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
    )
    if is_farmer_fisherman_or_seaman:
        return outcome(
            "not_applicable",
            reason="Qualifying farmers, fishermen, and merchant seamen must use Form 760-PFF instead of Form 760-PMT.",
            evidence=[applies],
        )

    paid_with_return = fact(
        context,
        "balance_due_paid_with_return",
        type="boolean",
        label="Did you submit payment of the balance due with your filed return?",
    )
    if paid_with_return:
        return outcome(
            "not_applicable",
            reason="The balance due was paid with the return.",
            evidence=[applies],
        )

    amount = fact(context, "payment_amount", type="money", label="Amount of Payment")
    if amount is None or amount <= dollars(0):
        return outcome(
            "not_applicable",
            reason="No positive payment amount is being submitted with this coupon.",
            evidence=[applies, enclosed_payment],
        )
    if amount > dollars(1500):
        return outcome(
            "not_applicable",
            reason="Payment exceeds $1,500 and must be made electronically.",
            evidence=[electronic],
        )

    extension_payment = semantic_value(context, "payment_amount", type="money", blank="zero")
    if extension_payment > dollars(1500):
        return outcome(
            "not_applicable",
            reason="Your 2025 Form 760-IP extension payment exceeds $1,500, so all 2025 income tax payments must be submitted electronically.",
            evidence=[electronic, payment_types],
        )

    estimated_payments = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="Estimated tax payments for taxable year 2025 (from Form 760ES)",
    )
    if estimated_payments is None:
        estimated_payments = dollars(0)

    if estimated_payments + extension_payment + amount > dollars(6000):
        return outcome(
            "not_applicable",
            reason="The sum of your 2025 estimated, extension, and return payments exceeds $6,000, so payment must be made electronically.",
            evidence=[electronic, payment_types],
        )

    other_payment_over_1500 = fact(
        context,
        "other_2025_income_tax_payment_exceeded_1500",
        type="boolean",
        label="Did any other 2025 Virginia income tax payment (estimated, extension, or return payment) exceed, or is any expected to exceed, $1,500?",
    )
    if other_payment_over_1500:
        return outcome(
            "not_applicable",
            reason="Another 2025 Virginia income tax payment exceeded $1,500, so all 2025 income tax payments must be submitted electronically.",
            evidence=[electronic, payment_types],
        )

    exceeds_total = fact(
        context,
        "expected_total_2025_income_tax_payments_exceed_6000",
        type="boolean",
        label="Do you expect the sum of all your 2025 Virginia income tax payments (estimated, extension, and return payments) to exceed $6,000?",
    )
    if exceeds_total:
        return outcome(
            "not_applicable",
            reason="Total 2025 payments are expected to exceed $6,000, so payment must be made electronically.",
            evidence=[electronic, payment_types],
        )

    paying_by_check = fact(
        context,
        "paying_by_check_or_mail",
        type="boolean",
        label="Are you submitting this payment by check and mail rather than electronically?",
    )
    if not paying_by_check:
        return outcome(
            "not_applicable",
            reason="Payment is not being submitted by paper check and mail, so Form 760-PMT is not needed.",
            evidence=[applies, check_payment],
        )

    return outcome(
        "required",
        reason="Tax is owed on a filed return, was not paid with the return, is eligible for check payment, and is being submitted by paper check and mail with Form 760-PMT.",
        evidence=[applies, electronic, check_payment],
    )
