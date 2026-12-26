@decision_rule(target="md.form505", kind="filing")
def form505_filing_requirement(context):
    is_nonresident = fact(
        context,
        "is_nonresident",
        type="boolean",
        label="Are you a nonresident of Maryland (or part-year resident with Maryland-source income while a nonresident)?",
    )
    if is_nonresident is None:
        residency = choice(
            context,
            "residency_status",
            label="Maryland residency status",
            options={
                "full_year_resident": "Full-year resident",
                "part_year_resident": "Part-year resident",
                "nonresident": "Nonresident",
            },
        )
        is_nonresident = residency == "nonresident"
    if not is_nonresident:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not a nonresident of Maryland.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0013",
                    "You are a nonresident of Maryland,",
                )
            ],
        )

    recaptured_credit = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recaptured credit from Part DD, Line 1 of Form 502CR. (Attach Form 502CR.)",
    )
    if recaptured_credit is not None and recaptured_credit > dollars(0):
        return outcome(
            "must_file",
            reason="Taxpayer has Maryland income tax liability resulting from credits claimed in a previous year subject to recapture.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0017",
                    "You must also file a Maryland return if you have Maryland\n\nincome tax liability resulting from credits you claimed in a\nprevious year that are subject to recapture.",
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
            reason="Maryland tax was withheld in error and return must be filed to obtain a refund.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0018",
                    "If Maryland tax was withheld from your income, you must\nfile to obtain a refund of the withholding.",
                )
            ],
        )

    maryland_gross_income = fact(
        context,
        "maryland_gross_income",
        type="money",
        label="Maryland gross income (see Instruction 4)",
    )
    if maryland_gross_income is None:
        maryland_gross_income = semantic_value(
            context,
            "adjusted_gross_income_maryland",
            type="money",
        )
    if maryland_gross_income is None:
        maryland_gross_income = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Adjusted gross income from your federal return.",
        )
    if maryland_gross_income is None:
        maryland_gross_income = fact(
            context,
            "wages_salaries_tips",
            type="money",
            label="Wages, salaries, tips, etc.",
        )

    has_maryland_income = fact(
        context,
        "has_maryland_income",
        type="boolean",
        label="Did you receive income from sources within Maryland?",
    )
    if has_maryland_income is False or (
        has_maryland_income is None
        and (maryland_gross_income is None or maryland_gross_income <= dollars(0))
    ):
        return outcome(
            "not_required",
            reason="Taxpayer had no income from Maryland sources.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0017",
                    "You had no income from Maryland sources; OR",
                )
            ],
        )

    legal_residence_state = fact(
        context,
        "legal_residence_state",
        type="text",
        label="Enter 2-letter state code for your state of legal residence.",
    )
    if (
        legal_residence_state == "DC"
        or legal_residence_state == "VA"
        or legal_residence_state == "WV"
    ):
        only_maryland_wages = fact(
            context,
            "only_maryland_wages",
            type="boolean",
            label="Was your only income from Maryland sources from salaries and wages?",
        )
        if only_maryland_wages:
            return outcome(
                "not_required",
                reason="Taxpayer resides in DC, VA, or WV and had only wages from Maryland.",
                evidence=[
                    instruction(
                        "md.source_documents.2025_nonresident_booklet.section_0017",
                        "had only wages from Maryland.",
                    )
                ],
            )

    if legal_residence_state == "PA":
        only_maryland_wages = fact(
            context,
            "only_maryland_wages",
            type="boolean",
            label="Was your only income from Maryland sources from salaries and wages?",
        )
        if only_maryland_wages:
            pa_local_tax = fact(
                context,
                "pa_jurisdiction_imposes_local_tax",
                type="boolean",
                label="Does your Pennsylvania local jurisdiction impose an income or earnings tax on Maryland residents?",
            )
            if not pa_local_tax:
                return outcome(
                    "not_required",
                    reason="Taxpayer resides in a Pennsylvania local jurisdiction that does not impose tax on Maryland residents and had only wages from Maryland.",
                    evidence=[
                        instruction(
                            "md.source_documents.2025_nonresident_booklet.section_0017",
                            "You reside in a local jurisdiction in Pennsylvania, which does\nnot impose an income or earnings tax",
                        )
                    ],
                )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )

    age_65_taxpayer = fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="65 or over",
    )
    if age_65_taxpayer is None:
        tp_dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Taxpayer date of birth",
        )
        age_65_taxpayer = tp_dob is not None and tp_dob <= date("1961-01-01")

    if filing_status == "single" or filing_status == "dependent_taxpayer" or filing_status is None:
        if age_65_taxpayer:
            threshold = dollars(17750)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Single, age 65 or over. . . . . . . . . . $17,750",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
            )
        else:
            threshold = dollars(15750)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Single person (including dependent taxpayers) . $15,750",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 1\nMINIMUM FILING LEVELS FOR TAXPAYERS UNDER 65",
            )
    elif filing_status == "married_filing_separately":
        if age_65_taxpayer:
            threshold = dollars(15750)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Married persons filing separately, age 65 or over. . $15,750",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
            )
        else:
            threshold = dollars(15750)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Married persons filing separately . . . . . . $15,750",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 1\nMINIMUM FILING LEVELS FOR TAXPAYERS UNDER 65",
            )
    elif filing_status == "head_of_household":
        if age_65_taxpayer:
            threshold = dollars(25625)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Head of Household, age 65 or over. . . . . . $25,625",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
            )
        else:
            threshold = dollars(23625)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Head of Household . . . . . . . . . . . $23,625",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 1\nMINIMUM FILING LEVELS FOR TAXPAYERS UNDER 65",
            )
    elif filing_status == "qualifying_surviving_spouse":
        if age_65_taxpayer:
            threshold = dollars(33100)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Qualifying Surviving Spouse, age 65 or over . . $33,100",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
            )
        else:
            threshold = dollars(31500)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Qualifying Surviving Spouse. . . . . . . . $31,500",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 1\nMINIMUM FILING LEVELS FOR TAXPAYERS UNDER 65",
            )
    else:
        age_65_spouse = fact(
            context,
            "exemption_age_65_or_over_spouse",
            type="boolean",
            label="65 or over",
        )
        if age_65_spouse is None:
            sp_dob = fact(
                context,
                "spouse_date_of_birth",
                type="date",
                label="Spouse date of birth",
            )
            age_65_spouse = sp_dob is not None and sp_dob <= date("1961-01-01")
        if age_65_taxpayer and age_65_spouse:
            threshold = dollars(34700)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Joint Return, both spouses, age 65 or over . . . $34,700",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
            )
        elif age_65_taxpayer or age_65_spouse:
            threshold = dollars(33100)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Joint Return, one spouse, age 65 or over. . . . $33,100",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
            )
        else:
            threshold = dollars(31500)
            table_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "Joint Return . . . . . . . . . . . . . . $31,500",
            )
            table_rule_cite = instruction(
                "md.source_documents.2025_nonresident_booklet.section_0016",
                "TABLE 1\nMINIMUM FILING LEVELS FOR TAXPAYERS UNDER 65",
            )

    md_gross_val = dollars(0) if maryland_gross_income is None else maryland_gross_income
    if md_gross_val >= threshold:
        return outcome(
            "must_file",
            reason="Maryland gross income equals or exceeds the minimum filing level.",
            evidence=[table_rule_cite, table_cite],
        )
    else:
        less_cite = instruction(
            "md.source_documents.2025_nonresident_booklet.section_0017",
            "Your Maryland gross income is less than the minimum filing\nlevel for your filing status; OR",
        )
        return outcome(
            "not_required",
            reason="Maryland gross income is less than the minimum filing level for filing status.",
            evidence=[less_cite, table_cite],
        )
