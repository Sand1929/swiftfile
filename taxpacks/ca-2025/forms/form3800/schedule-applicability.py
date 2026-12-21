@decision_rule(target="ca.form3800", kind="schedule")
def form3800_child_unearned_income_tax(context):
    purpose_all = instruction(
        "ca.source_documents.2025_3800_instructions.section_0003",
        "Complete form FTB 3800 if all of the following conditions apply:",
    )
    purpose_age = instruction(
        "ca.source_documents.2025_3800_instructions.section_0003",
        "The child is age 18 and under or a full-time student under age 24 at the end of 2025. A child born on January 1, 2008, is considered to be age 18 at the end of 2025. A child born on January 1, 2002, is considered to be age 24 at the end of 2025.",
    )
    purpose_income = instruction(
        "ca.source_documents.2025_3800_instructions.section_0003",
        "The child had unearned income taxable by California of more than $2,700.",
    )
    purpose_parent = instruction(
        "ca.source_documents.2025_3800_instructions.section_0003",
        "At least one of the child's parents was alive at the end of 2025.",
    )
    purpose_support = instruction(
        "ca.source_documents.2025_3800_instructions.section_0003",
        "The child was age 18 at the end of 2025 and did not have earned income that was more than half of the child's support.",
    )
    purpose_joint = instruction(
        "ca.source_documents.2025_3800_instructions.section_0003",
        "The child does not ﬁle a joint return for 2025.",
    )

    agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    agi_540nr = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    taxable_540 = semantic_value(context, "ca_taxable_income", type="money")
    taxable_540nr = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    is_540nr = (agi_540 is None and taxable_540 is None) and (
        agi_540nr is not None or taxable_540nr is not None
    )

    if is_540nr:
        child_filing_status = choice(
            context,
            "filing_status",
            label="Child's filing status on Form 540NR",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        child_filing_status = choice(
            context,
            "filing_status",
            label="Child's filing status on Form 540",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )

    if child_filing_status == "married_filing_jointly":
        return outcome(
            "not_applicable",
            reason="Child files a joint return for 2025",
            evidence=[purpose_all, purpose_joint],
        )

    if is_540nr:
        dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Your DOB (mm/dd/yyyy)",
        )
    else:
        dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Your DOB (mm/dd/yyyy)",
        )

    if dob is not None:
        if dob <= date("2002-01-01"):
            return outcome(
                "not_applicable",
                reason="Taxpayer is age 24 or older at the end of 2025",
                evidence=[purpose_all, purpose_age],
            )
        if dob >= date("2002-01-02") and dob <= date("2007-01-01"):
            full_time_student = fact(
                context,
                "child_full_time_student",
                type="boolean",
                label="Was the child a full-time student at the end of 2025?",
            )
            if not full_time_student:
                return outcome(
                    "not_applicable",
                    reason="Child was age 19–23 and not a full-time student at the end of 2025",
                    evidence=[purpose_all, purpose_age],
                )
    else:
        age_ok = fact(
            context,
            "child_age_18_or_under_or_full_time_student_under_24",
            type="boolean",
            label="At the end of 2025, was the child age 18 or under, or a full-time student under age 24?",
        )
        if not age_ok:
            return outcome(
                "not_applicable",
                reason="Child was not age 18 or under or a full-time student under 24 at the end of 2025",
                evidence=[purpose_all, purpose_age],
            )

    had_earned_income = fact(
        context,
        "child_had_earned_income",
        type="boolean",
        label="Did the child have earned income?",
    )
    if had_earned_income:
        child_agi = agi_540 if agi_540 is not None else agi_540nr
        child_earned = fact(
            context,
            "child_earned_income",
            type="money",
            label="Child's earned income",
        )
        if child_agi is not None:
            line1 = child_agi - (child_earned if child_earned is not None else dollars(0))
        else:
            direct_unearned = fact(
                context,
                "child_california_unearned_income",
                type="money",
                label="Child's unearned income taxable by California (from federal Form 8615, adjusted for California)",
            )
            line1 = direct_unearned if direct_unearned is not None else dollars(0)
    else:
        direct_unearned = fact(
            context,
            "child_california_unearned_income",
            type="money",
            label="Child's unearned income taxable by California (from federal Form 8615, adjusted for California)",
        )
        line1 = direct_unearned if direct_unearned is not None else dollars(0)

    if line1 <= dollars(2700):
        return outcome(
            "not_applicable",
            reason="Child's unearned income taxable by California (line 1) is $2,700 or less",
            evidence=[purpose_all, purpose_income],
        )

    parent_alive = fact(
        context,
        "child_parent_alive_end_of_year",
        type="boolean",
        label="Was at least one of the child's parents alive at the end of 2025?",
    )
    if not parent_alive:
        return outcome(
            "not_applicable",
            reason="Neither of the child's parents was alive at the end of 2025",
            evidence=[purpose_all, purpose_parent],
        )

    if had_earned_income and (dob is None or dob <= date("2008-01-01")):
        earned_over_half = fact(
            context,
            "child_earned_income_more_than_half_of_support",
            type="boolean",
            label="If the child was age 18 (or a full-time student age 19–23) at the end of 2025, was the child's earned income more than half of the child's support? (Answer No if this does not apply.)",
        )
        if earned_over_half:
            return outcome(
                "not_applicable",
                reason="Child's earned income was more than half of the child's support",
                evidence=[purpose_all, purpose_support],
            )

    return outcome(
        "required",
        reason="All FTB 3800 conditions are met, including unearned income over $2,700",
        evidence=[purpose_all, purpose_income, purpose_age, purpose_parent, purpose_support, purpose_joint],
    )
