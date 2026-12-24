@decision_rule(target='ma.form1es', kind='schedule')
def form_1es_estimated_tax_requirement(context):
    t5_raw = fact(context, 'estimated_tax.taxable_5_percent_income', type='money', label='Expected 2025 taxable 5% income')
    t85_raw = fact(context, 'estimated_tax.taxable_8_5_percent_income', type='money', label='Expected 2025 taxable 8.5% income')
    t12_raw = fact(context, 'estimated_tax.taxable_12_percent_income', type='money', label='Expected 2025 taxable 12% income')
    tlt_raw = fact(context, 'estimated_tax.taxable_long_term_capital_gains', type='money', label='Expected 2025 taxable long-term capital gains')
    lic_raw = fact(context, 'estimated_tax.limited_income_credit', type='money', label='Expected Limited Income Credit')
    other_credits_raw = fact(context, 'estimated_tax.other_credits', type='money', label='Expected other credits')
    withholding_raw = fact(context, 'estimated_tax.expected_withholding', type='money', label='Tax expected to be withheld during 2025')
    overpayment_raw = fact(context, 'estimated_tax.prior_year_overpayment_applied', type='money', label='2024 overpayment applied to 2025 estimated tax')
    t5 = dollars(0)
    if t5_raw is not None:
        t5 = t5_raw
    t85 = dollars(0)
    if t85_raw is not None:
        t85 = t85_raw
    t12 = dollars(0)
    if t12_raw is not None:
        t12 = t12_raw
    tlt = dollars(0)
    if tlt_raw is not None:
        tlt = tlt_raw
    lic = dollars(0)
    if lic_raw is not None:
        lic = lic_raw
    other_credits = dollars(0)
    if other_credits_raw is not None:
        other_credits = other_credits_raw
    withholding = dollars(0)
    if withholding_raw is not None:
        withholding = withholding_raw
    overpayment = dollars(0)
    if overpayment_raw is not None:
        overpayment = overpayment_raw
    rate5 = instruction('ma.source_documents.2025_form_1_es.section_0005', 'x .05')
    rate85 = instruction('ma.source_documents.2025_form_1_es.section_0005', 'x .085')
    rate12 = instruction('ma.source_documents.2025_form_1_es.section_0005', 'x .12')
    rate4 = instruction('ma.source_documents.2025_form_1_es.section_0005', 'x .04')
    line3 = instruction('ma.source_documents.2025_form_1_es.section_0005', '3 Taxable income over Surtax threshold. Add column A of lines 1 through')
    threshold_cite = instruction('ma.source_documents.2025_form_1_es.section_0001', 'The surtax threshold for tax year 2025 is $1,083,150.')
    line11 = instruction('ma.source_documents.2025_form_1_es.section_0005', '11 Estimated tax for 2025. Subtract the total of lines 9 and 10 from line 8. If less than $400 you are not required to')
    who = instruction('ma.source_documents.2025_form_1_es.section_0001', 'Generally, you must make estimated tax payments if you expect to owe more than $400 in taxes on income not subject to withholding.')
    total_taxable = t5 + t85 + t12 + tlt
    over_threshold = total_taxable - dollars(1083150)
    if over_threshold < dollars(0):
        over_threshold = dollars(0)
    total_tax = t5 * 0.05 + t85 * 0.085 + t12 * 0.12 + tlt * 0.05 + over_threshold * 0.04
    income_tax = total_tax - (lic + other_credits)
    estimated_tax = income_tax - (withholding + overpayment)
    base_evidence = [rate5, rate85, rate12, rate4, line3, threshold_cite, line11]
    if estimated_tax >= dollars(400):
        return outcome('required', reason='Estimated 2025 tax after withholding and prior overpayment is $400 or more, so estimated payments are required.', evidence=[rate5, rate85, rate12, rate4, line3, threshold_cite, line11, who])
    if estimated_tax > dollars(0):
        any_amount = instruction('ma.source_documents.2025_form_1_es.section_0001', 'Estimated tax payments in any amount can be made electronically on MassTaxConnect at mass.gov/masstaxconnect.')
        return outcome('optional', reason='Estimated tax is less than $400, so payments are not required but may be made voluntarily.', evidence=[rate5, rate85, rate12, rate4, line3, threshold_cite, line11, any_amount])
    return outcome('not_applicable', reason='Withholding and prior-year overpayment cover the expected 2025 tax; no estimated payments are needed.', evidence=[rate5, rate85, rate12, rate4, line3, threshold_cite, line11])
