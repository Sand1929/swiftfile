@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_1",
    type="text",
    mode="calculated",
    provides="schedule_vacs_taxpayer_name",
)
def schedule_vacs_taxpayer_name(context):
    source = embedded("Name(s) as shown on Virginia return")
    py_overpayment = semantic_value(context, "overpayment_amount", type="money")
    py_total_tax = semantic_value(context, "total_tax", type="money")
    is_form_760py = py_overpayment is not None or py_total_tax is not None

    nr_overpayment = semantic_value(context, "form_763_overpayment_amount", type="money")
    nr_income_tax = semantic_value(context, "nonresident_income_tax", type="money")
    is_form_763 = nr_overpayment is not None or nr_income_tax is not None

    primary_name = ""
    spouse_name = ""

    if is_form_760py:
        primary_first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
        primary_mi = fact(context, "taxpayer_middle_initial", type="text", label="Your middle initial")
        primary_last = fact(context, "taxpayer_last_name", type="text", label="Your last name")
        primary_suffix = fact(context, "primary_taxpayer_suffix", type="text", label="Your name suffix")
        for part in (primary_first, primary_mi, primary_last, primary_suffix):
            if part is not None and part != "":
                if primary_name != "":
                    primary_name = primary_name + " " + part
                else:
                    primary_name = "" + part

        py_ex_a = semantic_value(context, "form760py_exemptions_a_personal", type="whole_number", blank="zero")
        py_ex_b = semantic_value(context, "form760py_exemptions_b_personal", type="whole_number", blank="zero")
        if py_ex_a > whole_number(1) or py_ex_b > whole_number(0):
            spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
            spouse_mi = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
            spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
            spouse_suffix = fact(context, "spouse_suffix", type="text", label="Spouse's name suffix")
            for part in (spouse_first, spouse_mi, spouse_last, spouse_suffix):
                if part is not None and part != "":
                    if spouse_name != "":
                        spouse_name = spouse_name + " " + part
                    else:
                        spouse_name = "" + part
    elif is_form_763:
        primary_first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
        primary_mi = fact(context, "taxpayer_middle_initial", type="text", label="Your middle initial")
        primary_last = fact(context, "taxpayer_last_name", type="text", label="Your last name")
        primary_suffix = fact(context, "taxpayer_name_suffix", type="text", label="Your name suffix")
        for part in (primary_first, primary_mi, primary_last, primary_suffix):
            if part is not None and part != "":
                if primary_name != "":
                    primary_name = primary_name + " " + part
                else:
                    primary_name = "" + part

        fs_763 = choice(
            context,
            "filing_status",
            label="Virginia filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married, filing joint return",
                "married_filing_separately": "Married, filing separate return",
                "married_spouse_no_income": "Married, spouse has no income from any source",
            },
        )
        nr_spouse_ex = semantic_value(context, "personal_exemptions_spouse_count", type="whole_number", blank="zero")
        if nr_spouse_ex > whole_number(0) and fs_763 in ("married_filing_jointly", "2"):
            spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
            spouse_mi = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
            spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
            spouse_suffix = fact(context, "spouse_name_suffix", type="text", label="Spouse's name suffix")
            for part in (spouse_first, spouse_mi, spouse_last, spouse_suffix):
                if part is not None and part != "":
                    if spouse_name != "":
                        spouse_name = spouse_name + " " + part
                    else:
                        spouse_name = "" + part
    else:
        primary_first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
        primary_mi = fact(context, "taxpayer_middle_initial", type="text", label="Your middle initial")
        primary_last = fact(context, "taxpayer_last_name", type="text", label="Your last name")
        for part in (primary_first, primary_mi, primary_last):
            if part is not None and part != "":
                if primary_name != "":
                    primary_name = primary_name + " " + part
                else:
                    primary_name = "" + part

        res_spouse_ex = semantic_value(context, "exemptions_section_a_spouse", type="whole_number", blank="zero")
        if res_spouse_ex > whole_number(0):
            spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
            spouse_mi = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
            spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
            for part in (spouse_first, spouse_mi, spouse_last):
                if part is not None and part != "":
                    if spouse_name != "":
                        spouse_name = spouse_name + " " + part
                    else:
                        spouse_name = "" + part

    if primary_name != "" and spouse_name != "":
        full_name = primary_name + " and " + spouse_name
    elif primary_name != "":
        full_name = primary_name
    elif spouse_name != "":
        full_name = spouse_name
    else:
        return no_value(evidence=[source])

    return value(full_name, evidence=[source])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_2",
    type="text",
    mode="user_entry",
)
def schedule_vacs_taxpayer_ssn(context):
    source = embedded("Social Security Number")
    py_overpayment = semantic_value(context, "overpayment_amount", type="money")
    py_total_tax = semantic_value(context, "total_tax", type="money")
    if py_overpayment is not None or py_total_tax is not None:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security Number")
    else:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security Number")
    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_3",
    type="text",
    mode="calculated",
    provides="savings_program_contribution.program_type_code.contribution_1",
)
def contribution_1_program_type(context):
    form_label = embedded("Program Type")
    codes_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Program Type Codes:\n1 = Invest529\n\n2 = Prepaid529\n\n3 = CollegeWealth\n\n4 = CollegeAmerica or\nABLEAmerica\n\n5 = ABLEnow",
    )
    program_type = choice(
        context,
        "savings_program_contribution.program_type.contribution_1",
        label="Savings program type (Contribution 1)",
        description="Commonwealth Savers (formerly Virginia529) savings program for supplemental account 1.",
        options={
            "invest529": "1 = Invest529",
            "prepaid529": "2 = Prepaid529",
            "collegewealth": "3 = CollegeWealth",
            "collegeamerica": "4 = CollegeAmerica",
            "ableamerica": "4 = ABLEAmerica",
            "ablenow": "5 = ABLEnow",
        },
    )
    if program_type is None:
        return no_value(evidence=[form_label, codes_note])
    code = lookup(
        context,
        "va.schedulevacs.program_type_codes",
        keys=[program_type],
        type="text",
        column="program_type_code",
    )
    if code is None:
        return no_value(evidence=[form_label, codes_note])
    return value(code, evidence=[form_label, codes_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_4",
    type="text",
    mode="user_entry",
)
def contribution_1_beneficiary_last_name(context):
    form_label = embedded("Beneficiary’s Last Name")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    last_name = fact(
        context,
        "savings_program_contribution.beneficiary_last_name.contribution_1",
        type="text",
        label="Beneficiary's last name (Contribution 1)",
        description="Last name of the beneficiary for supplemental Commonwealth Savers account 1.",
    )
    if last_name is None or last_name == "":
        return no_value(evidence=[form_label, general_note])
    return value(last_name, evidence=[form_label, general_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_5",
    type="text",
    mode="user_entry",
)
def contribution_1_account_number(context):
    form_label = embedded(
        "Account Number\n(For CollegeAmerica or ABLEAmerica, contact your financial advisor)"
    )
    account_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For contributions to Invest529®, Prepaid529SM and CollegeWealth accounts, use your program account number.\nFor contributions to ABLEnow, use the ABLEnow account number. Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    account_number = fact(
        context,
        "savings_program_contribution.account_number.contribution_1",
        type="text",
        label="Account number (Contribution 1)",
        description="Program account number for Invest529, Prepaid529, CollegeWealth, or ABLEnow; for CollegeAmerica or ABLEAmerica, contact your financial advisor.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_label, account_note])
    return value(account_number, evidence=[form_label, account_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_6",
    type="text",
    mode="user_entry",
)
def contribution_1_routing_number(context):
    form_label = embedded(
        "Routing Number\n(Required for CollegeAmerica or ABLEAmerica Only)"
    )
    code_four_note = embedded("4 = CollegeAmerica or\nABLEAmerica")
    routing_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    program_type = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_3",
        type="text",
    )
    if program_type != "4":
        return no_value(evidence=[form_label, code_four_note])
    routing_number = fact(
        context,
        "savings_program_contribution.routing_number.contribution_1",
        type="text",
        label="Routing number (Contribution 1)",
        description="Routing number for your CollegeAmerica or ABLEAmerica account (contact your financial advisor to obtain).",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_label, code_four_note, routing_note])
    return value(routing_number, evidence=[form_label, code_four_note, routing_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_7",
    type="money",
    mode="user_entry",
)
def contribution_1_amount(context):
    form_label = embedded("Contribution Amount")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    amount = fact(
        context,
        "savings_program_contribution.amount.contribution_1",
        type="money",
        label="Contribution amount (Contribution 1)",
        description="Whole-dollar refund contribution amount for supplemental Commonwealth Savers account 1.",
    )
    if amount is None:
        return no_value(evidence=[form_label, general_note])
    return value(amount, evidence=[form_label, general_note])

@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_8",
    type="text",
    mode="calculated",
    provides="savings_program_contribution.program_type_code.contribution_2",
)
def contribution_2_program_type(context):
    form_label = embedded("Program Type")
    codes_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Program Type Codes:\n1 = Invest529\n\n2 = Prepaid529\n\n3 = CollegeWealth\n\n4 = CollegeAmerica or\nABLEAmerica\n\n5 = ABLEnow",
    )
    program_type = choice(
        context,
        "savings_program_contribution.program_type.contribution_2",
        label="Savings program type (Contribution 2)",
        description="Commonwealth Savers (formerly Virginia529) savings program for supplemental account 2.",
        options={
            "invest529": "1 = Invest529",
            "prepaid529": "2 = Prepaid529",
            "collegewealth": "3 = CollegeWealth",
            "collegeamerica": "4 = CollegeAmerica",
            "ableamerica": "4 = ABLEAmerica",
            "ablenow": "5 = ABLEnow",
        },
    )
    if program_type is None:
        return no_value(evidence=[form_label, codes_note])
    code = lookup(
        context,
        "va.schedulevacs.program_type_codes",
        keys=[program_type],
        type="text",
        column="program_type_code",
    )
    if code is None:
        return no_value(evidence=[form_label, codes_note])
    return value(code, evidence=[form_label, codes_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_9",
    type="text",
    mode="user_entry",
)
def contribution_2_beneficiary_last_name(context):
    form_label = embedded("Beneficiary’s Last Name")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    last_name = fact(
        context,
        "savings_program_contribution.beneficiary_last_name.contribution_2",
        type="text",
        label="Beneficiary's last name (Contribution 2)",
        description="Last name of the beneficiary for supplemental Commonwealth Savers account 2.",
    )
    if last_name is None or last_name == "":
        return no_value(evidence=[form_label, general_note])
    return value(last_name, evidence=[form_label, general_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_10",
    type="text",
    mode="user_entry",
)
def contribution_2_account_number(context):
    form_label = embedded(
        "Account Number\n(For CollegeAmerica or ABLEAmerica, contact your financial advisor)"
    )
    account_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For contributions to Invest529®, Prepaid529SM and CollegeWealth accounts, use your program account number.\nFor contributions to ABLEnow, use the ABLEnow account number. Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    account_number = fact(
        context,
        "savings_program_contribution.account_number.contribution_2",
        type="text",
        label="Account number (Contribution 2)",
        description="Program account number for Invest529, Prepaid529, CollegeWealth, or ABLEnow; for CollegeAmerica or ABLEAmerica, contact your financial advisor.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_label, account_note])
    return value(account_number, evidence=[form_label, account_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_11",
    type="text",
    mode="user_entry",
)
def contribution_2_routing_number(context):
    form_label = embedded(
        "Routing Number\n(Required for CollegeAmerica or ABLEAmerica Only)"
    )
    code_four_note = embedded("4 = CollegeAmerica or\nABLEAmerica")
    routing_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    program_type = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_8",
        type="text",
    )
    if program_type != "4":
        return no_value(evidence=[form_label, code_four_note])
    routing_number = fact(
        context,
        "savings_program_contribution.routing_number.contribution_2",
        type="text",
        label="Routing number (Contribution 2)",
        description="Routing number for your CollegeAmerica or ABLEAmerica account (contact your financial advisor to obtain).",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_label, code_four_note, routing_note])
    return value(routing_number, evidence=[form_label, code_four_note, routing_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_12",
    type="money",
    mode="user_entry",
)
def contribution_2_amount(context):
    form_label = embedded("Contribution Amount")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    amount = fact(
        context,
        "savings_program_contribution.amount.contribution_2",
        type="money",
        label="Contribution amount (Contribution 2)",
        description="Whole-dollar refund contribution amount for supplemental Commonwealth Savers account 2.",
    )
    if amount is None:
        return no_value(evidence=[form_label, general_note])
    return value(amount, evidence=[form_label, general_note])

@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_13",
    type="text",
    mode="calculated",
    provides="savings_program_contribution.program_type.contribution_3",
)
def contribution_3_program_type(context):
    form_label = embedded("Program Type")
    codes_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Program Type Codes:\n1 = Invest529\n\n2 = Prepaid529\n\n3 = CollegeWealth\n\n4 = CollegeAmerica or\nABLEAmerica\n\n5 = ABLEnow",
    )
    program_type = choice(
        context,
        "savings_program_contribution.program_type.contribution_3",
        label="Savings program type (Contribution 3)",
        description="Commonwealth Savers (formerly Virginia529) savings program for supplemental account 3.",
        options={
            "invest529": "1 = Invest529",
            "prepaid529": "2 = Prepaid529",
            "collegewealth": "3 = CollegeWealth",
            "collegeamerica": "4 = CollegeAmerica",
            "ableamerica": "4 = ABLEAmerica",
            "ablenow": "5 = ABLEnow",
        },
    )
    if program_type is None:
        return no_value(evidence=[form_label, codes_note])
    code = lookup(
        context,
        "va.schedulevacs.program_type_codes",
        keys=[program_type],
        type="text",
        column="program_type_code",
    )
    if code is None:
        return no_value(evidence=[form_label, codes_note])
    return value(code, evidence=[form_label, codes_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_14",
    type="text",
    mode="user_entry",
)
def contribution_3_beneficiary_last_name(context):
    form_label = embedded("Beneficiary’s Last Name")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    last_name = fact(
        context,
        "savings_program_contribution.beneficiary_last_name.contribution_3",
        type="text",
        label="Beneficiary's last name (Contribution 3)",
        description="Last name of the beneficiary for supplemental Commonwealth Savers account 3.",
    )
    if last_name is None or last_name == "":
        return no_value(evidence=[form_label, general_note])
    return value(last_name, evidence=[form_label, general_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_15",
    type="text",
    mode="user_entry",
)
def contribution_3_account_number(context):
    form_label = embedded(
        "Account Number\n(For CollegeAmerica or ABLEAmerica, contact your financial advisor)"
    )
    account_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For contributions to Invest529®, Prepaid529SM and CollegeWealth accounts, use your program account number.\nFor contributions to ABLEnow, use the ABLEnow account number. Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    account_number = fact(
        context,
        "savings_program_contribution.account_number.contribution_3",
        type="text",
        label="Account number (Contribution 3)",
        description="Program account number for Invest529, Prepaid529, CollegeWealth, or ABLEnow; for CollegeAmerica or ABLEAmerica, contact your financial advisor.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_label, account_note])
    return value(account_number, evidence=[form_label, account_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_16",
    type="text",
    mode="user_entry",
)
def contribution_3_routing_number(context):
    form_label = embedded(
        "Routing Number\n(Required for CollegeAmerica or ABLEAmerica Only)"
    )
    code_four_note = embedded("4 = CollegeAmerica or\nABLEAmerica")
    routing_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    program_type = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_13",
        type="text",
    )
    if program_type != "4":
        return no_value(evidence=[form_label, code_four_note])
    routing_number = fact(
        context,
        "savings_program_contribution.routing_number.contribution_3",
        type="text",
        label="Routing number (Contribution 3)",
        description="Routing number for your CollegeAmerica or ABLEAmerica account (contact your financial advisor to obtain).",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_label, code_four_note, routing_note])
    return value(routing_number, evidence=[form_label, code_four_note, routing_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_17",
    type="money",
    mode="user_entry",
)
def contribution_3_amount(context):
    form_label = embedded("Contribution Amount")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    amount = fact(
        context,
        "savings_program_contribution.amount.contribution_3",
        type="money",
        label="Contribution amount (Contribution 3)",
        description="Whole-dollar refund contribution amount for supplemental Commonwealth Savers account 3.",
    )
    if amount is None:
        return no_value(evidence=[form_label, general_note])
    return value(amount, evidence=[form_label, general_note])

@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_18",
    type="text",
    mode="calculated",
    provides="savings_program_contribution.program_type_code.contribution_4",
)
def contribution_4_program_type(context):
    form_label = embedded("Program Type")
    codes_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Program Type Codes:\n1 = Invest529\n\n2 = Prepaid529\n\n3 = CollegeWealth\n\n4 = CollegeAmerica or\nABLEAmerica\n\n5 = ABLEnow",
    )
    program_type = choice(
        context,
        "savings_program_contribution.program_type.contribution_4",
        label="Savings program type (Contribution 4)",
        description="Commonwealth Savers (formerly Virginia529) savings program for supplemental account 4.",
        options={
            "invest529": "1 = Invest529",
            "prepaid529": "2 = Prepaid529",
            "collegewealth": "3 = CollegeWealth",
            "collegeamerica": "4 = CollegeAmerica",
            "ableamerica": "4 = ABLEAmerica",
            "ablenow": "5 = ABLEnow",
        },
    )
    if program_type is None:
        return no_value(evidence=[form_label, codes_note])
    code = lookup(
        context,
        "va.schedulevacs.program_type_codes",
        keys=[program_type],
        type="text",
        column="program_type_code",
    )
    if code is None:
        return no_value(evidence=[form_label, codes_note])
    return value(code, evidence=[form_label, codes_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_19",
    type="text",
    mode="user_entry",
)
def contribution_4_beneficiary_last_name(context):
    form_label = embedded("Beneficiary’s Last Name")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    last_name = fact(
        context,
        "savings_program_contribution.beneficiary_last_name.contribution_4",
        type="text",
        label="Beneficiary's last name (Contribution 4)",
        description="Last name of the beneficiary for supplemental Commonwealth Savers account 4.",
    )
    if last_name is None or last_name == "":
        return no_value(evidence=[form_label, general_note])
    return value(last_name, evidence=[form_label, general_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_20",
    type="text",
    mode="user_entry",
)
def contribution_4_account_number(context):
    form_label = embedded(
        "Account Number\n(For CollegeAmerica or ABLEAmerica, contact your financial advisor)"
    )
    account_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For contributions to Invest529®, Prepaid529SM and CollegeWealth accounts, use your program account number.\nFor contributions to ABLEnow, use the ABLEnow account number. Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    account_number = fact(
        context,
        "savings_program_contribution.account_number.contribution_4",
        type="text",
        label="Account number (Contribution 4)",
        description="Program account number for Invest529, Prepaid529, CollegeWealth, or ABLEnow; for CollegeAmerica or ABLEAmerica, contact your financial advisor.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_label, account_note])
    return value(account_number, evidence=[form_label, account_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_21",
    type="text",
    mode="user_entry",
)
def contribution_4_routing_number(context):
    form_label = embedded(
        "Routing Number\n(Required for CollegeAmerica or ABLEAmerica Only)"
    )
    code_four_note = embedded("4 = CollegeAmerica or\nABLEAmerica")
    routing_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    program_type = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_18",
        type="text",
    )
    if program_type != "4":
        return no_value(evidence=[form_label, code_four_note])
    routing_number = fact(
        context,
        "savings_program_contribution.routing_number.contribution_4",
        type="text",
        label="Routing number (Contribution 4)",
        description="Routing number for your CollegeAmerica or ABLEAmerica account (contact your financial advisor to obtain).",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_label, code_four_note, routing_note])
    return value(routing_number, evidence=[form_label, code_four_note, routing_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_22",
    type="money",
    mode="user_entry",
)
def contribution_4_amount(context):
    form_label = embedded("Contribution Amount")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    amount = fact(
        context,
        "savings_program_contribution.amount.contribution_4",
        type="money",
        label="Contribution amount (Contribution 4)",
        description="Whole-dollar refund contribution amount for supplemental Commonwealth Savers account 4.",
    )
    if amount is None:
        return no_value(evidence=[form_label, general_note])
    return value(amount, evidence=[form_label, general_note])

@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_23",
    type="text",
    mode="calculated",
    provides="savings_program_contribution.program_type_code.contribution_5",
)
def contribution_5_program_type(context):
    form_label = embedded("Program Type")
    codes_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Program Type Codes:\n1 = Invest529\n\n2 = Prepaid529\n\n3 = CollegeWealth\n\n4 = CollegeAmerica or\nABLEAmerica\n\n5 = ABLEnow",
    )
    program_type = choice(
        context,
        "savings_program_contribution.program_type.contribution_5",
        label="Savings program type (Contribution 5)",
        description="Commonwealth Savers (formerly Virginia529) savings program for supplemental account 5.",
        options={
            "invest529": "1 = Invest529",
            "prepaid529": "2 = Prepaid529",
            "collegewealth": "3 = CollegeWealth",
            "collegeamerica": "4 = CollegeAmerica",
            "ableamerica": "4 = ABLEAmerica",
            "ablenow": "5 = ABLEnow",
        },
    )
    if program_type is None:
        return no_value(evidence=[form_label, codes_note])
    code = lookup(
        context,
        "va.schedulevacs.program_type_codes",
        keys=[program_type],
        type="text",
        column="program_type_code",
    )
    if code is None:
        return no_value(evidence=[form_label, codes_note])
    return value(code, evidence=[form_label, codes_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_24",
    type="text",
    mode="user_entry",
)
def contribution_5_beneficiary_last_name(context):
    form_label = embedded("Beneficiary’s Last Name")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    last_name = fact(
        context,
        "savings_program_contribution.beneficiary_last_name.contribution_5",
        type="text",
        label="Beneficiary's last name (Contribution 5)",
        description="Last name of the beneficiary for supplemental Commonwealth Savers account 5.",
    )
    if last_name is None or last_name == "":
        return no_value(evidence=[form_label, general_note])
    return value(last_name, evidence=[form_label, general_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_25",
    type="text",
    mode="user_entry",
)
def contribution_5_account_number(context):
    form_label = embedded(
        "Account Number\n(For CollegeAmerica or ABLEAmerica, contact your financial advisor)"
    )
    account_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For contributions to Invest529®, Prepaid529SM and CollegeWealth accounts, use your program account number.\nFor contributions to ABLEnow, use the ABLEnow account number. Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    account_number = fact(
        context,
        "savings_program_contribution.account_number.contribution_5",
        type="text",
        label="Account number (Contribution 5)",
        description="Program account number for Invest529, Prepaid529, CollegeWealth, or ABLEnow; for CollegeAmerica or ABLEAmerica, contact your financial advisor.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_label, account_note])
    return value(account_number, evidence=[form_label, account_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_26",
    type="text",
    mode="user_entry",
)
def contribution_5_routing_number(context):
    form_label = embedded(
        "Routing Number\n(Required for CollegeAmerica or ABLEAmerica Only)"
    )
    code_four_note = embedded("4 = CollegeAmerica or\nABLEAmerica")
    routing_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "Contact your financial advisor to obtain the proper account number\nand routing number for a CollegeAmerica® or AbleAmerica® account.",
    )
    program_type = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_23",
        type="text",
    )
    if program_type != "4":
        return no_value(evidence=[form_label, code_four_note])
    routing_number = fact(
        context,
        "savings_program_contribution.routing_number.contribution_5",
        type="text",
        label="Routing number (Contribution 5)",
        description="Routing number for your CollegeAmerica or ABLEAmerica account (contact your financial advisor to obtain).",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_label, code_four_note, routing_note])
    return value(routing_number, evidence=[form_label, code_four_note, routing_note])


@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_27",
    type="money",
    mode="user_entry",
)
def contribution_5_amount(context):
    form_label = embedded("Contribution Amount")
    general_note = instruction(
        "va.source_documents.2025_schedule_vacs.section_0002",
        "For each contribution, provide the program type code (see codes below), beneficiary’s last name, account number and the amount\ncontributed to that program.",
    )
    amount = fact(
        context,
        "savings_program_contribution.amount.contribution_5",
        type="money",
        label="Contribution amount (Contribution 5)",
        description="Whole-dollar refund contribution amount for supplemental Commonwealth Savers account 5.",
    )
    if amount is None:
        return no_value(evidence=[form_label, general_note])
    return value(amount, evidence=[form_label, general_note])

@field_rule(
    target="va.source_documents.2025_schedule_vacs.page_1.field_28",
    type="money",
    mode="calculated",
    provides="savings_program_contributions.total_amount",
)
def savings_program_contributions_total_amount(context):
    c1 = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_7",
        type="money",
        blank="zero",
    )
    c2 = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_12",
        type="money",
        blank="zero",
    )
    c3 = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_17",
        type="money",
        blank="zero",
    )
    c4 = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_22",
        type="money",
        blank="zero",
    )
    c5 = field(
        context,
        "va.source_documents.2025_schedule_vacs.page_1.field_27",
        type="money",
        blank="zero",
    )
    total = c1 + c2 + c3 + c4 + c5
    return value(
        total,
        evidence=[
            instruction(
                "va.source_documents.2025_schedule_vacs.section_0003",
                "Total Amount. Add the Contribution Amount from Lines 1 through 5 and enter the\ntotal here. Include this amount in the total reported on Schedule VAC.",
            ),
        ],
    )
