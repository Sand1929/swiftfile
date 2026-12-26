@decision_rule(target="ma.form1", kind="filing")
def form1_filing_requirement(context):
    is_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if not is_resident:
        return outcome(
            "not_applicable",
            reason="Form 1 is only filed by full-year residents of Massachusetts.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0037",
                    "If you fit this description\nyou should file a Massachusetts Resident Income\nTax Return, Form 1.",
                ),
            ],
        )

    gross_income = fact(
        context,
        "taxpayer.massachusetts_gross_income",
        type="money",
        label="Massachusetts gross income",
    )
    if gross_income is None:
        gross_income = semantic_value(
            context,
            "return.total_5_percent_income",
            type="money",
        )
    filing_threshold = dollars(8000)

    if gross_income is not None and gross_income > filing_threshold:
        must_file_cite = instruction(
            "ma.source_documents.2025_form_1_instructions.section_0035",
            "If you were a resident of Massachusetts and your\ngross income was more than $8,000",
        )
        return outcome(
            "must_file",
            reason="Massachusetts full-year residents with gross income over $8,000 must file Form 1.",
            evidence=[must_file_cite],
        )

    not_required_cite = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0035",
        "If your gross income was\n$8,000 or less, you do not need to file a return.",
    )
    return outcome(
        "not_required",
        reason="Massachusetts residents with gross income of $8,000 or less are not required to file a return.",
        evidence=[not_required_cite],
    )
