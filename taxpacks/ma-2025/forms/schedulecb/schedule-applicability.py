@decision_rule(target="ma.schedulecb", kind="schedule")
def schedule_cb_circuit_breaker_credit(context):
    mfs_cite = instruction("ma.source_documents.2025_form_1_instructions.section_0001", "No credit is allowed for a married taxpayer unless")
    dependent_cite = instruction("ma.source_documents.2025_form_1_instructions.section_0001", "or is the dependent of another taxpayer.")
    age_cite = instruction("ma.source_documents.2025_form_1_instructions.section_0001", "Note: Make sure the over age 65 oval(s) is filled")
    nonresident_cite = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0002", "(part-year residents only)")
    claim_cite = instruction("ma.source_documents.2025_form_1_instructions.section_0003", "a completed Schedule CB, Circuit Breaker Credit,")
    eligible_cite = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0002", "Certain senior citizens in Massachusetts may be")

    full_year = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")

    if full_year:
        status = choice(context, "filing_status", label="Filing status", options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        })
        if status == "married_filing_separately":
            return outcome("not_applicable", reason="No Circuit Breaker Credit for married filing separately.", evidence=[mfs_cite])
        age_count = semantic_value(context, "return.exemptions.age_65_or_over_count", type="whole_number", blank="zero")
    else:
        residency = choice(context, "residency_status", label="Residency status", options={
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        })
        if residency == "nonresident" or residency == "nonresident_composite_return":
            return outcome("not_applicable", reason="Nonresidents cannot claim the Senior Circuit Breaker Credit.", evidence=[nonresident_cite])
        status = choice(context, "filing_status", label="Filing status", options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        })
        if status == "married_filing_separately":
            return outcome("not_applicable", reason="No Circuit Breaker Credit for married filing separately.", evidence=[mfs_cite])
        age_count = semantic_value(context, "age_65_or_over_count", type="whole_number", blank="zero")

    if age_count > 0:
        wants_claim = election(context, "schedule_cb.claim_circuit_breaker_credit", label="Did you own or rent a Massachusetts principal residence during 2025 and do you want to claim the Circuit Breaker Credit?")
        if wants_claim:
            is_dependent = fact(context, "taxpayer.is_dependent_of_another_taxpayer", type="boolean", label="Are you the dependent of another taxpayer?")
            if not is_dependent:
                return outcome("required", reason="Senior taxpayer with a Massachusetts principal residence claiming the Circuit Breaker Credit must enclose Schedule CB.", evidence=[eligible_cite, claim_cite, age_cite])
            return outcome("not_applicable", reason="A dependent of another taxpayer cannot claim the credit.", evidence=[dependent_cite])
        return outcome("not_applicable", reason="Taxpayer is not claiming the Circuit Breaker Credit for a Massachusetts principal residence.", evidence=[claim_cite])

    return outcome("not_applicable", reason="Neither taxpayer nor spouse is age 65 or over.", evidence=[age_cite])
