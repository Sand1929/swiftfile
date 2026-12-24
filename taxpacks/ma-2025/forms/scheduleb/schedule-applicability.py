@decision_rule(target="ma.scheduleb", kind="schedule")
def scheduleb_requirement(context):
    is_resident = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")

    if is_resident:
        status = choice(context, "filing_status", label="1 FILING STATUS. Fill in only one fling status (See instructions) Single", options={"single": "Single", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "head_of_household": "Head of household"})
        bank_interest = fact(context, "return.massachusetts_bank_interest", type="money", label="5 Massachusetts bank interest")
        exemptions = semantic_value(context, "return.exemptions.total", type="money")
        income_after_deductions = semantic_value(context, "return.total_5_percent_income_after_deductions", type="money", blank="zero")
        cite_dividends = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Dividend income;")
        cite_interest = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Any interest income other than from")
        cite_short_term = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Short-term capital gains or losses;")
        cite_carryover = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Carryover short-term losses from prior years;")
        cite_collectibles = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Long-term gains on collectibles and pre-1996")
        cite_business = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Gains or losses from the sale, exchange or")
        cite_long_term = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Net long-term capital gains and losses; or")
        cite_excess = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "Excess exemptions.")
        cite_excess_line = instruction("ma.source_documents.2025_form_1_instructions.section_0007", "Line 36. Excess Exemptions")
        cite_c2_line8 = instruction("ma.source_documents.2025_form_1_instructions.section_0005", "Line 8. Allowable Deductions from Your")
        cite_c2_line14 = instruction("ma.source_documents.2025_form_1_instructions.section_0006", "Line 14. Allowable Deductions from Your")
        cite_none = instruction("ma.source_documents.2025_form_1_instructions.section_0004", "You need not file Massachusetts Schedule B")
    else:
        status = choice(context, "filing_status", label="Single", options={"single": "Single", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "head_of_household": "Head of household"})
        bank_interest = semantic_value(context, "massachusetts_bank_interest", type="money", blank="zero")
        exemptions = semantic_value(context, "allowable_exemptions", type="money")
        income_after_deductions = semantic_value(context, "income_after_deductions_5_percent", type="money", blank="zero")
        cite_dividends = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Dividend income;")
        cite_interest = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Any interest income other than from")
        cite_short_term = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Short-term capital gains or losses;")
        cite_carryover = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Carryover short-term losses from prior years;")
        cite_collectibles = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Long-term gains on collectibles and pre-1996")
        cite_business = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Gains or losses from the sale, exchange or")
        cite_long_term = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Net long-term capital gains and losses; or")
        cite_excess = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "Excess exemptions.")
        cite_excess_line = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0020", "Line 36. Excess Exemptions")
        cite_c2_line8 = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0006", "Line 8. Allowable Deductions from Your")
        cite_c2_line14 = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0011", "Line 14. Allowable Deductions from Your")
        cite_none = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0005", "You need not file Massachusetts Schedule B")

    dividends = fact(context, "ordinary_dividends", type="money", label="Total ordinary dividends (from U.S. Schedule B, Part II, line 6. If U.S. Schedule B not filed, from U.S. 1040, line 3b)")
    if dividends is not None and dividends != dollars(0):
        return outcome("required", reason="Taxpayer had dividend income.", evidence=[cite_dividends])

    interest = fact(context, "total_interest_income", type="money", label="Total interest income (from U.S. Form 1040, lines 2a and 2b)")
    other_interest = fact(context, "other_interest_and_dividends", type="money", label="Other interest and dividends not included above (enclose statement)")
    interest_amt = dollars(0)
    if interest is not None:
        interest_amt = interest
    other_interest_amt = dollars(0)
    if other_interest is not None:
        other_interest_amt = other_interest
    bank_interest_amt = dollars(0)
    if bank_interest is not None:
        bank_interest_amt = bank_interest
    if interest_amt + other_interest_amt > bank_interest_amt:
        return outcome("required", reason="Taxpayer had interest income other than from Massachusetts banks.", evidence=[cite_interest])

    st_gains = fact(context, "massachusetts_short_term_capital_gains", type="money", label="Massachusetts short-term capital gains (included in U.S. Schedule D, lines 1 through 5, col. h). See worksheet in instructions")
    st_losses = fact(context, "massachusetts_short_term_capital_losses", type="money", label="Massachusetts short-term capital losses (included in U.S. Schedule D, lines 1 through 5, col. h). See instructions.")
    if (st_gains is not None and st_gains != dollars(0)) or (st_losses is not None and st_losses != dollars(0)):
        return outcome("required", reason="Taxpayer had short-term capital gains or losses.", evidence=[cite_short_term])

    prior_losses = fact(context, "prior_short_term_unused_losses", type="money", label="Prior short-term unused losses for years beginning after 1981 (from 2024 Massachusetts Schedule B, line 40).")
    if prior_losses is not None and prior_losses != dollars(0):
        return outcome("required", reason="Taxpayer has carryover short-term losses from prior years.", evidence=[cite_carryover])

    collectibles = fact(context, "long_term_gains_collectibles_pre_1996_installment_sales_amount", type="money", label="Massachusetts long-term capital gains on collectibles and pre-1996 installment sales (from Massachusetts Schedule D, line 12)")
    if collectibles is not None and collectibles != dollars(0):
        return outcome("required", reason="Taxpayer had long-term gains on collectibles or pre-1996 installment sales.", evidence=[cite_collectibles])

    bp_gain = fact(context, "short_term_business_property_gain", type="money", label="Massachusetts gain on the sale, exchange or involuntary conversion of property used in a trade or business and held for one year or less (from U.S. Form 4797). See instructions")
    bp_loss = fact(context, "short_term_business_property_loss", type="money", label="Massachusetts loss on the sale, exchange or involuntary conversion of property used in a trade or business and held for one year or less (from U.S. Form 4797). See instructions.")
    if (bp_gain is not None and bp_gain != dollars(0)) or (bp_loss is not None and bp_loss != dollars(0)):
        return outcome("required", reason="Taxpayer had gains or losses from business property.", evidence=[cite_business])

    c2_interest = semantic_value(context, "allowable_deduction_against_interest_and_dividends", type="money", blank="zero")
    c2_gains = semantic_value(context, "allowable_deduction_against_schedule_b_capital_gains", type="money", blank="zero")
    if c2_interest != dollars(0) or c2_gains != dollars(0):
        return outcome("required", reason="Schedule C-2 reports allowable deductions from a trade or business.", evidence=[cite_c2_line8, cite_c2_line14])

    net_long_term = semantic_value(context, "ma_capital_gains_losses_amount", type="money", blank="zero")
    net_long_term_dis = semantic_value(context, "adjusted_capital_gains_and_losses", type="money", blank="zero")
    if net_long_term != dollars(0) or net_long_term_dis != dollars(0):
        return outcome("required", reason="Schedule D or Schedule D-IS reports net long-term capital gains or losses.", evidence=[cite_long_term])

    has_schedule_b_income = (
        (dividends is not None and dividends != dollars(0))
        or interest_amt > dollars(0)
        or other_interest_amt > dollars(0)
        or (st_gains is not None and st_gains != dollars(0))
        or (st_losses is not None and st_losses != dollars(0))
        or (collectibles is not None and collectibles != dollars(0))
        or (bp_gain is not None and bp_gain != dollars(0))
        or (bp_loss is not None and bp_loss != dollars(0))
        or net_long_term != dollars(0)
        or net_long_term_dis != dollars(0)
    )
    if (
        has_schedule_b_income
        and status != "married_filing_separately"
        and exemptions is not None
        and exemptions > income_after_deductions
    ):
        return outcome("required", reason="Exemptions exceed 5.0% income after deductions, creating excess exemptions.", evidence=[cite_excess, cite_excess_line])

    return outcome("not_applicable", reason="No Schedule B triggers apply; any interest is from Massachusetts banks only.", evidence=[cite_none])
