@decision_rule(target="ma.schedulehccs", kind="schedule")
def schedulehccs_filing_requirement(context):
    hccs_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "If you (and/or your spouse if married filing jointly)\n"
        "had health insurance from more than two in sur-\n"
        "ance carriers, fill out Schedule HC-CS, Health Care\n"
        "Continuation Sheet.",
    )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if is_full_year_resident:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
        taxpayer_under_18 = fact(
            context,
            "taxpayer.is_under_age_18",
            type="boolean",
            label="Were you under age 18 on December 31, 2025?",
        )
        is_mfj = status == "married_filing_jointly"
        if is_mfj:
            spouse_under_18 = fact(
                context,
                "spouse.is_under_age_18",
                type="boolean",
                label="Was your spouse under age 18 on December 31, 2025?",
            )
        else:
            spouse_under_18 = True
    else:
        part_year_rule = instruction(
            "ma.source_documents.2025_schedule_hc_instructions.section_0006",
            "Part-year residents. If you moved into Massa-\n"
            "chusetts during 2025, the mandate to obtain and\n"
            "maintain health insurance applies to you begin-\n"
            "ning on the first day of the third month following\n"
            "the month you became domiciled in (a resident of)\n"
            "Massachusetts.",
        )

        residency = choice(
            context,
            "residency_status",
            label="Massachusetts residency status",
            options={
                "nonresident": "Nonresident",
                "part_year_resident": "Part-year resident",
                "both_nonresident_and_part_year_resident": "Both nonresident and part-year resident",
                "nonresident_composite_return": "Nonresident composite return",
            },
        )
        if residency == "nonresident" or residency == "nonresident_composite_return":
            return outcome(
                "not_applicable",
                reason="Schedule HC-CS is not applicable because nonresidents are not subject to the Massachusetts health care mandate or Schedule HC.",
                evidence=[part_year_rule, hccs_rule],
            )

        less_than_three_months = fact(
            context,
            "taxpayer.part_year_resident_less_than_three_months",
            type="boolean",
            label="Were you a resident of Massachusetts for less than three full months?",
        )
        if less_than_three_months:
            return outcome(
                "not_applicable",
                reason="Schedule HC-CS is not applicable because part-year residents who lived in Massachusetts for less than three full months are not required to file Schedule HC.",
                evidence=[part_year_rule, hccs_rule],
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
            },
        )
        taxpayer_under_18 = fact(
            context,
            "taxpayer.is_under_age_18",
            type="boolean",
            label="Were you under age 18 on December 31, 2025?",
        )
        is_mfj = status == "married_filing_jointly"
        if is_mfj:
            spouse_under_18 = fact(
                context,
                "spouse.is_under_age_18",
                type="boolean",
                label="Was your spouse under age 18 on December 31, 2025?",
            )
        else:
            spouse_under_18 = True

    taxpayer_eligible = not taxpayer_under_18
    spouse_eligible = is_mfj and not spouse_under_18

    age_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0006",
        "Turning 18. If you turned 18 during 2025, the\n"
        "mandate to maintain and obtain health insurance\n"
        "applies to you beginning on the first day of the\n"
        "third month following the month of your birthday.",
    )

    if not taxpayer_eligible and not spouse_eligible:
        return outcome(
            "not_applicable",
            reason="Schedule HC-CS is not applicable because no eligible adult (age 18 or older) is required to complete Schedule HC.",
            evidence=[age_18_rule, hccs_rule],
        )

    mandate_dob_cutoff = date("2007-10-01")

    if taxpayer_eligible:
        taxpayer_dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Taxpayer's date of birth",
        )
        if taxpayer_dob is not None and taxpayer_dob >= mandate_dob_cutoff:
            taxpayer_eligible = False

    if spouse_eligible:
        spouse_dob = fact(
            context,
            "spouse_date_of_birth",
            type="date",
            label="Spouse's date of birth",
        )
        if spouse_dob is not None and spouse_dob >= mandate_dob_cutoff:
            spouse_eligible = False

    if not taxpayer_eligible and not spouse_eligible:
        return outcome(
            "not_applicable",
            reason="Schedule HC-CS is not applicable because no eligible adult was subject to the Massachusetts health care mandate in 2025.",
            evidence=[age_18_rule, hccs_rule],
        )

    line_3_4_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "If you indicated in line 3 that you were enrolled\n"
        "in a health insurance plan that met the Minimum\n"
        "Creditable Coverage requirements for all or part of\n"
        "2025, you must now fill in the oval that matches\n"
        "your plan.",
    )
    lines_4f_4g_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "Lines 4f and 4g. Complete only if you filled in\n"
        "oval(s) in line(s) 4a or 4e. Enter information in\n"
        "lines 4f and 4g on up to two insurance carriers\n"
        "each, if you (and/or your spouse if married filing\n"
        "jointly) were covered by multiple insurers in 2025.",
    )

    has_reportable_mcc_plan = False

    if taxpayer_eligible:
        taxpayer_period = choice(
            context,
            "taxpayer_mcc_enrolled_period",
            label="Were you enrolled in a health insurance plan that met Minimum Creditable Coverage (MCC) requirements in 2025?",
            options={
                "full_year": "Full-year MCC",
                "part_year": "Part-year MCC",
                "none": "None",
            },
        )
        if taxpayer_period == "full_year" or taxpayer_period == "part_year":
            taxpayer_private = fact(
                context,
                "taxpayer_enrolled_mcc_private_insurance",
                type="boolean",
                label="Were you enrolled in private health insurance, including ConnectorCare (Schedule HC, line 4a)?",
            )
            if taxpayer_private:
                has_reportable_mcc_plan = True
            else:
                taxpayer_other = fact(
                    context,
                    "taxpayer_enrolled_mcc_other",
                    type="boolean",
                    label="Were you enrolled in another government health coverage program reportable on Schedule HC, line 4e?",
                )
                if taxpayer_other:
                    has_reportable_mcc_plan = True

    if not has_reportable_mcc_plan and spouse_eligible:
        spouse_period = choice(
            context,
            "spouse_mcc_enrolled_period",
            label="Was your spouse enrolled in a health insurance plan that met Minimum Creditable Coverage (MCC) requirements in 2025?",
            options={
                "full_year": "Full-year MCC",
                "part_year": "Part-year MCC",
                "none": "None",
            },
        )
        if spouse_period == "full_year" or spouse_period == "part_year":
            spouse_private = fact(
                context,
                "spouse_enrolled_mcc_private_insurance",
                type="boolean",
                label="Was your spouse enrolled in private health insurance, including ConnectorCare (Schedule HC, line 4a)?",
            )
            if spouse_private:
                has_reportable_mcc_plan = True
            else:
                spouse_other = fact(
                    context,
                    "spouse_enrolled_mcc_other",
                    type="boolean",
                    label="Was your spouse enrolled in another government health coverage program reportable on Schedule HC, line 4e?",
                )
                if spouse_other:
                    has_reportable_mcc_plan = True

    if not has_reportable_mcc_plan:
        return outcome(
            "not_applicable",
            reason="Schedule HC-CS is not applicable because no eligible adult was enrolled in private insurance (line 4a) or another reportable MCC program (line 4e) requiring entries on lines 4f or 4g.",
            evidence=[line_3_4_rule, lines_4f_4g_rule, hccs_rule],
        )

    had_more_than_two_carriers = fact(
        context,
        "taxpayer.had_more_than_two_health_insurance_carriers",
        type="boolean",
        label="Did you (or your spouse, if married filing jointly and eligible) individually have more than two private health insurance companies or reportable MCC carriers for lines 4f/4g in 2025?",
    )

    if had_more_than_two_carriers:
        return outcome(
            "required",
            reason="Schedule HC-CS is required because an eligible adult had reportable MCC health insurance from more than two insurance carriers in 2025.",
            evidence=[lines_4f_4g_rule, hccs_rule],
        )

    return outcome(
        "not_applicable",
        reason="Schedule HC-CS is not applicable because neither you nor your spouse (if married filing jointly and eligible) individually had more than two reportable MCC insurance carriers in 2025.",
        evidence=[lines_4f_4g_rule, hccs_rule],
    )
