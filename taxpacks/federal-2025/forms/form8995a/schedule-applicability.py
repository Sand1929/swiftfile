@decision_rule(target="federal.form8995a", kind="schedule")
def form_8995a_qbi_deduction_requirement(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )

    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    deductions = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money", blank="zero")
    schedule1a_deduction = semantic_value(context, "federal.schedule1a.line_38", type="money", blank="zero")
    taxable_income_before_qbi = agi - deductions - schedule1a_deduction

    ti_cite = instruction(
        "federal.source_documents.i8995a.section_0009",
        "taxable income figured before any QBI deduction, computed as",
    )
    threshold_cite = instruction(
        "federal.source_documents.i8995a.section_0005",
        "$394,600 married filing jointly, and $197,300 for all other returns",
    )
    items_cite = instruction(
        "federal.source_documents.i8995a.section_0005",
        "You have QBI, qualified REIT dividends, or qualified PTP income",
    )
    patron_cite = instruction(
        "federal.source_documents.i8995a.section_0005",
        "patron in a specified agricultural or horticultural",
    )
    otherwise_cite = instruction(
        "federal.source_documents.i8995a.section_0005",
        "Otherwise, use Form 8995, Qualified Business Income",
    )

    is_patron_a = fact(context, "is_patron.trade_a", type="boolean", label="1 (e) Check if patron")
    is_patron_b = fact(context, "is_patron.trade_business_b", type="boolean", label="1 (e) Check if patron")
    is_patron_c = fact(context, "is_patron.trade_business_c", type="boolean", label="1 (e) Check if patron")
    dpad_coop = (fact(context, "dpad_under_section_199a_g_allocated_from_coop", type="money", label="Domestic production activities deduction (DPAD) under section 199A(g) allocated from an agricultural or horticultural cooperative") or dollars(0))

    is_patron = is_patron_a or is_patron_b or is_patron_c or dpad_coop > dollars(0)
    if is_patron:
        return outcome(
            "required",
            reason="Patron in a specified agricultural or horticultural cooperative must use Form 8995-A.",
            evidence=[patron_cite],
        )

    if filing_status == "married_filing_jointly":
        threshold = dollars(394600)
    else:
        threshold = dollars(197300)

    if taxable_income_before_qbi <= threshold:
        return outcome(
            "not_applicable",
            reason="Taxable income before QBI deduction is at or below the threshold and taxpayer is not a cooperative patron; use Form 8995 instead.",
            evidence=[threshold_cite, ti_cite, otherwise_cite],
        )

    qbi_a = (fact(context, "qualified_business_income.trade_or_business_a", type="money",
                 label="Qualified business income from the trade, business, or aggregation. See instructions") or dollars(0))
    qbi_b = (fact(context, "qualified_business_income.trade_or_business_b", type="money",
                 label="Qualified business income from the trade, business, or aggregation. See instructions") or dollars(0))
    qbi_c = (fact(context, "qualified_business_income.trade_or_business_c", type="money",
                 label="Qualified business income from the trade, business, or aggregation. See instructions") or dollars(0))
    reit_ptp = (fact(context, "qualified_reit_dividends_and_ptp_income_or_loss", type="money",
                    label="Qualified REIT dividends and publicly traded partnership (PTP) income or (loss). See instructions") or dollars(0))
    reit_ptp_cf = (fact(context, "prior_year_qualified_reit_dividends_and_ptp_loss_carryforward", type="money",
                       label="Qualified REIT dividends and qualified PTP (loss) carryforward from the prior year") or dollars(0))

    qbi_loss_cf = (
        fact(
            context,
            "prior_year_qualified_business_net_loss_carryforward",
            type="money",
            label="Qualified business net (loss) carryforward from the prior year",
        )
        or dollars(0)
    )
    has_items = (
        qbi_a != dollars(0)
        or qbi_b != dollars(0)
        or qbi_c != dollars(0)
        or reit_ptp != dollars(0)
        or reit_ptp_cf != dollars(0)
        or qbi_loss_cf != dollars(0)
    )

    if has_items:
        return outcome(
            "required",
            reason="Taxpayer has QBI or REIT/PTP items and taxable income before the QBI deduction exceeds the threshold.",
            evidence=[items_cite, threshold_cite, ti_cite],
        )

    return outcome(
        "not_applicable",
        reason="No qualifying items above the threshold and not a cooperative patron; use Form 8995 instead if claiming the deduction.",
        evidence=[items_cite, threshold_cite, ti_cite, otherwise_cite],
    )
