@decision_rule(target="ca.form3804cr", kind="schedule")
def form3804cr_pte_elective_tax_credit(context):
    form568_total_tax_and_fee = semantic_value(
        context,
        "total_tax_and_fee",
        type="money",
    )
    form568_annual_llc_tax = semantic_value(
        context,
        "annual_llc_tax",
        type="money",
    )

    if form568_total_tax_and_fee is not None or form568_annual_llc_tax is not None:
        pit_credit_scope = instruction(
            "ca.source_documents.2025_3804_cr_instructions.section_0001",
            "The law allows a credit against the personal income tax to a taxpayer,",
        )
        attach_to_pit_return = instruction(
            "ca.source_documents.2025_3804_cr_instructions.section_0002",
            "Attach the completed form FTB 3804-CR to the back of Form 540,",
        )
        partnership_ineligible = instruction(
            "ca.source_documents.2025_3804_cr_instructions.section_0009",
            "A partnership cannot claim the PTE tax credit.",
        )
        return outcome(
            "not_applicable",
            reason="Partnerships and LLCs filing Form 568 cannot claim the PTE elective tax credit on Form 568; eligible owners claim the credit on Form 540, Form 540NR, or Form 541.",
            evidence=[pit_credit_scope, attach_to_pit_return, partnership_ineligible],
        )

    has_current_credit = fact(
        context,
        "received_current_year_pte_elective_tax_credit",
        type="boolean",
        label="Did at least one electing qualified PTE that made the election and paid the elective tax report a 2025 PTE elective tax credit to you?",
    )

    purpose = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0002",
        "Use form FTB 3804-CR to claim the amount of the credit that",
    )
    part_one = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0009",
        "Enter the name of the electing qualified PTE that paid the PTE",
    )
    limitation = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0006",
        "The taxpayer is not allowed to claim the credit if the electing qualified",
    )

    # A missing summary answer is not a negative answer. Read the individual
    # rows only when the summary was omitted, and preserve explicit exclusions.
    if has_current_credit is None:
        amount_1 = fact(context, "pte_elective_tax_credit_a", type="money", label='(c) PTE elective tax credit(s)')
        amount_2 = fact(context, "pte_elective_tax_credit_b", type="money", label='(c) PTE elective tax credit(s)')
        amount_3 = fact(context, "pte_elective_tax_credit_c", type="money", label='(c) PTE elective tax credit(s)')
        amount_4 = fact(context, "pte_elective_tax_credit_d", type="money", label='(c) PTE elective tax credit(s)')
        amount_5 = fact(context, "pte_elective_tax_credit_e", type="money", label='(c) PTE elective tax credit(s)')
        amount_6 = fact(context, "pte_elective_tax_credit_f", type="money", label='(c) PTE elective tax credit(s)')
        amount_7 = fact(context, "pte_elective_tax_credit_g", type="money", label='(c) PTE elective tax credit(s)')
        amount_8 = fact(context, "pte_elective_tax_credit_h", type="money", label='(c) PTE elective tax credit(s)')
        amount_9 = fact(context, "pte_elective_tax_credit_i", type="money", label='(c) PTE elective tax credit(s)')
        amount_10 = fact(context, "pte_elective_tax_credit_j", type="money", label='(c) PTE elective tax credit(s)')
        has_current_credit = (
            (amount_1 is not None and amount_1 > dollars(0))
            or (amount_2 is not None and amount_2 > dollars(0))
            or (amount_3 is not None and amount_3 > dollars(0))
            or (amount_4 is not None and amount_4 > dollars(0))
            or (amount_5 is not None and amount_5 > dollars(0))
            or (amount_6 is not None and amount_6 > dollars(0))
            or (amount_7 is not None and amount_7 > dollars(0))
            or (amount_8 is not None and amount_8 > dollars(0))
            or (amount_9 is not None and amount_9 > dollars(0))
            or (amount_10 is not None and amount_10 > dollars(0))
        )
    if has_current_credit:
        return outcome(
            "required",
            reason="At least one electing qualified PTE that made the election and paid the elective tax reported a current-year credit to you. List only those PTEs in Part I, column (c).",
            evidence=[purpose, part_one, limitation],
        )

    carryover = fact(
        context,
        "credit_carryover_prior_year",
        type="money",
        label="Credit carryover from prior year",
    )
    carryover_line = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0010",
        "Enter the carryover amount from the PTE elective tax credit from the",
    )
    carryover_rule = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0007",
        "If you have a carryover, retain all records that document this credit and",
    )

    if carryover is not None and carryover > dollars(0):
        return outcome(
            "required",
            reason="You have a PTE elective tax credit carryover from a prior year to report on Part II.",
            evidence=[carryover_line, carryover_rule],
        )

    return outcome(
        "not_applicable",
        reason="No electing qualified PTE that made the election and paid the tax reported a current-year credit to you, and you have no prior-year carryover.",
        evidence=[limitation, carryover_line],
    )
