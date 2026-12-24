@decision_rule(target="federal.schedule1a", kind="schedule")
def schedule_1a_filing_requirement(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )

    car_interest_a = (fact(
        context,
        "federal.schedule1a.line_22a_iii",
        type="money",
        label="Applicable passenger vehicle a Interest for this loan: (iii) Schedule 1-A",
    ) or dollars(0))
    car_interest_b = (fact(
        context,
        "federal.schedule1a.line_22b_iii",
        type="money",
        label="Applicable passenger vehicle b Interest for this loan: (iii) Schedule 1-A",
    ) or dollars(0))
    has_car_loan_interest = (car_interest_a > dollars(0)) or (car_interest_b > dollars(0))

    if status == "married_filing_separately":
        if has_car_loan_interest:
            return outcome(
                "required",
                reason="Schedule 1-A is required to report the deduction for qualified passenger vehicle loan interest.",
                evidence=[
                    instruction(
                        "federal.source_documents.i1040gi.section_0001",
                        "Use Schedule 1-A to report additional deductions that can’t be entered directly on Form 1040, 1040-SR, or 1040-NR.",
                    ),
                    instruction(
                        "federal.source_documents.i1040gi.section_0012",
                        "Fill out Schedule 1-A, Part IV, only if you paid or accrued QPVLI in 2025.",
                    ),
                ],
            )
        else:
            return outcome(
                "not_applicable",
                reason="Married filing separately taxpayers cannot claim deductions for qualified tips, qualified overtime, or the enhanced deduction for seniors, and no qualified vehicle loan interest was reported.",
                evidence=[
                    instruction(
                        "federal.source_documents.i1040gi.section_0003",
                        "If you are married, you must file a joint return with your spouse to claim this deduction.",
                    )
                ],
            )

    multiple_tips = fact(
        context,
        "federal.schedule1a.tips_from_more_than_one_employer",
        type="boolean",
        label="Did you and/or your spouse receive qualified tips as employees from more than one employer?",
    )
    has_multi_tips = False
    if multiple_tips:
        emp_tips = (
            (fact(context, "federal.schedule1a.tips_worksheet.employer_a.w2_tips", type="money", label="Employer A: qualified tips reported on Form W-2 or on Form(s) 4070") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_a.form_4137_tips", type="money", label="Employer A: qualified tips reported on Form 4137, column 1(c)") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_b.w2_tips", type="money", label="Employer B: qualified tips reported on Form W-2 or on Form(s) 4070") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_b.form_4137_tips", type="money", label="Employer B: qualified tips reported on Form 4137, column 1(c)") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_c.w2_tips", type="money", label="Employer C: qualified tips reported on Form W-2 or on Form(s) 4070") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_c.form_4137_tips", type="money", label="Employer C: qualified tips reported on Form 4137, column 1(c)") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_d.w2_tips", type="money", label="Employer D: qualified tips reported on Form W-2 or on Form(s) 4070") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_d.form_4137_tips", type="money", label="Employer D: qualified tips reported on Form 4137, column 1(c)") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_e.w2_tips", type="money", label="Employer E: qualified tips reported on Form W-2 or on Form(s) 4070") or dollars(0))
            + (fact(context, "federal.schedule1a.tips_worksheet.employer_e.form_4137_tips", type="money", label="Employer E: qualified tips reported on Form 4137, column 1(c)") or dollars(0))
        )
        if emp_tips > dollars(0):
            has_multi_tips = True
    tips_4a = (fact(
        context,
        "federal.schedule1a.line_4a",
        type="money",
        label="Enter qualified tips included on Form W-2, box 7, but see the instructions if Form W-2, box 5 is more than $176,100 or you received tips that are not subject to social security and Medicare taxes",
    ) or dollars(0))
    tips_4b = (fact(
        context,
        "federal.schedule1a.line_4b",
        type="money",
        label="Qualified tips included on Form 4137, line 1, row A, column (c). If Form 4137 is not filed, enter -0-",
    ) or dollars(0))
    tips_5 = (fact(
        context,
        "federal.schedule1a.line_5",
        type="money",
        label="Qualified tips received in the course of a trade or business. Qualified tip amount included in Form 1099-NEC, box 1; Form 1099-MISC, box 3; or Form 1099-K, box 1a. Do not enter more than the net profit from the trade or business. If you received qualified tips in the course of more than one trade or business or in more than one occupation, see instructions",
    ) or dollars(0))
    has_tips = has_multi_tips or (tips_4a > dollars(0)) or (tips_4b > dollars(0)) or (tips_5 > dollars(0))

    if has_tips:
        return outcome(
            "required",
            reason="Schedule 1-A is required to report the deduction for qualified tips.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040gi.section_0001",
                    "Use Schedule 1-A to report additional deductions that can’t be entered directly on Form 1040, 1040-SR, or 1040-NR.",
                ),
                instruction(
                    "federal.source_documents.i1040gi.section_0003",
                    "Fill out Schedule 1-A, Part II, only if:",
                ),
            ],
        )

    overtime_14a = (fact(
        context,
        "federal.schedule1a.line_14a",
        type="money",
        label="Qualified overtime compensation included in Form W-2, box 1. If you received qualified overtime compensation not reported on Form W-2, box 1, see instructions",
    ) or dollars(0))
    overtime_14b = (fact(
        context,
        "federal.schedule1a.line_14b",
        type="money",
        label="Qualified overtime compensation included in Form 1099-NEC, box 1, or Form 1099-MISC, box 3 (see instructions)",
    ) or dollars(0))
    has_overtime = (overtime_14a > dollars(0)) or (overtime_14b > dollars(0))

    if has_overtime:
        return outcome(
            "required",
            reason="Schedule 1-A is required to report the deduction for qualified overtime compensation.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040gi.section_0001",
                    "Use Schedule 1-A to report additional deductions that can’t be entered directly on Form 1040, 1040-SR, or 1040-NR.",
                ),
                instruction(
                    "federal.source_documents.i1040gi.section_0008",
                    "Fill out Schedule 1-A, Part III, only if:",
                ),
            ],
        )

    if has_car_loan_interest:
        return outcome(
            "required",
            reason="Schedule 1-A is required to report the deduction for qualified passenger vehicle loan interest.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040gi.section_0001",
                    "Use Schedule 1-A to report additional deductions that can’t be entered directly on Form 1040, 1040-SR, or 1040-NR.",
                ),
                instruction(
                    "federal.source_documents.i1040gi.section_0012",
                    "Fill out Schedule 1-A, Part IV, only if you paid or accrued QPVLI in 2025.",
                ),
            ],
        )

    taxpayer_senior_1040 = fact(
        context,
        "taxpayer_born_before_january_2_1961_indicator",
        type="boolean",
        label="You: Were born before January 2, 1961",
    )
    if taxpayer_senior_1040 is not None:
        taxpayer_is_senior = taxpayer_senior_1040 == True
    else:
        taxpayer_senior_1040sr = fact(
            context,
            "taxpayer_born_before_cutoff",
            type="boolean",
            label="You: Were born before January 2, 1961",
        )
        taxpayer_is_senior = taxpayer_senior_1040sr == True

    if status == "married_filing_jointly" and not taxpayer_is_senior:
        spouse_senior_1040 = fact(
            context,
            "spouse_born_before_january_2_1961_indicator",
            type="boolean",
            label="Spouse: Was born before January 2, 1961",
        )
        if spouse_senior_1040 is not None:
            spouse_is_senior = spouse_senior_1040 == True
        else:
            spouse_senior_1040sr = fact(
                context,
                "spouse_born_before_cutoff",
                type="boolean",
                label="Spouse: Was born before January 2, 1961",
            )
            spouse_is_senior = spouse_senior_1040sr == True
        has_senior_deduction = spouse_is_senior
    else:
        has_senior_deduction = taxpayer_is_senior

    if has_senior_deduction:
        magi_1a = semantic_value(context, "adjusted_gross_income", type="money")
        if magi_1a is None:
            magi_1a = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
        sen_cutoff = dollars(250000) if status == "married_filing_jointly" else dollars(175000)
        if magi_1a is not None and magi_1a >= sen_cutoff:
            has_senior_deduction = False
        else:
            tp_ssn = fact(context, "federal.schedule1a.taxpayer_valid_ssn", type="boolean", label="Taxpayer has a valid SSN for Schedule 1-A")
            sp_ssn = fact(context, "federal.schedule1a.spouse_valid_ssn", type="boolean", label="Spouse has a valid SSN for Schedule 1-A") if status == "married_filing_jointly" else None
            if tp_ssn is False and (status != "married_filing_jointly" or sp_ssn is False):
                has_senior_deduction = False

    if has_senior_deduction:
        return outcome(
            "required",
            reason="Schedule 1-A is required to report the enhanced deduction for seniors.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040gi.section_0001",
                    "Use Schedule 1-A to report additional deductions that can’t be entered directly on Form 1040, 1040-SR, or 1040-NR.",
                ),
                instruction(
                    "federal.source_documents.i1040gi.section_0013",
                    "Fill out Schedule 1-A, Part V, only if:",
                ),
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule 1-A is not applicable because no qualifying additional deductions were reported.",
        evidence=[
            instruction(
                "federal.source_documents.i1040gi.section_0001",
                "Use Schedule 1-A to report additional deductions that can’t be entered directly on Form 1040, 1040-SR, or 1040-NR.",
            )
        ],
    )
