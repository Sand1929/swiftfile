@decision_rule(target="ma.scheduled", kind="schedule")
def schedule_d_requirement(context):
    has_installment_sales_1996_to_2002 = fact(
        context,
        "taxpayer.has_installment_sales_1996_to_2002",
        type="boolean",
        label="Are you reporting capital gains on installment sales that occurred during January 1, 1996 through December 31, 2002?",
    )
    if has_installment_sales_1996_to_2002:
        return outcome(
            "not_applicable",
            reason="Schedule D is not applicable because capital gains on installment sales occurring from January 1, 1996 through December 31, 2002 must be reported on Schedule D-IS instead.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0010",
                    "If you are reporting capital\ngains on installment sales that occurred during\nJanuary 1, 1996 through December 31, 2002, do\nnot file Schedule D. Instead, you must file Sched­\nule D-IS, Installment Sales.",
                )
            ],
        )

    has_start_up_corporation_stock_sale = fact(
        context,
        "taxpayer.has_start_up_corporation_stock_sale",
        type="boolean",
        label="Are you reporting a sale of stock in a certain Massachusetts-based start-up corporation eligible for the reduced 3% capital gains tax rate?",
    )
    if has_start_up_corporation_stock_sale:
        return outcome(
            "not_applicable",
            reason="Schedule D is not applicable because gains from the sale of stock in a qualifying Massachusetts-based start-up corporation must be reported on Schedule D-IS instead.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0011",
                    "Note: If you are reporting a sale of stock in a cer­\ntain Massachusetts-based start-up corporation(s),\ndo not file Schedule D. Instead, you must report\nthat gain(s) on Schedule D-IS, Installment Sales\nor qualified small business stock gains.",
                )
            ],
        )

    is_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_resident:
        filing_schedule_d_is = fact(
            context,
            "return.is_filing_schedule_d_is",
            type="boolean",
            label="If filing Schedule D-IS, Installment Sales, fill in oval and enclose Schedule D-IS",
        )
    else:
        filing_schedule_d_is = fact(
            context,
            "return.is_filing_schedule_d_is",
            type="boolean",
            label="If filing Schedule D-IS, Installment Sales, fill in oval and enclose Schedule D-IS",
        )

    if filing_schedule_d_is:
        return outcome(
            "not_applicable",
            reason="Schedule D is not applicable because capital gains are reported on Schedule D-IS instead.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0010",
                    "If you are reporting capital\ngains on installment sales that occurred during\nJanuary 1, 1996 through December 31, 2002, do\nnot file Schedule D. Instead, you must file Sched­\nule D-IS, Installment Sales.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0011",
                    "Note: If you are reporting a sale of stock in a cer­\ntain Massachusetts-based start-up corporation(s),\ndo not file Schedule D. Instead, you must report\nthat gain(s) on Schedule D-IS, Installment Sales\nor qualified small business stock gains.",
                ),
            ],
        )

    has_capital_gains_losses = fact(
        context,
        "taxpayer.has_long_term_capital_gains_or_losses",
        type="boolean",
        label="Did you have long-term gains or losses from the sale or exchange of capital assets or from similar transactions which are granted capital gain or loss treatment on your U.S. return, or if you had capital gain distributions?",
    )
    if has_capital_gains_losses:
        return outcome(
            "required",
            reason="Schedule D is required because you had long-term capital gains, losses, or capital gain distributions.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0007",
                    "You must complete Massachusetts Schedule D if\nyou had long-term gains or losses from the sale or\nexchange of capital assets or from similar transac­\ntions which are granted capital gain or loss treat­\nment on your U.S. return, or if you had capital gain\ndistributions.",
                )
            ],
        )

    prior_year_carryover_losses = fact(
        context,
        "ma_prior_year_carryover_losses_amount",
        type="money",
        label="Massachusetts carryover losses from prior years (from 2024 Schedule D, line 23)",
    )
    if prior_year_carryover_losses is not None and prior_year_carryover_losses != dollars(0):
        return outcome(
            "required",
            reason="Schedule D is required because you have Massachusetts prior-year long-term carryover losses from 2024 Schedule D, line 23.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0011",
                    "If you have a carryover loss from a prior year,\nenter in line 8 the total amount of Massachusetts\ncarryover losses from your 2024 Massachusetts\nSchedule D, line 23.",
                )
            ],
        )

    form_4797_gains_losses = fact(
        context,
        "ma_long_term_capital_gains_losses_form_4797",
        type="money",
        label="Massachusetts long-term capital gains and losses from U.S. Form 4797, Part II (not included in lines 1 through 6), including IRC § 1244 losses reported as ordinary losses on your U.S. return",
    )
    if form_4797_gains_losses is not None and form_4797_gains_losses != dollars(0):
        return outcome(
            "required",
            reason="Schedule D is required because you have Massachusetts long-term capital gains or losses from U.S. Form 4797, Part II (including IRC § 1244 losses reported as ordinary losses on your U.S. return).",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0011",
                    "Enter amounts from U.S. Form 4797, Part II\ntreated as capital gains or losses for Massachu­\nsetts purposes (not included in lines 1 through\n6). These include ordinary gains from the sale of\n1231 property, recapture amounts under §§ 1245,\n1250 and 1255, § 1244 losses and the loss on the\nsale, exchange or involuntary conversion of prop­\nerty used in a trade or business not held for one\nyear or less.",
                ),
                instruction(
                    "ma.source_documents.2025_form_1_instructions.section_0008",
                    "IRC § 1244 losses reported as ordinary losses\non your U.S. return must be reported on Massa­\nchusetts Schedule D;",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule D is not applicable because you did not have long-term capital gains or losses, capital gain distributions, prior-year Massachusetts carryover losses, or Massachusetts long-term capital gains or losses from U.S. Form 4797, Part II.",
        evidence=[
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0007",
                "You must complete Massachusetts Schedule D if\nyou had long-term gains or losses from the sale or\nexchange of capital assets or from similar transac­\ntions which are granted capital gain or loss treat­\nment on your U.S. return, or if you had capital gain\ndistributions.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "If you have a carryover loss from a prior year,\nenter in line 8 the total amount of Massachusetts\ncarryover losses from your 2024 Massachusetts\nSchedule D, line 23.",
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0011",
                "Enter amounts from U.S. Form 4797, Part II\ntreated as capital gains or losses for Massachu­\nsetts purposes (not included in lines 1 through\n6). These include ordinary gains from the sale of\n1231 property, recapture amounts under §§ 1245,\n1250 and 1255, § 1244 losses and the loss on the\nsale, exchange or involuntary conversion of prop­\nerty used in a trade or business not held for one\nyear or less.",
            ),
        ],
    )
