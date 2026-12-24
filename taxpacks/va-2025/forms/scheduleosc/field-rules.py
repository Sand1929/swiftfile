@field_rule(target="va.source_documents.2025_schedule_osc.page_1.field_1", type="text", mode="user_entry")
def social_security_number(context):
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    is_form_760py = (
        py_total_tax is not None
        or py_vti is not None
        or py_spouse_vti is not None
    )
    if is_form_760py:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
            description="Your Social Security Number as shown on your Virginia Form 760PY return.",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Social Security Number",
            description="Your Social Security Number as shown on your Virginia return.",
        )
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(target="va.source_documents.2025_schedule_osc.page_1.field_2", type="text", mode="user_entry")
def taxpayer_name_on_virginia_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on Virginia return",
        description="Name(s) as shown on your Virginia income tax return.",
    )
    return value(name, evidence=[embedded("Name(s) as shown on Virginia return")])


@field_rule(target="va.source_documents.2025_schedule_osc.page_1.field_3", type="boolean", mode="user_entry")
def claiming_border_state_dollar_amount(context):
    form_ev = embedded("Fill in oval if claiming border state")
    border_760_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "Border State Computation Kentucky, Maryland, North\n"
        "Carolina, or West Virginia\n\n"
        "If you are required to file a return with Virginia and only one\n"
        "other state and that state is listed above, you may qualify for\n"
        "a special computation if:\n\n"
        "• The income from that state consists solely of wages,\n"
        "salaries, or business income from federal Schedule C\n"
        "that is taxed by the state; and\n"
        "• Your Virginia Taxable Income is at least equal to the\n"
        "Qualifying Taxable Income on the border state’s return;\n"
        "then\n"
        "• Mark the border state oval and enter “100.0” in the",
    )
    joint_760_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0003",
        "If filing a joint return and each spouse filed a return separately\n"
        "in only one other state and that state is listed above, then\n"
        "each spouse may use the border state computation to\n"
        "compute the credit.",
    )
    border_760py_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "Border State Computation - Kentucky, Maryland, North\n"
        "Carolina, or West Virginia\n\n"
        "If you are required to file a return with Virginia and only one\n"
        "other state and that state is listed above, you may qualify for\n"
        "a special computation if:\n\n"
        "• The income from that state consists solely of wages,\n"
        "salaries, or business income from federal Schedule C\n"
        "that is taxed by the state; and\n"
        "• Your Virginia Taxable Income is at least equal to the\n"
        "Qualifying Taxable Income on the border state’s return;\n"
        "then\n"
        "• Mark the border state oval and enter “100.0” in the\n"
        "Income Percentage field.",
    )
    joint_760py_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0003",
        "If filing a joint return and each spouse filed a return separately\n"
        "in only one other state and that state is listed above, then\n"
        "each spouse may use the border state computation to\n"
        "compute the credit.",
    )

    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    if (form_763_tax is not None and form_763_tax > dollars(0)) or (form_763_vti is not None and form_763_vti > dollars(0)):
        return no_value(evidence=[form_ev, border_760_ev])

    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    is_form_760py = (
        form_760py_tax is not None
        or form_760py_vti is not None
        or form_760py_spouse_vti is not None
    )
    if is_form_760py:
        border_ev = border_760py_ev
        joint_ev = joint_760py_ev
    else:
        border_ev = border_760_ev
        joint_ev = joint_760_ev

    line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
    border_states = (
        "KY", "ky", "Ky", "kY",
        "MD", "md", "Md", "mD",
        "NC", "nc", "Nc", "nC",
        "WV", "wv", "Wv", "wV",
    )
    if line_6 not in border_states:
        return no_value(evidence=[form_ev, border_ev])

    line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
    line_4 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_24", type="money")
    if line_3 is None or line_4 is None or line_3 <= dollars(0) or line_4 < line_3:
        return no_value(evidence=[form_ev, border_ev])

    line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
    line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
    has_comp_2 = (
        (line_16 is not None and line_16 != "")
        or (line_13 is not None and line_13 > dollars(0))
    )
    if has_comp_2:
        line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
        line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
        line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
        line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
        opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
        both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
        if not (opposite_spouses and both_filed_separately):
            return no_value(evidence=[form_ev, border_ev, joint_ev])

        va_filing_status = choice(
            context,
            "filing_status",
            label="Virginia filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Separately on This Combined Return",
                "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
            },
        )
        if is_form_760py:
            is_joint_or_combined = va_filing_status in (
                "married_filing_jointly",
                "married_filing_combined",
                "married_spouse_no_income",
            )
        else:
            is_joint_or_combined = va_filing_status in (
                "married_filing_jointly",
                "married_spouse_no_income",
            )
        if not is_joint_or_combined:
            return no_value(evidence=[form_ev, border_ev, joint_ev])

    claiming = fact(
        context,
        "claiming_border_state_dollar_amount",
        type="boolean",
        label="Claiming border state computation",
        description=(
            "Fill in oval if you qualify for and are claiming the border state computation "
            "(income from KY, MD, NC, or WV consists solely of wages, salaries, or federal "
            "Schedule C business income taxed by that state)."
        ),
    )
    return value(claiming, evidence=[form_ev, border_ev])


@field_rule(target="va.source_documents.2025_schedule_osc.page_1.field_4", type="choice", mode="user_entry")
def other_state_filing_status_credit_computation_1(context):
    status = choice(
        context,
        "other_state_filing_status.credit_computation_1",
        label="Filing status claimed on other state's return (Credit Computation 1)",
        description="Code identifying the filing status claimed on the other state's tax return for Credit Computation 1.",
        options={
            "1": "Single",
            "2": "Married Filing Jointly",
            "3": "Married Filing Separately",
            "4": "Unified",
            "5": "Other",
        },
    )
    return value(
        status,
        evidence=[
            embedded("Enter the number listed below to identify the filing status claimed on the other state’s tax return... 1"),
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0005",
                "Enter the code for the filing status on the other state’s return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_5",
    type="money",
    mode="calculated",
    provides="total_credit",
)
def total_other_state_tax_credit(context):
    line_10 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_17", type="money", blank="zero")
    line_20 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_6", type="money", blank="zero")
    form_ev = embedded(
        "21. Total Credit. Enter the total of Lines 10 and 20 of Schedule OSC. Also enter on Form 760,\n"
        "Line 24; Form 760PY, Line 24; or Form 763, Line 24"
    )
    total = line_10 + line_20

    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")

    if (form_763_tax is not None and form_763_tax > dollars(0)) or (form_763_vti is not None and form_763_vti > dollars(0)):
        return_line_18_tax = form_763_tax
        cap_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0007",
            "The sum of all nonrefundable credits claimed\ncannot exceed your tax liability on Line 18 of Form 763.",
        )
    elif (form_760py_tax is not None and form_760py_tax > dollars(0)) or (form_760py_vti is not None and form_760py_vti > dollars(0)) or (form_760py_spouse_vti is not None and form_760py_spouse_vti > dollars(0)):
        return_line_18_tax = form_760py_tax
        cap_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "The sum of all nonrefundable credits claimed\ncannot exceed your tax liability on Line 18 of Form 760PY.",
        )
    elif form_760_tax is not None or form_760_vti is not None:
        return_line_18_tax = form_760_tax
        cap_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "The sum of all nonrefundable credits claimed cannot\nexceed your tax liability on Line 18 of Form 760.",
        )
    else:
        return_line_18_tax = None
        cap_ev = form_ev

    if return_line_18_tax is not None:
        capped_total = min(total, max(dollars(0), return_line_18_tax))
        return value(capped_total, evidence=[form_ev, cap_ev])
    return value(total, evidence=[form_ev])

@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_6",
    type="money",
    mode="calculated",
    provides="credit_2",
)
def credit_computation_2_credit(context):
    form_ev_1 = embedded(
        "20. Credit. If filing Form 760 or Form 760PY, enter the lesser of Line 15 or Line 19. If filing"
    )
    form_ev_2 = embedded(
        "Form 763, enter the lesser of Line 17 or Line 19. ...................................................................... 20"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev_1, form_ev_2])

    line_19 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_7", type="money")
    line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")

    reverse_credit_states = (
        "AZ", "az", "Az", "aZ",
        "CA", "ca", "Ca", "cA",
        "DC", "dc", "Dc", "dC",
        "OR", "or", "Or", "oR",
    )

    if is_form_763:
        credit_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0007",
            "Line 10 Credit\nEnter the lesser of Line 7 or Line 9.",
        )
        line_17 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_10", type="money")
        if line_17 is None or line_19 is None:
            return no_value(evidence=[form_ev_1, form_ev_2, credit_ev])
        if line_16 is not None and line_16 != "" and line_16 not in reverse_credit_states:
            return value(dollars(0), evidence=[form_ev_1, form_ev_2, credit_ev])
        return value(max(dollars(0), min(line_17, line_19)), evidence=[form_ev_1, form_ev_2, credit_ev])

    if is_form_760py:
        credit_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 10 Credit\nEnter the lesser of Line 5 or Line 9.",
        )
        az_ca_or_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0002",
            "Arizona, California, or Oregon: If you have income from\n"
            "one of these states, do not claim the credit for tax paid on\n"
            "such income on your Virginia income tax return.",
        )
        dc_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0002",
            "District of Columbia: If you have income from the District of\n"
            "Columbia, do not claim the credit for tax paid on the income\n"
            "on your Virginia income tax return.",
        )
    else:
        credit_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 10 Credit\nEnter the lesser of Line 5 or Line 9.",
        )
        az_ca_or_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0002",
            "Arizona, California, or Oregon If you have income from\n"
            "one of these states, do not claim the credit for tax paid on\n"
            "the income on your Virginia income tax return.",
        )
        dc_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0002",
            "District of Columbia If you have income from the District of\n"
            "Columbia, do not claim the credit for tax paid on the income\n"
            "on your Virginia income tax return.",
        )

    line_15 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_12", type="money")
    if line_15 is None or line_19 is None:
        return no_value(evidence=[form_ev_1, form_ev_2, credit_ev])

    line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
    if line_16 in reverse_credit_states and line_11 not in ("4", "5"):
        return value(dollars(0), evidence=[form_ev_1, form_ev_2, az_ca_or_ev, dc_ev])

    return value(max(dollars(0), min(line_15, line_19)), evidence=[form_ev_1, form_ev_2, credit_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_7",
    type="money",
    mode="calculated",
    provides="tentative_credit_2",
)
def credit_computation_2_tentative_credit(context):
    form_ev_1 = embedded(
        "19. If filing Form 760 or Form 760PY, multiply Line 17 by Line 18. If filing Form 763, multiply"
    )
    form_ev_2 = embedded(
        "Line 15 by Line 18....................................................................................................................... 19"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev_1, form_ev_2])

    if is_form_763:
        ratio_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0006",
            "Line 9 Virginia Ratio\nMultiply Line 5 by Line 8.",
        )
        pct_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 4 by Line 3. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = pct_ev
        joint_ev = pct_ev
    elif is_form_760py:
        ratio_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 9 Virginia Ratio\nMultiply Line 7 by Line 8.",
        )
        pct_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 8 Income Percentage\n\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Border State Computation - Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the\n"
            "Income Percentage field.",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )
    else:
        ratio_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 9 Virginia Ratio\nMultiply Line 7 by Line 8.",
        )
        pct_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Border State Computation Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )

    line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
    line_14 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_13", type="money")
    if is_form_763:
        base_tax = field(context, "va.source_documents.2025_schedule_osc.page_1.field_12", type="money")
        numerator = line_14
        denominator = line_13
    else:
        base_tax = field(context, "va.source_documents.2025_schedule_osc.page_1.field_10", type="money")
        numerator = line_13
        denominator = line_14

    if line_13 is None or line_14 is None or base_tax is None or denominator <= dollars(0):
        return no_value(evidence=[form_ev_1, form_ev_2, ratio_ev, pct_ev])

    if not is_form_763 and line_13 > dollars(0) and line_14 >= line_13:
        line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
        border_states = (
            "KY", "ky", "Ky", "kY",
            "MD", "md", "Md", "mD",
            "NC", "nc", "Nc", "nC",
            "WV", "wv", "Wv", "wV",
        )
        if line_16 in border_states:
            line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
            line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
            has_comp_1 = (
                (line_6 is not None and line_6 != "")
                or (line_3 is not None and line_3 > dollars(0))
            )
            single_state_ok = True
            if has_comp_1:
                line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
                line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
                line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
                line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
                opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
                both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
                if opposite_spouses and both_filed_separately:
                    va_filing_status = choice(
                        context,
                        "filing_status",
                        label="Virginia filing status",
                        description="Filing status claimed on your Virginia income tax return.",
                        options={
                            "single": "Single",
                            "married_filing_jointly": "Married Filing Jointly",
                            "married_filing_separately": "Married Filing Separately",
                            "married_filing_combined": "Married Filing Separately on This Combined Return",
                            "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
                        },
                    )
                    if is_form_760py:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_filing_combined",
                            "married_spouse_no_income",
                        )
                    else:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_spouse_no_income",
                        )
                else:
                    single_state_ok = False

            if single_state_ok:
                claiming_border_2 = fact(
                    context,
                    "claiming_border_state.credit_computation_2",
                    type="boolean",
                    label="Claiming border state computation (Credit Computation 2)",
                    description=(
                        "Are you claiming the border state computation for Credit Computation 2 "
                        "(income from KY, MD, NC, or WV consists solely of wages, salaries, or "
                        "federal Schedule C business income taxed by that state)?"
                    ),
                )
                if claiming_border_2:
                    return value(
                        round_dollars(base_tax),
                        evidence=[form_ev_1, form_ev_2, ratio_ev, border_ev, joint_ev],
                    )

    if numerator <= dollars(0):
        return value(dollars(0), evidence=[form_ev_1, form_ev_2, ratio_ev, pct_ev])

    ratio = numerator / denominator
    pct_ratio = round_rate(ratio, 3)
    if pct_ratio > 1:
        pct_ratio = 1
    elif pct_ratio < 0.001:
        pct_ratio = 0.001

    return value(round_dollars(base_tax * pct_ratio), evidence=[form_ev_1, form_ev_2, ratio_ev, pct_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_8",
    type="text",
    mode="calculated",
    provides="income_percentage_decimal_2",
)
def credit_computation_2_income_percentage_decimal(context):
    form_ev_1 = embedded(
        "18. Income percentage. If filing Form 760 or Form 760PY, divide Line 13 by Line 14. If filing"
    )
    form_ev_2 = embedded(
        "Form 763, divide Line 14 by Line 13. Compute to one decimal place, not to exceed 100%."
    )
    form_ev_3 = embedded(
        "For example, 0.3163 becomes 31.6%. If claiming a border state, see instructions ................... 18"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3])

    if is_form_763:
        pct_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 4 by Line 3. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = pct_ev
        joint_ev = pct_ev
    elif is_form_760py:
        pct_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 8 Income Percentage\n\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Border State Computation - Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the\n"
            "Income Percentage field.",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )
    else:
        pct_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Border State Computation Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )

    line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
    line_14 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_13", type="money")
    if is_form_763:
        numerator = line_14
        denominator = line_13
    else:
        numerator = line_13
        denominator = line_14

    if line_13 is None or line_14 is None or denominator <= dollars(0):
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3, pct_ev])

    if not is_form_763 and line_13 > dollars(0) and line_14 >= line_13:
        line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
        border_states = (
            "KY", "ky", "Ky", "kY",
            "MD", "md", "Md", "mD",
            "NC", "nc", "Nc", "nC",
            "WV", "wv", "Wv", "wV",
        )
        if line_16 in border_states:
            line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
            line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
            has_comp_1 = (
                (line_6 is not None and line_6 != "")
                or (line_3 is not None and line_3 > dollars(0))
            )
            single_state_ok = True
            if has_comp_1:
                line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
                line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
                line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
                line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
                opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
                both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
                if opposite_spouses and both_filed_separately:
                    va_filing_status = choice(
                        context,
                        "filing_status",
                        label="Virginia filing status",
                        description="Filing status claimed on your Virginia income tax return.",
                        options={
                            "single": "Single",
                            "married_filing_jointly": "Married Filing Jointly",
                            "married_filing_separately": "Married Filing Separately",
                            "married_filing_combined": "Married Filing Separately on This Combined Return",
                            "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
                        },
                    )
                    if is_form_760py:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_filing_combined",
                            "married_spouse_no_income",
                        )
                    else:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_spouse_no_income",
                        )
                else:
                    single_state_ok = False

            if single_state_ok:
                claiming_border_2 = fact(
                    context,
                    "claiming_border_state.credit_computation_2",
                    type="boolean",
                    label="Claiming border state computation (Credit Computation 2)",
                    description=(
                        "Are you claiming the border state computation for Credit Computation 2 "
                        "(income from KY, MD, NC, or WV consists solely of wages, salaries, or "
                        "federal Schedule C business income taxed by that state)?"
                    ),
                )
                if claiming_border_2:
                    return value(
                        text("0"),
                        evidence=[form_ev_1, form_ev_2, form_ev_3, border_ev, joint_ev],
                    )

    if numerator <= dollars(0):
        return value(text("0"), evidence=[form_ev_1, form_ev_2, form_ev_3, pct_ev])

    ratio = numerator / denominator
    pct_ratio = round_rate(ratio, 3)
    if pct_ratio > 1:
        pct_ratio = 1
    elif pct_ratio < 0.001:
        pct_ratio = 0.001

    total_tenths = whole_number(round_rate(pct_ratio * 1000, 0))
    decimal_digit = digit(total_tenths, 4, 4)
    return value(text(decimal_digit), evidence=[form_ev_1, form_ev_2, form_ev_3, pct_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_9",
    type="text",
    mode="calculated",
    provides="income_percentage_whole_2",
)
def credit_computation_2_income_percentage_whole(context):
    form_ev_1 = embedded(
        "18. Income percentage. If filing Form 760 or Form 760PY, divide Line 13 by Line 14. If filing"
    )
    form_ev_2 = embedded(
        "Form 763, divide Line 14 by Line 13. Compute to one decimal place, not to exceed 100%."
    )
    form_ev_3 = embedded(
        "For example, 0.3163 becomes 31.6%. If claiming a border state, see instructions ................... 18"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3])

    if is_form_763:
        pct_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 4 by Line 3. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = pct_ev
        joint_ev = pct_ev
    elif is_form_760py:
        pct_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 8 Income Percentage\n\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Border State Computation - Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the\n"
            "Income Percentage field.",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )
    else:
        pct_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Border State Computation Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )

    line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
    line_14 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_13", type="money")
    if is_form_763:
        numerator = line_14
        denominator = line_13
    else:
        numerator = line_13
        denominator = line_14

    if line_13 is None or line_14 is None or denominator <= dollars(0):
        return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3, pct_ev])

    if not is_form_763 and line_13 > dollars(0) and line_14 >= line_13:
        line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
        border_states = (
            "KY", "ky", "Ky", "kY",
            "MD", "md", "Md", "mD",
            "NC", "nc", "Nc", "nC",
            "WV", "wv", "Wv", "wV",
        )
        if line_16 in border_states:
            line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
            line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
            has_comp_1 = (
                (line_6 is not None and line_6 != "")
                or (line_3 is not None and line_3 > dollars(0))
            )
            single_state_ok = True
            if has_comp_1:
                line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
                line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
                line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
                line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
                opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
                both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
                if opposite_spouses and both_filed_separately:
                    va_filing_status = choice(
                        context,
                        "filing_status",
                        label="Virginia filing status",
                        description="Filing status claimed on your Virginia income tax return.",
                        options={
                            "single": "Single",
                            "married_filing_jointly": "Married Filing Jointly",
                            "married_filing_separately": "Married Filing Separately",
                            "married_filing_combined": "Married Filing Separately on This Combined Return",
                            "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
                        },
                    )
                    if is_form_760py:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_filing_combined",
                            "married_spouse_no_income",
                        )
                    else:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_spouse_no_income",
                        )
                else:
                    single_state_ok = False

            if single_state_ok:
                claiming_border_2 = fact(
                    context,
                    "claiming_border_state.credit_computation_2",
                    type="boolean",
                    label="Claiming border state computation (Credit Computation 2)",
                    description=(
                        "Are you claiming the border state computation for Credit Computation 2 "
                        "(income from KY, MD, NC, or WV consists solely of wages, salaries, or "
                        "federal Schedule C business income taxed by that state)?"
                    ),
                )
                if claiming_border_2:
                    return value(
                        text("100"),
                        evidence=[form_ev_1, form_ev_2, form_ev_3, border_ev, joint_ev],
                    )

    if numerator <= dollars(0):
        return value(text("0"), evidence=[form_ev_1, form_ev_2, form_ev_3, pct_ev])

    ratio = numerator / denominator
    pct_ratio = round_rate(ratio, 3)
    if pct_ratio > 1:
        pct_ratio = 1
    elif pct_ratio < 0.001:
        pct_ratio = 0.001

    total_tenths = whole_number(round_rate(pct_ratio * 1000, 0))
    d1 = digit(total_tenths, 1, 4)
    d2 = digit(total_tenths, 2, 4)
    d3 = digit(total_tenths, 3, 4)
    if d1 != "0":
        whole_part = d1 + d2 + d3
    elif d2 != "0":
        whole_part = d2 + d3
    else:
        whole_part = d3
    return value(text(whole_part), evidence=[form_ev_1, form_ev_2, form_ev_3, pct_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_10",
    type="money",
    mode="calculated",
    provides="osc_virginia_income_tax_2",
)
def credit_computation_2_virginia_income_tax(context):
    form_ev = embedded("17. Virginia Income Tax. See instructions")

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        tax_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0004",
            "Line 7 Virginia Income Tax\nEnter your Virginia income tax from Line 18 of Form 763.\n"
            "Married taxpayers, include only tax on the income from Line 4.",
        )
        return_line_18_tax = form_763_tax
    elif is_form_760py:
        tax_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 7 Virginia Income Tax\nEnter your Virginia income tax from Line 18 of Form 760PY.\n"
            "Married taxpayers, include only tax on the income from Line 4.",
        )
        return_line_18_tax = form_760py_tax
    else:
        tax_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 7 Virginia Income Tax\nEnter your Virginia income tax from Line 18 of Form 760.\n"
            "Married taxpayers, include only tax on the income from Line 4.",
        )
        return_line_18_tax = form_760_tax

    line_14 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_13", type="money")
    if line_14 is None:
        return no_value(evidence=[form_ev, tax_ev])
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[form_ev, tax_ev])

    if is_form_763:
        if form_763_vti is not None and line_14 == form_763_vti and form_763_tax is not None:
            return value(max(dollars(0), form_763_tax), evidence=[form_ev, tax_ev])
    elif is_form_760py:
        py_col_a_tax = semantic_value(context, "income_tax", type="money")
        py_col_b_tax = semantic_value(context, "spouse_income_tax", type="money")
        if (
            form_760py_vti is not None
            and form_760py_spouse_vti is not None
            and form_760py_vti > dollars(0)
            and form_760py_spouse_vti > dollars(0)
            and line_14 == form_760py_vti + form_760py_spouse_vti
            and form_760py_tax is not None
        ):
            return value(max(dollars(0), form_760py_tax), evidence=[form_ev, tax_ev])
        if form_760py_vti is not None and line_14 == form_760py_vti:
            if py_col_a_tax is not None:
                return value(max(dollars(0), py_col_a_tax), evidence=[form_ev, tax_ev])
            if (
                (form_760py_spouse_vti is None or form_760py_spouse_vti <= dollars(0))
                and form_760py_tax is not None
            ):
                return value(max(dollars(0), form_760py_tax), evidence=[form_ev, tax_ev])
        if form_760py_spouse_vti is not None and line_14 == form_760py_spouse_vti:
            if py_col_b_tax is not None:
                return value(max(dollars(0), py_col_b_tax), evidence=[form_ev, tax_ev])
            if (
                (form_760py_vti is None or form_760py_vti <= dollars(0))
                and form_760py_tax is not None
            ):
                return value(max(dollars(0), form_760py_tax), evidence=[form_ev, tax_ev])
    else:
        if form_760_vti is not None and line_14 == form_760_vti and form_760_tax is not None:
            return value(max(dollars(0), form_760_tax), evidence=[form_ev, tax_ev])

    if return_line_18_tax is not None and return_line_18_tax <= dollars(0):
        return value(dollars(0), evidence=[form_ev, tax_ev])

    if line_14 <= dollars(3000):
        computed_tax = round_dollars(line_14 * 0.02)
    elif line_14 <= dollars(5000):
        computed_tax = round_dollars(dollars(60) + (line_14 - dollars(3000)) * 0.03)
    elif line_14 <= dollars(17000):
        computed_tax = round_dollars(dollars(120) + (line_14 - dollars(5000)) * 0.05)
    else:
        computed_tax = round_dollars(dollars(720) + (line_14 - dollars(17000)) * 0.0575)

    if return_line_18_tax is not None:
        computed_tax = min(computed_tax, return_line_18_tax)

    return value(computed_tax, evidence=[form_ev, tax_ev])

@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_11",
    type="text",
    mode="user_entry",
)
def credit_computation_2_other_state_code(context):
    form_ev = embedded(
        "16. Identify the state and ENCLOSE a copy of the other state’s return............................................ 16"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Line 6 Identify the State\nEnter the 2-character postal abbreviation for the state.",
    )
    state_code = fact(
        context,
        "other_state_code.credit_computation_2",
        type="text",
        label="Other state postal abbreviation (Credit Computation 2)",
        description=(
            "2-character postal abbreviation for the other state for Credit Computation 2 "
            "(leave blank if not claiming a second credit)."
        ),
    )
    if state_code is None or state_code == "":
        return no_value(evidence=[form_ev, inst_ev])
    supporting(
        context,
        "other_state_return_or_statement.credit_computation_2",
        type="text",
        label="Copy of the other state's return or required pass-through/S corporation statement (Credit Computation 2)",
        evidence=[form_ev],
    )
    require(
        context,
        "other_state_return_or_statement.credit_computation_2",
        evidence=[form_ev],
    )
    return value(state_code, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_12",
    type="money",
    mode="user_entry",
)
def credit_computation_2_qualifying_tax_liability(context):
    form_ev = embedded(
        "15. Qualifying tax liability owed to the other state. See instructions.................................................. 15"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Line 5 Qualifying Tax Liability\nEnter the net tax liability after nonrefundable credits reported\non the other state’s return. Married taxpayers, include only\nthe tax on the income from Line 3.",
    )
    tax_liability = fact(
        context,
        "qualifying_tax_liability.credit_computation_2",
        type="money",
        label="Qualifying tax liability owed to other state (Credit Computation 2)",
        description=(
            "Net tax liability after nonrefundable credits reported on the other state's return "
            "attributable to the qualifying income on Line 13 (leave blank if not claiming a second credit)."
        ),
    )
    if tax_liability is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(tax_liability, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_13",
    type="money",
    mode="calculated",
    provides="osc_virginia_taxable_income_2",
)
def credit_computation_2_virginia_taxable_income(context):
    form_ev = embedded("14. Virginia Taxable Income. See instructions")

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        vti_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0001",
            "Enter the Virginia taxable income from Line 17 of Form 763.\nMarried taxpayers, see above.",
        )
        married_ev = vti_ev
    elif is_form_760py:
        vti_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 4 Virginia Taxable Income\n\nEnter the Virginia taxable income from Line 16 of Form 760PY.\nMarried taxpayers, see Special Circumstances above.",
        )
        married_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Married Taxpayers\nUnless a joint return is filed in both Virginia and the other\nstate, you may need to adjust your taxable income to compute\nthe credit correctly.\n\n• If you filed separately in the other state, but jointly in\nVirginia, enter only the Virginia taxable income attributable\nto the filer whose income was taxed by the other state.",
        )
    else:
        vti_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 4 Virginia Taxable Income\nEnter the Virginia taxable income from Line 15 of Form 760.\nMarried taxpayers, see Special Circumstances above.",
        )
        married_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Married Taxpayers\n\nUnless a joint return is filed in both Virginia and the other\nstate, you may need to adjust your taxable income to compute\nthe credit correctly.\n\n• If you filed separately in the other state, but jointly in\nVirginia, enter only the Virginia taxable income attributable\nto the filer whose income was taxed by the other state.",
        )

    line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
    line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
    line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
    line_15 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_12", type="money")
    line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")

    comp_2_started = (
        (line_11 is not None and line_11 != "")
        or (line_12 is not None and line_12 != "")
        or line_13 is not None
        or line_15 is not None
        or (line_16 is not None and line_16 != "")
    )
    if not comp_2_started:
        return no_value(evidence=[form_ev, vti_ev])

    if is_form_763:
        base = form_763_vti
    elif is_form_760py:
        if line_12 == "2" and form_760py_spouse_vti is not None:
            base = form_760py_spouse_vti
        elif line_12 == "3" and form_760py_spouse_vti is not None:
            if form_760py_vti is not None:
                base = form_760py_vti + form_760py_spouse_vti
            else:
                base = form_760py_spouse_vti
        else:
            base = form_760py_vti
    else:
        form_760_vti_is_loss = semantic_value(
            context,
            "virginia_taxable_income_is_loss",
            type="boolean",
        )
        base = form_760_vti
        if form_760_vti_is_loss is True and base is not None:
            base = dollars(0) - base

    other_separate_or_single_filer = (
        line_11 in ("1", "3")
        or (line_11 in ("4", "5") and line_12 in ("1", "2"))
    )
    if other_separate_or_single_filer:
        va_filing_status = choice(
            context,
            "filing_status",
            label="Virginia filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Separately on This Combined Return",
                "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
            },
        )
        joint_va = va_filing_status in ("2", "married_filing_jointly")
        if joint_va:
            attributable = fact(
                context,
                "osc_attributable_virginia_taxable_income.credit_computation_2",
                type="money",
                label="Virginia taxable income attributable to the filer taxed by the other state (Form 760, Form 760PY, or Form 763; Credit Computation 2)",
                description=(
                    "Virginia taxable income from Form 760, Form 760PY, or Form 763 attributable "
                    "solely to the spouse whose income was taxed by the other state for Credit Computation 2."
                ),
            )
            if attributable is None:
                return no_value(evidence=[form_ev, vti_ev, married_ev])
            return value(attributable, evidence=[form_ev, vti_ev, married_ev])

    if base is None:
        return no_value(evidence=[form_ev, vti_ev])
    return value(base, evidence=[form_ev, vti_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_14",
    type="money",
    mode="user_entry",
)
def credit_computation_2_qualifying_taxable_income(context):
    form_ev = embedded(
        "13. Qualifying taxable income on which the other state’s tax is based............................................. 13"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Line 3 Qualifying Taxable Income\nEnter the total taxable income from the following categories\nthat apply to you, to the extent that the income was subject\nto tax by both Virginia and another state:",
    )
    income = fact(
        context,
        "qualifying_taxable_income.credit_computation_2",
        type="money",
        label="Qualifying taxable income taxed by other state (Credit Computation 2)",
        description=(
            "Qualifying taxable income (earned or business income, non-business capital gains, "
            "S corporation income taxed at corporate level, or eligible PTE tax income) on which "
            "the other state's tax is based for Credit Computation 2 (leave blank if not claiming a second credit)."
        ),
    )
    if income is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(income, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_15",
    type="text",
    mode="user_entry",
)
def credit_computation_2_person_claiming_credit(context):
    form_ev = embedded(
        "12. Enter the number listed below to identify the person claiming the credit.................................... 12\n"
        "1. You\n2. Spouse\n3. You and Spouse"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Line 2 Claiming Credit\nEnter the code to identify the person claiming the credit:\n\n"
        "1. You\n2. Spouse\n3. You and Spouse (Not for Composite or Corporation\nFiling Status)",
    )
    person = fact(
        context,
        "person_claiming_credit.credit_computation_2",
        type="text",
        label="Person claiming credit code (Credit Computation 2)",
        description=(
            "Code identifying the person claiming the credit for Credit Computation 2: "
            "1 = You, 2 = Spouse, 3 = You and Spouse (not for Composite or Corporation filing status; "
            "leave blank if not claiming a second credit)."
        ),
    )
    if person is None or person == "":
        return no_value(evidence=[form_ev, inst_ev])
    return value(person, evidence=[form_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_16",
    type="text",
    mode="user_entry",
)
def credit_computation_2_other_state_filing_status(context):
    form_ev = embedded(
        "11. Enter the number listed below to identify the filing status claimed on the other state’s tax return... 11\n"
        "1. Single 2. Married Filing Jointly 3. Married Filing Separately 4. Unified\n"
        "5. Other"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0005",
        "Line 1 Filing Status\n\n"
        "Enter the code for the filing status on the other state’s return.\n\n"
        "1. Single\n"
        "2. Married Filing Jointly\n"
        "3. Married Filing Separately\n"
        "4. Composite/Unified\n"
        "5. Other (including Corporation Income Tax paid by an S\n"
        "corporation and Eligible PTE Tax)",
    )
    status = fact(
        context,
        "other_state_filing_status.credit_computation_2",
        type="text",
        label="Filing status claimed on other state's return (Credit Computation 2)",
        description=(
            "Code identifying the filing status claimed on the other state's tax return for "
            "Credit Computation 2: 1 = Single, 2 = Married Filing Jointly, 3 = Married Filing "
            "Separately, 4 = Unified, 5 = Other (leave blank if not claiming a second credit)."
        ),
    )
    if status is None or status == "":
        return no_value(evidence=[form_ev, inst_ev])
    return value(status, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_17",
    type="money",
    mode="calculated",
    provides="credit_1",
)
def credit_computation_1_credit(context):
    form_ev_1 = embedded(
        "10. Credit. If filing Form 760 or Form 760PY, enter the lesser of Line 5 or Line 9. If filing"
    )
    form_ev_2 = embedded(
        "Form 763, enter the lesser of Line 7 or Line 9. Proceed to Line 11 to compute another credit,\n"
        "otherwise go to Line 21............................................................................................................... 10"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev_1, form_ev_2])

    line_9 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_18", type="money")
    line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")

    reverse_credit_states = (
        "AZ", "az", "Az", "aZ",
        "CA", "ca", "Ca", "cA",
        "DC", "dc", "Dc", "dC",
        "OR", "or", "Or", "oR",
    )

    if is_form_763:
        credit_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0007",
            "Line 10 Credit\nEnter the lesser of Line 7 or Line 9.",
        )
        line_7 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_21", type="money")
        if line_7 is None or line_9 is None:
            return no_value(evidence=[form_ev_1, form_ev_2, credit_ev])
        if line_6 is not None and line_6 != "" and line_6 not in reverse_credit_states:
            return value(dollars(0), evidence=[form_ev_1, form_ev_2, credit_ev])
        return value(max(dollars(0), min(line_7, line_9)), evidence=[form_ev_1, form_ev_2, credit_ev])

    if is_form_760py:
        credit_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 10 Credit\nEnter the lesser of Line 5 or Line 9.",
        )
        az_ca_or_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0002",
            "Arizona, California, or Oregon: If you have income from\n"
            "one of these states, do not claim the credit for tax paid on\n"
            "such income on your Virginia income tax return.",
        )
        dc_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0002",
            "District of Columbia: If you have income from the District of\n"
            "Columbia, do not claim the credit for tax paid on the income\n"
            "on your Virginia income tax return.",
        )
    else:
        credit_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 10 Credit\nEnter the lesser of Line 5 or Line 9.",
        )
        az_ca_or_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0002",
            "Arizona, California, or Oregon If you have income from\n"
            "one of these states, do not claim the credit for tax paid on\n"
            "the income on your Virginia income tax return.",
        )
        dc_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0002",
            "District of Columbia If you have income from the District of\n"
            "Columbia, do not claim the credit for tax paid on the income\n"
            "on your Virginia income tax return.",
        )

    line_5 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_23", type="money")
    if line_5 is None or line_9 is None:
        return no_value(evidence=[form_ev_1, form_ev_2, credit_ev])

    line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
    if line_6 in reverse_credit_states and line_1 not in ("4", "5"):
        return value(dollars(0), evidence=[form_ev_1, form_ev_2, az_ca_or_ev, dc_ev])

    return value(max(dollars(0), min(line_5, line_9)), evidence=[form_ev_1, form_ev_2, credit_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_18",
    type="money",
    mode="calculated",
    provides="tentative_credit_1",
)
def credit_computation_1_tentative_credit(context):
    form_ev = embedded(
        "9.\n"
        "If filing Form 760 or Form 760PY, multiply Line 7 by Line 8. If filing Form 763, multiply\n"
        "Line 5 by Line 8........................................................................................................................... 9"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        ratio_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0006",
            "Line 9 Virginia Ratio\nMultiply Line 5 by Line 8.",
        )
        pct_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 4 by Line 3. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = pct_ev
        joint_ev = pct_ev
    elif is_form_760py:
        ratio_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 9 Virginia Ratio\nMultiply Line 7 by Line 8.",
        )
        pct_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 8 Income Percentage\n\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Border State Computation - Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the\n"
            "Income Percentage field.",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )
    else:
        ratio_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 9 Virginia Ratio\nMultiply Line 7 by Line 8.",
        )
        pct_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Border State Computation Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )

    line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
    line_4 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_24", type="money")
    if is_form_763:
        base_tax = field(context, "va.source_documents.2025_schedule_osc.page_1.field_23", type="money")
        numerator = line_4
        denominator = line_3
    else:
        base_tax = field(context, "va.source_documents.2025_schedule_osc.page_1.field_21", type="money")
        numerator = line_3
        denominator = line_4

    if line_3 is None or line_4 is None or base_tax is None or denominator <= dollars(0):
        return no_value(evidence=[form_ev, ratio_ev, pct_ev])

    if not is_form_763 and line_3 > dollars(0) and line_4 >= line_3:
        line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
        border_states = (
            "KY", "ky", "Ky", "kY",
            "MD", "md", "Md", "mD",
            "NC", "nc", "Nc", "nC",
            "WV", "wv", "Wv", "wV",
        )
        if line_6 in border_states:
            line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
            line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
            has_comp_2 = (
                (line_16 is not None and line_16 != "")
                or (line_13 is not None and line_13 > dollars(0))
            )
            single_state_ok = True
            if has_comp_2:
                line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
                line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
                line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
                line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
                opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
                both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
                if opposite_spouses and both_filed_separately:
                    va_filing_status = choice(
                        context,
                        "filing_status",
                        label="Virginia filing status",
                        description="Filing status claimed on your Virginia income tax return.",
                        options={
                            "single": "Single",
                            "married_filing_jointly": "Married Filing Jointly",
                            "married_filing_separately": "Married Filing Separately",
                            "married_filing_combined": "Married Filing Separately on This Combined Return",
                            "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
                        },
                    )
                    if is_form_760py:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_filing_combined",
                            "married_spouse_no_income",
                        )
                    else:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_spouse_no_income",
                        )
                else:
                    single_state_ok = False

            if single_state_ok:
                claiming_border_1 = field(
                    context,
                    "va.source_documents.2025_schedule_osc.page_1.field_3",
                    type="boolean",
                )
                if claiming_border_1 is True:
                    return value(
                        round_dollars(base_tax),
                        evidence=[form_ev, ratio_ev, border_ev, joint_ev],
                    )

    if numerator <= dollars(0):
        return value(dollars(0), evidence=[form_ev, ratio_ev, pct_ev])

    ratio = numerator / denominator
    pct_ratio = round_rate(ratio, 3)
    if pct_ratio > 1:
        pct_ratio = 1
    elif pct_ratio < 0.001:
        pct_ratio = 0.001

    return value(round_dollars(base_tax * pct_ratio), evidence=[form_ev, ratio_ev, pct_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_19",
    type="text",
    mode="calculated",
    provides="income_percentage_decimal_1",
)
def credit_computation_1_income_percentage_decimal(context):
    form_ev = embedded(
        "8.\n"
        "Income percentage. If filing Form 760 or Form 760PY, divide Line 3 by Line 4. If filing\n"
        "Form 763, divide Line 4 by Line 3. Compute to one decimal place, not to exceed 100%. For\n"
        "example, 0.3163 becomes 31.6%. If claiming a border state, see instructions .......................... 8"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        pct_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 4 by Line 3. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = pct_ev
        joint_ev = pct_ev
    elif is_form_760py:
        pct_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 8 Income Percentage\n\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Border State Computation - Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the\n"
            "Income Percentage field.",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )
    else:
        pct_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Border State Computation Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )

    line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
    line_4 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_24", type="money")
    if is_form_763:
        numerator = line_4
        denominator = line_3
    else:
        numerator = line_3
        denominator = line_4

    if line_3 is None or line_4 is None or denominator <= dollars(0):
        return no_value(evidence=[form_ev, pct_ev])

    if not is_form_763 and line_3 > dollars(0) and line_4 >= line_3:
        line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
        border_states = (
            "KY", "ky", "Ky", "kY",
            "MD", "md", "Md", "mD",
            "NC", "nc", "Nc", "nC",
            "WV", "wv", "Wv", "wV",
        )
        if line_6 in border_states:
            line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
            line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
            has_comp_2 = (
                (line_16 is not None and line_16 != "")
                or (line_13 is not None and line_13 > dollars(0))
            )
            single_state_ok = True
            if has_comp_2:
                line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
                line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
                line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
                line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
                opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
                both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
                if opposite_spouses and both_filed_separately:
                    va_filing_status = choice(
                        context,
                        "filing_status",
                        label="Virginia filing status",
                        description="Filing status claimed on your Virginia income tax return.",
                        options={
                            "single": "Single",
                            "married_filing_jointly": "Married Filing Jointly",
                            "married_filing_separately": "Married Filing Separately",
                            "married_filing_combined": "Married Filing Separately on This Combined Return",
                            "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
                        },
                    )
                    if is_form_760py:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_filing_combined",
                            "married_spouse_no_income",
                        )
                    else:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_spouse_no_income",
                        )
                else:
                    single_state_ok = False

            if single_state_ok:
                claiming_border_1 = field(
                    context,
                    "va.source_documents.2025_schedule_osc.page_1.field_3",
                    type="boolean",
                )
                if claiming_border_1 is True:
                    return value(
                        text("0"),
                        evidence=[form_ev, border_ev, joint_ev],
                    )

    if numerator <= dollars(0):
        return value(text("0"), evidence=[form_ev, pct_ev])

    ratio = numerator / denominator
    pct_ratio = round_rate(ratio, 3)
    if pct_ratio > 1:
        pct_ratio = 1
    elif pct_ratio < 0.001:
        pct_ratio = 0.001

    total_tenths = whole_number(round_rate(pct_ratio * 1000, 0))
    if total_tenths < 1:
        total_tenths = whole_number(1)
    decimal_digit = digit(total_tenths, 4, 4)
    return value(text(decimal_digit), evidence=[form_ev, pct_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_20",
    type="text",
    mode="calculated",
    provides="income_percentage_whole_1",
)
def credit_computation_1_income_percentage_whole(context):
    form_ev = embedded(
        "8.\n"
        "Income percentage. If filing Form 760 or Form 760PY, divide Line 3 by Line 4. If filing\n"
        "Form 763, divide Line 4 by Line 3. Compute to one decimal place, not to exceed 100%. For\n"
        "example, 0.3163 becomes 31.6%. If claiming a border state, see instructions .......................... 8"
    )

    form_763_vti = semantic_value(context, "nonresident_taxable_income", type="money")
    form_763_tax = semantic_value(context, "nonresident_income_tax", type="money")
    form_760py_vti = semantic_value(context, "part_year_virginia_taxable_income", type="money")
    form_760py_spouse_vti = semantic_value(context, "spouse_virginia_taxable_income", type="money")
    form_760py_tax = semantic_value(context, "total_tax", type="money")
    form_760_vti = semantic_value(context, "virginia_taxable_income", type="money")
    form_760_tax = semantic_value(context, "net_amount_of_tax", type="money")

    is_form_763 = (form_763_vti is not None and form_763_vti > dollars(0)) or (form_763_tax is not None and form_763_tax > dollars(0)) or ((form_763_vti is not None or form_763_tax is not None) and form_760_vti is None and form_760_tax is None)
    is_form_760py = (not is_form_763) and (
        form_760py_vti is not None
        or form_760py_spouse_vti is not None
        or form_760py_tax is not None
    )
    is_form_760 = (not is_form_763) and (not is_form_760py) and (
        form_760_vti is not None or form_760_tax is not None
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        pct_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 4 by Line 3. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = pct_ev
        joint_ev = pct_ev
    elif is_form_760py:
        pct_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 8 Income Percentage\n\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Border State Computation - Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the\n"
            "Income Percentage field.",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )
    else:
        pct_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 8 Income Percentage\nDivide Line 3 by Line 4. Compute the percentage to one\n"
            "decimal place. If the result is greater than 100%, enter 100%.\n"
            "If the result is less than 0.1%, enter 0.1%.",
        )
        border_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Border State Computation Kentucky, Maryland, North\n"
            "Carolina, or West Virginia\n\n"
            "If you are required to file a return with Virginia and only one\n"
            "other state and that state is listed above, you may qualify for\n"
            "a special computation if:\n\n"
            "• The income from that state consists solely of wages,\n"
            "salaries, or business income from federal Schedule C\n"
            "that is taxed by the state; and\n"
            "• Your Virginia Taxable Income is at least equal to the\n"
            "Qualifying Taxable Income on the border state’s return;\n"
            "then\n"
            "• Mark the border state oval and enter “100.0” in the",
        )
        joint_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "If filing a joint return and each spouse filed a return separately\n"
            "in only one other state and that state is listed above, then\n"
            "each spouse may use the border state computation to\n"
            "compute the credit.",
        )

    line_3 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money")
    line_4 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_24", type="money")
    if is_form_763:
        numerator = line_4
        denominator = line_3
    else:
        numerator = line_3
        denominator = line_4

    if line_3 is None or line_4 is None or denominator <= dollars(0):
        return no_value(evidence=[form_ev, pct_ev])

    if not is_form_763 and line_3 > dollars(0) and line_4 >= line_3:
        line_6 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text")
        border_states = (
            "KY", "ky", "Ky", "kY",
            "MD", "md", "Md", "mD",
            "NC", "nc", "Nc", "nC",
            "WV", "wv", "Wv", "wV",
        )
        if line_6 in border_states:
            line_16 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_11", type="text")
            line_13 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_14", type="money")
            has_comp_2 = (
                (line_16 is not None and line_16 != "")
                or (line_13 is not None and line_13 > dollars(0))
            )
            single_state_ok = True
            if has_comp_2:
                line_1 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice")
                line_2 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text")
                line_11 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_16", type="text")
                line_12 = field(context, "va.source_documents.2025_schedule_osc.page_1.field_15", type="text")
                opposite_spouses = (line_2 == "1" and line_12 == "2") or (line_2 == "2" and line_12 == "1")
                both_filed_separately = line_1 in ("1", "3") and line_11 in ("1", "3")
                if opposite_spouses and both_filed_separately:
                    va_filing_status = choice(
                        context,
                        "filing_status",
                        label="Virginia filing status",
                        description="Filing status claimed on your Virginia income tax return.",
                        options={
                            "single": "Single",
                            "married_filing_jointly": "Married Filing Jointly",
                            "married_filing_separately": "Married Filing Separately",
                            "married_filing_combined": "Married Filing Separately on This Combined Return",
                            "married_spouse_no_income": "Married, Filing a Joint Return (Spouse Has No Income)",
                        },
                    )
                    if is_form_760py:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_filing_combined",
                            "married_spouse_no_income",
                        )
                    else:
                        single_state_ok = va_filing_status in (
                            "married_filing_jointly",
                            "married_spouse_no_income",
                        )
                else:
                    single_state_ok = False

            if single_state_ok:
                claiming_border_1 = field(
                    context,
                    "va.source_documents.2025_schedule_osc.page_1.field_3",
                    type="boolean",
                )
                if claiming_border_1 is True:
                    return value(
                        text("100"),
                        evidence=[form_ev, border_ev, joint_ev],
                    )

    if numerator <= dollars(0):
        return value(text("0"), evidence=[form_ev, pct_ev])

    ratio = numerator / denominator
    pct_ratio = round_rate(ratio, 3)
    if pct_ratio > 1:
        pct_ratio = 1
    elif pct_ratio < 0.001:
        pct_ratio = 0.001

    total_tenths = whole_number(round_rate(pct_ratio * 1000, 0))
    if total_tenths < 1:
        total_tenths = whole_number(1)
    d1 = digit(total_tenths, 1, 4)
    d2 = digit(total_tenths, 2, 4)
    d3 = digit(total_tenths, 3, 4)
    if d1 != "0":
        whole_part = d1 + d2 + d3
    elif d2 != "0":
        whole_part = d2 + d3
    else:
        whole_part = d3
    return value(text(whole_part), evidence=[form_ev, pct_ev])

@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_21",
    type="money",
    mode="calculated",
    provides="osc_virginia_income_tax_1",
)
def schedule_osc_line_7_virginia_income_tax_1(context):
    form_ev = embedded("7.\nVirginia Income Tax. See instructions")

    nonresident_income_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    py_spouse_taxable_income = semantic_value(
        context, "spouse_virginia_taxable_income", type="money"
    )
    form_760_net_tax = semantic_value(context, "net_amount_of_tax", type="money")
    form_760_taxable_income = semantic_value(
        context, "virginia_taxable_income", type="money"
    )

    is_form_763 = (
        (nonresident_taxable_income is not None and nonresident_taxable_income > dollars(0))
        or (nonresident_income_tax is not None and nonresident_income_tax > dollars(0))
        or ((nonresident_taxable_income is not None or nonresident_income_tax is not None) and form_760_taxable_income is None and form_760_net_tax is None)
    )
    is_form_760py = not is_form_763 and (
        (py_taxable_income is not None and py_taxable_income > dollars(0))
        or (py_spouse_taxable_income is not None and py_spouse_taxable_income > dollars(0))
        or (py_total_tax is not None and py_total_tax > dollars(0))
    )
    is_form_760 = (
        not is_form_763
        and not is_form_760py
        and (form_760_taxable_income is not None or form_760_net_tax is not None)
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        tax_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0004",
            "Line 7 Virginia Income Tax\n"
            "Enter your Virginia income tax from Line 18 of Form 763.\n"
            "Married taxpayers, include only tax on the income from Line 4.",
        )
        return_line_18_tax = nonresident_income_tax
    elif is_form_760py:
        tax_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 7 Virginia Income Tax\n"
            "Enter your Virginia income tax from Line 18 of Form 760PY.\n"
            "Married taxpayers, include only tax on the income from Line 4.",
        )
        return_line_18_tax = py_total_tax
    else:
        tax_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 7 Virginia Income Tax\n"
            "Enter your Virginia income tax from Line 18 of Form 760.\n"
            "Married taxpayers, include only tax on the income from Line 4.",
        )
        return_line_18_tax = form_760_net_tax

    line_4 = field(
        context, "va.source_documents.2025_schedule_osc.page_1.field_24", type="money"
    )
    if line_4 is None:
        return no_value(evidence=[form_ev, tax_ev])

    if line_4 <= dollars(0):
        return value(dollars(0), evidence=[form_ev, tax_ev])

    if is_form_763:
        if (
            nonresident_taxable_income is not None
            and line_4 == nonresident_taxable_income
            and nonresident_income_tax is not None
        ):
            return value(nonresident_income_tax, evidence=[form_ev, tax_ev])
    elif is_form_760py:
        py_income_tax = semantic_value(context, "income_tax", type="money")
        py_spouse_income_tax = semantic_value(
            context, "spouse_income_tax", type="money"
        )
        if (
            py_taxable_income is not None
            and py_spouse_taxable_income is not None
            and line_4 == py_taxable_income + py_spouse_taxable_income
            and py_total_tax is not None
        ):
            return value(py_total_tax, evidence=[form_ev, tax_ev])
        if (
            py_taxable_income is not None
            and line_4 == py_taxable_income
            and py_income_tax is not None
        ):
            return value(py_income_tax, evidence=[form_ev, tax_ev])
        if (
            py_spouse_taxable_income is not None
            and line_4 == py_spouse_taxable_income
            and py_spouse_income_tax is not None
        ):
            return value(py_spouse_income_tax, evidence=[form_ev, tax_ev])
        if (
            py_spouse_taxable_income is None
            and py_taxable_income is not None
            and line_4 == py_taxable_income
            and py_total_tax is not None
        ):
            return value(py_total_tax, evidence=[form_ev, tax_ev])
        if (
            py_taxable_income is None
            and py_spouse_taxable_income is not None
            and line_4 == py_spouse_taxable_income
            and py_total_tax is not None
        ):
            return value(py_total_tax, evidence=[form_ev, tax_ev])
    else:
        if (
            form_760_taxable_income is not None
            and line_4 == form_760_taxable_income
            and form_760_net_tax is not None
        ):
            return value(form_760_net_tax, evidence=[form_ev, tax_ev])

    if return_line_18_tax is not None and return_line_18_tax <= dollars(0):
        return value(dollars(0), evidence=[form_ev, tax_ev])

    if line_4 <= dollars(3000):
        computed_tax = round_dollars(line_4 * 0.02)
    elif line_4 <= dollars(5000):
        computed_tax = round_dollars(dollars(60) + (line_4 - dollars(3000)) * 0.03)
    elif line_4 <= dollars(17000):
        computed_tax = round_dollars(dollars(120) + (line_4 - dollars(5000)) * 0.05)
    else:
        computed_tax = round_dollars(dollars(720) + (line_4 - dollars(17000)) * 0.0575)

    if return_line_18_tax is not None:
        computed_tax = min(computed_tax, return_line_18_tax)

    return value(computed_tax, evidence=[form_ev, tax_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_22",
    type="text",
    mode="user_entry",
)
def schedule_osc_line_6_other_state_1(context):
    state_code = fact(
        context,
        "other_state_code.credit_computation_1",
        type="text",
        label="Other state postal abbreviation (Credit Computation 1)",
        description=(
            "Two-character postal abbreviation for the other state for "
            "Credit Computation 1."
        ),
    )
    return value(
        state_code,
        evidence=[
            embedded(
                "6.\n"
                "Identify the state and ENCLOSE a copy of the other state’s return............................................ 6"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0005",
                "Line 6 Identify the State\n"
                "Enter the 2-character postal abbreviation for the state.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_23",
    type="money",
    mode="user_entry",
)
def schedule_osc_line_5_qualifying_tax_liability_1(context):
    tax_liability = fact(
        context,
        "qualifying_tax_liability.credit_computation_1",
        type="money",
        label="Qualifying tax liability owed to the other state (Credit Computation 1)",
        description=(
            "Net tax liability after nonrefundable credits reported on the other "
            "state's return for Credit Computation 1 (for married taxpayers, "
            "include only the tax on the income from Line 3)."
        ),
    )
    return value(
        tax_liability,
        evidence=[
            embedded(
                "5.\n"
                "Qualifying tax liability owed to the other state. See instructions.................................................. 5"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0005",
                "Line 5 Qualifying Tax Liability\n"
                "Enter the net tax liability after nonrefundable credits reported\n"
                "on the other state’s return. Married taxpayers, include only\n"
                "the tax on the income from Line 3.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_24",
    type="money",
    mode="calculated",
    provides="osc_virginia_taxable_income_1",
)
def schedule_osc_line_4_virginia_taxable_income_1(context):
    form_ev = embedded("4.\nVirginia Taxable Income. See instructions")

    line_1 = field(
        context, "va.source_documents.2025_schedule_osc.page_1.field_4", type="choice"
    )
    line_2 = field(
        context, "va.source_documents.2025_schedule_osc.page_1.field_26", type="text"
    )
    line_3 = field(
        context, "va.source_documents.2025_schedule_osc.page_1.field_25", type="money"
    )
    line_5 = field(
        context, "va.source_documents.2025_schedule_osc.page_1.field_23", type="money"
    )
    line_6 = field(
        context, "va.source_documents.2025_schedule_osc.page_1.field_22", type="text"
    )

    if (
        line_1 is None
        and line_2 is None
        and line_3 is None
        and line_5 is None
        and (line_6 is None or line_6 == "")
    ):
        return no_value(evidence=[form_ev])

    nonresident_income_tax = semantic_value(
        context, "nonresident_income_tax", type="money"
    )
    nonresident_taxable_income = semantic_value(
        context, "nonresident_taxable_income", type="money"
    )
    py_total_tax = semantic_value(context, "total_tax", type="money")
    py_taxable_income = semantic_value(
        context, "part_year_virginia_taxable_income", type="money"
    )
    py_spouse_taxable_income = semantic_value(
        context, "spouse_virginia_taxable_income", type="money"
    )
    form_760_net_tax = semantic_value(context, "net_amount_of_tax", type="money")
    form_760_taxable_income = semantic_value(
        context, "virginia_taxable_income", type="money"
    )

    is_form_763 = (
        (nonresident_taxable_income is not None and nonresident_taxable_income > dollars(0))
        or (nonresident_income_tax is not None and nonresident_income_tax > dollars(0))
        or ((nonresident_taxable_income is not None or nonresident_income_tax is not None) and form_760_taxable_income is None and form_760_net_tax is None)
    )
    is_form_760py = not is_form_763 and (
        (py_taxable_income is not None and py_taxable_income > dollars(0))
        or (py_spouse_taxable_income is not None and py_spouse_taxable_income > dollars(0))
        or (py_total_tax is not None and py_total_tax > dollars(0))
    )
    is_form_760 = (
        not is_form_763
        and not is_form_760py
        and (form_760_taxable_income is not None or form_760_net_tax is not None)
    )

    if not (is_form_763 or is_form_760py or is_form_760):
        return no_value(evidence=[form_ev])

    if is_form_763:
        line_4_ev = instruction(
            "va.source_documents.2025_form_763_instructions.section_0001",
            "Enter the Virginia taxable income from Line 17 of Form 763.\n"
            "Married taxpayers, see above.",
        )
        married_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Married Taxpayers\n\n"
            "Unless a joint return is filed in both Virginia and the other\n"
            "state, you may need to adjust your taxable income to compute\n"
            "the credit correctly.\n\n"
            "• If you filed separately in the other state, but jointly in\n"
            "Virginia, enter only the Virginia taxable income attributable\n"
            "to the filer whose income was taxed by the other state.\n"
            "• If you filed jointly in the other state, but separately in\n"
            "Virginia, enter only the taxable income attributable to\n"
            "that filer from the other state’s return.\n"
            "• If both spouses are included in the same composite\n"
            "return or entitled to a credit for corporation income tax\n"
            "paid by an S corporation in which both spouses are\n"
            "shareholders, each spouse must compute income and\n"
            "credits separately.",
        )
        base = nonresident_taxable_income
    elif is_form_760py:
        line_4_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0005",
            "Line 4 Virginia Taxable Income\n\n"
            "Enter the Virginia taxable income from Line 16 of Form 760PY.\n"
            "Married taxpayers, see Special Circumstances above.",
        )
        married_ev = instruction(
            "va.source_documents.2025_form_760py_instructions.section_0003",
            "Married Taxpayers\n"
            "Unless a joint return is filed in both Virginia and the other\n"
            "state, you may need to adjust your taxable income to compute\n"
            "the credit correctly.\n\n"
            "• If you filed separately in the other state, but jointly in\n"
            "Virginia, enter only the Virginia taxable income attributable\n"
            "to the filer whose income was taxed by the other state.\n"
            "• If you filed jointly in the other state, but separately in\n"
            "Virginia, enter only the taxable income attributable to\n"
            "that filer from the other state’s return.\n"
            "• If both spouses are included in the same composite\n"
            "return or entitled to a credit for corporation income tax\n"
            "paid by an S Corporation in which both spouses are\n"
            "shareholders, each spouse must compute income and\n"
            "credits separately.",
        )
        if line_2 == "2" and py_spouse_taxable_income is not None:
            base = py_spouse_taxable_income
        elif line_2 == "3" and py_spouse_taxable_income is not None:
            if py_taxable_income is not None:
                base = py_taxable_income + py_spouse_taxable_income
            else:
                base = py_spouse_taxable_income
        else:
            base = py_taxable_income
    else:
        line_4_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0005",
            "Line 4 Virginia Taxable Income\n"
            "Enter the Virginia taxable income from Line 15 of Form 760.\n"
            "Married taxpayers, see Special Circumstances above.",
        )
        married_ev = instruction(
            "va.source_documents.2025_form_760_instructions.section_0003",
            "Married Taxpayers\n\n"
            "Unless a joint return is filed in both Virginia and the other\n"
            "state, you may need to adjust your taxable income to compute\n"
            "the credit correctly.\n\n"
            "• If you filed separately in the other state, but jointly in\n"
            "Virginia, enter only the Virginia taxable income attributable\n"
            "to the filer whose income was taxed by the other state.\n"
            "• If you filed jointly in the other state, but separately in\n"
            "Virginia, enter only the taxable income attributable to\n"
            "that filer from the other state’s return.\n"
            "• If both spouses are included in the same composite\n"
            "return or entitled to a credit for corporation income tax\n"
            "paid by an S corporation in which both spouses are\n"
            "shareholders, each spouse must compute income and\n"
            "credits separately.",
        )
        form_760_taxable_income_is_loss = semantic_value(
            context, "virginia_taxable_income_is_loss", type="boolean"
        )
        base = form_760_taxable_income
        if form_760_taxable_income_is_loss is True and base is not None:
            base = dollars(0) - base

    other_single_or_separate = line_1 in ("1", "3") or (
        line_1 in ("4", "5") and line_2 in ("1", "2")
    )
    if other_single_or_separate:
        va_filing_status = choice(
            context,
            "filing_status",
            label="Virginia filing status",
            description="Filing status claimed on your Virginia income tax return.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married Filing Jointly",
                "married_filing_separately": "Married Filing Separately",
                "married_filing_combined": "Married Filing Combined",
                "married_spouse_no_income": "Married, Spouse Has No Income",
            },
        )
        joint_va = va_filing_status in ("2", "married_filing_jointly")
        if joint_va:
            attributable = fact(
                context,
                "osc_attributable_virginia_taxable_income.credit_computation_1",
                type="money",
                label=(
                    "Virginia taxable income attributable to the filer taxed by "
                    "the other state (Credit Computation 1, from Virginia Form "
                    "760, Form 760PY, or Form 763)"
                ),
                description=(
                    "Portion of your joint Virginia taxable income (from Virginia "
                    "Form 760, Form 760PY, or Form 763) attributable to the filer "
                    "whose income was taxed by the other state for Credit "
                    "Computation 1."
                ),
            )
            if attributable is None:
                return no_value(evidence=[form_ev, line_4_ev, married_ev])
            return value(attributable, evidence=[form_ev, line_4_ev, married_ev])

    if base is None:
        return no_value(evidence=[form_ev, line_4_ev])
    return value(base, evidence=[form_ev, line_4_ev])


@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_25",
    type="money",
    mode="user_entry",
)
def schedule_osc_line_3_qualifying_taxable_income_1(context):
    taxable_income = fact(
        context,
        "qualifying_taxable_income.credit_computation_1",
        type="money",
        label="Qualifying taxable income taxed by the other state (Credit Computation 1)",
        description=(
            "Qualifying taxable income on which the other state's tax is based "
            "for Credit Computation 1 (earned or business income, non-business "
            "capital gains, S corporation income taxed at corporate level, or "
            "eligible PTE tax income subject to tax by both Virginia and the "
            "other state)."
        ),
    )
    return value(
        taxable_income,
        evidence=[
            embedded(
                "3.\n"
                "Qualifying taxable income on which the other state’s tax is based............................................. 3"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0005",
                "Line 3 Qualifying Taxable Income\n"
                "Enter the total taxable income from the following categories\n"
                "that apply to you, to the extent that the income was subject\n"
                "to tax by both Virginia and another state:",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_osc.page_1.field_26",
    type="text",
    mode="user_entry",
)
def schedule_osc_line_2_person_claiming_credit_1(context):
    form_ev = embedded(
        "2.\n"
        "Enter the number listed below to identify the person claiming the credit.................................... 2\n\n"
        "1. You\n"
        "2. Spouse\n"
        "3. You and Spouse"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0005",
        "Line 2 Claiming Credit\n"
        "Enter the code to identify the person claiming the credit:\n\n"
        "1. You\n"
        "2. Spouse\n"
        "3. You and Spouse (Not for Composite or Corporation\n"
        "Filing Status)",
    )
    person = fact(
        context,
        "person_claiming_credit.credit_computation_1",
        type="text",
        label="Person claiming credit code (Credit Computation 1)",
        description=(
            "Code identifying the person claiming the credit for Credit Computation 1: "
            "1 = You, 2 = Spouse, 3 = You and Spouse (not for Composite or Corporation filing status)."
        ),
    )
    if person is None or person == "":
        return no_value(evidence=[form_ev, inst_ev])
    return value(person, evidence=[form_ev, inst_ev])
