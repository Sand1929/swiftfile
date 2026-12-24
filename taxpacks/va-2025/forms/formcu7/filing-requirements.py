@decision_rule(target="va.formcu7", kind="filing")
def formcu7_filing_requirement(context):
    reported_on_income_tax_return = fact(
        context,
        "consumer_use_tax_reported_on_income_tax_return",
        type="boolean",
        label="Are you reporting your Consumer's Use Tax on your Form 760, 760PY, or 763 income tax return?",
    )
    worksheet_note = instruction(
        "va.source_documents.2025_form_cu_7.section_0001",
        "Keep this with your other important tax records.",
    )
    if reported_on_income_tax_return:
        return outcome(
            "not_required",
            reason="Consumer's Use Tax is being reported on the income tax return (Form 760, 760PY, or 763), so a separate Form CU-7 is not filed.",
            evidence=[worksheet_note],
        )

    total_due_dollars = semantic_value(context, "total_due", type="whole_number", blank="zero")
    total_due_cents = semantic_value(context, "total_due.cents", type="whole_number", blank="zero")
    combined_total_due = dollars(total_due_dollars) + cents(total_due_cents)

    tax_basis = instruction(
        "va.source_documents.2025_form_cu_7.section_0001",
        "The tax is computed on what you paid for the item (“cost price”).",
    )
    if combined_total_due <= dollars(0):
        return outcome(
            "not_required",
            reason="No Consumer's Use Tax, penalty, or interest is due on Form CU-7, Line 6.",
            evidence=[tax_basis, worksheet_note],
        )

    return outcome(
        "must_file",
        reason="Consumer's Use Tax is due on untaxed purchases and is not being reported on an income tax return, so Form CU-7 must be filed.",
        evidence=[tax_basis],
    )
