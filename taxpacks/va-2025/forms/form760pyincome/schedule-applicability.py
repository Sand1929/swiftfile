@decision_rule(target="va.form760pyincome", kind="schedule")
def form_760py_income_schedule(context):
    filing_status = choice(
        context,
        "filing_status",
        label="What is your Virginia filing status?",
        options={
            "single": "Single",
            "married_filing_jointly": "Married Filing Jointly",
            "married_filing_separately": "Married Filing Separately",
            "married_filing_combined": "Married Filing Combined",
        },
    )
    is_joint_or_combined = (
        filing_status == "married_filing_jointly"
        or filing_status == "married_filing_combined"
    )
    is_part_year = fact(
        context,
        "is_part_year_resident",
        type="boolean",
        label="Were you a part-year resident of Virginia during the taxable year?",
    )
    has_part_year_resident = is_part_year
    if not has_part_year_resident and is_joint_or_combined:
        has_part_year_resident = fact(
            context,
            "spouse_is_part_year_resident",
            type="boolean",
            label="Was your spouse a part-year resident of Virginia during the taxable year?",
        )

    purpose_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0008",
        "The purpose of the Income Distribution section of the Virginia Schedule of Income is to allocate the items that constitute federal adjusted gross income between Virginia and another state.",
    )

    if not has_part_year_resident:
        return outcome(
            "not_applicable",
            reason="Neither the taxpayer nor the spouse (on a joint or combined return) was a part-year resident of Virginia during the taxable year.",
            evidence=[purpose_quote],
        )

    taxpayer_all_income_va = fact(
        context,
        "prorated_exemptions.all_income_virginia.taxpayer",
        type="boolean",
        label="Was 100% of your own income earned while a Virginia resident or from Virginia sources?",
    )
    all_income_va = taxpayer_all_income_va
    if all_income_va and is_joint_or_combined:
        all_income_va = fact(
            context,
            "prorated_exemptions.all_income_virginia.spouse",
            type="boolean",
            label="Was 100% of your spouse's income earned while a Virginia resident or from Virginia sources?",
        )

    if all_income_va or fact(
        context,
        "all_income_from_virginia_sources_or_while_va_resident",
        type="boolean",
        label="Was all of your 2025 income from Virginia sources or received while you were a Virginia resident?",
    ):
        return outcome(
            "not_applicable",
            reason="All income was earned while a Virginia resident or from Virginia sources, so Form 760 applies instead of Form 760PY and its Schedule of Income.",
            evidence=[
                purpose_quote,
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0009",
                    "If 100% of your federal adjusted gross income was earned while you were a Virginia resident, you do not have to prorate your personal exemptions.",
                ),
            ],
        )

    return outcome(
        "required",
        reason="Form 760PY Schedule of Income is required for a Form 760PY return because a part-year Virginia resident on the return had income earned outside Virginia while a nonresident.",
        evidence=[
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0008",
                "Your return will not be accepted as complete unless Part 1 is completed.",
            ),
            purpose_quote,
        ],
    )
