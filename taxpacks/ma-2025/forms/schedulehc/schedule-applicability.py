@decision_rule(target="ma.schedulehc", kind="schedule")
def schedule_hc_filing_requirement(context):
    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if is_full_year:
        filing_status = choice(
            context,
            "filing_status",
            label="1 FILING STATUS. Fill in only one fling status (See instructions) Single",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "single": "Single",
            },
        )
        taxpayer_under_18 = fact(
            context,
            "taxpayer.is_under_age_18",
            type="boolean",
            label="Fill in if under age 18. See instructions Taxpayer",
        )
        if filing_status == "married_filing_jointly":
            spouse_under_18 = fact(
                context,
                "spouse.is_under_age_18",
                type="boolean",
                label="Fill in if under age 18. See instructions Spouse",
            )
            if taxpayer_under_18 and spouse_under_18:
                return outcome(
                    "not_applicable",
                    reason="Both taxpayer and spouse are under age 18 and not subject to the health care mandate.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                            "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                        )
                    ],
                )
            else:
                return outcome(
                    "required",
                    reason="Full-year Massachusetts residents age 18 and over must file Schedule HC.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                            "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                        )
                    ],
                )
        else:
            if taxpayer_under_18:
                return outcome(
                    "not_applicable",
                    reason="Taxpayer is under age 18 and not subject to the health care mandate.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                            "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                        )
                    ],
                )
            else:
                return outcome(
                    "required",
                    reason="Full-year Massachusetts residents age 18 and over must file Schedule HC.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                            "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                        )
                    ],
                )
    else:
        res_status = choice(
            context,
            "residency_status",
            label="Fill in one only. See instructions: Nonresident",
            options={
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident": "Nonresident",
                "nonresident_composite_return": "Nonresident composite return",
                "part_year_resident": "Part-year resident",
            },
        )
        if (
            res_status == "part_year_resident"
            or res_status == "both_nonresident_and_part_year_resident"
        ):
            less_than_three_months = fact(
                context,
                "taxpayer.part_year_resident_less_than_three_months",
                type="boolean",
                label="Were you a resident of Massachusetts for less than three full months?",
            )
            if less_than_three_months:
                return outcome(
                    "not_applicable",
                    reason="Part-year residents who were residents of Massachusetts for less than three full months are not required to file Schedule HC.",
                    evidence=[
                        instruction(
                            "ma.source_documents.2025_schedule_hc_instructions.section_0003",
                            "Note: Part-year residents are not required to file\nSchedule HC if they were residents of Massachu-\nsetts for less than three full months.",
                        )
                    ],
                )

            nrpy_filing_status = choice(
                context,
                "filing_status",
                label="Single",
                options={
                    "head_of_household": "Head of household",
                    "married_filing_jointly": "Married filing jointly",
                    "married_filing_separately": "Married filing separately",
                    "single": "Single",
                },
            )
            taxpayer_under_18 = fact(
                context,
                "taxpayer.is_under_age_18",
                type="boolean",
                label="Fill in if under age 18. See instructions Taxpayer",
            )
            if nrpy_filing_status == "married_filing_jointly":
                spouse_under_18 = fact(
                    context,
                    "spouse.is_under_age_18",
                    type="boolean",
                    label="Fill in if under age 18. See instructions Spouse",
                )
                if taxpayer_under_18 and spouse_under_18:
                    return outcome(
                        "not_applicable",
                        reason="Both taxpayer and spouse are under age 18 and not subject to the health care mandate.",
                        evidence=[
                            instruction(
                                "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                                "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                            )
                        ],
                    )
                else:
                    return outcome(
                        "required",
                        reason="Part-year residents age 18 and over who resided in Massachusetts for three or more full months must file Schedule HC.",
                        evidence=[
                            instruction(
                                "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                                "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                            ),
                            instruction(
                                "ma.source_documents.2025_schedule_hc_instructions.section_0003",
                                "Note: Part-year residents are not required to file\nSchedule HC if they were residents of Massachu-\nsetts for less than three full months.",
                            ),
                        ],
                    )
            else:
                if taxpayer_under_18:
                    return outcome(
                        "not_applicable",
                        reason="Taxpayer is under age 18 and not subject to the health care mandate.",
                        evidence=[
                            instruction(
                                "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                                "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                            )
                        ],
                    )
                else:
                    return outcome(
                        "required",
                        reason="Part-year residents age 18 and over who resided in Massachusetts for three or more full months must file Schedule HC.",
                        evidence=[
                            instruction(
                                "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                                "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                            ),
                            instruction(
                                "ma.source_documents.2025_schedule_hc_instructions.section_0003",
                                "Note: Part-year residents are not required to file\nSchedule HC if they were residents of Massachu-\nsetts for less than three full months.",
                            ),
                        ],
                    )
        else:
            return outcome(
                "not_applicable",
                reason="Nonresidents and taxpayers without part-year Massachusetts residency status are not subject to the Massachusetts health care mandate.",
                evidence=[
                    instruction(
                        "ma.source_documents.2025_schedule_hc_instructions.section_0002",
                        "The Massachusetts health care reform law re-\nquires most residents 18 and over with access to\naffordable health insurance to obtain it.",
                    )
                ],
            )
