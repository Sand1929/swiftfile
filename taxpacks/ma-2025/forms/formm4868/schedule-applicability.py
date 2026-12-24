@decision_rule(target="ma.formm4868", kind="schedule")
def formm4868_payment_voucher(context):
    wants_extension = election(
        context,
        "request_extension",
        label="Do you want to request an extension of time to file your 2025 Massachusetts return?",
    )
    if not wants_extension:
        return outcome(
            "not_applicable",
            reason="No extension of time to file is being requested, so the Form M-4868 payment voucher is not used.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_4868.section_0001",
                    "An extension of time to file an individual tax return does not extend the",
                )
            ],
        )

    form_type = choice(
        context,
        "form_planned_to_file",
        label="Type of form you plan to file",
        options={
            "form_1": "Form 1",
            "form_1_nr_py": "Form 1-NR/PY",
        },
    )
    nrw_withholding = semantic_value(
        context, "total_tax_withheld_nrw", type="money", blank="zero"
    )
    prior_overpayment_raw = fact(
        context,
        "prior_year_overpayment_applied",
        type="money",
        label="2024 overpayment applied to 2025 estimated tax",
    )
    prior_overpayment = (
        prior_overpayment_raw if prior_overpayment_raw is not None else dollars(0)
    )
    est_payments_raw = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="2025 Massachusetts estimated tax payments",
    )
    est_payments = est_payments_raw if est_payments_raw is not None else dollars(0)

    if form_type == "form_1":
        total_tax = semantic_value(
            context, "return.total_tax", type="money", blank="zero"
        )
        use_tax = semantic_value(context, "return.use_tax", type="money", blank="zero")
        line_1 = total_tax + use_tax
        withholding = semantic_value(
            context, "return.withholding.total", type="money", blank="zero"
        )
        excess_pfml = semantic_value(
            context,
            "return.excess_paid_family_leave_withholding",
            type="money",
            blank="zero",
        )
        line_2 = withholding + excess_pfml + nrw_withholding
        tax_after_credits = semantic_value(
            context, "return.income_tax_after_credits", type="money", blank="zero"
        )
        refundable = semantic_value(
            context, "return.total_refundable_credits", type="money", blank="zero"
        )
        line_5 = (total_tax - tax_after_credits) + refundable
        line_6 = line_2 + prior_overpayment + est_payments + line_5
        due = max(line_1 - line_6, dollars(0))
    elif form_type == "form_1_nr_py":
        total_tax = semantic_value(context, "total_tax", type="money", blank="zero")
        use_tax = semantic_value(context, "use_tax_due", type="money", blank="zero")
        line_1 = total_tax + use_tax
        withholding = semantic_value(
            context,
            "total_massachusetts_income_tax_withheld",
            type="money",
            blank="zero",
        )
        excess_pfml = semantic_value(
            context,
            "excess_paid_family_leave_withholding",
            type="money",
            blank="zero",
        )
        line_2 = withholding + excess_pfml + nrw_withholding
        tax_after_credits = semantic_value(
            context, "income_tax_after_credits", type="money", blank="zero"
        )
        refundable = semantic_value(
            context, "total_refundable_credits", type="money", blank="zero"
        )
        line_5 = (total_tax - tax_after_credits) + refundable
        line_6 = line_2 + prior_overpayment + est_payments + line_5
        due = max(line_1 - line_6, dollars(0))
    else:
        due = dollars(0)

    worksheet = instruction(
        "ma.source_documents.2025_form_m_4868.section_0002",
        "Use this worksheet to calculate the tax due that must be paid by or before",
    )
    if due <= dollars(0):
        return outcome(
            "not_applicable",
            reason="The worksheet shows no amount due on line 7, so no extension payment voucher is needed.",
            evidence=[worksheet],
        )

    electronic = instruction(
        "ma.source_documents.2025_form_m_4868.section_0002",
        "making an extension payment of $5,000",
    )
    if due >= dollars(5000):
        return outcome(
            "not_applicable",
            reason="An extension payment of $5,000 or more must be made electronically, so the paper voucher is not used.",
            evidence=[worksheet, electronic],
        )

    pay_online = election(
        context,
        "pay_extension_online",
        label="Will you pay your extension payment online with MassTaxConnect?",
    )
    if pay_online:
        return outcome(
            "not_applicable",
            reason="The extension payment will be made online with MassTaxConnect instead of using the voucher.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_m_4868.section_0002",
                    "Pay online with MassTaxConnect at",
                )
            ],
        )

    return outcome(
        "required",
        reason="An extension payment under $5,000 is due and will be mailed, so the Form M-4868 voucher must accompany the payment.",
        evidence=[
            worksheet,
            instruction(
                "ma.source_documents.2025_form_m_4868.section_0002",
                "or use the Form M-4868 voucher",
            ),
            electronic,
        ],
    )
