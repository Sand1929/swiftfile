@decision_rule(target="va.form760pff", kind="schedule")
def form_760pff_payment_coupon(context):
    only_ffm = instruction("va.source_documents.2025_form_760_pff.section_0001", "Form 760-PFF is only to be used by Farmers, Fishermen, and Merchant Seamen.")
    all_electronic = instruction("va.source_documents.2025_form_760_pff.section_0001", "individuals must submit all income tax payments electronically if any")
    electronic = instruction("va.source_documents.2025_form_760_pff.section_0001", "payment exceeds $1,500 or the sum of all payments is expected to exceed $6,000")
    includes = instruction("va.source_documents.2025_form_760_pff.section_0001", "This includes estimated, extension, and")
    previously_filed = instruction("va.source_documents.2025_form_760_pff.section_0002", "If you filed a 2025 Form 760, Form 760PY, or Form 763 and owe tax, but did not send in your payment with the return, use")
    payment_enclosed = instruction("va.source_documents.2025_form_760_pff.section_0003", "The amount of the enclosed payment.")
    mail_check = instruction("va.source_documents.2025_form_760_pff.section_0004", "Complete this form and mail it with your check to the address shown on the form.")

    is_ffm = fact(context, "qualifying_farmer_fisherman_or_merchant_seaman", type="boolean", label="Qualifying farmer, fisherman or merchant seaman")
    if not is_ffm:
        return outcome("not_applicable", reason="Form 760-PFF is only for qualifying farmers, fishermen, and merchant seamen.", evidence=[only_ffm])

    resident_owe = semantic_value(context, "amount_you_owe", type="money", blank="zero")
    part_year_owe = semantic_value(context, "part_year_resident_amount_you_owe", type="money", blank="zero")
    nonresident_owe = semantic_value(context, "nonresident_amount_you_owe", type="money", blank="zero")

    balance_due = resident_owe > dollars(0) or part_year_owe > dollars(0) or nonresident_owe > dollars(0)
    if not balance_due:
        return outcome("not_applicable", reason="No balance is due on a filed 2025 Form 760, 760PY, or 763.", evidence=[previously_filed])

    paid_with_return = fact(context, "balance_due_paid_with_return", type="boolean", label="Did you submit payment of the balance due with your filed return?")
    if paid_with_return:
        return outcome("not_applicable", reason="The balance due was paid with the return.", evidence=[previously_filed])

    amount = fact(context, "tax_payment.amount", type="money", label="Amount of Payment")
    if amount is None or amount <= dollars(0):
        return outcome("not_applicable", reason="No payment amount is being submitted with Form 760-PFF.", evidence=[previously_filed, payment_enclosed])

    if amount > dollars(1500):
        return outcome("not_applicable", reason="The payment exceeds $1,500, so all income tax payments must be made electronically.", evidence=[all_electronic, electronic])

    other_payment_over_1500 = fact(context, "other_2025_income_tax_payment_exceeded_1500", type="boolean", label="Did any other 2025 Virginia income tax payment (estimated, extension, or return payment) exceed $1,500?")
    if other_payment_over_1500:
        return outcome("not_applicable", reason="Another 2025 Virginia income tax payment exceeded $1,500, so all income tax payments must be made electronically.", evidence=[all_electronic, electronic, includes])

    expected_total = fact(context, "expected_total_2025_income_tax_payments", type="money", label="Expected total of all your 2025 Virginia income tax payments (estimated, extension, and return payments)")
    if expected_total is not None and expected_total > dollars(6000):
        return outcome("not_applicable", reason="The sum of all 2025 income tax payments is expected to exceed $6,000, so all income tax payments must be made electronically.", evidence=[all_electronic, electronic, includes])

    paying_by_check_or_mail = fact(context, "paying_by_check_or_mail", type="boolean", label="Are you submitting this payment by check and mail rather than electronically?")
    if not paying_by_check_or_mail:
        return outcome("not_applicable", reason="Form 760-PFF is only used when mailing a check rather than paying electronically.", evidence=[mail_check])

    return outcome("required", reason="Qualifying farmer, fisherman, or merchant seaman mailing a check for tax due on a previously filed 2025 return within the electronic payment thresholds.", evidence=[only_ffm, previously_filed, electronic, mail_check])
