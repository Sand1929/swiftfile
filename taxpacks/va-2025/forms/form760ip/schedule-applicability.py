@decision_rule(target="va.form760ip", kind="schedule")
def form_760ip_extension_payment_voucher(context):
    required_all = instruction("va.source_documents.2025_form_760ip.section_0003", "Form 760IP is required if ALL of the following apply to you:")
    cannot_file_cite = instruction("va.source_documents.2025_form_760ip.section_0003", "You cannot file your individual income tax return by the due")
    no_tax_cite = instruction("va.source_documents.2025_form_760ip.section_0003", "Do not file Form 760IP if you determine that you do NOT owe")
    paper_cite = instruction("va.source_documents.2025_form_760ip.section_0003", "You submit your payment by paper check or money order.")
    electronic_mandate_cite = instruction("va.source_documents.2025_form_760ip.section_0001", "individuals must submit all income tax payments electronically if any payment")
    electronic_cite = instruction("va.source_documents.2025_form_760ip.section_0001", "exceeds $1,500 or the sum of all payments is expected to exceed $6,000. This includes estimated, extension, and return payments.")
    electronic_skip_cite = instruction("va.source_documents.2025_form_760ip.section_0009", "Do not file Form 760IP if no payment is due or if you make this")

    cannot_file = fact(context, "cannot_file_return_by_due_date", type="boolean", label="Are you unable to file your 2025 Virginia individual income tax return by the due date?")
    if not cannot_file:
        return outcome("not_applicable", reason="Taxpayer can file the return by the due date, so no extension payment voucher is needed.", evidence=[required_all, cannot_file_cite])

    line_1 = fact(context, "tentative_tax_expected_total_tax", type="money", label="Total Virginia income tax expected to owe")
    if line_1 is None:
        return outcome("not_applicable", reason="No payment is due on Form 760IP.", evidence=[no_tax_cite, electronic_skip_cite])

    line_2a = fact(context, "tentative_tax_virginia_withheld", type="money", label="a. Virginia income tax withheld")
    if line_2a is None:
        line_2a = dollars(0)
    line_2b = fact(context, "tentative_tax_estimated_payments", type="money", label="b. Virginia estimated tax payments")
    if line_2b is None:
        line_2b = dollars(0)
    line_2c = fact(context, "tentative_tax_prior_year_overpayment_credit", type="money", label="c. Overpayment credit from previous taxable year")
    if line_2c is None:
        line_2c = dollars(0)

    line_3 = line_2a + line_2b + line_2c
    payment_amount = max(dollars(0), line_1 - line_3)
    if payment_amount <= dollars(0):
        return outcome("not_applicable", reason="No payment is due on Form 760IP.", evidence=[no_tax_cite, electronic_skip_cite])

    if payment_amount > dollars(1500):
        return outcome("not_applicable", reason="Extension payment exceeds $1,500 and must be made electronically, so Form 760IP is not filed.", evidence=[electronic_mandate_cite, electronic_cite, electronic_skip_cite])

    if line_2b + payment_amount > dollars(6000):
        return outcome("not_applicable", reason="Estimated tax payments plus extension payment exceed $6,000, so all 2025 income tax payments must be made electronically.", evidence=[electronic_mandate_cite, electronic_cite, electronic_skip_cite])

    other_payment_exceeds = fact(context, "other_2025_income_tax_payment_exceeded_1500", type="boolean", label="Did any other 2025 Virginia income tax payment (estimated, extension, or return payment) exceed, or is any expected to exceed, $1,500?")
    if other_payment_exceeds:
        return outcome("not_applicable", reason="Another 2025 Virginia income tax payment exceeds $1,500, so all 2025 income tax payments must be submitted electronically.", evidence=[electronic_mandate_cite, electronic_cite, electronic_skip_cite])

    sum_exceeds = fact(context, "expected_total_2025_income_tax_payments_exceed_6000", type="boolean", label="Do you expect the sum of all your 2025 Virginia income tax payments (estimated, extension, and return payments) to exceed $6,000?")
    if sum_exceeds:
        return outcome("not_applicable", reason="Sum of all 2025 income tax payments is expected to exceed $6,000, so payments must be made electronically.", evidence=[electronic_mandate_cite, electronic_cite, electronic_skip_cite])

    paper = fact(context, "paying_extension_by_paper_check_or_money_order", type="boolean", label="Will you submit your extension payment by paper check or money order?")
    if paper:
        return outcome("required", reason="Taxpayer cannot file by the due date, owes tentative tax, is not subject to the electronic-payment mandate, and pays by paper check or money order.", evidence=[required_all, cannot_file_cite, paper_cite, electronic_mandate_cite, electronic_cite])

    return outcome("not_applicable", reason="Extension payment is made electronically, so Form 760IP is not filed.", evidence=[paper_cite, electronic_skip_cite])
