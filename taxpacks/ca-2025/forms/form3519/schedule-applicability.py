@decision_rule(target="ca.form3519", kind="schedule")
def form3519_payment_voucher_required(context):
    extension_cite = instruction("ca.source_documents.2025_3519.section_0002", "If you file your tax return by October 15, 2026 (fiscal year filer – see instructions), the automatic extension will apply.")
    filing_late = election(
        context,
        "form3519_filing_under_automatic_extension",
        label="Will you be unable to file your 2025 Form 540/540NR by your original due date (April 15, 2026 for calendar-year filers, June 15, 2026 if residing or traveling outside the USA on April 15, 2026, or the 15th day of the 4th month following the close of the fiscal year for fiscal-year filers) and are filing under the automatic extension?",
    )
    if not filing_late:
        return outcome("not_applicable", reason="Return is filed by the original due date, so any tax is paid with the return rather than with FTB 3519.", evidence=[extension_cite])

    no_tax_cite = instruction("ca.source_documents.2025_3519.section_0002", "Stop here. You have no tax due. Do not mail form FTB 3519.")
    tax_due_cite = instruction("ca.source_documents.2025_3519.section_0002", "Tax due. Is line 1 more than line 3?")

    nr_total_tax = semantic_value(context, "ca.form540nr.total_tax", type="money")
    if nr_total_tax is not None:
        line_1 = nr_total_tax
        ca_withheld = fact(
            context,
            "ca.form540nr.ca_income_tax_withheld",
            type="money",
            label="California income tax withheld",
        )
        withholding_592b_593 = fact(
            context,
            "ca.form540nr.withholding_form_592b_593",
            type="money",
            label="Withholding (Form 592-B and/or Form 593)",
        )
        motion_picture_credit = fact(
            context,
            "ca.form540nr.refundable_motion_picture_credit",
            type="money",
            label="Refundable Program 4.0 California Motion Picture and Television Production Credit",
        )
        eitc = semantic_value(
            context,
            "part_year_resident_california_earned_income_tax_credit",
            type="money",
            blank="zero",
        )
        yctc = semantic_value(
            context,
            "part_year_resident_young_child_tax_credit",
            type="money",
            blank="zero",
        )
        fytc = semantic_value(
            context,
            "part_year_resident_foster_youth_tax_credit",
            type="money",
            blank="zero",
        )
    else:
        resident_total_tax = semantic_value(context, "total_tax", type="money")
        if resident_total_tax is None:
            return outcome("not_applicable", reason="No tax due on the worksheet; do not mail FTB 3519.", evidence=[tax_due_cite, no_tax_cite])
        line_1 = resident_total_tax
        ca_withheld = fact(
            context,
            "ca_income_tax_withheld",
            type="money",
            label="California income tax withheld",
        )
        withholding_592b_593 = fact(
            context,
            "withholding_form_592b_or_593",
            type="money",
            label="Withholding (Form 592-B and/or Form 593)",
        )
        motion_picture_credit = fact(
            context,
            "refundable_motion_picture_credit",
            type="money",
            label="Refundable Program 4.0 California Motion Picture and Television Production Credit",
        )
        eitc = semantic_value(
            context,
            "california_earned_income_tax_credit",
            type="money",
            blank="zero",
        )
        yctc = semantic_value(
            context,
            "young_child_tax_credit",
            type="money",
            blank="zero",
        )
        fytc = semantic_value(
            context,
            "foster_youth_tax_credit",
            type="money",
            blank="zero",
        )

    claim_of_right_credit = fact(
        context,
        "claim_of_right_credit_irc_1341",
        type="money",
        label="Claim of right credit (IRC Section 1341)",
    )
    estimated_payments = fact(
        context,
        "ca_estimated_tax_payments_other",
        type="money",
        label="California estimated tax payments and amount applied from 2024 return",
    )
    other_payments = fact(
        context,
        "form3519_other_payments_and_credits",
        type="money",
        label="Other payments and credits (excluding EITC, YCTC, FYTC, and return credits)",
    )

    line_2a = (
        (ca_withheld if ca_withheld is not None else dollars(0))
        + (withholding_592b_593 if withholding_592b_593 is not None else dollars(0))
    )
    line_2b = estimated_payments if estimated_payments is not None else dollars(0)
    line_2c = (
        (motion_picture_credit if motion_picture_credit is not None else dollars(0))
        + (claim_of_right_credit if claim_of_right_credit is not None else dollars(0))
        + eitc
        + yctc
        + fytc
        + (other_payments if other_payments is not None else dollars(0))
    )
    line_3 = line_2a + line_2b + line_2c
    payment_amount = round_dollars(line_1 - line_3) if line_1 > line_3 else dollars(0)

    if payment_amount <= dollars(0):
        return outcome("not_applicable", reason="No tax due on the worksheet; do not mail FTB 3519.", evidence=[tax_due_cite, no_tax_cite])

    epay_cite = instruction("ca.source_documents.2025_3519.section_0002", "If you meet the requirements of the Mandatory e-Pay program, you must make all payments electronically, regardless of the taxable year or amount.")
    prior_payment_over_20000 = fact(
        context,
        "mandatory_epay_prior_payment_over_20000",
        type="boolean",
        label="Have you previously made a California estimated tax or extension payment exceeding $20,000? (The first triggering payment does not have to be made electronically.)",
    )
    prior_return_over_80000 = False
    if not prior_payment_over_20000:
        prior_return_over_80000 = fact(
            context,
            "mandatory_epay_prior_return_over_80000",
            type="boolean",
            label="Have you previously filed an original California tax return with a total tax liability over $80,000?",
        )
    if prior_payment_over_20000 or prior_return_over_80000:
        waiver_granted = fact(
            context,
            "mandatory_epay_waiver_granted",
            type="boolean",
            label="Did the Franchise Tax Board grant you a waiver from the Mandatory e-Pay requirement?",
        )
        if not waiver_granted:
            return outcome("not_applicable", reason="Mandatory e-Pay requires electronic payment because a prior threshold was met without an FTB waiver; FTB 3519 is not mailed.", evidence=[epay_cite])

    check_cite = instruction("ca.source_documents.2025_3519.section_0002", "For check or money order payments, using black or blue ink, complete your check or money order and form FTB 3519.")
    online_cite = instruction("ca.source_documents.2025_3519.section_0002", "For online payments, donot mail the form")
    pay_by_check = election(context, "form3519_pay_by_check_or_money_order", label="Will you pay the extension tax due by check or money order?")
    if pay_by_check:
        return outcome("required", reason="Tax is due under the automatic extension and is paid by check or money order with FTB 3519.", evidence=[tax_due_cite, check_cite])
    return outcome("not_applicable", reason="Tax due is paid online; do not mail FTB 3519.", evidence=[online_cite])
