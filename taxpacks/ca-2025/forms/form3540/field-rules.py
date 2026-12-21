@field_rule(target='ca.source_documents.2025_3540.page_1.field_1', type='text', mode='user_entry')
def form3540_taxpayer_name(context):
    name = fact(context, 'taxpayer_name', type='text', label='Name(s) as shown on your California tax return', description='Enter your name(s) as shown on your California tax return.')
    source = embedded('Name(s) as shown on your California tax return')
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(target='ca.source_documents.2025_3540.page_1.field_2', type='choice', mode='choice')
def form3540_taxpayer_id_type_ssn_or_itin(context):
    id_type = choice(context, 'form3540_taxpayer_id_type', label='Taxpayer identification number type', description='Select whether the identification number entered on form FTB 3540 is an SSN or ITIN, CA Corporation number, or FEIN.', options={'ssn_or_itin': 'SSN or ITIN', 'ca_corporation_no': 'CA Corporation no.', 'fein': 'FEIN'})
    source = embedded('SSN or ITIN')
    if id_type == 'ssn_or_itin':
        return value(id_type, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target='ca.source_documents.2025_3540.page_1.field_3', type='choice', mode='choice')
def form3540_taxpayer_id_type_ca_corporation_no(context):
    id_type = choice(context, 'form3540_taxpayer_id_type', label='Taxpayer identification number type', description='Select whether the identification number entered on form FTB 3540 is an SSN or ITIN, CA Corporation number, or FEIN.', options={'ssn_or_itin': 'SSN or ITIN', 'ca_corporation_no': 'CA Corporation no.', 'fein': 'FEIN'})
    source = embedded('CA Corporation no.')
    if id_type == 'ca_corporation_no':
        return value(id_type, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target='ca.source_documents.2025_3540.page_1.field_4', type='choice', mode='choice')
def form3540_taxpayer_id_type_fein(context):
    id_type = choice(context, 'form3540_taxpayer_id_type', label='Taxpayer identification number type', description='Select whether the identification number entered on form FTB 3540 is an SSN or ITIN, CA Corporation number, or FEIN.', options={'ssn_or_itin': 'SSN or ITIN', 'ca_corporation_no': 'CA Corporation no.', 'fein': 'FEIN'})
    source = embedded('FEIN')
    if id_type == 'fein':
        return value(id_type, evidence=[source])
    return no_value(evidence=[source])

@field_rule(target='ca.source_documents.2025_3540.page_1.field_5', type='text', mode='user_entry')
def form3540_taxpayer_id(context):
    taxpayer_id = fact(context, 'taxpayer_id', type='text', label='SSN or ITIN, CA Corporation no., or FEIN', description='Enter your SSN or ITIN, California corporation number, or FEIN.')
    sources = [embedded('SSN or ITIN'), embedded('CA Corporation no.'), embedded('FEIN')]
    if taxpayer_id is None:
        return no_value(evidence=[embedded('SSN or ITIN'), embedded('CA Corporation no.'), embedded('FEIN')])
    return value(taxpayer_id, evidence=[embedded('SSN or ITIN'), embedded('CA Corporation no.'), embedded('FEIN')])

@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_6",
    type="text",
    mode="user_entry",
)
def ca_secretary_of_state_file_number(context):
    sos_file_no = fact(
        context,
        "ca_secretary_of_state_file_number",
        type="text",
        label="California Secretary of State file number",
    )
    return value(
        sos_file_no,
        evidence=[embedded("California Secretary of State file number")],
    )

@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_7",
    type="text",
    mode="user_entry",
)
def part1_line_1a_repealed_credit_code(context):
    code = fact(
        context,
        "repealed_credit_code_a",
        type="text",
        label="Row 1a repealed credit code",
        description="Enter the code number from the form FTB 3540 instructions for the carryover credit claimed on row 1a.",
    )
    form_ev = embedded("Code")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (a) – Enter the code number from the instructions for the\ncarryover credit(s) you are eligible to claim.",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_8",
    type="text",
    mode="user_entry",
)
def part1_line_1a_repealed_credit_name(context):
    credit_name = fact(
        context,
        "repealed_credit_name_a",
        type="text",
        label="Row 1a name of repealed credit",
        description="Enter the name of the repealed credit from the form FTB 3540 instructions for the carryover credit claimed on row 1a.",
    )
    form_ev = embedded("Name of repealed credit")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (b) – Enter the name of repealed credit from the instructions for\nthe carryover credit(s) you are eligible to claim.",
    )
    if credit_name is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(credit_name, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_9",
    type="money",
    mode="user_entry",
)
def part1_line_1a_credit_carryover_available_prior_years(context):
    carryover_available = fact(
        context,
        "credit_carryover_available_prior_years_a",
        type="money",
        label="Row 1a credit carryover available from prior years",
        description="Enter the amount of credit carryover available from prior years for row 1a from the prior year credit form, statement, or Schedule P, column (d).",
    )
    form_ev = embedded("Credit carryover available")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (c) – Enter the amount of credit carryover available from prior\nyears.",
    )
    if carryover_available is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_available, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_10",
    type="money",
    mode="user_entry",
    provides="ftb3540_credit_carryover_used_a",
)
def part1_line_1a_credit_carryover_used_this_year(context):
    carryover_used = fact(
        context,
        "credit_carryover_used_this_year_a",
        type="money",
        label="Row 1a credit carryover used this year",
        description="Enter the amount of credit carryover claimed on your current year tax return for row 1a.",
    )
    form_ev = embedded("Credit carryover")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (d) – Enter the amount of credit carryover claimed on your\ncurrent year tax return.",
    )
    if carryover_used is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_used, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_11",
    type="money",
    mode="user_entry",
)
def part1_line_1a_total_credit_assigned_this_year(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_9", type="money")
    form_ev = embedded("Total credit assigned")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (e) – Corporations that assign credit to other corporations\nwithin the same combined reporting group must complete form\nFTB 3544, Part A, Election to Assign Credit Within Combined Reporting\nGroup. Enter the total amount of credit assigned from form FTB 3544,\nPart A, column (g). If you are not a corporation, enter 0 .",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    ssn_or_itin = field(context, "ca.source_documents.2025_3540.page_1.field_2", type="choice")
    if ssn_or_itin is not None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    ca_corp_no = field(context, "ca.source_documents.2025_3540.page_1.field_3", type="choice")
    if ca_corp_no is None:
        is_corp = fact(
            context,
            "filer_is_corporation",
            type="boolean",
            label="Is the filer a corporation?",
            description="Indicate whether the filer is a corporation eligible to assign credits within a combined reporting group on form FTB 3544, Part A.",
        )
        if not is_corp:
            return value(dollars(0), evidence=[form_ev, instr_ev])
    assigned = fact(
        context,
        "total_credit_assigned_this_year_a",
        type="money",
        label="Row 1a total credit assigned this year (form FTB 3544, Part A, column (g))",
        description="Enter the total amount of credit assigned this year for row 1a from form FTB 3544, Part A, column (g). Enter 0 if no credit was assigned.",
    )
    if assigned is None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(assigned, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_12",
    type="money",
    mode="user_entry",
)
def part1_line_1a_credit_elected_refundable_future_years(context):
    elected_refundable = fact(
        context,
        "credit_elected_refundable_future_years_a",
        type="money",
        label="Row 1a credit amount elected as refundable in future years (form FTB 3870)",
        description="If you make the election on form FTB 3870, enter the amount of row 1a credit disallowed due to the $5,000,000 credit limitation to be elected as refundable in future years.",
    )
    form_ev = embedded("Credit amount to be elected as")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (f) – You may elect to make credits that are disallowed due to\nthe $5,000,000 credit limitation refundable in future years. If you make\nthis election on form FTB 3870, enter the amount of credit that would\nhave otherwise been available to reduce tax in this tax year but for the\n$5,000,000 credit limitation.",
    )
    if elected_refundable is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(elected_refundable, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_13",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_future_years_a",
)
def part1_line_1a_credit_carryover_to_future_years(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_9", type="money")
    col_d = field(context, "ca.source_documents.2025_3540.page_1.field_10", type="money", blank="zero")
    col_e = field(context, "ca.source_documents.2025_3540.page_1.field_11", type="money", blank="zero")
    col_f = field(context, "ca.source_documents.2025_3540.page_1.field_12", type="money", blank="zero")
    form_ev = embedded("Credit carryover to")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (g) – Subtract the amount in column (d), column (e), and\ncolumn (f) from the amount in column (c). Enter the result in column (g).",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(col_c - col_d - col_e - col_f, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_14",
    type="text",
    mode="user_entry",
)
def part1_line_1b_repealed_credit_code(context):
    code = fact(
        context,
        "repealed_credit_code_b",
        type="text",
        label="Row 1b repealed credit code",
        description="Enter the code number from the form FTB 3540 instructions for the carryover credit claimed on row 1b.",
    )
    form_ev = embedded("Code")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (a) – Enter the code number from the instructions for the\ncarryover credit(s) you are eligible to claim.",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_15",
    type="text",
    mode="user_entry",
)
def part1_line_1b_repealed_credit_name(context):
    credit_name = fact(
        context,
        "repealed_credit_name_b",
        type="text",
        label="Row 1b name of repealed credit",
        description="Enter the name of the repealed credit from the form FTB 3540 instructions for the carryover credit claimed on row 1b.",
    )
    form_ev = embedded("Name of repealed credit")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (b) – Enter the name of repealed credit from the instructions for\nthe carryover credit(s) you are eligible to claim.",
    )
    if credit_name is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(credit_name, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_16",
    type="money",
    mode="user_entry",
)
def part1_line_1b_credit_carryover_available_prior_years(context):
    carryover_available = fact(
        context,
        "credit_carryover_available_prior_years_b",
        type="money",
        label="Row 1b credit carryover available from prior years",
        description="Enter the amount of credit carryover available from prior years for row 1b from the prior year credit form, statement, or Schedule P, column (d).",
    )
    form_ev = embedded("Credit carryover available")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (c) – Enter the amount of credit carryover available from prior\nyears.",
    )
    if carryover_available is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_available, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_17",
    type="money",
    mode="user_entry",
    provides="ftb3540_credit_carryover_used_b",
)
def part1_line_1b_credit_carryover_used_this_year(context):
    carryover_used = fact(
        context,
        "credit_carryover_used_this_year_b",
        type="money",
        label="Row 1b credit carryover used this year",
        description="Enter the amount of credit carryover claimed on your current year tax return for row 1b.",
    )
    form_ev = embedded("Credit carryover")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (d) – Enter the amount of credit carryover claimed on your\ncurrent year tax return.",
    )
    if carryover_used is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_used, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_18",
    type="money",
    mode="user_entry",
)
def part1_line_1b_total_credit_assigned_this_year(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_16", type="money")
    form_ev = embedded("Total credit assigned")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (e) – Corporations that assign credit to other corporations\nwithin the same combined reporting group must complete form\nFTB 3544, Part A, Election to Assign Credit Within Combined Reporting\nGroup. Enter the total amount of credit assigned from form FTB 3544,\nPart A, column (g). If you are not a corporation, enter 0 .",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    ssn_or_itin = field(context, "ca.source_documents.2025_3540.page_1.field_2", type="choice")
    if ssn_or_itin is not None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    ca_corp_no = field(context, "ca.source_documents.2025_3540.page_1.field_3", type="choice")
    if ca_corp_no is None:
        is_corp = fact(
            context,
            "filer_is_corporation",
            type="boolean",
            label="Is the filer a corporation?",
            description="Indicate whether the filer is a corporation eligible to assign credits within a combined reporting group on form FTB 3544, Part A.",
        )
        if not is_corp:
            return value(dollars(0), evidence=[form_ev, instr_ev])
    assigned = fact(
        context,
        "total_credit_assigned_this_year_b",
        type="money",
        label="Row 1b total credit assigned this year (form FTB 3544, Part A, column (g))",
        description="Enter the total amount of credit assigned this year for row 1b from form FTB 3544, Part A, column (g). Enter 0 if no credit was assigned.",
    )
    if assigned is None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(assigned, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_19",
    type="money",
    mode="user_entry",
)
def part1_line_1b_credit_elected_refundable_future_years(context):
    elected_refundable = fact(
        context,
        "credit_elected_refundable_future_years_b",
        type="money",
        label="Row 1b credit amount elected as refundable in future years (form FTB 3870)",
        description="If you make the election on form FTB 3870, enter the amount of row 1b credit disallowed due to the $5,000,000 credit limitation to be elected as refundable in future years.",
    )
    form_ev = embedded("Credit amount to be elected as")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (f) – You may elect to make credits that are disallowed due to\nthe $5,000,000 credit limitation refundable in future years. If you make\nthis election on form FTB 3870, enter the amount of credit that would\nhave otherwise been available to reduce tax in this tax year but for the\n$5,000,000 credit limitation.",
    )
    if elected_refundable is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(elected_refundable, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_20",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_future_years_b",
)
def part1_line_1b_credit_carryover_to_future_years(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_16", type="money")
    col_d = field(context, "ca.source_documents.2025_3540.page_1.field_17", type="money", blank="zero")
    col_e = field(context, "ca.source_documents.2025_3540.page_1.field_18", type="money", blank="zero")
    col_f = field(context, "ca.source_documents.2025_3540.page_1.field_19", type="money", blank="zero")
    form_ev = embedded("Credit carryover to")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (g) – Subtract the amount in column (d), column (e), and\ncolumn (f) from the amount in column (c). Enter the result in column (g).",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(col_c - col_d - col_e - col_f, evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_21",
    type="text",
    mode="user_entry",
)
def part1_line_1c_repealed_credit_code(context):
    code = fact(
        context,
        "repealed_credit_code_c",
        type="text",
        label="Row 1c repealed credit code",
        description="Enter the code number from the form FTB 3540 instructions for the carryover credit claimed on row 1c.",
    )
    form_ev = embedded("Code")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (a) – Enter the code number from the instructions for the\ncarryover credit(s) you are eligible to claim.",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_22",
    type="text",
    mode="user_entry",
)
def part1_line_1c_repealed_credit_name(context):
    credit_name = fact(
        context,
        "repealed_credit_name_c",
        type="text",
        label="Row 1c name of repealed credit",
        description="Enter the name of the repealed credit from the form FTB 3540 instructions for the carryover credit claimed on row 1c.",
    )
    form_ev = embedded("Name of repealed credit")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (b) – Enter the name of repealed credit from the instructions for\nthe carryover credit(s) you are eligible to claim.",
    )
    if credit_name is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(credit_name, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_23",
    type="money",
    mode="user_entry",
)
def part1_line_1c_credit_carryover_available_prior_years(context):
    carryover_available = fact(
        context,
        "credit_carryover_available_prior_years_c",
        type="money",
        label="Row 1c credit carryover available from prior years",
        description="Enter the amount of credit carryover available from prior years for row 1c from the prior year credit form, statement, or Schedule P, column (d).",
    )
    form_ev = embedded("Credit carryover available")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (c) – Enter the amount of credit carryover available from prior\nyears.",
    )
    if carryover_available is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_available, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_24",
    type="money",
    mode="user_entry",
    provides="ftb3540_credit_carryover_used_c",
)
def part1_line_1c_credit_carryover_used_this_year(context):
    carryover_used = fact(
        context,
        "credit_carryover_used_this_year_c",
        type="money",
        label="Row 1c credit carryover used this year",
        description="Enter the amount of credit carryover claimed on your current year tax return for row 1c.",
    )
    form_ev = embedded("Credit carryover")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (d) – Enter the amount of credit carryover claimed on your\ncurrent year tax return.",
    )
    if carryover_used is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_used, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_25",
    type="money",
    mode="user_entry",
)
def part1_line_1c_total_credit_assigned_this_year(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_23", type="money")
    form_ev = embedded("Total credit assigned")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (e) – Corporations that assign credit to other corporations\nwithin the same combined reporting group must complete form\nFTB 3544, Part A, Election to Assign Credit Within Combined Reporting\nGroup. Enter the total amount of credit assigned from form FTB 3544,\nPart A, column (g). If you are not a corporation, enter 0 .",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    ssn_or_itin = field(context, "ca.source_documents.2025_3540.page_1.field_2", type="choice")
    if ssn_or_itin is not None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    ca_corp_no = field(context, "ca.source_documents.2025_3540.page_1.field_3", type="choice")
    if ca_corp_no is None:
        is_corp = fact(
            context,
            "filer_is_corporation",
            type="boolean",
            label="Is the filer a corporation?",
            description="Indicate whether the filer is a corporation eligible to assign credits within a combined reporting group on form FTB 3544, Part A.",
        )
        if not is_corp:
            return value(dollars(0), evidence=[form_ev, instr_ev])
    assigned = fact(
        context,
        "total_credit_assigned_this_year_c",
        type="money",
        label="Row 1c total credit assigned this year (form FTB 3544, Part A, column (g))",
        description="Enter the total amount of credit assigned this year for row 1c from form FTB 3544, Part A, column (g). Enter 0 if no credit was assigned.",
    )
    if assigned is None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(assigned, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_26",
    type="money",
    mode="user_entry",
)
def part1_line_1c_credit_elected_refundable_future_years(context):
    elected_refundable = fact(
        context,
        "credit_elected_refundable_future_years_c",
        type="money",
        label="Row 1c credit amount elected as refundable in future years (form FTB 3870)",
        description="If you make the election on form FTB 3870, enter the amount of row 1c credit disallowed due to the $5,000,000 credit limitation to be elected as refundable in future years.",
    )
    form_ev = embedded("Credit amount to be elected as")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (f) – You may elect to make credits that are disallowed due to\nthe $5,000,000 credit limitation refundable in future years. If you make\nthis election on form FTB 3870, enter the amount of credit that would\nhave otherwise been available to reduce tax in this tax year but for the\n$5,000,000 credit limitation.",
    )
    if elected_refundable is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(elected_refundable, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_27",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_future_years_c",
)
def part1_line_1c_credit_carryover_to_future_years(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_23", type="money")
    col_d = field(context, "ca.source_documents.2025_3540.page_1.field_24", type="money", blank="zero")
    col_e = field(context, "ca.source_documents.2025_3540.page_1.field_25", type="money", blank="zero")
    col_f = field(context, "ca.source_documents.2025_3540.page_1.field_26", type="money", blank="zero")
    form_ev = embedded("Credit carryover to")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (g) – Subtract the amount in column (d), column (e), and\ncolumn (f) from the amount in column (c). Enter the result in column (g).",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(col_c - col_d - col_e - col_f, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_28",
    type="text",
    mode="user_entry",
)
def part1_line_1d_repealed_credit_code(context):
    code = fact(
        context,
        "repealed_credit_code_d",
        type="text",
        label="Row 1d repealed credit code",
        description="Enter the code number from the form FTB 3540 instructions for the carryover credit claimed on row 1d.",
    )
    form_ev = embedded("Code")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (a) – Enter the code number from the instructions for the\ncarryover credit(s) you are eligible to claim.",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_29",
    type="text",
    mode="user_entry",
)
def part1_line_1d_repealed_credit_name(context):
    credit_name = fact(
        context,
        "repealed_credit_name_d",
        type="text",
        label="Row 1d name of repealed credit",
        description="Enter the name of the repealed credit from the form FTB 3540 instructions for the carryover credit claimed on row 1d.",
    )
    form_ev = embedded("Name of repealed credit")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (b) – Enter the name of repealed credit from the instructions for\nthe carryover credit(s) you are eligible to claim.",
    )
    if credit_name is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(credit_name, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_30",
    type="money",
    mode="user_entry",
)
def part1_line_1d_credit_carryover_available_prior_years(context):
    carryover_available = fact(
        context,
        "credit_carryover_available_prior_years_d",
        type="money",
        label="Row 1d credit carryover available from prior years",
        description="Enter the amount of credit carryover available from prior years for row 1d from the prior year credit form, statement, or Schedule P, column (d).",
    )
    form_ev = embedded("Credit carryover available")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (c) – Enter the amount of credit carryover available from prior\nyears.",
    )
    if carryover_available is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_available, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_31",
    type="money",
    mode="user_entry",
    provides="ftb3540_credit_carryover_used_d",
)
def part1_line_1d_credit_carryover_used_this_year(context):
    carryover_used = fact(
        context,
        "credit_carryover_used_this_year_d",
        type="money",
        label="Row 1d credit carryover used this year",
        description="Enter the amount of credit carryover claimed on your current year tax return for row 1d.",
    )
    form_ev = embedded("Credit carryover")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (d) – Enter the amount of credit carryover claimed on your\ncurrent year tax return.",
    )
    if carryover_used is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover_used, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_32",
    type="money",
    mode="user_entry",
)
def part1_line_1d_total_credit_assigned_this_year(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_30", type="money")
    form_ev = embedded("Total credit assigned")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (e) – Corporations that assign credit to other corporations\nwithin the same combined reporting group must complete form\nFTB 3544, Part A, Election to Assign Credit Within Combined Reporting\nGroup. Enter the total amount of credit assigned from form FTB 3544,\nPart A, column (g). If you are not a corporation, enter 0 .",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    ssn_or_itin = field(context, "ca.source_documents.2025_3540.page_1.field_2", type="choice")
    if ssn_or_itin is not None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    ca_corp_no = field(context, "ca.source_documents.2025_3540.page_1.field_3", type="choice")
    if ca_corp_no is None:
        is_corp = fact(
            context,
            "filer_is_corporation",
            type="boolean",
            label="Is the filer a corporation?",
            description="Indicate whether the filer is a corporation eligible to assign credits within a combined reporting group on form FTB 3544, Part A.",
        )
        if not is_corp:
            return value(dollars(0), evidence=[form_ev, instr_ev])
    assigned = fact(
        context,
        "ftb_3544_part_a_col_g_credit_assigned_d",
        type="money",
        label="Row 1d total credit assigned this year (form FTB 3544, Part A, column (g))",
        description="Enter the total amount of credit assigned this year for row 1d from form FTB 3544, Part A, column (g). Enter 0 if no credit was assigned.",
    )
    if assigned is None:
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(assigned, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_33",
    type="money",
    mode="user_entry",
)
def part1_line_1d_credit_elected_refundable_future_years(context):
    elected_refundable = fact(
        context,
        "credit_elected_refundable_future_years_d",
        type="money",
        label="Row 1d credit amount elected as refundable in future years (form FTB 3870)",
        description="If you make the election on form FTB 3870, enter the amount of row 1d credit disallowed due to the $5,000,000 credit limitation to be elected as refundable in future years.",
    )
    form_ev = embedded("Credit amount to be elected as")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (f) – You may elect to make credits that are disallowed due to\nthe $5,000,000 credit limitation refundable in future years. If you make\nthis election on form FTB 3870, enter the amount of credit that would\nhave otherwise been available to reduce tax in this tax year but for the\n$5,000,000 credit limitation.",
    )
    if elected_refundable is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(elected_refundable, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_34",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_future_years_d",
)
def part1_line_1d_credit_carryover_to_future_years(context):
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_30", type="money")
    col_d = field(context, "ca.source_documents.2025_3540.page_1.field_31", type="money", blank="zero")
    col_e = field(context, "ca.source_documents.2025_3540.page_1.field_32", type="money", blank="zero")
    col_f = field(context, "ca.source_documents.2025_3540.page_1.field_33", type="money", blank="zero")
    form_ev = embedded("Credit carryover to")
    instr_ev = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (g) – Subtract the amount in column (d), column (e), and\ncolumn (f) from the amount in column (c). Enter the result in column (g).",
    )
    if col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(col_c - col_d - col_e - col_f, evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_35",
    type="text",
    mode="user_entry",
)
def part_i_line_1e_code(context):
    code = fact(
        context,
        "repealed_credit_code_e",
        type="text",
        label="Line 1e credit code",
        description="Code number from the instructions for the fifth repealed carryover credit you are eligible to claim.",
    )
    return value(
        code,
        evidence=[
            embedded("Line 1e. (a) Code."),
            instruction(
                "ca.source_documents.2025_3540_instructions.section_0002",
                "Column (a) – Enter the code number from the instructions for the\ncarryover credit(s) you are eligible to claim.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_36",
    type="text",
    mode="user_entry",
)
def part_i_line_1e_name_of_repealed_credit(context):
    credit_name = fact(
        context,
        "repealed_credit_name_e",
        type="text",
        label="Line 1e name of repealed credit",
        description="Name of the repealed credit from the instructions for line 1e.",
    )
    return value(
        credit_name,
        evidence=[
            embedded("Line 1e. (b) Name of repealed credit."),
            instruction(
                "ca.source_documents.2025_3540_instructions.section_0002",
                "Column (b) – Enter the name of repealed credit from the instructions for\nthe carryover credit(s) you are eligible to claim.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_37",
    type="money",
    mode="user_entry",
)
def part_i_line_1e_credit_carryover_available_prior_years(context):
    carryover_available = fact(
        context,
        "credit_carryover_available_prior_years_e",
        type="money",
        label="Line 1e credit carryover available from prior years",
        description="Amount of credit carryover available from prior years for the line 1e credit.",
    )
    return value(
        carryover_available,
        evidence=[
            embedded("Line 1e. (c) Credit carryover available from prior years."),
            instruction(
                "ca.source_documents.2025_3540_instructions.section_0002",
                "Column (c) – Enter the amount of credit carryover available from prior\nyears.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_38",
    type="money",
    mode="user_entry",
    provides="ftb3540_credit_carryover_used_e",
)
def part_i_line_1e_credit_carryover_used_this_year(context):
    carryover_used = fact(
        context,
        "credit_carryover_used_this_year_e",
        type="money",
        label="Line 1e credit carryover used this year",
        description="Amount of credit carryover claimed on your current year tax return for the line 1e credit.",
    )
    return value(
        carryover_used,
        evidence=[
            embedded("Line 1e. (d) Credit carryover used this year."),
            instruction(
                "ca.source_documents.2025_3540_instructions.section_0002",
                "Column (d) – Enter the amount of credit carryover claimed on your\ncurrent year tax return.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_39",
    type="money",
    mode="user_entry",
)
def part_i_line_1e_total_credit_assigned_this_year(context):
    col_e_instr = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (e) – Corporations that assign credit to other corporations\nwithin the same combined reporting group must complete form\nFTB 3544, Part A, Election to Assign Credit Within Combined Reporting\nGroup. Enter the total amount of credit assigned from form FTB 3544,\nPart A, column (g). If you are not a corporation, enter 0 .",
    )
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_37", type="money")
    if col_c is None:
        return no_value(evidence=[col_e_instr])
    ssn_or_itin = field(context, "ca.source_documents.2025_3540.page_1.field_2", type="choice")
    if ssn_or_itin is not None:
        return value(dollars(0), evidence=[col_e_instr])
    ca_corp_no = field(context, "ca.source_documents.2025_3540.page_1.field_3", type="choice")
    if ca_corp_no is None:
        is_corporation = fact(
            context,
            "filer_is_corporation",
            type="boolean",
            label="Is the filer a corporation?",
            description="Indicate whether the filer is a corporation eligible to assign credits to other corporations within the same combined reporting group on form FTB 3544, Part A.",
        )
        if not is_corporation:
            return value(dollars(0), evidence=[col_e_instr])
    assigned_credits = fact(
        context,
        "corporation_assigned_credits_ftb_3544",
        type="boolean",
        label="Did the corporation assign credits on form FTB 3544, Part A?",
        description="Indicate whether the corporation assigned any credit to other corporations within the same combined reporting group on form FTB 3544, Part A, Election to Assign Credit Within Combined Reporting Group.",
    )
    if not assigned_credits:
        return value(dollars(0), evidence=[col_e_instr])
    assigned_amount = fact(
        context,
        "ftb_3544_part_a_col_g_credit_assigned_e",
        type="money",
        label="Line 1e total credit assigned this year from form FTB 3544, Part A, column (g)",
        description="Total amount of credit assigned this year for line 1e from form FTB 3544, Part A, Election to Assign Credit Within Combined Reporting Group, column (g).",
    )
    if assigned_amount is None:
        return value(dollars(0), evidence=[col_e_instr])
    return value(assigned_amount, evidence=[col_e_instr])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_40",
    type="money",
    mode="user_entry",
)
def part_i_line_1e_credit_elected_refundable_future_years(context):
    elected_refundable = fact(
        context,
        "credit_elected_refundable_future_years_e",
        type="money",
        label="Line 1e credit amount elected as refundable in future years",
        description="Amount of line 1e credit disallowed due to the $5,000,000 credit limitation that you elect on form FTB 3870 to make refundable in future years.",
    )
    return value(
        elected_refundable,
        evidence=[
            embedded("Line 1e. (f) Credit amount to be elected as refundable in future years."),
            instruction(
                "ca.source_documents.2025_3540_instructions.section_0002",
                "Column (f) – You may elect to make credits that are disallowed due to\nthe $5,000,000 credit limitation refundable in future years. If you make\nthis election on form FTB 3870, enter the amount of credit that would\nhave otherwise been available to reduce tax in this tax year but for the\n$5,000,000 credit limitation.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_41",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_future_years_e",
)
def part_i_line_1e_credit_carryover_to_future_years(context):
    col_g_instr = instruction(
        "ca.source_documents.2025_3540_instructions.section_0002",
        "Column (g) – Subtract the amount in column (d), column (e), and\ncolumn (f) from the amount in column (c). Enter the result in column (g).",
    )
    col_c = field(context, "ca.source_documents.2025_3540.page_1.field_37", type="money")
    if col_c is None:
        return no_value(evidence=[col_g_instr])
    col_d = field(
        context, "ca.source_documents.2025_3540.page_1.field_38", type="money", blank="zero"
    )
    col_e = field(
        context, "ca.source_documents.2025_3540.page_1.field_39", type="money", blank="zero"
    )
    col_f = field(
        context, "ca.source_documents.2025_3540.page_1.field_40", type="money", blank="zero"
    )
    carryover = col_c - col_d - col_e - col_f
    return value(carryover, evidence=[col_g_instr])

@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_42",
    type="money",
    mode="user_entry",
)
def part_ii_line_2a_fwhc_total_credit_claimed(context):
    total_claimed = fact(
        context,
        "credit_recapture_total_claimed_farmworker_housing",
        type="money",
        label="Farmworker Housing Credit (Code 207) total credit claimed for all years",
        description="Total Farmworker Housing Credit (Code 207) claimed for all years on property subject to recapture.",
    )
    form_source = embedded("Total credit claimed for all years")
    instr_source = instruction(
        "ca.source_documents.2025_3540_instructions.section_0003",
        "Code 207 – Farmworker Housing Credit (FWHC)\nIf the FWHC was allocated under the former FWHC provision prior to\nJanuary 1, 2009, and the property is disposed of or stops operating,\nwith respect to the costs of constructing or rehabilitating farmworker\nhousing, within 360 months after completion, the portion of the credit\nclaimed that represents the portion of the 360-month period must be\nrecaptured.",
    )
    if total_claimed is None:
        return no_value(evidence=[form_source, instr_source])
    return value(total_claimed, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_43",
    type="rate",
    mode="calculated",
    provides="credit_recapture_proration_percentage_farmworker_housing",
)
def part_ii_line_2a_fwhc_proration_percentage(context):
    form_source = embedded(
        "360 months less number of months facility\noperated ÷ 360 months"
    )
    format_source = embedded("___.___ ___ ___ ___")
    instr_source = instruction(
        "ca.source_documents.2025_3540_instructions.section_0003",
        "Code 207 – Farmworker Housing Credit (FWHC)\nIf the FWHC was allocated under the former FWHC provision prior to\nJanuary 1, 2009, and the property is disposed of or stops operating,\nwith respect to the costs of constructing or rehabilitating farmworker\nhousing, within 360 months after completion, the portion of the credit\nclaimed that represents the portion of the 360-month period must be\nrecaptured.",
    )
    total_claimed = field(
        context,
        "ca.source_documents.2025_3540.page_1.field_42",
        type="money",
    )
    if total_claimed is None:
        return no_value(evidence=[form_source, format_source, instr_source])
    months_operated = fact(
        context,
        "farmworker_housing_months_operated",
        type="whole_number",
        label="Number of months farmworker housing facility operated",
        description="Number of months the farmworker housing facility operated after completion during the 360-month period.",
    )
    if months_operated is None:
        return no_value(evidence=[form_source, format_source, instr_source])
    proration = max(0, 360 - months_operated) / 360
    clamped = min(1, max(0, proration))
    result = round_rate(clamped, 4)
    return value(result, evidence=[form_source, format_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_44",
    type="money",
    mode="calculated",
    provides="credit_recapture_amount_farmworker_housing",
)
def part_ii_line_2a_fwhc_credit_recapture_amount(context):
    form_source = embedded("column (a) x column (b)")
    instr_source = instruction(
        "ca.source_documents.2025_3540_instructions.section_0003",
        "Column (c) – Include the recaptured amount from Part II, column (c),\nfor each credit on your California tax return or schedule as follows:",
    )
    total_claimed = field(
        context,
        "ca.source_documents.2025_3540.page_1.field_42",
        type="money",
    )
    proration_pct = field(
        context,
        "ca.source_documents.2025_3540.page_1.field_43",
        type="rate",
    )
    if total_claimed is None or proration_pct is None:
        return no_value(evidence=[form_source, instr_source])
    recapture_amount = round_dollars(total_claimed * proration_pct)
    return value(recapture_amount, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_45",
    type="money",
    mode="user_entry",
)
def part_ii_line_2b_environmental_tax_total_credit_claimed(context):
    total_claimed = fact(
        context,
        "credit_recapture_total_claimed_environmental_tax",
        type="money",
        label="Environmental Tax Credit (Code 218) total credit claimed for all years",
        description="Total Environmental Tax Credit (Code 218) claimed for all years on property subject to recapture.",
    )
    form_source = embedded("Total credit claimed for all years")
    instr_source = instruction(
        "ca.source_documents.2025_3540_instructions.section_0003",
        "Credit 218 – Environmental Tax Credit\nIf the facility used to produce ultra low sulfur diesel fuel, is sold,\ntransferred, or otherwise disposed of within five years of the taxable year\nduring which the credit was first claimed, the previously allowed credit\nmust be recaptured in the disposition year. The total credit claimed is\nmultiplied by a fraction. The numerator is the remaining term of five\nyears and the denominator is five.",
    )
    if total_claimed is None:
        return no_value(evidence=[form_source, instr_source])
    return value(total_claimed, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_46",
    type="rate",
    mode="calculated",
    provides="credit_recapture_proration_percentage_environmental_tax",
)
def part_ii_line_2b_environmental_tax_proration_percentage(context):
    form_source = embedded("Remaining term of 5 years ÷ 5 years")
    format_source = embedded("___.___ ___ ___ ___")
    instr_source = instruction(
        "ca.source_documents.2025_3540_instructions.section_0003",
        "Credit 218 – Environmental Tax Credit\nIf the facility used to produce ultra low sulfur diesel fuel, is sold,\ntransferred, or otherwise disposed of within five years of the taxable year\nduring which the credit was first claimed, the previously allowed credit\nmust be recaptured in the disposition year. The total credit claimed is\nmultiplied by a fraction. The numerator is the remaining term of five\nyears and the denominator is five.",
    )
    total_claimed = field(
        context,
        "ca.source_documents.2025_3540.page_1.field_45",
        type="money",
    )
    if total_claimed is None:
        return no_value(evidence=[form_source, format_source, instr_source])
    remaining_term_years = fact(
        context,
        "environmental_tax_credit_remaining_term_years",
        type="whole_number",
        label="Remaining term of 5-year period (in years)",
        description="Remaining number of years in the 5-year recapture period for the Environmental Tax Credit facility.",
    )
    if remaining_term_years is None:
        return no_value(evidence=[form_source, format_source, instr_source])
    proration = remaining_term_years / 5
    clamped = min(1, max(0, proration))
    result = round_rate(clamped, 4)
    return value(result, evidence=[form_source, format_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3540.page_1.field_47",
    type="money",
    mode="calculated",
    provides="credit_recapture_amount_environmental_tax",
)
def part_ii_line_2b_environmental_tax_credit_recapture_amount(context):
    form_source = embedded("column (a) x column (b)")
    instr_source = instruction(
        "ca.source_documents.2025_3540_instructions.section_0003",
        "Column (c) – Include the recaptured amount from Part II, column (c),\nfor each credit on your California tax return or schedule as follows:",
    )
    total_claimed = field(
        context,
        "ca.source_documents.2025_3540.page_1.field_45",
        type="money",
    )
    proration_pct = field(
        context,
        "ca.source_documents.2025_3540.page_1.field_46",
        type="rate",
    )
    if total_claimed is None or proration_pct is None:
        return no_value(evidence=[form_source, instr_source])
    recapture_amount = round_dollars(total_claimed * proration_pct)
    return value(recapture_amount, evidence=[form_source, instr_source])
