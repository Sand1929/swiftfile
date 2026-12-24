@decision_rule(target="md.form505x", kind="filing")
def form_505x_filing_requirement(context):
    irs_changed = choice(
        context,
        "original_federal_return_changed_by_irs",
        label="Has your original federal return been changed or corrected by the Internal Revenue Service?",
        options={"yes": "Yes", "no": "No"},
    )
    if irs_changed == "yes":
        irs_increase = fact(
            context,
            "irs_adjustments_increase_maryland_taxable_income",
            type="boolean",
            label="Did the Internal Revenue Service adjustments result in an increase to Maryland taxable income?",
        )
        if irs_increase:
            return outcome(
                "must_file",
                reason="An amended return must be filed within 90 days after an IRS final determination that increases Maryland taxable income.",
                evidence=[
                    instruction(
                        "md.source_documents.2025_form_505x.section_0003",
                        "If the Internal Revenue Service issued a final determination of adjustments that would result in an increase to Maryland taxable income, file the amended return within ninety days after the final determination.",
                    ),
                    instruction(
                        "md.source_documents.2025_form_505x.section_0007",
                        "If your tax has been increased by the Internal Revenue Service, you must report this increase to the Revenue Administration Division within 90 days from the final IRS determination.",
                    ),
                ],
            )

    fed_amended = choice(
        context,
        "federal_amended_return_being_filed",
        label="Is an amended federal return being filed?",
        options={"yes": "Yes", "no": "No"},
    )
    if fed_amended == "yes":
        return outcome(
            "must_file",
            reason="Taxpayer is filing an amended federal return, which requires filing Form 505X to report conforming changes on the Maryland nonresident return.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0007",
                    "Most changes to your federal return will result in changes on your Maryland return and you will need the information from your federal amendment to complete your Maryland amended return. Therefore, complete your federal return first. Maryland law requires that your income and deductions be entered on your Maryland return exactly as they were reported on your federal return and schedules.",
                ),
                instruction(
                    "md.source_documents.2025_form_505x.section_0007",
                    "If you are amending your federal return, attach a photocopy of the federal Form 1040X and any revised schedules to your Maryland Form 505X.",
                ),
            ],
        )

    elect_amend = election(
        context,
        "amend_maryland_nonresident_return",
        label="Do you elect to file an amended Maryland nonresident tax return?",
    )
    if elect_amend:
        return outcome(
            "must_file",
            reason="Taxpayer elects to file an amended Maryland nonresident tax return.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_505x.section_0003",
                    "Generally, Form 505X must be filed within three years from the date the original return was due (including extensions) or filed.",
                ),
            ],
        )

    return outcome(
        "not_required",
        reason="Taxpayer has no mandatory IRS adjustment increasing Maryland taxable income, is not filing an amended federal return, and has not elected to file an amended Maryland nonresident return.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_505x.section_0003",
                "Generally, Form 505X must be filed within three years from the date the original return was due (including extensions) or filed.",
            ),
        ],
    )
