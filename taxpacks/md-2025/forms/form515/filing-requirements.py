@decision_rule(target="md.form515", kind="filing")
def form_515_filing_requirement(context):
    nonresident = fact(context, "is_nonresident", type="boolean", label="Are you a nonresident of Maryland (or part-year resident with Maryland-source income while a nonresident)?")
    md_wages = fact(context, "wages_salaries_tips_maryland", type="money", label="Wages, salaries, tips, etc. (Maryland)")
    local_tax = choice(
        context,
        "resident_of_local_jurisdiction_imposing_tax_on_md_residents",
        label="Resident of local jurisdiction imposing tax on Maryland residents",
        options={"yes": "Yes", "no": "No"},
    )
    pa_local_tax = fact(context, "pa_jurisdiction_imposes_local_tax", type="boolean", label="Does your Pennsylvania local jurisdiction impose an income or earnings tax on Maryland residents?")
    if not nonresident or md_wages is None or md_wages <= dollars(0) or (local_tax != "yes" and not pa_local_tax):
        return outcome(
            "not_applicable",
            reason="Form 515 is for nonresidents paid for work in Maryland who live in a jurisdiction that taxes Maryland residents' earnings.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_515.section_0007",
                    "and must file this return if you are a nonresident of Maryland\nAND you received salary, wages or other compensation for per-\nsonal services performed in any county of Maryland or in Balti-\nmore City AND you lived in a jurisdiction that imposes a\nlocal income or earnings tax on Maryland residents",
                )
            ],
        )

    taxes_withheld_in_error = fact(
        context,
        "maryland_taxes_withheld_in_error",
        type="boolean",
        label="Check here for Maryland taxes withheld in error. (See Instruction 4.)",
    )
    if taxes_withheld_in_error:
        return outcome(
            "must_file",
            reason="Maryland tax was withheld in error from your income, so you must file to obtain a refund.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_515.section_0009",
                    "If Maryland tax was withheld in error from your income, you must file to obtain a refund of the withholding.",
                )
            ],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing Status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )

    num_65 = 0
    if fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="65 or over",
    ):
        num_65 = num_65 + 1

    if filing_status == "married_filing_jointly":
        table_status = "joint"
        if fact(
            context,
            "exemption_age_65_or_over_spouse",
            type="boolean",
            label="65 or over",
        ):
            num_65 = num_65 + 1
    elif filing_status == "dependent_taxpayer" or filing_status is None:
        table_status = "single"
    else:
        table_status = filing_status

    threshold = lookup(
        context,
        "md.form515.minimum_filing_levels",
        keys=[table_status, num_65],
        type="money",
        column="minimum_filing_level",
    )

    total_income = dollars(0)
    inc_wages = fact(context, "wages_salaries_tips", type="money", label="Wages, salaries and/or tips")
    if inc_wages is not None:
        total_income = total_income + inc_wages
    inc_int = fact(context, "taxable_interest", type="money", label="2. Taxable interest income. (1) FEDERAL INCOME (LOSS)")
    if inc_int is not None:
        total_income = total_income + inc_int
    inc_div = fact(context, "dividend_income_federal", type="money", label="Dividend income (1) FEDERAL INCOME (LOSS)")
    if inc_div is not None:
        total_income = total_income + inc_div
    inc_ref = fact(context, "taxable_refunds_credits_offsets_federal", type="money", label="Taxable refunds, credits or offsets of state and local income taxes (1) FEDERAL INCOME (LOSS)")
    if inc_ref is not None:
        total_income = total_income + inc_ref
    inc_alim = fact(context, "alimony_received_federal", type="money", label="Alimony received (1) FEDERAL INCOME (LOSS)")
    if inc_alim is not None:
        total_income = total_income + inc_alim
    inc_bus = fact(context, "business_income_or_loss_federal", type="money", label="Business income or (loss) (1) FEDERAL INCOME (LOSS)")
    if inc_bus is not None:
        total_income = total_income + inc_bus
    inc_cg = fact(context, "capital_gain_or_loss_federal", type="money", label="Capital gain or (loss) (1) FEDERAL INCOME (LOSS)")
    if inc_cg is not None:
        total_income = total_income + inc_cg
    inc_og = fact(context, "other_gains_or_losses_federal", type="money", label="Other gains or (losses) (from federal Form 4797). (1) FEDERAL INCOME (LOSS)")
    if inc_og is not None:
        total_income = total_income + inc_og
    inc_pen = fact(context, "taxable_pensions_ira_annuities_federal", type="money", label="Taxable amount of pensions, IRA distributions, and annuities. (1) FEDERAL INCOME (LOSS)")
    if inc_pen is not None:
        total_income = total_income + inc_pen
    inc_rent = fact(context, "rents_royalties_partnerships_estates_trusts_federal", type="money", label="Rents, royalties, partnerships, estates, trusts, etc. (Circle appropriate item.).. (1) FEDERAL INCOME (LOSS)")
    if inc_rent is not None:
        total_income = total_income + inc_rent
    inc_farm = fact(context, "farm_income_or_loss_federal", type="money", label="Farm income or (loss) (1) FEDERAL INCOME (LOSS)")
    if inc_farm is not None:
        total_income = total_income + inc_farm
    inc_unemp = fact(context, "unemployment_compensation_federal", type="money", label="Unemployment compensation (insurance) (1) FEDERAL INCOME (LOSS)")
    if inc_unemp is not None:
        total_income = total_income + inc_unemp
    inc_other = fact(context, "other_income_federal", type="money", label="Other income (including lottery or other gambling winnings) (1) FEDERAL INCOME (LOSS)")
    if inc_other is not None:
        total_income = total_income + inc_other

    other_additions = fact(
        context,
        "other_additions_amount",
        type="money",
        label="Other additions (Enter code letter(s) from Instruction 12.)",
    )
    maryland_gross_income = total_income + (dollars(0) if other_additions is None else other_additions)

    if filing_status == "dependent_taxpayer":
        military_subtractions = fact(
            context,
            "taxable_military_income_nonresident",
            type="money",
            label="Taxable Military Income of Nonresident.",
        )
        other_subtractions = fact(
            context,
            "other_subtractions_amount",
            type="money",
            label="Other (Enter code letter(s) from Instruction 13.).",
        )
        if military_subtractions is not None:
            maryland_gross_income = maryland_gross_income - military_subtractions
        if other_subtractions is not None:
            maryland_gross_income = maryland_gross_income - other_subtractions

    if num_65 == 0:
        table_citation = instruction(
            "md.source_documents.2025_form_515.section_0007",
            "You must file a Maryland return if your Maryland gross income equals or exceeds the income levels in Table 1.",
        )
    else:
        table_citation = instruction(
            "md.source_documents.2025_form_515.section_0007",
            "If you or your spouse is 65 or over, use Table 2, “Minimum Filing Levels for Taxpayers 65 or Over” on this page.",
        )

    if threshold is not None and maryland_gross_income >= threshold:
        return outcome(
            "must_file",
            reason="Maryland gross income equals or exceeds the minimum filing level.",
            evidence=[table_citation],
        )
    else:
        return outcome(
            "not_required",
            reason="Maryland gross income is below the minimum filing level.",
            evidence=[table_citation],
        )
