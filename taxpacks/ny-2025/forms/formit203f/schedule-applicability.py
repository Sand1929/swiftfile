@decision_rule(target="ny.formit203f", kind="schedule")
def form_it203f_requirement(context):
    received_past_employment_income = fact(
        context,
        "received_past_employment_income",
        type="boolean",
        label="Did you as a nonresident receive income related to a profession or occupation previously carried on both within and outside New York State (for example, termination agreement or covenant not to compete)?",
    )

    if received_past_employment_income:
        was_employee_of_past_employment_payor = fact(
            context,
            "was_employee_of_past_employment_payor",
            type="boolean",
            label="Were you an employee of the payor of the past employment income?",
        )
        if was_employee_of_past_employment_payor:
            return outcome(
                "required",
                reason="You must file Form IT-203-F because you received income related to past employment carried on both within and outside New York State as an employee of the payor.",
                evidence=[
                    instruction(
                        "ny.source_documents.it203fi_2025.section_0002",
                        "You must file Form IT-203-F, Multi-Year Allocation Form, if you:\n• as a nonresident received certain income related to a\nprofession or occupation previously carried on both within\nNew York State and outside New York State (for example,\ntermination agreement or covenant not to compete).",
                    )
                ],
            )

    has_stock_compensation_to_allocate = fact(
        context,
        "has_stock_compensation_to_allocate",
        type="boolean",
        label="Do you have compensation from stock options, restricted stock, or stock appreciation rights as a nonresident or part-year resident that you must allocate to New York State?",
    )

    if has_stock_compensation_to_allocate:
        stock_services_both_in_and_out_of_ny = fact(
            context,
            "stock_services_both_in_and_out_of_ny",
            type="boolean",
            label="Did you perform services both in and out of New York State for the grantor during the grant-to-vest period of such options, stock, or rights?",
        )
        if stock_services_both_in_and_out_of_ny:
            stock_allocation_period_differs_from_regular = fact(
                context,
                "stock_allocation_period_differs_from_regular",
                type="boolean",
                label="Is your allocation period for the stock compensation different than the period that applies to your regular, non-stock-based remuneration from the grantor during the tax year?",
            )
            if stock_allocation_period_differs_from_regular:
                stock_compensation_excluded_from_it203f = fact(
                    context,
                    "stock_compensation_excluded_from_it203f",
                    type="boolean",
                    label="Is the stock compensation excluded from Form IT-203-F (such as nonstatutory options with readily ascertainable FMV at grant, statutory options sold at less than option price, or restricted stock with an IRC Section 83(b) election)?",
                )
                if not stock_compensation_excluded_from_it203f:
                    return outcome(
                        "required",
                        reason="You must file Form IT-203-F because you have stock-based compensation to allocate to New York, performed services both in and out of New York State during the grant-to-vest period, and have an allocation period different from your regular remuneration.",
                        evidence=[
                            instruction(
                                "ny.source_documents.it203fi_2025.section_0002",
                                "• have compensation from stock options, restricted stock,\nor stock appreciation rights as a nonresident (including a\npart-year resident if compensation is recognized during your\nnonresident period) that you must allocate to New York, and\nyou:\n– performed services both in and out of New York State for\n\nthe grantor during the grant to vest period of such options,\nstock, or rights; and\n– have an allocation period that is different than the period\n\nof time that applies to the regular, non-stock-based\nremuneration from the grantor during the tax year.",
                            )
                        ],
                    )
                else:
                    return outcome(
                        "not_applicable",
                        reason="Form IT-203-F is not applicable because your stock compensation is excluded from Form IT-203-F and must be allocated using Form IT-203-B or has no recognized compensation.",
                        evidence=[
                            instruction(
                                "ny.source_documents.it203fi_2025.section_0005",
                                "Do not use Form IT-203-F. Allocate compensation using Form IT-203-B.",
                            )
                        ],
                    )

    if received_past_employment_income:
        return outcome(
            "not_applicable",
            reason="Form IT-203-F is not applicable because you were not an employee of the payor for the past employment income.",
            evidence=[
                instruction(
                    "ny.source_documents.it203fi_2025.section_0002",
                    "Do\nnot use this form if you received income from a termination\nagreement or covenant not to compete, and you were not\nan employee of the payor.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-203-F is not applicable because you do not have past employment income or qualifying stock compensation requiring a multi-year allocation to New York State.",
        evidence=[
            instruction(
                "ny.source_documents.it203fi_2025.section_0002",
                "You must file Form IT-203-F, Multi-Year Allocation Form, if you:",
            )
        ],
    )
