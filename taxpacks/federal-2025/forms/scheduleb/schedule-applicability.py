@decision_rule(target="federal.scheduleb", kind="schedule")
def schedule_b_requirement(context):
    threshold_cite = instruction("federal.source_documents.i1040sb.section_0003", "You had over $1,500 of taxable interest or ordinary dividends.")
    # Read upstream canonical facts & Schedule B payer/adjustment facts directly (never Schedule B's own outputs)
    int_payers = [
        fact(context, "interest_amount.payer_1", type="money", label="Interest amount (payer 1)"),
        fact(context, "interest_amount.payer_2", type="money", label="Interest amount (payer 2)"),
        fact(context, "interest_amount.payer_3", type="money", label="Interest amount (payer 3)"),
        fact(context, "interest_amount.payer_4", type="money", label="Interest amount (payer 4)"),
        fact(context, "interest_amount.occurrence_5", type="money", label="Interest amount (payer 5)"),
        fact(context, "interest_amount.occurrence_6", type="money", label="Interest amount (payer 6)"),
        fact(context, "interest_amount.occurrence_7", type="money", label="Interest amount (payer 7)"),
        fact(context, "interest_amount.occurrence_8", type="money", label="Interest amount (payer 8)"),
        fact(context, "interest_amount.occurrence_9", type="money", label="Interest amount (payer 9)"),
        fact(context, "interest_amount.occurrence_10", type="money", label="Interest amount (payer 10)"),
        fact(context, "interest_amount.occurrence_11", type="money", label="Interest amount (payer 11)"),
        fact(context, "interest_amount.occurrence_12", type="money", label="Interest amount (payer 12)"),
        fact(context, "interest_amount.occurrence_13", type="money", label="Interest amount (payer 13)"),
        fact(context, "interest_amount.occurrence_14", type="money", label="Interest amount (payer 14)"),
    ]
    int_sum = dollars(0)
    for p_amt in int_payers:
        if p_amt is not None:
            int_sum = int_sum + p_amt
    div_payers = [
        fact(context, "dividend_amount.occurrence_1", type="money", label="Ordinary dividend amount (payer 1)"),
        fact(context, "dividend_amount.occurrence_2", type="money", label="Ordinary dividend amount (payer 2)"),
        fact(context, "dividend_amount.occurrence_3", type="money", label="Ordinary dividend amount (payer 3)"),
        fact(context, "dividend_amount.occurrence_4", type="money", label="Ordinary dividend amount (payer 4)"),
        fact(context, "dividend_amount.occurrence_5", type="money", label="Ordinary dividend amount (payer 5)"),
        fact(context, "dividend_amount.occurrence_6", type="money", label="Ordinary dividend amount (payer 6)"),
        fact(context, "dividend_amount.occurrence_7", type="money", label="Ordinary dividend amount (payer 7)"),
        fact(context, "dividend_amount.occurrence_8", type="money", label="Ordinary dividend amount (payer 8)"),
        fact(context, "dividend_amount.occurrence_9", type="money", label="Ordinary dividend amount (payer 9)"),
        fact(context, "dividend_amount.occurrence_10", type="money", label="Ordinary dividend amount (payer 10)"),
        fact(context, "dividend_amount.occurrence_11", type="money", label="Ordinary dividend amount (payer 11)"),
        fact(context, "dividend_amount.occurrence_12", type="money", label="Ordinary dividend amount (payer 12)"),
        fact(context, "dividend_amount.occurrence_13", type="money", label="Ordinary dividend amount (payer 13)"),
        fact(context, "dividend_amount.occurrence_14", type="money", label="Ordinary dividend amount (payer 14)"),
        fact(context, "dividend_amount.occurrence_15", type="money", label="Ordinary dividend amount (payer 15)"),
    ]
    div_sum = dollars(0)
    for p_amt in div_payers:
        if p_amt is not None:
            div_sum = div_sum + p_amt

    nominee_int = fact(context, "interest_nominee_distribution_amount", type="money", label="Interest received as a nominee (Nominee Distribution)")
    accrued_adj = fact(context, "accrued_interest_adjustment_amount", type="money", label="Accrued interest adjustment")
    oid_adj = fact(context, "oid_adjustment_amount", type="money", label="OID adjustment")
    abp_adj = fact(context, "abp_adjustment_amount", type="money", label="Amortizable bond premium (ABP) adjustment")
    nominee_div = fact(context, "dividend_nominee_distribution_amount", type="money", label="Ordinary dividends received as a nominee (Nominee Distribution)")
    savings_bond_exclusion = fact(context, "excludable_savings_bond_interest", type="money", label="Excludable interest on series EE and I U.S. savings bonds issued after 1989. Attach Form 8815")

    int_net = int_sum - (nominee_int if nominee_int is not None else dollars(0)) - (accrued_adj if accrued_adj is not None else dollars(0)) - (oid_adj if oid_adj is not None else dollars(0)) - (abp_adj if abp_adj is not None else dollars(0)) - (savings_bond_exclusion if savings_bond_exclusion is not None else dollars(0))
    div_net = div_sum - (nominee_div if nominee_div is not None else dollars(0))
    if int_net > dollars(1500) or div_net > dollars(1500):
        return outcome("required", reason="Taxable interest or ordinary dividends exceed $1,500.", evidence=[threshold_cite])

    if int_net <= dollars(0):
        taxable_interest = fact(
            context,
            "taxable_interest",
            type="money",
            label="Taxable interest",
        )
        if taxable_interest is not None and taxable_interest > dollars(1500):
            return outcome("required", reason="Taxable interest exceeds $1,500.", evidence=[threshold_cite])
    if div_net <= dollars(0):
        ordinary_dividends = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Ordinary dividends",
        )
        if ordinary_dividends is not None and ordinary_dividends > dollars(1500):
            return outcome("required", reason="Ordinary dividends exceed $1,500.", evidence=[threshold_cite])

    if accrued_adj is not None and accrued_adj > dollars(0):
        return outcome("required", reason="Has accrued interest from a bond.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You have accrued interest from a bond.")])
    if oid_adj is not None and oid_adj > dollars(0):
        return outcome("required", reason="Reporting OID less than the amount shown on Form 1099-OID.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You are reporting original issue discount (OID) of less than the amount shown on Form 1099-OID.")])
    if abp_adj is not None and abp_adj > dollars(0):
        return outcome("required", reason="Reporting interest less than Form 1099 amount due to amortizable bond premium.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You are reporting interest income of less than the amount shown on a Form 1099 due to amortizable bond premium.")])
    if (nominee_int is not None and nominee_int > dollars(0)) or (nominee_div is not None and nominee_div > dollars(0)):
        return outcome("required", reason="Received interest or ordinary dividends as a nominee.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You received interest or ordinary dividends as a nominee.")])
    if savings_bond_exclusion is not None and savings_bond_exclusion > dollars(0):
        return outcome("required", reason="Claiming the exclusion of interest from series EE or I U.S. savings bonds.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You are claiming the exclusion of interest from series EE or I U.S. savings bonds issued after 1989.")])

    seller_financed = fact(context, "received_seller_financed_mortgage_interest_personal_residence", type="boolean", label="Did you receive interest from a seller-financed mortgage where the buyer used the property as a personal residence?")
    if seller_financed:
        return outcome("required", reason="Received interest from a seller-financed mortgage used as the buyer's personal residence.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You received interest from a seller-financed mortgage and the buyer used the property as a personal residence.")])

    accrued_interest = fact(context, "has_accrued_interest_from_bond", type="boolean", label="Do you have accrued interest from a bond?")
    if accrued_interest:
        return outcome("required", reason="Has accrued interest from a bond.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You have accrued interest from a bond.")])

    oid_less = fact(context, "reporting_oid_less_than_form_1099_oid", type="boolean", label="Are you reporting original issue discount (OID) of less than the amount shown on Form 1099-OID?")
    if oid_less:
        return outcome("required", reason="Reporting OID less than the amount shown on Form 1099-OID.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You are reporting original issue discount (OID) of less than the amount shown on Form 1099-OID.")])

    abp = fact(context, "reporting_interest_less_than_1099_due_to_amortizable_bond_premium", type="boolean", label="Are you reporting interest income of less than the amount shown on a Form 1099 due to amortizable bond premium?")
    if abp:
        return outcome("required", reason="Reporting interest less than Form 1099 amount due to amortizable bond premium.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You are reporting interest income of less than the amount shown on a Form 1099 due to amortizable bond premium.")])

    nominee = fact(context, "received_interest_or_dividends_as_nominee", type="boolean", label="Did you receive interest or ordinary dividends as a nominee?")
    if nominee:
        return outcome("required", reason="Received interest or ordinary dividends as a nominee.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You received interest or ordinary dividends as a nominee.")])

    foreign_account = choice(context, "foreign_financial_account", label="At any time during 2025, did you have a financial interest in or signature authority over a financial account (such as a bank account, securities account, or brokerage account) located in a foreign country? See instructions", options={"yes": "Yes", "no": "No"})
    foreign_trust = choice(context, "foreign_trust_distribution_grantor_or_transferor", label="During 2025, did you receive a distribution from, or were you the grantor of, or transferor to, a foreign trust? If \u201cYes,\u201d you may have to file Form 3520. See instructions", options={"no": "No", "yes": "Yes"})
    if foreign_account == "yes" or foreign_trust == "yes":
        return outcome("required", reason="Had a foreign financial account or a foreign trust relationship.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "You had a financial interest in, or signature authority over, a financial account in a foreign country or you received a distribution from, or were a grantor of, or transferor to, a foreign trust.")])

    return outcome("not_applicable", reason="None of the conditions requiring Schedule B apply.", evidence=[instruction("federal.source_documents.i1040sb.section_0003", "Use Schedule B (Form 1040) if any of the following applies."), threshold_cite])
