@decision_rule(target="ma.form1nrpy", kind="filing")
def form1nrpy_filing_requirement(context):
    is_full_year = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year:
        return outcome(
            "not_applicable",
            reason="Taxpayer was a full-year resident of Massachusetts and should file Form 1 instead of Form 1-NR/PY.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
                    "If you fit this description, you should file Form 1,\nMassachusetts Resident Income Tax Return.",
                )
            ],
        )

    res_status = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )

    if res_status == "nonresident_composite_return":
        return outcome(
            "must_file",
            reason="A composite return is filed on Form 1-NR/PY on behalf of qualified electing nonresident professional athletic team members.",
            evidence=[
                instruction(
                    "ma.source_documents.2025_form_1_nrpy_instructions.section_0073",
                    "The composite return is filed on Massachusetts Form\n1-NR/PY along with the applicable schedules and\nattachments.",
                )
            ],
        )

    threshold_8000 = dollars(8000)
    cite_part_year = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "You also must file Form 1-NR/PY if you were a\nresident of Massachusetts for part of the year and\nyou had more than $8,000 in gross income during\nthat time, whether received from sources inside or\noutside of Massachusetts.",
    )

    if res_status == "part_year_resident":
        part_year_income = fact(
            context,
            "taxpayer.massachusetts_gross_income",
            type="money",
            label="Massachusetts gross income",
        )
        if part_year_income is None:
            part_year_income = semantic_value(
                context,
                "total_5_percent_income",
                type="money",
            )
        if part_year_income is not None and part_year_income > threshold_8000:
            return outcome(
                "must_file",
                reason="Part-year resident gross income received during Massachusetts residency exceeded $8,000.",
                evidence=[cite_part_year],
            )
        else:
            return outcome(
                "not_required",
                reason="Part-year resident gross income received during Massachusetts residency did not exceed $8,000.",
                evidence=[cite_part_year],
            )

    cite_nr_1 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "1. Your Massachusetts source income was more\nthan $8,000; or",
    )
    cite_nr_2 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0006",
        "2. Your Massachusetts source income was more\nthan your personal exemption amount multiplied\nby the ratio of your Massachusetts income to your\ntotal income.",
    )

    filing_stat = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        },
    )

    if filing_stat == "single":
        pe_cite = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
            "enter $4,400 in line 4a.",
        )
        personal_exemption = dollars(4400)
    elif filing_stat == "married_filing_separately":
        pe_cite = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
            "enter $4,400 in line 4a.",
        )
        personal_exemption = dollars(4400)
    elif filing_stat == "head_of_household":
        pe_cite = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
            "If filing as head of household, enter $6,800\nin line 4a.",
        )
        personal_exemption = dollars(6800)
    else:
        pe_cite = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
            "If married filing a joint return, enter $8,800\nin line 4a.",
        )
        personal_exemption = dollars(8800)

    ma_source_income_raw = fact(
        context,
        "taxpayer.massachusetts_source_income",
        type="money",
        label="Massachusetts source income",
    )
    if ma_source_income_raw is None:
        ma_source_income_raw = semantic_value(
            context,
            "nonresident_ratio_total_income_this_return",
            type="money",
        )
    if ma_source_income_raw is None:
        ma_source_income_raw = semantic_value(
            context,
            "total_5_percent_income",
            type="money",
        )
    total_income_raw = fact(
        context,
        "taxpayer.total_income_all_sources",
        type="money",
        label="Total income from all sources",
    )
    if total_income_raw is None:
        total_income_raw = semantic_value(
            context,
            "nonresident_ratio_total_income",
            type="money",
        )
    ma_source_income = dollars(0)
    if ma_source_income_raw is not None:
        ma_source_income = ma_source_income_raw
    total_income = dollars(0)
    if total_income_raw is not None:
        total_income = total_income_raw

    if total_income > dollars(0) and ma_source_income > dollars(0):
        ratio = ma_source_income / total_income
        apportioned_exemption = personal_exemption * ratio
        if apportioned_exemption < threshold_8000:
            nr_threshold = apportioned_exemption
        else:
            nr_threshold = threshold_8000
    else:
        nr_threshold = threshold_8000

    if res_status == "both_nonresident_and_part_year_resident":
        part_year_income_raw = fact(
            context,
            "taxpayer.massachusetts_gross_income",
            type="money",
            label="Massachusetts gross income",
        )
        part_year_income = dollars(0)
        if part_year_income_raw is not None:
            part_year_income = part_year_income_raw
        if part_year_income > threshold_8000:
            return outcome(
                "must_file",
                reason="Gross income received while a Massachusetts resident exceeded $8,000.",
                evidence=[cite_part_year],
            )
        if (part_year_income + ma_source_income) > threshold_8000 or (
            total_income > threshold_8000 and ma_source_income > dollars(0)
        ):
            return outcome(
                "must_file",
                reason="Combined resident gross income and nonresident Massachusetts source income exceeded the $8,000 filing threshold.",
                evidence=[cite_part_year, cite_nr_1, cite_nr_2, pe_cite],
            )
        if ma_source_income > nr_threshold:
            return outcome(
                "must_file",
                reason="Massachusetts source income received while a nonresident exceeded the filing threshold.",
                evidence=[cite_nr_1, cite_nr_2, pe_cite],
            )
        return outcome(
            "not_required",
            reason="Neither gross income while a resident, combined Massachusetts income, nor Massachusetts source income while a nonresident exceeded the filing thresholds.",
            evidence=[cite_part_year, cite_nr_1, cite_nr_2, pe_cite],
        )

    if ma_source_income > nr_threshold:
        return outcome(
            "must_file",
            reason="Nonresident Massachusetts source income exceeded the lesser of $8,000 or the apportioned personal exemption.",
            evidence=[cite_nr_1, cite_nr_2, pe_cite],
        )
    else:
        return outcome(
            "not_required",
            reason="Nonresident Massachusetts source income did not exceed the filing threshold.",
            evidence=[cite_nr_1, cite_nr_2, pe_cite],
        )
