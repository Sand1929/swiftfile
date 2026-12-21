@field_rule(target="ca.source_documents.2025_3913.page_1.field_1", type="text", mode="copied")
def taxpayer_name_shown_on_return(context):
    cite = embedded("Name(s) as shown on tax return")
    name = semantic_value(context, "taxpayer.name", type="text")
    if name is None:
        name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])


@field_rule(target="ca.source_documents.2025_3913.page_1.field_2", type="text", mode="copied")
def taxpayer_ssn_or_itin(context):
    cite = embedded("Your SSN or ITIN")
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    is_540nr = name_540nr is not None and name_540 is None
    if not is_540nr and name_540 is None and name_540nr is None:
        if (
            semantic_value(context, "ca.form540nr.personal_exemption_count", type="whole_number") is not None
            and semantic_value(context, "exemptions.personal_count", type="whole_number") is None
        ):
            is_540nr = True
    if is_540nr:
        ssn_or_itin = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
            description="Your 9-digit Social Security Number (SSN) or Individual Taxpayer Identification Number (ITIN).",
        )
    else:
        ssn_or_itin = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
            description="Your 9-digit Social Security Number (SSN) or Individual Taxpayer Identification Number (ITIN).",
        )
    if ssn_or_itin is None or ssn_or_itin == "":
        return no_value(evidence=[cite])
    return value(ssn_or_itin, evidence=[cite])


@field_rule(target="ca.source_documents.2025_3913.page_1.field_3", type="choice", mode="choice")
def military_member_yes(context):
    selection = choice(
        context,
        "taxpayer.is_military_member",
        label="Are you a military member?",
        description="Indicate whether you are a member of the Armed Forces moving on active duty due to a military order and permanent change of station.",
        options={"yes": "Yes", "no": "No"},
    )
    question_cite = embedded("Before you begin: Are you a military member?")
    option_cite = embedded("Yes. See Members of the Armed Forces section in the")
    if selection == "yes":
        return value("yes", evidence=[question_cite, option_cite])
    return no_value(evidence=[question_cite, option_cite])


@field_rule(target="ca.source_documents.2025_3913.page_1.field_4", type="choice", mode="choice")
def military_member_no(context):
    selection = choice(
        context,
        "taxpayer.is_military_member",
        label="Are you a military member?",
        description="Indicate whether you are a member of the Armed Forces moving on active duty due to a military order and permanent change of station.",
        options={"yes": "Yes", "no": "No"},
    )
    question_cite = embedded("Before you begin: Are you a military member?")
    option_cite = embedded("No. See the Distance Test and Time Test in the instructions")
    if selection == "no":
        return value("no", evidence=[question_cite, option_cite])
    return no_value(evidence=[question_cite, option_cite])


@field_rule(target="ca.source_documents.2025_3913.page_1.field_5", type="money", mode="user_entry")
def moving_expense_transportation_and_storage(context):
    amount = fact(
        context,
        "moving_expense.transportation_and_storage",
        type="money",
        label="Transportation and storage of household goods and personal effects",
        description="Actual expenses paid to pack, crate, move, store, and insure household goods and personal effects, excluding services provided by your employer or government and expenses reimbursed by an excludable allowance.",
    )
    form_cite = embedded("1 Transportation and storage of household goods and personal effects.")
    instr_cite = instruction(
        "ca.source_documents.2025_3913_instructions.section_0011",
        "Complete line 1 of the form using your actual expenses.",
    )
    if amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(amount, evidence=[form_cite, instr_cite])

@field_rule(target="ca.source_documents.2025_3913.page_1.field_6", type="money", mode="user_entry")
def moving_expense_travel_and_lodging(context):
    amount = fact(
        context,
        "moving_expense.travel_and_lodging",
        type="money",
        label="Travel (including lodging) from your old home to your new home",
    )
    return value(
        amount,
        evidence=[
            embedded("2 Travel (including lodging) from your old home to your new home. Do not include the cost of meals."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3913.page_1.field_7",
    type="money",
    mode="calculated",
    provides="moving_expense.total_expenses",
)
def moving_expense_total_expenses(context):
    line_1 = field(context, "ca.source_documents.2025_3913.page_1.field_5", type="money", blank="zero")
    line_2 = field(context, "ca.source_documents.2025_3913.page_1.field_6", type="money", blank="zero")
    return value(line_1 + line_2, evidence=[embedded("3 Add line 1 and line 2")])

@field_rule(
    target="ca.source_documents.2025_3913.page_1.field_8",
    type="money",
    mode="user_entry",
    provides="moving_expense.reimbursements_not_in_w2",
)
def moving_expense_reimbursements_not_in_w2(context):
    amount = fact(
        context,
        "moving_expense.reimbursements_not_in_w2",
        type="money",
        label="Reimbursements not included in box 1 of federal Form W-2",
    )
    return value(
        amount,
        evidence=[
            embedded("4 Enter the total amount your employer or the government paid you for the expenses listed on line 1 and line 2"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3913.page_1.field_9",
    type="boolean",
    mode="calculated",
    provides="moving_expense.line_3_not_more_than_line_4",
)
def moving_expense_line_3_not_more_than_line_4(context):
    line_3 = field(context, "ca.source_documents.2025_3913.page_1.field_7", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_3913.page_1.field_8", type="money", blank="zero")
    form_text = embedded("5 Is line 3 more than line 4?")
    source = instruction(
        "ca.source_documents.2025_3913_instructions.section_0011",
        "If line 3 is equal to or less than line 4, you do not have a moving expense",
    )
    if line_3 > line_4:
        return no_value(evidence=[form_text, source])
    return value(boolean(True), evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_3913.page_1.field_10",
    type="boolean",
    mode="calculated",
    provides="moving_expense.line_3_more_than_line_4",
)
def moving_expense_line_3_more_than_line_4(context):
    line_3 = field(context, "ca.source_documents.2025_3913.page_1.field_7", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_3913.page_1.field_8", type="money", blank="zero")
    form_text = embedded("5 Is line 3 more than line 4?")
    source = instruction(
        "ca.source_documents.2025_3913_instructions.section_0011",
        "If line 3 is more than line 4, subtract line 4 from line 3",
    )
    if line_3 > line_4:
        return value(boolean(True), evidence=[form_text, source])
    return no_value(evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_3913.page_1.field_11",
    type="money",
    mode="calculated",
    provides="moving_expense.deduction",
)
def moving_expense_deduction_amount(context):
    line_3 = field(context, "ca.source_documents.2025_3913.page_1.field_7", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_3913.page_1.field_8", type="money", blank="zero")
    form_text = embedded("Yes. Subtract line 4 from line 3. Enter the result here and on Schedule CA (540), Part I, line 14,")
    source = instruction(
        "ca.source_documents.2025_3913_instructions.section_0011",
        "If line 3 is more than line 4, subtract line 4 from line 3, and enter the\nresult on line 5",
    )
    if line_3 > line_4:
        return value(line_3 - line_4, evidence=[form_text, source])
    return no_value(evidence=[form_text, source])
