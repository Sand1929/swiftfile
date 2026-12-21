@decision_rule(target="ca.form3537", kind="schedule")
def form3537_llc_extension_payment(context):
    use_only_if = instruction("ca.source_documents.2025_3537.section_0001", "Use form FTB 3537, Payment for Automatic Extension for LLCs, only if both of the following apply:")
    no_tax = instruction("ca.source_documents.2025_3537.section_0001", "If the LLC does not owe tax, there is nothing to file at this time. Do not complete or mail this form.")

    ncnr_tax_due = semantic_value(context, "schedule_t_total_tax_due", type="money")
    if ncnr_tax_due is None:
        return outcome(
            "not_applicable",
            reason="No LLC Form 568 Schedule T amount is present in this return, so there is no NCNR members' tax to pay with FTB 3537.",
            evidence=[use_only_if, instruction("ca.source_documents.2025_3537.section_0001", "NCNR members’ tax is owed for 2025."), no_tax],
        )
    if ncnr_tax_due <= dollars(0):
        return outcome(
            "not_applicable",
            reason="The LLC owes no NCNR members' tax, so there is nothing to file.",
            evidence=[no_tax],
        )

    corporate = fact(
        context,
        "llc_elects_corporate_treatment",
        type="boolean",
        label="Has the LLC elected to be taxed as a corporation?",
    )
    if corporate:
        return outcome(
            "not_applicable",
            reason="LLCs electing corporate treatment use form FTB 3539 instead.",
            evidence=[instruction("ca.source_documents.2025_3537.section_0001", "Note: LLCs electing to be taxed as corporations should use form FTB 3539, Payment for Automatic Extension for Corporations and Exempt Organizations.")],
        )

    cannot_file = fact(
        context,
        "llc_cannot_file_form568_by_original_due_date",
        type="boolean",
        label="Will the LLC be unable to file Form 568 by the original due date?",
    )
    if not cannot_file:
        return outcome(
            "not_applicable",
            reason="FTB 3537 is only used when the LLC cannot file Form 568 by the original due date.",
            evidence=[use_only_if, instruction("ca.source_documents.2025_3537.section_0001", "The LLC cannot file Form 568 by the original due date.")],
        )

    pay_by_check = election(
        context,
        "form3537_pay_by_check_or_money_order",
        label="Will the LLC pay the extension NCNR members' tax by check or money order (rather than electronically)?",
    )
    if not pay_by_check:
        return outcome(
            "not_applicable",
            reason="The extension payment is being made electronically, so FTB 3537 is not filed.",
            evidence=[instruction("ca.source_documents.2025_3537.section_0007", "If no payment is due or paid electronically, do not mail this form.")],
        )

    return outcome(
        "required",
        reason="The LLC owes NCNR members' tax, cannot file Form 568 by the original due date, and is paying by check or money order.",
        evidence=[
            use_only_if,
            instruction("ca.source_documents.2025_3537.section_0005", "If the LLC owes tax and did not make a payment electronically, complete form FTB 3537, and submit payment by the original due date of the return to avoid late payment penalties and interest."),
        ],
    )
