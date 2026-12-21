@decision_rule(target="federal.form8949", kind="schedule")
def form_8949_requirement(context):
    had_sales = fact(context, "had_capital_asset_sales_or_exchanges", type="boolean", label="In 2025, did you sell, exchange, or otherwise dispose of any capital assets (including stocks, bonds, digital assets, or real estate) reportable on Form 8949 (excluding main-home sales with all gain excluded and no Form 1099-S, dispositions reported on Forms 4684/4797/6252/6781/8824, and nondeductible personal-use losses)?")
    bad_debt = fact(context, "had_worthless_nonbusiness_bad_debt", type="boolean", label="In 2025, did you have a nonbusiness bad debt that became worthless?")
    worthless_security = fact(context, "had_worthless_security", type="boolean", label="In 2025, did you have a security that became worthless?")
    qof_deferral = election(context, "elect_defer_capital_gain_in_qof", label="Are you electing to defer capital gain by investing in a qualified opportunity fund (QOF) for 2025?")
    qof_disposition = choice(context, "disposed_investment_in_qualified_opportunity_fund", label="Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?", options={"no": "No", "yes": "Yes"})
    qof_inclusion = fact(context, "had_qof_inclusion_event_or_involuntary_conversion_or_installment_opt_out", type="boolean", label="Did you have a QOF deferral inclusion event, a gain from a non-casualty involuntary conversion of a non-business capital asset, or elect out of the installment method?")

    special_items = instruction("federal.source_documents.i8949.section_0006", "Individuals. Individuals use Form 8949 to report the following.")
    bad_debt_cite = instruction("federal.source_documents.i8949.section_0006", "Nonbusiness bad debts.")
    worthless_cite = instruction("federal.source_documents.i8949.section_0006", "Worthlessness of a security.")
    qof_defer_cite = instruction("federal.source_documents.i8949.section_0006", "The election to defer capital gain invested in a qualified")
    qof_dispose_cite = instruction("federal.source_documents.i8949.section_0006", "The disposition of interests in QOFs.")

    special_event = bad_debt or worthless_security or qof_deferral or qof_disposition == "yes" or qof_inclusion

    if special_event:
        return outcome("required", reason="Nonbusiness bad debts, worthless securities, QOF deferral/inclusion/disposition events, non-casualty involuntary conversion gains, and installment-method opt-outs must be reported on Form 8949.", evidence=[special_items, bad_debt_cite, worthless_cite, qof_defer_cite, qof_dispose_cite])

    purpose = instruction("federal.source_documents.i8949.section_0005", "Use Form 8949 to report sales and exchanges of capital assets.")

    if not had_sales:
        return outcome("not_applicable", reason="No reportable sales or exchanges of capital assets and no special Form 8949 items to report.", evidence=[purpose, special_items, bad_debt_cite, worthless_cite, qof_defer_cite, qof_dispose_cite])

    only_excluded = fact(
        context,
        "capital_sales_only_excluded_home_personal_loss_or_other_forms",
        type="boolean",
        label="Were ALL of your 2025 capital asset dispositions excluded from Form 8949 (main-home sale with all gain excluded and no Form 1099-S, dispositions reported on Forms 4684/4797/6252/6781/8824, or nondeductible personal-use losses)?",
    )
    if only_excluded:
        return outcome("not_applicable", reason="All capital asset dispositions are excluded from Form 8949 (excluded home sale, nondeductible personal-use loss, or reported on another form).", evidence=[purpose])

    non_basis_reported = fact(context, "had_transactions_without_basis_reported", type="boolean", label="Did any sale or exchange lack a Form 1099-B or Form 1099-DA (or substitute statement) showing that basis was reported to the IRS (boxes B, C, E, F, H, I, K, or L)?")
    if non_basis_reported:
        return outcome("required", reason="Some transactions were not reported on a Form 1099-B or 1099-DA showing basis reported to the IRS, so they must be listed on Form 8949.", evidence=[purpose, instruction("federal.source_documents.i8949.section_0005", "If all Forms 1099-B or Forms 1099-DA (or all substitute"), instruction("federal.source_documents.i8949.section_0005", "statements) you received show basis was reported to the IRS")])

    collectibles = fact(context, "basis_reported_collectibles_sale", type="boolean", label="Was any basis-reported (Box A/D/G/J) transaction a sale of collectibles?")
    ordinary_box = fact(context, "basis_reported_ordinary_box_checked", type="boolean", label="Was any basis-reported transaction shown on a Form 1099-B with the Ordinary box in box 2 checked, or on a Form 1099-DA with the Ordinary box in box 6 checked?")
    form_adjustments = fact(context, "basis_reported_form_shows_adjustments", type="boolean", label="Was any basis-reported transaction shown with adjustments in box 1f or 1g of Form 1099-B, or box 1h or 1i of Form 1099-DA?")
    other_adjustment = fact(context, "basis_reported_other_adjustment_needed", type="boolean", label="Do you need to make any adjustment to the basis, type of gain or loss, or gain or loss reported on any Form 1099-B or Form 1099-DA?")

    exception_header = instruction("federal.source_documents.i8949.section_0028", "Exception 1. Form 8949 isn't required for certain")
    collectibles_cite = instruction("federal.source_documents.i8949.section_0028", "sales of collectibles) for which:")
    ordinary_b_cite = instruction("federal.source_documents.i8949.section_0028", "The Ordinary box in box 2 on Form 1099-B isn’t checked;")
    ordinary_da_cite = instruction("federal.source_documents.i8949.section_0028", "The Ordinary box in box 6 on Form 1099-DA isn’t checked;")
    adj_b_cite = instruction("federal.source_documents.i8949.section_0028", "adjustments in box 1f or 1g;")
    adj_da_cite = instruction("federal.source_documents.i8949.section_0028", "adjustments in box 1h or 1i;")
    other_adj_cite = instruction("federal.source_documents.i8949.section_0028", "of gain (or loss) reported on Form 1099-B or Form 1099-DA (or")

    if collectibles or ordinary_box or form_adjustments or other_adjustment:
        return outcome("required", reason="Exception 1 does not apply because a basis-reported transaction involves collectibles, a checked Ordinary box, reported adjustments, or another needed adjustment.", evidence=[exception_header, collectibles_cite, ordinary_b_cite, ordinary_da_cite, adj_b_cite, adj_da_cite, other_adj_cite])

    return outcome("optional", reason="All transactions are basis-reported with no collectibles, Ordinary box, reported adjustments, or other needed adjustments, so Exception 1 lets you report them directly on Schedule D.", evidence=[exception_header, collectibles_cite, ordinary_b_cite, ordinary_da_cite, adj_b_cite, adj_da_cite, other_adj_cite, instruction("federal.source_documents.i8949.section_0028", "If you choose to report these transactions directly on"), instruction("federal.source_documents.i8949.section_0028", "Schedule D, you don't need to include them on Form 8949 and")])
