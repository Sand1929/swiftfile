@decision_rule(target="federal.form8582", kind="schedule")
def form_8582_passive_activity_loss_limitations(context):
    who_must_file = instruction("federal.source_documents.i8582.section_0006", "Form 8582 is filed by individuals, estates, and trusts who")
    loss_limit_cite = instruction("federal.source_documents.i8582.section_0007", "wasn’t more than $25,000 ($12,500 if married filing")
    magi_cite = instruction("federal.source_documents.i8582.section_0007", "instructions for line 6, later) was not more than $100,000")
    magi_mfs_cite = instruction("federal.source_documents.i8582.section_0007", "($50,000 if married filing separately).")
    all_met_cite = instruction("federal.source_documents.i8582.section_0007", "If all the above conditions are met, your rental real")

    has_deductions = fact(context, "has_passive_activity_deductions", type="boolean", label="Do you have any passive activity deductions, including prior-year unallowed passive losses?")
    if not has_deductions:
        return outcome("not_applicable", reason="No passive activity deductions or prior-year unallowed losses.", evidence=[who_must_file])

    only_rental = fact(context, "only_passive_activities_are_active_participation_rental_real_estate", type="boolean", label="Were rental real estate activities in which you actively participated your only passive activities?")
    if not only_rental:
        return outcome("required", reason="You have passive activities other than actively participated rental real estate.", evidence=[who_must_file, instruction("federal.source_documents.i8582.section_0007", "Rental real estate activities with active participation")])

    has_prior = fact(context, "has_prior_year_unallowed_passive_losses", type="boolean", label="Do you have prior-year unallowed losses from any passive activity?")
    if has_prior:
        return outcome("required", reason="Prior-year unallowed passive losses must be reported on Form 8582.", evidence=[who_must_file, instruction("federal.source_documents.i8582.section_0007", "You have no prior-year unallowed losses from these (or")])

    has_credits = fact(context, "has_passive_activity_credits", type="boolean", label="Do you have current or prior-year unallowed credits from a passive activity?")
    if has_credits:
        return outcome("required", reason="Passive activity credits prevent use of the filing exception.", evidence=[who_must_file, instruction("federal.source_documents.i8582.section_0007", "You have no current or prior-year unallowed credits from")])

    limited_interest = fact(context, "holds_rental_real_estate_as_limited_partner_or_beneficiary", type="boolean", label="Do you hold any interest in a rental real estate activity as a limited partner or as a beneficiary of an estate or trust?")
    if limited_interest:
        return outcome("required", reason="Limited partner or beneficiary interests in rental real estate prevent use of the exception.", evidence=[who_must_file, instruction("federal.source_documents.i8582.section_0007", "You don’t hold any interest in a rental real estate activity")])

    status = choice(context, "filing_status", label="Filing Status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    is_mfs = status == "married_filing_separately"
    if is_mfs:
        lived_apart = fact(context, "social_security_mfs_lived_apart_entire_year_indicator", type="boolean", label="If you are married filing separately and lived apart from your spouse the entire year, check here")
        if not lived_apart:
            return outcome("required", reason="Married filing separately and did not live apart from spouse all year.", evidence=[who_must_file, instruction("federal.source_documents.i8582.section_0007", "If you’re married filing separately, you lived apart from")])

    l1 = fact(context, "rental_real_estate_activity_net_loss.activity_1", type="money", label="(b) Net loss (line 1b)")
    l2 = fact(context, "rental_real_estate_activity_net_loss.activity_2", type="money", label="(b) Net loss (line 1b)")
    l3 = fact(context, "rental_real_estate_activity_net_loss.activity_3", type="money", label="(b) Net loss (line 1b)")
    l4 = fact(context, "rental_real_estate_activity_net_loss.activity_4", type="money", label="(b) Net loss (line 1b)")
    l5 = fact(context, "rental_real_estate_activity_net_loss.activity_5", type="money", label="(b) Net loss (line 1b)")
    total_loss = (
        (l1 if l1 is not None else dollars(0))
        + (l2 if l2 is not None else dollars(0))
        + (l3 if l3 is not None else dollars(0))
        + (l4 if l4 is not None else dollars(0))
        + (l5 if l5 is not None else dollars(0))
    )
    i1 = fact(context, "rental_real_estate_activity_net_income.activity_1", type="money", label="(a) Net income (line 1a)")
    i2 = fact(context, "rental_real_estate_activity_net_income.activity_2", type="money", label="(a) Net income (line 1a)")
    i3 = fact(context, "rental_real_estate_activity_net_income.activity_3", type="money", label="(a) Net income (line 1a)")
    i4 = fact(context, "rental_real_estate_activity_net_income.activity_4", type="money", label="(a) Net income (line 1a)")
    i5 = fact(context, "rental_real_estate_activity_net_income.activity_5", type="money", label="(a) Net income (line 1a)")
    total_income = (
        (i1 if i1 is not None else dollars(0))
        + (i2 if i2 is not None else dollars(0))
        + (i3 if i3 is not None else dollars(0))
        + (i4 if i4 is not None else dollars(0))
        + (i5 if i5 is not None else dollars(0))
    )
    net_rental_loss = total_loss - total_income

    if is_mfs:
        loss_limit = dollars(12500)
        magi_limit = dollars(50000)
        magi_evidence = magi_mfs_cite
    else:
        loss_limit = dollars(25000)
        magi_limit = dollars(100000)
        magi_evidence = magi_cite

    if net_rental_loss > loss_limit:
        return outcome("required", reason="Total rental real estate loss exceeds the exception limit.", evidence=[who_must_file, loss_limit_cite])

    magi = fact(context, "modified_adjusted_gross_income", type="money", label="6 Enter modified adjusted gross income, but not less than zero. See instructions 6")
    if magi is not None and magi > magi_limit:
        return outcome("required", reason="Modified adjusted gross income exceeds the exception limit.", evidence=[who_must_file, magi_cite, magi_mfs_cite])

    return outcome("not_applicable", reason="All conditions of the rental real estate exception are met.", evidence=[all_met_cite, loss_limit_cite, magi_evidence])
