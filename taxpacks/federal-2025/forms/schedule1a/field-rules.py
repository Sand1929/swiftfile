@field_rule(target="federal.source_documents.f1040s1a.page_1.field_1", type="text", mode="copied")
def schedule1a_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on Form 1040, 1040-SR, or 1040-NR", description="Name(s) exactly as shown on your Form 1040, 1040-SR, or 1040-NR")
    return value(name, evidence=[embedded("Name(s) shown on Form 1040, 1040-SR, or 1040-NR")])


@field_rule(target="federal.source_documents.f1040s1a.page_1.field_2", type="text", mode="copied")
def schedule1a_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number", description="Social security number as shown on your Form 1040, 1040-SR, or 1040-NR")
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(target="federal.source_documents.f1040s1a.page_1.field_3", type="money", mode="copied")
def schedule1a_line_1_agi(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    source = embedded("Enter the amount from Form 1040, 1040-SR, or 1040-NR, line 11b")
    if agi is None:
        return no_value(evidence=[source])
    return value(agi, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_4",
    type="money",
    mode="user_entry",
)
def excluded_puerto_rico_income(context):
    income = fact(
        context,
        "federal.schedule1a.line_2a",
        type="money",
        label="Enter any income from Puerto Rico that you excluded",
    )
    return value(
        income,
        evidence=[embedded("Enter any income from Puerto Rico that you excluded .")],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_5",
    type="money",
    mode="user_entry",
)
def form_2555_line_45(context):
    amount = fact(
        context,
        "federal.schedule1a.line_2b",
        type="money",
        label="Enter the amount from Form 2555, line 45",
    )
    return value(
        amount,
        evidence=[embedded("Enter the amount from Form 2555, line 45 .")],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_6",
    type="money",
    mode="user_entry",
)
def form_2555_line_50(context):
    amount = fact(
        context,
        "federal.schedule1a.line_2c",
        type="money",
        label="Enter the amount from Form 2555, line 50",
    )
    return value(
        amount,
        evidence=[embedded("Enter the amount from Form 2555, line 50 .")],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_7",
    type="money",
    mode="user_entry",
)
def form_4563_line_15(context):
    amount = fact(
        context,
        "federal.schedule1a.line_2d",
        type="money",
        label="Enter the amount from Form 4563, line 15",
    )
    return value(
        amount,
        evidence=[embedded("Enter the amount from Form 4563, line 15 .")],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_8",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_2e",
)
def add_lines_2a_through_2d(context):
    raw_2a = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_4",
        type="money",
    )
    raw_2b = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_5",
        type="money",
    )
    raw_2c = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_6",
        type="money",
    )
    raw_2d = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_7",
        type="money",
    )
    if raw_2a is None and raw_2b is None and raw_2c is None and raw_2d is None:
        return no_value(
            evidence=[
                instruction(
                    "federal.source_documents.i1040gi.section_0002",
                    "If you do have excluded income\nfrom Puerto Rico, or you are filing Form\n2555 or 4563, complete lines 2a through\n2e in Part I of Schedule 1-A to figure\nyour MAGI.",
                )
            ]
        )
    val_2a = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_4",
        type="money",
        blank="zero",
    )
    val_2b = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_5",
        type="money",
        blank="zero",
    )
    val_2c = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_6",
        type="money",
        blank="zero",
    )
    val_2d = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_7",
        type="money",
        blank="zero",
    )
    total = val_2a + val_2b + val_2c + val_2d
    return value(total, evidence=[embedded("Add lines 2a, 2b, 2c, and 2d")])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_9",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_3",
)
def add_lines_1_and_2e(context):
    line_1 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_3",
        type="money",
    )
    if line_1 is None:
        return no_value(evidence=[embedded("Add lines 1 and 2e .")])
    line_2e = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_8",
        type="money",
        blank="zero",
    )
    total = line_1 + line_2e
    return value(total, evidence=[embedded("Add lines 1 and 2e .")])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_10",
    type="money",
    mode="user_entry",
)
def qualified_tips_w2_box_7(context):
    amount = fact(
        context,
        "federal.schedule1a.line_4a",
        type="money",
        label="Qualified tips included on Form W-2, box 7",
        description="Qualified tips from your one employer, from Form W-2, box 7, or tips you reported to that employer on Form 4070. If you had qualified tips from more than one employer, enter 0.",
    )
    return value(
        amount,
        evidence=[
            embedded("Enter qualified tips included on Form W-2, box 7, but see the instructions if"),
            instruction(
                "federal.source_documents.i1040gi.section_0005",
                "If you received qualified\ntips as an employee with respect to em-\nployment with more than one employer,\nenter -0- on line 4a and see the instruc-\ntions for line 4c.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_11",
    type="money",
    mode="user_entry",
)
def qualified_tips_form_4137(context):
    amount = fact(
        context,
        "federal.schedule1a.line_4b",
        type="money",
        label="Qualified tips included on Form 4137, line 1, row A, column (c)",
        description="Qualified tips from Form 4137, line 1, row A, column (c). Enter 0 if you are not filing Form 4137.",
    )
    return value(
        amount,
        evidence=[
            embedded("Qualified tips included on Form 4137, line 1, row A, column (c). If Form 4137 is"),
            embedded("not filed, enter -0-"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_12",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_4c",
)
def qualified_employee_tips_line_4c(context):
    form_text = embedded(
        "enter the larger of line 4a or line 4b. Otherwise, see the instructions to determine the amount to enter"
    )
    multi_text = instruction(
        "federal.source_documents.i1040gi.section_0005",
        "Line 4c. If you and/or your spouse re-\nceived qualified tips as employees with\nrespect to employment with more than\none employer, complete the Qualified",
    )
    col_d_text = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "(d) Enter the greater of column (b)",
    )
    total_text = instruction(
        "federal.source_documents.i1040gi.section_0004",
        "2\tAdd lines 1A through 1E, column\n\t(d), and enter this amount on\n\tSchedule 1-A, line 4c",
    )
    multiple = fact(
        context,
        "federal.schedule1a.tips_from_more_than_one_employer",
        type="boolean",
        label="Did you and/or your spouse receive qualified tips as employees from more than one employer?",
    )
    if multiple:
        a_b = fact(context, "federal.schedule1a.tips_worksheet.employer_a.w2_tips", type="money",
                   label="Employer A: qualified tips reported on Form W-2 or on Form(s) 4070")
        a_c = fact(context, "federal.schedule1a.tips_worksheet.employer_a.form_4137_tips", type="money",
                   label="Employer A: qualified tips reported on Form 4137, column 1(c)")
        b_b = fact(context, "federal.schedule1a.tips_worksheet.employer_b.w2_tips", type="money",
                   label="Employer B: qualified tips reported on Form W-2 or on Form(s) 4070")
        b_c = fact(context, "federal.schedule1a.tips_worksheet.employer_b.form_4137_tips", type="money",
                   label="Employer B: qualified tips reported on Form 4137, column 1(c)")
        c_b = fact(context, "federal.schedule1a.tips_worksheet.employer_c.w2_tips", type="money",
                   label="Employer C: qualified tips reported on Form W-2 or on Form(s) 4070")
        c_c = fact(context, "federal.schedule1a.tips_worksheet.employer_c.form_4137_tips", type="money",
                   label="Employer C: qualified tips reported on Form 4137, column 1(c)")
        d_b = fact(context, "federal.schedule1a.tips_worksheet.employer_d.w2_tips", type="money",
                   label="Employer D: qualified tips reported on Form W-2 or on Form(s) 4070")
        d_c = fact(context, "federal.schedule1a.tips_worksheet.employer_d.form_4137_tips", type="money",
                   label="Employer D: qualified tips reported on Form 4137, column 1(c)")
        e_b = fact(context, "federal.schedule1a.tips_worksheet.employer_e.w2_tips", type="money",
                   label="Employer E: qualified tips reported on Form W-2 or on Form(s) 4070")
        e_c = fact(context, "federal.schedule1a.tips_worksheet.employer_e.form_4137_tips", type="money",
                   label="Employer E: qualified tips reported on Form 4137, column 1(c)")
        a_b = a_b if a_b is not None else dollars(0)
        a_c = a_c if a_c is not None else dollars(0)
        b_b = b_b if b_b is not None else dollars(0)
        b_c = b_c if b_c is not None else dollars(0)
        c_b = c_b if c_b is not None else dollars(0)
        c_c = c_c if c_c is not None else dollars(0)
        d_b = d_b if d_b is not None else dollars(0)
        d_c = d_c if d_c is not None else dollars(0)
        e_b = e_b if e_b is not None else dollars(0)
        e_c = e_c if e_c is not None else dollars(0)
        total = max(a_b, a_c) + max(b_b, b_c) + max(c_b, c_c) + max(d_b, d_c) + max(e_b, e_c)
        return value(total, evidence=[form_text, multi_text, col_d_text, total_text])
    raw_4a = field(context, "federal.source_documents.f1040s1a.page_1.field_10", type="money")
    raw_4b = field(context, "federal.source_documents.f1040s1a.page_1.field_11", type="money")
    if raw_4a is None and raw_4b is None:
        return no_value(evidence=[form_text])
    line_4a = field(context, "federal.source_documents.f1040s1a.page_1.field_10", type="money", blank="zero")
    line_4b = field(context, "federal.source_documents.f1040s1a.page_1.field_11", type="money", blank="zero")
    return value(max(line_4a, line_4b), evidence=[form_text])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_13",
    type="money",
    mode="user_entry",
)
def qualified_tips_trade_or_business(context):
    tips = fact(
        context,
        "federal.schedule1a.line_5",
        type="money",
        label="Qualified tips received in the course of a trade or business. Qualified tip amount included in Form 1099-NEC, box 1; Form 1099-MISC, box 3; or Form 1099-K, box 1a. Do not enter more than the net profit from the trade or business. If you received qualified tips in the course of more than one trade or business or in more than one occupation, see instructions",
    )
    return value(
        tips,
        evidence=[
            embedded("5"),
            embedded("Qualified tips received in the course of a trade or business."),
            embedded(
                "Qualified tip amount included in Form 1099-NEC, box 1; Form 1099-MISC, box 3; or Form 1099-K,"
            ),
            embedded(
                "box 1a. Do not enter more than the net profit from the trade or business. If you received qualified tips"
            ),
            embedded(
                "in the course of more than one trade or business or in more than one occupation, see instructions"
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_14",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_6",
)
def add_lines_4c_and_5(context):
    raw_4c = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_12",
        type="money",
    )
    raw_5 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_13",
        type="money",
    )
    if raw_4c is None and raw_5 is None:
        return no_value(evidence=[embedded("Add lines 4c and 5")])
    val_4c = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_12",
        type="money",
        blank="zero",
    )
    val_5 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_13",
        type="money",
        blank="zero",
    )
    total = val_4c + val_5
    return value(total, evidence=[embedded("Add lines 4c and 5")])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_15",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_7",
)
def smaller_of_line_6_or_25000(context):
    line_6 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_14",
        type="money",
    )
    if line_6 is None:
        return no_value(
            evidence=[embedded("Enter the smaller of the amount on line 6 or $25,000")]
        )
    limit = dollars(25000)
    result = min(line_6, limit)
    return value(
        result,
        evidence=[embedded("Enter the smaller of the amount on line 6 or $25,000")],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_16",
    type="money",
    mode="copied",
)
def amount_from_line_3(context):
    amount = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_9",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[embedded("Enter the amount from line 3")])
    return value(amount, evidence=[embedded("Enter the amount from line 3")])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_17",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_9",
)
def threshold_line_9(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    source = embedded("Enter $150,000 ($300,000 if married filing jointly)")
    if status is None:
        return no_value(evidence=[source])
    if status == "married_filing_jointly":
        return value(dollars(300000), evidence=[source])
    return value(dollars(150000), evidence=[source])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_18",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_10",
)
def subtract_line_9_from_line_8(context):
    form_text = embedded("Subtract line 9 from line 8. If zero or less, enter the amount from line 7 on line 13")
    skip_text = instruction(
        "federal.source_documents.i1040gi.section_0007",
        "Line 10. If the amount on line 10 is\nzero or less, your deduction for your\nqualified tips is not reduced. Skip lines\n11 and 12 and enter the amount from\nSchedule 1-A, line 7, on Schedule 1-A,\nline 13.",
    )
    line_7 = field(context, "federal.source_documents.f1040s1a.page_1.field_15", type="money")
    line_8 = field(context, "federal.source_documents.f1040s1a.page_1.field_16", type="money")
    line_9 = field(context, "federal.source_documents.f1040s1a.page_1.field_17", type="money")
    if line_7 is None or line_8 is None or line_9 is None:
        return no_value(evidence=[form_text])
    result = line_8 - line_9
    if result <= dollars(0):
        return no_value(evidence=[form_text, skip_text])
    return value(result, evidence=[form_text])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_19",
    type="whole_number",
    mode="calculated",
    provides="federal.schedule1a.line_11",
)
def divide_line_10_by_1000(context):
    form_text = embedded("Divide line 10 by $1,000. If the resulting number isn’t a whole number, decrease the result to the next")
    floor_text = embedded("lower whole number. (For example, decrease 1.5 to 1, and decrease 0.05 to 0.)")
    line_10 = field(context, "federal.source_documents.f1040s1a.page_1.field_18", type="money")
    if line_10 is None:
        return no_value(evidence=[form_text])
    result = line_10 // dollars(1000)
    return value(whole_number(result), evidence=[form_text, floor_text])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_20",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_12",
)
def multiply_line_11_by_100(context):
    form_text = embedded("Multiply line 11 by $100")
    line_11 = field(context, "federal.source_documents.f1040s1a.page_1.field_19", type="whole_number")
    if line_11 is None:
        return no_value(evidence=[form_text])
    return value(dollars(100) * line_11, evidence=[form_text])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_21",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_13",
)
def qualified_tips_deduction_line_13(context):
    form_text = embedded("Qualified tips deduction. Subtract line 12 from line 7. If zero or less, enter -0-")
    joint_text = embedded("deduction. If married, you must file jointly to claim this")
    ssn_text = embedded("must have a valid social security number to claim this deduction")
    skip_text = instruction(
        "federal.source_documents.i1040gi.section_0007",
        "Skip lines\n11 and 12 and enter the amount from\nSchedule 1-A, line 7, on Schedule 1-A,\nline 13.",
    )
    line_7 = field(context, "federal.source_documents.f1040s1a.page_1.field_15", type="money")
    if line_7 is None:
        return no_value(evidence=[form_text])
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_separately":
        return value(dollars(0), evidence=[form_text, joint_text])
    taxpayer_ssn_ok = fact(
        context,
        "federal.schedule1a.taxpayer_valid_ssn",
        type="boolean",
        label="Do you have a valid social security number for this deduction?",
        description="A valid SSN is one issued to a U.S. citizen or someone authorized to work in the United States.",
    )
    recipient_valid = taxpayer_ssn_ok == True
    if status == "married_filing_jointly":
        spouse_ssn_ok = fact(
            context,
            "federal.schedule1a.spouse_valid_ssn",
            type="boolean",
            label="Does your spouse have a valid social security number for this deduction?",
            description="A valid SSN is one issued to a U.S. citizen or someone authorized to work in the United States.",
        )
        tp_ok = taxpayer_ssn_ok == True
        sp_ok = spouse_ssn_ok == True
        if tp_ok and sp_ok:
            recipient_valid = True
        elif not tp_ok and not sp_ok:
            recipient_valid = False
        else:
            recipient_valid = (
                fact(
                    context,
                    "federal.schedule1a.tips_received_by_valid_ssn_spouse",
                    type="boolean",
                    label="Were the qualified tips included on line 7 received by the spouse who has a valid SSN?",
                )
                == True
            )
    if not recipient_valid:
        return value(dollars(0), evidence=[form_text, ssn_text])
    line_10 = field(context, "federal.source_documents.f1040s1a.page_1.field_18", type="money")
    if line_10 is None:
        return value(line_7, evidence=[form_text, skip_text])
    line_12 = field(context, "federal.source_documents.f1040s1a.page_1.field_20", type="money", blank="zero")
    result = line_7 - line_12
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[form_text])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_22",
    type="money",
    mode="user_entry",
)
def qualified_overtime_compensation_w2(context):
    overtime = fact(
        context,
        "federal.schedule1a.line_14a",
        type="money",
        label="Qualified overtime compensation included in Form W-2, box 1. If you received qualified overtime compensation not reported on Form W-2, box 1, see instructions",
    )
    return value(
        overtime,
        evidence=[
            embedded("14 a Qualified overtime compensation included in Form W-2, box 1. If you received"),
            embedded("qualified overtime compensation not reported on Form W-2, box 1, see instructions"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_23",
    type="money",
    mode="user_entry",
)
def qualified_overtime_compensation_1099(context):
    overtime = fact(
        context,
        "federal.schedule1a.line_14b",
        type="money",
        label="Qualified overtime compensation included in Form 1099-NEC, box 1, or Form 1099-MISC, box 3 (see instructions)",
    )
    return value(
        overtime,
        evidence=[
            embedded("b Qualified overtime compensation included in Form 1099-NEC, box 1, or Form"),
            embedded("1099-MISC, box 3 (see instructions)"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_24",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_14c",
)
def add_lines_14a_and_14b(context):
    raw_14a = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_22",
        type="money",
    )
    raw_14b = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_23",
        type="money",
    )
    if raw_14a is None and raw_14b is None:
        return no_value(evidence=[embedded("Add lines 14a and 14b")])
    val_14a = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_22",
        type="money",
        blank="zero",
    )
    val_14b = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_23",
        type="money",
        blank="zero",
    )
    total = val_14a + val_14b
    return value(total, evidence=[embedded("Add lines 14a and 14b")])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_25",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_15",
)
def smaller_of_line_14c_or_overtime_limit(context):
    line_14c = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_24",
        type="money",
    )
    source = embedded("Enter the smaller of the amount on line 14c or $12,500 ($25,000 if married filing jointly)")
    if line_14c is None:
        return no_value(evidence=[source])
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status is None:
        return no_value(evidence=[source])
    if status == "married_filing_jointly":
        limit = dollars(25000)
    else:
        limit = dollars(12500)
    result = min(line_14c, limit)
    return value(result, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_26",
    type="money",
    mode="copied",
)
def amount_from_line_3_for_line_16(context):
    amount = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_9",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[embedded("Enter the amount from line 3")])
    return value(amount, evidence=[embedded("Enter the amount from line 3")])

@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_27",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_17",
)
def threshold_line_17(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    source = embedded("Enter $150,000 ($300,000 if married filing jointly)")
    if status is None:
        return no_value(evidence=[source])
    if status == "married_filing_jointly":
        return value(dollars(300000), evidence=[source])
    return value(dollars(150000), evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_28",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_18",
)
def subtract_line_17_from_line_16(context):
    form_text = embedded("Subtract line 17 from line 16. If zero or less, enter the amount from line 15 on line 21")
    skip_text = instruction(
        "federal.source_documents.i1040gi.section_0011",
        "Line 18. If the amount on line 18 is\nzero or less, your deduction for your\nqualified overtime compensation is not\nreduced. Skip lines 19 and 20 and enter\nthe amount from Schedule 1-A, line 15,\non Schedule 1-A, line 21.",
    )
    line_15 = field(context, "federal.source_documents.f1040s1a.page_1.field_25", type="money")
    line_16 = field(context, "federal.source_documents.f1040s1a.page_1.field_26", type="money")
    line_17 = field(context, "federal.source_documents.f1040s1a.page_1.field_27", type="money")
    if line_15 is None or line_16 is None or line_17 is None:
        return no_value(evidence=[form_text])
    result = line_16 - line_17
    if result <= dollars(0):
        return no_value(evidence=[form_text, skip_text])
    return value(result, evidence=[form_text])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_29",
    type="whole_number",
    mode="calculated",
    provides="federal.schedule1a.line_19",
)
def divide_line_18_by_1000(context):
    form_text = embedded("Divide line 18 by $1,000. If the resulting number isn’t a whole number, decrease the result to the next")
    floor_text = embedded("lower whole number. (For example, decrease 1.5 to 1, and decrease 0.05 to 0.)")
    line_18 = field(context, "federal.source_documents.f1040s1a.page_1.field_28", type="money")
    if line_18 is None:
        return no_value(evidence=[form_text])
    result = line_18 // dollars(1000)
    return value(whole_number(result), evidence=[form_text, floor_text])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_30",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_20",
)
def multiply_line_19_by_100(context):
    form_text = embedded("Multiply line 19 by $100")
    line_19 = field(context, "federal.source_documents.f1040s1a.page_1.field_29", type="whole_number")
    if line_19 is None:
        return no_value(evidence=[form_text])
    return value(dollars(100) * line_19, evidence=[form_text])


@field_rule(
    target="federal.source_documents.f1040s1a.page_1.field_31",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_21",
)
def qualified_overtime_deduction_line_21(context):
    form_text = embedded("Qualified overtime compensation deduction. Subtract line 20 from line 15. If zero or less, enter -0-")
    joint_text = instruction(
        "federal.source_documents.i1040gi.section_0008",
        "If you are married, you must\nfile a joint return with your\nspouse to claim this deduction.",
    )
    ssn_text = instruction(
        "federal.source_documents.i1040gi.section_0011",
        "You and/or your spouse\nwho received qualified overtime com-\npensation must have a valid SSN to take\nthis deduction.",
    )
    skip_text = instruction(
        "federal.source_documents.i1040gi.section_0011",
        "Skip lines 19 and 20 and enter\nthe amount from Schedule 1-A, line 15,\non Schedule 1-A, line 21.",
    )
    line_15 = field(context, "federal.source_documents.f1040s1a.page_1.field_25", type="money")
    if line_15 is None:
        return no_value(evidence=[form_text])
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status == "married_filing_separately":
        return value(dollars(0), evidence=[form_text, joint_text])
    taxpayer_ssn_ok = fact(
        context,
        "federal.schedule1a.taxpayer_valid_ssn",
        type="boolean",
        label="Do you have a valid social security number for this deduction?",
        description="A valid SSN is one issued to a U.S. citizen or someone authorized to work in the United States.",
    )
    recipient_valid = taxpayer_ssn_ok == True
    if status == "married_filing_jointly":
        spouse_ssn_ok = fact(
            context,
            "federal.schedule1a.spouse_valid_ssn",
            type="boolean",
            label="Does your spouse have a valid social security number for this deduction?",
            description="A valid SSN is one issued to a U.S. citizen or someone authorized to work in the United States.",
        )
        tp_ok = taxpayer_ssn_ok == True
        sp_ok = spouse_ssn_ok == True
        if tp_ok and sp_ok:
            recipient_valid = True
        elif not tp_ok and not sp_ok:
            recipient_valid = False
        else:
            recipient_valid = (
                fact(
                    context,
                    "federal.schedule1a.overtime_received_by_valid_ssn_spouse",
                    type="boolean",
                    label="Was the qualified overtime compensation included on line 15 received by the spouse who has a valid SSN?",
                )
                == True
            )
    if not recipient_valid:
        return value(dollars(0), evidence=[form_text, ssn_text])
    line_18 = field(context, "federal.source_documents.f1040s1a.page_1.field_28", type="money")
    if line_18 is None:
        return value(line_15, evidence=[form_text, skip_text])
    line_20 = field(context, "federal.source_documents.f1040s1a.page_1.field_30", type="money", blank="zero")
    result = line_15 - line_20
    if result < dollars(0):
        result = dollars(0)
    return value(result, evidence=[form_text])

@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_1",
    type="text",
    mode="user_entry",
)
def applicable_passenger_vehicle_a_vin(context):
    vin = fact(
        context,
        "federal.schedule1a.line_22a_i",
        type="text",
        label="Applicable passenger vehicle a (i) Vehicle identification number (VIN)",
    )
    return value(
        vin,
        evidence=[
            embedded(
                "Applicable passenger vehicle (see instructions). If more than two VINs, see instructions."
            ),
            embedded("(i) Vehicle identification number (VIN)"),
            instruction(
                "federal.source_documents.i1040gi.section_0012",
                "Line 22. Enter the VIN(s) of the\nAPV(s) on line 22, column (i).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_2",
    type="money",
    mode="user_entry",
)
def applicable_passenger_vehicle_a_interest_deducted_elsewhere(context):
    interest = fact(
        context,
        "federal.schedule1a.line_22a_ii",
        type="money",
        label="Applicable passenger vehicle a Interest for this loan: (ii) Deducted on Schedule C, Schedule E, or Schedule F",
    )
    return value(
        interest,
        evidence=[
            embedded("Interest for"),
            embedded("this loan:"),
            embedded("(ii) Deducted on"),
            embedded("Schedule C,"),
            embedded("Schedule E, or"),
            embedded("Schedule F"),
            instruction(
                "federal.source_documents.i1040gi.section_0012",
                "On\nline 22, column (ii), enter the amount of\nthe QPVLI, if any, that was deducted\nelsewhere on your return (for example,\non Schedule C, Schedule E, or Sched-\nule F).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_3",
    type="money",
    mode="user_entry",
)
def applicable_passenger_vehicle_a_interest_schedule_1a(context):
    interest = fact(
        context,
        "federal.schedule1a.line_22a_iii",
        type="money",
        label="Applicable passenger vehicle a Interest for this loan: (iii) Schedule 1-A",
    )
    return value(
        interest,
        evidence=[
            embedded("Interest for"),
            embedded("this loan:"),
            embedded("(iii) Schedule 1-A"),
            instruction(
                "federal.source_documents.i1040gi.section_0012",
                "On line 22, column (iii), enter the\ntotal amount of the QPVLI paid or ac-\ncrued on the loan during the taxable year\nminus the amount on line 22, column\n(ii).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_4",
    type="text",
    mode="user_entry",
)
def applicable_passenger_vehicle_b_vin(context):
    vin = fact(
        context,
        "federal.schedule1a.line_22b_i",
        type="text",
        label="Applicable passenger vehicle b (i) Vehicle identification number (VIN)",
    )
    return value(
        vin,
        evidence=[
            embedded(
                "Applicable passenger vehicle (see instructions). If more than two VINs, see instructions."
            ),
            embedded("(i) Vehicle identification number (VIN)"),
            instruction(
                "federal.source_documents.i1040gi.section_0012",
                "Line 22. Enter the VIN(s) of the\nAPV(s) on line 22, column (i).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_5",
    type="money",
    mode="user_entry",
)
def applicable_passenger_vehicle_b_interest_deducted_elsewhere(context):
    interest = fact(
        context,
        "federal.schedule1a.line_22b_ii",
        type="money",
        label="Applicable passenger vehicle b Interest for this loan: (ii) Deducted on Schedule C, Schedule E, or Schedule F",
    )
    return value(
        interest,
        evidence=[
            embedded("Interest for"),
            embedded("this loan:"),
            embedded("(ii) Deducted on"),
            embedded("Schedule C,"),
            embedded("Schedule E, or"),
            embedded("Schedule F"),
            instruction(
                "federal.source_documents.i1040gi.section_0012",
                "On\nline 22, column (ii), enter the amount of\nthe QPVLI, if any, that was deducted\nelsewhere on your return (for example,\non Schedule C, Schedule E, or Sched-\nule F).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_6",
    type="money",
    mode="user_entry",
)
def applicable_passenger_vehicle_b_interest_schedule_1a(context):
    interest = fact(
        context,
        "federal.schedule1a.line_22b_iii",
        type="money",
        label="Applicable passenger vehicle b Interest for this loan: (iii) Schedule 1-A",
    )
    return value(
        interest,
        evidence=[
            embedded("Interest for"),
            embedded("this loan:"),
            embedded("(iii) Schedule 1-A"),
            instruction(
                "federal.source_documents.i1040gi.section_0012",
                "On line 22, column (iii), enter the\ntotal amount of the QPVLI paid or ac-\ncrued on the loan during the taxable year\nminus the amount on line 22, column\n(ii).",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_7",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_23",
)
def add_lines_22a_and_22b_column_iii(context):
    vin_a = field(context, "federal.source_documents.f1040s1a.page_2.field_1", type="text")
    vin_b = field(context, "federal.source_documents.f1040s1a.page_2.field_4", type="text")
    raw_22a = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_3",
        type="money",
    )
    raw_22b = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_6",
        type="money",
    )
    if raw_22a is None and raw_22b is None:
        return no_value(evidence=[embedded("Add lines 22a and 22b, column (iii)")])
    has_vin_a = vin_a is not None and vin_a != ""
    has_vin_b = vin_b is not None and vin_b != ""
    val_22a = raw_22a if (raw_22a is not None and has_vin_a) else dollars(0)
    val_22b = raw_22b if (raw_22b is not None and has_vin_b) else dollars(0)
    total = val_22a + val_22b
    return value(total, evidence=[embedded("Add lines 22a and 22b, column (iii)")])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_8",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_24",
)
def smaller_of_line_23_or_10000(context):
    line_23 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_7",
        type="money",
    )
    source = embedded("Enter the smaller of the amount on line 23 or $10,000")
    if line_23 is None:
        return no_value(evidence=[source])
    limit = dollars(10000)
    result = min(line_23, limit)
    return value(result, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_9",
    type="money",
    mode="copied",
)
def amount_from_line_3_for_line_25(context):
    amount = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_9",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[embedded("Enter the amount from line 3")])
    return value(amount, evidence=[embedded("Enter the amount from line 3")])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_10",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_26",
)
def threshold_line_26(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    source = embedded("Enter $100,000 ($200,000 if married filing jointly)")
    if status is None:
        return no_value(evidence=[source])
    if status == "married_filing_jointly":
        return value(dollars(200000), evidence=[source])
    return value(dollars(100000), evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_11",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_27",
)
def subtract_line_26_from_line_25(context):
    line_24 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_8",
        type="money",
    )
    line_25 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_9",
        type="money",
    )
    line_26 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_10",
        type="money",
    )
    source = embedded(
        "Subtract line 26 from line 25. If zero or less, enter the amount from line 24 on line 30"
    )
    if line_24 is None or line_24 <= dollars(0) or line_25 is None or line_26 is None:
        return no_value(evidence=[source])
    diff = line_25 - line_26
    if diff <= dollars(0):
        return no_value(evidence=[source])
    return value(diff, evidence=[source])

@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_12",
    type="whole_number",
    mode="calculated",
    provides="federal.schedule1a.line_28",
)
def divide_line_27_by_1000(context):
    line_27 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_11",
        type="money",
    )
    source = embedded(
        "Divide line 27 by $1,000. If the resulting number isn’t a whole number, increase the result to the next"
    )
    skip_inst = instruction(
        "federal.source_documents.i1040gi.section_0012",
        "Skip\nlines 28 and 29 and enter the amount\nfrom Schedule 1-A, line 24, on Schedule\n1-A, line 30.",
    )
    if line_27 is None:
        return no_value(evidence=[source])
    if line_27 <= dollars(0):
        return no_value(evidence=[skip_inst])
    quotient = line_27 // dollars(1000)
    if line_27 > quotient * dollars(1000):
        result = whole_number(quotient + 1)
    else:
        result = whole_number(quotient)
    return value(
        result,
        evidence=[
            source,
            embedded(
                "higher whole number. (For example, increase 1.5 to 2, and increase 0.05 to 1.)"
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_13",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_29",
)
def multiply_line_28_by_200(context):
    line_28 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_12",
        type="whole_number",
    )
    source = embedded("Multiply line 28 by $200")
    if line_28 is None:
        return no_value(
            evidence=[
                source,
                instruction(
                    "federal.source_documents.i1040gi.section_0012",
                    "Skip\nlines 28 and 29 and enter the amount\nfrom Schedule 1-A, line 24, on Schedule\n1-A, line 30.",
                ),
            ]
        )
    result = line_28 * dollars(200)
    return value(result, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_14",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_30",
)
def qualified_passenger_vehicle_loan_interest_deduction(context):
    line_24 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_8",
        type="money",
    )
    line_27 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_11",
        type="money",
    )
    line_29 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_13",
        type="money",
    )
    source = embedded(
        "Qualified passenger vehicle loan interest deduction. Subtract line 29 from line 24. If zero or less,"
    )
    zero_source = embedded("enter -0-")
    if line_24 is None:
        return no_value(evidence=[source, zero_source])
    if line_27 is None or line_27 <= dollars(0):
        return value(
            line_24,
            evidence=[
                embedded(
                    "Subtract line 26 from line 25. If zero or less, enter the amount from line 24 on line 30"
                ),
                instruction(
                    "federal.source_documents.i1040gi.section_0012",
                    "Skip\nlines 28 and 29 and enter the amount\nfrom Schedule 1-A, line 24, on Schedule\n1-A, line 30.",
                ),
            ],
        )
    if line_29 is None:
        return no_value(evidence=[source, zero_source])
    diff = line_24 - line_29
    if diff <= dollars(0):
        return value(dollars(0), evidence=[source, zero_source])
    return value(diff, evidence=[source, zero_source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_15",
    type="money",
    mode="copied",
)
def amount_from_line_3_for_line_31(context):
    amount = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_9",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[embedded("Enter the amount from line 3")])
    return value(amount, evidence=[embedded("Enter the amount from line 3")])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_16",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_32",
)
def threshold_line_32(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    source = embedded("Enter $75,000 ($150,000 if married filing jointly)")
    if status is None:
        return no_value(evidence=[source])
    if status == "married_filing_jointly":
        return value(dollars(150000), evidence=[source])
    return value(dollars(75000), evidence=[source])

@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_17",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_33",
)
def subtract_line_32_from_line_31(context):
    source = embedded("Subtract line 32 from line 31. If zero or less, enter $6,000 on line 35")
    line_31 = field(context, "federal.source_documents.f1040s1a.page_2.field_15", type="money")
    line_32 = field(context, "federal.source_documents.f1040s1a.page_2.field_16", type="money")
    if line_31 is None or line_32 is None:
        return no_value(evidence=[source])
    diff = line_31 - line_32
    if diff <= dollars(0):
        return value(dollars(0), evidence=[source])
    return value(diff, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_18",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_34",
)
def multiply_line_33_by_six_percent(context):
    source = embedded("Multiply line 33 by 6% (0.06)")
    line_33 = field(context, "federal.source_documents.f1040s1a.page_2.field_17", type="money")
    if line_33 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_33 * 0.06), evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_19",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_35",
)
def subtract_line_34_from_6000(context):
    source = embedded("Subtract line 34 from $6,000. If zero or less, enter -0-")
    skip = embedded("Subtract line 32 from line 31. If zero or less, enter $6,000 on line 35")
    line_33 = field(context, "federal.source_documents.f1040s1a.page_2.field_17", type="money")
    if line_33 is None:
        return no_value(evidence=[source])
    if line_33 <= dollars(0):
        return value(dollars(6000), evidence=[skip])
    line_34 = field(context, "federal.source_documents.f1040s1a.page_2.field_18", type="money", blank="zero")
    result = dollars(6000) - line_34
    if result <= dollars(0):
        return value(dollars(0), evidence=[source])
    return value(result, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_20",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_36a",
)
def senior_deduction_taxpayer(context):
    source = embedded("enter the amount from line 35")
    elig = instruction(
        "federal.source_documents.i1040gi.section_0013",
        "Fill out Schedule 1-A, Part V, only if:\n• You (and/or your spouse if filing a\njoint return) were born before January 2,\n1961.\n• You have a valid social security\nnumber (SSN).",
    )
    mfs = instruction(
        "federal.source_documents.i1040gi.section_0013",
        "If you are married, you must\nfile a joint return with your\nspouse to claim this deduction.",
    )
    line_35 = field(context, "federal.source_documents.f1040s1a.page_2.field_19", type="money")
    if line_35 is None:
        return no_value(evidence=[source, elig])
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status is None or status == "married_filing_separately":
        return no_value(evidence=[mfs])
    born_1040 = fact(
        context,
        "taxpayer_born_before_january_2_1961_indicator",
        type="boolean",
        label="You: Were born before January 2, 1961",
    )
    if born_1040 is not None:
        senior = born_1040 == True
    else:
        born_sr = fact(
            context,
            "taxpayer_born_before_cutoff",
            type="boolean",
            label="You: Were born before January 2, 1961",
        )
        senior = born_sr == True
    if not senior:
        return no_value(evidence=[elig])
    died_before_65 = fact(
        context,
        "federal.schedule1a.taxpayer_died_before_age_65",
        type="boolean",
        label="Did you die in 2025 before reaching age 65?",
    )
    if died_before_65:
        return no_value(evidence=[elig])
    valid_ssn = fact(
        context,
        "federal.schedule1a.taxpayer_valid_ssn",
        type="boolean",
        label="Do you have a valid SSN (valid for employment, issued before the return due date)?",
        description="A valid SSN is one valid for employment and issued by the SSA before the due date of your 2025 return (including extensions).",
    )
    if valid_ssn == True:
        return value(line_35, evidence=[source, elig])
    return no_value(evidence=[elig])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_21",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_36b",
)
def senior_deduction_spouse(context):
    source = embedded("your spouse was born before January 2, 1961, enter the amount from line 35")
    elig = instruction(
        "federal.source_documents.i1040gi.section_0013",
        "If you are married filing\njointly, the spouse who is claiming the\nenhanced deduction for seniors must\nhave a valid SSN.",
    )
    line_35 = field(context, "federal.source_documents.f1040s1a.page_2.field_19", type="money")
    if line_35 is None:
        return no_value(evidence=[source, elig])
    status = choice(
        context,
        "filing_status",
        label="Filing Status: Single",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
        },
    )
    if status != "married_filing_jointly":
        return no_value(evidence=[source])
    born_1040 = fact(
        context,
        "spouse_born_before_january_2_1961_indicator",
        type="boolean",
        label="Spouse: Was born before January 2, 1961",
    )
    if born_1040 is not None:
        senior = born_1040 == True
    else:
        born_sr = fact(
            context,
            "spouse_born_before_cutoff",
            type="boolean",
            label="Spouse: Was born before January 2, 1961",
        )
        senior = born_sr == True
    if not senior:
        return no_value(evidence=[elig])
    spouse_died_before_65 = fact(
        context,
        "federal.schedule1a.spouse_died_before_age_65",
        type="boolean",
        label="Did your spouse die in 2025 before reaching age 65?",
    )
    if spouse_died_before_65:
        return no_value(evidence=[elig])
    valid_ssn = fact(
        context,
        "federal.schedule1a.spouse_valid_ssn",
        type="boolean",
        label="Does your spouse have a valid SSN (valid for employment, issued before the return due date)?",
        description="A valid SSN is one valid for employment and issued by the SSA before the due date of your 2025 return (including extensions).",
    )
    if valid_ssn == True:
        return value(line_35, evidence=[source, elig])
    return no_value(evidence=[elig])

@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_22",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_37",
)
def enhanced_deduction_for_seniors_total(context):
    raw_36a = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_20",
        type="money",
    )
    raw_36b = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_21",
        type="money",
    )
    source = embedded("Enhanced deduction for seniors. Add lines 36a and 36b")
    if raw_36a is None and raw_36b is None:
        return no_value(evidence=[source])
    val_36a = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_20",
        type="money",
        blank="zero",
    )
    val_36b = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_21",
        type="money",
        blank="zero",
    )
    total = val_36a + val_36b
    return value(total, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s1a.page_2.field_23",
    type="money",
    mode="calculated",
    provides="federal.schedule1a.line_38",
)
def total_additional_deductions_schedule_1a(context):
    raw_13 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_21",
        type="money",
    )
    raw_21 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_31",
        type="money",
    )
    raw_30 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_14",
        type="money",
    )
    raw_37 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_22",
        type="money",
    )
    source = embedded(
        "Add lines 13, 21, 30, and 37. Enter here and on Form 1040 or 1040-SR, line 13b, or on Form 1040-NR,"
    )
    inst = instruction(
        "federal.source_documents.i1040gi.section_0001",
        "The amount on line 38\nof Schedule 1-A is entered on Form\n1040 or 1040-SR, line 13b, and on Form\n1040-NR, line 13c.",
    )
    if (
        raw_13 is None
        and raw_21 is None
        and raw_30 is None
        and raw_37 is None
    ):
        return no_value(evidence=[source, inst])
    val_13 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_21",
        type="money",
        blank="zero",
    )
    val_21 = field(
        context,
        "federal.source_documents.f1040s1a.page_1.field_31",
        type="money",
        blank="zero",
    )
    val_30 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_14",
        type="money",
        blank="zero",
    )
    val_37 = field(
        context,
        "federal.source_documents.f1040s1a.page_2.field_22",
        type="money",
        blank="zero",
    )
    total = val_13 + val_21 + val_30 + val_37
    return value(total, evidence=[source, inst])
