@decision_rule(target="ca.form3885l", kind="schedule")
def form3885l_llc_depreciation_amortization(context):
    form568_cite = instruction("ca.source_documents.2025_3885l.section_0006", "Add line 3 and line 5. Enter the total on line 6 and on Form 568,")
    form568_line_cite = instruction("ca.source_documents.2025_3885l.section_0006", "Schedule B, line 17a.")
    schedule_k_cite = instruction("ca.source_documents.2025_3885l.section_0008", "Schedule K (568), line 12 and on form FTB 3885L, line 7")

    # Exclude individual Form 540 / 540NR returns (individuals use Form FTB 3885A, not 3885L)
    if (
        semantic_value(context, "ca_adjusted_gross_income", type="money") is not None
        or semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money") is not None
        or choice(context, "california_return_form_type", label="Which California individual income tax return are you filing?", options={"form_540": "Form 540", "form_540_2ez": "Form 540 2EZ", "form_540nr": "Form 540NR"}) in ("form_540", "form_540_2ez", "form_540nr")
    ):
        return outcome(
            "not_applicable",
            reason="Form FTB 3885L applies only to Form 568 LLC returns; individual Form 540/540NR filers use Form FTB 3885A.",
            evidence=[form568_cite, form568_line_cite],
        )

    is_disregarded = choice(
        context,
        "llc_is_disregarded_entity",
        label="Is this LLC a business entity disregarded for tax purposes?",
        options={"no": "No", "yes": "Yes"},
    )
    if is_disregarded == "yes":
        smllc_meets_threshold = fact(
            context,
            "smllc_meets_schedule_b_or_k_threshold",
            type="boolean",
            label="Does this disregarded SMLLC meet either $3,000,000 criterion requiring Schedule B and Schedule K under Form 568 General Information S (Schedule B line 1 or lines 3 through 11 of $3,000,000 or more, or Schedule K line 21a of $3,000,000 or more or -$3,000,000 or less)?",
        )
        if smllc_meets_threshold is None or not smllc_meets_threshold:
            return outcome(
                "not_applicable",
                reason="Disregarded SMLLC does not meet either $3,000,000 criterion requiring Schedule B and Schedule K, so it does not complete form FTB 3885L and instead reports its items on the single owner's return",
                evidence=[form568_cite, form568_line_cite, schedule_k_cite],
            )

    line1_cite = instruction("ca.source_documents.2025_3885l.section_0002", "Complete column (a) through column (i) for each asset or group of assets or")
    placed_assets_2025 = fact(context, "placed_assets_or_intangibles_in_service_2025", type="boolean", label="Did the LLC place any depreciable tangible assets or amortizable intangibles in service during the 2025 taxable year?")
    # A missing summary answer is not a negative answer. Read the individual
    # rows only when the summary was omitted, and preserve explicit exclusions.
    if placed_assets_2025 is None:
        amount_1 = record(context, "depreciation_deduction.asset_1", type="money", label='Depreciation for this year')
        amount_2 = fact(context, "amortization_amount.asset_1", type="money", label='Amortization for this year')
        amount_3 = record(context, "depreciation_deduction.asset_2", type="money", label='Depreciation for this year')
        amount_4 = fact(context, "amortization_amount.asset_2", type="money", label='Amortization for this year')
        amount_5 = record(context, "depreciation_deduction.asset_3", type="money", label='Depreciation for this year')
        amount_6 = fact(context, "amortization_amount.asset_3", type="money", label='Amortization for this year')
        amount_7 = record(context, "depreciation_deduction.asset_4", type="money", label='Depreciation for this year')
        amount_8 = fact(context, "amortization_amount.asset_4", type="money", label='Amortization for this year')
        amount_9 = record(context, "depreciation_deduction.asset_5", type="money", label='Depreciation for this year')
        amount_10 = fact(context, "amortization_amount.asset_5", type="money", label='Amortization for this year')
        amount_11 = record(context, "depreciation_deduction.asset_6", type="money", label='Depreciation for this year')
        amount_12 = fact(context, "amortization_amount.asset_6", type="money", label='Amortization for this year')
        amount_13 = record(context, "depreciation_deduction.asset_7", type="money", label='Depreciation for this year')
        amount_14 = fact(context, "amortization_amount.asset_7", type="money", label='Amortization for this year')
        amount_15 = record(context, "depreciation_deduction.asset_8", type="money", label='Depreciation for this year')
        amount_16 = fact(context, "amortization_amount.asset_8", type="money", label='Amortization for this year')
        amount_17 = record(context, "depreciation_deduction.asset_9", type="money", label='Depreciation for this year')
        amount_18 = fact(context, "amortization_amount.asset_9", type="money", label='Amortization for this year')
        placed_assets_2025 = (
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
            or (amount_11 is not None and amount_11 > dollars(0))
            or (amount_12 is not None and amount_12 > dollars(0))
            or (amount_13 is not None and amount_13 > dollars(0))
            or (amount_14 is not None and amount_14 > dollars(0))
            or (amount_15 is not None and amount_15 > dollars(0))
            or (amount_16 is not None and amount_16 > dollars(0))
            or (amount_17 is not None and amount_17 > dollars(0))
            or (amount_18 is not None and amount_18 > dollars(0))
        )
    if placed_assets_2025:
        return outcome("required", reason="Assets or intangibles were placed in service during the 2025 taxable year (line 1)", evidence=[line1_cite, form568_cite, form568_line_cite])

    line2_cite = instruction("ca.source_documents.2025_3885l.section_0003", "Enter total California depreciation for assets placed in service beginning")
    prior_dep = fact(context, "california_depreciation_prior_years", type="money", label="California depreciation for assets placed in service beginning before the 2025 taxable year")
    if prior_dep is None:
        prior_dep = dollars(0)
    if prior_dep > dollars(0):
        return outcome("required", reason="The LLC has California depreciation for assets placed in service before 2025 (line 2)", evidence=[line2_cite, form568_cite, form568_line_cite])

    line4_cite = instruction("ca.source_documents.2025_3885l.section_0004", "Enter total California amortization for intangibles placed in service beginning")
    prior_amort = fact(context, "california_amortization_prior_years", type="money", label="California amortization for intangibles placed in service beginning before the 2025 taxable year")
    if prior_amort is None:
        prior_amort = dollars(0)
    if prior_amort > dollars(0):
        return outcome("required", reason="The LLC has California amortization for intangibles placed in service before 2025 (line 4)", evidence=[line4_cite, form568_cite, form568_line_cite])

    line7_cite = instruction("ca.source_documents.2025_3885l.section_0007", "Enter the IRC Section 179 expense deduction amount from line 12 of the")
    elect = election(context, "section_179_election_2025", label="Elect to expense IRC Section 179 property placed in service in 2025?")
    if elect is None:
        elect = False
    if elect:
        return outcome("required", reason="The LLC elects to expense IRC Section 179 property placed in service in 2025 (line 7)", evidence=[line7_cite, schedule_k_cite, form568_cite, form568_line_cite])

    carry_cite = instruction("ca.source_documents.2025_3885l.section_0008", "10 Carryover of disallowed deduction from 2024. See")
    carryover = fact(context, "section_179_carryover_from_2024", type="money", label="Carryover of disallowed Section 179 deduction from 2024, worksheet line 10")
    if carryover is None:
        carryover = dollars(0)
    if carryover > dollars(0):
        return outcome("required", reason="The LLC has a disallowed Section 179 deduction carried over from 2024 (line 8)", evidence=[carry_cite, schedule_k_cite, form568_cite, form568_line_cite])

    return outcome("not_applicable", reason="Form 568 filer has no California depreciation, amortization, Section 179 election, or 2024 Section 179 carryover to report", evidence=[line1_cite, line2_cite, line4_cite, line7_cite, carry_cite, schedule_k_cite, form568_cite, form568_line_cite])
