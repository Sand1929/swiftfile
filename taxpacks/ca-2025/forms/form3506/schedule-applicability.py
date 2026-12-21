@decision_rule(target="ca.form3506", kind="schedule")
def form3506(context):
    attach_citation = instruction(
        "ca.source_documents.2025_3506_instructions.section_0001",
        "Attach the completed form FTB 3506, Child and Dependent Care Expenses Credit, to your Form 540, California Resident Income Tax Return, or Form 540NR, California Nonresident or Part-Year Resident Income Tax Return, if you claim the child and dependent care expenses credit.",
    )
    claims_credit = election(
        context,
        "claim_child_and_dependent_care_credit",
        label="Do you want to claim the California Child and Dependent Care Expenses Credit?",
    )
    if not claims_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not claiming the child and dependent care expenses credit.",
            evidence=[attach_citation],
        )

    agi_limit_citation = instruction(
        "ca.source_documents.2025_3506_instructions.section_0004",
        "8. Your federal adjusted gross income (AGI) is $100,000 or less.",
    )
    form540_agi_less_sub = semantic_value(
        context, "federal_agi_less_subtractions", type="money"
    )
    form540nr_agi_less_sub = semantic_value(
        context, "ca.form540nr.federal_agi_less_ca_subtractions", type="money"
    )
    if form540_agi_less_sub is not None:
        subtractions_540 = semantic_value(
            context,
            "ca_adjustments_subtractions",
            type="money",
            blank="zero",
        )
        federal_agi = form540_agi_less_sub + subtractions_540
    elif form540nr_agi_less_sub is not None:
        subtractions_540nr = semantic_value(
            context,
            "ca.form540nr.ca_adjustments_subtractions",
            type="money",
            blank="zero",
        )
        federal_agi = form540nr_agi_less_sub + subtractions_540nr
    else:
        sched_ca_540_agi = semantic_value(
            context, "adjusted_gross_income_federal", type="money"
        )
        if sched_ca_540_agi is not None:
            federal_agi = sched_ca_540_agi
        else:
            federal_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )

    if federal_agi is not None and federal_agi > dollars(100000):
        is_military_outside_ca = fact(
            context,
            "military_personnel_domiciled_outside_california",
            type="boolean",
            label="Military personnel domiciled outside California",
        )
        if is_military_outside_ca:
            military_pay = fact(
                context,
                "military_pay_included_in_federal_agi",
                type="money",
                label="Military pay included in federal AGI",
            )
            if military_pay is not None:
                effective_agi = federal_agi - military_pay
            else:
                effective_agi = federal_agi
            if effective_agi > dollars(100000):
                return outcome(
                    "not_applicable",
                    reason="Federal AGI less military pay exceeds $100,000, so the taxpayer does not qualify for the child and dependent care expenses credit.",
                    evidence=[
                        agi_limit_citation,
                        instruction(
                            "ca.source_documents.2025_3506_instructions.section_0011",
                            "For military personnel domiciled outside of California, use your federal AGI less your military pay to determine the decimal amount to enter on line 9.",
                        ),
                    ],
                )
        else:
            return outcome(
                "not_applicable",
                reason="Federal AGI exceeds $100,000, so the taxpayer does not qualify for the child and dependent care expenses credit.",
                evidence=[agi_limit_citation],
            )

    if form540nr_agi_less_sub is not None and form540_agi_less_sub is None:
        filing_status = choice(
            context,
            "filing_status",
            label="What is your filing status?",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        if filing_status is None:
            filing_status = choice(
                context,
                "filing_status",
                label="What is your filing status?",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
    else:
        filing_status = choice(
            context,
            "filing_status",
            label="What is your filing status?",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )

    if filing_status == "married_filing_separately":
        mfs_spouse_earned_income_required = fact(
            context,
            "dependent_care_mfs_spouse_earned_income_required",
            type="boolean",
            label="Required to enter spouse's/RDP's earned income (married/RDP filing separately)",
        )
        lived_apart_mfs = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if mfs_spouse_earned_income_required is True or (mfs_spouse_earned_income_required is None and lived_apart_mfs is not True):
            return outcome(
                "not_applicable",
                reason="Married/RDP taxpayers filing separately who do not meet the Section E item 1 exception do not qualify for the child and dependent care expenses credit.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_3506_instructions.section_0004",
                        "1. If you are married or an RDP, you must ﬁle a joint tax return. For an exception, see Section E, Married Persons or RDPs Filing Separate Tax Returns.",
                    ),
                    instruction(
                        "ca.source_documents.2025_3506_instructions.section_0006",
                        "Generally, if you are married or an RDP, you must ﬁle a joint tax return to claim the credit. However, you can take the credit on your separate tax return if:",
                    ),
                    instruction(
                        "ca.source_documents.2025_3506_instructions.section_0012",
                        "If you were married or an RDP and filed a separate return but did not meet the requirements of Section E, Married Persons or RDPs Filing Separate Tax Returns, item 1, then enter your spouse’s/RDP’s earned income.",
                    ),
                ],
            )

    return outcome(
        "required",
        reason="Form FTB 3506 must be attached to your return if you claim the child and dependent care expenses credit.",
        evidence=[attach_citation, agi_limit_citation],
    )
