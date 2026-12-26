@decision_rule(target="va.form760", kind="filing")
def form760_filing_requirement(context):
    resident_cite = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "Every Virginia resident whose Virginia adjusted gross income\nis at or above the minimum threshold must file.",
    )
    refund_cite = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "You must\nfile a return to receive a refund.",
    )
    is_resident = fact(
        context,
        "is_virginia_resident",
        type="boolean",
        label="Were you a full-year Virginia resident for 2025 (or a part-year resident with all income from Virginia sources or received while a Virginia resident)?",
    )
    if not is_resident and not (
        fact(context, "is_part_year_resident", type="boolean", label="Were you (or your spouse, if filing jointly or combined) a part-year Virginia resident in 2025?")
        and fact(context, "all_income_from_virginia_sources_or_while_va_resident", type="boolean", label="Was all of your 2025 income from Virginia sources or received while you were a Virginia resident?")
    ):
        return outcome(
            "not_applicable",
            reason="Form 760 is for Virginia residents; part-year residents and nonresidents file Form 760PY or Form 763.",
            evidence=[resident_cite],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing Status Enter in box (1 = Single, 2 = Joint, and 3 = Married Filing Separately) Code",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Joint",
            "married_filing_separately": "3 = Married Filing Separately",
        },
    )
    is_loss = semantic_value(
        context,
        "virginia_adjusted_gross_income_is_loss",
        type="boolean",
    )
    vagi = semantic_value(
        context,
        "virginia_adjusted_gross_income",
        type="money",
        blank="zero",
    )

    if status == "married_filing_jointly":
        threshold_cite = instruction(
            "va.source_documents.2025_form_760_instructions.section_0042",
            "Married filing jointly and combined VAGI is $23,900\nor more",
        )
        threshold = dollars(23900)
        meets_threshold = not is_loss and vagi >= threshold
        if meets_threshold:
            return outcome(
                "must_file",
                reason="Combined Virginia adjusted gross income meets or exceeds the filing threshold of $23,900 for married filing jointly.",
                evidence=[resident_cite, threshold_cite],
            )
    elif status == "married_filing_separately":
        threshold_cite = instruction(
            "va.source_documents.2025_form_760_instructions.section_0042",
            "Married filing separately and your VAGI is $11,950 or\nmore",
        )
        threshold = dollars(11950)
        meets_threshold = not is_loss and vagi >= threshold
        if meets_threshold:
            return outcome(
                "must_file",
                reason="Virginia adjusted gross income meets or exceeds the filing threshold of $11,950 for married filing separately.",
                evidence=[resident_cite, threshold_cite],
            )
    else:
        threshold_cite = instruction(
            "va.source_documents.2025_form_760_instructions.section_0042",
            "Single and your VAGI is $11,950 or more",
        )
        threshold = dollars(11950)
        meets_threshold = not is_loss and vagi >= threshold
        if meets_threshold:
            return outcome(
                "must_file",
                reason="Virginia adjusted gross income meets or exceeds the filing threshold of $11,950 for single filers.",
                evidence=[resident_cite, threshold_cite],
            )

    elect_refund = fact(
        context,
        "elect_file_for_refund",
        type="boolean",
        label="Are you filing to claim a refund of Virginia income tax withheld or estimated tax paid?",
    )
    if elect_refund:
        return outcome(
            "must_file",
            reason="Virginia adjusted gross income is below the filing threshold, but a return must be filed to receive a refund of tax withheld or estimated tax paid.",
            evidence=[threshold_cite, refund_cite],
        )
    return outcome(
        "not_required",
        reason="Virginia adjusted gross income is below the filing threshold for your filing status and no refund is being claimed.",
        evidence=[resident_cite, threshold_cite],
    )
