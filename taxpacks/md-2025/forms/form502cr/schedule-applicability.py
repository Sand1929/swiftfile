@decision_rule(target="md.form502cr", kind="schedule")
def form_502cr_decision(context):
    other_state_tax = fact(context, "other_state_and_local_tax_liability", type="money", label="Other state and local tax liability")
    fed_cdcc = fact(context, "federal_child_and_dependent_care_credit", type="money", label="Federal child and dependent care credit")
    teacher_a = fact(context, "quality_teacher_tuition_paid.taxpayer_a", type="money", label="Quality teacher tuition paid - Taxpayer A")
    teacher_b = fact(context, "quality_teacher_tuition_paid.taxpayer_b", type="money", label="Quality teacher tuition paid - Taxpayer B")
    ltc_1 = fact(context, "ltc_insured_premium_paid.insured_1", type="money", label="Long-term care premium paid - Insured 1")
    easement_a = fact(context, "easement_conveyance_amount_and_carryover.taxpayer_a", type="money", label="Easement conveyance amount - Taxpayer A")
    easement_b = fact(context, "easement_conveyance_amount_and_carryover.taxpayer_b", type="money", label="Easement conveyance amount - Taxpayer B")
    venison = fact(context, "venison_donation_deer_count", type="whole_number", label="Number of deer donated")
    citc = fact(context, "citc_approved_contributions", type="money", label="CITC approved contributions")
    endow = fact(context, "endow_maryland_approved_donation", type="money", label="Endow Maryland approved donation")
    phys_prec = fact(context, "physician_preceptorship_credit", type="money", label="Physician preceptorship credit")
    np_prec = fact(context, "nurse_practitioner_preceptorship_credit", type="money", label="Nurse practitioner preceptorship credit")
    pa_prec = fact(context, "physician_assistant_preceptorship_credit", type="money", label="Physician assistant preceptorship credit")
    indep = fact(context, "independent_living_tax_credit", type="money", label="Independent living tax credit")
    hbcu = fact(context, "hbcu_endowments_tax_credit", type="money", label="HBCU endowments tax credit")
    ctc_kids = fact(context, "child_tax_credit_qualifying_children_count", type="whole_number", label="Number of qualifying children for Maryland Child Tax Credit")
    nonresident = fact(context, "is_nonresident", type="boolean", label="Are you a nonresident of Maryland (or part-year resident with Maryland-source income while a nonresident)?")
    sl_credit = fact(context, "mhec_certified_student_loan_debt_relief_credit", type="money", label="MHEC certified student loan debt relief tax credit")
    irc1341 = fact(context, "irc_section_1341_repayment_credit", type="money", label="IRC Section 1341 repayment credit")
    pte_credit = fact(context, "pte_tax_paid_credit", type="money", label="Pass-through entity tax paid credit")
    cat_comp = fact(context, "catalytic_revitalization_completed_projects_credit", type="money", label="Catalytic revitalization completed projects credit")
    cat_phased = fact(context, "catalytic_revitalization_phased_projects_credit", type="money", label="Catalytic revitalization phased projects credit")
    historic = semantic_value(context, "total_credit_amount_less_recaptures", type="money")
    recapture_credit = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recapture of Student Loan Debt Relief Tax Credit for 2022 (See Instructions). Enter this amount on Line 21a of Form 502, Line 32c of Form 505, or Line 33a of Form 515",
    )

    fagi = fact(context, "federal_adjusted_gross_income", type="money", label="Adjusted gross income from your federal return.")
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
    tp_65 = fact(context, "exemption_age_65_or_over_taxpayer", type="boolean", label="Taxpayer is 65 or over")
    if tp_65 is None:
        tp_dob = fact(context, "taxpayer_date_of_birth", type="date", label="Taxpayer date of birth")
        tp_65 = tp_dob is not None and tp_dob <= date("1961-01-01")
    sp_65 = fact(context, "exemption_age_65_or_over_spouse", type="boolean", label="Spouse is 65 or over")
    if sp_65 is None and status == "married_filing_jointly":
        sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse date of birth")
        sp_65 = sp_dob is not None and sp_dob <= date("1961-01-01")
    senior_limit = (
        dollars(150000)
        if status in ("married_filing_jointly", "qualifying_surviving_spouse", "head_of_household")
        else dollars(100000)
    )
    has_senior_credit = (
        fagi is not None
        and fagi <= senior_limit
        and (bool(tp_65) or (status == "married_filing_jointly" and bool(sp_65)))
    )

    has_any_credit = (
        (other_state_tax is not None and other_state_tax > dollars(0))
        or (fed_cdcc is not None and fed_cdcc > dollars(0))
        or (teacher_a is not None and teacher_a > dollars(0))
        or (teacher_b is not None and teacher_b > dollars(0))
        or (ltc_1 is not None and ltc_1 > dollars(0))
        or (easement_a is not None and easement_a > dollars(0))
        or (easement_b is not None and easement_b > dollars(0))
        or (venison is not None and venison > 0)
        or (citc is not None and citc > dollars(0))
        or (endow is not None and endow > dollars(0))
        or (phys_prec is not None and phys_prec > dollars(0))
        or (np_prec is not None and np_prec > dollars(0))
        or (pa_prec is not None and pa_prec > dollars(0))
        or (indep is not None and indep > dollars(0))
        or (hbcu is not None and hbcu > dollars(0))
        or (not nonresident and ctc_kids is not None and ctc_kids > 0 and fagi is not None and fagi <= dollars(24000))
        or (sl_credit is not None and sl_credit > dollars(0))
        or (irc1341 is not None and irc1341 > dollars(0))
        or (pte_credit is not None and pte_credit > dollars(0))
        or (cat_comp is not None and cat_comp > dollars(0))
        or (cat_phased is not None and cat_phased > dollars(0))
        or (historic is not None and historic > dollars(0))
        or (recapture_credit is not None and recapture_credit > dollars(0))
        or has_senior_credit
    )

    if has_any_credit:
        return outcome(
            "required",
            reason="Form 502CR is required to claim personal income tax credits or report credit recapture.",
            evidence=[
                instruction(
                    "md.source_documents.2025_form_502cr.section_0002",
                    "Purpose of Form. Form 502CR is used to claim personal\nincome tax credits for individuals (including resident fiducia-\nries).",
                ),
                instruction(
                    "md.source_documents.2025_form_502cr.section_0002",
                    "Form 502CR must be attached to the annual return (Form\n502, 504, 505, or 515).",
                ),
                instruction(
                    "md.source_documents.2025_form_502cr.section_0023",
                    "• YOUR federal adjusted gross income is 24,000 or\nless; and",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="No personal income tax credits or credit recaptures are claimed on Form 502CR.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502cr.section_0002",
                "Purpose of Form. Form 502CR is used to claim personal\nincome tax credits for individuals (including resident fiducia-\nries).",
            )
        ],
    )
