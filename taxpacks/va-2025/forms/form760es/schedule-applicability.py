@decision_rule(target="va.form760es", kind="schedule")
def form_760es_estimated_tax_requirement(context):
    net_test = instruction("va.source_documents.2025_form_760es.section_0002", "withholding and tax credits by $150 or less.")
    must_pay_cite = instruction("va.source_documents.2025_form_760es.section_0002", "than $150, then you must make estimated tax payments or")
    single_cite = instruction("va.source_documents.2025_form_760es.section_0002", "(a) you are single and your expected Virginia adjusted")
    single_limit = instruction("va.source_documents.2025_form_760es.section_0002", "on Page 3) is less than $11,950;")
    joint_cite = instruction("va.source_documents.2025_form_760es.section_0002", "(b) you are married, filing jointly and your combined")
    joint_limit = instruction("va.source_documents.2025_form_760es.section_0002", "than $23,900;")
    mfs_cite = instruction("va.source_documents.2025_form_760es.section_0002", "(c) you are married, filing separately, and your separate")
    mfs_limit = instruction("va.source_documents.2025_form_760es.section_0002", "than $11,950; or")
    farmer_cite_1 = instruction("va.source_documents.2025_form_760es.section_0004", "or before March 1, 2026, and pay the entire tax at that time,")
    farmer_cite_2 = instruction("va.source_documents.2025_form_760es.section_0004", "you are not required to file Form 760ES for 2025.")
    payment_schedule_cite_1 = instruction("va.source_documents.2025_form_760es.section_0008", "or exemptions may require you to file later in the year. If")
    payment_schedule_cite_2 = instruction("va.source_documents.2025_form_760es.section_0008", "you later determine that you need to file, see the PAYMENT")
    payment_schedule_cite_3 = instruction("va.source_documents.2025_form_760es.section_0008", "SCHEDULE.")
    jan_installment_cite_1 = instruction("va.source_documents.2025_form_760es.section_0008", "If you file your 2025 income tax return and pay the balance")
    jan_installment_cite_2 = instruction("va.source_documents.2025_form_760es.section_0008", "of tax due in full by March 1, 2026, you are not required to")
    jan_installment_cite_3 = instruction("va.source_documents.2025_form_760es.section_0008", "make the estimated tax payment that would normally be due")
    jan_installment_cite_4 = instruction("va.source_documents.2025_form_760es.section_0008", "on January 15, 2026.")

    taxpayer_vagi_dollars = fact(
        context,
        "taxpayer_expected_va_adjusted_gross_income_dollars",
        type="money",
        label="Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus additions to and subtractions from federal adjusted gross income). Refer to Section I to see if you are required to file Form 760ES.",
    )
    taxpayer_vagi_cents = fact(
        context,
        "taxpayer_expected_va_adjusted_gross_income_cents",
        type="whole_number",
        label="Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus additions to and subtractions from federal adjusted gross income). Refer to Section I to see if you are required to file Form 760ES. (cents)",
    )
    if taxpayer_vagi_dollars is None:
        taxpayer_vagi_dollars = dollars(0)
    if taxpayer_vagi_cents is None:
        taxpayer_vagi_cents = 0
    taxpayer_vagi = taxpayer_vagi_dollars + cents(taxpayer_vagi_cents)

    status = choice(
        context,
        "filing_status",
        label="Filing Status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "married_filing_combined": "Married filing separately on the same return (Filing Status 4)",
            "married_spouse_no_income": "Married filing separately, spouse has no income",
        },
    )

    if status == "married_filing_combined":
        spouse_vagi_dollars = fact(
            context,
            "spouse_expected_va_adjusted_gross_income_dollars",
            type="money",
            label="Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus additions to and subtractions from federal adjusted gross income). Refer to Section I to see if you are required to file Form 760ES.",
        )
        spouse_vagi_cents = fact(
            context,
            "spouse_expected_va_adjusted_gross_income_cents",
            type="whole_number",
            label="Expected Virginia ADJUSTED GROSS INCOME subject to tax in 2025 (includes the age deduction plus additions to and subtractions from federal adjusted gross income). Refer to Section I to see if you are required to file Form 760ES. (cents)",
        )
        if spouse_vagi_dollars is None:
            spouse_vagi_dollars = dollars(0)
        if spouse_vagi_cents is None:
            spouse_vagi_cents = 0
        spouse_vagi = spouse_vagi_dollars + cents(spouse_vagi_cents)
        combined_vagi = taxpayer_vagi + spouse_vagi
        if combined_vagi < dollars(23900):
            return outcome(
                "not_applicable",
                reason="Filing Status 4: combined expected VAGI of both spouses is less than $23,900.",
                evidence=[joint_cite, joint_limit],
            )
    elif status == "married_filing_jointly":
        if taxpayer_vagi < dollars(23900):
            return outcome(
                "not_applicable",
                reason="Married filing jointly with combined expected VAGI less than $23,900.",
                evidence=[joint_cite, joint_limit],
            )
    elif status == "married_filing_separately" or status == "married_spouse_no_income":
        if taxpayer_vagi < dollars(11950):
            return outcome(
                "not_applicable",
                reason="Married filing separately with separate expected VAGI less than $11,950.",
                evidence=[mfs_cite, mfs_limit],
            )
    elif status == "single":
        if taxpayer_vagi < dollars(11950):
            return outcome(
                "not_applicable",
                reason="Single with expected VAGI less than $11,950.",
                evidence=[single_cite, single_limit],
            )

    tp_ded_d = fact(
        context,
        "taxpayer_itemized_or_standard_deduction_dollars",
        type="money",
        label="Expected 2025 itemized or standard deduction (dollars)",
    )
    tp_ded_c = fact(
        context,
        "taxpayer_itemized_or_standard_deduction_cents",
        type="whole_number",
        label="Expected 2025 itemized or standard deduction (cents)",
    )
    tp_care_d = fact(
        context,
        "taxpayer_expected_child_and_dependent_care_expenses_dollars",
        type="money",
        label="Expected 2025 qualifying child and dependent care expenses (dollars)",
    )
    tp_care_c = fact(
        context,
        "taxpayer_expected_child_and_dependent_care_expenses_cents",
        type="whole_number",
        label="Expected 2025 qualifying child and dependent care expenses (cents)",
    )
    tp_exemp_d = fact(
        context,
        "taxpayer_personal_exemptions_dollars",
        type="money",
        label="2025 personal exemptions amount (dollars)",
    )
    tp_exemp_c = fact(
        context,
        "taxpayer_personal_exemptions_cents",
        type="whole_number",
        label="2025 personal exemptions amount (cents)",
    )
    if tp_ded_d is None:
        tp_ded_d = dollars(0)
    if tp_ded_c is None:
        tp_ded_c = 0
    if tp_care_d is None:
        tp_care_d = dollars(0)
    if tp_care_c is None:
        tp_care_c = 0
    if tp_exemp_d is None:
        tp_exemp_d = dollars(0)
    if tp_exemp_c is None:
        tp_exemp_c = 0
    tp_ded_ex = (
        tp_ded_d
        + cents(tp_ded_c)
        + tp_care_d
        + cents(tp_care_c)
        + tp_exemp_d
        + cents(tp_exemp_c)
    )
    tp_taxable = max(dollars(0), taxpayer_vagi - tp_ded_ex)
    tp_base_tax = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[tp_taxable],
        type="money",
        column="base_tax",
    )
    tp_rate = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[tp_taxable],
        type="rate",
        column="rate",
    )
    tp_excess_over = lookup(
        context,
        "va.form760es.tax_rate_schedule",
        keys=[tp_taxable],
        type="money",
        column="excess_over",
    )
    if tp_base_tax is not None and tp_rate is not None and tp_excess_over is not None:
        tp_tax = max(dollars(0), tp_base_tax + tp_rate * (tp_taxable - tp_excess_over))
    else:
        tp_tax = dollars(0)
    tp_adj_d = fact(
        context,
        "taxpayer_tax_adjustments_dollars",
        type="money",
        label="Expected 2025 tax adjustments and credits (dollars)",
    )
    tp_adj_c = fact(
        context,
        "taxpayer_tax_adjustments_cents",
        type="whole_number",
        label="Expected 2025 tax adjustments and credits (cents)",
    )
    if tp_adj_d is None:
        tp_adj_d = dollars(0)
    if tp_adj_c is None:
        tp_adj_c = 0
    tp_adj = tp_adj_d + cents(tp_adj_c)
    tp_est_tax = max(dollars(0), tp_tax - tp_adj)

    sp_est_tax = dollars(0)
    if status == "married_filing_combined":
        sp_ded_d = fact(
            context,
            "spouse_itemized_or_standard_deduction_dollars",
            type="money",
            label="Spouse's expected 2025 itemized or standard deduction (dollars)",
        )
        sp_ded_c = fact(
            context,
            "spouse_itemized_or_standard_deduction_cents",
            type="whole_number",
            label="Spouse's expected 2025 itemized or standard deduction (cents)",
        )
        sp_care_d = fact(
            context,
            "spouse_expected_child_and_dependent_care_expenses_dollars",
            type="money",
            label="Spouse's expected 2025 qualifying child and dependent care expenses (dollars)",
        )
        sp_care_c = fact(
            context,
            "spouse_expected_child_and_dependent_care_expenses_cents",
            type="whole_number",
            label="Spouse's expected 2025 qualifying child and dependent care expenses (cents)",
        )
        sp_exemp_d = fact(
            context,
            "spouse_personal_exemptions_dollars",
            type="money",
            label="Spouse's 2025 personal exemptions amount (dollars)",
        )
        sp_exemp_c = fact(
            context,
            "spouse_personal_exemptions_cents",
            type="whole_number",
            label="Spouse's 2025 personal exemptions amount (cents)",
        )
        if sp_ded_d is None:
            sp_ded_d = dollars(0)
        if sp_ded_c is None:
            sp_ded_c = 0
        if sp_care_d is None:
            sp_care_d = dollars(0)
        if sp_care_c is None:
            sp_care_c = 0
        if sp_exemp_d is None:
            sp_exemp_d = dollars(0)
        if sp_exemp_c is None:
            sp_exemp_c = 0
        sp_ded_ex = (
            sp_ded_d
            + cents(sp_ded_c)
            + sp_care_d
            + cents(sp_care_c)
            + sp_exemp_d
            + cents(sp_exemp_c)
        )
        sp_taxable = max(dollars(0), spouse_vagi - sp_ded_ex)
        sp_base_tax = lookup(
            context,
            "va.form760es.tax_rate_schedule",
            keys=[sp_taxable],
            type="money",
            column="base_tax",
        )
        sp_rate = lookup(
            context,
            "va.form760es.tax_rate_schedule",
            keys=[sp_taxable],
            type="rate",
            column="rate",
        )
        sp_excess_over = lookup(
            context,
            "va.form760es.tax_rate_schedule",
            keys=[sp_taxable],
            type="money",
            column="excess_over",
        )
        if sp_base_tax is not None and sp_rate is not None and sp_excess_over is not None:
            sp_tax = max(dollars(0), sp_base_tax + sp_rate * (sp_taxable - sp_excess_over))
        else:
            sp_tax = dollars(0)
        sp_adj_d = fact(
            context,
            "spouse_tax_adjustments_dollars",
            type="money",
            label="Spouse's expected 2025 tax adjustments and credits (dollars)",
        )
        sp_adj_c = fact(
            context,
            "spouse_tax_adjustments_cents",
            type="whole_number",
            label="Spouse's expected 2025 tax adjustments and credits (cents)",
        )
        if sp_adj_d is None:
            sp_adj_d = dollars(0)
        if sp_adj_c is None:
            sp_adj_c = 0
        sp_adj = sp_adj_d + cents(sp_adj_c)
        sp_est_tax = max(dollars(0), sp_tax - sp_adj)

    total_est_tax = tp_est_tax + sp_est_tax
    withholding_d = fact(
        context,
        "estimated_va_withholding_dollars",
        type="money",
        label="Estimated 2025 Virginia income tax withheld from wages (dollars)",
    )
    withholding_c = fact(
        context,
        "estimated_va_withholding_cents",
        type="whole_number",
        label="Estimated 2025 Virginia income tax withheld from wages (cents)",
    )
    if withholding_d is None:
        withholding_d = dollars(0)
    if withholding_c is None:
        withholding_c = 0
    est_withholding = withholding_d + cents(withholding_c)
    net_due = max(dollars(0), total_est_tax - est_withholding)
    if net_due <= dollars(150):
        return outcome(
            "not_applicable",
            reason="Expected tax exceeds withholding and credits by $150 or less.",
            evidence=[net_test],
        )

    is_farmer_fisherman = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
    )
    if is_farmer_fisherman:
        payments_required = 1
    else:
        first_met = fact(
            context,
            "estimated_tax_requirements_first_met_date",
            type="date",
            label="Date you first met the requirements to file estimated tax in 2025",
        )
        if first_met is not None:
            payments_required = lookup(
                context,
                "va.form760es.payment_schedule",
                keys=[first_met],
                type="whole_number",
                column="number_of_payments_required",
            )
            if payments_required is None:
                payments_required = 0
        else:
            payments_required = 0
    if not is_farmer_fisherman and payments_required <= 0:
        return outcome(
            "not_applicable",
            reason="No estimated tax payments are required under the Payment Schedule.",
            evidence=[
                payment_schedule_cite_1,
                payment_schedule_cite_2,
                payment_schedule_cite_3,
            ],
        )
    if is_farmer_fisherman or payments_required == 1:
        file_and_pay_by_march_1 = election(
            context,
            "will_file_and_pay_full_tax_by_march_1_2026",
            label="Will you file your 2025 Virginia income tax return and pay the entire tax due on or before March 1, 2026?",
        )
        if file_and_pay_by_march_1:
            if is_farmer_fisherman:
                return outcome(
                    "not_applicable",
                    reason="Qualifying farmer, fisherman, or merchant seaman who will file the 2025 Virginia return and pay the entire tax due on or before March 1, 2026.",
                    evidence=[farmer_cite_1, farmer_cite_2],
                )
            return outcome(
                "not_applicable",
                reason="Only the January 15, 2026 installment is required and the taxpayer will file the 2025 Virginia return and pay the entire tax due on or before March 1, 2026.",
                evidence=[
                    jan_installment_cite_1,
                    jan_installment_cite_2,
                    jan_installment_cite_3,
                    jan_installment_cite_4,
                ],
            )

    return outcome(
        "required",
        reason="Income meets or exceeds the threshold and expected net tax due exceeds $150.",
        evidence=[must_pay_cite, net_test],
    )
