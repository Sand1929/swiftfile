@field_rule(target="ca.source_documents.2025_3804.page_1.field_1", type="text", mode="user_entry")
def electing_pte_business_name(context):
    name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Electing qualified pass-through entity business name as shown on the tax return.",
    )
    form_ev = embedded("Electing Qualified PTE Business name (as shown on tax return)")
    instr_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0006",
        "Enter the electing qualified PTE's business name as shown on the tax return, check the appropriate box, and enter a valid taxpayer identification number (TIN).",
    )
    if name is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(name, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_2", type="choice", mode="choice")
def electing_pte_id_type_fein(context):
    id_type = choice(
        context,
        "electing_pte_id_type",
        label="Electing qualified PTE identification number type",
        description="Type of valid taxpayer identification number for the electing qualified pass-through entity.",
        options={
            "fein": "FEIN",
            "ca_corp_no": "CA Corp no.",
            "ca_sos_file_no": "CA SOS file no.",
        },
    )
    form_ev = embedded("FEIN")
    instr_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0006",
        "Enter the electing qualified PTE's business name as shown on the tax return, check the appropriate box, and enter a valid taxpayer identification number (TIN).",
    )
    if id_type == "fein":
        return value("fein", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_3", type="choice", mode="choice")
def electing_pte_id_type_ca_corp_no(context):
    id_type = choice(
        context,
        "electing_pte_id_type",
        label="Electing qualified PTE identification number type",
        description="Type of valid taxpayer identification number for the electing qualified pass-through entity.",
        options={
            "fein": "FEIN",
            "ca_corp_no": "CA Corp no.",
            "ca_sos_file_no": "CA SOS file no.",
        },
    )
    form_ev = embedded("CA Corp no.")
    instr_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0006",
        "Enter the electing qualified PTE's business name as shown on the tax return, check the appropriate box, and enter a valid taxpayer identification number (TIN).",
    )
    if id_type == "ca_corp_no":
        return value("ca_corp_no", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_4", type="choice", mode="choice")
def electing_pte_id_type_ca_sos_file_no(context):
    id_type = choice(
        context,
        "electing_pte_id_type",
        label="Electing qualified PTE identification number type",
        description="Type of valid taxpayer identification number for the electing qualified pass-through entity.",
        options={
            "fein": "FEIN",
            "ca_corp_no": "CA Corp no.",
            "ca_sos_file_no": "CA SOS file no.",
        },
    )
    form_ev = embedded("CA SOS file no.")
    instr_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0006",
        "Enter the electing qualified PTE's business name as shown on the tax return, check the appropriate box, and enter a valid taxpayer identification number (TIN).",
    )
    if id_type == "ca_sos_file_no":
        return value("ca_sos_file_no", evidence=[form_ev, instr_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_5", type="text", mode="calculated", provides="electing_pte_id_number")
def electing_pte_id_number(context):
    fein_ev = embedded("FEIN")
    corp_ev = embedded("CA Corp no.")
    sos_ev = embedded("CA SOS file no.")
    instr_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0006",
        "Enter the electing qualified PTE's business name as shown on the tax return, check the appropriate box, and enter a valid taxpayer identification number (TIN).",
    )
    tin_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0006",
        "The following are acceptable TINs: federal employer identification number (FEIN); California corporation number (CA Corp no.); or California Secretary of State (CA SOS) file number. Failure to provide a valid TIN will result in the denial of the elective tax credit.",
    )
    id_type = choice(
        context,
        "electing_pte_id_type",
        label="Electing qualified PTE identification number type",
        description="Type of valid taxpayer identification number for the electing qualified pass-through entity.",
        options={
            "fein": "FEIN",
            "ca_corp_no": "CA Corp no.",
            "ca_sos_file_no": "CA SOS file no.",
        },
    )
    if id_type == "fein":
        tin = fact(context, "fein", type="text", label="FEIN")
    elif id_type == "ca_sos_file_no":
        tin = fact(context, "ca_sos_file_number", type="text", label="CA SOS file number")
    elif id_type == "ca_corp_no":
        tin = fact(context, "ca_corp_number", type="text", label="CA Corp no.")
    else:
        return no_value(evidence=[fein_ev, corp_ev, sos_ev, instr_ev, tin_ev])
    if tin is None or tin == "":
        return no_value(evidence=[fein_ev, corp_ev, sos_ev, instr_ev, tin_ev])
    return value(tin, evidence=[fein_ev, corp_ev, sos_ev, instr_ev, tin_ev])

@field_rule(target="ca.source_documents.2025_3804.page_1.field_6", type="money", mode="calculated",
            provides="total_qualified_net_income")
def total_qualified_net_income_line_1(context):
    form_text = embedded("Total qualified net income from all qualified taxpayers (combine all box a amounts from the Schedule")
    line_rule = instruction(
        "ca.source_documents.2025_3804_instructions.section_0007",
        "Line 1 – Enter the total QNI from all consenting qualified taxpayers by combining all box a amounts from Part II, Schedule of Qualified Taxpayers, on Side 1, Side 2, and from any additional pages of the Schedule of Qualified Taxpayers.",
    )
    negative_rule = instruction(
        "ca.source_documents.2025_3804_instructions.section_0005",
        "A taxpayer with negative income could never be included in the QNI of the entity.",
    )
    zero = dollars(0)
    r1 = field(context, "ca.source_documents.2025_3804.page_1.field_14", type="money", blank="zero")
    r2 = field(context, "ca.source_documents.2025_3804.page_1.field_22", type="money", blank="zero")
    r3 = field(context, "ca.source_documents.2025_3804.page_1.field_30", type="money", blank="zero")
    r4 = field(context, "ca.source_documents.2025_3804.page_1.field_38", type="money", blank="zero")
    r5 = field(context, "ca.source_documents.2025_3804.page_1.field_46", type="money", blank="zero")
    r6 = field(context, "ca.source_documents.2025_3804.page_1.field_54", type="money", blank="zero")
    r7 = field(context, "ca.source_documents.2025_3804.page_1.field_62", type="money", blank="zero")
    r8 = field(context, "ca.source_documents.2025_3804.page_2.field_9", type="money", blank="zero")
    r9 = field(context, "ca.source_documents.2025_3804.page_2.field_17", type="money", blank="zero")
    r10 = field(context, "ca.source_documents.2025_3804.page_2.field_25", type="money", blank="zero")
    r11 = field(context, "ca.source_documents.2025_3804.page_2.field_33", type="money", blank="zero")
    r12 = field(context, "ca.source_documents.2025_3804.page_2.field_41", type="money", blank="zero")
    r13 = field(context, "ca.source_documents.2025_3804.page_2.field_49", type="money", blank="zero")
    r14 = field(context, "ca.source_documents.2025_3804.page_2.field_57", type="money", blank="zero")
    r15 = field(context, "ca.source_documents.2025_3804.page_2.field_65", type="money", blank="zero")
    r16 = field(context, "ca.source_documents.2025_3804.page_2.field_73", type="money", blank="zero")
    total = sum([
        max(r1, zero), max(r2, zero), max(r3, zero), max(r4, zero),
        max(r5, zero), max(r6, zero), max(r7, zero), max(r8, zero),
        max(r9, zero), max(r10, zero), max(r11, zero), max(r12, zero),
        max(r13, zero), max(r14, zero), max(r15, zero), max(r16, zero),
    ])
    additional = fact(
        context,
        "additional_pages_qualified_net_income_total",
        type="money",
        label="Total box a amounts from additional pages of the Schedule of Qualified Taxpayers",
        description="Sum of the box a amounts (qualified net income) for qualified taxpayers reported on additional copies of the Form FTB 3804 Schedule of Qualified Taxpayers beyond the 16 rows on Sides 1 and 2. Enter 0 if none.",
    )
    if additional is not None:
        if additional > zero:
            total = total + additional
    return value(total, evidence=[form_text, line_rule, negative_rule])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_7", type="money", mode="calculated",
            provides="total_elective_tax")
def total_elective_tax_line_3(context):
    form_text = embedded("Multiply line 1 by line 2. This is the total amount of elective tax. Enter the result here and on Form 100S, line 29;")
    if fact(context, "pte_tax_year_includes_june_15", type="boolean", label="Tax year includes June 15"):
        if not fact(context, "pte_made_required_june_15_prepayment", type="boolean", label="Required timely June 15 prepayment made"):
            return no_value(evidence=[form_text])
    line_3_rule = instruction(
        "ca.source_documents.2025_3804_instructions.section_0007",
        "Line 3 – Calculate the total amount of elective tax by multiplying line 1 by line 2.",
    )
    rate_rule = instruction(
        "ca.source_documents.2025_3804_instructions.section_0007",
        "Line 2 – The elective tax rate is 9.3%.",
    )
    rounding_rule = instruction(
        "ca.source_documents.2025_3804_instructions.section_0003",
        "Round Cents to Dollars – Round cents to the nearest whole dollar.",
    )
    line_1 = field(context, "ca.source_documents.2025_3804.page_1.field_6", type="money")
    if line_1 is None:
        return no_value(evidence=[form_text, line_3_rule])
    tax = round_dollars(line_1 * 0.093)
    return value(tax, evidence=[form_text, line_3_rule, rate_rule, rounding_rule])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_8', type='text', mode='user_entry')
def qualified_taxpayer_1_first_name(context):
    ev = [embedded('Part II, Line 1. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    name = fact(context, 'qualified_taxpayer_first_name.qualified_taxpayer_1', type='text', label='Qualified taxpayer 1 first name', description="First name of the first consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded('Part II, Line 1. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(name, evidence=[embedded('Part II, Line 1. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_9', type='text', mode='user_entry')
def qualified_taxpayer_1_middle_initial(context):
    ev = [embedded('Line 1. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    initial = fact(context, 'qualified_taxpayer_middle_initial.qualified_taxpayer_1', type='text', label='Qualified taxpayer 1 middle initial')
    if initial is None:
        return no_value(evidence=[embedded('Line 1. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(initial, evidence=[embedded('Line 1. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_10', type='text', mode='user_entry')
def qualified_taxpayer_1_last_name(context):
    ev = [embedded('Line 1. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    name = fact(context, 'qualified_taxpayer_last_name.qualified_taxpayer_1', type='text', label='Qualified taxpayer 1 last name', description="Last name of the first consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded('Line 1. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(name, evidence=[embedded('Line 1. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_11', type='choice', mode='choice')
def qualified_taxpayer_1_id_type_ssn_or_itin(context):
    ev = [embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    selected = choice(context, 'qualified_taxpayer_id_type.qualified_taxpayer_1', label='Qualified taxpayer 1 ID type', options={'ssn_or_itin': 'SSN or ITIN', 'fein': 'FEIN'})
    if selected == 'ssn_or_itin':
        return value('ssn_or_itin', evidence=[embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return no_value(evidence=[embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_12', type='choice', mode='choice')
def qualified_taxpayer_1_id_type_fein(context):
    ev = [embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    selected = choice(context, 'qualified_taxpayer_id_type.qualified_taxpayer_1', label='Qualified taxpayer 1 ID type', options={'ssn_or_itin': 'SSN or ITIN', 'fein': 'FEIN'})
    if selected == 'fein':
        return value('fein', evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return no_value(evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_13', type='text', mode='user_entry')
def qualified_taxpayer_1_id_number(context):
    ev = [embedded('Line 1. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    id_num = fact(context, 'qualified_taxpayer_id_number.qualified_taxpayer_1', type='text', label='Qualified taxpayer 1 SSN, ITIN, or FEIN')
    if id_num is None:
        return no_value(evidence=[embedded('Line 1. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(id_num, evidence=[embedded('Line 1. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_14', type='money', mode='user_entry')
def qualified_taxpayer_1_qualified_net_income(context):
    ev = [embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")]
    amount = fact(context, 'qualified_taxpayer_qualified_net_income.qualified_taxpayer_1', type='money', label='Qualified taxpayer 1 share of qualified net income', description="Qualified taxpayer 1's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_15', type='money', mode='calculated', provides='qualified_taxpayer_elective_tax_credit_row_1')
def qualified_taxpayer_1_elective_tax_credit(context):
    form_text = embedded('b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).')
    calc_rule = instruction('ca.source_documents.2025_3804_instructions.section_0008', "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction('ca.source_documents.2025_3804_instructions.section_0005', 'A taxpayer with negative income could never be included in the QNI of the entity.')
    rounding_rule = instruction('ca.source_documents.2025_3804_instructions.section_0003', 'Round Cents to Dollars – Round cents to the nearest whole dollar.')
    box_a = field(context, 'ca.source_documents.2025_3804.page_1.field_14', type='money')
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_16', type='text', mode='user_entry')
def qualified_taxpayer_2_first_name(context):
    ev = [embedded('Line 2. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    name = fact(context, 'qualified_taxpayer_first_name.qualified_taxpayer_2', type='text', label='Qualified taxpayer 2 first name', description="First name of the second consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded('Line 2. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(name, evidence=[embedded('Line 2. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_17', type='text', mode='user_entry')
def qualified_taxpayer_2_middle_initial(context):
    ev = [embedded('Line 2. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    initial = fact(context, 'qualified_taxpayer_middle_initial.qualified_taxpayer_2', type='text', label='Qualified taxpayer 2 middle initial')
    if initial is None:
        return no_value(evidence=[embedded('Line 2. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(initial, evidence=[embedded('Line 2. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_18', type='text', mode='user_entry')
def qualified_taxpayer_2_last_name(context):
    ev = [embedded('Line 2. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    name = fact(context, 'qualified_taxpayer_last_name.qualified_taxpayer_2', type='text', label='Qualified taxpayer 2 last name', description="Last name of the second consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded('Line 2. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(name, evidence=[embedded('Line 2. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_19', type='choice', mode='choice')
def qualified_taxpayer_2_id_type_ssn_or_itin(context):
    ev = [embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    selected = choice(context, 'qualified_taxpayer_id_type.qualified_taxpayer_2', label='Qualified taxpayer 2 ID type', options={'ssn_or_itin': 'SSN or ITIN', 'fein': 'FEIN'})
    if selected == 'ssn_or_itin':
        return value('ssn_or_itin', evidence=[embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return no_value(evidence=[embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_20', type='choice', mode='choice')
def qualified_taxpayer_2_id_type_fein(context):
    ev = [embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    selected = choice(context, 'qualified_taxpayer_id_type.qualified_taxpayer_2', label='Qualified taxpayer 2 ID type', options={'ssn_or_itin': 'SSN or ITIN', 'fein': 'FEIN'})
    if selected == 'fein':
        return value('fein', evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return no_value(evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_21', type='text', mode='user_entry')
def qualified_taxpayer_2_id_number(context):
    ev = [embedded('Line 2. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    id_num = fact(context, 'qualified_taxpayer_id_number.qualified_taxpayer_2', type='text', label='Qualified taxpayer 2 SSN, ITIN, or FEIN')
    if id_num is None:
        return no_value(evidence=[embedded('Line 2. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(id_num, evidence=[embedded('Line 2. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_22', type='money', mode='user_entry')
def qualified_taxpayer_2_qualified_net_income(context):
    ev = [embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")]
    amount = fact(context, 'qualified_taxpayer_qualified_net_income.qualified_taxpayer_2', type='money', label='Qualified taxpayer 2 share of qualified net income', description="Qualified taxpayer 2's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_23', type='money', mode='calculated', provides='qualified_taxpayer_elective_tax_credit_row_2')
def qualified_taxpayer_2_elective_tax_credit(context):
    form_text = embedded('b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).')
    calc_rule = instruction('ca.source_documents.2025_3804_instructions.section_0008', "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction('ca.source_documents.2025_3804_instructions.section_0005', 'A taxpayer with negative income could never be included in the QNI of the entity.')
    rounding_rule = instruction('ca.source_documents.2025_3804_instructions.section_0003', 'Round Cents to Dollars – Round cents to the nearest whole dollar.')
    box_a = field(context, 'ca.source_documents.2025_3804.page_1.field_22', type='money')
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_24', type='text', mode='user_entry')
def qualified_taxpayer_3_first_name(context):
    ev = [embedded('Line 3. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    name = fact(context, 'qualified_taxpayer_first_name.qualified_taxpayer_3', type='text', label='Qualified taxpayer 3 first name', description="First name of the third consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded('Line 3. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(name, evidence=[embedded('Line 3. First name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_25', type='text', mode='user_entry')
def qualified_taxpayer_3_middle_initial(context):
    ev = [embedded('Line 3. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    initial = fact(context, 'qualified_taxpayer_middle_initial.qualified_taxpayer_3', type='text', label='Qualified taxpayer 3 middle initial')
    if initial is None:
        return no_value(evidence=[embedded('Line 3. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(initial, evidence=[embedded('Line 3. Initial.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_26', type='text', mode='user_entry')
def qualified_taxpayer_3_last_name(context):
    ev = [embedded('Line 3. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    name = fact(context, 'qualified_taxpayer_last_name.qualified_taxpayer_3', type='text', label='Qualified taxpayer 3 last name', description="Last name of the third consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded('Line 3. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(name, evidence=[embedded('Line 3. Last name.'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_27', type='choice', mode='choice')
def qualified_taxpayer_3_id_type_ssn_or_itin(context):
    ev = [embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    selected = choice(context, 'qualified_taxpayer_id_type.qualified_taxpayer_3', label='Qualified taxpayer 3 ID type', options={'ssn_or_itin': 'SSN or ITIN', 'fein': 'FEIN'})
    if selected == 'ssn_or_itin':
        return value('ssn_or_itin', evidence=[embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return no_value(evidence=[embedded('SSN or ITIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_28', type='choice', mode='choice')
def qualified_taxpayer_3_id_type_fein(context):
    ev = [embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    selected = choice(context, 'qualified_taxpayer_id_type.qualified_taxpayer_3', label='Qualified taxpayer 3 ID type', options={'ssn_or_itin': 'SSN or ITIN', 'fein': 'FEIN'})
    if selected == 'fein':
        return value('fein', evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return no_value(evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_29', type='text', mode='user_entry')
def qualified_taxpayer_3_id_number(context):
    ev = [embedded('Line 3. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')]
    id_num = fact(context, 'qualified_taxpayer_id_number.qualified_taxpayer_3', type='text', label='Qualified taxpayer 3 SSN, ITIN, or FEIN')
    if id_num is None:
        return no_value(evidence=[embedded('Line 3. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])
    return value(id_num, evidence=[embedded('Line 3. S S N or I T I N, F E I N (9 digits).'), instruction('ca.source_documents.2025_3804_instructions.section_0008', 'Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.')])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_30', type='money', mode='user_entry')
def qualified_taxpayer_3_qualified_net_income(context):
    ev = [embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")]
    amount = fact(context, 'qualified_taxpayer_qualified_net_income.qualified_taxpayer_3', type='money', label='Qualified taxpayer 3 share of qualified net income', description="Qualified taxpayer 3's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded('a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income'), instruction('ca.source_documents.2025_3804_instructions.section_0008', "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])

@field_rule(target='ca.source_documents.2025_3804.page_1.field_31', type='money', mode='calculated', provides='qualified_taxpayer_elective_tax_credit_row_3')
def qualified_taxpayer_3_elective_tax_credit(context):
    form_text = embedded('b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).')
    calc_rule = instruction('ca.source_documents.2025_3804_instructions.section_0008', "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction('ca.source_documents.2025_3804_instructions.section_0005', 'A taxpayer with negative income could never be included in the QNI of the entity.')
    rounding_rule = instruction('ca.source_documents.2025_3804_instructions.section_0003', 'Round Cents to Dollars – Round cents to the nearest whole dollar.')
    box_a = field(context, 'ca.source_documents.2025_3804.page_1.field_30', type='money')
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_1.field_32", type="text", mode="user_entry")
def qualified_taxpayer_4_first_name(context):
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_4", type="text", label="Qualified taxpayer 4 first name", description="First name of the fourth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 4. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 4. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_33", type="text", mode="user_entry")
def qualified_taxpayer_4_middle_initial(context):
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_4", type="text", label="Qualified taxpayer 4 middle initial")
    if initial is None:
        return no_value(evidence=[embedded("Line 4. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(initial, evidence=[embedded("Line 4. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_34", type="text", mode="user_entry")
def qualified_taxpayer_4_last_name(context):
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_4", type="text", label="Qualified taxpayer 4 last name", description="Last name of the fourth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 4. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 4. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_35", type="choice", mode="choice")
def qualified_taxpayer_4_id_type_ssn_or_itin(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_4", label="Qualified taxpayer 4 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_36", type="choice", mode="choice")
def qualified_taxpayer_4_id_type_fein(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_4", label="Qualified taxpayer 4 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_37", type="text", mode="user_entry")
def qualified_taxpayer_4_id_number(context):
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_4", type="text", label="Qualified taxpayer 4 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[embedded("Line 4. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(id_num, evidence=[embedded("Line 4. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_38", type="money", mode="user_entry")
def qualified_taxpayer_4_qualified_net_income(context):
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_4", type="money", label="Qualified taxpayer 4 share of qualified net income", description="Qualified taxpayer 4's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_39", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_4")
def qualified_taxpayer_4_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_1.field_38", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_1.field_40", type="text", mode="user_entry")
def qualified_taxpayer_5_first_name(context):
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_5", type="text", label="Qualified taxpayer 5 first name", description="First name of the fifth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 5. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 5. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_41", type="text", mode="user_entry")
def qualified_taxpayer_5_middle_initial(context):
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_5", type="text", label="Qualified taxpayer 5 middle initial")
    if initial is None:
        return no_value(evidence=[embedded("Line 5. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(initial, evidence=[embedded("Line 5. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_42", type="text", mode="user_entry")
def qualified_taxpayer_5_last_name(context):
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_5", type="text", label="Qualified taxpayer 5 last name", description="Last name of the fifth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 5. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 5. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_43", type="choice", mode="choice")
def qualified_taxpayer_5_id_type_ssn_or_itin(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_5", label="Qualified taxpayer 5 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_44", type="choice", mode="choice")
def qualified_taxpayer_5_id_type_fein(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_5", label="Qualified taxpayer 5 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_45", type="text", mode="user_entry")
def qualified_taxpayer_5_id_number(context):
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_5", type="text", label="Qualified taxpayer 5 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[embedded("Line 5. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(id_num, evidence=[embedded("Line 5. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_46", type="money", mode="user_entry")
def qualified_taxpayer_5_qualified_net_income(context):
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_5", type="money", label="Qualified taxpayer 5 share of qualified net income", description="Qualified taxpayer 5's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_47", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_5")
def qualified_taxpayer_5_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_1.field_46", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_1.field_48", type="text", mode="user_entry")
def qualified_taxpayer_6_first_name(context):
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_6", type="text", label="Qualified taxpayer 6 first name", description="First name of the sixth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 6. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 6. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_49", type="text", mode="user_entry")
def qualified_taxpayer_6_middle_initial(context):
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_6", type="text", label="Qualified taxpayer 6 middle initial")
    if initial is None:
        return no_value(evidence=[embedded("Line 6. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(initial, evidence=[embedded("Line 6. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_50", type="text", mode="user_entry")
def qualified_taxpayer_6_last_name(context):
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_6", type="text", label="Qualified taxpayer 6 last name", description="Last name of the sixth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 6. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 6. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_51", type="choice", mode="choice")
def qualified_taxpayer_6_id_type_ssn_or_itin(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_6", label="Qualified taxpayer 6 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_52", type="choice", mode="choice")
def qualified_taxpayer_6_id_type_fein(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_6", label="Qualified taxpayer 6 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_53", type="text", mode="user_entry")
def qualified_taxpayer_6_id_number(context):
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_6", type="text", label="Qualified taxpayer 6 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[embedded("Line 6. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(id_num, evidence=[embedded("Line 6. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_54", type="money", mode="user_entry")
def qualified_taxpayer_6_qualified_net_income(context):
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_6", type="money", label="Qualified taxpayer 6 share of qualified net income", description="Qualified taxpayer 6's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_55", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_6")
def qualified_taxpayer_6_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_1.field_54", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_1.field_56", type="text", mode="user_entry")
def qualified_taxpayer_7_first_name(context):
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_7", type="text", label="Qualified taxpayer 7 first name", description="First name of the seventh consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 7. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 7. First name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_57", type="text", mode="user_entry")
def qualified_taxpayer_7_middle_initial(context):
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_7", type="text", label="Qualified taxpayer 7 middle initial")
    if initial is None:
        return no_value(evidence=[embedded("Line 7. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(initial, evidence=[embedded("Line 7. Initial."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_58", type="text", mode="user_entry")
def qualified_taxpayer_7_last_name(context):
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_7", type="text", label="Qualified taxpayer 7 last name", description="Last name of the seventh consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[embedded("Line 7. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(name, evidence=[embedded("Line 7. Last name."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_59", type="choice", mode="choice")
def qualified_taxpayer_7_id_type_ssn_or_itin(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_7", label="Qualified taxpayer 7 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("SSN or ITIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_60", type="choice", mode="choice")
def qualified_taxpayer_7_id_type_fein(context):
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_7", label="Qualified taxpayer 7 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return no_value(evidence=[embedded("FEIN"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_61", type="text", mode="user_entry")
def qualified_taxpayer_7_id_number(context):
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_7", type="text", label="Qualified taxpayer 7 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[embedded("Line 7. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])
    return value(id_num, evidence=[embedded("Line 7. S S N or I T I N, F E I N (9 digits)."), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_62", type="money", mode="user_entry")
def qualified_taxpayer_7_qualified_net_income(context):
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_7", type="money", label="Qualified taxpayer 7 share of qualified net income", description="Qualified taxpayer 7's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])
    return value(amount, evidence=[embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income"), instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")])


@field_rule(target="ca.source_documents.2025_3804.page_1.field_63", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_7")
def qualified_taxpayer_7_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_1.field_62", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(
    target="ca.source_documents.2025_3804.page_2.field_1",
    type="text",
    mode="copied",
)
def side_2_electing_pte_name(context):
    name = fact(
        context,
        "llc_name",
        type="text",
        label="Limited liability company name",
        description="Electing qualified PTE business name as shown on the tax return.",
    )
    form_ev = embedded("Electing Qualified PTE Name:")
    inst_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0008",
        "Enter the electing qualified PTE’s name and electing qualified PTE's ID number at the top of each additional page.",
    )
    if name is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(name, evidence=[form_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3804.page_2.field_2",
    type="text",
    mode="copied",
)
def side_2_electing_pte_id_number(context):
    id_number = field(
        context,
        "ca.source_documents.2025_3804.page_1.field_5",
        type="text",
    )
    form_ev = embedded("Electing Qualified PTE ID Number:")
    inst_ev = instruction(
        "ca.source_documents.2025_3804_instructions.section_0008",
        "Enter the electing qualified PTE’s name and electing qualified PTE's ID number at the top of each additional page.",
    )
    if id_number is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(id_number, evidence=[form_ev, inst_ev])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_3", type="text", mode="user_entry")
def qualified_taxpayer_8_first_name(context):
    ev_form = embedded("Line 8. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_8", type="text", label="Qualified taxpayer 8 first name", description="First name of the eighth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_4", type="text", mode="user_entry")
def qualified_taxpayer_8_middle_initial(context):
    ev_form = embedded("Line 8. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_8", type="text", label="Qualified taxpayer 8 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_5", type="text", mode="user_entry")
def qualified_taxpayer_8_last_name(context):
    ev_form = embedded("Line 8. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_8", type="text", label="Qualified taxpayer 8 last name", description="Last name of the eighth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_6", type="choice", mode="choice")
def qualified_taxpayer_8_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_8", label="Qualified taxpayer 8 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_7", type="choice", mode="choice")
def qualified_taxpayer_8_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_8", label="Qualified taxpayer 8 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_8", type="text", mode="user_entry")
def qualified_taxpayer_8_id_number(context):
    ev_form = embedded("Line 8. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_8", type="text", label="Qualified taxpayer 8 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_9", type="money", mode="user_entry")
def qualified_taxpayer_8_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_8", type="money", label="Qualified taxpayer 8 share of qualified net income", description="Qualified taxpayer 8's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_10", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_8")
def qualified_taxpayer_8_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_9", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_11", type="text", mode="user_entry")
def qualified_taxpayer_9_first_name(context):
    ev_form = embedded("Line 9. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_9", type="text", label="Qualified taxpayer 9 first name", description="First name of the ninth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_12", type="text", mode="user_entry")
def qualified_taxpayer_9_middle_initial(context):
    ev_form = embedded("Line 9. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_9", type="text", label="Qualified taxpayer 9 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_13", type="text", mode="user_entry")
def qualified_taxpayer_9_last_name(context):
    ev_form = embedded("Line 9. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_9", type="text", label="Qualified taxpayer 9 last name", description="Last name of the ninth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_14", type="choice", mode="choice")
def qualified_taxpayer_9_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_9", label="Qualified taxpayer 9 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_15", type="choice", mode="choice")
def qualified_taxpayer_9_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_9", label="Qualified taxpayer 9 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_16", type="text", mode="user_entry")
def qualified_taxpayer_9_id_number(context):
    ev_form = embedded("Line 9. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_9", type="text", label="Qualified taxpayer 9 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_17", type="money", mode="user_entry")
def qualified_taxpayer_9_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_9", type="money", label="Qualified taxpayer 9 share of qualified net income", description="Qualified taxpayer 9's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_18", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_9")
def qualified_taxpayer_9_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_17", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_19", type="text", mode="user_entry")
def qualified_taxpayer_10_first_name(context):
    ev_form = embedded("Line 10. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_10", type="text", label="Qualified taxpayer 10 first name", description="First name of the tenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_20", type="text", mode="user_entry")
def qualified_taxpayer_10_middle_initial(context):
    ev_form = embedded("Line 10. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_10", type="text", label="Qualified taxpayer 10 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_21", type="text", mode="user_entry")
def qualified_taxpayer_10_last_name(context):
    ev_form = embedded("Line 10. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_10", type="text", label="Qualified taxpayer 10 last name", description="Last name of the tenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_22", type="choice", mode="choice")
def qualified_taxpayer_10_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_10", label="Qualified taxpayer 10 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_23", type="choice", mode="choice")
def qualified_taxpayer_10_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_10", label="Qualified taxpayer 10 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_24", type="text", mode="user_entry")
def qualified_taxpayer_10_id_number(context):
    ev_form = embedded("Line 10. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_10", type="text", label="Qualified taxpayer 10 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_25", type="money", mode="user_entry")
def qualified_taxpayer_10_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_10", type="money", label="Qualified taxpayer 10 share of qualified net income", description="Qualified taxpayer 10's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_26", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_10")
def qualified_taxpayer_10_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_25", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_27", type="text", mode="user_entry")
def qualified_taxpayer_11_first_name(context):
    ev_form = embedded("Line 11. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_11", type="text", label="Qualified taxpayer 11 first name", description="First name of the eleventh consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_28", type="text", mode="user_entry")
def qualified_taxpayer_11_middle_initial(context):
    ev_form = embedded("Line 11. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_11", type="text", label="Qualified taxpayer 11 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_29", type="text", mode="user_entry")
def qualified_taxpayer_11_last_name(context):
    ev_form = embedded("Line 11. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_11", type="text", label="Qualified taxpayer 11 last name", description="Last name of the eleventh consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_30", type="choice", mode="choice")
def qualified_taxpayer_11_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_11", label="Qualified taxpayer 11 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_31", type="choice", mode="choice")
def qualified_taxpayer_11_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_11", label="Qualified taxpayer 11 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_32", type="text", mode="user_entry")
def qualified_taxpayer_11_id_number(context):
    ev_form = embedded("Line 11. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_11", type="text", label="Qualified taxpayer 11 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_33", type="money", mode="user_entry")
def qualified_taxpayer_11_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_11", type="money", label="Qualified taxpayer 11 share of qualified net income", description="Qualified taxpayer 11's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_34", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_11")
def qualified_taxpayer_11_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_33", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_35", type="text", mode="user_entry")
def qualified_taxpayer_12_first_name(context):
    ev_form = embedded("Line 12. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_12", type="text", label="Qualified taxpayer 12 first name", description="First name of the twelfth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_36", type="text", mode="user_entry")
def qualified_taxpayer_12_middle_initial(context):
    ev_form = embedded("Line 12. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_12", type="text", label="Qualified taxpayer 12 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_37", type="text", mode="user_entry")
def qualified_taxpayer_12_last_name(context):
    ev_form = embedded("Line 12. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_12", type="text", label="Qualified taxpayer 12 last name", description="Last name of the twelfth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_38", type="choice", mode="choice")
def qualified_taxpayer_12_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_12", label="Qualified taxpayer 12 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_39", type="choice", mode="choice")
def qualified_taxpayer_12_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_12", label="Qualified taxpayer 12 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_40", type="text", mode="user_entry")
def qualified_taxpayer_12_id_number(context):
    ev_form = embedded("Line 12. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_12", type="text", label="Qualified taxpayer 12 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_41", type="money", mode="user_entry")
def qualified_taxpayer_12_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_12", type="money", label="Qualified taxpayer 12 share of qualified net income", description="Qualified taxpayer 12's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_42", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_12")
def qualified_taxpayer_12_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_41", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_43", type="text", mode="user_entry")
def qualified_taxpayer_13_first_name(context):
    ev_form = embedded("Line 13. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_13", type="text", label="Qualified taxpayer 13 first name", description="First name of the thirteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_44", type="text", mode="user_entry")
def qualified_taxpayer_13_middle_initial(context):
    ev_form = embedded("Line 13. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_13", type="text", label="Qualified taxpayer 13 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_45", type="text", mode="user_entry")
def qualified_taxpayer_13_last_name(context):
    ev_form = embedded("Line 13. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_13", type="text", label="Qualified taxpayer 13 last name", description="Last name of the thirteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_46", type="choice", mode="choice")
def qualified_taxpayer_13_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_13", label="Qualified taxpayer 13 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_47", type="choice", mode="choice")
def qualified_taxpayer_13_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_13", label="Qualified taxpayer 13 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_48", type="text", mode="user_entry")
def qualified_taxpayer_13_id_number(context):
    ev_form = embedded("Line 13. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_13", type="text", label="Qualified taxpayer 13 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_49", type="money", mode="user_entry")
def qualified_taxpayer_13_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_13", type="money", label="Qualified taxpayer 13 share of qualified net income", description="Qualified taxpayer 13's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_50", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_13")
def qualified_taxpayer_13_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_49", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_51", type="text", mode="user_entry")
def qualified_taxpayer_14_first_name(context):
    ev_form = embedded("Line 14. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_14", type="text", label="Qualified taxpayer 14 first name", description="First name of the fourteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_52", type="text", mode="user_entry")
def qualified_taxpayer_14_middle_initial(context):
    ev_form = embedded("Line 14. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_14", type="text", label="Qualified taxpayer 14 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_53", type="text", mode="user_entry")
def qualified_taxpayer_14_last_name(context):
    ev_form = embedded("Line 14. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_14", type="text", label="Qualified taxpayer 14 last name", description="Last name of the fourteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_54", type="choice", mode="choice")
def qualified_taxpayer_14_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_14", label="Qualified taxpayer 14 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_55", type="choice", mode="choice")
def qualified_taxpayer_14_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_14", label="Qualified taxpayer 14 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_56", type="text", mode="user_entry")
def qualified_taxpayer_14_id_number(context):
    ev_form = embedded("Line 14. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_14", type="text", label="Qualified taxpayer 14 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_57", type="money", mode="user_entry")
def qualified_taxpayer_14_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_14", type="money", label="Qualified taxpayer 14 share of qualified net income", description="Qualified taxpayer 14's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_58", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_14")
def qualified_taxpayer_14_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_57", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_59", type="text", mode="user_entry")
def qualified_taxpayer_15_first_name(context):
    ev_form = embedded("Line 15. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_15", type="text", label="Qualified taxpayer 15 first name", description="First name of the fifteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_60", type="text", mode="user_entry")
def qualified_taxpayer_15_middle_initial(context):
    ev_form = embedded("Line 15. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_15", type="text", label="Qualified taxpayer 15 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_61", type="text", mode="user_entry")
def qualified_taxpayer_15_last_name(context):
    ev_form = embedded("Line 15. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_15", type="text", label="Qualified taxpayer 15 last name", description="Last name of the fifteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_62", type="choice", mode="choice")
def qualified_taxpayer_15_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_15", label="Qualified taxpayer 15 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_63", type="choice", mode="choice")
def qualified_taxpayer_15_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_15", label="Qualified taxpayer 15 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_64", type="text", mode="user_entry")
def qualified_taxpayer_15_id_number(context):
    ev_form = embedded("Line 15. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_15", type="text", label="Qualified taxpayer 15 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_65", type="money", mode="user_entry")
def qualified_taxpayer_15_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_15", type="money", label="Qualified taxpayer 15 share of qualified net income", description="Qualified taxpayer 15's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_66", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_15")
def qualified_taxpayer_15_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_65", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])

@field_rule(target="ca.source_documents.2025_3804.page_2.field_67", type="text", mode="user_entry")
def qualified_taxpayer_16_first_name(context):
    ev_form = embedded("Line 16. First name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_first_name.qualified_taxpayer_16", type="text", label="Qualified taxpayer 16 first name", description="First name of the sixteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_68", type="text", mode="user_entry")
def qualified_taxpayer_16_middle_initial(context):
    ev_form = embedded("Line 16. Initial.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    initial = fact(context, "qualified_taxpayer_middle_initial.qualified_taxpayer_16", type="text", label="Qualified taxpayer 16 middle initial")
    if initial is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(initial, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_69", type="text", mode="user_entry")
def qualified_taxpayer_16_last_name(context):
    ev_form = embedded("Line 16. Last name.")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    name = fact(context, "qualified_taxpayer_last_name.qualified_taxpayer_16", type="text", label="Qualified taxpayer 16 last name", description="Last name of the sixteenth consenting qualified taxpayer. For an estate or trust, enter the entity's name.")
    if name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_70", type="choice", mode="choice")
def qualified_taxpayer_16_id_type_ssn_or_itin(context):
    ev_form = embedded("SSN or ITIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_16", label="Qualified taxpayer 16 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_71", type="choice", mode="choice")
def qualified_taxpayer_16_id_type_fein(context):
    ev_form = embedded("FEIN")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    selected = choice(context, "qualified_taxpayer_id_type.qualified_taxpayer_16", label="Qualified taxpayer 16 ID type", options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"})
    if selected == "fein":
        return value("fein", evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_72", type="text", mode="user_entry")
def qualified_taxpayer_16_id_number(context):
    ev_form = embedded("Line 16. S S N or I T I N, F E I N (9 digits).")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Qualified Taxpayer Name and TIN – Enter information for each qualified taxpayer and check the appropriate box.")
    id_num = fact(context, "qualified_taxpayer_id_number.qualified_taxpayer_16", type="text", label="Qualified taxpayer 16 SSN, ITIN, or FEIN")
    if id_num is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(id_num, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_73", type="money", mode="user_entry")
def qualified_taxpayer_16_qualified_net_income(context):
    ev_form = embedded("a. Sum of pro-rata or distributive share and guaranteed payments included in qualified net income")
    ev_instr = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Sum of pro-rata or distributive share and guaranteed payments included in qualified net income – Enter the qualified taxpayer's pro-rata share or distributive share and guaranteed payments included in QNI.")
    amount = fact(context, "qualified_taxpayer_qualified_net_income.qualified_taxpayer_16", type="money", label="Qualified taxpayer 16 share of qualified net income", description="Qualified taxpayer 16's pro-rata or distributive share of income and guaranteed payments included in qualified net income.")
    if amount is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(target="ca.source_documents.2025_3804.page_2.field_74", type="money", mode="calculated",
            provides="qualified_taxpayer_elective_tax_credit_row_16")
def qualified_taxpayer_16_elective_tax_credit(context):
    form_text = embedded("b. Elective tax credit amount (Multiply box a by 9.3% and enter the result.).")
    calc_rule = instruction("ca.source_documents.2025_3804_instructions.section_0008", "Elective tax credit amount – Multiply the qualified taxpayer's pro-rata share or distributive share and guaranteed payments of QNI by the tax rate of 9.3% to calculate the qualified taxpayer's elective tax credit amount.")
    negative_rule = instruction("ca.source_documents.2025_3804_instructions.section_0005", "A taxpayer with negative income could never be included in the QNI of the entity.")
    rounding_rule = instruction("ca.source_documents.2025_3804_instructions.section_0003", "Round Cents to Dollars – Round cents to the nearest whole dollar.")
    box_a = field(context, "ca.source_documents.2025_3804.page_2.field_73", type="money")
    if box_a is None:
        return no_value(evidence=[form_text, calc_rule])
    if box_a <= dollars(0):
        return no_value(evidence=[form_text, calc_rule, negative_rule])
    credit = round_dollars(box_a * 0.093)
    return value(credit, evidence=[form_text, calc_rule, rounding_rule])
