@decision_rule(target="ma.formm2210", kind="schedule")
def formm2210_underpayment_penalty_applicability(context):
    threshold = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "Your 2025 tax due after credits and withholding is $400 or less.",
    )
    skip_note = instruction(
        "ma.source_documents.2025_form_m_2210.section_0002",
        "Note: If you qualify for the first exception (your 2025 tax due after credits\nand withholding is $400 or less) you do not need to complete Form M-2210.",
    )
    who_uses = instruction(
        "ma.source_documents.2025_form_m_2210.section_0001",
        "you should use Form M-2210 to determine if your esti-\nmated and/or withholding tax payments were sufficient.",
    )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if is_full_year_resident:
        # Form 1: line 32 minus line 38 minus line 48 minus line 50 (NRW withholding).
        tax_after_credits = semantic_value(
            context, "return.income_tax_after_credits", type="money", blank="zero"
        )
        withholding = semantic_value(
            context, "return.withholding.total", type="money", blank="zero"
        )
        refundable_credits = semantic_value(
            context, "return.total_refundable_credits", type="money", blank="zero"
        )
    else:
        # Form 1-NR/PY: line 36 minus line 42 minus line 52 minus line 54 (NRW withholding).
        tax_after_credits = semantic_value(
            context, "income_tax_after_credits", type="money", blank="zero"
        )
        withholding = semantic_value(
            context, "total_massachusetts_income_tax_withheld", type="money", blank="zero"
        )
        refundable_credits = semantic_value(
            context, "total_refundable_credits", type="money", blank="zero"
        )

    nrw_withholding = semantic_value(
        context, "total_tax_withheld_nrw", type="money", blank="zero"
    )

    tax_due_after_credits_and_withholding = (
        tax_after_credits - withholding - refundable_credits - nrw_withholding
    )

    if tax_due_after_credits_and_withholding <= dollars(400):
        return outcome(
            "not_applicable",
            reason="2025 tax due after credits and withholding is $400 or less, so no underpayment penalty applies and Form M-2210 is not needed.",
            evidence=[threshold, skip_note],
        )

    return outcome(
        "required",
        reason="2025 tax due after credits and withholding exceeds $400; Form M-2210 must be used to determine whether estimated and withholding payments were sufficient or an exception applies.",
        evidence=[threshold, who_uses],
    )
