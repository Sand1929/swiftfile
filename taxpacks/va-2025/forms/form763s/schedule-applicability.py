@decision_rule(target="va.form763s", kind="schedule")
def form_763s(context):
    title_instr = instruction(
        "va.source_documents.2025_form_763_s.section_0001",
        "763-S Virginia Special Nonresident Claim\nFor Individual Income Tax Withheld 2025",
    )
    step_1_instr = instruction(
        "va.source_documents.2025_form_763_s.section_0002",
        "Review categories 1 - 4 below and enter the category number for which you are claiming an exemption.",
    )
    step_2_instr = instruction(
        "va.source_documents.2025_form_763_s.section_0003",
        "STEP II - Enter amount of Virginia Tax withheld requested to be refunded:",
    )

    category_number = fact(
        context,
        "exemption.category_number",
        type="whole_number",
        label="Review categories 1 - 4 below and enter the category number for which you are claiming an exemption.",
    )
    if category_number is None or category_number < 1 or category_number > 4:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not claiming a valid exemption category (categories 1 - 4).",
            evidence=[step_1_instr],
        )

    form_760_vagi = semantic_value(
        context,
        "virginia_adjusted_gross_income",
        type="money",
    )
    form_760py_vagi = semantic_value(
        context,
        "part_year_virginia_adjusted_gross_income",
        type="money",
    )
    form_763_vagi = semantic_value(
        context,
        "nonresident_virginia_adjusted_gross_income",
        type="money",
    )
    form_763_va_sources = semantic_value(
        context,
        "nonresident_allocation_total_virginia_sources",
        type="money",
        blank="zero",
    )

    is_va_resident = fact(
        context,
        "is_virginia_resident",
        type="boolean",
        label="Were you a full-year Virginia resident for 2025 (or a part-year resident with all income from Virginia sources or received while a Virginia resident)?",
    )
    is_part_year_va_resident = fact(
        context,
        "is_part_year_resident",
        type="boolean",
        label="Were you a part-year resident of Virginia during the taxable year?",
    )
    has_non_exempt_va_income = fact(
        context,
        "has_non_exempt_virginia_source_income",
        type="boolean",
        label="Did you have non-exempt income from Virginia sources?",
    )
    required_to_file_va_return = fact(
        context,
        "required_to_file_virginia_return",
        type="boolean",
        label="Are you otherwise required to file a Virginia individual income tax return (Form 760, Form 760PY, or Form 763)?",
    )

    if (
        form_760_vagi is not None
        or form_760py_vagi is not None
        or form_763_vagi is not None
        or form_763_va_sources > dollars(0)
        or is_va_resident is True
        or is_part_year_va_resident is True
        or has_non_exempt_va_income is True
        or required_to_file_va_return is True
    ):
        return outcome(
            "not_applicable",
            reason="Taxpayer has non-exempt Virginia-source income or is otherwise required to file a Virginia individual income tax return (Form 760, Form 760PY, or Form 763).",
            evidence=[title_instr, step_1_instr],
        )

    requested_refund = fact(
        context,
        "refund.requested_amount",
        type="money",
        label="STEP II - Enter amount of Virginia Tax withheld requested to be refunded: If amended, enter the full refund amount as it should have been reported on the original return. You must provide copies of your withholding statements.",
    )
    if requested_refund is None or requested_refund <= dollars(0):
        return outcome(
            "not_applicable",
            reason="No refund of Virginia tax withheld is being requested.",
            evidence=[step_1_instr, step_2_instr],
        )

    if category_number == 1:
        cat_1_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0002",
            "1\nCommuter State Exemption: I declare that during the taxable year shown above I commuted on a\ndaily basis from my place of residence to work in Virginia. My only income from sources within Virginia\nwas from wages and salaries, which are subject to taxation by the state or district checked below. I did\nnot live in nor was I a domiciliary or legal resident of Virginia at any time.\n\nCheck One:\nDistrict of Columbia\nKentucky",
        )
        commuter_state = choice(
            context,
            "commuter_state_exemption.state",
            label="1 Commuter State Exemption: Check One",
            options={
                "DC": "District of Columbia",
                "KY": "Kentucky",
            },
        )
        if commuter_state != "DC" and commuter_state != "KY":
            return outcome(
                "not_applicable",
                reason="Category 1 (Commuter State Exemption) requires selecting District of Columbia (DC) or Kentucky (KY).",
                evidence=[step_1_instr, cat_1_instr],
            )

        commutes_daily = fact(
            context,
            "commutes_daily_from_ky_or_dc",
            type="boolean",
            label="Did you commute daily to work in Virginia from Kentucky or the District of Columbia?",
        )
        only_va_wages = fact(
            context,
            "only_va_income_is_salaries_and_wages",
            type="boolean",
            label="Were salaries and wages your only income from Virginia sources?",
        )
        wages_taxed_in_residence_state = fact(
            context,
            "va_wages_subject_to_residence_state_tax",
            type="boolean",
            label="Were your Virginia salaries and wages subject to income tax in your state of residence?",
        )
        had_va_abode = fact(
            context,
            "had_virginia_abode_during_year",
            type="boolean",
            label="Did you have an actual place of abode in Virginia at any time during 2025?",
        )
        if (
            commutes_daily is not True
            or only_va_wages is not True
            or wages_taxed_in_residence_state is not True
            or had_va_abode is True
        ):
            return outcome(
                "not_applicable",
                reason="Taxpayer does not meet the Category 1 (Commuter State Exemption) eligibility requirements.",
                evidence=[step_1_instr, cat_1_instr],
            )

        return outcome(
            "required",
            reason="Taxpayer meets Category 1 (Commuter State Exemption) eligibility requirements and is requesting a refund of Virginia tax withheld.",
            evidence=[step_1_instr, cat_1_instr, step_2_instr],
        )

    if category_number == 2:
        cat_2_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0002",
            "2\nDomiciliary State Exemption: I declare that during the taxable year shown above I was a domiciliary\nor legal resident of the state checked below. My only income from sources within Virginia was from\nwages and salaries, which are subject to taxation by the state checked below. I am not an actual\nresident of Virginia and I did not maintain a place of abode in Virginia for a total of more than 183 days.",
        )
        cat_2_states_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0002",
            "Check One:\nMaryland\nPennsylvania\nWest Virginia",
        )
        domiciliary_state = choice(
            context,
            "domiciliary_state_exemption.state",
            label="2 Domiciliary State Exemption: Check One",
            options={
                "Maryland": "Maryland",
                "Pennsylvania": "Pennsylvania",
                "West Virginia": "West Virginia",
            },
        )
        if (
            domiciliary_state != "Maryland"
            and domiciliary_state != "Pennsylvania"
            and domiciliary_state != "West Virginia"
        ):
            return outcome(
                "not_applicable",
                reason="Category 2 (Domiciliary State Exemption) requires selecting Maryland, Pennsylvania, or West Virginia.",
                evidence=[step_1_instr, cat_2_instr, cat_2_states_instr],
            )

        is_md_pa_wv = fact(
            context,
            "is_md_pa_wv_resident",
            type="boolean",
            label="Are you a resident of Maryland, Pennsylvania, or West Virginia?",
        )
        only_va_wages = fact(
            context,
            "only_va_income_is_salaries_and_wages",
            type="boolean",
            label="Were salaries and wages your only income from Virginia sources?",
        )
        wages_taxed_in_residence_state = fact(
            context,
            "va_wages_subject_to_residence_state_tax",
            type="boolean",
            label="Were your Virginia salaries and wages subject to income tax in your state of residence?",
        )
        is_actual_va_resident = fact(
            context,
            "is_actual_virginia_resident",
            type="boolean",
            label="Were you an actual resident of Virginia during 2025?",
        )
        maintained_va_abode_over_183_days = fact(
            context,
            "maintained_virginia_abode_more_than_183_days",
            type="boolean",
            label="Did you maintain a place of abode in Virginia for a total of more than 183 days during 2025?",
        )
        if (
            is_md_pa_wv is not True
            or only_va_wages is not True
            or wages_taxed_in_residence_state is not True
            or is_actual_va_resident is True
            or maintained_va_abode_over_183_days is True
        ):
            return outcome(
                "not_applicable",
                reason="Taxpayer does not meet the Category 2 (Domiciliary State Exemption) eligibility requirements.",
                evidence=[title_instr, step_1_instr, cat_2_instr, cat_2_states_instr],
            )

        return outcome(
            "required",
            reason="Taxpayer meets Category 2 (Domiciliary State Exemption) eligibility requirements and is requesting a refund of Virginia tax withheld.",
            evidence=[step_1_instr, cat_2_instr, cat_2_states_instr, step_2_instr],
        )

    valid_non_va_state_codes = (
        "AK", "ak", "Ak", "aK",
        "AL", "al", "Al", "aL",
        "AR", "ar", "Ar", "aR",
        "AZ", "az", "Az", "aZ",
        "CA", "ca", "Ca", "cA",
        "CO", "co", "Co", "cO",
        "CT", "ct", "Ct", "cT",
        "DE", "de", "De", "dE",
        "DC", "dc", "Dc", "dC",
        "FL", "fl", "Fl", "fL",
        "GA", "ga", "Ga", "gA",
        "HI", "hi", "Hi", "hI",
        "IA", "ia", "Ia", "iA",
        "ID", "id", "Id", "iD",
        "IL", "il", "Il", "iL",
        "IN", "in", "In", "iN",
        "KS", "ks", "Ks", "kS",
        "KY", "ky", "Ky", "kY",
        "LA", "la", "La", "lA",
        "MA", "ma", "Ma", "mA",
        "MD", "md", "Md", "mD",
        "ME", "me", "Me", "mE",
        "MI", "mi", "Mi", "mI",
        "MN", "mn", "Mn", "mN",
        "MO", "mo", "Mo", "mO",
        "MS", "ms", "Ms", "mS",
        "MT", "mt", "Mt", "mT",
        "NC", "nc", "Nc", "nC",
        "ND", "nd", "Nd", "nD",
        "NE", "ne", "Ne", "nE",
        "NH", "nh", "Nh", "nH",
        "NJ", "nj", "Nj", "nJ",
        "NM", "nm", "Nm", "nM",
        "NV", "nv", "Nv", "nV",
        "NY", "ny", "Ny", "nY",
        "OH", "oh", "Oh", "oH",
        "OK", "ok", "Ok", "oK",
        "OR", "or", "Or", "oR",
        "PA", "pa", "Pa", "pA",
        "RI", "ri", "Ri", "rI",
        "SC", "sc", "Sc", "sC",
        "SD", "sd", "Sd", "sD",
        "TN", "tn", "Tn", "tN",
        "TX", "tx", "Tx", "tX",
        "UT", "ut", "Ut", "uT",
        "VT", "vt", "Vt", "vT",
        "WA", "wa", "Wa", "wA",
        "WI", "wi", "Wi", "wI",
        "WV", "wv", "Wv", "wV",
        "WY", "wy", "Wy", "wY",
        "AS", "as", "As", "aS",
        "GU", "gu", "Gu", "gU",
        "MP", "mp", "Mp", "mP",
        "PR", "pr", "Pr", "pR",
        "VI", "vi", "Vi", "vI",
    )

    if category_number == 3:
        cat_3_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0002",
            "3\nMilitary Spouse Exemption: Complete the second page of this form first to provide information\nregarding your eligibility for this exemption. I declare that, for at least one day of the taxable year, I was\nmarried to a servicemember spouse serving in compliance with military orders, and my income from\nVirginia was solely income for service performed in Virginia. You may elect to use any of the following\nas your residence for tax purposes: (1) The residence or domicile of your servicemember spouse, (2)\nyour residence or domicile, or (3) The permanent duty station of your servicemember spouse. If you\nare claiming this exemption, enter the 2 letter state abbreviation for the state you are electing",
        )
        mil_service_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0012",
            "Was your spouse in active military service for the taxable year in question?",
        )
        mil_discharge_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0012",
            "If your spouse was discharged from full-time military service, what was\nthe date your spouse left the service?",
        )
        mil_marriage_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0012",
            "Where and when were you and your spouse married?",
        )
        mil_state_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0012",
            "Please enter the 2 letter state abbreviation for the state you are electing (Enter here\nand on Line 3 on the first page of this return)",
        )
        mil_va_income_instr = instruction(
            "va.source_documents.2025_form_763_s.section_0013",
            "You have Virginia income other than for services performed in Virginia.",
        )

        spouse_active_service = choice(
            context,
            "spouse_military_service.active_service_indicator",
            label="1. Was your spouse in active military service for the taxable year in question?",
            options={
                "no": "No",
                "yes": "Yes",
            },
        )
        spouse_discharge_date = fact(
            context,
            "spouse_military_service.discharge_date",
            type="date",
            label="a. If your spouse was discharged from full-time military service, what was the date your spouse left the service?",
        )
        discharged_in_tax_year = (
            spouse_discharge_date is not None
            and date("2025-01-01") <= spouse_discharge_date <= date("2025-12-31")
        )
        if spouse_active_service != "yes" and not discharged_in_tax_year:
            return outcome(
                "not_applicable",
                reason="Category 3 (Military Spouse Exemption) requires the spouse to have been in active military service during the taxable year.",
                evidence=[title_instr, step_1_instr, cat_3_instr, mil_service_instr, mil_discharge_instr],
            )

        married_during_2025 = fact(
            context,
            "married_to_servicemember_during_2025",
            type="boolean",
            label="Were you married to a servicemember spouse serving in compliance with military orders for at least one day of 2025?",
        )
        marriage_date = fact(
            context,
            "marriage.date",
            type="date",
            label="Where and when were you and your spouse married? MM/DD/YYYY",
        )
        married_after_tax_year = (
            marriage_date is not None
            and marriage_date > date("2025-12-31")
        )
        if married_during_2025 is not True or married_after_tax_year:
            return outcome(
                "not_applicable",
                reason="Category 3 (Military Spouse Exemption) requires the taxpayer to have been married to the servicemember spouse for at least one day of 2025.",
                evidence=[title_instr, step_1_instr, cat_3_instr, mil_marriage_instr],
            )

        elected_state = fact(
            context,
            "military_spouse_qualification.elected_state",
            type="text",
            label="Please enter the 2 letter state abbreviation for the state you are electing (Enter here and on Line 3 on the first page of this return)",
        )

        if elected_state not in valid_non_va_state_codes:
            return outcome(
                "not_applicable",
                reason="Category 3 (Military Spouse Exemption) requires electing a non-blank 2-letter state abbreviation other than VA.",
                evidence=[step_1_instr, cat_3_instr, mil_state_instr],
            )

        has_non_scra_va_income = fact(
            context,
            "has_non_scra_virginia_source_income",
            type="boolean",
            label="Did you have income from Virginia sources other than SCRA-protected active duty military pay or qualifying spouse service income?",
        )
        if has_non_scra_va_income is True:
            return outcome(
                "not_applicable",
                reason="Category 3 (Military Spouse Exemption) is not applicable when the spouse has Virginia-source income other than qualifying service income.",
                evidence=[step_1_instr, cat_3_instr, mil_va_income_instr],
            )

        return outcome(
            "required",
            reason="Taxpayer meets Category 3 (Military Spouse Exemption) eligibility requirements and is requesting a refund of Virginia tax withheld.",
            evidence=[step_1_instr, cat_3_instr, mil_service_instr, mil_state_instr, step_2_instr],
        )

    cat_4_instr = instruction(
        "va.source_documents.2025_form_763_s.section_0002",
        "4\nTax Withheld in Error by Employer: I declare that during the taxable year shown above I was not a\ndomiciliary or legal resident of Virginia at any time. I did not perform any services in Virginia and the\nVirginia tax was erroneously withheld from salary and wages paid to me by my employer.\nEnter the 2 letter state abbreviation for your domiciliary or legal state of residency",
    )
    domiciliary_or_legal_state = fact(
        context,
        "taxpayer.domiciliary_or_legal_state_of_residency",
        type="text",
        label="4 Tax Withheld in Error by Employer: Enter the 2 letter state abbreviation for your domiciliary or legal state of residency",
    )
    if domiciliary_or_legal_state not in valid_non_va_state_codes:
        return outcome(
            "not_applicable",
            reason="Category 4 (Tax Withheld in Error by Employer) requires a valid 2-letter non-VA state or territory abbreviation for domiciliary or legal state of residency.",
            evidence=[step_1_instr, cat_4_instr],
        )

    performed_services_in_va = fact(
        context,
        "performed_services_in_virginia",
        type="boolean",
        label="Did you perform any services in Virginia during 2025?",
    )
    tax_withheld_in_error = fact(
        context,
        "virginia_tax_erroneously_withheld_by_employer",
        type="boolean",
        label="Was Virginia income tax erroneously withheld from salary and wages paid to you by your employer?",
    )
    if performed_services_in_va is True or tax_withheld_in_error is not True:
        return outcome(
            "not_applicable",
            reason="Category 4 (Tax Withheld in Error by Employer) requires that the taxpayer performed no services in Virginia during 2025 and that Virginia income tax was erroneously withheld from salary and wages paid by their employer.",
            evidence=[title_instr, step_1_instr, cat_4_instr],
        )

    return outcome(
        "required",
        reason="Taxpayer meets Category 4 (Tax Withheld in Error by Employer) eligibility requirements and is requesting a refund of Virginia tax withheld.",
        evidence=[step_1_instr, cat_4_instr, step_2_instr],
    )
