@decision_rule(target="federal.form8960", kind="schedule")
def form_8960_net_investment_income_tax(context):
    who_must_file = instruction(
        "federal.source_documents.i8960.section_0003",
        "Attach Form 8960 to your return if your modified adjusted gross income (MAGI) is greater than the applicable threshold amount.",
    )
    threshold_basis = instruction(
        "federal.source_documents.i8960.section_0049",
        "The threshold amount is based on your filing status.",
    )
    # Read upstream Form 1040 AGI + filing status directly (never Form 8960's own outputs)
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if agi is None or status is None:
        return outcome(
            "not_applicable",
            reason="Adjusted gross income or filing status not provided to determine Form 8960 applicability.",
            evidence=[who_must_file, threshold_basis],
        )
    feie = fact(context, "form_2555_line_42_foreign_earned_income_exclusion", type="money", label="Foreign earned income exclusion (Form 2555, line 42)") or dollars(0)
    feie_ded = fact(context, "form_2555_line_44_deductions_allocable_to_exclusion", type="money", label="Deductions on Form 2555, line 44, allocable to your foreign earned income exclusion") or dollars(0)
    cfc_pfic = fact(context, "niit_magi_cfc_pfic_adjustments_amount", type="money", label="MAGI adjustments for certain CFCs and PFICs") or dollars(0)
    magi = agi + max(dollars(0), feie - feie_ded) + cfc_pfic

    if status == "married_filing_jointly":
        nra_spouse = fact(
            context,
            "treat_nonresident_alien_spouse_as_us_resident_indicator",
            type="boolean",
            label="Are you treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year?",
        )
        if nra_spouse == True:
            elec_g = fact(context, "section_6013_g_election", type="boolean", label="Section 6013(g) election (see instructions)")
            elec_h = fact(context, "section_6013_h_election", type="boolean", label="Section 6013(h) election (see instructions)")
            if not (elec_g == True or elec_h == True):
                threshold = dollars(125000)
            else:
                threshold = dollars(250000)
        else:
            threshold = dollars(250000)
    elif status == "qualifying_surviving_spouse":
        threshold = dollars(250000)
    elif status == "married_filing_separately":
        threshold = dollars(125000)
    else:
        threshold = dollars(200000)
    if magi > threshold:
        return outcome(
            "required",
            reason="Modified adjusted gross income exceeds the filing-status NIIT threshold (26 U.S.C. § 1411).",
            evidence=[who_must_file, threshold_basis],
        )
    return outcome(
        "not_applicable",
        reason="Modified adjusted gross income does not exceed the filing-status NIIT threshold.",
        evidence=[who_must_file, threshold_basis],
    )
