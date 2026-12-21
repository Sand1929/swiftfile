@decision_rule(target="ca.form3522", kind="schedule")
def form3522_llc_tax_voucher(context):
    subject_cite = instruction("ca.source_documents.2025_3522.section_0001", "An LLC should use this voucher if any of the following apply:")
    pay_cite = instruction("ca.source_documents.2025_3522.section_0001", "Use form FTB 3522, LLC Tax Voucher, to pay the annual limited liability company (LLC) tax of $800 for taxable year 2025.")
    who_cite = instruction("ca.source_documents.2025_3522.section_0002", "Every LLC that is doing business in California or that has articles of organization accepted or a certificate of registration issued by the SOS is subject to the $800 annual LLC tax.")
    electronic_cite = instruction("ca.source_documents.2025_3522.section_0005", "If no payment is due or paid electronically, do not mail this voucher.")
    no_payment_due_cite = instruction("ca.source_documents.2025_3522.section_0007", "IF NO PAYMENT IS DUE, DO NOT MAIL THIS VOUCHER")

    articles_accepted = fact(context, "llc_articles_accepted_by_sos", type="boolean", label="Does the LLC have articles of organization accepted by the California Secretary of State (SOS)?")
    registration_issued = fact(context, "llc_certificate_of_registration_issued_by_sos", type="boolean", label="Does the LLC have a certificate of registration issued by the California Secretary of State (SOS)?") or fact(context, "llc_certificate_of_registration_issued", type="boolean", label="Does the LLC have a certificate of registration issued by the California Secretary of State (SOS)?")
    doing_business = fact(context, "llc_doing_business_in_california", type="boolean", label="Is the LLC doing business in California?")

    if not (articles_accepted or registration_issued or doing_business):
        return outcome("not_applicable", reason="The LLC is not organized or registered with the SOS and is not doing business in California, so it is not subject to the annual LLC tax.", evidence=[subject_cite, who_cite])

    taxed_as_corporation = fact(context, "llc_taxed_as_corporation", type="boolean", label="Did the LLC elect to be taxed as a corporation for federal tax purposes (or is it an SMLLC treated as a corporation prior to January 1, 1997 without electing otherwise)?")
    if taxed_as_corporation:
        return outcome("not_applicable", reason="An LLC taxed as a corporation is not subject to the annual LLC tax paid on form FTB 3522.", evidence=[pay_cite, who_cite, electronic_cite])

    if fact(context, "llc_exempt_501c2_or_501c25", type="boolean", label="Is the LLC described in IRC Section 501(c)(2) or 501(c)(25) (R&TC Section 23701h or 23701x)?") or fact(context, "llc_is_501c2_or_501c25_title_holding_entity", type="boolean", label="Is the LLC described in IRC Section 501(c)(2) or 501(c)(25) (R&TC Section 23701h or 23701x)?"):
        exempt_org_cite_top = instruction("ca.source_documents.2025_3522.section_0002", "an LLC as described in Internal Revenue Code Sections 501(c)(2) and 501(c)(25) and California Revenue and Taxation Code Sections 23701h and 23701x is exempt from the annual LLC tax.")
        return outcome("not_applicable", reason="LLCs described in IRC Sections 501(c)(2) or 501(c)(25) are exempt from the annual LLC tax.", evidence=[exempt_org_cite_top])

    annual_llc_tax = semantic_value(context, "annual_llc_tax", type="money")
    if annual_llc_tax is not None:
        if annual_llc_tax <= dollars(0):
            return outcome("not_applicable", reason="Form 568 already determined that no 2025 annual LLC tax is owed, so form FTB 3522 does not apply.", evidence=[who_cite, electronic_cite, no_payment_due_cite])
    else:
        exempt_org_cite = instruction("ca.source_documents.2025_3522.section_0002", "an LLC as described in Internal Revenue Code Sections 501(c)(2) and 501(c)(25) and California Revenue and Taxation Code Sections 23701h and 23701x is exempt from the annual LLC tax.")
        exempt_org = fact(context, "llc_exempt_501c2_or_501c25", type="boolean", label="Is the LLC described in IRC Section 501(c)(2) or 501(c)(25) (R&TC Section 23701h or 23701x)?")
        if exempt_org:
            return outcome("not_applicable", reason="LLCs described in IRC Sections 501(c)(2) or 501(c)(25) are exempt from the annual LLC tax.", evidence=[exempt_org_cite])

        schedule_iw_total_california_income = semantic_value(context, "schedule_iw_total_california_income", type="money")
        if schedule_iw_total_california_income is None or schedule_iw_total_california_income <= dollars(250000):
            deployed_cite = instruction("ca.source_documents.2025_3522.section_0002", "an LLC that is a small business solely owned by a deployed member of the United States Armed Forces shall not be subject to the annual tax if the owner is deployed during the taxable year and the LLC operates at a loss or ceases operation.")
            deployed_owner = fact(context, "llc_solely_owned_by_deployed_service_member", type="boolean", label="Is the LLC a small business ($250,000 or less of total California income) solely owned by a member of the U.S. Armed Forces who was deployed during the taxable year?")
            if deployed_owner:
                loss_or_ceased = fact(context, "llc_operated_at_loss_or_ceased_operation", type="boolean", label="Did the LLC operate at a loss or cease operation during the taxable year?")
                if loss_or_ceased:
                    return outcome("not_applicable", reason="A small business LLC solely owned by a deployed service member that operated at a loss or ceased operation is not subject to the annual tax.", evidence=[deployed_cite])

    if not doing_business:
        short_tax_year = fact(context, "llc_exempt_15_day_rule", type="boolean", label="Is the LLC's 2025 taxable year 15 days or less (and did it not conduct business in California during that 15-day period)?")
        if short_tax_year:
            return outcome("not_applicable", reason="An LLC whose taxable year is 15 days or less and that did not conduct business in California during that period is not required to pay the annual LLC tax.", evidence=[who_cite, electronic_cite])

        cancel_cite = instruction("ca.source_documents.2025_3522.section_0002", "The tax must be paid for each taxable year until a certificate of cancellation of registration or of articles of organization is filed with the SOS. Get FTB Pub. 1038, Guide to Dissolve, Surrender, or Cancel a California Business Entity, for more information.")
        final_return_cancellation = fact(context, "llc_exempt_final_return_cancellation", type="boolean", label="Did the LLC file a timely final Form 568 for the preceding taxable year, not do business in California after that final taxable year, and file (or will it file) cancellation documents with the California SOS within 12 months of that timely final return?")
        if final_return_cancellation:
            return outcome("not_applicable", reason="An LLC that filed a timely final Form 568 for the preceding taxable year, did not do business in California afterward, and files SOS cancellation documents within 12 months is not subject to the annual LLC tax.", evidence=[cancel_cite, electronic_cite])

    already_paid_or_no_payment_due = fact(context, "llc_annual_tax_already_paid", type="boolean", label="Has the 2025 annual LLC tax already been paid or is no payment due (for example, it is fully covered by a prior-year overpayment credit)?")
    if already_paid_or_no_payment_due:
        return outcome("not_applicable", reason="No payment is due for the 2025 annual LLC tax, so the FTB 3522 voucher should not be filed.", evidence=[electronic_cite, no_payment_due_cite])

    webpay_cite = instruction("ca.source_documents.2025_3522.section_0001", "If paying by Web Pay, do not file form FTB 3522.")
    card_cite = instruction("ca.source_documents.2025_3522.section_0001", "If paying by credit card, do not file form FTB 3522.")
    pay_by_check_or_money_order = election(context, "form3522_pay_by_check_or_money_order", label="Will the LLC pay the $800 annual LLC tax by check or money order (select No if paying electronically by Web Pay, Electronic Funds Withdrawal (EFW), or credit card)?")
    if not pay_by_check_or_money_order:
        return outcome("not_applicable", reason="The annual LLC tax is being paid electronically (Web Pay, EFW, or credit card), so the voucher is not filed.", evidence=[electronic_cite, webpay_cite, card_cite])

    mail_cite = instruction("ca.source_documents.2025_3522.section_0005", "Enclose, but do not staple, your payment with the voucher and mail to:")
    return outcome("required", reason="The LLC is subject to the $800 annual LLC tax, no exemption applies, a payment is due, and it is paying by check or money order, so it must file the FTB 3522 voucher.", evidence=[pay_cite, who_cite, mail_cite])
