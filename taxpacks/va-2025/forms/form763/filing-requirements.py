@decision_rule(target="va.form763", kind="filing")
def form763_filing_requirement(context):
    source_rule = instruction(
        "va.source_documents.2025_form_763_instructions.section_0014",
        "Nonresidents of Virginia with income at or above the filing\nthreshold must file if any of their income is from Virginia\nsources.",
    )
    refund_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0014",
        "You\nmust file a return to get a refund.",
    )
    amended_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0009",
        "Amended Return Filing",
    )
    domiciliary_reciprocity_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0015",
        "If you are a nonresident of Virginia who is a resident of\nMaryland, Pennsylvania, or West Virginia and you earn\nsalaries and wages in Virginia, you are exempt from filing a\nVirginia income tax return and paying Virginia income tax if:\n• Your only income from sources in Virginia is from salaries\nand wages; and\n• Your salaries and wages are subject to income taxation\nby Maryland, Pennsylvania, or West Virginia.",
    )
    commuter_reciprocity_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0015",
        "If you are a nonresident of Virginia who commutes daily to\nwork in Virginia from Kentucky or the District of Colum\u00adbia,\nyou do not have to file if:\n• You have no actual place of abode in Virginia at any time\nduring the year;\n• Salaries and wages are your only Virginia source income;\nand\n• Your salaries and wages are subject to income taxation\nby Kentucky or the District of Columbia.",
    )
    reciprocity_763s_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0015",
        "If you meet any of the exceptions above and had Virginia\nwithholding, you may need to file Form 763-S, Virginia Special\nNonresident Claim For Individual Income Tax Withheld to\nclaim your refund.",
    )
    scra_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0015",
        "If you elect a state other than Virginia under SCRA, the\nfollowing two types of income are exempted from Virginia\nindividual income tax:\n•\nA servicemembers’ active duty pay, and\n•\nA spouses’ income from Virginia sources for services\nperformed (such as wages received as an employee).\nThese two types of income will be referred to as “SCRA\nprotected income.”\nIf you had Virginia income tax withheld from your SCRA\nprotected income, you may file Form 763-S, Virginia Special\nNonresident Claim for Individual Income Tax Withheld to\nrequest a refund.",
    )

    is_nonresident = fact(
        context,
        "is_virginia_nonresident",
        type="boolean",
        label="Were you a nonresident of Virginia for 2025 (or reporting Virginia-source income earned while a nonresident)?",
    )
    if not is_nonresident:
        return outcome(
            "not_applicable",
            reason="Form 763 is for nonresidents of Virginia; residents and part-year residents file Form 760 or Form 760PY.",
            evidence=[source_rule],
        )

    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Are you filing an amended 2025 Virginia nonresident return to report federal adjustments or correct a prior return?",
    )
    if is_amended:
        return outcome(
            "must_file",
            reason="An amended Form 763 must be filed to report federal adjustments or correct a previously filed nonresident return.",
            evidence=[amended_cite],
        )

    is_md_pa_wv_resident = fact(
        context,
        "is_md_pa_wv_resident",
        type="boolean",
        label="Are you a resident of Maryland, Pennsylvania, or West Virginia?",
    )
    if is_md_pa_wv_resident:
        only_va_wages = fact(
            context,
            "only_va_income_is_salaries_and_wages",
            type="boolean",
            label="Were salaries and wages your only income from Virginia sources?",
        )
        if only_va_wages:
            wages_taxed_by_home_state = fact(
                context,
                "va_wages_subject_to_residence_state_tax",
                type="boolean",
                label="Were your Virginia salaries and wages subject to income tax in your state of residence?",
            )
            if wages_taxed_by_home_state:
                return outcome(
                    "not_required",
                    reason="Resident of MD, PA, or WV whose only Virginia-source income is salaries and wages subject to income tax in their state of residence is exempt from filing Form 763; use Form 763-S to claim a refund of any Virginia tax withheld in error.",
                    evidence=[domiciliary_reciprocity_cite, reciprocity_763s_cite],
                )

    commutes_ky_dc = fact(
        context,
        "commutes_daily_from_ky_or_dc",
        type="boolean",
        label="Did you commute daily to work in Virginia from Kentucky or the District of Columbia?",
    )
    if commutes_ky_dc:
        had_va_abode = fact(
            context,
            "had_virginia_abode_during_year",
            type="boolean",
            label="Did you have an actual place of abode in Virginia at any time during 2025?",
        )
        if not had_va_abode:
            only_va_wages = fact(
                context,
                "only_va_income_is_salaries_and_wages",
                type="boolean",
                label="Were salaries and wages your only income from Virginia sources?",
            )
            if only_va_wages:
                wages_taxed_by_home_state = fact(
                    context,
                    "va_wages_subject_to_residence_state_tax",
                    type="boolean",
                    label="Were your Virginia salaries and wages subject to income tax in your state of residence?",
                )
                if wages_taxed_by_home_state:
                    return outcome(
                        "not_required",
                        reason="Daily commuter from KY or DC with no actual place of abode in Virginia during 2025 whose only Virginia-source income is salaries and wages subject to tax in KY or DC is exempt from filing Form 763; use Form 763-S to claim a refund of any Virginia tax withheld.",
                        evidence=[commuter_reciprocity_cite, reciprocity_763s_cite],
                    )

    elects_non_va_scra = fact(
        context,
        "elects_non_virginia_state_under_scra",
        type="boolean",
        label="Are you a military servicemember or spouse of a servicemember electing a state other than Virginia for tax purposes under the Servicemembers Civil Relief Act (SCRA)?",
    )
    if elects_non_va_scra:
        has_non_scra_va_income = fact(
            context,
            "has_non_scra_virginia_source_income",
            type="boolean",
            label="Did you have income from Virginia sources other than SCRA-protected active duty military pay or qualifying spouse service income?",
        )
        if not has_non_scra_va_income:
            return outcome(
                "not_required",
                reason="Taxpayer electing a state other than Virginia under SCRA with no Virginia-source income other than SCRA-protected active duty pay or qualifying spouse service income is not required to file Form 763; use Form 763-S to claim a refund of any Virginia tax withheld.",
                evidence=[scra_cite],
            )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing Status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "Married, Filing Separate Returns",
        },
    )

    virginia_source_income = semantic_value(
        context, "nonresident_allocation_total_virginia_sources", type="money", blank="zero"
    )
    vagi = semantic_value(
        context, "nonresident_virginia_adjusted_gross_income", type="money", blank="zero"
    )

    joint_limit = instruction(
        "va.source_documents.2025_form_763_instructions.section_0014",
        "combined VAGI is less than.....................$23,900",
    )
    single_limit = instruction(
        "va.source_documents.2025_form_763_instructions.section_0014",
        "Single and your VAGI is less than...........$11,950",
    )
    no_income_limit = instruction(
        "va.source_documents.2025_form_763_instructions.section_0014",
        "any source and your VAGI is less than..$11,950",
    )
    separate_limit = instruction(
        "va.source_documents.2025_form_763_instructions.section_0014",
        "forms) and your VAGI is less than...........$11,950",
    )

    is_joint = filing_status == "married_filing_jointly" or filing_status == "2"

    if virginia_source_income > dollars(0):
        if is_joint:
            if vagi >= dollars(23900):
                return outcome(
                    "must_file",
                    reason="Nonresident with non-exempt Virginia source income and combined VAGI at or above the $23,900 joint filing threshold.",
                    evidence=[source_rule, joint_limit],
                )
        else:
            if vagi >= dollars(11950):
                return outcome(
                    "must_file",
                    reason="Nonresident with non-exempt Virginia source income and VAGI at or above the $11,950 filing threshold.",
                    evidence=[source_rule, single_limit, no_income_limit, separate_limit],
                )

    elect_refund = fact(
        context,
        "elect_file_for_refund",
        type="boolean",
        label="Are you filing to claim a refund of Virginia income tax withheld or estimated tax paid?",
    )
    if elect_refund:
        return outcome(
            "must_file",
            reason="Not otherwise required to file Form 763, but a return must be filed to get a refund of Virginia tax withheld or estimated tax paid.",
            evidence=[source_rule, refund_cite],
        )
    if virginia_source_income <= dollars(0):
        return outcome(
            "not_required",
            reason="Nonresident with no income from Virginia sources and no refund being claimed is not required to file Form 763.",
            evidence=[source_rule],
        )
    if is_joint:
        return outcome(
            "not_required",
            reason="Married filing jointly with combined VAGI below the $23,900 filing threshold and no refund being claimed.",
            evidence=[source_rule, joint_limit],
        )
    return outcome(
        "not_required",
        reason="VAGI is below the $11,950 filing threshold for this filing status and no refund is being claimed.",
        evidence=[source_rule, single_limit, no_income_limit, separate_limit],
    )
