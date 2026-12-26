@decision_rule(target="ca.form540nr", kind="filing")
def form540nr_filing_requirement(context):
    which_form = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0009", "Use Form 540NR if either you or your spouse/RDP were a nonresident or part-year")
    full_year = fact(context, "full_year_resident", type="boolean", label="Were you and your spouse/RDP residents during the entire year 2025?")
    if full_year:
        return outcome("not_applicable", reason="Full-year California residents file Form 540 or 540 2EZ instead of Form 540NR.", evidence=[which_form])

    intro = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "If you are a nonresident of California and received income in 2025 with sources in")
    nonres_rule = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0014", "Nonresidents of California who received California sourced income in 2025, or")

    ca_agi = semantic_value(context, "adjusted_gross_income_ca_amount", type="money", blank="zero")
    has_ca_nexus = ca_agi != dollars(0)
    if not has_ca_nexus:
        ca_wages = fact(context, "ca.form540nr.total_ca_wages", type="money", label="Total California wages from your federal Form(s) W-2, box 16")
        if ca_wages is not None and ca_wages > dollars(0):
            has_ca_nexus = True
    if not has_ca_nexus:
        ca_bus = fact(context, "business_income_or_loss_ca_amount", type="money", label="Business income or (loss) (California)")
        ca_rent = fact(context, "rental_real_estate_royalties_partnerships_etc_ca_amount", type="money", label="Rental real estate, royalties, partnerships, S corporations, trusts, etc. (California)")
        if (ca_bus is not None and ca_bus != dollars(0)) or (ca_rent is not None and ca_rent != dollars(0)):
            has_ca_nexus = True
    if not has_ca_nexus:
        has_ca_nexus = fact(context, "part_year_resident_or_ca_source_income", type="boolean", label="Were you (or your spouse/RDP, if filing jointly) a part-year California resident or did you receive income from California sources in 2025?")

    step1 = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "Step 1: Is your gross income (gross income is computed under California law and")
    step2 = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "Step 2: Is your adjusted gross income (adjusted gross income is computed under")
    line17_note = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025", "Combine line 15 and line 16. This amount should match the amount on Schedule CA")

    filing_status = None
    if has_ca_nexus:
        filing_status = choice(context, "filing_status", label="Filing status", options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            "single": "Single",
        })
        is_married = filing_status == "married_filing_jointly" or filing_status == "married_filing_separately"
        is_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.")

        gross_income = fact(context, "california_gross_income", type="money", label="Gross income from all sources (computed under California law)")

        if is_dependent:
            dep_row = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "More than your standard deduction")
            ws_min = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0027", "2. Minimum standard deduction: $1,350.00.")
            ws_result = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0027", "5. Standard deduction. Enter the smaller of line 3 or line 4 here and on Form")
            earned = fact(context, "dependent_standard_deduction_earned_income", type="money", label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2")
            if earned is None:
                wages_fb = fact(context, "wages_salaries_tips", type="money", label="Wages, salaries, tips, etc.")
                if wages_fb is not None and wages_fb > dollars(0):
                    earned = wages_fb + dollars(450)
                else:
                    earned = dollars(0)
            larger = max(earned, dollars(1350))
            if filing_status == "single" or filing_status == "married_filing_separately":
                cap = dollars(5706)
                ws_cap = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0027", "enter $5,706.")
            else:
                cap = dollars(11412)
                ws_cap = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0027", "spouse/RDP, enter $11,412.")
            std_ded = min(larger, cap)
            if gross_income is not None and gross_income > std_ded:
                return outcome("must_file", reason="As a dependent, gross income exceeds your standard deduction (Step 1).", evidence=[intro, step1, dep_row, ws_min, ws_cap, ws_result])
            agi = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money", blank="zero")
            if agi > std_ded:
                return outcome("must_file", reason="As a dependent of another person, adjusted gross income (line 17) exceeds your standard deduction (Step 2).", evidence=[intro, step2, line17_note, dep_row, ws_min, ws_cap, ws_result])
        else:
            age_rule = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024", "*If your 65th birthday is on January 1, 2026, you are considered to be age 65 on")
            senior_cutoff = date("1961-01-01")
            tp_dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
            tp_senior = tp_dob is not None and tp_dob <= senior_cutoff
            if is_married:
                sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)")
                sp_senior = sp_dob is not None and sp_dob <= senior_cutoff
                if tp_senior and sp_senior:
                    age_status = "both_65_or_older"
                    gross_age_status = "65_or_older_both_spouses"
                elif tp_senior or sp_senior:
                    age_status = "one_65_or_older"
                    gross_age_status = "65_or_older_one_spouse"
                else:
                    age_status = "both_under_65"
                    gross_age_status = "under_65_both_spouses"
            else:
                if tp_senior:
                    age_status = "65_or_older"
                    gross_age_status = "65_or_older"
                else:
                    age_status = "under_65"
                    gross_age_status = "under_65"

            mfs_combine = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "must be combined;")
            combined_gross_income = gross_income
            if filing_status == "married_filing_separately":
                spouse_gross = fact(context, "spouse_california_gross_income", type="money", label="Spouse's/RDP's California gross income (combined for married/RDP filing separately)")
                if combined_gross_income is None:
                    combined_gross_income = spouse_gross
                elif spouse_gross is not None:
                    combined_gross_income = combined_gross_income + spouse_gross

            dependents = semantic_value(context, "ca.form540nr.dependent_exemption_count", type="whole_number", blank="zero")
            if dependents is None:
                dependents = 0

            gross_threshold = lookup(context, "ca.form540nr.filing_requirement_gross_income", keys=[filing_status, gross_age_status, dependents], type="money", column="gross_income_threshold")
            if combined_gross_income is not None and gross_threshold is not None and combined_gross_income > gross_threshold:
                if filing_status == "married_filing_separately":
                    return outcome("must_file", reason="Combined gross income of both spouses/RDPs exceeds the California Gross Income filing threshold (Step 1).", evidence=[intro, which_form, step1, mfs_combine, age_rule])
                return outcome("must_file", reason="Gross income exceeds the California Gross Income filing threshold (Step 1).", evidence=[intro, which_form, step1, age_rule])

            combined_agi = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money", blank="zero")
            if filing_status == "married_filing_separately":
                spouse_agi = fact(context, "spouse_ca_adjusted_gross_income", type="money", label="Spouse's/RDP's California adjusted gross income (combined for married/RDP filing separately)")
                if spouse_agi is not None:
                    combined_agi = combined_agi + spouse_agi

            threshold = lookup(context, "ca.form540nr.filing_requirement_adjusted_gross_income", keys=[filing_status, age_status, dependents], type="money", column="agi_threshold")
            if threshold is not None and combined_agi > threshold:
                if filing_status == "married_filing_separately":
                    return outcome("must_file", reason="Combined adjusted gross income of both spouses/RDPs exceeds the California Adjusted Gross Income filing threshold (Step 2).", evidence=[intro, step2, line17_note, mfs_combine, age_rule])
                return outcome("must_file", reason="Adjusted gross income from all sources (line 17) exceeds the California Adjusted Gross Income filing threshold (Step 2).", evidence=[intro, step2, line17_note, age_rule])

    step3 = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "Step 3: If your income is less than the amounts on the chart, you may still have a")
    other_sit = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0007", "If you have a tax liability for 2025 or owe any of the following taxes for 2025, you")
    child_rule = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0006", "complete Form 540NR and form FTB 3800, Tax Computation for Certain Children")

    lump_sum_or_trust_tax = semantic_value(context, "ca.form540nr.other_taxes", type="money", blank="zero")
    amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money", blank="zero")
    form540nr_amt = semantic_value(context, "ca.form540nr.alternative_minimum_tax", type="money", blank="zero")
    other_taxes_recapture = semantic_value(context, "ca.form540nr.other_taxes_and_credit_recapture", type="money", blank="zero")
    child_tax = semantic_value(context, "child_tax", type="money")
    total_tax = semantic_value(context, "ca.form540nr.total_tax", type="money", blank="zero")

    if lump_sum_or_trust_tax > dollars(0):
        return outcome("must_file", reason="Tax on a lump-sum distribution or accumulation distribution from a trust is owed (Step 3).", evidence=[intro, step3, other_sit])
    if amt > dollars(0) or form540nr_amt > dollars(0):
        return outcome("must_file", reason="Alternative minimum tax is owed (Step 3).", evidence=[intro, step3, other_sit])
    if other_taxes_recapture > dollars(0):
        return outcome("must_file", reason="Additional tax on a qualified retirement plan, IRA, MSA, or credit recapture is owed (Step 3).", evidence=[intro, step3, other_sit])
    if child_tax is not None and child_tax > dollars(0):
        return outcome("must_file", reason="Tax for a child with unearned income (form FTB 3800) is owed (Step 3).", evidence=[intro, step3, child_rule, other_sit])
    if total_tax > dollars(0):
        return outcome("must_file", reason="Taxpayer has a California tax liability for 2025 (Step 3).", evidence=[intro, step3, other_sit])

    other = fact(context, "has_other_filing_requirement_situations", type="boolean", label="Do any other special filing situations not computed on your forms apply to you (such as deferred tax on certain installment obligations or other situations in 'Requirements for Children with Unearned Income' or 'Other Situations When You Must File')?")
    if other:
        return outcome("must_file", reason="A special filing situation (children with unearned income or other taxes owed) applies (Step 3).", evidence=[intro, step3, other_sit])

    if not has_ca_nexus:
        return outcome("not_required", reason="Nonresident for all of 2025 with no California-source income and no special taxes owed.", evidence=[which_form, intro, nonres_rule, step3, other_sit])

    step4 = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "Step 4: Are you married/RDP")
    step4_yes = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0005", "If yes, prepare a tax return. If you owe tax, you")
    if filing_status == "married_filing_separately":
        return outcome("not_required", reason="Income does not exceed the filing thresholds, no special taxes apply, and no California tax is owed on Form 540NR (Step 4).", evidence=[intro, step1, step2, step3, step4, step4_yes])

    return outcome("not_required", reason="Income does not exceed the gross income or AGI thresholds and no other filing situation applies.", evidence=[intro, step1, step2, step3, step4])
