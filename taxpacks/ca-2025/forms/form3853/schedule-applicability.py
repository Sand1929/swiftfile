@decision_rule(target="ca.form3853", kind="schedule")
def form3853_health_coverage_exemptions_and_penalty(context):
    who_must_file = instruction("ca.source_documents.2025_3853_instructions.section_0005", "File form FTB 3853 to report or claim a coverage exemption and/or calculate")
    cannot_check_box = instruction("ca.source_documents.2025_3853_instructions.section_0005", "You are unable to check the full-year health care coverage box on")
    dependent_rule = instruction("ca.source_documents.2025_3853_instructions.section_0005", "If you can be claimed as a dependent by another taxpayer, you do not")
    full_year_rule = instruction("ca.source_documents.2025_3853_instructions.section_0041", "If you can check the full-year health care coverage box on Side 3 of")
    below_threshold_file = instruction("ca.source_documents.2025_3853_instructions.section_0032", "You need to file form FTB 3853 and check the")
    not_required_return = instruction("ca.source_documents.2025_3853_instructions.section_0005", "Not required to file a tax return. If you are not required to file a tax")
    below_threshold_exempt = instruction("ca.source_documents.2025_3853_instructions.section_0042", "You do not owe an Individual Shared Responsibility Penalty if your applicable household income or gross income is below the filing threshold.")

    agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    agi_540nr = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    agi_2ez = semantic_value(context, "total_income", type="money")
    has_540_income = agi_540 is not None and agi_540 != dollars(0)
    has_540nr_income = agi_540nr is not None and agi_540nr != dollars(0)
    has_2ez_income = agi_2ez is not None and agi_2ez != dollars(0)
    has_nonzero_income = has_540_income or has_540nr_income or has_2ez_income
    is_540nr = (has_540nr_income and not has_540_income and not has_2ez_income) or (agi_540nr is not None and agi_540 is None and agi_2ez is None)

    is_2ez = (has_2ez_income and not has_540_income and not has_540nr_income) or (agi_2ez is not None and agi_540 is None and agi_540nr is None)

    if is_540nr:
        can_be_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.")
    else:
        can_be_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.")

    if can_be_dependent is not None and can_be_dependent:
        return outcome("not_applicable", reason="Taxpayer can be claimed as a dependent by another taxpayer", evidence=[dependent_rule])

    if is_540nr:
        full_year = fact(context, "ca.form540nr.full_year_health_care_coverage", type="boolean", label="If you and your household had full-year health care coverage, check the box. See instructions. Medicare Part A or C coverage is qualifying health care coverage. If you did not check the box, see instructions.")
    else:
        full_year = fact(context, "had_full_year_health_care_coverage", type="boolean", label="If you and your household had full-year health care coverage, check the box. See instructions. Medicare Part A or C coverage is qualifying health care coverage.")

    if full_year is None:
        if not has_nonzero_income:
            return outcome("not_applicable", reason="No non-zero California income and full-year coverage not answered; household is below the filing threshold and not required to file form FTB 3853", evidence=[not_required_return, below_threshold_exempt, full_year_rule, cannot_check_box])
        return outcome("not_applicable", reason="Full-year coverage not answered; no evidence a household member lacked coverage", evidence=[full_year_rule, cannot_check_box])
    if full_year:
        return outcome("not_applicable", reason="Household had full-year health care coverage", evidence=[full_year_rule])

    if has_nonzero_income:
        return outcome("required", reason="Not a dependent, lacked full-year coverage, and filing a California return with non-zero income", evidence=[who_must_file, cannot_check_box, dependent_rule])

    pay_540 = semantic_value(context, "total_payments", type="money", blank="zero")
    tax_540 = semantic_value(context, "total_tax", type="money", blank="zero")
    pay_540nr = semantic_value(context, "ca.form540nr.total_payments", type="money", blank="zero")
    tax_540nr = semantic_value(context, "ca.form540nr.total_tax", type="money", blank="zero")
    pay_2ez = semantic_value(context, "form_540_2ez_total_payments", type="money", blank="zero")
    tax_2ez = semantic_value(context, "tax_after_credits", type="money", blank="zero")
    if (
        pay_540 > dollars(0)
        or tax_540 > dollars(0)
        or pay_540nr > dollars(0)
        or tax_540nr > dollars(0)
        or pay_2ez > dollars(0)
        or tax_2ez > dollars(0)
    ):
        return outcome("required", reason="Taxpayer is filing a California return with payments, credits, or tax without full-year coverage and must file form FTB 3853", evidence=[who_must_file, cannot_check_box, below_threshold_file])

    if is_540nr:
        withheld = fact(context, "ca.form540nr.ca_income_tax_withheld", type="money", label="California income tax withheld")
    elif is_2ez:
        withheld = fact(context, "total_tax_withheld", type="money", label="Total California income tax withheld")
    else:
        withheld = fact(context, "ca_income_tax_withheld", type="money", label="California income tax withheld")
    gross_income = fact(context, "california_gross_income", type="money", label="California gross income")
    has_withholding_or_gross = (
        (withheld is not None and withheld > dollars(0))
        or (gross_income is not None and gross_income > dollars(0))
    )

    if has_withholding_or_gross:
        return outcome("required", reason="Taxpayer is filing a California return without full-year coverage and must file form FTB 3853 to claim the Part II below-filing-threshold exemption", evidence=[who_must_file, cannot_check_box, below_threshold_file])
    return outcome("not_applicable", reason="No non-zero California income and no withholding or gross income indicating a filed return; household is below the filing threshold and not required to file a tax return or form FTB 3853", evidence=[who_must_file, not_required_return, below_threshold_exempt])
