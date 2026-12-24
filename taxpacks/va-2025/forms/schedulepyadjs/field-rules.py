@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_1",
    type="text",
    mode="calculated",
    provides="schedule_py_adjs_taxpayer_name",
)
def schedule_py_adjs_your_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
        description="Primary taxpayer's first name as shown on Form 760PY.",
    )
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
        description="Primary taxpayer's middle initial as shown on Form 760PY.",
    )
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name",
        description="Primary taxpayer's last name as shown on Form 760PY.",
    )
    suffix = fact(
        context,
        "primary_taxpayer_suffix",
        type="text",
        label="Your suffix",
        description="Primary taxpayer's name suffix as shown on Form 760PY.",
    )
    source = embedded("Your Name")
    full_name = ""
    for part in (first_name, middle_initial, last_name, suffix):
        if part is not None and part != "":
            if full_name == "":
                full_name = "" + part
            else:
                full_name = full_name + " " + part
    if full_name == "":
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_2",
    type="text",
    mode="user_entry",
)
def schedule_py_adjs_your_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Primary taxpayer's Social Security Number as shown on Form 760PY.",
    )
    return value(ssn, evidence=[embedded("Your SSN")])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_3",
    type="text",
    mode="user_entry",
)
def schedule_py_adjs_addition_1_code(context):
    code = fact(
        context,
        "addition_code.addition_1",
        type="text",
        label="Addition 1 code",
        description="Two-digit code for the first supplemental addition to adjusted gross income on Schedule PY ADJS, Line 1.",
    )
    return value(
        code,
        evidence=[
            embedded("Additions to Adjusted Gross Income"),
            embedded("Code"),
            embedded("1................................................................................."),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_4",
    type="money",
    mode="user_entry",
)
def schedule_py_adjs_addition_1_spouse_amount(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia Form 760PY filing status.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Combined",
        },
    )
    if status != "married_filing_combined":
        return no_value(
            evidence=[
                embedded("B Spouse"),
                embedded("Filing Status 4 ONLY"),
            ]
        )
    amount = fact(
        context,
        "spouse_addition_amount.addition_1",
        type="money",
        label="Spouse addition 1 amount",
        description="Spouse's amount for the first supplemental addition to adjusted gross income on Schedule PY ADJS, Line 1 (Filing Status 4 only).",
    )
    return value(
        amount,
        evidence=[
            embedded("1................................................................................."),
            embedded("B Spouse"),
            embedded("Filing Status 4 ONLY"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_5",
    type="money",
    mode="user_entry",
)
def schedule_py_adjs_addition_1_taxpayer_amount(context):
    amount = fact(
        context,
        "taxpayer_addition_amount.addition_1",
        type="money",
        label="Your addition 1 amount",
        description="Your amount (include spouse if Filing Status 2) for the first supplemental addition to adjusted gross income on Schedule PY ADJS, Line 1.",
    )
    return value(
        amount,
        evidence=[
            embedded("1................................................................................."),
            embedded("A You"),
            embedded("Include Spouse if Filing Status 2"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0001",
                "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
            ),
        ],
    )

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_6", type="text", mode="user_entry")
def schedule_py_adjs_line_2_addition_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    code = fact(
        context,
        "addition_code.addition_2",
        type="text",
        label="Supplemental addition 2 code",
        description="2-digit addition code for the second supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 2.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_7", type="money", mode="user_entry")
def schedule_py_adjs_line_2_spouse_addition_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_addition_amount.addition_2",
        type="money",
        label="Spouse supplemental addition 2 amount",
        description="Spouse's amount for the second supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 2, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_8", type="money", mode="user_entry")
def schedule_py_adjs_line_2_taxpayer_addition_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    amount = fact(
        context,
        "taxpayer_addition_amount.addition_2",
        type="money",
        label="Your supplemental addition 2 amount",
        description="Your amount (include spouse if Filing Status 2) for the second supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 2, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_9", type="text", mode="user_entry")
def schedule_py_adjs_line_3_addition_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    code = fact(
        context,
        "addition_code.addition_3",
        type="text",
        label="Supplemental addition 3 code",
        description="2-digit addition code for the third supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 3.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_10", type="money", mode="user_entry")
def schedule_py_adjs_line_3_spouse_addition_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_addition_amount.addition_3",
        type="money",
        label="Spouse supplemental addition 3 amount",
        description="Spouse's amount for the third supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 3, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_11", type="money", mode="user_entry")
def schedule_py_adjs_line_3_taxpayer_addition_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    amount = fact(
        context,
        "taxpayer_addition_amount.addition_3",
        type="money",
        label="Your supplemental addition 3 amount",
        description="Your amount (include spouse if Filing Status 2) for the third supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 3, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_12", type="text", mode="user_entry")
def schedule_py_adjs_line_4_addition_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    code = fact(
        context,
        "addition_code.addition_4",
        type="text",
        label="Supplemental addition 4 code",
        description="2-digit addition code for the fourth supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 4.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_13", type="money", mode="user_entry")
def schedule_py_adjs_line_4_spouse_addition_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_addition_amount.addition_4",
        type="money",
        label="Spouse supplemental addition 4 amount",
        description="Spouse's amount for the fourth supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 4, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_14", type="money", mode="user_entry")
def schedule_py_adjs_line_4_taxpayer_addition_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    amount = fact(
        context,
        "taxpayer_addition_amount.addition_4",
        type="money",
        label="Your supplemental addition 4 amount",
        description="Your amount (include spouse if Filing Status 2) for the fourth supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 4, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_15", type="text", mode="user_entry")
def schedule_py_adjs_line_5_addition_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    code = fact(
        context,
        "addition_code.addition_5",
        type="text",
        label="Supplemental addition 5 code",
        description="2-digit addition code for the fifth supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 5.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_16", type="money", mode="user_entry")
def schedule_py_adjs_line_5_spouse_addition_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_addition_amount.addition_5",
        type="money",
        label="Spouse supplemental addition 5 amount",
        description="Spouse's amount for the fifth supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 5, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_17", type="money", mode="user_entry")
def schedule_py_adjs_line_5_taxpayer_addition_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0001",
        "If claiming more that two additions on Lines\n2b-2c of Schedule 760PY ADJ, use the supplemental\nSchedule PY ADJS to provide the code and amount\nfor each addition in excess of two.",
    )
    amount = fact(
        context,
        "taxpayer_addition_amount.addition_5",
        type="money",
        label="Your supplemental addition 5 amount",
        description="Your amount (include spouse if Filing Status 2) for the fifth supplemental addition to federal adjusted gross income on Schedule PY ADJS, Line 5, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_18",
    type="money",
    mode="calculated",
    provides="spouse_total_conformity_additions",
)
def schedule_py_adjs_line_6_spouse_total_conformity_additions(context):
    line_6_heading = embedded("6.Total Conformity Additions. Include the amount from Line 6 in")
    line_6_cont = embedded("total of all additions on Line 3 of Schedule 760PY ADJ. .........")
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    line_1 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_4", type="money", blank="zero")
    line_2 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_7", type="money", blank="zero")
    line_3 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_10", type="money", blank="zero")
    line_4 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_13", type="money", blank="zero")
    line_5 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_16", type="money", blank="zero")
    total = line_1 + line_2 + line_3 + line_4 + line_5
    return value(total, evidence=[line_6_heading, line_6_cont, col_b, fs4_only])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_19",
    type="money",
    mode="calculated",
    provides="taxpayer_total_conformity_additions",
)
def schedule_py_adjs_line_6_taxpayer_total_conformity_additions(context):
    line_6_heading = embedded("6.Total Conformity Additions. Include the amount from Line 6 in")
    line_6_cont = embedded("total of all additions on Line 3 of Schedule 760PY ADJ. .........")
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    line_1 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_5", type="money", blank="zero")
    line_2 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_8", type="money", blank="zero")
    line_3 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_11", type="money", blank="zero")
    line_4 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_14", type="money", blank="zero")
    line_5 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_17", type="money", blank="zero")
    total = line_1 + line_2 + line_3 + line_4 + line_5
    return value(total, evidence=[line_6_heading, line_6_cont, col_a, fs2_note])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_20", type="text", mode="user_entry")
def schedule_py_adjs_line_7_subtraction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    code = fact(
        context,
        "subtraction_code.subtraction_1",
        type="text",
        label="Supplemental subtraction 1 code",
        description="2-digit subtraction code for the first supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 7.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_21", type="money", mode="user_entry")
def schedule_py_adjs_line_7_spouse_subtraction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_subtraction_amount.subtraction_1",
        type="money",
        label="Spouse supplemental subtraction 1 amount",
        description="Spouse's amount for the first supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 7, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_22", type="money", mode="user_entry")
def schedule_py_adjs_line_7_taxpayer_subtraction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_subtraction_amount.subtraction_1",
        type="money",
        label="Your supplemental subtraction 1 amount",
        description="Your amount (include spouse if Filing Status 2) for the first supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 7, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_23", type="text", mode="user_entry")
def schedule_py_adjs_line_8_subtraction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    code = fact(
        context,
        "subtraction_code.subtraction_2",
        type="text",
        label="Supplemental subtraction 2 code",
        description="2-digit subtraction code for the second supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 8.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_24", type="money", mode="user_entry")
def schedule_py_adjs_line_8_spouse_subtraction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_subtraction_amount.subtraction_2",
        type="money",
        label="Spouse supplemental subtraction 2 amount",
        description="Spouse's amount for the second supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 8, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_25", type="money", mode="user_entry")
def schedule_py_adjs_line_8_taxpayer_subtraction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_subtraction_amount.subtraction_2",
        type="money",
        label="Your supplemental subtraction 2 amount",
        description="Your amount (include spouse if Filing Status 2) for the second supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 8, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_26", type="text", mode="user_entry")
def schedule_py_adjs_line_9_subtraction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    code = fact(
        context,
        "subtraction_code.subtraction_3",
        type="text",
        label="Supplemental subtraction 3 code",
        description="2-digit subtraction code for the third supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 9.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_27", type="money", mode="user_entry")
def schedule_py_adjs_line_9_spouse_subtraction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_subtraction_amount.subtraction_3",
        type="money",
        label="Spouse supplemental subtraction 3 amount",
        description="Spouse's amount for the third supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 9, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_28", type="money", mode="user_entry")
def schedule_py_adjs_line_9_taxpayer_subtraction_amount(context):
    col_a = embedded("A You")
    fs2_note_1 = embedded("Include Spouse if Filing")
    fs2_note_2 = embedded("Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_subtraction_amount.subtraction_3",
        type="money",
        label="Your supplemental subtraction 3 amount",
        description="Your amount (include spouse if Filing Status 2) for the third supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 9, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note_1, fs2_note_2, supp_instr])
    return value(amount, evidence=[col_a, fs2_note_1, fs2_note_2, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_29", type="text", mode="user_entry")
def schedule_py_adjs_line_10_subtraction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    code = fact(
        context,
        "subtraction_code.subtraction_4",
        type="text",
        label="Supplemental subtraction 4 code",
        description="2-digit subtraction code for the fourth supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 10.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_30", type="money", mode="user_entry")
def schedule_py_adjs_line_10_spouse_subtraction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_subtraction_amount.subtraction_4",
        type="money",
        label="Spouse supplemental subtraction 4 amount",
        description="Spouse's amount for the fourth supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 10, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_31", type="money", mode="user_entry")
def schedule_py_adjs_line_10_taxpayer_subtraction_amount(context):
    col_a = embedded("A You")
    fs2_note_1 = embedded("Include Spouse if Filing")
    fs2_note_2 = embedded("Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_subtraction_amount.subtraction_4",
        type="money",
        label="Your supplemental subtraction 4 amount",
        description="Your amount (include spouse if Filing Status 2) for the fourth supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 10, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note_1, fs2_note_2, supp_instr])
    return value(amount, evidence=[col_a, fs2_note_1, fs2_note_2, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_32", type="text", mode="user_entry")
def schedule_py_adjs_line_11_subtraction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    code = fact(
        context,
        "subtraction_code.subtraction_5",
        type="text",
        label="Supplemental subtraction 5 code",
        description="2-digit subtraction code for the fifth supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 11.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_33", type="money", mode="user_entry")
def schedule_py_adjs_line_11_spouse_subtraction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_subtraction_amount.subtraction_5",
        type="money",
        label="Spouse supplemental subtraction 5 amount",
        description="Spouse's amount for the fifth supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 11, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_34", type="money", mode="user_entry")
def schedule_py_adjs_line_11_taxpayer_subtraction_amount(context):
    col_a = embedded("A You")
    fs2_note_1 = embedded("Include Spouse if Filing")
    fs2_note_2 = embedded("Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each subtraction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_subtraction_amount.subtraction_5",
        type="money",
        label="Your supplemental subtraction 5 amount",
        description="Your amount (include spouse if Filing Status 2) for the fifth supplemental subtraction from federal adjusted gross income on Schedule PY ADJS, Line 11, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note_1, fs2_note_2, supp_instr])
    return value(amount, evidence=[col_a, fs2_note_1, fs2_note_2, supp_instr])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_35",
    type="money",
    mode="calculated",
    provides="spouse_total_conformity_subtractions",
)
def schedule_py_adjs_line_12_spouse_total_conformity_subtractions(context):
    line_12_heading = embedded("12.Total Conformity Subtractions. Include the amount from Line 12")
    line_12_cont = embedded("in total of all subtractions on Line 7 of Schedule 760PY ADJ. ....")
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    line_7 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_21", type="money", blank="zero")
    line_8 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_24", type="money", blank="zero")
    line_9 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_27", type="money", blank="zero")
    line_10 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_30", type="money", blank="zero")
    line_11 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_33", type="money", blank="zero")
    total = line_7 + line_8 + line_9 + line_10 + line_11
    return value(total, evidence=[line_12_heading, line_12_cont, col_b, fs4_only])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_36",
    type="money",
    mode="calculated",
    provides="taxpayer_total_conformity_subtractions",
)
def schedule_py_adjs_line_12_taxpayer_total_conformity_subtractions(context):
    line_12_heading = embedded("12.Total Conformity Subtractions. Include the amount from Line 12")
    line_12_cont = embedded("in total of all subtractions on Line 7 of Schedule 760PY ADJ. ....")
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    line_7 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_22", type="money", blank="zero")
    line_8 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_25", type="money", blank="zero")
    line_9 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_28", type="money", blank="zero")
    line_10 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_31", type="money", blank="zero")
    line_11 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_34", type="money", blank="zero")
    total = line_7 + line_8 + line_9 + line_10 + line_11
    return value(total, evidence=[line_12_heading, line_12_cont, col_a, fs2_note])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_37", type="text", mode="user_entry")
def schedule_py_adjs_line_13_deduction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    code = fact(
        context,
        "deduction_code.deduction_1",
        type="text",
        label="Supplemental deduction 1 code",
        description="3-digit deduction code for the first supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 13.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_38", type="money", mode="user_entry")
def schedule_py_adjs_line_13_spouse_deduction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_deduction_amount.deduction_1",
        type="money",
        label="Spouse supplemental deduction 1 amount",
        description="Spouse's amount for the first supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 13, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_39", type="money", mode="user_entry")
def schedule_py_adjs_line_13_taxpayer_deduction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_deduction_amount.deduction_1",
        type="money",
        label="Your supplemental deduction 1 amount",
        description="Your amount (include spouse if Filing Status 2) for the first supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 13, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_40", type="text", mode="user_entry")
def schedule_py_adjs_line_14_deduction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    code = fact(
        context,
        "deduction_code.deduction_2",
        type="text",
        label="Supplemental deduction 2 code",
        description="3-digit deduction code for the second supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 14.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_41", type="money", mode="user_entry")
def schedule_py_adjs_line_14_spouse_deduction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_deduction_amount.deduction_2",
        type="money",
        label="Spouse supplemental deduction 2 amount",
        description="Spouse's amount for the second supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 14, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_42", type="money", mode="user_entry")
def schedule_py_adjs_line_14_taxpayer_deduction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_deduction_amount.deduction_2",
        type="money",
        label="Your supplemental deduction 2 amount",
        description="Your amount (include spouse if Filing Status 2) for the second supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 14, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_43", type="text", mode="user_entry")
def schedule_py_adjs_line_15_deduction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    code = fact(
        context,
        "deduction_code.deduction_3",
        type="text",
        label="Supplemental deduction 3 code",
        description="3-digit deduction code for the third supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 15.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_44", type="money", mode="user_entry")
def schedule_py_adjs_line_15_spouse_deduction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_deduction_amount.deduction_3",
        type="money",
        label="Spouse supplemental deduction 3 amount",
        description="Spouse's amount for the third supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 15, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_45", type="money", mode="user_entry")
def schedule_py_adjs_line_15_taxpayer_deduction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_deduction_amount.deduction_3",
        type="money",
        label="Your supplemental deduction 3 amount",
        description="Your amount (include spouse if Filing Status 2) for the third supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 15, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_46", type="text", mode="user_entry")
def schedule_py_adjs_line_16_deduction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    code = fact(
        context,
        "deduction_code.deduction_4",
        type="text",
        label="Supplemental deduction 4 code",
        description="3-digit deduction code for the fourth supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 16.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_47", type="money", mode="user_entry")
def schedule_py_adjs_line_16_spouse_deduction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_deduction_amount.deduction_4",
        type="money",
        label="Spouse supplemental deduction 4 amount",
        description="Spouse's amount for the fourth supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 16, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_48", type="money", mode="user_entry")
def schedule_py_adjs_line_16_taxpayer_deduction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_deduction_amount.deduction_4",
        type="money",
        label="Your supplemental deduction 4 amount",
        description="Your amount (include spouse if Filing Status 2) for the fourth supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 16, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])

@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_49", type="text", mode="user_entry")
def schedule_py_adjs_line_17_deduction_code(context):
    code_label = embedded("Code")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    code = fact(
        context,
        "deduction_code.deduction_5",
        type="text",
        label="Supplemental deduction 5 code",
        description="3-digit deduction code for the fifth supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 17.",
    )
    if code is None:
        return no_value(evidence=[code_label, supp_instr])
    return value(code, evidence=[code_label, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_50", type="money", mode="user_entry")
def schedule_py_adjs_line_17_spouse_deduction_amount(context):
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    amount = fact(
        context,
        "spouse_deduction_amount.deduction_5",
        type="money",
        label="Spouse supplemental deduction 5 amount",
        description="Spouse's amount for the fifth supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 17, Column B (Filing Status 4 only).",
    )
    if amount is None:
        return no_value(evidence=[col_b, fs4_only, supp_instr])
    return value(amount, evidence=[col_b, fs4_only, supp_instr])


@field_rule(target="va.source_documents.2025_schedule_py_adjs.page_1.field_51", type="money", mode="user_entry")
def schedule_py_adjs_line_17_taxpayer_deduction_amount(context):
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    supp_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule 760PY ADJ, use the supplemental Schedule PY\nADJS to provide the code and amount for each deduction\nin excess of 3.",
    )
    amount = fact(
        context,
        "taxpayer_deduction_amount.deduction_5",
        type="money",
        label="Your supplemental deduction 5 amount",
        description="Your amount (include spouse if Filing Status 2) for the fifth supplemental deduction from Virginia adjusted gross income on Schedule PY ADJS, Line 17, Column A.",
    )
    if amount is None:
        return no_value(evidence=[col_a, fs2_note, supp_instr])
    return value(amount, evidence=[col_a, fs2_note, supp_instr])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_52",
    type="money",
    mode="calculated",
    provides="spouse_total_conformity_deductions",
)
def schedule_py_adjs_line_18_spouse_total_conformity_deductions(context):
    line_18_text = embedded(
        "18.Total Conformity Deductions. Include the amount from Line 18\nin total of all deductions on Line 9 of Schedule 760PY ADJ. ...."
    )
    col_b = embedded("B Spouse")
    fs4_only = embedded("Filing Status 4 ONLY")
    status = choice(
        context,
        "filing_status",
        label="Virginia filing status",
        description="Filing status claimed on Form 760PY.",
        options={
            "single": "1 - Single",
            "married_filing_jointly": "2 - Married Filing Jointly",
            "married_filing_separately": "3 - Married Filing Separately",
            "married_filing_combined": "4 - Married Filing Separately on This Combined Return",
        },
    )
    if status != "married_filing_combined":
        return no_value(evidence=[col_b, fs4_only])
    line_13 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_38", type="money", blank="zero")
    line_14 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_41", type="money", blank="zero")
    line_15 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_44", type="money", blank="zero")
    line_16 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_47", type="money", blank="zero")
    line_17 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_50", type="money", blank="zero")
    total = line_13 + line_14 + line_15 + line_16 + line_17
    return value(total, evidence=[line_18_text, col_b, fs4_only])


@field_rule(
    target="va.source_documents.2025_schedule_py_adjs.page_1.field_53",
    type="money",
    mode="calculated",
    provides="taxpayer_total_conformity_deductions",
)
def schedule_py_adjs_line_18_taxpayer_total_conformity_deductions(context):
    line_18_text = embedded(
        "18.Total Conformity Deductions. Include the amount from Line 18\nin total of all deductions on Line 9 of Schedule 760PY ADJ. ...."
    )
    col_a = embedded("A You")
    fs2_note = embedded("Include Spouse if Filing Status 2")
    line_13 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_39", type="money", blank="zero")
    line_14 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_42", type="money", blank="zero")
    line_15 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_45", type="money", blank="zero")
    line_16 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_48", type="money", blank="zero")
    line_17 = field(context, "va.source_documents.2025_schedule_py_adjs.page_1.field_51", type="money", blank="zero")
    total = line_13 + line_14 + line_15 + line_16 + line_17
    return value(total, evidence=[line_18_text, col_a, fs2_note])
