@decision_rule(target="md.form502", kind="filing")
def form502_filing_requirement(context):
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

    if residency == "nonresident":
        return outcome(
            "not_applicable",
            reason="Nonresidents of Maryland do not file Form 502; they must file Form 505 or Form 515",
            evidence=[
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0023",
                    "If you are not a resident but had Maryland tax\nwithheld or had income from sources in Maryland, you must use\nForm 505 or 515, Nonresident Tax return.",
                )
            ],
        )

    recaptured_credits = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recaptured credit from Part DD, Line 1 of Form 502CR",
    )

    if recaptured_credits is not None and recaptured_credits > dollars(0):
        return outcome(
            "must_file",
            reason="Taxpayer has Maryland income tax liability resulting from credits claimed in a previous year subject to recapture",
            evidence=[
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0029",
                    "You must also file a Maryland return if you have Maryland\n\nincome tax liability resulting from credits you claimed in a\nprevious year that are subject to recapture.",
                )
            ],
        )

    status = choice(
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

    taxpayer_is_65 = fact(
        context,
        "exemption_age_65_or_over_taxpayer",
        type="boolean",
        label="Taxpayer is 65 or over",
    )
    if taxpayer_is_65 is None:
        tp_dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Taxpayer date of birth",
        )
        taxpayer_is_65 = tp_dob is not None and tp_dob <= date("1961-01-01")

    if status == "married_filing_jointly":
        spouse_is_65 = fact(
            context,
            "exemption_age_65_or_over_spouse",
            type="boolean",
            label="Spouse is 65 or over",
        )
        if spouse_is_65 is None:
            sp_dob = fact(
                context,
                "spouse_date_of_birth",
                type="date",
                label="Spouse date of birth",
            )
            spouse_is_65 = sp_dob is not None and sp_dob <= date("1961-01-01")
        if taxpayer_is_65 and spouse_is_65:
            num_65 = 1 + 1
        elif taxpayer_is_65 or spouse_is_65:
            num_65 = 1
        else:
            num_65 = 0
        table_status = "joint"
    elif status == "dependent_taxpayer":
        num_65 = 0
        table_status = "single"
    elif status is None:
        num_65 = 1 if taxpayer_is_65 else 0
        table_status = "single"
    else:
        if taxpayer_is_65:
            num_65 = 1
        else:
            num_65 = 0
        table_status = status

    fed_gross = fact(
        context,
        "federal_gross_income",
        type="money",
        label="Total federal gross income excluding Social Security and railroad retirement benefits",
    )
    if fed_gross is None:
        fed_gross = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Adjusted gross income from your federal return.",
        )
    if fed_gross is None:
        fed_gross = fact(
            context,
            "wages_salaries_tips",
            type="money",
            label="Wages, salaries, tips, etc.",
        )
    fed_gross_val = dollars(0) if fed_gross is None else fed_gross

    md_additions = fact(
        context,
        "maryland_additions",
        type="money",
        label="Maryland additions to income",
    )
    if md_additions is None:
        md_additions = semantic_value(context, "total_additions", type="money")
    md_additions_val = dollars(0) if md_additions is None else md_additions

    if status == "dependent_taxpayer":
        md_subtractions = fact(
            context,
            "maryland_subtractions",
            type="money",
            label="Maryland subtractions from income",
        )
        if md_subtractions is None:
            md_subtractions = semantic_value(context, "total_subtractions", type="money")
        md_subtractions_val = dollars(0) if md_subtractions is None else md_subtractions
        md_gross_income = fed_gross_val + md_additions_val - md_subtractions_val
        income_quote = instruction(
            "md.source_documents.2025_resident_booklet.section_0029",
            "d. If you are a dependent taxpayer, add to your total federal\n\nincome any Maryland additions and subtract any Maryland\nsubtractions. See Instructions 12 and 13. This is your\nMaryland gross income.",
        )
    else:
        md_gross_income = fed_gross_val + md_additions_val
        income_quote = instruction(
            "md.source_documents.2025_resident_booklet.section_0029",
            "income. Do not include any additions related to periods of\nnonresidence. See Instruction 12. This is your Maryland\ngross income.",
        )

    if md_gross_income < dollars(0):
        md_gross_income = dollars(0)

    min_filing_level = lookup(
        context,
        "md.form502.minimum_filing_levels",
        keys=[table_status, num_65],
        type="money",
        column="minimum_filing_level",
    )

    if num_65 == 0:
        table_quote = instruction(
            "md.source_documents.2025_resident_booklet.section_0028",
            "TABLE 1\nMINIMUM FILING LEVELS FOR TAXPAYERS UNDER 65",
        )
    else:
        table_quote = instruction(
            "md.source_documents.2025_resident_booklet.section_0028",
            "TABLE 2\nMINIMUM FILING LEVELS FOR TAXPAYERS 65 OR OVER",
        )

    if min_filing_level is not None and md_gross_income >= min_filing_level:
        return outcome(
            "must_file",
            reason="Maryland gross income equals or exceeds the minimum filing level",
            evidence=[
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0023",
                    "In general, you must file a Maryland return if you\nare or were a resident of Maryland AND you are required to file\na federal return.",
                ),
                income_quote,
                table_quote,
            ],
        )

    return outcome(
        "not_required",
        reason="Maryland gross income is below the minimum filing level and no tax liability from recaptured credits is owed",
        evidence=[
            instruction(
                "md.source_documents.2025_resident_booklet.section_0023",
                "In general, you must file a Maryland return if you\nare or were a resident of Maryland AND you are required to file\na federal return.",
            ),
            income_quote,
            table_quote,
        ],
    )
