@decision_rule(target="ca.form3893", kind="schedule")
def form3893_pte_elective_tax_payment_voucher(context):
    timely_election = instruction("ca.source_documents.2025_3893_instructions.section_0001", "The election shall be made on an\noriginal, timely filed return and is irrevocable for the taxable year.")
    qualified_pte = instruction("ca.source_documents.2025_3893_instructions.section_0001", "A qualified PTE means an entity that is taxed\nas a partnership or S corporation and the entity's owners are exclusively\ncorporations as defined in California Revenue and Taxation Code (R&TC)\nSection 23038, or taxpayers as defined in R&TC Section 17004.")
    exclusions = instruction("ca.source_documents.2025_3893_instructions.section_0001", "It does\nnot include entities that are publicly traded partnerships or an entity that is\npermitted or required to be in a combined reporting group.")
    use_form = instruction("ca.source_documents.2025_3893_instructions.section_0001", "Use form FTB 3893 to pay a PTE elective tax for taxable years beginning\non or after January 1, 2021, and before January 1, 2026.")
    s_corp_epay_rule = instruction("ca.source_documents.2025_3893_instructions.section_0002", "If the S corporation is required to make payments electronically, the\nS corporation must also remit the elective tax payment electronically.\nS corporations required to remit payments electronically may use Electronic\nFunds Withdrawal (EFW) or Web Pay and be considered in compliance with\nthat requirement.")
    efw = instruction("ca.source_documents.2025_3893_instructions.section_0003", "If paying by EFW, do not file form FTB 3893.")
    web_pay = instruction("ca.source_documents.2025_3893_instructions.section_0004", "If paying\nelectronically, do not file form FTB 3893.")
    payment_1_2 = instruction("ca.source_documents.2025_3893_instructions.section_0007", "Payment 1\nPay at least $1,000 or 50% of the elective tax\npaid for the prior taxable year, whichever is\ngreater.\nPayment 2\nPay the remaining elective tax amount.")
    june_15_rule = instruction("ca.source_documents.2025_3893_instructions.section_0009", "Pay on or before June 15th during the taxable year\nof the election. The PTE may not make an election if the initial\npayment is not made by June 15th during the taxable year of the\nelection.")
    check = instruction("ca.source_documents.2025_3893_instructions.section_0009", "PTEs must make all elective tax payments by using EFW, the free Web\nPay application accessed through the FTB's website, or by using form\nFTB 3893.")
    enclose_payment = instruction("ca.source_documents.2025_3893_instructions.section_0009", "Enclose, but do not staple, the check or money order with the voucher and\nmail to the address below:")

    elects = election(context, "elects_pass_through_entity_elective_tax", label="Does the entity elect to pay the pass-through entity elective tax?")
    if not elects:
        return outcome("not_applicable", reason="The entity is not making the PTE elective tax election, so no elective tax payment voucher is used.", evidence=[use_form])

    timely_original_return = fact(context, "pte_election_on_timely_filed_original_return", type="boolean", label="Is the PTE elective tax election being made (or was it validly made) on a timely filed original tax return?")
    if not timely_original_return:
        return outcome("not_applicable", reason="The PTE elective tax election must be made on a timely filed original return.", evidence=[timely_election, use_form])

    is_disregarded = choice(context, "llc_is_disregarded_entity", label="Is this LLC a business entity disregarded for tax purposes?", options={"yes": "Yes", "no": "No"})
    if is_disregarded == "yes":
        return outcome("not_applicable", reason="A disregarded LLC is not taxed as a partnership or S corporation and cannot be a qualified PTE.", evidence=[qualified_pte])

    is_ptp = choice(context, "llc_is_publicly_traded_partnership", label="Is this LLC a publicly traded partnership as defined in IRC Section 469(k)(2)?", options={"yes": "Yes", "no": "No"})
    if is_ptp == "yes":
        return outcome("not_applicable", reason="A publicly traded partnership is not a qualified PTE.", evidence=[exclusions])

    in_group = fact(context, "in_combined_reporting_group", type="boolean", label="Is the entity permitted or required to be in a combined reporting group?")
    if in_group:
        return outcome("not_applicable", reason="An entity permitted or required to be in a combined reporting group is not a qualified PTE.", evidence=[exclusions])

    owners_ok = fact(context, "pte_owners_qualify", type="boolean", label="Are the partners, shareholders, or members exclusively corporations or taxpayers as defined in R&TC Section 17004?")
    if not owners_ok:
        return outcome("not_applicable", reason="The entity's owners are not exclusively qualifying corporations or R&TC 17004 taxpayers.", evidence=[qualified_pte])

    tax_year_includes_june_15 = fact(context, "pte_tax_year_includes_june_15", type="boolean", label="Did the entity's 2025 taxable year include June 15?")
    if tax_year_includes_june_15:
        made_june_15_prepayment = fact(context, "pte_made_required_june_15_prepayment", type="boolean", label="Did the entity timely make the required June 15 initial prepayment of at least $1,000 or 50% of the elective tax paid for the prior taxable year, whichever is greater?")
        if not made_june_15_prepayment:
            return outcome("not_applicable", reason="The PTE may not make an election because it did not timely make the required June 15 initial prepayment.", evidence=[payment_1_2, june_15_rule])

    s_corp_epay = fact(context, "s_corp_required_to_pay_electronically", type="boolean", label="Is the entity an S corporation required to make payments electronically?")
    if s_corp_epay:
        return outcome("not_applicable", reason="An S corporation required to make payments electronically must remit the elective tax electronically (EFW or Web Pay) and must not file form FTB 3893.", evidence=[s_corp_epay_rule, efw, web_pay])

    pays_by_check = election(context, "form3893_pay_by_check_or_money_order", label="Will the entity pay the PTE elective tax by check or money order (rather than by EFW or Web Pay)?")
    if not pays_by_check:
        return outcome("not_applicable", reason="Elective tax paid electronically by EFW or Web Pay; do not file form FTB 3893.", evidence=[efw, web_pay])

    payment_1_raw = fact(context, "payment_1_amount", type="money", label="Amount of payment")
    if payment_1_raw is None:
        payment_1_amount = dollars(0)
    else:
        payment_1_amount = payment_1_raw
    total_elective_tax = semantic_value(context, "total_elective_tax", type="money", blank="zero")
    other_prior_raw = fact(
        context,
        "other_prior_2025_pte_elective_tax_payments",
        type="money",
        label="Other prior 2025 PTE elective tax payments",
    )
    other_prior_payments = dollars(0) if other_prior_raw is None else other_prior_raw
    payment_2_amount = max(dollars(0), total_elective_tax - payment_1_amount - other_prior_payments)
    if payment_1_amount <= dollars(0) and payment_2_amount <= dollars(0):
        return outcome("not_applicable", reason="No positive payment is due on either voucher, so form FTB 3893 must not be mailed.", evidence=[use_form, payment_1_2, enclose_payment])

    return outcome("required", reason="A qualified PTE electing the elective tax on a timely filed original return with a positive payment due and paying by check or money order must use form FTB 3893.", evidence=[timely_election, qualified_pte, exclusions, use_form, payment_1_2, june_15_rule, check, enclose_payment])
