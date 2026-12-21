@decision_rule(target="federal.schedule2", kind="schedule")
def schedule2_additional_taxes(context):
    general = instruction("federal.source_documents.i1040gi.section_0001", "Use Schedule 2 if you have additional")

    ptc_repay = semantic_value(context, "excess_advance_ptc_repayment", type="money", blank="zero")
    if ptc_repay > 0:
        return outcome("required", reason="Excess advance premium tax credit repayment from Form 8962 line 29 must be reported on line 1a.", evidence=[instruction("federal.source_documents.i1040gi.section_0002", "on Form 8962, line 29. Enter that"), general])

    amt = semantic_value(context, "alternative_minimum_tax", type="money", blank="zero")
    if amt > 0:
        return outcome("required", reason="Alternative minimum tax from Form 6251 line 11 must be reported on line 2.", evidence=[instruction("federal.source_documents.i1040gi.section_0003", "from Form 6251, line 11, on line 2."), general])

    se_tax = semantic_value(context, "self_employment_tax", type="money", blank="zero")
    se_exempt_4361 = fact(context, "self_employment_tax_exemption_form_4361", type="boolean", label="Exempt from self-employment tax — Form 4361")
    se_exempt_4029 = fact(context, "self_employment_tax_exemption_form_4029", type="boolean", label="Exempt from self-employment tax — Form 4029")
    se_exempt_other = fact(context, "self_employment_tax_other_exemption_claimed", type="boolean", label="Exempt from self-employment tax — other exemption (EAS, ECI, EN)")
    if se_tax > dollars(0) or se_exempt_4361 or se_exempt_4029 or se_exempt_other:
        return outcome("required", reason="Self-employment tax or SE tax exemption from Schedule SE/line 4 must be reported on line 4.", evidence=[instruction("federal.source_documents.i1040gi.section_0004", "On line 4, enter the amount of the tax"), general])

    household = semantic_value(context, "total_household_employment_taxes", type="money", blank="zero")
    if household > 0:
        return outcome("required", reason="Household employment taxes from Schedule H must be reported on line 9.", evidence=[instruction("federal.source_documents.i1040gi.section_0008", "Enter the household employment taxes"), general])

    addl_medicare = semantic_value(context, "total_additional_medicare_tax", type="money", blank="zero")
    if addl_medicare > 0:
        return outcome("required", reason="Additional Medicare Tax from Form 8959 line 18 must be reported on line 11.", evidence=[instruction("federal.source_documents.i1040gi.section_0010", "See Form 8959 and its instructions if the"), general])

    niit = semantic_value(context, "net_investment_income_tax_individuals_amount", type="money", blank="zero")
    if niit > 0:
        return outcome("required", reason="Net investment income tax from Form 8960 line 17 must be reported on line 12.", evidence=[instruction("federal.source_documents.i1040gi.section_0011", "See Form 8960 and its instructions if the"), general])

    hsa_dist = semantic_value(context, "hsa_distributions_additional_tax_amount", type="money", blank="zero")
    hsa_hdhp = semantic_value(context, "failure_to_maintain_hdhp_additional_tax_amount", type="money", blank="zero")
    if hsa_dist > 0 or hsa_hdhp > 0:
        return outcome("required", reason="Additional HSA tax from Form 8889 line 17b or line 21 must be reported on line 17c or 17d.", evidence=[instruction("federal.source_documents.i1040gi.section_0016", "line 17b. See Form 8889, Part II."), instruction("federal.source_documents.i1040gi.section_0016", "8889, line 21. See Form 8889, Part III."), general])

    tips_tax = (fact(context, "social_security_medicare_tax_unreported_tips", type="money", label="Social security and Medicare tax on unreported tip income. Attach Form 4137") or dollars(0))
    wages_tax = (fact(context, "uncollected_social_security_medicare_tax_wages", type="money", label="Uncollected social security and Medicare tax on wages. Attach Form 8919") or dollars(0))
    if tips_tax > 0 or wages_tax > 0:
        return outcome("required", reason="Social security and Medicare tax from Form 4137 or Form 8919 must be reported on line 5 or 6.", evidence=[instruction("federal.source_documents.i1040gi.section_0005", "Enter the total of any taxes from Form"), general])

    ira_tax = (fact(context, "additional_tax_iras_other_tax_favored_accounts", type="money", label="Additional tax on IRAs or other tax-favored accounts. Attach Form 5329 if required") or dollars(0))
    if ira_tax > 0:
        return outcome("required", reason="Additional tax on IRAs or other tax-favored accounts must be reported on line 8.", evidence=[instruction("federal.source_documents.i1040gi.section_0007", "Additional Tax on IRAs, Other"), general])

    part1_items = [
        fact(context, "repayment_new_clean_vehicle_credit", type="money", label="Repayment of new clean vehicle credit(s) transferred to a registered dealer from Schedule A (Form 8936), Part II. Attach Form 8936 and Schedule A (Form 8936)"),
        fact(context, "repayment_previously_owned_clean_vehicle_credit", type="money", label="Repayment of previously owned clean vehicle credit(s) transferred to a registered dealer from Schedule A (Form 8936), Part IV. Attach Form 8936 and Schedule A (Form 8936)"),
        fact(context, "recapture_net_epe", type="money", label="Recapture of net EPE from Form 4255, line 2a, column (l)"),
        fact(context, "excessive_payments_gross_epe", type="money", label="Excessive payments (EPs) on gross EPE from Form 4255. Check applicable box and enter amount. See instructions."),
        fact(context, "excessive_payments_20_percent_epe", type="money", label="20% EP from Form 4255. Check applicable box and enter amount. See instructions."),
        fact(context, "other_additions_to_tax_amount", type="money", label="Other additions to tax (see instructions): amount"),
    ]
    for amt in part1_items:
        if amt is not None and amt != dollars(0):
            return outcome("required", reason="Additions to tax on lines 1b through 1y must be reported on Schedule 2.", evidence=[instruction("federal.source_documents.i1040gi.section_0002", "Additions to Tax"), general])

    part2_items = [
        fact(context, "uncollected_social_security_medicare_rrta_tax_w2", type="money", label="Uncollected social security and Medicare or RRTA tax on tips or group-term life insurance from Form W-2, box 12"),
        fact(context, "interest_on_tax_due_installment_income_residential_lots_timeshares", type="money", label="Interest on tax due on installment income from the sale of certain residential lots and timeshares"),
        fact(context, "interest_on_deferred_tax_gain_installment_sales_over_150000", type="money", label="Interest on the deferred tax on gain from certain installment sales with a sales price over $150,000"),
        fact(context, "recapture_low_income_housing_credit", type="money", label="Recapture of low-income housing credit. Attach Form 8611"),
        fact(context, "recapture_other_credits_amount", type="money", label="Recapture of other credits. List type, form number, and amount: amount"),
        fact(context, "recapture_federal_mortgage_subsidy", type="money", label="Recapture of federal mortgage subsidy. If you sold your home, see instructions"),
        fact(context, "additional_tax_archer_msa_distributions", type="money", label="Additional tax on Archer MSA distributions. Attach Form 8853"),
        fact(context, "additional_tax_medicare_advantage_msa_distributions", type="money", label="Additional tax on Medicare Advantage MSA distributions. Attach Form 8853"),
        fact(context, "recapture_charitable_deduction_fractional_interest", type="money", label="Recapture of a charitable contribution deduction related to a fractional interest in tangible personal property"),
        fact(context, "tax_section_409a_nonqualified_deferred_compensation", type="money", label="Income you received from a nonqualified deferred compensation plan that fails to meet the requirements of section 409A"),
        fact(context, "tax_section_457a_nonqualified_deferred_compensation", type="money", label="Compensation you received from a nonqualified deferred compensation plan described in section 457A"),
        fact(context, "section_72_m_5_excess_benefits_tax", type="money", label="Section 72(m)(5) excess benefits tax"),
        fact(context, "golden_parachute_payments_tax", type="money", label="Golden parachute payments"),
        fact(context, "tax_accumulation_distribution_trusts", type="money", label="Tax on accumulation distribution of trusts"),
        fact(context, "excise_tax_insider_stock_compensation_expatriated_corporation", type="money", label="Excise tax on insider stock compensation from an expatriated corporation"),
        fact(context, "look_back_interest", type="money", label="Look-back interest under section 167(g) or 460(b) from Form 8697 or 8866"),
        fact(context, "tax_non_effectively_connected_income_nonresident_alien", type="money", label="Tax on non-effectively connected income for any part of the year you were a nonresident alien from Form 1040-NR"),
        fact(context, "interest_section_1291_fund_line_16f", type="money", label="Any interest from Form 8621, line 16f, relating to distributions from, and dispositions of, stock of a section 1291 fund"),
        fact(context, "interest_section_1291_fund_line_24", type="money", label="Any interest from Form 8621, line 24"),
        fact(context, "other_additional_taxes_amount", type="money", label="Any other taxes. List type and amount: amount"),
        fact(context, "recapture_net_epe_line_1d", type="money", label="Recapture of net EPE from Form 4255, line 1d, column (l)"),
        fact(context, "section_965_net_tax_liability_installment", type="money", label="Section 965 net tax liability installment from Form 965-A"),
    ]
    for amt in part2_items:
        if amt is not None and amt != dollars(0):
            return outcome("required", reason="Other additional taxes on lines 13 through 20 must be reported on Schedule 2.", evidence=[instruction("federal.source_documents.i1040gi.section_0016", "Other Additional Taxes"), general])

    return outcome("not_applicable", reason="No additional taxes that require Schedule 2 were identified.", evidence=[general])
