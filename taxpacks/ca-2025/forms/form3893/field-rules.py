@field_rule(target='ca.source_documents.2025_3893.page_1.field_1', type='date', mode='user_entry')
def payment_1_fiscal_year_begin(context):
    begin_date = fact(context, 'fiscal_year_begin', type='date', label='Fiscal year beginning date', description='Beginning date (mm/dd/yyyy) for a fiscal year filer; leave blank for calendar year 2025.')
    ev = [embedded('For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.')]
    if begin_date is None:
        return no_value(evidence=[embedded('For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.')])
    return value(begin_date, evidence=[embedded('For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.')])

@field_rule(target='ca.source_documents.2025_3893.page_1.field_2', type='date', mode='user_entry')
def payment_1_fiscal_year_end(context):
    end_date = fact(context, 'fiscal_year_end', type='date', label='Fiscal year ending date', description='Ending date (mm/dd/yyyy) for a fiscal year filer; leave blank for calendar year 2025.')
    ev = [embedded('and ending (mm/dd/yyyy)'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.')]
    if end_date is None:
        return no_value(evidence=[embedded('and ending (mm/dd/yyyy)'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.')])
    return value(end_date, evidence=[embedded('and ending (mm/dd/yyyy)'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.')])

@field_rule(target='ca.source_documents.2025_3893.page_1.field_3', type='text', mode='user_entry')
def payment_1_ca_corp_number(context):
    corp_number = fact(context, 'ca_corp_number', type='text', label='California corporation number', description="Pass-through entity's California corporation number, if applicable.")
    ev = [embedded('California corporation number'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')]
    if corp_number is None:
        return no_value(evidence=[embedded('California corporation number'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')])
    return value(corp_number, evidence=[embedded('California corporation number'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')])

@field_rule(target='ca.source_documents.2025_3893.page_1.field_4', type='text', mode='user_entry')
def payment_1_fein(context):
    entity_fein = fact(context, 'fein', type='text', label='FEIN', description="Pass-through entity's 9-digit federal employer identification number (FEIN).")
    ev = [embedded('FEIN'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')]
    if entity_fein is None:
        return no_value(evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')])
    return value(entity_fein, evidence=[embedded('FEIN'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')])

@field_rule(target='ca.source_documents.2025_3893.page_1.field_5', type='text', mode='user_entry')
def payment_1_ca_sos_file_number(context):
    sos_file_number = fact(context, 'ca_sos_file_number', type='text', label='California Secretary of State file number', description="Pass-through entity's California Secretary of State (SOS) file number, if applicable.")
    ev = [embedded('California Secretary of State file number'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')]
    if sos_file_number is None:
        return no_value(evidence=[embedded('California Secretary of State file number'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')])
    return value(sos_file_number, evidence=[embedded('California Secretary of State file number'), instruction('ca.source_documents.2025_3893_instructions.section_0005', 'To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.')])

@field_rule(target="ca.source_documents.2025_3893.page_1.field_6", type="text", mode="user_entry")
def payment_1_pass_through_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Pass-Through entity name",
        description="Name of the pass-through entity (S corporation, partnership, or LLC).",
    )
    form_ref = embedded("Pass-Through entity name")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_name is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_name, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_7", type="choice", mode="choice")
def payment_1_form_100s(context):
    selected = choice(
        context,
        "payment_form_type.payment_1",
        label="Form type for Payment 1",
        description="Indicate which California return this Payment 1 PTE elective tax payment is for.",
        options={
            "100S": "Form 100S (California S Corporation Franchise or Income Tax Return)",
            "565": "Form 565 (Partnership Return of Income)",
            "568": "Form 568 (Limited Liability Company Return of Income)",
        },
    )
    form_ref = embedded("This payment is for Form:")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Check only one box to indicate if the PTE elective tax payment is for Form\n100S, California S Corporation Franchise or Income Tax Return, Form 565,\nPartnership Return of Income, or Form 568, Limited Liability Company\nReturn of Income.",
    )
    if selected == "100S":
        return value("100S", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_8", type="choice", mode="choice")
def payment_1_form_565(context):
    selected = choice(
        context,
        "payment_form_type.payment_1",
        label="Form type for Payment 1",
        description="Indicate which California return this Payment 1 PTE elective tax payment is for.",
        options={
            "100S": "Form 100S (California S Corporation Franchise or Income Tax Return)",
            "565": "Form 565 (Partnership Return of Income)",
            "568": "Form 568 (Limited Liability Company Return of Income)",
        },
    )
    form_ref = embedded("This payment is for Form:")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Check only one box to indicate if the PTE elective tax payment is for Form\n100S, California S Corporation Franchise or Income Tax Return, Form 565,\nPartnership Return of Income, or Form 568, Limited Liability Company\nReturn of Income.",
    )
    if selected == "565":
        return value("565", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_9", type="choice", mode="choice")
def payment_1_form_568(context):
    selected = choice(
        context,
        "payment_form_type.payment_1",
        label="Form type for Payment 1",
        description="Indicate which California return this Payment 1 PTE elective tax payment is for.",
        options={
            "100S": "Form 100S (California S Corporation Franchise or Income Tax Return)",
            "565": "Form 565 (Partnership Return of Income)",
            "568": "Form 568 (Limited Liability Company Return of Income)",
        },
    )
    form_ref = embedded("This payment is for Form:")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Check only one box to indicate if the PTE elective tax payment is for Form\n100S, California S Corporation Franchise or Income Tax Return, Form 565,\nPartnership Return of Income, or Form 568, Limited Liability Company\nReturn of Income.",
    )
    if selected == "568":
        return value("568", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_10", type="text", mode="user_entry")
def payment_1_street_address(context):
    address = fact(
        context,
        "street_address",
        type="text",
        label="Address (suite, room, or PMB no.)",
        description="Street address of the pass-through entity, including suite, room, or PMB number.",
    )
    form_ref = embedded("Address (suite, room, or PMB no.)")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0006",
        "Include the PMB in the address field. Write “PMB” first, then the box\nnumber. Example: 111 Main Street PMB 123.",
    )
    if address is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(address, evidence=[form_ref, instr_ref])

@field_rule(target="ca.source_documents.2025_3893.page_1.field_11", type="text", mode="user_entry")
def payment_1_city(context):
    entity_city = fact(
        context,
        "city",
        type="text",
        label="City",
        description="City of the pass-through entity's mailing address.",
    )
    form_ref = embedded("City")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_city is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_city, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_12", type="text", mode="user_entry")
def payment_1_state(context):
    entity_state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="Two-letter state abbreviation of the pass-through entity's mailing address.",
    )
    form_ref = embedded("State")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_state is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_state, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_13", type="text", mode="user_entry")
def payment_1_zip_code(context):
    entity_zip = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
        description="ZIP code of the pass-through entity's mailing address (up to 9 digits).",
    )
    form_ref = embedded("ZIP code")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_zip is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_zip, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_14", type="text", mode="user_entry")
def payment_1_telephone(context):
    phone = fact(
        context,
        "telephone_number",
        type="text",
        label="Telephone",
        description="Telephone number of the pass-through entity.",
    )
    form_ref = embedded("Telephone")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if phone is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(phone, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_15", type="money", mode="user_entry")
def payment_1_amount_of_payment(context):
    amount = fact(
        context,
        "payment_1_amount",
        type="money",
        label="Amount of Payment 1",
        description="Amount of pass-through entity elective tax the entity pays with Payment 1. Must be at least $1,000 or 50% of the elective tax paid for the prior taxable year, whichever is greater.",
    )
    form_ref = embedded("Amount of payment")
    instr_ref_1 = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.",
    )
    instr_ref_2 = instruction(
        "ca.source_documents.2025_3893_instructions.section_0007",
        "Payment 1\nPay at least $1,000 or 50% of the elective tax\npaid for the prior taxable year, whichever is\ngreater.",
    )
    if amount is None:
        return no_value(evidence=[form_ref, instr_ref_1, instr_ref_2])
    return value(amount, evidence=[form_ref, instr_ref_1, instr_ref_2])

@field_rule(target="ca.source_documents.2025_3893.page_1.field_16", type="date", mode="user_entry")
def payment_2_fiscal_year_begin(context):
    begin_date = fact(
        context,
        "fiscal_year_begin",
        type="date",
        label="Fiscal year beginning date",
        description="Beginning date (mm/dd/yyyy) for a fiscal year filer; leave blank for calendar year 2025.",
    )
    form_ref = embedded("For calendar year 2025 or fiscal year beginning (mm/dd/yyyy)")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if begin_date is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(begin_date, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_17", type="date", mode="user_entry")
def payment_2_fiscal_year_end(context):
    end_date = fact(
        context,
        "fiscal_year_end",
        type="date",
        label="Fiscal year ending date",
        description="Ending date (mm/dd/yyyy) for a fiscal year filer; leave blank for calendar year 2025.",
    )
    form_ref = embedded("and ending (mm/dd/yyyy)")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if end_date is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(end_date, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_18", type="text", mode="user_entry")
def payment_2_ca_corp_number(context):
    corp_number = fact(
        context,
        "ca_corp_number",
        type="text",
        label="California corporation number",
        description="Pass-through entity's California corporation number, if applicable.",
    )
    form_ref = embedded("California corporation number")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.",
    )
    if corp_number is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(corp_number, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_19", type="text", mode="user_entry")
def payment_2_fein(context):
    entity_fein = fact(
        context,
        "fein",
        type="text",
        label="FEIN",
        description="Pass-through entity's 9-digit federal employer identification number (FEIN).",
    )
    form_ref = embedded("FEIN")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.",
    )
    if entity_fein is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_fein, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_20", type="text", mode="user_entry")
def payment_2_ca_sos_file_number(context):
    sos_file_number = fact(
        context,
        "ca_sos_file_number",
        type="text",
        label="California Secretary of State file number",
        description="Pass-through entity's California Secretary of State (SOS) file number, if applicable.",
    )
    form_ref = embedded("California Secretary of State file number")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.",
    )
    if sos_file_number is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(sos_file_number, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_21", type="text", mode="user_entry")
def payment_2_pass_through_entity_name(context):
    entity_name = fact(
        context,
        "llc_name",
        type="text",
        label="Pass-Through entity name",
        description="Name of the pass-through entity (S corporation, partnership, or LLC).",
    )
    form_ref = embedded("Pass-Through entity name")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_name is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_name, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_22", type="choice", mode="choice")
def payment_2_form_100s(context):
    selected = choice(
        context,
        "payment_form_type.payment_1",
        label="Form type for PTE elective tax payment",
        description="Indicate which California return this PTE elective tax payment is for.",
        options={
            "100S": "Form 100S (California S Corporation Franchise or Income Tax Return)",
            "565": "Form 565 (Partnership Return of Income)",
            "568": "Form 568 (Limited Liability Company Return of Income)",
        },
    )
    form_ref = embedded("This payment is for Form:")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Check only one box to indicate if the PTE elective tax payment is for Form\n100S, California S Corporation Franchise or Income Tax Return, Form 565,\nPartnership Return of Income, or Form 568, Limited Liability Company\nReturn of Income.",
    )
    if selected == "100S":
        return value("100S", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_23", type="choice", mode="choice")
def payment_2_form_565(context):
    selected = choice(
        context,
        "payment_form_type.payment_1",
        label="Form type for PTE elective tax payment",
        description="Indicate which California return this PTE elective tax payment is for.",
        options={
            "100S": "Form 100S (California S Corporation Franchise or Income Tax Return)",
            "565": "Form 565 (Partnership Return of Income)",
            "568": "Form 568 (Limited Liability Company Return of Income)",
        },
    )
    form_ref = embedded("This payment is for Form:")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Check only one box to indicate if the PTE elective tax payment is for Form\n100S, California S Corporation Franchise or Income Tax Return, Form 565,\nPartnership Return of Income, or Form 568, Limited Liability Company\nReturn of Income.",
    )
    if selected == "565":
        return value("565", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_24", type="choice", mode="choice")
def payment_2_form_568(context):
    selected = choice(
        context,
        "payment_form_type.payment_1",
        label="Form type for PTE elective tax payment",
        description="Indicate which California return this PTE elective tax payment is for.",
        options={
            "100S": "Form 100S (California S Corporation Franchise or Income Tax Return)",
            "565": "Form 565 (Partnership Return of Income)",
            "568": "Form 568 (Limited Liability Company Return of Income)",
        },
    )
    form_ref = embedded("This payment is for Form:")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Check only one box to indicate if the PTE elective tax payment is for Form\n100S, California S Corporation Franchise or Income Tax Return, Form 565,\nPartnership Return of Income, or Form 568, Limited Liability Company\nReturn of Income.",
    )
    if selected == "568":
        return value("568", evidence=[form_ref, instr_ref])
    return no_value(evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_25", type="text", mode="user_entry")
def payment_2_street_address(context):
    address = fact(
        context,
        "street_address",
        type="text",
        label="Address (suite, room, or PMB no.)",
        description="Street address of the pass-through entity, including suite, room, or PMB number.",
    )
    form_ref = embedded("Address (suite, room, or PMB no.)")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0006",
        "Include the PMB in the address field. Write “PMB” first, then the box\nnumber. Example: 111 Main Street PMB 123.",
    )
    if address is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(address, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_26", type="text", mode="user_entry")
def payment_2_city(context):
    entity_city = fact(
        context,
        "city",
        type="text",
        label="City",
        description="City of the pass-through entity's mailing address.",
    )
    form_ref = embedded("City")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_city is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_city, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_27", type="text", mode="user_entry")
def payment_2_state(context):
    entity_state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="Two-letter state abbreviation of the pass-through entity's mailing address.",
    )
    form_ref = embedded("State")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_state is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_state, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_28", type="text", mode="user_entry")
def payment_2_zip_code(context):
    entity_zip = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP code",
        description="ZIP code of the pass-through entity's mailing address (up to 9 digits).",
    )
    form_ref = embedded("ZIP code")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if entity_zip is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(entity_zip, evidence=[form_ref, instr_ref])


@field_rule(target="ca.source_documents.2025_3893.page_1.field_29", type="text", mode="user_entry")
def payment_2_telephone(context):
    phone = fact(
        context,
        "telephone_number",
        type="text",
        label="Telephone",
        description="Telephone number of the pass-through entity.",
    )
    form_ref = embedded("Telephone")
    instr_ref = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "Enter all the information requested on the tax payment voucher using black\nor blue ink and complete the first line as applicable.",
    )
    if phone is None:
        return no_value(evidence=[form_ref, instr_ref])
    return value(phone, evidence=[form_ref, instr_ref])

@field_rule(
    target="ca.source_documents.2025_3893.page_1.field_30",
    type="money",
    mode="calculated",
    provides="payment_2_amount",
)
def payment_2_amount_of_payment(context):
    form_label = embedded("Amount of payment")
    completion_source = instruction(
        "ca.source_documents.2025_3893_instructions.section_0005",
        "To ensure timely and proper application of the payment to the PTE account,\nenter the California corporation number, the federal employer identification\nnumber (FEIN), the California Secretary of State (SOS) file number, and the\namount of the payment in the spaces provided.",
    )
    payment_rule = instruction(
        "ca.source_documents.2025_3893_instructions.section_0007",
        "Payment 2\nPay the remaining elective tax amount.",
    )
    payment_methods = instruction(
        "ca.source_documents.2025_3893_instructions.section_0009",
        "PTEs must make all elective tax payments by using EFW, the free Web\nPay application accessed through the FTB's website, or by using form\nFTB 3893.",
    )
    total_elective_tax = semantic_value(context, "total_elective_tax", type="money")
    if total_elective_tax is None:
        return no_value(evidence=[form_label, completion_source, payment_rule])
    payment_1_voucher = field(
        context,
        "ca.source_documents.2025_3893.page_1.field_15",
        type="money",
        blank="zero",
    )
    other_prior_payments = fact(
        context,
        "other_prior_2025_pte_elective_tax_payments",
        type="money",
        label="Other prior 2025 PTE elective tax payments",
        description="All prior 2025 pass-through entity elective tax payments not entered in the Payment 1 voucher on this form, including payments made electronically (EFW or Web Pay) or previously paid by check or money order with an earlier Form FTB 3893.",
    )
    other_prior_payments_amount = dollars(0) if other_prior_payments is None else other_prior_payments
    remaining_amount = max(
        dollars(0),
        total_elective_tax - payment_1_voucher - other_prior_payments_amount,
    )
    return value(
        remaining_amount,
        evidence=[form_label, completion_source, payment_rule, payment_methods],
    )
