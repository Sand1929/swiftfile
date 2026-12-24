@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_1", type="text", mode="user_entry")
def spouse_name_shown_first(context):
    name = fact(
        context,
        "spouse_name.spouse_1",
        type="text",
        label="First name, middle initial, and last name shown first on the return",
    )
    return value(name, evidence=[embedded("First name, middle initial, and last name shown first on the return")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_2", type="text", mode="user_entry")
def spouse_ssn_shown_first(context):
    ssn = fact(
        context,
        "spouse_ssn.spouse_1",
        type="text",
        label="Social Security number shown first",
    )
    return value(ssn, evidence=[embedded("Social Security number shown first")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_3", type="choice", mode="choice")
def nonobligated_spouse_first_box(context):
    selected = choice(
        context,
        "nonobligated_spouse",
        label="If nonobligated spouse, mark an X here",
        options={
            "spouse_1": "Spouse shown first on the return",
            "spouse_2": "Spouse shown second on the return",
        },
    )
    cite = embedded("If nonobligated spouse,\nmark an X here")
    if selected == "spouse_1":
        return value("spouse_1", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_4", type="text", mode="user_entry")
def spouse_name_shown_second(context):
    name = fact(
        context,
        "spouse_name.spouse_2",
        type="text",
        label="First name, middle initial, and last name shown second on the return",
    )
    return value(name, evidence=[embedded("First name, middle initial, and last name shown second on the return")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_5", type="text", mode="user_entry")
def spouse_ssn_shown_second(context):
    ssn = fact(
        context,
        "spouse_ssn.spouse_2",
        type="text",
        label="Social Security number shown second",
    )
    return value(ssn, evidence=[embedded("Social Security number shown second")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_6", type="choice", mode="choice")
def nonobligated_spouse_second_box(context):
    selected = choice(
        context,
        "nonobligated_spouse",
        label="If nonobligated spouse, mark an X here",
        options={
            "spouse_1": "Spouse shown first on the return",
            "spouse_2": "Spouse shown second on the return",
        },
    )
    cite = embedded("If nonobligated spouse,\nmark an X here")
    if selected == "spouse_2":
        return value("spouse_2", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_7", type="choice", mode="choice")
def joint_refund_applied_to_spouse_debt_yes(context):
    selected = choice(
        context,
        "joint_refund_applied_to_spouse_debt",
        label="Joint refund applied to spouse's debt",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("Yes. Complete this form.")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_8", type="choice", mode="choice")
def joint_refund_applied_to_spouse_debt_no(context):
    selected = choice(
        context,
        "joint_refund_applied_to_spouse_debt",
        label="Joint refund applied to spouse's debt",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded(
        "No. Stop. This form does not apply to your situation. If your\n"
        "refund was offset to a joint tax liability, you may be eligible to\n"
        "apply for innocent spouse relief by submitting Form IT-285,\n"
        "Request for Innocent Spouse Relief (and Separation of\n"
        "Liability and Equitable Relief). To determine if you qualify for\n"
        "innocent spouse relief, see Form IT-285 and its instructions."
    )
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_9", type="choice", mode="choice")
def received_notice_of_claim_yes(context):
    selected = choice(
        context,
        "received_notice_of_claim",
        label="Received Notice of Claim Against Your Income Tax Refund",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("Yes. Submit a copy with this form.")
    if selected == "yes":
        return value("yes", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_1.field_10", type="choice", mode="choice")
def received_notice_of_claim_no(context):
    selected = choice(
        context,
        "received_notice_of_claim",
        label="Received Notice of Claim Against Your Income Tax Refund",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    cite = embedded("No.")
    if selected == "no":
        return value("no", evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_1", type="money", mode="user_entry")
def wages_allocated_to_nonobligated_spouse(context):
    amount = fact(
        context,
        "wages.nonobligated_spouse",
        type="money",
        label="1a Wages (from Forms IT-201 and IT-203, line 1) - a – Allocated to nonobligated spouse",
    )
    return value(amount, evidence=[embedded("1a Wages (from Forms\u202fIT-201 and IT-203, line 1) ......................................")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_2", type="money", mode="user_entry")
def wages_allocated_to_other_spouse(context):
    amount = fact(
        context,
        "wages.other_spouse",
        type="money",
        label="1a Wages (from Forms IT-201 and IT-203, line 1) - b – Allocated to other spouse",
    )
    return value(amount, evidence=[embedded("1a Wages (from Forms\u202fIT-201 and IT-203, line 1) ......................................")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_3", type="money", mode="copied")
def wages_amount_shown_on_joint_return(context):
    amount = fact(
        context,
        "wages",
        type="money",
        label="1a Wages (from Forms IT-201 and IT-203, line 1) - c – Amount shown on joint return",
    )
    return value(amount, evidence=[embedded("1a Wages (from Forms\u202fIT-201 and IT-203, line 1) ......................................")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_4", type="text", mode="user_entry")
def other_income_type_item_1(context):
    income_type = fact(
        context,
        "other_income_type.item_1",
        type="text",
        label="1b All other income – Identify the type and amount below: A – Type",
    )
    return value(income_type, evidence=[embedded("A – Type")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_5", type="money", mode="user_entry")
def other_income_amount_item_1(context):
    amount = fact(
        context,
        "other_income_amount.item_1",
        type="money",
        label="1b All other income – Identify the type and amount below: B – Amount",
    )
    return value(amount, evidence=[embedded("B – Amount")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_6", type="text", mode="user_entry")
def other_income_type_item_2(context):
    income_type = fact(
        context,
        "other_income_type.item_2",
        type="text",
        label="1b All other income – Identify the type and amount below: A – Type",
    )
    return value(income_type, evidence=[embedded("A – Type")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_7", type="money", mode="user_entry")
def other_income_amount_item_2(context):
    amount = fact(
        context,
        "other_income_amount.item_2",
        type="money",
        label="1b All other income – Identify the type and amount below: B – Amount",
    )
    return value(amount, evidence=[embedded("B – Amount")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_8", type="text", mode="user_entry")
def other_income_type_item_3(context):
    income_type = fact(
        context,
        "other_income_type.item_3",
        type="text",
        label="1b All other income – Identify the type and amount below: A – Type",
    )
    return value(income_type, evidence=[embedded("A – Type")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_9", type="money", mode="user_entry")
def other_income_amount_item_3(context):
    amount = fact(
        context,
        "other_income_amount.item_3",
        type="money",
        label="1b All other income – Identify the type and amount below: B – Amount",
    )
    return value(amount, evidence=[embedded("B – Amount")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_10", type="text", mode="user_entry")
def other_income_type_item_4(context):
    income_type = fact(
        context,
        "other_income_type.item_4",
        type="text",
        label="1b All other income – Identify the type and amount below: A – Type",
    )
    return value(income_type, evidence=[embedded("A – Type")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_11", type="money", mode="user_entry")
def other_income_amount_item_4(context):
    amount = fact(
        context,
        "other_income_amount.item_4",
        type="money",
        label="1b All other income – Identify the type and amount below: B – Amount",
    )
    return value(amount, evidence=[embedded("B – Amount")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_12", type="text", mode="user_entry")
def other_income_type_item_5(context):
    income_type = fact(
        context,
        "other_income_type.item_5",
        type="text",
        label="1b All other income – Identify the type and amount below: A – Type",
    )
    return value(income_type, evidence=[embedded("A – Type")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_13", type="money", mode="user_entry")
def other_income_amount_item_5(context):
    amount = fact(
        context,
        "other_income_amount.item_5",
        type="money",
        label="1b All other income – Identify the type and amount below: B – Amount",
    )
    return value(amount, evidence=[embedded("B – Amount")])

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_14", type="money", mode="user_entry")
def other_income_allocated_to_nonobligated_spouse(context):
    amount = fact(
        context,
        "other_income.nonobligated_spouse",
        type="money",
        label="1b Total (add column B amounts) - a – Allocated to nonobligated spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("Total (add column B amounts).............................................................."),
            embedded("a – Allocated to"),
            embedded("nonobligated spouse"),
        ],
    )

@field_rule(target="ny.source_documents.it280_2025_fill_in.page_2.field_15", type="money", mode="user_entry")
def other_income_allocated_to_other_spouse(context):
    amount = fact(
        context,
        "other_income.other_spouse",
        type="money",
        label="1b Total (add column B amounts) - b – Allocated to other spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("Total (add column B amounts).............................................................."),
            embedded("b – Allocated to"),
            embedded("other spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_16",
    type="money",
    mode="calculated",
    provides="other_income",
)
def other_income_amount_shown_on_joint_return(context):
    b1 = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_5", type="money")
    b2 = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_7", type="money")
    b3 = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_9", type="money")
    b4 = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_11", type="money")
    b5 = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_13", type="money")
    cite = embedded("Total (add column B amounts)..............................................................")
    if b1 is None and b2 is None and b3 is None and b4 is None and b5 is None:
        col_a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_14", type="money")
        col_b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_15", type="money")
        if col_a is None and col_b is None:
            return no_value(evidence=[cite])
        total = (col_a or dollars(0)) + (col_b or dollars(0))
        return value(total, evidence=[cite])
    total = (b1 or dollars(0)) + (b2 or dollars(0)) + (b3 or dollars(0)) + (b4 or dollars(0)) + (b5 or dollars(0))
    return value(total, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_17",
    type="money",
    mode="calculated",
    provides="total_income_nonobligated_spouse",
)
def total_income_allocated_to_nonobligated_spouse(context):
    line_1a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_1", type="money")
    line_1b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_14", type="money")
    cite = embedded("1c Total income (add lines 1a and 1b) .....................................................")
    if line_1a is None and line_1b is None:
        return no_value(evidence=[cite])
    val_1a = line_1a if line_1a is not None else dollars(0)
    val_1b = line_1b if line_1b is not None else dollars(0)
    return value(val_1a + val_1b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_18",
    type="money",
    mode="calculated",
    provides="total_income_other_spouse",
)
def total_income_allocated_to_other_spouse(context):
    line_1a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_2", type="money")
    line_1b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_15", type="money")
    cite = embedded("1c Total income (add lines 1a and 1b) .....................................................")
    if line_1a is None and line_1b is None:
        return no_value(evidence=[cite])
    val_1a = line_1a if line_1a is not None else dollars(0)
    val_1b = line_1b if line_1b is not None else dollars(0)
    return value(val_1a + val_1b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_19",
    type="money",
    mode="calculated",
    provides="total_income_joint",
)
def total_income_amount_shown_on_joint_return(context):
    line_1a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_3", type="money")
    line_1b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_16", type="money")
    cite = embedded("1c Total income (add lines 1a and 1b) .....................................................")
    if line_1a is None and line_1b is None:
        return no_value(evidence=[cite])
    val_1a = line_1a if line_1a is not None else dollars(0)
    val_1b = line_1b if line_1b is not None else dollars(0)
    return value(val_1a + val_1b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_20",
    type="money",
    mode="user_entry",
)
def federal_adjustments_allocated_to_nonobligated_spouse(context):
    amount = fact(
        context,
        "federal_adjustments_to_income.nonobligated_spouse",
        type="money",
        label="2a Federal adjustments to income – Allocate separate adjustments, such as an IRA deduction, to the spouse to whom they belong (from Form IT-201, line 18; Form IT-203, line 18, Federal amount column) - a – Allocated to nonobligated spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("such as an IRA deduction, to the spouse to whom they belong"),
            embedded("a – Allocated to"),
            embedded("nonobligated spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_21",
    type="money",
    mode="user_entry",
)
def federal_adjustments_allocated_to_other_spouse(context):
    amount = fact(
        context,
        "federal_adjustments_to_income.other_spouse",
        type="money",
        label="2a Federal adjustments to income – Allocate separate adjustments, such as an IRA deduction, to the spouse to whom they belong (from Form IT-201, line 18; Form IT-203, line 18, Federal amount column) - b – Allocated to other spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("such as an IRA deduction, to the spouse to whom they belong"),
            embedded("b – Allocated to"),
            embedded("other spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_22",
    type="money",
    mode="copied",
)
def federal_adjustments_amount_shown_on_joint_return(context):
    amount = fact(
        context,
        "federal_adjustments_to_income",
        type="money",
        label="2a Federal adjustments to income – Allocate separate adjustments, such as an IRA deduction, to the spouse to whom they belong (from Form IT-201, line 18; Form IT-203, line 18, Federal amount column) - c – Amount shown on joint return",
    )
    return value(
        amount,
        evidence=[
            embedded("such as an IRA deduction, to the spouse to whom they belong"),
            embedded("c – Amount shown"),
            embedded("on joint return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_23",
    type="money",
    mode="user_entry",
)
def mctmt_net_earnings_allocated_to_nonobligated_spouse(context):
    amount = fact(
        context,
        "mctmt_net_earnings.nonobligated_spouse",
        type="money",
        label="2b Total metropolitan commuter transportation mobility tax (MCTMT) net earnings (Form IT-201, add lines 54a and 54b; Form IT-203, add lines 52b and 52c) - a – Allocated to nonobligated spouse",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "2b Total metropolitan commuter transportation mobility tax (MCTMT)\n"
                "net earnings (Form IT-201, add lines 54a and 54b; Form IT-203, add\n"
                "lines 52b and 52c)................................................................................"
            ),
            embedded("a – Allocated to"),
            embedded("nonobligated spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_24",
    type="money",
    mode="user_entry",
)
def mctmt_net_earnings_allocated_to_other_spouse(context):
    amount = fact(
        context,
        "mctmt_net_earnings.other_spouse",
        type="money",
        label="2b Total metropolitan commuter transportation mobility tax (MCTMT) net earnings (Form IT-201, add lines 54a and 54b; Form IT-203, add lines 52b and 52c) - b – Allocated to other spouse",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "2b Total metropolitan commuter transportation mobility tax (MCTMT)\n"
                "net earnings (Form IT-201, add lines 54a and 54b; Form IT-203, add\n"
                "lines 52b and 52c)................................................................................"
            ),
            embedded("b – Allocated to"),
            embedded("other spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_25",
    type="money",
    mode="calculated",
    provides="mctmt_net_earnings",
)
def mctmt_net_earnings_amount_shown_on_joint_return(context):
    col_a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_23", type="money")
    col_b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_24", type="money")
    cite = embedded(
        "2b Total metropolitan commuter transportation mobility tax (MCTMT)\n"
        "net earnings (Form IT-201, add lines 54a and 54b; Form IT-203, add\n"
        "lines 52b and 52c)................................................................................"
    )
    if col_a is None and col_b is None:
        return no_value(evidence=[cite])
    val_a = col_a if col_a is not None else dollars(0)
    val_b = col_b if col_b is not None else dollars(0)
    return value(val_a + val_b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_26",
    type="money",
    mode="calculated",
    provides="total_taxes_and_sales_use_tax",
)
def total_taxes_and_sales_use_tax_amount_shown_on_joint_return(context):
    it201_46 = semantic_value(context, "total_nys_taxes", type="money")
    it201_58 = semantic_value(context, "total_nyc_yonkers_taxes_surcharges_mctmt", type="money")
    it201_59 = semantic_value(context, "sales_or_use_tax", type="money")

    it203_50 = semantic_value(context, "total_new_york_state_taxes", type="money")
    it203_55 = semantic_value(context, "total_nyc_yonkers_taxes_surcharges_and_mctmt", type="money")
    it203_56 = semantic_value(context, "it203_sales_or_use_tax", type="money")

    cite = embedded(
        "3 Total New York State/New York City/Yonkers taxes/MCTMT and\n"
        "sales or use tax (Form\u202fIT\u2011201, add lines 46, 58, and 59; Form IT-203,\n"
        "add lines 50, 55, and 56) ......................................................................"
    )

    if it201_46 is not None or it201_58 is not None or it201_59 is not None:
        total = (it201_46 or dollars(0)) + (it201_58 or dollars(0)) + (it201_59 or dollars(0))
        return value(total, evidence=[cite])

    if it203_50 is not None or it203_55 is not None or it203_56 is not None:
        total = (it203_50 or dollars(0)) + (it203_55 or dollars(0)) + (it203_56 or dollars(0))
        return value(total, evidence=[cite])

    return no_value(evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_27",
    type="money",
    mode="user_entry",
)
def income_tax_withheld_allocated_to_nonobligated_spouse(context):
    amount = fact(
        context,
        "income_tax_withheld.nonobligated_spouse",
        type="money",
        label="4a Income tax withheld – Allocate New York State/New York City/Yonkers income tax withheld to each spouse as shown on federal Forms W-2 - a – Allocated to nonobligated spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("4a Income tax withheld – Allocate New York State/New York City/Yonkers"),
            embedded("income tax withheld to each spouse as shown on federal Forms W-2 ..."),
            embedded("a – Allocated to"),
            embedded("nonobligated spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_28",
    type="money",
    mode="user_entry",
)
def income_tax_withheld_allocated_to_other_spouse(context):
    amount = fact(
        context,
        "income_tax_withheld.other_spouse",
        type="money",
        label="4a Income tax withheld – Allocate New York State/New York City/Yonkers income tax withheld to each spouse as shown on federal Forms W-2 - b – Allocated to other spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("4a Income tax withheld – Allocate New York State/New York City/Yonkers"),
            embedded("income tax withheld to each spouse as shown on federal Forms W-2 ..."),
            embedded("b – Allocated to"),
            embedded("other spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_29",
    type="money",
    mode="calculated",
    provides="income_tax_withheld",
)
def income_tax_withheld_amount_shown_on_joint_return(context):
    col_a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_27", type="money")
    col_b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_28", type="money")
    cite = embedded(
        "4a Income tax withheld – Allocate New York State/New York City/Yonkers\n"
        "income tax withheld to each spouse as shown on federal Forms W-2 ..."
    )
    if col_a is None and col_b is None:
        return no_value(evidence=[cite])
    val_a = col_a if col_a is not None else dollars(0)
    val_b = col_b if col_b is not None else dollars(0)
    return value(val_a + val_b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_30",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments_allocated_to_nonobligated_spouse(context):
    amount = fact(
        context,
        "estimated_tax_payments.nonobligated_spouse",
        type="money",
        label="4b Estimated tax payments (including estimated tax paid by nonresidents on the sale or transfer of real property, estimated tax paid by nonresidents on the gain from the sale of shares of stock in a cooperative housing corporation, and estimated tax paid on your behalf by a partnership or corporation) and amount paid with extension Form IT-370 – Allocate joint estimated tax payments (Form IT-201, line 75; Form IT-203, line 65) - a – Allocated to nonobligated spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("extension Form\u202fIT-370 – Allocate joint estimated tax payments"),
            embedded("(Form\u202fIT-201, line 75; Form\u202fIT-203, line 65) ............................................"),
            embedded("a – Allocated to"),
            embedded("nonobligated spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_31",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments_allocated_to_other_spouse(context):
    amount = fact(
        context,
        "estimated_tax_payments.other_spouse",
        type="money",
        label="4b Estimated tax payments (including estimated tax paid by nonresidents on the sale or transfer of real property, estimated tax paid by nonresidents on the gain from the sale of shares of stock in a cooperative housing corporation, and estimated tax paid on your behalf by a partnership or corporation) and amount paid with extension Form IT-370 – Allocate joint estimated tax payments (Form IT-201, line 75; Form IT-203, line 65) - b – Allocated to other spouse",
    )
    return value(
        amount,
        evidence=[
            embedded("extension Form\u202fIT-370 – Allocate joint estimated tax payments"),
            embedded("(Form\u202fIT-201, line 75; Form\u202fIT-203, line 65) ............................................"),
            embedded("b – Allocated to"),
            embedded("other spouse"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_32",
    type="money",
    mode="copied",
)
def estimated_tax_payments_amount_shown_on_joint_return(context):
    amount = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="4b Estimated tax payments (including estimated tax paid by nonresidents on the sale or transfer of real property, estimated tax paid by nonresidents on the gain from the sale of shares of stock in a cooperative housing corporation, and estimated tax paid on your behalf by a partnership or corporation) and amount paid with extension Form IT-370 – Allocate joint estimated tax payments (Form IT-201, line 75; Form IT-203, line 65) - c – Amount shown on joint return",
    )
    return value(
        amount,
        evidence=[
            embedded("extension Form\u202fIT-370 – Allocate joint estimated tax payments"),
            embedded("(Form\u202fIT-201, line 75; Form\u202fIT-203, line 65) ............................................"),
            embedded("c – Amount shown"),
            embedded("on joint return"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_33",
    type="money",
    mode="calculated",
    provides="total_prepayments_nonobligated_spouse",
)
def total_prepayments_allocated_to_nonobligated_spouse(context):
    line_4a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_27", type="money")
    line_4b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_30", type="money")
    cite = embedded("4c Total prepayments (add lines 4a and 4b) ............................................")
    if line_4a is None and line_4b is None:
        return no_value(evidence=[cite])
    val_4a = line_4a if line_4a is not None else dollars(0)
    val_4b = line_4b if line_4b is not None else dollars(0)
    return value(val_4a + val_4b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_34",
    type="money",
    mode="calculated",
    provides="total_prepayments_other_spouse",
)
def total_prepayments_allocated_to_other_spouse(context):
    line_4a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_28", type="money")
    line_4b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_31", type="money")
    cite = embedded("4c Total prepayments (add lines 4a and 4b) ............................................")
    if line_4a is None and line_4b is None:
        return no_value(evidence=[cite])
    val_4a = line_4a if line_4a is not None else dollars(0)
    val_4b = line_4b if line_4b is not None else dollars(0)
    return value(val_4a + val_4b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_35",
    type="money",
    mode="calculated",
    provides="total_prepayments",
)
def total_prepayments_amount_shown_on_joint_return(context):
    line_4a = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_29", type="money")
    line_4b = field(context, "ny.source_documents.it280_2025_fill_in.page_2.field_32", type="money")
    cite = embedded("4c Total prepayments (add lines 4a and 4b) ............................................")
    if line_4a is None and line_4b is None:
        return no_value(evidence=[cite])
    val_4a = line_4a if line_4a is not None else dollars(0)
    val_4b = line_4b if line_4b is not None else dollars(0)
    return value(val_4a + val_4b, evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_36",
    type="date",
    mode="user_entry",
)
def preparer_signature_date(context):
    sig_date = fact(
        context,
        "preparer.date",
        type="date",
        label="Paid preparer must complete (see instr.) - Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("▼  Paid preparer must complete (see instr.)  ▼ Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_37",
    type="text",
    mode="user_entry",
)
def preparer_nytprin(context):
    nytprin = fact(
        context,
        "preparer_nytprin",
        type="text",
        label="Preparer's NYTPRIN",
    )
    return value(
        nytprin,
        evidence=[
            embedded("Preparer’s NYTPRIN"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_38",
    type="text",
    mode="user_entry",
)
def preparer_ptin_or_ssn(context):
    ptin_ssn = fact(
        context,
        "preparer_ptin_or_ssn",
        type="text",
        label="Preparer's PTIN or SSN",
    )
    return value(
        ptin_ssn,
        evidence=[
            embedded("Preparer’s PTIN or SSN"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_39",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm's name (or yours, if self-employed)",
    )
    return value(
        firm_name,
        evidence=[
            embedded("Firm’s name (or yours, if self-employed)"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_40",
    type="text",
    mode="user_entry",
)
def preparer_address_line_1(context):
    address = fact(
        context,
        "preparer_address_line_1",
        type="text",
        label="Address",
    )
    return value(
        address,
        evidence=[
            embedded("Address"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_41",
    type="text",
    mode="user_entry",
)
def preparer_address_line_2(context):
    address = fact(
        context,
        "preparer_address_line_2",
        type="text",
        label="Address (line 2)",
    )
    return value(
        address,
        evidence=[
            embedded("Address"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_42",
    type="text",
    mode="user_entry",
)
def preparer_email(context):
    email = fact(
        context,
        "preparer_email",
        type="text",
        label="Email:",
    )
    return value(
        email,
        evidence=[
            embedded("Email:"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_43",
    type="text",
    mode="user_entry",
)
def preparer_ein(context):
    ein = fact(
        context,
        "preparer_ein",
        type="text",
        label="Employer identification number",
    )
    return value(
        ein,
        evidence=[
            embedded("Employer identification number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_44",
    type="text",
    mode="calculated",
    provides="it280_preparer_nytprin_exclusion_code",
)
def preparer_nytprin_exclusion_code(context):
    nytprin = field(
        context,
        "ny.source_documents.it280_2025_fill_in.page_2.field_37",
        type="text",
    )
    cite = instruction(
        "ny.source_documents.it280i_2025.section_0005",
        "If you are not required to have a NYTPRIN, enter\n"
        "in the NYTPRIN excl. code box one of the specified 2-digit\n"
        "codes listed below that indicates why you are exempt from the\n"
        "registration requirement. You must enter a NYTPRIN or an\n"
        "exclusion code.",
    )
    if nytprin is not None and nytprin != "":
        return no_value(evidence=[cite])
    code = choice(
        context,
        "paid_preparer_exemption_code",
        label="NYTPRIN exclusion code",
        options={
            "01": "Attorney",
            "02": "Employee of attorney",
            "03": "CPA",
            "04": "Employee of CPA",
            "05": "PA (Public Accountant)",
            "06": "Employee of PA",
            "07": "Enrolled agent",
            "08": "Employee of enrolled agent",
            "09": "Volunteer tax preparer",
            "10": "Employee of business preparing that business’ return",
        },
    )
    if code is not None:
        return value(code, evidence=[cite])
    return no_value(evidence=[cite])

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_45",
    type="date",
    mode="user_entry",
)
def nonobligated_spouse_signature_date(context):
    sig_date = fact(
        context,
        "nonobligated_spouse_signature_date",
        type="date",
        label="Date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("Nonobligated spouse’s signature"),
            embedded("Date"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_46",
    type="text",
    mode="user_entry",
)
def nonobligated_spouse_daytime_phone_area_code(context):
    area_code = fact(
        context,
        "daytime_phone_number.area_code",
        type="text",
        label="Daytime phone number (area code)",
    )
    return value(
        area_code,
        evidence=[
            embedded("Daytime phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_47",
    type="text",
    mode="user_entry",
)
def nonobligated_spouse_daytime_phone_local_number(context):
    phone_number = fact(
        context,
        "daytime_phone_number.local_number",
        type="text",
        label="Daytime phone number",
    )
    return value(
        phone_number,
        evidence=[
            embedded("Daytime phone number"),
        ],
    )

@field_rule(
    target="ny.source_documents.it280_2025_fill_in.page_2.field_48",
    type="text",
    mode="user_entry",
)
def nonobligated_spouse_email_address(context):
    email = fact(
        context,
        "nonobligated_spouse_email",
        type="text",
        label="Nonobligated spouse’s email address",
    )
    return value(
        email,
        evidence=[
            embedded("Nonobligated spouse’s email address"),
        ],
    )
