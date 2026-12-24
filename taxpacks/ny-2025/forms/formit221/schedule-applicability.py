@decision_rule(target="ny.formit221", kind="schedule")
def disability_income_exclusion_schedule(context):
    received_pay_cite = instruction(
        "ny.source_documents.it221i_2025.section_0002",
        "• you received disability pay; and",
    )
    mfs_cite = instruction(
        "ny.source_documents.it221i_2025.section_0002",
        "• you were married at the end of this tax year, and marked filing\n"
        "status , Married filing separate return, on your federal and\n"
        "New York State returns, and you and your spouse lived apart\n"
        "during the entire tax year. If this is the case, mark an X in the\n"
        "appropriate box.",
    )
    limit_cite = instruction(
        "ny.source_documents.it221i_2025.section_0006",
        "Generally, the most you can exclude is $5,200. This exclusion\n"
        "goes down, dollar for dollar, by any amount over $15,000 on\n"
        "line 7. That line shows your FAGI.",
    )
    submit_cite = instruction(
        "ny.source_documents.it221i_2025.section_0006",
        "If you are claiming this exclusion, you must submit Form\u202fIT\u2011221\nwith the return you file.",
    )

    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing joint return",
            "married_filing_separately": "Married filing separate return",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    lived_apart = fact(
        context,
        "did_not_live_with_spouse",
        type="boolean",
        label="Mark an X in the box if you did not live with your spouse during any part of the tax year.",
    )
    if status == "married_filing_separately" and not lived_apart:
        return outcome(
            "not_applicable",
            reason="Form IT-221 is not applicable because married filing separate taxpayers must have lived apart from their spouse for the entire tax year to claim the disability income exclusion.",
            evidence=[mfs_cite],
        )

    pay_tp = fact(
        context,
        "total_disability_pay.taxpayer",
        type="money",
        label="Column A (yourself) 1 Enter total disability pay you received during this tax year",
    )
    pay_sp = fact(
        context,
        "total_disability_pay.spouse",
        type="money",
        label="Column B (your spouse) 1 Enter total disability pay you received during this tax year",
    )

    weeks_tp = fact(
        context,
        "disability_weeks_at_least_100.taxpayer",
        type="whole_number",
        label="Number of weeks disability payments were at least $100 (yourself)",
    )
    weeks_sp = fact(
        context,
        "disability_weeks_at_least_100.spouse",
        type="whole_number",
        label="Number of weeks disability payments were at least $100 (spouse)",
    )

    lt100_tp = record(
        context,
        "disability_payments_less_than_100.taxpayer",
        type="money",
        label="Total disability payments received of less than $100 for any week (yourself)",
    )
    lt100_sp = record(
        context,
        "disability_payments_less_than_100.spouse",
        type="money",
        label="Total disability payments received of less than $100 for any week (spouse)",
    )

    pw_pay_tp = fact(
        context,
        "partial_week_disability_pay.taxpayer",
        type="money",
        label="Disability pay received for part of a week (yourself)",
    )
    pw_work_tp = fact(
        context,
        "normal_work_days_per_week.taxpayer",
        type="whole_number",
        label="Days per week normally worked before retirement (yourself)",
    )
    pw_cov_tp = fact(
        context,
        "partial_week_days_covered.taxpayer",
        type="whole_number",
        label="Days covered by partial-week disability pay (yourself)",
    )
    pw_rec_tp = fact(
        context,
        "partial_week_days_received.taxpayer",
        type="whole_number",
        label="Days disability pay received in the short week (yourself)",
    )

    pw_pay_sp = fact(
        context,
        "partial_week_disability_pay.spouse",
        type="money",
        label="Disability pay received for part of a week (spouse)",
    )
    pw_work_sp = fact(
        context,
        "normal_work_days_per_week.spouse",
        type="whole_number",
        label="Days per week normally worked before retirement (spouse)",
    )
    pw_cov_sp = fact(
        context,
        "partial_week_days_covered.spouse",
        type="whole_number",
        label="Days covered by partial-week disability pay (spouse)",
    )
    pw_rec_sp = fact(
        context,
        "partial_week_days_received.spouse",
        type="whole_number",
        label="Days disability pay received in the short week (spouse)",
    )

    line_2_tp = dollars(100) * weeks_tp if weeks_tp is not None and weeks_tp > 0 else dollars(0)
    line_2_sp = dollars(100) * weeks_sp if weeks_sp is not None and weeks_sp > 0 else dollars(0)
    line_3_tp = lt100_tp if lt100_tp is not None and lt100_tp > dollars(0) else dollars(0)
    line_3_sp = lt100_sp if lt100_sp is not None and lt100_sp > dollars(0) else dollars(0)

    if (
        pw_pay_tp is not None
        and pw_pay_tp > dollars(0)
        and pw_work_tp is not None
        and pw_work_tp > 0
        and pw_cov_tp is not None
        and pw_cov_tp > 0
        and pw_rec_tp is not None
        and pw_rec_tp > 0
    ):
        line_4_tp = min(dollars(100) / pw_work_tp, pw_pay_tp / pw_cov_tp) * pw_rec_tp
    else:
        line_4_tp = dollars(0)

    if (
        pw_pay_sp is not None
        and pw_pay_sp > dollars(0)
        and pw_work_sp is not None
        and pw_work_sp > 0
        and pw_cov_sp is not None
        and pw_cov_sp > 0
        and pw_rec_sp is not None
        and pw_rec_sp > 0
    ):
        line_4_sp = min(dollars(100) / pw_work_sp, pw_pay_sp / pw_cov_sp) * pw_rec_sp
    else:
        line_4_sp = dollars(0)

    line_6 = line_2_tp + line_3_tp + line_4_tp + line_2_sp + line_3_sp + line_4_sp
    if line_6 <= dollars(0):
        cap_tp = min(pay_tp, dollars(5200)) if pay_tp is not None and pay_tp > dollars(0) else dollars(0)
        cap_sp = min(pay_sp, dollars(5200)) if pay_sp is not None and pay_sp > dollars(0) else dollars(0)
        line_6 = cap_tp + cap_sp

    if line_6 <= dollars(0):
        return outcome(
            "not_applicable",
            reason="Form IT-221 is not applicable because you have no allowable disability income exclusion.",
            evidence=[received_pay_cite],
        )

    fagi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
    if fagi is None:
        fagi = semantic_value(context, "federal_adjusted_gross_income", type="money")
    if fagi is None:
        fagi = semantic_value(context, "federal_adjusted_gross_income.federal", type="money")

    if fagi is not None and fagi > dollars(15000):
        excess_agi = fagi - dollars(15000)
    else:
        excess_agi = dollars(0)

    if line_6 > excess_agi:
        return outcome(
            "required",
            reason="Form IT-221 is required because you are claiming the disability income exclusion.",
            evidence=[submit_cite],
        )

    return outcome(
        "not_applicable",
        reason="Form IT-221 is not applicable because your federal adjusted gross income phases out the entire disability income exclusion.",
        evidence=[limit_cite],
    )
