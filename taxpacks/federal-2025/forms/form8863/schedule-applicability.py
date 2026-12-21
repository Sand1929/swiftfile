@decision_rule(target="federal.form8863", kind="schedule")
def form8863_education_credits(context):
    purpose = instruction("federal.source_documents.i8863.section_0005", "Use Form 8863 to figure and claim your education credits,")
    dependent_rule = instruction("federal.source_documents.i8863.section_0007", "You’re claimed as a dependent on another person’s")
    mfs_rule = instruction("federal.source_documents.i8863.section_0007", "2. Your filing status is married filing separately.")
    nra_rule = instruction("federal.source_documents.i8863.section_0007", "3. You (or your spouse) were a nonresident alien for")
    magi_def = instruction("federal.source_documents.i8863.section_0007", "Generally, your MAGI is the amount on your Form 1040")
    magi_addback = instruction("federal.source_documents.i8863.section_0007", "on your Form 1040 or 1040-SR, line 11b, the amount of")
    mfj_limit = instruction("federal.source_documents.i8863.section_0007", "4. Your MAGI is $180,000 or more if married filing")
    other_limit = instruction("federal.source_documents.i8863.section_0007", "jointly; or $90,000 or more if single, head of household, or")

    can_be_claimed = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Someone can claim: You as a dependent")
    if can_be_claimed:
        actually_claimed = fact(context, "taxpayer_actually_claimed_as_dependent_by_another", type="boolean", label="Are you actually claimed as a dependent on another person's 2025 tax return (for example, your parent's return)?")
        if actually_claimed:
            return outcome("not_applicable", reason="Taxpayer is actually claimed as a dependent on another person's return and cannot claim an education credit.", evidence=[dependent_rule])

    status = choice(context, "filing_status", label="Filing Status: Single", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    if status == "married_filing_separately":
        return outcome("not_applicable", reason="Education credits cannot be claimed when filing married filing separately.", evidence=[mfs_rule])

    nonresident = fact(context, "nonresident_alien_any_part_of_year_indicator", type="boolean", label="Were you or your spouse a nonresident alien for any part of 2025?")
    if nonresident:
        elected_resident = fact(context, "elected_resident_alien_treatment_for_education_credit", type="boolean", label="Did you (and your spouse) elect to be treated as resident aliens for tax purposes for all of 2025?")
        if not elected_resident:
            return outcome("not_applicable", reason="A nonresident alien for part of the year who did not elect resident treatment cannot claim an education credit.", evidence=[nra_rule])

    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    magi_limit = dollars(180000) if status == "married_filing_jointly" else dollars(90000)
    if agi >= magi_limit:
        return outcome("not_applicable", reason="AGI is already at or above the MAGI limit for education credits.", evidence=[magi_def, mfj_limit, other_limit])

    magi = agi
    has_excluded = fact(context, "education_credit_excluded_income_indicator", type="boolean", label="Filing Form 2555 or 4563, or excluding Puerto Rico income?")
    if has_excluded:
        excluded = (fact(context, "education_credit_excluded_income_amount", type="money", label="Excluded income to add back for MAGI (per Pub. 970)") or dollars(0))
        magi = magi + excluded

    if magi >= magi_limit:
        return outcome("not_applicable", reason="MAGI is at or above the limit for education credits for this filing status.", evidence=[magi_def, magi_addback, mfj_limit, other_limit])

    aoc_expenses = (fact(context, "american_opportunity_credit_qualified_expenses", type="money", label="Adjusted qualified education expenses (see instructions). Don’t enter more than $4,000") or dollars(0))
    if aoc_expenses > dollars(0):
        tin_ok = fact(
            context,
            "education_credit_tin_issued_by_due_date",
            type="boolean",
            label="Were the student and filer issued a valid TIN (SSN/ITIN/ATIN) by the due date of the 2025 return (including extensions)?",
        )
        if tin_ok == False:
            return outcome("not_applicable", reason="Student or filer did not have a TIN issued by the return due date.", evidence=[purpose])
        return outcome("required", reason="Taxpayer is eligible and has adjusted qualified education expenses for the American opportunity credit.", evidence=[purpose, magi_def])

    llc_expenses = (fact(context, "lifetime_learning_credit_qualified_expenses", type="money", label="Adjusted qualified education expenses (see instructions). Include the total of all amounts from all Parts III, line 31, on Part II, line 10") or dollars(0))
    if llc_expenses > dollars(0):
        tin_ok = fact(
            context,
            "education_credit_tin_issued_by_due_date",
            type="boolean",
            label="Were the student and filer issued a valid TIN (SSN/ITIN/ATIN) by the due date of the 2025 return (including extensions)?",
        )
        if tin_ok == False:
            return outcome("not_applicable", reason="Student did not have a TIN issued by the return due date.", evidence=[purpose])
        return outcome("required", reason="Taxpayer is eligible and has adjusted qualified education expenses for the lifetime learning credit.", evidence=[purpose, magi_def])

    return outcome("not_applicable", reason="No adjusted qualified education expenses were reported, so there is no education credit to figure.", evidence=[purpose])
