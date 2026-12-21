@decision_rule(target="ca.scheduleca540nr", kind="schedule")
def scheduleca540nr_requirement(context):
    purpose = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0004", "Use Schedule CA (540NR) to determine California taxable income by doing the following:")
    nonres = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0014", "Full-year nonresident: A nonresident is only taxed on income derived from California sources.")
    partyear = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0014", "Part-year resident: A part-year resident is taxed on all income from all sources while a resident and only on income derived from California sources while a nonresident.")
    joint_rule = instruction("ca.source_documents.2025_540nr_ca_instructions.section_0014", "Full-year residents use Form 540NR if ﬁling jointly with a spouse/RDP who is a nonresident or a part-year resident.")

    return_form = choice(context, "california_return_form_type", label="Which California individual income tax return are you filing?", options={"form_540": "Form 540", "form_540_2ez": "Form 540 2EZ", "form_540nr": "Form 540NR"})
    if return_form is not None and return_form != "form_540nr":
        return outcome("not_applicable", reason="Schedule CA (540NR) applies only to Form 540NR filers, not Form 540 or Form 540 2EZ", evidence=[purpose, joint_rule])

    taxpayer_status = choice(context, "taxpayer_ca_residency_status", label="1 My California (CA) Residency (Check one) a Myself", options={"nonresident": "Nonresident", "part_year_resident": "Part-year resident", "resident": "Resident"})
    if taxpayer_status is None:
        return outcome("not_applicable", reason="Taxpayer residency status is unanswered; cannot determine Schedule CA (540NR) requirement", evidence=[purpose])
    if taxpayer_status == "nonresident":
        return outcome("required", reason="Form 540NR filer who was a nonresident must complete Schedule CA (540NR)", evidence=[purpose, nonres])
    if taxpayer_status == "part_year_resident":
        return outcome("required", reason="Form 540NR filer who was a part-year resident must complete Schedule CA (540NR)", evidence=[purpose, partyear])
    if return_form is None or return_form == "none":
        return outcome("not_applicable", reason="California return form not identified; Schedule CA (540NR) is not required without a Form 540NR filing", evidence=[purpose])

    filing_status = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
    if filing_status != "married_filing_jointly":
        return outcome("not_applicable", reason="Full-year resident not filing jointly with a nonresident or part-year resident spouse/RDP", evidence=[joint_rule])

    spouse_status = choice(context, "spouse_ca_residency_status", label="1 My California (CA) Residency (Check one) b Spouse", options={"nonresident": "Nonresident", "part_year_resident": "Part-year resident", "resident": "Resident"})
    if spouse_status is None:
        return outcome("not_applicable", reason="Spouse/RDP residency status is unanswered; cannot determine Schedule CA (540NR) requirement", evidence=[joint_rule])
    if spouse_status == "nonresident" or spouse_status == "part_year_resident":
        return outcome("required", reason="Full-year resident filing Form 540NR jointly with a nonresident or part-year resident spouse/RDP", evidence=[purpose, joint_rule])
    return outcome("not_applicable", reason="Both spouses/RDPs were full-year residents; Schedule CA (540NR) does not apply", evidence=[joint_rule])
