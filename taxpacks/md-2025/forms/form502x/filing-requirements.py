@decision_rule(target="md.form502x", kind="filing")
def form502x_filing(context):
    irs_adjustment_increase = fact(
        context,
        "irs_adjustment_increased_maryland_taxable_income",
        type="boolean",
        label="Did the IRS issue a final determination of adjustments that resulted in an increase to Maryland taxable income?",
    )
    elect_amend = election(
        context,
        "amend_maryland_return",
        label="Do you choose to file an amended Maryland income tax return?",
    )

    if not irs_adjustment_increase and not elect_amend:
        return outcome(
            "not_required",
            reason="Taxpayer does not elect to file an amended Maryland return and has no IRS adjustment requiring Form 502X.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502x.section_0003",
                    "Generally, Form 502X must be filed within three years from the\ndate the original return was filed or within two years from the\ndate the tax was paid, whichever is later.",
                )
            ],
        )

    residency = choice(
        context,
        "residency_status",
        label="Check: Full-year resident",
        options={
            "full_year_resident": "Full-year resident",
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
        },
    )

    if residency == "nonresident":
        changing_to_resident = fact(
            context,
            "changing_from_nonresident_to_resident",
            type="boolean",
            label="Are you changing your status from a nonresident to a resident?",
        )
        if changing_to_resident:
            return outcome(
                "must_file",
                reason="Taxpayers changing status from nonresident to resident must use Form 502X.",
                evidence=[
                    instruction(
                        "md.source_documents.2025_form_502x.section_0027",
                        "In addition, if you are changing from nonresident to resident\nstatus, you must use Form 502X and see Instruction 13.",
                    )
                ],
            )

        amending_515 = fact(
            context,
            "amending_form_515",
            type="boolean",
            label="Are you a nonresident amending Form 515?",
        )
        if amending_515:
            return outcome(
                "must_file",
                reason="Nonresidents amending Form 515 must use Form 502X and a revised Form 505NR.",
                evidence=[
                    instruction(
                        "md.source_documents.2025_form_502x.section_0026",
                        "Generally, nonresident taxpayers will use Form 505X and\nForm 505NR to amend their return; however, nonresidents\nwho wish to amend Form 515, must use Form 502X and a\nrevised Form 505NR.",
                    )
                ],
            )

        return outcome(
            "not_required",
            reason="Nonresident taxpayers amending a return other than Form 515 must use Form 505X rather than Form 502X.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502x.section_0026",
                    "Generally, nonresident taxpayers will use Form 505X and\nForm 505NR to amend their return; however, nonresidents\nwho wish to amend Form 515, must use Form 502X and a\nrevised Form 505NR.",
                )
            ],
        )

    if irs_adjustment_increase:
        return outcome(
            "must_file",
            reason="The IRS issued a final determination of adjustments that would result in an increase to Maryland taxable income, requiring Form 502X to be filed.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502x.section_0003",
                    "• If the IRS issued a final determination of adjustments that\nwould result in an increase to Maryland taxable income, file\nForm 502X within 90 days after the final determination.",
                )
            ],
        )

    return outcome(
        "must_file",
        reason="Taxpayer elects to file an amended Maryland resident return.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502x.section_0003",
                "Generally, Form 502X must be filed within three years from the\ndate the original return was filed or within two years from the\ndate the tax was paid, whichever is later.",
            )
        ],
    )
