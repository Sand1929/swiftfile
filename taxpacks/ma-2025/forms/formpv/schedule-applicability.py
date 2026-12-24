@decision_rule(target="ma.formpv", kind="schedule")
def massachusetts_income_tax_payment_voucher(context):
    form1_due = semantic_value(context, "return.tax_due", type="money", blank="zero")
    nrpy_due = semantic_value(context, "tax_due", type="money", blank="zero")
    form1_refund = semantic_value(
        context,
        "return.refund_amount",
        type="money",
        blank="zero",
    )
    nrpy_refund = semantic_value(context, "refund_amount", type="money", blank="zero")
    form1_tax = semantic_value(
        context,
        "return.income_tax_after_credits_contributions_use_tax_and_hc_penalty",
        type="money",
    )
    form1_payments = semantic_value(
        context,
        "return.total_payments_and_refundable_credits",
        type="money",
    )
    nrpy_tax = semantic_value(
        context,
        "total_tax_after_credits_and_additions",
        type="money",
    )
    nrpy_payments = semantic_value(
        context,
        "total_payments_and_refundable_credits",
        type="money",
    )
    interest = dollars(0)
    penalty = dollars(0)
    if form1_tax is not None or form1_payments is not None:
        f1_int = fact(
            context,
            "return.interest_due",
            type="money",
            label="Interest",
        )
        f1_pen = fact(
            context,
            "return.penalty_due",
            type="money",
            label="Penalty",
        )
        if f1_int is not None:
            interest = interest + max(f1_int, dollars(0))
        if f1_pen is not None:
            penalty = penalty + max(f1_pen, dollars(0))
    if nrpy_tax is not None or nrpy_payments is not None:
        nr_int = fact(
            context,
            "interest_amount",
            type="money",
            label="Interest",
        )
        nr_pen = fact(
            context,
            "penalty_amount",
            type="money",
            label="Penalty",
        )
        if nr_int is not None:
            interest = interest + max(nr_int, dollars(0))
        if nr_pen is not None:
            penalty = penalty + max(nr_pen, dollars(0))
    base_due = (
        (form1_due + nrpy_due)
        + interest
        + penalty
        - (form1_refund + nrpy_refund)
    )
    if base_due > dollars(0):
        net_payment_due = base_due
    else:
        m2210_penalty = semantic_value(
            context,
            "underpayment_penalty_total",
            type="money",
            blank="zero",
        )
        net_payment_due = max(base_due + m2210_penalty, dollars(0))
    voucher_cite = instruction(
        "ma.source_documents.2025_form_pv.section_0001",
        "Massachusetts Income Tax Payment Voucher",
    )
    if net_payment_due > dollars(0):
        pays_online = election(
            context,
            "pay_tax_due_online",
            label="Will you pay your Massachusetts tax due online with MassTaxConnect instead of by check or money order?",
        )
        if pays_online:
            return outcome(
                "not_applicable",
                reason="Net payment due is paid online at MassTaxConnect, so no payment voucher is needed.",
                evidence=[
                    voucher_cite,
                    instruction(
                        "ma.source_documents.2025_form_pv.section_0001",
                        "Pay online at mass.gov/masstaxconnect.",
                    ),
                ],
            )
        return outcome(
            "required",
            reason="Net payment is due (including tax due, interest, penalties, and underpayment penalty, net of any refund) and will be paid by check or money order, which must be sent with Form PV.",
            evidence=[
                voucher_cite,
                instruction(
                    "ma.source_documents.2025_form_pv.section_0001",
                    "voucher with check or money",
                ),
            ],
        )
    return outcome(
        "not_applicable",
        reason="No net payment is due after accounting for tax due, interest, penalties, underpayment penalty, and refunds, so no payment voucher is needed.",
        evidence=[
            voucher_cite,
            instruction(
                "ma.source_documents.2025_form_pv.section_0001",
                "Amount enclosed",
            ),
        ],
    )
