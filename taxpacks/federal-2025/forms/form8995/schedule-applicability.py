@decision_rule(target="federal.form8995", kind="schedule")
def form8995_qbi_deduction_simplified(context):
    who_qbi = instruction("federal.source_documents.i8995.section_0005", "You have QBI, qualified REIT dividends, or qualified PTP")
    who_patron = instruction("federal.source_documents.i8995.section_0005", "You aren’t a patron in a specified agricultural or horticultural")
    who_limits = instruction("federal.source_documents.i8995.section_0005", "than or equal to $394,600 if married filing jointly, and $197,300")
    otherwise = instruction("federal.source_documents.i8995.section_0005", "Otherwise, use Form 8995-A, Qualified Business Income")
    line11 = instruction("federal.source_documents.i8995.section_0016", "Form 1040 or 1040-SR, line 11a, minus lines 12e and 13b.")

    patron = fact(context, "patron_of_specified_agricultural_or_horticultural_cooperative", type="boolean", label="Are you a patron in a specified agricultural or horticultural cooperative (received qualified payments on Form 1099-PATR)?")
    if patron:
        return outcome("not_applicable", reason="Patrons of a specified agricultural or horticultural cooperative must use Form 8995-A instead", evidence=[who_patron, otherwise])

    q1 = fact(context, "qualified_business_income_loss.business_1", type="money", label="1(c) Qualified business income or (loss)") or dollars(0)
    q2 = fact(context, "qualified_business_income_loss.business_2", type="money", label="1(c) Qualified business income or (loss)") or dollars(0)
    q3 = fact(context, "qualified_business_income_loss.business_3", type="money", label="1(c) Qualified business income or (loss)") or dollars(0)
    q4 = fact(context, "qualified_business_income_loss.business_4", type="money", label="1(c) Qualified business income or (loss)") or dollars(0)
    q5 = fact(context, "qualified_business_income_loss.business_5", type="money", label="1(c) Qualified business income or (loss)") or dollars(0)
    q_addl = fact(context, "qualified_business_income_loss.additional_businesses", type="money", label="Additional businesses qualified business income or (loss)") or dollars(0)
    qbi_cf = fact(context, "prior_year_qualified_business_loss_carryforward", type="money", label="Qualified business net (loss) carryforward from the prior year") or dollars(0)
    reit = fact(context, "qualified_reit_dividends_and_ptp_income_loss", type="money", label="6 Qualified REIT dividends and publicly traded partnership (PTP) income or (loss) (see instructions)") or dollars(0)
    reit_cf = fact(context, "prior_year_qualified_reit_dividends_and_ptp_loss_carryforward", type="money", label="Qualified REIT dividends and qualified PTP (loss) carryforward from the prior year") or dollars(0)

    has_items = (
        q1 != dollars(0)
        or q2 != dollars(0)
        or q3 != dollars(0)
        or q4 != dollars(0)
        or q5 != dollars(0)
        or q_addl != dollars(0)
        or qbi_cf != dollars(0)
        or reit != dollars(0)
        or reit_cf != dollars(0)
    )
    if not has_items:
        return outcome("not_applicable", reason="No qualified business income, qualified REIT dividends, or qualified PTP income or loss", evidence=[who_qbi])

    agi = semantic_value(context, "adjusted_gross_income", type="money")
    ded = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
    s1a = semantic_value(context, "federal.schedule1a.line_38", type="money")
    if agi is None:
        agi = dollars(0)
    if ded is None:
        ded = dollars(0)
    if s1a is None:
        s1a = dollars(0)
    taxable_income = agi - ded - s1a

    status = choice(context, "filing_status", label="Filing Status", options={
        "head_of_household": "Head of household",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately",
        "qualifying_surviving_spouse": "Qualifying surviving spouse",
        "single": "Single",
    })
    if status == "married_filing_jointly":
        limit = dollars(394600)
    else:
        limit = dollars(197300)

    if taxable_income > limit:
        return outcome("not_applicable", reason="Taxable income before the QBI deduction exceeds the threshold; use Form 8995-A", evidence=[who_limits, line11, otherwise])

    return outcome("required", reason="Taxpayer has QBI, REIT dividends, or PTP items, taxable income is at or below the threshold, and is not a cooperative patron", evidence=[who_qbi, who_limits, line11, who_patron])
