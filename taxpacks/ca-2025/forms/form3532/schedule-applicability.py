@decision_rule(target="ca.form3532", kind="schedule")
def form3532(context):
    nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    nr_exemptions = semantic_value(
        context,
        "ca.form540nr.total_exemption_amount",
        type="money",
    )
    f540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    f540_exemptions = semantic_value(
        context,
        "exemptions.total_amount",
        type="money",
    )
    ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )
    ez_tax = semantic_value(
        context,
        "tax_before_credits",
        type="money",
    )

    has_540nr = nr_agi is not None or nr_exemptions is not None
    has_540 = f540_agi is not None or f540_exemptions is not None
    has_540_2ez = ez_income is not None or ez_tax is not None
    is_540nr_active = has_540nr and not has_540 and not has_540_2ez

    status = None
    if is_540nr_active:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
                "single": "Single",
            },
        )

    if status is None:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "head_of_household": "Head of household",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
                "single": "Single",
            },
        )

    if status == "head_of_household":
        return outcome(
            "required",
            reason="Taxpayers who claim head of household filing status on Form 540, Form 540NR, or Form 540 2EZ must file form FTB 3532.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3532_instructions.section_0002",
                    "California requires taxpayers who use head of household (HOH) ﬁling status to ﬁle form FTB 3532, Head of Household Filing Status Schedule, to report how the HOH ﬁling status was determined.",
                ),
                instruction(
                    "ca.source_documents.2025_3532_instructions.section_0002",
                    "Attach the completed form FTB 3532 to your Form 540, California Resident Income Tax Return, Form 540NR, California Nonresident or Part-Year Resident Income Tax Return, or Form 540 2EZ, California Resident Income Tax Return, if you claim HOH ﬁling status.",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form FTB 3532 is only filed by taxpayers who claim head of household filing status.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3532_instructions.section_0002",
                "Attach the completed form FTB 3532 to your Form 540, California Resident Income Tax Return, Form 540NR, California Nonresident or Part-Year Resident Income Tax Return, or Form 540 2EZ, California Resident Income Tax Return, if you claim HOH ﬁling status.",
            ),
        ],
    )
