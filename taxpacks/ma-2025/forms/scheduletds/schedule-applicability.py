@decision_rule(target="ma.scheduletds", kind="schedule")
def schedule_tds_requirement(context):
    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year:
        filing_tds = fact(
            context,
            "return.is_filing_schedule_tds",
            type="boolean",
            label="Fill in if the following applies: Filing Schedule TDS",
        )
    else:
        filing_tds = fact(
            context,
            "return.is_filing_schedule_tds",
            type="boolean",
            label="Fill in if the following applies: Filing Schedule TDS",
        )

    if filing_tds:
        return outcome(
            "required",
            reason="Schedule TDS is required because the taxpayer is making disclosures required by law or DOR guidance.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_tds.section_0001",
                    "Enclose a separate Schedule TDS for each issue being addressed.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule TDS is not applicable because the taxpayer is not making any disclosures.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_tds.section_0001",
                "Enclose a separate Schedule TDS for each issue being addressed.",
            ),
        ],
    )
