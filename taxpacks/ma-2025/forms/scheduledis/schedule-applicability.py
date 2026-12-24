@decision_rule(target="ma.scheduledis", kind="schedule")
def schedule_d_is_filing_requirement(context):
    has_installment_sales = fact(
        context,
        "taxpayer.has_installment_sales_1996_to_2002",
        type="boolean",
        label="Are you reporting capital gains on installment sales that occurred between January 1, 1996 through December 31, 2002?",
    )
    if has_installment_sales:
        return outcome(
            "required",
            reason="Schedule D-IS is required because you are reporting capital gains on installment sales that occurred between January 1, 1996 through December 31, 2002.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_d_is_instructions.section_0002",
                    "However, if you are reporting capital gains on installment sales that occurred between January 1, 1996 through December 31, 2002, you must file Schedule D-IS, Installment Sales, not Schedule D.",
                ),
            ],
        )

    has_start_up_stock_sale = fact(
        context,
        "taxpayer.has_start_up_corporation_stock_sale",
        type="boolean",
        label="Are you reporting a sale of stock in a certain Massachusetts-based start-up corporation?",
    )
    if has_start_up_stock_sale:
        return outcome(
            "required",
            reason="Schedule D-IS is required because you are reporting a sale of stock in a Massachusetts-based start-up corporation.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
                    "If you are reporting a sale of stock in a certain Massachusetts-based start-up corporation(s), do not file Schedule D. Instead, you must report that gain(s) on Schedule D-IS, Installment Sales or qualified small business stock gains.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule D-IS is not applicable because you are neither reporting capital gains on installment sales that occurred between January 1, 1996 through December 31, 2002, nor reporting a sale of stock in a Massachusetts-based start-up corporation.",
        evidence=[
            instruction(
                "ma.source_documents.2025_schedule_d_is_instructions.section_0002",
                "However, if you are reporting capital gains on installment sales that occurred between January 1, 1996 through December 31, 2002, you must file Schedule D-IS, Installment Sales, not Schedule D.",
            ),
            instruction(
                "ma.source_documents.2025_schedule_d_is_instructions.section_0003",
                "If you are reporting a sale of stock in a certain Massachusetts-based start-up corporation(s), do not file Schedule D. Instead, you must report that gain(s) on Schedule D-IS, Installment Sales or qualified small business stock gains.",
            ),
        ],
    )
