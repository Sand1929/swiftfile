@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule_adj_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    source = embedded("Social Security Number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_2",
    type="text",
    mode="calculated",
    provides="schedule_adj_taxpayer_name",
)
def schedule_adj_taxpayer_name(context):
    first = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    middle = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Your middle initial",
    )
    last = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your last name including suffix",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    source = embedded("Name(s) as shown on Virginia return")

    primary_name = ""
    if first is not None and first != "":
        primary_name = first
    if middle is not None and middle != "":
        if primary_name == "":
            primary_name = middle
        else:
            primary_name = primary_name + " " + middle
    if last is not None and last != "":
        if primary_name == "":
            primary_name = last
        else:
            primary_name = primary_name + " " + last

    spouse_name = ""
    if filing_status in ("2", "married_filing_jointly"):
        spouse_first = fact(
            context,
            "spouse_first_name",
            type="text",
            label="Spouse's first name",
        )
        spouse_middle = fact(
            context,
            "spouse_middle_initial",
            type="text",
            label="Spouse's middle initial",
        )
        spouse_last = fact(
            context,
            "spouse_last_name",
            type="text",
            label="Spouse's last name including suffix",
        )
        if spouse_first is not None and spouse_first != "":
            spouse_name = spouse_first
        if spouse_middle is not None and spouse_middle != "":
            if spouse_name == "":
                spouse_name = spouse_middle
            else:
                spouse_name = spouse_name + " " + spouse_middle
        if spouse_last is not None and spouse_last != "":
            if spouse_name == "":
                spouse_name = spouse_last
            else:
                spouse_name = spouse_name + " " + spouse_last

    if primary_name == "" and spouse_name == "":
        return no_value(evidence=[source])
    if spouse_name == "":
        return value(text(primary_name), evidence=[source])
    if primary_name == "":
        return value(text(spouse_name), evidence=[source])
    return value(text(primary_name + " & " + spouse_name), evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_3",
    type="money",
    mode="user_entry",
)
def interest_on_obligations_of_other_states(context):
    interest = fact(
        context,
        "interest_obligations_other_states",
        type="money",
        label="Interest on obligations of other states",
        description="Interest on obligations of other states, exempt from federal income tax but not from state tax.",
    )
    source = embedded("Interest on obligations of other states, exempt from federal income tax but not from state tax")
    if interest is None:
        return no_value(evidence=[source])
    return value(interest, evidence=[source])

@field_rule(target="va.source_documents.2025_schedule_adj.page_1.field_4", type="money", mode="user_entry")
def conformity_addition(context):
    amount = fact(
        context,
        "conformity_addition",
        type="money",
        label="CONFORMITY ADDITION - SEE INSTRUCTIONS.",
    )
    if amount is None:
        return no_value(evidence=[embedded("2a. CONFORMITY ADDITION - SEE INSTRUCTIONS. ...................................................................... 2a")])
    return value(amount, evidence=[embedded("2a. CONFORMITY ADDITION - SEE INSTRUCTIONS. ...................................................................... 2a")])

@field_rule(target="va.source_documents.2025_schedule_adj.page_1.field_5", type="text", mode="user_entry")
def other_addition_code_1(context):
    code = fact(
        context,
        "other_addition_code.addition_1",
        type="text",
        label="Other Addition Code",
    )
    if code is None:
        return no_value(evidence=[embedded("2b.– 2c. Refer to the Form 760 instructions for Other Addition Codes.")])
    return value(code, evidence=[embedded("2b.– 2c. Refer to the Form 760 instructions for Other Addition Codes.")])

@field_rule(target="va.source_documents.2025_schedule_adj.page_1.field_6", type="money", mode="user_entry")
def other_addition_amount_1(context):
    amount = fact(
        context,
        "other_addition_amount.addition_1",
        type="money",
        label="Other additions to federal adjusted gross income dollar amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Dollar Amount")])

@field_rule(target="va.source_documents.2025_schedule_adj.page_1.field_7", type="text", mode="user_entry")
def other_addition_code_2(context):
    code = fact(
        context,
        "other_addition_code.addition_2",
        type="text",
        label="Other Addition Code",
    )
    if code is None:
        return no_value(evidence=[embedded("2b.– 2c. Refer to the Form 760 instructions for Other Addition Codes.")])
    return value(code, evidence=[embedded("2b.– 2c. Refer to the Form 760 instructions for Other Addition Codes.")])

@field_rule(target="va.source_documents.2025_schedule_adj.page_1.field_8", type="money", mode="user_entry")
def other_addition_amount_2(context):
    amount = fact(
        context,
        "other_addition_amount.addition_2",
        type="money",
        label="Other additions to federal adjusted gross income dollar amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("Dollar Amount")])
    return value(amount, evidence=[embedded("Dollar Amount")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_9",
    type="money",
    mode="calculated",
    provides="schedule_adj_total_additions",
)
def schedule_adj_total_additions(context):
    line_1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_3",
        type="money",
        blank="zero",
    )
    line_2a = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_6",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_8",
        type="money",
        blank="zero",
    )
    adjs_additions = semantic_value(
        context,
        "schedule_adjs.additions.total",
        type="money",
        blank="zero",
    )
    form_source = embedded(
        "Total Additions. Add Lines 1 and 2a - 2c. Enter here and on Form 760, Line 2"
    )
    total_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0001",
        "Add Lines 1 through 2c and enter the total in the box. Enter\nthis amount on Line 2 of Virginia Form 760.",
    )
    adjs_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0001",
        "If claiming more than two additions on Lines 2b-2c of\nSchedule ADJ, use the supplemental Schedule ADJS\nto provide the code and amount for each addition in\nexcess of two. Enter the total of all additions on Line 3\nof Schedule ADJ and fill in the oval at the bottom of\nthe form.",
    )
    total = line_1 + line_2a + line_2b + line_2c + adjs_additions
    return value(total, evidence=[form_source, total_instr, adjs_instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_10",
    type="money",
    mode="user_entry",
)
def income_from_us_obligations_exempt_from_state_tax(context):
    amount = fact(
        context,
        "income_us_obligations_exempt_state_tax",
        type="money",
        label="Income from U.S. obligations exempt from state tax",
        description="Income (interest, dividends, or gains) from obligations or securities of the U.S. included in federal adjusted gross income and exempt from Virginia state income tax.",
    )
    form_source = embedded(
        "Income (interest, dividends, or gains) from obligations or securities of the U.S. exempt\nfrom state income tax, but not from federal tax"
    )
    instr_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "Enter the amount of any income (interest, dividends and gain)\nfrom obligations of the U.S. that are included in your federal\nadjusted gross income, but are exempt from Virginia state tax.",
    )
    if amount is None:
        return no_value(evidence=[form_source, instr_source])
    return value(amount, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_11",
    type="money",
    mode="user_entry",
)
def taxpayer_disability_subtraction(context):
    amount = fact(
        context,
        "taxpayer_disability_subtraction",
        type="money",
        label="Your disability subtraction",
        description="Disability income reported as wages (or payments in lieu of wages) on your federal return for permanent and total disability, up to $20,000.",
    )
    form_source = embedded("5a. Enter YOUR disability subtraction")
    instr_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "Individuals can\nsubtract up to $20,000 of disability income, as defined under\nIRC § 22(c)(2)(b)(iii).\n\nEnter YOUR subtraction on Line 5a and your SPOUSE’S\nsubtraction on Line 5b.",
    )
    if amount is None:
        return no_value(evidence=[form_source, instr_source])
    clamped = min(max(amount, dollars(0)), dollars(20000))
    return value(clamped, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_12",
    type="money",
    mode="user_entry",
)
def spouse_disability_subtraction(context):
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    form_source = embedded("5b. Enter SPOUSE’s disability subtraction")
    instr_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "On joint returns, each\nspouse can qualify for the deduction. Individuals can\nsubtract up to $20,000 of disability income, as defined under\nIRC § 22(c)(2)(b)(iii).\n\nEnter YOUR subtraction on Line 5a and your SPOUSE’S\nsubtraction on Line 5b.",
    )
    if filing_status not in ("2", "married_filing_jointly"):
        return no_value(evidence=[form_source, instr_source])
    amount = fact(
        context,
        "spouse_disability_subtraction",
        type="money",
        label="Spouse's disability subtraction",
        description="Spouse's disability income reported as wages (or payments in lieu of wages) on your federal return for permanent and total disability, up to $20,000.",
    )
    if amount is None:
        return no_value(evidence=[form_source, instr_source])
    clamped = min(max(amount, dollars(0)), dollars(20000))
    return value(clamped, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_13",
    type="money",
    mode="user_entry",
)
def conformity_subtraction(context):
    amount = fact(
        context,
        "conformity_subtraction",
        type="money",
        label="CONFORMITY SUBTRACTION - SEE INSTRUCTIONS.",
    )
    if amount is None:
        return no_value(evidence=[embedded("6a. CONFORMITY SUBTRACTION - SEE INSTRUCTIONS............................................................... 6a")])
    return value(amount, evidence=[embedded("6a. CONFORMITY SUBTRACTION - SEE INSTRUCTIONS............................................................... 6a")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_14",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_1(context):
    code = fact(
        context,
        "other_subtraction_code.subtraction_1",
        type="text",
        label="Other Subtraction Code",
    )
    if code is None:
        return no_value(evidence=[embedded("6b.– 6d. Refer to the Form 760 instructions for Other Subtraction Codes.")])
    return value(code, evidence=[embedded("6b.– 6d. Refer to the Form 760 instructions for Other Subtraction Codes.")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_15",
    type="money",
    mode="user_entry",
)
def other_subtraction_amount_1(context):
    amount = fact(
        context,
        "other_subtraction_amount.subtraction_1",
        type="money",
        label="Other subtractions as provided in instructions dollar amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("6b")])
    return value(amount, evidence=[embedded("6b")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_16",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_2(context):
    code = fact(
        context,
        "other_subtraction_code.subtraction_2",
        type="text",
        label="Other Subtraction Code",
    )
    if code is None:
        return no_value(evidence=[embedded("6b.– 6d. Refer to the Form 760 instructions for Other Subtraction Codes.")])
    return value(code, evidence=[embedded("6b.– 6d. Refer to the Form 760 instructions for Other Subtraction Codes.")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_17",
    type="money",
    mode="user_entry",
)
def other_subtraction_amount_2(context):
    amount = fact(
        context,
        "other_subtraction_amount.subtraction_2",
        type="money",
        label="Other subtractions as provided in instructions dollar amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("6c")])
    return value(amount, evidence=[embedded("6c")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_18",
    type="text",
    mode="user_entry",
)
def other_subtraction_code_3(context):
    code = fact(
        context,
        "other_subtraction_code.subtraction_3",
        type="text",
        label="Other Subtraction Code",
    )
    if code is None:
        return no_value(evidence=[embedded("6b.– 6d. Refer to the Form 760 instructions for Other Subtraction Codes.")])
    return value(code, evidence=[embedded("6b.– 6d. Refer to the Form 760 instructions for Other Subtraction Codes.")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_19",
    type="money",
    mode="user_entry",
)
def other_subtraction_amount_3(context):
    amount = fact(
        context,
        "other_subtraction_amount.subtraction_3",
        type="money",
        label="Other subtractions as provided in instructions dollar amount",
    )
    if amount is None:
        return no_value(evidence=[embedded("6d")])
    return value(amount, evidence=[embedded("6d")])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_20",
    type="money",
    mode="calculated",
    provides="schedule_adj_total_subtractions",
)
def schedule_adj_total_subtractions(context):
    f10 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_10", type="money")
    f11 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_11", type="money")
    f12 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_12", type="money")
    f13 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_13", type="money")
    f15 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_15", type="money")
    f17 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_17", type="money")
    f19 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_19", type="money")
    adjs = semantic_value(context, "schedule_adjs.subtractions.total", type="money", blank="zero")
    source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "Add Lines 4 through 6d. Enter\nthe sum in the box to the right and on Line 7 of Form 760.",
    )
    if (
        f10 is None
        and f11 is None
        and f12 is None
        and f13 is None
        and f15 is None
        and f17 is None
        and f19 is None
        and (adjs is None or adjs == dollars(0))
    ):
        return no_value(evidence=[source])
    line_4 = field(context, "va.source_documents.2025_schedule_adj.page_1.field_10", type="money", blank="zero")
    line_5a = field(context, "va.source_documents.2025_schedule_adj.page_1.field_11", type="money", blank="zero")
    line_5b = field(context, "va.source_documents.2025_schedule_adj.page_1.field_12", type="money", blank="zero")
    line_6a = field(context, "va.source_documents.2025_schedule_adj.page_1.field_13", type="money", blank="zero")
    line_6b = field(context, "va.source_documents.2025_schedule_adj.page_1.field_15", type="money", blank="zero")
    line_6c = field(context, "va.source_documents.2025_schedule_adj.page_1.field_17", type="money", blank="zero")
    line_6d = field(context, "va.source_documents.2025_schedule_adj.page_1.field_19", type="money", blank="zero")
    total = line_4 + line_5a + line_5b + line_6a + line_6b + line_6c + line_6d + adjs
    return value(total, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_21",
    type="text",
    mode="user_entry",
)
def deduction_code_1(context):
    code = fact(
        context,
        "deduction_code.deduction_1",
        type="text",
        label="Deduction code (Line 8a)",
        description="3-digit code for your first deduction from Virginia adjusted gross income on Line 8a.",
    )
    form_text = embedded("8.\nRefer to the Form 760 instructions for Deduction Codes.")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "On Lines 8a-8c, enter the 3-digit code, listed in the following\ntable, in the boxes on Schedule ADJ, followed by the amount,\nfor any deductions from Virginia adjusted gross income in",
    )
    if code is None:
        return no_value(evidence=[form_text, instr])
    return value(code, evidence=[form_text, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def deduction_is_loss_1(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_21",
        type="text",
    )
    form_loss = embedded("loss")
    loss_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "117":
        recovery_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(boolean(True), evidence=[form_loss, loss_rule, recovery_rule])
    if code == "112":
        bank_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0004",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        is_loss = fact(
            context,
            "deduction_is_loss.deduction_1",
            type="boolean",
            label="Line 8a deduction is a loss (Code 112)",
            description="Check if your net Virginia Bank Franchise Tax deduction (Code 112) on Line 8a is negative (a loss).",
        )
        if is_loss is None:
            return no_value(evidence=[form_loss, loss_rule, bank_rule])
        return value(is_loss, evidence=[form_loss, loss_rule, bank_rule])
    return no_value(evidence=[form_loss, loss_rule])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_23",
    type="money",
    mode="user_entry",
)
def deduction_amount_1(context):
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_22",
        type="boolean",
    )
    amount = fact(
        context,
        "deduction_amount.deduction_1",
        type="money",
        label="Deduction amount (Line 8a)",
        description="Dollar amount of your first deduction from Virginia adjusted gross income on Line 8a.",
    )
    form_line = embedded("8a")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "On Lines 8a-8c, enter the 3-digit code, listed in the following\ntable, in the boxes on Schedule ADJ, followed by the amount,\nfor any deductions from Virginia adjusted gross income in",
    )
    if amount is None:
        return no_value(evidence=[form_line, instr])
    if is_loss is True:
        loss_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
        )
        return value(abs(amount), evidence=[form_line, instr, loss_rule])
    return value(amount, evidence=[form_line, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_24",
    type="text",
    mode="user_entry",
)
def deduction_code_2(context):
    code = fact(
        context,
        "deduction_code.deduction_2",
        type="text",
        label="Deduction code (Line 8b)",
        description="3-digit code for your second deduction from Virginia adjusted gross income on Line 8b.",
    )
    form_text = embedded("8.\nRefer to the Form 760 instructions for Deduction Codes.")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "On Lines 8a-8c, enter the 3-digit code, listed in the following\ntable, in the boxes on Schedule ADJ, followed by the amount,\nfor any deductions from Virginia adjusted gross income in",
    )
    if code is None:
        return no_value(evidence=[form_text, instr])
    return value(code, evidence=[form_text, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_25",
    type="boolean",
    mode="user_entry",
)
def deduction_is_loss_2(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_24",
        type="text",
    )
    form_loss = embedded("loss")
    loss_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "117":
        recovery_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(boolean(True), evidence=[form_loss, loss_rule, recovery_rule])
    if code == "112":
        bank_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0004",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        is_loss = fact(
            context,
            "deduction_is_loss.deduction_2",
            type="boolean",
            label="Line 8b deduction is a loss (Code 112)",
            description="Check if your net Virginia Bank Franchise Tax deduction (Code 112) on Line 8b is negative (a loss).",
        )
        if is_loss is None:
            return no_value(evidence=[form_loss, loss_rule, bank_rule])
        return value(is_loss, evidence=[form_loss, loss_rule, bank_rule])
    return no_value(evidence=[form_loss, loss_rule])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_26",
    type="money",
    mode="user_entry",
)
def deduction_amount_2(context):
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_25",
        type="boolean",
    )
    amount = fact(
        context,
        "deduction_amount.deduction_2",
        type="money",
        label="Deduction amount (Line 8b)",
        description="Dollar amount of your second deduction from Virginia adjusted gross income on Line 8b.",
    )
    form_line = embedded("8b")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "On Lines 8a-8c, enter the 3-digit code, listed in the following\ntable, in the boxes on Schedule ADJ, followed by the amount,\nfor any deductions from Virginia adjusted gross income in",
    )
    if amount is None:
        return no_value(evidence=[form_line, instr])
    if is_loss is True:
        loss_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
        )
        return value(abs(amount), evidence=[form_line, instr, loss_rule])
    return value(amount, evidence=[form_line, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_27",
    type="text",
    mode="user_entry",
)
def deduction_code_3(context):
    code = fact(
        context,
        "deduction_code.deduction_3",
        type="text",
        label="Deduction code (Line 8c)",
        description="3-digit code for your third deduction from Virginia adjusted gross income on Line 8c.",
    )
    form_text = embedded("8.\nRefer to the Form 760 instructions for Deduction Codes.")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "On Lines 8a-8c, enter the 3-digit code, listed in the following\ntable, in the boxes on Schedule ADJ, followed by the amount,\nfor any deductions from Virginia adjusted gross income in",
    )
    if code is None:
        return no_value(evidence=[form_text, instr])
    return value(code, evidence=[form_text, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_28",
    type="boolean",
    mode="user_entry",
)
def deduction_is_loss_3(context):
    code = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_27",
        type="text",
    )
    form_loss = embedded("loss")
    loss_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    if code == "117":
        recovery_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Enter\nthe amount being recovered as a negative number on\nSchedule ADJ, Line 8.",
        )
        return value(boolean(True), evidence=[form_loss, loss_rule, recovery_rule])
    if code == "112":
        bank_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0004",
            "If this amount is\nnegative you must enter the\namount on Schedule ADJ,\nLine 8a and fill in the box\nmarked “LOSS”",
        )
        is_loss = fact(
            context,
            "deduction_is_loss.deduction_3",
            type="boolean",
            label="Line 8c deduction is a loss (Code 112)",
            description="Check if your net Virginia Bank Franchise Tax deduction (Code 112) on Line 8c is negative (a loss).",
        )
        if is_loss is None:
            return no_value(evidence=[form_loss, loss_rule, bank_rule])
        return value(is_loss, evidence=[form_loss, loss_rule, bank_rule])
    return no_value(evidence=[form_loss, loss_rule])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_29",
    type="money",
    mode="user_entry",
)
def deduction_amount_3(context):
    is_loss = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_28",
        type="boolean",
    )
    amount = fact(
        context,
        "deduction_amount.deduction_3",
        type="money",
        label="Deduction amount (Line 8c)",
        description="Dollar amount of your third deduction from Virginia adjusted gross income on Line 8c.",
    )
    form_line = embedded("8c")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "On Lines 8a-8c, enter the 3-digit code, listed in the following\ntable, in the boxes on Schedule ADJ, followed by the amount,\nfor any deductions from Virginia adjusted gross income in",
    )
    if amount is None:
        return no_value(evidence=[form_line, instr])
    if is_loss is True:
        loss_rule = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
        )
        return value(abs(amount), evidence=[form_line, instr, loss_rule])
    return value(amount, evidence=[form_line, instr])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_30",
    type="boolean",
    mode="calculated",
    provides="total_deductions_is_loss",
)
def schedule_adj_total_deductions_is_loss(context):
    form_line = embedded(
        "9.\nTotal Deductions. Add Lines 8a - 8c. Enter here and on Form 760, Line 13....................................... 9"
    )
    form_loss = embedded("loss")
    line_9_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Add Lines 8a through 8c and enter the total in the box. Enter\nthis amount on Line 13 of your Form 760.",
    )
    adjs_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule ADJ, use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3. Enter the total of all deductions on Line 9\nof Schedule ADJ and fill in the oval at the bottom of the\nform. Be sure to enclose Schedule ADJS with your return.",
    )
    loss_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "Do not fill in the loss box unless you are claiming a bank\nfranchise deduction (Code 112) or a business interest\ndeduction recovery (Code 117).",
    )
    amt1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_23",
        type="money",
        blank="zero",
    )
    loss1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_22",
        type="boolean",
    )
    amt2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_26",
        type="money",
        blank="zero",
    )
    loss2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_25",
        type="boolean",
    )
    amt3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_29",
        type="money",
        blank="zero",
    )
    loss3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_28",
        type="boolean",
    )
    adjs = semantic_value(
        context,
        "schedule_adjs.deductions.total",
        type="money",
        blank="zero",
    )
    adjs_loss = semantic_value(
        context,
        "schedule_adjs.deductions.total.is_loss",
        type="boolean",
    )

    signed1 = -abs(amt1) if loss1 is True else amt1
    signed2 = -abs(amt2) if loss2 is True else amt2
    signed3 = -abs(amt3) if loss3 is True else amt3
    signed_adjs = -abs(adjs) if adjs_loss is True else adjs
    total = signed1 + signed2 + signed3 + signed_adjs

    return value(
        boolean(total < dollars(0)),
        evidence=[form_line, form_loss, line_9_inst, adjs_inst, loss_inst],
    )


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_31",
    type="money",
    mode="calculated",
    provides="schedule_adj_total_deductions",
)
def schedule_adj_total_deductions(context):
    form_line = embedded(
        "9.\nTotal Deductions. Add Lines 8a - 8c. Enter here and on Form 760, Line 13....................................... 9"
    )
    line_9_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Add Lines 8a through 8c and enter the total in the box. Enter\nthis amount on Line 13 of your Form 760.",
    )
    adjs_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule ADJ, use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3. Enter the total of all deductions on Line 9\nof Schedule ADJ and fill in the oval at the bottom of the\nform. Be sure to enclose Schedule ADJS with your return.",
    )
    amt1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_23",
        type="money",
        blank="zero",
    )
    loss1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_22",
        type="boolean",
    )
    amt2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_26",
        type="money",
        blank="zero",
    )
    loss2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_25",
        type="boolean",
    )
    amt3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_29",
        type="money",
        blank="zero",
    )
    loss3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_28",
        type="boolean",
    )
    adjs = semantic_value(
        context,
        "schedule_adjs.deductions.total",
        type="money",
        blank="zero",
    )
    adjs_loss = semantic_value(
        context,
        "schedule_adjs.deductions.total.is_loss",
        type="boolean",
    )

    signed1 = -abs(amt1) if loss1 is True else amt1
    signed2 = -abs(amt2) if loss2 is True else amt2
    signed3 = -abs(amt3) if loss3 is True else amt3
    signed_adjs = -abs(adjs) if adjs_loss is True else adjs
    total = signed1 + signed2 + signed3 + signed_adjs

    if total < dollars(0):
        return value(abs(total), evidence=[form_line, line_9_inst, adjs_inst])
    return value(total, evidence=[form_line, line_9_inst, adjs_inst])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_1.field_32",
    type="boolean",
    mode="calculated",
    provides="schedule_adj_schedule_adjs_used",
)
def schedule_adj_schedule_adjs_used(context):
    form_source = embedded(
        "Use Schedule ADJS if you are claiming more additions, subtractions or deductions than the Schedule ADJ\nallows. Refer to the Form 760 Instructions for Other Codes. Fill in this oval"
    )
    additions_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0001",
        "If claiming more than two additions on Lines 2b-2c of\nSchedule ADJ, use the supplemental Schedule ADJS\nto provide the code and amount for each addition in\nexcess of two. Enter the total of all additions on Line 3\nof Schedule ADJ and fill in the oval at the bottom of\nthe form. Be sure to enclose Schedule ADJS with your\nreturn.",
    )
    subtractions_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0002",
        "If you have more than 3 subtractions on Lines 6b-6d of\nSchedule ADJ, use the supplemental Schedule ADJS\nto provide the code and amount for each subtraction in\nexcess of 3. Enter the total of all subtractions on Line 7\nof Schedule ADJ and fill in the oval at the bottom of the\nform. Be sure to enclose Schedule ADJS with your return.",
    )
    deductions_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "If you have more than 3 deductions on Lines 8a-8c of\nSchedule ADJ, use the supplemental Schedule ADJS\nto provide the code and amount for each deduction in\nexcess of 3. Enter the total of all deductions on Line 9\nof Schedule ADJ and fill in the oval at the bottom of the\nform. Be sure to enclose Schedule ADJS with your return.",
    )
    adjs_additions = semantic_value(
        context,
        "schedule_adjs.additions.total",
        type="money",
        blank="zero",
    )
    adjs_subtractions = semantic_value(
        context,
        "schedule_adjs.subtractions.total",
        type="money",
        blank="zero",
    )
    adjs_deductions = semantic_value(
        context,
        "schedule_adjs.deductions.total",
        type="money",
        blank="zero",
    )
    used = (
        adjs_additions != dollars(0)
        or adjs_subtractions != dollars(0)
        or adjs_deductions != dollars(0)
    )
    return value(
        boolean(used),
        evidence=[form_source, additions_inst, subtractions_inst, deductions_inst],
    )


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_1",
    type="text",
    mode="copied",
)
def schedule_adj_page_2_taxpayer_ssn(context):
    source = embedded("Social Security Number")
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security Number",
        description="Primary taxpayer Social Security Number as shown on Form 760.",
    )
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_2",
    type="text",
    mode="calculated",
    provides="family_vagi_taxpayer_name",
)
def family_vagi_taxpayer_name(context):
    form_source = embedded(
        "Family VAGI\nName\nSocial Security Number\nVirginia Adjusted Gross Income (VAGI)\n\nYou"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Enter your Social Security Number, name and Virginia\nadjusted gross income (VAGI) from Line 9, Form 760.",
    )
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Middle initial",
    )
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name including suffix",
    )

    full_name = ""
    if first_name is not None and first_name != "":
        full_name = first_name
    if middle_initial is not None and middle_initial != "":
        if full_name != "":
            full_name = full_name + " " + middle_initial
        else:
            full_name = middle_initial
    if last_name is not None and last_name != "":
        if full_name != "":
            full_name = full_name + " " + last_name
        else:
            full_name = last_name

    if full_name == "":
        return no_value(evidence=[form_source, inst_source])
    return value(text(full_name), evidence=[form_source, inst_source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_3",
    type="text",
    mode="copied",
)
def family_vagi_taxpayer_ssn(context):
    form_source = embedded(
        "Family VAGI\nName\nSocial Security Number\nVirginia Adjusted Gross Income (VAGI)\n\nYou"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Enter your Social Security Number, name and Virginia\nadjusted gross income (VAGI) from Line 9, Form 760.",
    )
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security Number",
        description="Primary taxpayer Social Security Number as shown on Form 760.",
    )
    if ssn is None:
        return no_value(evidence=[form_source, inst_source])
    return value(ssn, evidence=[form_source, inst_source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_4",
    type="money",
    mode="copied",
)
def family_vagi_taxpayer_vagi(context):
    form_source = embedded(
        "Family VAGI\nName\nSocial Security Number\nVirginia Adjusted Gross Income (VAGI)\n\nYou"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Enter your Social Security Number, name and Virginia\nadjusted gross income (VAGI) from Line 9, Form 760.",
    )
    vagi = semantic_value(
        context,
        "virginia_adjusted_gross_income",
        type="money",
    )
    vagi_is_loss = semantic_value(
        context,
        "virginia_adjusted_gross_income_is_loss",
        type="boolean",
    )
    if vagi is None:
        return no_value(evidence=[form_source, inst_source])
    if vagi_is_loss is True:
        return value(-abs(vagi), evidence=[form_source, inst_source])
    return value(vagi, evidence=[form_source, inst_source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_5",
    type="text",
    mode="calculated",
    provides="family_vagi_spouse_name",
)
def family_vagi_spouse_name(context):
    form_source = embedded(
        "Family VAGI\nName\nSocial Security Number\nVirginia Adjusted Gross Income (VAGI)\n\nYou\n\nSpouse"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "For\nall married taxpayers, enter your spouse’s Social Security\nNumber and name, and then follow the instructions below\nfor your filing status:",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    if filing_status not in ("2", "3", "married_filing_jointly", "married_filing_separately"):
        return no_value(evidence=[form_source, inst_source])

    full_name = ""
    if filing_status in ("3", "married_filing_separately"):
        spouse_sep_name = fact(
            context,
            "spouse_name_filing_separately",
            type="text",
            label="Spouse's name (Married Filing Separately)",
        )
        if spouse_sep_name is not None and spouse_sep_name != "":
            full_name = spouse_sep_name
    else:
        first_name = fact(
            context,
            "spouse_first_name",
            type="text",
            label="Spouse's first name",
        )
        middle_initial = fact(
            context,
            "spouse_middle_initial",
            type="text",
            label="Spouse's middle initial",
        )
        last_name = fact(
            context,
            "spouse_last_name",
            type="text",
            label="Spouse's last name including suffix",
        )
        if first_name is not None and first_name != "":
            full_name = first_name
        if middle_initial is not None and middle_initial != "":
            if full_name != "":
                full_name = full_name + " " + middle_initial
            else:
                full_name = middle_initial
        if last_name is not None and last_name != "":
            if full_name != "":
                full_name = full_name + " " + last_name
            else:
                full_name = last_name

    if full_name == "":
        return no_value(evidence=[form_source, inst_source])
    return value(text(full_name), evidence=[form_source, inst_source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_6",
    type="text",
    mode="copied",
)
def family_vagi_spouse_ssn(context):
    form_source = embedded(
        "Family VAGI\nName\nSocial Security Number\nVirginia Adjusted Gross Income (VAGI)\n\nYou\n\nSpouse"
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "For\nall married taxpayers, enter your spouse’s Social Security\nNumber and name, and then follow the instructions below\nfor your filing status:",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    if filing_status not in ("2", "3", "married_filing_jointly", "married_filing_separately"):
        return no_value(evidence=[form_source, inst_source])
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number as shown on Form 760.",
    )
    if ssn is None:
        return no_value(evidence=[form_source, inst_source])
    return value(ssn, evidence=[form_source, inst_source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_7",
    type="money",
    mode="user_entry",
)
def family_vagi_spouse_vagi(context):
    form_source = embedded(
        "Family VAGI\nName\nSocial Security Number\nVirginia Adjusted Gross Income (VAGI)\n\nYou\n\nSpouse"
    )
    joint_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "• Filing Status 2, Married Filing Jointly: If you entered\nthe joint VAGI for both you and your spouse exactly as\nshown on Line 9, Form 760, of your joint return, you\ndo not need to enter a separate VAGI for your spouse.",
    )
    mfs_inst = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "• Filing Status 3, Married Filing Separately: To claim the\ncredit, you are required to provide your spouse’s VAGI.",
    )
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    if filing_status not in ("3", "married_filing_separately"):
        return no_value(evidence=[form_source, joint_inst, mfs_inst])
    spouse_vagi = fact(
        context,
        "family_member_vagi.spouse",
        type="money",
        label="Spouse's Virginia Adjusted Gross Income (VAGI)",
        description="Spouse's VAGI from Line 9 of spouse's separate Form 760, or computed as if required to file a Virginia resident Form 760.",
    )
    if spouse_vagi is None:
        return no_value(evidence=[form_source, mfs_inst])
    return value(spouse_vagi, evidence=[form_source, mfs_inst])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_8",
    type="text",
    mode="user_entry",
)
def family_member_name_dependent_1(context):
    name = fact(
        context,
        "family_member_name.dependent_1",
        type="text",
        label="Family VAGI Name Dependent 1",
    )
    source = embedded("Dependent")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_9",
    type="text",
    mode="user_entry",
)
def family_member_ssn_dependent_1(context):
    ssn = fact(
        context,
        "family_member_ssn.dependent_1",
        type="text",
        label="Family VAGI Social Security Number Dependent 1",
    )
    source = embedded("Social Security Number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_10",
    type="money",
    mode="user_entry",
)
def family_member_vagi_dependent_1(context):
    vagi = fact(
        context,
        "family_member_vagi.dependent_1",
        type="money",
        label="Family VAGI Virginia Adjusted Gross Income (VAGI) Dependent 1",
    )
    source = embedded("Virginia Adjusted Gross Income (VAGI)")
    if vagi is None:
        return no_value(evidence=[source])
    return value(vagi, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_11",
    type="text",
    mode="user_entry",
)
def family_member_name_dependent_2(context):
    name = fact(
        context,
        "family_member_name.dependent_2",
        type="text",
        label="Family VAGI Name Dependent 2",
    )
    source = embedded("Dependent")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_12",
    type="text",
    mode="user_entry",
)
def family_member_ssn_dependent_2(context):
    ssn = fact(
        context,
        "family_member_ssn.dependent_2",
        type="text",
        label="Family VAGI Social Security Number Dependent 2",
    )
    source = embedded("Social Security Number")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_13",
    type="money",
    mode="user_entry",
)
def family_member_vagi_dependent_2(context):
    source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "if\nany of your dependents had income, enter the VAGI for each\ndependent.",
    )
    vagi = fact(
        context,
        "family_member_vagi.dependent_2",
        type="money",
        label="Family VAGI Virginia Adjusted Gross Income (VAGI) Dependent 2",
        description="Your second dependent's Virginia adjusted gross income, if that dependent had income",
    )
    if vagi is None:
        return no_value(evidence=[embedded("your second dependent's Virginia Adjusted Gross Income"), source])
    return value(vagi, evidence=[embedded("your second dependent's Virginia Adjusted Gross Income"), source])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_14",
    type="boolean",
    mode="calculated",
    provides="total_family_vagi_is_loss",
)
def total_family_vagi_loss_box(context):
    source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Add the VAGI amounts and enter the total. This is your\nfamily VAGI.",
    )
    total_label = embedded("Enter total Family VAGI here.")
    loss_label = embedded("loss")
    schedule_label = embedded("attach schedule listing the name, SSN, & VAGI.")
    you = field(context, "va.source_documents.2025_schedule_adj.page_2.field_4", type="money")
    sp = field(context, "va.source_documents.2025_schedule_adj.page_2.field_7", type="money")
    d1 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_10", type="money")
    d2 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_13", type="money")
    extra = fact(
        context,
        "family_vagi.additional_members.total_vagi",
        type="money",
        label="Total VAGI of additional family members on enclosed schedule",
        description="Sum of the VAGI of family members beyond the four rows of the Schedule ADJ Family VAGI table, as listed on your enclosed schedule (enter a loss as a negative amount)",
    )
    if extra is not None:
        supporting(
            context,
            "family_vagi.additional_members.schedule",
            type="text",
            label="Additional family member (name, SSN, and VAGI)",
            evidence=[schedule_label],
            repeatable=True,
        )
    if you is None and sp is None and d1 is None and d2 is None and extra is None:
        return no_value(evidence=[source, total_label, loss_label])
    you_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_4", type="money", blank="zero")
    sp_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_7", type="money", blank="zero")
    d1_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_10", type="money", blank="zero")
    d2_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_13", type="money", blank="zero")
    extra_amt = dollars(0)
    if extra is not None:
        extra_amt = extra
    total = you_amt + sp_amt + d1_amt + d2_amt + extra_amt
    return value(boolean(total < dollars(0)), evidence=[source, total_label, loss_label, schedule_label])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_15",
    type="money",
    mode="calculated",
    provides="total_family_vagi",
)
def total_family_vagi_amount(context):
    source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Add the VAGI amounts and enter the total. This is your\nfamily VAGI.",
    )
    total_label = embedded("Enter total Family VAGI here.")
    schedule_label = embedded("attach schedule listing the name, SSN, & VAGI.")
    you = field(context, "va.source_documents.2025_schedule_adj.page_2.field_4", type="money")
    sp = field(context, "va.source_documents.2025_schedule_adj.page_2.field_7", type="money")
    d1 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_10", type="money")
    d2 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_13", type="money")
    extra = fact(
        context,
        "family_vagi.additional_members.total_vagi",
        type="money",
        label="Total VAGI of additional family members on enclosed schedule",
        description="Sum of the VAGI of family members beyond the four rows of the Schedule ADJ Family VAGI table, as listed on your enclosed schedule (enter a loss as a negative amount)",
    )
    if extra is not None:
        supporting(
            context,
            "family_vagi.additional_members.schedule",
            type="text",
            label="Additional family member (name, SSN, and VAGI)",
            evidence=[schedule_label],
            repeatable=True,
        )
    if you is None and sp is None and d1 is None and d2 is None and extra is None:
        return no_value(evidence=[source, total_label])
    you_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_4", type="money", blank="zero")
    sp_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_7", type="money", blank="zero")
    d1_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_10", type="money", blank="zero")
    d2_amt = field(context, "va.source_documents.2025_schedule_adj.page_2.field_13", type="money", blank="zero")
    extra_amt = dollars(0)
    if extra is not None:
        extra_amt = extra
    total = you_amt + sp_amt + d1_amt + d2_amt + extra_amt
    return value(abs(total), evidence=[source, total_label, schedule_label])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_16",
    type="whole_number",
    mode="calculated",
    provides="total_exemptions_in_table",
)
def total_family_members_line_11(context):
    source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Enter the number of family members listed in Line 10.",
    )
    label = embedded("Enter the total number of exemptions reported in the table above. Next, refer to the Poverty")
    you_name = field(context, "va.source_documents.2025_schedule_adj.page_2.field_2", type="text")
    you_ssn = field(context, "va.source_documents.2025_schedule_adj.page_2.field_3", type="text")
    you_vagi = field(context, "va.source_documents.2025_schedule_adj.page_2.field_4", type="money")
    sp_name = field(context, "va.source_documents.2025_schedule_adj.page_2.field_5", type="text")
    sp_ssn = field(context, "va.source_documents.2025_schedule_adj.page_2.field_6", type="text")
    sp_vagi = field(context, "va.source_documents.2025_schedule_adj.page_2.field_7", type="money")
    d1_name = field(context, "va.source_documents.2025_schedule_adj.page_2.field_8", type="text")
    d1_ssn = field(context, "va.source_documents.2025_schedule_adj.page_2.field_9", type="text")
    d1_vagi = field(context, "va.source_documents.2025_schedule_adj.page_2.field_10", type="money")
    d2_name = field(context, "va.source_documents.2025_schedule_adj.page_2.field_11", type="text")
    d2_ssn = field(context, "va.source_documents.2025_schedule_adj.page_2.field_12", type="text")
    d2_vagi = field(context, "va.source_documents.2025_schedule_adj.page_2.field_13", type="money")
    extra = fact(
        context,
        "family_vagi.additional_members_count",
        type="whole_number",
        label="Number of additional family members on enclosed schedule",
        description="Number of family members beyond the four rows of the Schedule ADJ Family VAGI table, listed with name, SSN, and VAGI on your enclosed schedule",
    )
    count = whole_number(0)
    if you_name is not None or you_ssn is not None or you_vagi is not None:
        count = count + whole_number(1)
    if sp_name is not None or sp_ssn is not None or sp_vagi is not None:
        count = count + whole_number(1)
    if d1_name is not None or d1_ssn is not None or d1_vagi is not None:
        count = count + whole_number(1)
    if d2_name is not None or d2_ssn is not None or d2_vagi is not None:
        count = count + whole_number(1)
    if extra is not None:
        count = count + extra
    if count == whole_number(0):
        return no_value(evidence=[source, label])
    return value(count, evidence=[source, label])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_17",
    type="whole_number",
    mode="calculated",
    provides="low_income_credit_exemptions",
)
def low_income_credit_exemptions_line_12(context):
    form_source = embedded(
        "If you qualify for this credit, enter the number of personal and dependent exemptions reported on\nyour Form 760 (see instructions)"
    )
    line_12_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "Line 12 Exemptions to Compute Credit:\nIf you qualify for the Credit for Low-Income Individuals, enter\nthe number of personal and dependent exemptions you\nreported on your Form 760. Do not include exemptions for\nage 65 or older and blind.",
    )
    elig_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Eligibility Requirements: The above tax credits may NOT\nbe claimed if you, your spouse, or any dependents claimed\non your return or on your spouse’s return claim any of the\nfollowing:\n\n• Age deduction\n• Exemption for taxpayers who are blind or age 65 and over\n• Virginia National Guard subtraction\n(Subtraction Code 28)\n• Basic military pay subtraction (Subtraction Code 38)\n• Federal & state employee subtraction\n(Subtraction Code 39) OR\n• You are claimed as a dependent on another\ntaxpayer’s return.",
    )
    mfs_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "• Filing Status 3, Married Filing Separately: To claim the\ncredit, you are required to provide your spouse’s VAGI.\nIf your spouse is:\n\n•\nFiling a separate Virginia Form 760, enter the VAGI\non Line 9, Form 760, from your spouse’s return.\nOnly one spouse may claim the Credit for Low-\nIncome Individuals.",
    )
    line_11_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Line 11 Determine if you Qualify for the Credit for Low-\nIncome Individuals:\nEnter the number of family members listed in Line 10. If your\nfamily VAGI on Line 10 is equal to or less than the federal\npoverty amount for your family size, you are eligible to claim\nthe Credit for Low-Income Individuals.",
    )
    table_row_8_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0007",
        "8*",
    )
    table_note_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0007",
        "* For each additional person, spouse and dependent\nexemption, add $5,500 to the Poverty Guidelines.",
    )

    age_deduction = semantic_value(
        context,
        "age_deduction_total",
        type="money",
        blank="zero",
    )
    section_b_total = semantic_value(
        context,
        "exemptions_section_b_total",
        type="whole_number",
        blank="zero",
    )
    sub_code_1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_14",
        type="text",
    )
    sub_code_2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_16",
        type="text",
    )
    sub_code_3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_18",
        type="text",
    )
    if (
        age_deduction > dollars(0)
        or section_b_total > whole_number(0)
        or sub_code_1 in ("28", "38", "39")
        or sub_code_2 in ("28", "38", "39")
        or sub_code_3 in ("28", "38", "39")
    ):
        return no_value(
            evidence=[
                form_source,
                line_12_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ]
        )

    claimed_as_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Dependent on another's return",
    )
    if claimed_as_dependent is True:
        return no_value(
            evidence=[
                form_source,
                line_12_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ]
        )

    family_vagi_abs = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_15",
        type="money",
    )
    family_vagi_is_loss = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_14",
        type="boolean",
    )
    table_exemptions = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_16",
        type="whole_number",
    )
    if (
        family_vagi_abs is None
        or table_exemptions is None
        or table_exemptions <= whole_number(0)
    ):
        return no_value(
            evidence=[
                form_source,
                line_12_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ]
        )

    signed_family_vagi = (
        -abs(family_vagi_abs) if family_vagi_is_loss is True else family_vagi_abs
    )
    if table_exemptions <= whole_number(8):
        guideline = lookup(
            context,
            "va.scheduleadj.poverty_guidelines",
            keys=[table_exemptions],
            type="money",
            column="poverty_guideline",
        )
    else:
        base_guideline = lookup(
            context,
            "va.scheduleadj.poverty_guidelines",
            keys=[whole_number(8)],
            type="money",
            column="poverty_guideline",
        )
        if base_guideline is None:
            guideline = None
        else:
            guideline = base_guideline + dollars(5500) * (
                table_exemptions - whole_number(8)
            )
    if guideline is None or signed_family_vagi > guideline:
        return no_value(
            evidence=[
                form_source,
                line_12_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ]
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    is_mfs = filing_status in ("3", "married_filing_separately")
    if is_mfs:
        spouse_vagi = field(
            context,
            "va.source_documents.2025_schedule_adj.page_2.field_7",
            type="money",
        )
        if spouse_vagi is None:
            return no_value(
                evidence=[
                    form_source,
                    line_12_instr,
                    elig_instr,
                    mfs_instr,
                    line_11_instr,
                    table_row_8_instr,
                    table_note_instr,
                ]
            )

    other_disqualifying = fact(
        context,
        "low_income_credit_disqualifying_item_claimed",
        type="boolean",
        label="Disqualifying subtraction, exemption, or age deduction claimed",
        description="Did you, your spouse, or any dependent claimed on your return or your spouse's return claim an age deduction, an exemption for age 65 or older or blind, or Subtraction Code 28, 38, or 39 (including on Schedule ADJS or another return)?",
    )
    if other_disqualifying is True:
        return no_value(
            evidence=[
                form_source,
                line_12_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ]
        )

    if is_mfs:
        spouse_claiming = fact(
            context,
            "spouse_claiming_low_income_credit_separate_return",
            type="boolean",
            label="Spouse claiming Credit for Low-Income Individuals on a separate return",
            description="Is your spouse claiming the Credit for Low-Income Individuals on their separate Virginia return?",
        )
        if spouse_claiming is True:
            return no_value(
                evidence=[
                    form_source,
                    line_12_instr,
                    elig_instr,
                    mfs_instr,
                    line_11_instr,
                    table_row_8_instr,
                    table_note_instr,
                ]
            )

    section_a_total = semantic_value(
        context,
        "exemptions_section_a_total",
        type="whole_number",
    )
    if section_a_total is None:
        return no_value(
            evidence=[
                form_source,
                line_12_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ]
        )
    return value(
        section_a_total,
        evidence=[
            form_source,
            line_12_instr,
            elig_instr,
            mfs_instr,
            line_11_instr,
            table_row_8_instr,
            table_note_instr,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_18",
    type="money",
    mode="calculated",
    provides="tax_credit_for_low_income_individuals",
)
def tax_credit_for_low_income_individuals_line_13(context):
    form_source = embedded(
        "Multiply Line 12 by $300. Enter the result on Line 13. If you do not qualify for the Tax Credit for\nLow-Income Individuals but claimed the Earned Income Credit on your federal return, enter $0"
    )
    line_13_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "Line 13\nMultiply Line 12 by $300. Enter the result on Line 13 and\nproceed to Line 14. If you do not qualify for the Credit for\nLow-Income Individuals but claimed an Earned Income\nTax Credit on your federal return, enter $0 on Line 13 and\nproceed to Line 14.",
    )
    elig_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Eligibility Requirements: The above tax credits may NOT\nbe claimed if you, your spouse, or any dependents claimed\non your return or on your spouse’s return claim any of the\nfollowing:\n\n• Age deduction\n• Exemption for taxpayers who are blind or age 65 and over\n• Virginia National Guard subtraction\n(Subtraction Code 28)\n• Basic military pay subtraction (Subtraction Code 38)\n• Federal & state employee subtraction\n(Subtraction Code 39) OR\n• You are claimed as a dependent on another\ntaxpayer’s return.",
    )
    mfs_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "• Filing Status 3, Married Filing Separately: To claim the\ncredit, you are required to provide your spouse’s VAGI.\nIf your spouse is:\n\n•\nFiling a separate Virginia Form 760, enter the VAGI\non Line 9, Form 760, from your spouse’s return.\nOnly one spouse may claim the Credit for Low-\nIncome Individuals.",
    )
    line_11_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Line 11 Determine if you Qualify for the Credit for Low-\nIncome Individuals:\nEnter the number of family members listed in Line 10. If your\nfamily VAGI on Line 10 is equal to or less than the federal\npoverty amount for your family size, you are eligible to claim\nthe Credit for Low-Income Individuals.",
    )
    table_row_8_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0007",
        "8*",
    )
    table_note_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0007",
        "* For each additional person, spouse and dependent\nexemption, add $5,500 to the Poverty Guidelines.",
    )

    age_deduction = semantic_value(
        context,
        "age_deduction_total",
        type="money",
        blank="zero",
    )
    section_b_total = semantic_value(
        context,
        "exemptions_section_b_total",
        type="whole_number",
        blank="zero",
    )
    sub_code_1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_14",
        type="text",
    )
    sub_code_2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_16",
        type="text",
    )
    sub_code_3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_18",
        type="text",
    )

    qualified = True
    if (
        age_deduction > dollars(0)
        or section_b_total > whole_number(0)
        or sub_code_1 in ("28", "38", "39")
        or sub_code_2 in ("28", "38", "39")
        or sub_code_3 in ("28", "38", "39")
    ):
        qualified = False

    if qualified:
        claimed_as_dependent = fact(
            context,
            "taxpayer_can_be_claimed_as_dependent",
            type="boolean",
            label="Dependent on another's return",
        )
        if claimed_as_dependent is True:
            qualified = False

    if qualified:
        family_vagi_abs = field(
            context,
            "va.source_documents.2025_schedule_adj.page_2.field_15",
            type="money",
        )
        family_vagi_is_loss = field(
            context,
            "va.source_documents.2025_schedule_adj.page_2.field_14",
            type="boolean",
        )
        table_exemptions = field(
            context,
            "va.source_documents.2025_schedule_adj.page_2.field_16",
            type="whole_number",
        )
        if (
            family_vagi_abs is None
            or table_exemptions is None
            or table_exemptions <= whole_number(0)
        ):
            qualified = False
        else:
            signed_family_vagi = (
                -abs(family_vagi_abs) if family_vagi_is_loss is True else family_vagi_abs
            )
            if table_exemptions <= whole_number(8):
                guideline = lookup(
                    context,
                    "va.scheduleadj.poverty_guidelines",
                    keys=[table_exemptions],
                    type="money",
                    column="poverty_guideline",
                )
            else:
                base_guideline = lookup(
                    context,
                    "va.scheduleadj.poverty_guidelines",
                    keys=[whole_number(8)],
                    type="money",
                    column="poverty_guideline",
                )
                if base_guideline is None:
                    guideline = None
                else:
                    guideline = base_guideline + dollars(5500) * (
                        table_exemptions - whole_number(8)
                    )
            if guideline is None or signed_family_vagi > guideline:
                qualified = False

    is_mfs = False
    if qualified:
        filing_status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
            },
        )
        is_mfs = filing_status in ("3", "married_filing_separately")
        if is_mfs:
            spouse_vagi = field(
                context,
                "va.source_documents.2025_schedule_adj.page_2.field_7",
                type="money",
            )
            if spouse_vagi is None:
                qualified = False

    if qualified:
        other_disqualifying = fact(
            context,
            "low_income_credit_disqualifying_item_claimed",
            type="boolean",
            label="Disqualifying subtraction, exemption, or age deduction claimed",
            description="Did you, your spouse, or any dependent claimed on your return or your spouse's return claim an age deduction, an exemption for age 65 or older or blind, or Subtraction Code 28, 38, or 39 (including on Schedule ADJS or another return)?",
        )
        if other_disqualifying is True:
            qualified = False

    if qualified and is_mfs:
        spouse_claiming = fact(
            context,
            "spouse_claiming_low_income_credit_separate_return",
            type="boolean",
            label="Spouse claiming Credit for Low-Income Individuals on a separate return",
            description="Is your spouse claiming the Credit for Low-Income Individuals on their separate Virginia return?",
        )
        if spouse_claiming is True:
            qualified = False

    if qualified:
        line_12 = field(
            context,
            "va.source_documents.2025_schedule_adj.page_2.field_17",
            type="whole_number",
        )
        if line_12 is not None:
            return value(
                dollars(300) * line_12,
                evidence=[
                    form_source,
                    line_13_instr,
                    elig_instr,
                    mfs_instr,
                    line_11_instr,
                    table_row_8_instr,
                    table_note_instr,
                ],
            )

    line_14 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_19",
        type="money",
        blank="zero",
    )
    if line_14 > dollars(0):
        return value(
            dollars(0),
            evidence=[
                form_source,
                line_13_instr,
                elig_instr,
                mfs_instr,
                line_11_instr,
                table_row_8_instr,
                table_note_instr,
            ],
        )
    return no_value(
        evidence=[
            form_source,
            line_13_instr,
            elig_instr,
            mfs_instr,
            line_11_instr,
            table_row_8_instr,
            table_note_instr,
        ]
    )


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_19",
    type="money",
    mode="user_entry",
)
def federal_earned_income_credit_line_14(context):
    form_source = embedded(
        "Enter the amount of Earned Income Credit claimed on your federal return. If you did not claim the\nEarned Income Credit on your federal return, enter $0"
    )
    line_14_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "Line 14\nEnter the amount of Earned Income Tax Credit claimed on\nyour federal return. If you did not claim this credit on your\nfederal return, enter $0.",
    )
    amount = fact(
        context,
        "federal_earned_income_credit_amount",
        type="money",
        label="Earned Income Credit claimed on federal return",
        description="Amount of Earned Income Tax Credit claimed on your federal return ($0 if not claimed).",
    )
    if amount is None:
        return no_value(evidence=[form_source, line_14_instr])
    return value(amount, evidence=[form_source, line_14_instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_20",
    type="money",
    mode="calculated",
    provides="refundable_earned_income_credit",
)
def refundable_earned_income_credit_line_16b(context):
    form_source = embedded(
        "16b. Multiply Line 14 by 20% (.20) This is a refundable credit."
    )
    line_16b_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Line 16b Multiply Line 14 by 20% (.20).",
    )
    mfs_eic_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "When a taxpayer using the married filing separately status\ncomputes the Virginia Earned Income Credit, the taxpayer\nmust first determine their proportion of the earned income\nthat was used to qualify for the federal Earned Income Tax\nCredit. That proportion must then be multiplied by the total\nVirginia Earned Income Credit, which is 20% of the federal\nEarned Income Tax Credit. The spouses may then claim their\nproportional shares of the credit on their separate returns.",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_19",
        type="money",
    )
    if line_14 is None:
        return no_value(evidence=[form_source, line_16b_instr, mfs_eic_instr])
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[form_source, line_16b_instr, mfs_eic_instr])

    total_va_eic = line_14 * 0.20
    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
        },
    )
    if filing_status in ("3", "married_filing_separately"):
        primary_earned = fact(
            context,
            "primary_federal_eic_qualifying_earned_income",
            type="money",
            label="Your qualifying earned income for federal EIC",
            description="Your earned income used to qualify for the federal Earned Income Tax Credit.",
        )
        combined_earned = fact(
            context,
            "combined_federal_eic_qualifying_earned_income",
            type="money",
            label="Combined qualifying earned income for federal EIC",
            description="Combined earned income of you and your spouse used to qualify for the federal Earned Income Tax Credit.",
        )
        if (
            primary_earned is None
            or combined_earned is None
            or combined_earned <= dollars(0)
            or primary_earned <= dollars(0)
        ):
            return value(
                dollars(0),
                evidence=[form_source, line_16b_instr, mfs_eic_instr],
            )
        proportional_eic = total_va_eic * min(1.0, primary_earned / combined_earned)
        return value(
            round_dollars(proportional_eic),
            evidence=[form_source, line_16b_instr, mfs_eic_instr],
        )

    return value(
        round_dollars(total_va_eic),
        evidence=[form_source, line_16b_instr, mfs_eic_instr],
    )


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_21",
    type="money",
    mode="calculated",
    provides="credit_for_low_income_individuals_or_earned_income_credit",
)
def credit_for_low_income_individuals_or_eic_line_17(context):
    form_source = embedded(
        "Choose the credit option that benefits you the most. You may claim a refundable credit equal\nto the amount on Line 16b above OR a nonrefundable credit equal to the lesser of the amount\non Line 13 above or the amount on Form 760, Line 18 reduced by any Credit for Tax Paid to\nAnother State computed on Schedule OSC. Enter the credit amount here and on Line 23\nof Form 760."
    )
    line_17_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0008",
        "Line 17\nChoose the credit option that benefits you the most. You\nmay claim a refundable credit equal to the amount on Line\n16b above OR a nonrefundable credit equal to the lesser of\nthe amount on Line 13 above or the amount on Form 760,\nLine 18 reduced by any Credit for Tax Paid to Another State\ncomputed on Schedule OSC. Enter your credit amount here\nand on Line 23 of Form 760.",
    )
    elig_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0006",
        "Eligibility Requirements: The above tax credits may NOT\nbe claimed if you, your spouse, or any dependents claimed\non your return or on your spouse’s return claim any of the\nfollowing:\n\n• Age deduction\n• Exemption for taxpayers who are blind or age 65 and over\n• Virginia National Guard subtraction\n(Subtraction Code 28)\n• Basic military pay subtraction (Subtraction Code 38)\n• Federal & state employee subtraction\n(Subtraction Code 39) OR\n• You are claimed as a dependent on another\ntaxpayer’s return.",
    )

    line_13_raw = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_18",
        type="money",
    )
    line_16b_raw = field(
        context,
        "va.source_documents.2025_schedule_adj.page_2.field_20",
        type="money",
    )
    if line_13_raw is None and line_16b_raw is None:
        return no_value(evidence=[form_source, line_17_instr, elig_instr])

    line_13 = line_13_raw if line_13_raw is not None else dollars(0)
    line_16b = line_16b_raw if line_16b_raw is not None else dollars(0)
    if line_13 <= dollars(0) and line_16b <= dollars(0):
        return value(dollars(0), evidence=[form_source, line_17_instr, elig_instr])

    age_deduction = semantic_value(
        context,
        "age_deduction_total",
        type="money",
        blank="zero",
    )
    section_b_total = semantic_value(
        context,
        "exemptions_section_b_total",
        type="whole_number",
        blank="zero",
    )
    sub_code_1 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_14",
        type="text",
    )
    sub_code_2 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_16",
        type="text",
    )
    sub_code_3 = field(
        context,
        "va.source_documents.2025_schedule_adj.page_1.field_18",
        type="text",
    )
    if (
        age_deduction > dollars(0)
        or section_b_total > whole_number(0)
        or sub_code_1 in ("28", "38", "39")
        or sub_code_2 in ("28", "38", "39")
        or sub_code_3 in ("28", "38", "39")
    ):
        return value(dollars(0), evidence=[form_source, line_17_instr, elig_instr])

    claimed_as_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Dependent on another's return",
    )
    if claimed_as_dependent is True:
        return value(dollars(0), evidence=[form_source, line_17_instr, elig_instr])

    other_disqualifying = fact(
        context,
        "low_income_credit_disqualifying_item_claimed",
        type="boolean",
        label="Disqualifying subtraction, exemption, or age deduction claimed",
        description="Did you, your spouse, or any dependent claimed on your return or your spouse's return claim an age deduction, an exemption for age 65 or older or blind, or Subtraction Code 28, 38, or 39 (including on Schedule ADJS or another return)?",
    )
    if other_disqualifying is True:
        return value(dollars(0), evidence=[form_source, line_17_instr, elig_instr])

    refundable_credit = max(line_16b, dollars(0))
    net_tax = semantic_value(
        context,
        "net_amount_of_tax",
        type="money",
        blank="zero",
    )
    osc_credit = semantic_value(
        context,
        "total_credit",
        type="money",
        blank="zero",
    )
    tax_after_osc = max(net_tax - osc_credit, dollars(0))
    nonrefundable_credit = min(max(line_13, dollars(0)), tax_after_osc)
    best_credit = max(refundable_credit, nonrefundable_credit)
    return value(best_credit, evidence=[form_source, line_17_instr, elig_instr])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_22",
    type="money",
    mode="calculated",
    provides="schedule_adj_addition_to_tax",
)
def addition_to_tax_line_18(context):
    form_line = embedded(
        "Addition to tax........................................................................................................................................ 18"
    )
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Line 18 Addition to Tax:\nUse Form 760C to compute any addition to tax you may owe\nfor underpayment of estimated taxes. Use Form 760F if at\nleast 66 2/3% of your income is derived from farming, fishing\nand/or being a merchant seaman.",
    )
    form_760f_addition = semantic_value(
        context, "addition_to_tax_balance_due", type="money"
    )
    form_760c_addition = semantic_value(
        context, "addition_to_tax", type="money"
    )
    if form_760f_addition is None and form_760c_addition is None:
        return no_value(evidence=[form_line, instr])
    is_farmer = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
        description="At least 66 2/3% of your income is derived from farming, fishing, and/or being a merchant seaman.",
    )
    if is_farmer == True:
        amount = form_760f_addition
    elif is_farmer == False:
        amount = form_760c_addition
    elif form_760c_addition is not None:
        amount = form_760c_addition
    else:
        amount = form_760f_addition
    if amount is None:
        return no_value(evidence=[form_line, instr])
    return value(round_dollars(amount), evidence=[form_line, instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_23",
    type="choice",
    mode="choice",
)
def late_filing_penalty_option_line_19(context):
    form_ref = embedded("Late Filing Penalty")
    instr_ref = instruction(
        "va.source_documents.2025_form_760_instructions.section_0011",
        "Late filing penalty: If you file your return more than 6 months\nafter the due date, no extension provisions apply and you\nmust compute a late filing penalty of 30% of the tax due with\nyour return.",
    )
    line_19 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_25", type="money")
    if line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[form_ref, instr_ref])
    selected = choice(
        context,
        "penalty_type",
        label="Penalty type",
        description="Select whether the penalty on Line 19 is a Late Filing Penalty or an Extension Penalty.",
        options={
            "late_filing_penalty": "Late Filing Penalty",
            "extension_penalty": "Extension Penalty",
        },
    )
    if selected == "late_filing_penalty":
        return value("late_filing_penalty", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_24",
    type="choice",
    mode="choice",
)
def extension_penalty_option_line_19(context):
    form_ref = embedded("Extension Penalty ...................................... 19")
    instr_ref = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Extension penalty: If you file your return within 6 months after\nthe due date and the amount of tax due with the return is\nmore than 10% of your total tax liability, you must compute an\nextension penalty on the balance of tax due. The extension\npenalty is applied at the rate of 2% per month or part of a\nmonth, from the due date through the date your return is filed.\nThe maximum extension penalty is 12% of the tax due.",
    )
    line_19 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_25", type="money")
    if line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[form_ref, instr_ref])
    selected = choice(
        context,
        "penalty_type",
        label="Penalty type",
        description="Select whether the penalty on Line 19 is a Late Filing Penalty or an Extension Penalty.",
        options={
            "late_filing_penalty": "Late Filing Penalty",
            "extension_penalty": "Extension Penalty",
        },
    )
    if selected == "extension_penalty":
        return value("extension_penalty", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_25",
    type="money",
    mode="user_entry",
)
def penalty_amount_line_19(context):
    amount = fact(
        context,
        "penalty_amount",
        type="money",
        label="Penalty",
        description="Extension penalty or late filing penalty (and any applicable late payment penalty) owed on your return.",
    )
    form_ref = embedded(
        "Penalty\nLate Filing Penalty\nExtension Penalty ...................................... 19"
    )
    ext_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0009",
        "Extension penalty: If you file your return within 6 months after\nthe due date and the amount of tax due with the return is\nmore than 10% of your total tax liability, you must compute an\nextension penalty on the balance of tax due. The extension\npenalty is applied at the rate of 2% per month or part of a\nmonth, from the due date through the date your return is filed.\nThe maximum extension penalty is 12% of the tax due.",
    )
    late_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0011",
        "Late filing penalty: If you file your return more than 6 months\nafter the due date, no extension provisions apply and you\nmust compute a late filing penalty of 30% of the tax due with\nyour return.",
    )
    if amount is None:
        return no_value(evidence=[form_ref, ext_instr, late_instr])
    return value(amount, evidence=[form_ref, ext_instr, late_instr])


@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_26",
    type="money",
    mode="user_entry",
)
def interest_accrued_line_20(context):
    amount = fact(
        context,
        "interest_accrued_on_tax_owed",
        type="money",
        label="Interest (accrued on the tax you owe)",
        description="Interest accrued on the tax due amount on Form 760, Line 27, from the due date to the date filed or postmarked.",
    )
    form_ref = embedded(
        "Interest (accrued on the tax you owe).................................................................................................... 20"
    )
    instr_ref = instruction(
        "va.source_documents.2025_form_760_instructions.section_0011",
        "Line 20 Interest:\nIf you filed a tax due return after the filing date, even if you\nhad an extension, you are liable for interest on the tax due\namount on Form 760, Line 27, from the due date to the date\nfiled or postmarked.",
    )
    if amount is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(amount, evidence=[form_ref, instr_ref])

@field_rule(
    target="va.source_documents.2025_schedule_adj.page_2.field_27",
    type="money",
    mode="calculated",
    provides="schedule_adj_total_addition_to_tax_penalty_and_interest",
)
def total_addition_to_tax_penalty_and_interest(context):
    f22 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_22", type="money")
    f25 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_25", type="money")
    f26 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_26", type="money")
    source = instruction(
        "va.source_documents.2025_form_760_instructions.section_0011",
        "Add Lines 18 through 20. Enter here and on Form 760, Line 32.",
    )
    if f22 is None and f25 is None and f26 is None:
        return no_value(evidence=[source])
    line_18 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_22", type="money", blank="zero")
    line_19 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_25", type="money", blank="zero")
    line_20 = field(context, "va.source_documents.2025_schedule_adj.page_2.field_26", type="money", blank="zero")
    total = line_18 + line_19 + line_20
    return value(total, evidence=[source])
