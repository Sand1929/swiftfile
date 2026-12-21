@decision_rule(target="ca.form3805p", kind="schedule")
def form3805p_requirement(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="1 My California (CA) Residency (Check one) a Myself",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )
    line1 = fact(context, "early_distributions_included_in_income", type="money", label="Early distributions included in income. For Roth IRA distributions, see instructions")
    if line1 is None:
        line1 = dollars(0)
    if line1 > dollars(0) and residency != "nonresident":
        line2 = fact(context, "early_distributions_not_subject_to_tax", type="money", label="Early distributions included on line 1 that are not subject to additional tax. See instructions.")
        if line2 is None:
            line2 = dollars(0)
        if line1 - line2 > dollars(0):
            return outcome("required", reason="You received early distributions that are subject to the additional tax.", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0005", "Received and owe tax on an early distribution from your IRA")])
        code_ok = fact(context, "form1099r_exception_code_correctly_shown", type="boolean", label="Is distribution code 2, 3, or 4 correctly shown in box 7 of federal Form 1099-R for your excepted early distributions?")
        if not code_ok:
            return outcome("required", reason="You meet an exception to the early distribution tax, but distribution code 2, 3, or 4 is not shown or is incorrect on Form 1099-R. You must file even if no tax is owed.", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0005", "Meet an exception to the tax on early distributions and distribution code 2, 3, or 4 is NOT shown or is incorrect on")])
    line5 = fact(context, "education_able_distributions_included_in_income", type="money", label="Distributions included in income from a Coverdell ESA, a QTP, or an ABLE account. See instructions")
    if line5 is None:
        line5 = dollars(0)
    if line5 > dollars(0):
        line6 = fact(context, "education_able_distributions_not_subject_to_tax", type="money", label="Distributions included on line 5 that are not subject to additional tax. See instructions")
        if line6 is None:
            line6 = dollars(0)
        if line5 - line6 > dollars(0):
            return outcome("required", reason="You owe additional tax on Coverdell ESA, QTP, or ABLE account distributions (Part II).", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0005", "Received and owe tax on distributions from Coverdell education savings accounts (ESAs)")])
    line9 = fact(context, "taxable_archer_msa_distribution", type="money", label="Taxable Archer MSA distribution from federal Form 8853, line 8. See instructions")
    if line9 is None:
        line9 = dollars(0)
    if line9 > dollars(0):
        return outcome("required", reason="You received a taxable Archer MSA distribution (Part III).", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0005", "Received taxable distributions from an Archer MSA.")])
    line11 = fact(context, "medicare_advantage_msa_additional_tax_due", type="money", label="Additional tax due from Medicare Advantage MSA distributions. Enter the amount from federal Form 8853, line 13b.")
    if line11 is None:
        line11 = dollars(0)
    if line11 > dollars(0):
        return outcome("required", reason="You owe additional tax on Medicare Advantage MSA distributions (Part III).", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0011", "Any distribution that is subject to the 50% tax under IRC Section 138(c)(2) is also subject")])
    if line1 > dollars(0):
        return outcome("not_applicable", reason="Your early distributions are fully excepted and distribution code 2, 3, or 4 is correctly shown on Form 1099-R; no other part applies.", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0005", "Received an early distribution from your plan but meet an exception to the tax")])
    return outcome("not_applicable", reason="You have no early distributions, taxable education/ABLE distributions, or MSA distributions subject to additional tax.", evidence=[instruction("ca.source_documents.2025_3805p_instructions.section_0004", "report any additional tax you may owe on an early distribution from an IRA")])
