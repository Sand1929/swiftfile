@field_rule(target="va.source_documents.2025_form_760.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your first name")
    return value(first_name, evidence=[embedded("Your first Name")])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="M.I.")
    return value(middle_initial, evidence=[embedded("Your Middle initial")])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Last name including suffix")
    return value(last_name, evidence=[embedded("Last name including suffix")])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_4", type="text", mode="user_entry")
def taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Social Security Number You")
    return value(ssn, evidence=[embedded("Social Security Number")])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_5", type="text", mode="user_entry")
def taxpayer_last_name_4_letters(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("enter the first four letters of your last name")])
    return value(last_name[:4], evidence=[embedded("enter the first four letters of your last name")])

@field_rule(target="va.source_documents.2025_form_760.page_1.field_6", type="text", mode="user_entry")
def spouse_first_name(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    form_label = embedded("Spouse’s first name (joint returns only)")
    joint_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0021",
        "If you use Filing Status 3 (married filing separate returns),\ndo not enter your spouse’s name in the spouse name field.",
    )
    if status != "2":
        return no_value(evidence=[form_label, joint_rule])
    first_name = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
    return value(first_name, evidence=[form_label, joint_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_7", type="text", mode="user_entry")
def spouse_middle_initial(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    form_label = embedded("M.I.")
    joint_header = embedded("Spouse’s first name (joint returns only)")
    joint_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0021",
        "If you use Filing Status 3 (married filing separate returns),\ndo not enter your spouse’s name in the spouse name field.",
    )
    if status != "2":
        return no_value(evidence=[form_label, joint_header, joint_rule])
    middle_initial = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
    return value(middle_initial, evidence=[form_label, joint_header, joint_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_8", type="text", mode="user_entry")
def spouse_last_name(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    form_label = embedded("Last name including suffix")
    joint_header = embedded("Spouse’s first name (joint returns only)")
    joint_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0021",
        "If you use Filing Status 3 (married filing separate returns),\ndo not enter your spouse’s name in the spouse name field.",
    )
    if status != "2":
        return no_value(evidence=[form_label, joint_header, joint_rule])
    last_name = fact(context, "spouse_last_name", type="text", label="Spouse's last name including suffix")
    return value(last_name, evidence=[form_label, joint_header, joint_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_9", type="text", mode="user_entry")
def spouse_ssn(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    form_label = embedded("Social Security Number")
    spouse_label = embedded("Spouse")
    ssn_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0022",
        "If using Filing Status 2, you\nmust also enter the Social Security Number and first four\nletters of your spouse’s last name. If using Filing Status 3,\nenter your spouse’s Social Security Number and record your\nspouse’s name on the line beside the Filing Status code box.",
    )
    if status not in ("2", "3"):
        return no_value(evidence=[form_label, spouse_label, ssn_rule])
    ssn = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    return value(ssn, evidence=[form_label, spouse_label, ssn_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_10", type="text", mode="user_entry")
def spouse_last_name_4_letters(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    form_label = embedded("First 4 letters")
    last_name_label = embedded("of last name")
    joint_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0022",
        "If using Filing Status 2, you\nmust also enter the Social Security Number and first four\nletters of your spouse’s last name.",
    )
    if status != "2":
        return no_value(evidence=[form_label, last_name_label, joint_rule])
    letters = fact(context, "spouse_last_name_4_letters", type="text", label="First 4 letters of spouse's last name")
    if letters is None:
        sp_ln = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
        if sp_ln is not None and sp_ln != "":
            letters = sp_ln[:4]
    return value(letters, evidence=[form_label, last_name_label, joint_rule])

@field_rule(target="va.source_documents.2025_form_760.page_1.field_11", type="boolean", mode="user_entry")
def taxpayer_address_changed(context):
    changed = fact(
        context,
        "taxpayer_address_changed",
        type="boolean",
        label="Number and Street – If this is a change, you must fill in oval",
    )
    return value(
        changed,
        evidence=[
            embedded("Number and Street – If this is a change, you must fill in oval")
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_12", type="text", mode="user_entry")
def taxpayer_address_street(context):
    street = fact(
        context,
        "taxpayer.address.street",
        type="text",
        label="Number and Street",
    )
    return value(
        street,
        evidence=[
            embedded("Number and Street – If this is a change, you must fill in oval")
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_13", type="text", mode="user_entry")
def taxpayer_address_city(context):
    city = fact(
        context,
        "taxpayer.address.city",
        type="text",
        label="City, town, or post office",
    )
    return value(
        city,
        evidence=[
            embedded("City, town, or post office")
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_14", type="text", mode="user_entry")
def taxpayer_address_state(context):
    state = fact(
        context,
        "taxpayer.address.state",
        type="text",
        label="State",
    )
    return value(
        state,
        evidence=[
            embedded("State")
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_15", type="text", mode="user_entry")
def taxpayer_address_zip(context):
    zip_code = fact(
        context,
        "taxpayer.address.zip",
        type="text",
        label="ZIP Code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("ZIP Code")
        ],
    )

@field_rule(target="va.source_documents.2025_form_760.page_1.field_16", type="date", mode="user_entry")
def taxpayer_birth_date(context):
    birth_date = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Birth Date (mm-dd-yyyy) You",
    )
    return value(
        birth_date,
        evidence=[
            embedded("Birth Date (mm-dd-yyyy)"),
            embedded("You"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0023",
                "Please be sure to provide your date of birth.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_17", type="boolean", mode="user_entry")
def taxpayer_is_deceased(context):
    deceased = fact(
        context,
        "taxpayer_is_deceased",
        type="boolean",
        label="Deceased You",
    )
    return value(
        deceased,
        evidence=[
            embedded("Deceased"),
            embedded("You"),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_18", type="date", mode="user_entry")
def spouse_birth_date(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    birth_date_label = embedded("Birth Date (mm-dd-yyyy)")
    spouse_label = embedded("Spouse")
    joint_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0023",
        "If you\nare filing a joint return, enter your date of birth and your\nspouse’s date of birth in the same order as your names and\nSocial Security Numbers.",
    )
    if status != "2":
        return no_value(evidence=[birth_date_label, spouse_label, joint_rule])
    birth_date = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Birth Date (mm-dd-yyyy) Spouse",
    )
    return value(birth_date, evidence=[birth_date_label, spouse_label, joint_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_19", type="boolean", mode="user_entry")
def spouse_is_deceased(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    deceased_label = embedded("Deceased")
    spouse_label = embedded("Spouse")
    joint_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0024",
        "Surviving Spouse filing Joint Return: As the surviving\nspouse, you are considered the primary taxpayer. To complete\nyour return:\n\n• List your name, Social Security Number and Date of Birth\nfirst on the return\n• Include your spouse’s name, Social Security Number and\nDate of Birth in the fields labeled for “Spouse”\n• Fill in the Deceased oval next to the field for your spouse’s\nDate of Birth",
    )
    if status != "2":
        return no_value(evidence=[deceased_label, spouse_label, joint_rule])
    deceased = fact(
        context,
        "spouse_is_deceased",
        type="boolean",
        label="Deceased Spouse",
    )
    return value(deceased, evidence=[deceased_label, spouse_label, joint_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_20", type="text", mode="user_entry")
def locality_code(context):
    code = fact(
        context,
        "locality_code",
        type="text",
        label="Locality Code",
        description="3-digit code for the Virginia locality in which you lived on January 1, 2026.",
    )
    return value(
        code,
        evidence=[
            embedded("Locality"),
            embedded("Code"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0025",
                "Locality Code: Use the list beginning on Page 45 to look up\nthe 3-digit code for the locality in which you lived on January 1,\n2026. Enter the corresponding number in the boxes provided\non Form 760.",
            ),
        ],
    )

@field_rule(target="va.source_documents.2025_form_760.page_1.field_21", type="boolean", mode="user_entry")
def authorize_sharing_info_dmas_vdss_vhbe(context):
    authorized = fact(
        context,
        "authorize_sharing_info_dmas_vdss_vhbe",
        type="boolean",
        label="I/we authorize the sharing of certain information from Form 760 and Schedule HCI with the Dept. of Medical Assistance Services (DMAS), the Dept. of Social Services (VDSS), and the Virginia Health Benefit Exchange (VHBE) to determine eligibility for medical assistance services and/or health coverage as described in the instructions.",
    )
    return value(
        authorized,
        evidence=[
            embedded("I/we authorize the sharing of certain information from Form 760 and Schedule HCI with the Dept. of Medical Assistance Services (DMAS), the Dept. of Social Services"),
            embedded("(VDSS), and the Virginia Health Benefit Exchange (VHBE) to determine eligibility for medical assistance services and/or health coverage as described in the instructions."),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_22", type="boolean", mode="user_entry")
def name_or_filing_status_changed(context):
    changed = fact(
        context,
        "name_or_filing_status_changed",
        type="boolean",
        label="Name or Filing Status changed",
    )
    return value(
        changed,
        evidence=[
            embedded("Fill in all ovals that apply:"),
            embedded("Name or Filing Status changed"),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_23", type="boolean", mode="user_entry")
def virginia_return_not_filed_last_year(context):
    not_filed = fact(
        context,
        "virginia_return_not_filed_last_year",
        type="boolean",
        label="Virginia return not filed last year",
    )
    return value(
        not_filed,
        evidence=[
            embedded("Virginia return not filed last year"),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_24", type="boolean", mode="user_entry")
def claimed_as_dependent_on_another_return(context):
    is_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Dependent on another’s return",
    )
    return value(
        is_dependent,
        evidence=[
            embedded("Dependent on another’s return"),
        ],
    )


@field_rule(target="va.source_documents.2025_form_760.page_1.field_25", type="boolean", mode="user_entry")
def qualifying_farmer_fisherman_or_merchant_seaman(context):
    is_qualifying = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman or merchant seaman",
    )
    return value(
        is_qualifying,
        evidence=[
            embedded("Qualifying farmer, fisherman or"),
            embedded("merchant seaman"),
        ],
    )

@field_rule(target='va.source_documents.2025_form_760.page_1.field_26', type='boolean', mode='user_entry')
def is_amended_return(context):
    amended = fact(context, 'is_amended_return', type='boolean', label='Amended Return')
    return value(amended, evidence=[embedded('Amended Return - Reason Code'), instruction('va.source_documents.2025_form_760_instructions.section_0012', 'If you are filing an amended return, fill in the amended return\noval. In addition, enter the appropriate amended return\nreason code (see below) in the space provided.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_27', type='text', mode='user_entry')
def amended_return_reason_code(context):
    amended = field(context, 'va.source_documents.2025_form_760.page_1.field_26', type='boolean')
    source = instruction('va.source_documents.2025_form_760_instructions.section_0012', 'If you are filing an amended return, fill in the amended return\noval. In addition, enter the appropriate amended return\nreason code (see below) in the space provided.')
    if amended is not True:
        return no_value(evidence=[source])
    reason_code = fact(context, 'amended_return_reason_code', type='text', label='Amended Return - Reason Code')
    return value(reason_code, evidence=[embedded('Amended Return - Reason Code'), source])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_28', type='boolean', mode='user_entry')
def overseas_on_due_date(context):
    overseas = fact(context, 'overseas_on_due_date', type='boolean', label='Overseas on due date')
    return value(overseas, evidence=[embedded('Overseas on due date')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_29', type='boolean', mode='user_entry')
def federal_schedule_c_filed(context):
    schedule_c = fact(context, 'federal_schedule_c_filed', type='boolean', label='Federal Schedule C filed')
    return value(schedule_c, evidence=[embedded('Federal Schedule C filed')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_30', type='boolean', mode='calculated', provides='federal_earned_income_credit_claimed')
def federal_earned_income_credit_claimed(context):
    eic_amount = field(context, 'va.source_documents.2025_form_760.page_1.field_31', type='money')
    evidence_items = [embedded('Earned Income Credit'), embedded('on federal return'), instruction('va.source_documents.2025_form_760_instructions.section_0027', 'If you claimed an Earned Income Tax Credit on your\nfederal return, fill in the oval and enter the amount of the\nfederal credit claimed.')]
    if eic_amount is not None and eic_amount > dollars(0):
        return value(boolean(True), evidence=[embedded('Earned Income Credit'), embedded('on federal return'), instruction('va.source_documents.2025_form_760_instructions.section_0027', 'If you claimed an Earned Income Tax Credit on your\nfederal return, fill in the oval and enter the amount of the\nfederal credit claimed.')])
    return value(boolean(False), evidence=[embedded('Earned Income Credit'), embedded('on federal return'), instruction('va.source_documents.2025_form_760_instructions.section_0027', 'If you claimed an Earned Income Tax Credit on your\nfederal return, fill in the oval and enter the amount of the\nfederal credit claimed.')])

@field_rule(target="va.source_documents.2025_form_760.page_1.field_31", type="money", mode="user_entry")
def federal_earned_income_credit_amount(context):
    eic_label = embedded("Earned Income Credit")
    fed_label = embedded("on federal return")
    amt_label = embedded("Amount claimed:")
    eic_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0027",
        "If you claimed an Earned Income Tax Credit on your\nfederal return, fill in the oval and enter the amount of the\nfederal credit claimed.",
    )
    amount = fact(
        context,
        "federal_earned_income_credit_amount",
        type="money",
        label="Earned Income Credit claimed on federal return",
        description="Amount of Earned Income Tax Credit claimed on your federal return.",
    )
    if amount is None or amount <= dollars(0):
        return no_value(evidence=[eic_label, fed_label, amt_label, eic_rule])
    return value(amount, evidence=[eic_label, fed_label, amt_label, eic_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_32", type="text", mode="user_entry")
def taxpayer_drivers_license_number(context):
    header_label = embedded("VA Driver’s License Information")
    id_label = embedded("Customer ID")
    you_label = embedded("You")
    dl_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0028",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    dl_number = fact(
        context,
        "primary_taxpayer_drivers_license_number",
        type="text",
        label="VA Driver's License or ID Card Customer ID (You)",
        description="Optional. Your Virginia driver's license or Virginia ID card identification number.",
    )
    return value(dl_number, evidence=[header_label, id_label, you_label, dl_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_33", type="date", mode="user_entry")
def taxpayer_drivers_license_issue_date(context):
    header_label = embedded("VA Driver’s License Information")
    date_label = embedded("Issue Date")
    you_label = embedded("You")
    dl_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0028",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    issue_date = fact(
        context,
        "primary_taxpayer_drivers_license_issue_date",
        type="date",
        label="VA Driver's License or ID Card Issue Date (You)",
        description="Optional. Issue date of your Virginia driver's license or Virginia ID card.",
    )
    return value(issue_date, evidence=[header_label, date_label, you_label, dl_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_34", type="text", mode="user_entry")
def spouse_drivers_license_number(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    header_label = embedded("VA Driver’s License Information")
    id_label = embedded("Customer ID")
    spouse_label = embedded("Spouse")
    dl_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0028",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    if status != "2":
        return no_value(evidence=[header_label, id_label, spouse_label, dl_rule])
    dl_number = fact(
        context,
        "spouse_drivers_license_number",
        type="text",
        label="VA Driver's License or ID Card Customer ID (Spouse)",
        description="Optional. Spouse's Virginia driver's license or Virginia ID card identification number (joint returns only).",
    )
    return value(dl_number, evidence=[header_label, id_label, spouse_label, dl_rule])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_35", type="date", mode="user_entry")
def spouse_drivers_license_issue_date(context):
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    header_label = embedded("VA Driver’s License Information")
    date_label = embedded("Issue Date")
    spouse_label = embedded("Spouse")
    dl_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0028",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    if status != "2":
        return no_value(evidence=[header_label, date_label, spouse_label, dl_rule])
    issue_date = fact(
        context,
        "spouse_drivers_license_issue_date",
        type="date",
        label="VA Driver's License or ID Card Issue Date (Spouse)",
        description="Optional. Issue date of spouse's Virginia driver's license or Virginia ID card (joint returns only).",
    )
    return value(issue_date, evidence=[header_label, date_label, spouse_label, dl_rule])

@field_rule(target="va.source_documents.2025_form_760.page_1.field_36", type="choice", mode="user_entry")
def filing_status_code(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status",
        description="Select your Virginia filing status (1 = Single, 2 = Joint, 3 = Married Filing Separately).",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Joint",
            "married_filing_separately": "3 = Married Filing Separately",
        },
    )
    form_title = embedded("Filing Status")
    form_codes = embedded("Enter in box (1 = Single, 2 = Joint, and 3 = Married Filing Separately)")
    form_code = embedded("Code")
    instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "Enter the applicable\nnumber to indicate your filing status.\n\n1 = Single\n\n2 = Joint\n\n3 = Married filing separately",
    )
    if status == "single":
        return value("1", evidence=[form_title, form_codes, form_code, instr])
    if status == "married_filing_jointly":
        return value("2", evidence=[form_title, form_codes, form_code, instr])
    if status == "married_filing_separately":
        return value("3", evidence=[form_title, form_codes, form_code, instr])
    return no_value(evidence=[form_title, form_codes, form_code, instr])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_37", type="boolean", mode="user_entry")
def federal_head_of_household(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    form_ev = embedded("Federal head of household? Filing Status 1 only YES")
    instr_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "Fill in the Head of Household oval if your filing status is Single\nand you checked the Head of Household box on your federal\nreturn.",
    )
    if status != "1":
        return no_value(evidence=[form_ev, instr_ev])
    is_hoh = fact(
        context,
        "federal_head_of_household",
        type="boolean",
        label="Federal head of household? Filing Status 1 only YES",
        description="Indicate whether you checked the Head of Household box on your federal return.",
    )
    return value(is_hoh, evidence=[form_ev, instr_ev])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_38", type="text", mode="user_entry")
def spouse_name_filing_separately(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    form_ev_1 = embedded("If Filing Status 3, enter spouse's SSN in the Spouse's Social Security Number")
    form_ev_2 = embedded("box at top of form and enter Spouse’s Name")
    instr_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "If using Filing Status 3, enter the spouse’s Social Security\nNumber at the top of the form and the spouse’s name on\nthe line provided.",
    )
    if status != "3":
        return no_value(evidence=[form_ev_1, form_ev_2, instr_ev])
    spouse_name = fact(
        context,
        "spouse_name_filing_separately",
        type="text",
        label="Spouse’s Name (Filing Status 3)",
        description="Enter your spouse's full name if using Filing Status 3 (Married Filing Separately).",
    )
    return value(spouse_name, evidence=[form_ev_1, form_ev_2, instr_ev])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_39",
    type="whole_number",
    mode="calculated",
    provides="exemptions_section_a_spouse",
)
def exemptions_section_a_spouse(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    form_ev_1 = embedded("Spouse if")
    form_ev_2 = embedded("Filing Status 2")
    form_ev_3 = embedded('Write "1" if you are filing status 2 (joint)')
    instr_ev = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Enter the number of exemptions allowed in the boxes.",
    )
    if status == "2":
        return value(whole_number(1), evidence=[form_ev_1, form_ev_2, form_ev_3, instr_ev])
    return no_value(evidence=[form_ev_1, form_ev_2, form_ev_3, instr_ev])


@field_rule(target="va.source_documents.2025_form_760.page_1.field_40", type="whole_number", mode="user_entry")
def exemptions_section_a_dependents(context):
    dependents = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Number of dependent exemptions",
        description="Enter the number of dependent exemptions allowed on your return.",
    )
    return value(
        dependents,
        evidence=[
            embedded("Exemptions"),
            embedded("Dependents"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0030",
                "Enter the number of exemptions allowed in the boxes.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_41",
    type="whole_number",
    mode="calculated",
    provides="exemptions_section_a_total",
)
def exemptions_section_a_total(context):
    spouse = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_39",
        type="whole_number",
        blank="zero",
    )
    dependents = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_40",
        type="whole_number",
        blank="zero",
    )
    total = whole_number(1) + spouse + dependents
    return value(
        total,
        evidence=[
            embedded("Exemptions"),
            embedded("Total Section A"),
            embedded("You"),
            embedded("1"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0030",
                "Multiply the sum of exemptions claimed in the “You,”\n“Spouse” and “Dependents” boxes by $930.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_42",
    type="money",
    mode="calculated",
    provides="exemptions_section_a_amount",
)
def exemptions_section_a_amount(context):
    total_section_a = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_41",
        type="whole_number",
    )
    ev_total = embedded("Total Section A")
    ev_rate = embedded("X $930 =")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Multiply the sum of exemptions claimed in the “You,”\n“Spouse” and “Dependents” boxes by $930.",
    )
    if total_section_a is None:
        return no_value(evidence=[ev_total, ev_rate, ev_instr])
    return value(total_section_a * dollars(930), evidence=[ev_total, ev_rate, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_43",
    type="whole_number",
    mode="calculated",
    provides="exemptions_section_b_taxpayer_age_65_over",
)
def exemptions_section_b_taxpayer_age_65_over(context):
    birth_date = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_16",
        type="date",
    )
    ev_label = embedded("You 65")
    ev_over = embedded("or over")
    ev_age = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "65 or Older: To qualify for the additional personal exemption\nfor age 65 or older, you must have been age 65 or older on\nor before January 1, 2026.",
    )
    ev_low_income = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Low-Income Individuals: You cannot claim the 65 or older or\nBlind exemptions if you also claimed a Credit for Low-Income\nIndividuals on Line 23 of Form 760.",
    )
    if birth_date is not None and birth_date <= date("1961-01-01"):
        decline = election(
            context,
            "decline_age_deduction_for_low_income_or_eic",
            label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
            description="Elect to decline the age deduction and age 65 or older / blind exemptions so you may claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
        )
        if decline is True:
            return value(whole_number(0), evidence=[ev_label, ev_over, ev_age, ev_low_income])
        return value(whole_number(1), evidence=[ev_label, ev_over, ev_age, ev_low_income])
    return value(whole_number(0), evidence=[ev_label, ev_over, ev_age])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_44",
    type="whole_number",
    mode="calculated",
    provides="exemptions_section_b_spouse_age_65_over",
)
def exemptions_section_b_spouse_age_65_over(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    spouse_birth_date = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_18",
        type="date",
    )
    ev_label = embedded("Spouse 65")
    ev_over = embedded("or over")
    ev_age = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "65 or Older: To qualify for the additional personal exemption\nfor age 65 or older, you must have been age 65 or older on\nor before January 1, 2026.",
    )
    ev_low_income = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Low-Income Individuals: You cannot claim the 65 or older or\nBlind exemptions if you also claimed a Credit for Low-Income\nIndividuals on Line 23 of Form 760.",
    )
    if status == "2" and spouse_birth_date is not None and spouse_birth_date <= date("1961-01-01"):
        decline = election(
            context,
            "decline_age_deduction_for_low_income_or_eic",
            label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
            description="Elect to decline the age deduction and age 65 or older / blind exemptions so you may claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
        )
        if decline is True:
            return value(whole_number(0), evidence=[ev_label, ev_over, ev_age, ev_low_income])
        return value(whole_number(1), evidence=[ev_label, ev_over, ev_age, ev_low_income])
    return value(whole_number(0), evidence=[ev_label, ev_over, ev_age])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_45",
    type="whole_number",
    mode="user_entry",
)
def exemptions_section_b_taxpayer_blind(context):
    ev_exemptions = embedded("Exemptions")
    ev_you = embedded("You")
    ev_blind = embedded("Blind")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Blind: To qualify for the additional personal exemption for\nthe blind, you must have been consid\u00adered blind for federal\nincome tax purposes.",
    )
    ev_low_income = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Low-Income Individuals: You cannot claim the 65 or older or\nBlind exemptions if you also claimed a Credit for Low-Income\nIndividuals on Line 23 of Form 760.",
    )
    blind = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Exemptions Section B - You Blind",
        description="Check if you were considered blind for federal income tax purposes.",
    )
    if blind is True:
        decline = election(
            context,
            "decline_age_deduction_for_low_income_or_eic",
            label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
            description="Elect to decline the age deduction and age 65 or older / blind exemptions so you may claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
        )
        if decline is True:
            return value(whole_number(0), evidence=[ev_exemptions, ev_you, ev_blind, ev_instr, ev_low_income])
        return value(whole_number(1), evidence=[ev_exemptions, ev_you, ev_blind, ev_instr])
    if blind is None:
        return no_value(evidence=[ev_exemptions, ev_you, ev_blind, ev_instr])
    return value(whole_number(0), evidence=[ev_exemptions, ev_you, ev_blind, ev_instr])

@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_46",
    type="whole_number",
    mode="user_entry",
)
def exemptions_section_b_spouse_blind(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    ev_exemptions = embedded("Exemptions")
    ev_spouse = embedded("Spouse")
    ev_blind = embedded("Blind")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Blind: To qualify for the additional personal exemption for\nthe blind, you must have been consid\u00adered blind for federal\nincome tax purposes.",
    )
    ev_low_income = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Low-Income Individuals: You cannot claim the 65 or older or\nBlind exemptions if you also claimed a Credit for Low-Income\nIndividuals on Line 23 of Form 760.",
    )
    if status != "2":
        return no_value(evidence=[ev_exemptions, ev_spouse, ev_blind, ev_instr])
    blind = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Exemptions Section B - Spouse Blind",
        description="Check if your spouse was considered blind for federal income tax purposes.",
    )
    if blind is True:
        decline = election(
            context,
            "decline_age_deduction_for_low_income_or_eic",
            label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
            description="Elect to decline the age deduction and age 65 or older / blind exemptions so you may claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
        )
        if decline is True:
            return value(
                whole_number(0),
                evidence=[ev_exemptions, ev_spouse, ev_blind, ev_instr, ev_low_income],
            )
        return value(whole_number(1), evidence=[ev_exemptions, ev_spouse, ev_blind, ev_instr])
    if blind is None:
        return no_value(evidence=[ev_exemptions, ev_spouse, ev_blind, ev_instr])
    return value(whole_number(0), evidence=[ev_exemptions, ev_spouse, ev_blind, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_47",
    type="whole_number",
    mode="calculated",
    provides="exemptions_section_b_total",
)
def exemptions_section_b_total(context):
    you_65 = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_43",
        type="whole_number",
        blank="zero",
    )
    spouse_65 = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_44",
        type="whole_number",
        blank="zero",
    )
    you_blind = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_45",
        type="whole_number",
        blank="zero",
    )
    spouse_blind = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_46",
        type="whole_number",
        blank="zero",
    )
    total = you_65 + spouse_65 + you_blind + spouse_blind
    return value(
        total,
        evidence=[
            embedded("Exemptions"),
            embedded("Total Section B"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0030",
                "Multiply the sum of exemptions claimed for “65 or older”\nand “Blind” by $800.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_48",
    type="money",
    mode="calculated",
    provides="exemptions_section_b_amount",
)
def exemptions_section_b_amount(context):
    total_section_b = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_47",
        type="whole_number",
    )
    ev_total = embedded("Total Section B")
    ev_rate = embedded("X $800 =")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Multiply the sum of exemptions claimed for “65 or older”\nand “Blind” by $800.",
    )
    if total_section_b is None:
        return no_value(evidence=[ev_total, ev_rate, ev_instr])
    return value(total_section_b * dollars(800), evidence=[ev_total, ev_rate, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_49",
    type="boolean",
    mode="user_entry",
)
def federal_agi_is_loss(context):
    is_loss = fact(
        context,
        "federal_agi_is_loss",
        type="boolean",
        label="Federal Adjusted Gross Income is a loss",
        description="Indicate whether your federal adjusted gross income on Line 1 is a negative amount (loss).",
    )
    return value(
        is_loss,
        evidence=[
            embedded("1."),
            embedded(
                "Adjusted Gross Income from federal return - Not federal taxable income........................................1"
            ),
            embedded("loss"),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_50",
    type="money",
    mode="user_entry",
)
def federal_adjusted_gross_income(context):
    agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Adjusted Gross Income from federal return",
        description="Federal adjusted gross income from your federal return (not federal taxable income). If married filing separately (Filing Status 3), enter only the amount attributable to you.",
    )
    return value(
        agi,
        evidence=[
            embedded("1."),
            embedded(
                "Adjusted Gross Income from federal return - Not federal taxable income........................................1"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0032",
                "Enter the federal adjusted gross income from your federal\nreturn. If married filing separately (Filing Status 3), enter\nonly the amount of income attributable to you. Be sure to\nuse the federal adjusted gross income amount, NOT federal\ntaxable income.",
            ),
        ],
    )

@field_rule(target="va.source_documents.2025_form_760.page_1.field_51", type="money", mode="copied")
def line_2_additions_from_schedule_adj(context):
    additions = semantic_value(context, "schedule_adj_total_additions", type="money")
    ev_line = embedded("2.")
    ev_label = embedded(
        "Additions from enclosed Schedule ADJ, Line 3....................................................................................2"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0033",
        "If you reported any additions on Schedule ADJ, enter the\ntotal amount from Line 3 of Schedule ADJ.",
    )
    if additions is None:
        return no_value(evidence=[ev_line, ev_label, ev_instr])
    return value(additions, evidence=[ev_line, ev_label, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_52",
    type="boolean",
    mode="calculated",
    provides="add_lines_1_and_2_is_loss",
)
def line_3_add_lines_1_and_2_is_loss(context):
    line_1_is_loss = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_49",
        type="boolean",
    )
    line_1_agi = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_50",
        type="money",
    )
    line_2_additions = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_51",
        type="money",
        blank="zero",
    )
    ev_line = embedded("3.")
    ev_label = embedded(
        "Add Lines 1 and 2................................................................................................................................3"
    )
    ev_loss = embedded("loss")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0034",
        "Line 3 Add Lines 1 and 2 and enter the total.",
    )
    if line_1_agi is None:
        return no_value(evidence=[ev_line, ev_label, ev_loss, ev_instr])
    signed_line_1 = (dollars(0) - abs(line_1_agi)) if line_1_is_loss is True else line_1_agi
    signed_total = signed_line_1 + line_2_additions
    return value(
        boolean(signed_total < dollars(0)),
        evidence=[ev_line, ev_label, ev_loss, ev_instr],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_53",
    type="money",
    mode="calculated",
    provides="add_lines_1_and_2",
)
def line_3_add_lines_1_and_2(context):
    line_1_is_loss = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_49",
        type="boolean",
    )
    line_1_agi = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_50",
        type="money",
    )
    line_2_additions = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_51",
        type="money",
        blank="zero",
    )
    ev_line = embedded("3.")
    ev_label = embedded(
        "Add Lines 1 and 2................................................................................................................................3"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0034",
        "Line 3 Add Lines 1 and 2 and enter the total.",
    )
    if line_1_agi is None:
        return no_value(evidence=[ev_line, ev_label, ev_instr])
    signed_line_1 = (dollars(0) - abs(line_1_agi)) if line_1_is_loss is True else line_1_agi
    signed_total = signed_line_1 + line_2_additions
    return value(
        abs(signed_total),
        evidence=[ev_line, ev_label, ev_instr],
    )

@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_54",
    type="money",
    mode="calculated",
    provides="age_deduction_taxpayer",
)
def age_deduction_taxpayer(context):
    ev_form = embedded("Age Deduction. See Instructions. Be sure to provide date of birth above.")
    ev_you = embedded("You")
    ev_elig = instruction(
        "va.source_documents.2025_form_760_instructions.section_0035",
        "For the 2025\ntaxable year, taxpayers born on or before January 1, 1961,\nmay qualify to claim an age deduction based on their birth\ndate, filing status and income. A taxpayer who claims an age\ndeduction may NOT claim a disability income subtraction,\nCredit for Low-Income Individuals, Virginia Earned Income\nCredit, or Refundable Virginia Earned Income Credit.",
    )
    ev_married_elig = instruction(
        "va.source_documents.2025_form_760_instructions.section_0035",
        "For married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if one spouse claimed\na Credit for Low-Income Individuals, Virginia Earned Income\nCredit, or Refundable Virginia Earned Income Credit, even\nif filing separate returns.",
    )
    ev_1939 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0037",
        "On or before January 1, 1939: You may claim an age\ndeduction of $12,000. If you are married, each spouse\nborn on or before January 1, 1939, may claim a $12,000\nage deduction.",
    )
    ev_income_based = instruction(
        "va.source_documents.2025_form_760_instructions.section_0037",
        "On or between January 2, 1939, and January 1, 1961:\nYour age deduction is based on your income.",
    )
    ws_line_1 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "If both spouses are eligible to claim an income-based age deduction and both spouses\nare filing Virginia returns, regardless of whether you are filing jointly or separately: Enter 2",
    )
    ws_line_2 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "2. Enter your Federal Adjusted Gross Income (FAGI).\nA. Filing Status 1, Single: Enter your FAGI from your federal return.\nB. All Married Taxpayers: Enter the combined FAGI for you and your spouse",
    )
    ws_line_3 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "3. Enter your conformity addition, if applicable.\nA. Filing Status 1, Single: Enter your conformity addition.\nB. All Married Taxpayers: Enter the combined conformity addition for you and your spouse",
    )
    ws_line_4 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "4. Add Line 2 and Line 3 and enter the total.",
    )
    ws_line_5 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "5. Enter your conformity subtraction, if applicable.\nA. Filing Status 1, Single: Enter your conformity subtraction.\nB. All Married Taxpayers: Enter the combined conformity subtraction for you and your spouse",
    )
    ws_line_6 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "6. Subtract Line 5 from Line 4 and enter the difference.",
    )
    ws_line_7 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "7. Enter your Social Security and Tier 1 Railroad Benefits.\nA. Filing Status 1, Single: Enter taxable benefits from your federal return.\nB. All Married Taxpayers: Enter the combined taxable benefits for you and your spouse",
    )
    ws_line_8 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "8. Subtract Line 7 from Line 6 and enter the difference. This is your AFAGI.",
    )
    ws_line_9 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "9. Enter the income limit for your age deduction\nA. Filing Status 1, Single: enter $50,000\nB. All Married Taxpayers: enter $75,000",
    )
    ws_line_10 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "10. If Line 8 is less than Line 9, your AFAGI is below the threshold.\nA. Filing Status 1, Single: Enter $12,000 here and on your return.\nB. All Married Taxpayers: Enter $12,000 for each spouse claiming an income-based age",
    )
    ws_line_11 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "11. If Line 8 is greater than Line 9, subtract Line 9 from Line 8 and enter the difference.",
    )
    ws_line_12 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "12. Multiply Line 1 by $12,000 and enter the result.",
    )
    ws_line_13 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "13. If Line 11 is greater than Line 12: You do not qualify for an age deduction.\nIf married and you are computing an income-based age deduction for both spouses, neither spouse\nqualifies for an age deduction.",
    )
    ws_line_14 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "14. If Line 12 is greater than Line 11, subtract Line 11 from Line 12 and enter the difference.",
    )
    ws_line_15 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "15. Married Taxpayers and both spouses are claiming an income-based age deduction:\nDivide Line 14 by 2.",
    )
    ev_round = instruction(
        "va.source_documents.2025_form_760_instructions.section_0031",
        "All amounts entered on your return must be rounded to\nthe nearest dollar.",
    )

    taxpayer_birth_date = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_16",
        type="date",
    )
    if taxpayer_birth_date is None or taxpayer_birth_date > date("1961-01-01"):
        return no_value(evidence=[ev_form, ev_you, ev_elig])

    decline = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
        description="Elect to decline the age deduction and age 65 or older / blind exemptions so you may claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline is True:
        return no_value(evidence=[ev_form, ev_you, ev_elig, ev_married_elig])

    taxpayer_disability = fact(
        context,
        "taxpayer_disability_subtraction",
        type="money",
        label="Enter YOUR disability subtraction",
        description="Your disability income subtraction claimed on Schedule ADJ, Line 5a.",
    )
    if taxpayer_disability is not None and taxpayer_disability > dollars(0):
        return no_value(evidence=[ev_form, ev_you, ev_elig, ev_married_elig])

    if taxpayer_birth_date <= date("1939-01-01"):
        return value(dollars(12000), evidence=[ev_form, ev_you, ev_elig, ev_1939])

    filing_status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    if filing_status not in ("1", "2", "3"):
        return no_value(evidence=[ev_form, ev_you, ev_elig, ev_income_based])

    fagi_amount = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_50",
        type="money",
    )
    if fagi_amount is None:
        return no_value(evidence=[ev_form, ev_you, ev_income_based, ws_line_2])

    fagi_is_loss = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_49",
        type="boolean",
    )
    signed_fagi = dollars(0) - abs(fagi_amount) if fagi_is_loss is True else fagi_amount

    conf_add = fact(
        context,
        "conformity_addition",
        type="money",
        label="CONFORMITY ADDITION - SEE INSTRUCTIONS.",
        description="Conformity addition from Schedule ADJ, Line 2a.",
    )
    conf_add_val = conf_add if conf_add is not None else dollars(0)

    conf_sub = fact(
        context,
        "conformity_subtraction",
        type="money",
        label="CONFORMITY SUBTRACTION - SEE INSTRUCTIONS.",
        description="Conformity subtraction from Schedule ADJ, Line 6a.",
    )
    conf_sub_val = conf_sub if conf_sub is not None else dollars(0)

    ss_benefits = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_57",
        type="money",
        blank="zero",
    )

    if filing_status == "1":
        line_1 = 1
        line_2 = signed_fagi
        line_3 = conf_add_val
        line_5 = conf_sub_val
        line_7 = ss_benefits
        line_9 = dollars(50000)
    elif filing_status == "2":
        line_1 = 1
        spouse_birth_date = field(
            context,
            "va.source_documents.2025_form_760.page_1.field_18",
            type="date",
        )
        spouse_income_based = (
            spouse_birth_date is not None
            and spouse_birth_date >= date("1939-01-02")
            and spouse_birth_date <= date("1961-01-01")
        )
        if spouse_income_based:
            spouse_disability = fact(
                context,
                "spouse_disability_subtraction",
                type="money",
                label="Enter SPOUSE’s disability subtraction",
                description="Spouse's disability income subtraction claimed on Schedule ADJ, Line 5b.",
            )
            if spouse_disability is None or spouse_disability <= dollars(0):
                line_1 = 2
        line_2 = signed_fagi
        line_3 = conf_add_val
        line_5 = conf_sub_val
        line_7 = ss_benefits
        line_9 = dollars(75000)
    else:
        line_1 = 1
        spouse_birth_date = fact(
            context,
            "spouse_date_of_birth",
            type="date",
            label="Birth Date (mm-dd-yyyy) Spouse",
        )
        spouse_income_based = (
            spouse_birth_date is not None
            and spouse_birth_date >= date("1939-01-02")
            and spouse_birth_date <= date("1961-01-01")
        )
        if spouse_income_based:
            spouse_files_virginia_return = fact(
                context,
                "spouse_files_virginia_return",
                type="boolean",
                label="Spouse files a Virginia income tax return",
                description="Indicate whether your spouse is filing a separate Virginia income tax return for 2025.",
            )
            if spouse_files_virginia_return is True:
                spouse_sep_disability = fact(
                    context,
                    "spouse_separate_disability_subtraction",
                    type="money",
                    label="Spouse's disability subtraction on separate return",
                    description="Disability income subtraction claimed by your spouse on their separate Virginia return, if any.",
                )
                if spouse_sep_disability is None or spouse_sep_disability <= dollars(0):
                    line_1 = 2

        spouse_fagi = fact(
            context,
            "spouse_separate_federal_adjusted_gross_income",
            type="money",
            label="Spouse's Federal Adjusted Gross Income (separate return)",
            description="Federal adjusted gross income from your spouse's separate federal return.",
        )
        spouse_conf_add = fact(
            context,
            "spouse_separate_conformity_addition",
            type="money",
            label="Spouse's conformity addition (separate return)",
            description="Conformity addition from your spouse's separate Virginia return, if applicable.",
        )
        spouse_conf_sub = fact(
            context,
            "spouse_separate_conformity_subtraction",
            type="money",
            label="Spouse's conformity subtraction (separate return)",
            description="Conformity subtraction from your spouse's separate Virginia return, if applicable.",
        )
        spouse_ss = fact(
            context,
            "spouse_separate_taxable_social_security_and_tier_1_railroad_benefits",
            type="money",
            label="Spouse's taxable Social Security and Tier 1 Railroad Retirement benefits (separate return)",
            description="Taxable Social Security and equivalent Tier 1 Railroad Retirement benefits from your spouse's separate federal return.",
        )
        line_2 = signed_fagi + (spouse_fagi if spouse_fagi is not None else dollars(0))
        line_3 = conf_add_val + (spouse_conf_add if spouse_conf_add is not None else dollars(0))
        line_5 = conf_sub_val + (spouse_conf_sub if spouse_conf_sub is not None else dollars(0))
        line_7 = ss_benefits + (spouse_ss if spouse_ss is not None else dollars(0))
        line_9 = dollars(75000)

    line_4 = line_2 + line_3
    line_6 = line_4 - line_5
    line_8 = line_6 - line_7

    if line_8 <= line_9:
        return value(
            dollars(12000),
            evidence=[
                ev_form,
                ev_you,
                ev_income_based,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
                ws_line_8,
                ws_line_9,
                ws_line_10,
            ],
        )

    line_11 = line_8 - line_9
    line_12 = dollars(12000) * line_1
    if line_11 >= line_12:
        return no_value(
            evidence=[
                ev_form,
                ev_you,
                ev_income_based,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
                ws_line_8,
                ws_line_9,
                ws_line_11,
                ws_line_12,
                ws_line_13,
            ],
        )

    reduced = line_12 - line_11
    if line_1 == 2:
        deduction = round_dollars(reduced / 2)
    else:
        deduction = round_dollars(reduced)

    if deduction <= dollars(0):
        return no_value(
            evidence=[
                ev_form,
                ev_you,
                ev_income_based,
                ws_line_1,
                ws_line_9,
                ws_line_11,
                ws_line_12,
                ws_line_13,
                ws_line_14,
                ws_line_15,
                ev_round,
            ],
        )

    return value(
        deduction,
        evidence=[
            ev_form,
            ev_you,
            ev_income_based,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4,
            ws_line_5,
            ws_line_6,
            ws_line_7,
            ws_line_8,
            ws_line_9,
            ws_line_11,
            ws_line_12,
            ws_line_14,
            ws_line_15,
            ev_round,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_55",
    type="money",
    mode="calculated",
    provides="age_deduction_spouse",
)
def age_deduction_spouse(context):
    ev_form = embedded("Age Deduction. See Instructions. Be sure to provide date of birth above.")
    ev_spouse = embedded("Spouse")
    ev_joint = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "2 = Joint",
    )
    ev_elig = instruction(
        "va.source_documents.2025_form_760_instructions.section_0035",
        "For the 2025\ntaxable year, taxpayers born on or before January 1, 1961,\nmay qualify to claim an age deduction based on their birth\ndate, filing status and income. A taxpayer who claims an age\ndeduction may NOT claim a disability income subtraction,\nCredit for Low-Income Individuals, Virginia Earned Income\nCredit, or Refundable Virginia Earned Income Credit.",
    )
    ev_married_elig = instruction(
        "va.source_documents.2025_form_760_instructions.section_0035",
        "For married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if one spouse claimed\na Credit for Low-Income Individuals, Virginia Earned Income\nCredit, or Refundable Virginia Earned Income Credit, even\nif filing separate returns.",
    )
    ev_1939 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0037",
        "On or before January 1, 1939: You may claim an age\ndeduction of $12,000. If you are married, each spouse\nborn on or before January 1, 1939, may claim a $12,000\nage deduction.",
    )
    ev_income_based = instruction(
        "va.source_documents.2025_form_760_instructions.section_0037",
        "On or between January 2, 1939, and January 1, 1961:\nYour age deduction is based on your income.",
    )
    ws_line_1 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "If both spouses are eligible to claim an income-based age deduction and both spouses\nare filing Virginia returns, regardless of whether you are filing jointly or separately: Enter 2",
    )
    ws_line_2 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "2. Enter your Federal Adjusted Gross Income (FAGI).\nA. Filing Status 1, Single: Enter your FAGI from your federal return.\nB. All Married Taxpayers: Enter the combined FAGI for you and your spouse",
    )
    ws_line_3 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "3. Enter your conformity addition, if applicable.\nA. Filing Status 1, Single: Enter your conformity addition.\nB. All Married Taxpayers: Enter the combined conformity addition for you and your spouse",
    )
    ws_line_4 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "4. Add Line 2 and Line 3 and enter the total.",
    )
    ws_line_5 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "5. Enter your conformity subtraction, if applicable.\nA. Filing Status 1, Single: Enter your conformity subtraction.\nB. All Married Taxpayers: Enter the combined conformity subtraction for you and your spouse",
    )
    ws_line_6 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "6. Subtract Line 5 from Line 4 and enter the difference.",
    )
    ws_line_7 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "7. Enter your Social Security and Tier 1 Railroad Benefits.\nA. Filing Status 1, Single: Enter taxable benefits from your federal return.\nB. All Married Taxpayers: Enter the combined taxable benefits for you and your spouse",
    )
    ws_line_8 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "8. Subtract Line 7 from Line 6 and enter the difference. This is your AFAGI.",
    )
    ws_line_9 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "9. Enter the income limit for your age deduction\nA. Filing Status 1, Single: enter $50,000\nB. All Married Taxpayers: enter $75,000",
    )
    ws_line_10 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "10. If Line 8 is less than Line 9, your AFAGI is below the threshold.\nA. Filing Status 1, Single: Enter $12,000 here and on your return.\nB. All Married Taxpayers: Enter $12,000 for each spouse claiming an income-based age",
    )
    ws_line_11 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "11. If Line 8 is greater than Line 9, subtract Line 9 from Line 8 and enter the difference.",
    )
    ws_line_12 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "12. Multiply Line 1 by $12,000 and enter the result.",
    )
    ws_line_13 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "13. If Line 11 is greater than Line 12: You do not qualify for an age deduction.\nIf married and you are computing an income-based age deduction for both spouses, neither spouse\nqualifies for an age deduction.",
    )
    ws_line_14 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "14. If Line 12 is greater than Line 11, subtract Line 11 from Line 12 and enter the difference.",
    )
    ws_line_15 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0036",
        "15. Married Taxpayers and both spouses are claiming an income-based age deduction:\nDivide Line 14 by 2.",
    )
    ev_round = instruction(
        "va.source_documents.2025_form_760_instructions.section_0031",
        "All amounts entered on your return must be rounded to\nthe nearest dollar.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    if filing_status != "2":
        return no_value(evidence=[ev_form, ev_spouse, ev_joint])

    spouse_birth_date = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_18",
        type="date",
    )
    if spouse_birth_date is None or spouse_birth_date > date("1961-01-01"):
        return no_value(evidence=[ev_form, ev_spouse, ev_elig])

    decline = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
        description="Elect to decline the age deduction and age 65 or older / blind exemptions so you may claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline is True:
        return no_value(evidence=[ev_form, ev_spouse, ev_elig, ev_married_elig])

    spouse_disability = fact(
        context,
        "spouse_disability_subtraction",
        type="money",
        label="Enter SPOUSE’s disability subtraction",
        description="Spouse's disability income subtraction claimed on Schedule ADJ, Line 5b.",
    )
    if spouse_disability is not None and spouse_disability > dollars(0):
        return no_value(evidence=[ev_form, ev_spouse, ev_elig, ev_married_elig])

    if spouse_birth_date <= date("1939-01-01"):
        return value(dollars(12000), evidence=[ev_form, ev_spouse, ev_elig, ev_1939])

    fagi_amount = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_50",
        type="money",
    )
    if fagi_amount is None:
        return no_value(evidence=[ev_form, ev_spouse, ev_income_based, ws_line_2])

    fagi_is_loss = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_49",
        type="boolean",
    )
    line_2 = dollars(0) - abs(fagi_amount) if fagi_is_loss is True else fagi_amount

    conf_add = fact(
        context,
        "conformity_addition",
        type="money",
        label="CONFORMITY ADDITION - SEE INSTRUCTIONS.",
        description="Conformity addition from Schedule ADJ, Line 2a.",
    )
    line_3 = conf_add if conf_add is not None else dollars(0)

    conf_sub = fact(
        context,
        "conformity_subtraction",
        type="money",
        label="CONFORMITY SUBTRACTION - SEE INSTRUCTIONS.",
        description="Conformity subtraction from Schedule ADJ, Line 6a.",
    )
    line_5 = conf_sub if conf_sub is not None else dollars(0)

    line_7 = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_57",
        type="money",
        blank="zero",
    )

    line_1 = 1
    taxpayer_birth_date = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_16",
        type="date",
    )
    taxpayer_income_based = (
        taxpayer_birth_date is not None
        and taxpayer_birth_date >= date("1939-01-02")
        and taxpayer_birth_date <= date("1961-01-01")
    )
    if taxpayer_income_based:
        taxpayer_disability = fact(
            context,
            "taxpayer_disability_subtraction",
            type="money",
            label="Enter YOUR disability subtraction",
            description="Your disability income subtraction claimed on Schedule ADJ, Line 5a.",
        )
        if taxpayer_disability is None or taxpayer_disability <= dollars(0):
            line_1 = 2

    line_4 = line_2 + line_3
    line_6 = line_4 - line_5
    line_8 = line_6 - line_7
    line_9 = dollars(75000)

    if line_8 <= line_9:
        return value(
            dollars(12000),
            evidence=[
                ev_form,
                ev_spouse,
                ev_income_based,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
                ws_line_8,
                ws_line_9,
                ws_line_10,
            ],
        )

    line_11 = line_8 - line_9
    line_12 = dollars(12000) * line_1
    if line_11 >= line_12:
        return no_value(
            evidence=[
                ev_form,
                ev_spouse,
                ev_income_based,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4,
                ws_line_5,
                ws_line_6,
                ws_line_7,
                ws_line_8,
                ws_line_9,
                ws_line_11,
                ws_line_12,
                ws_line_13,
            ],
        )

    reduced = line_12 - line_11
    if line_1 == 2:
        deduction = round_dollars(reduced / 2)
    else:
        deduction = round_dollars(reduced)

    if deduction <= dollars(0):
        return no_value(
            evidence=[
                ev_form,
                ev_spouse,
                ev_income_based,
                ws_line_1,
                ws_line_9,
                ws_line_11,
                ws_line_12,
                ws_line_13,
                ws_line_14,
                ws_line_15,
                ev_round,
            ],
        )

    return value(
        deduction,
        evidence=[
            ev_form,
            ev_spouse,
            ev_income_based,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4,
            ws_line_5,
            ws_line_6,
            ws_line_7,
            ws_line_8,
            ws_line_9,
            ws_line_11,
            ws_line_12,
            ws_line_14,
            ws_line_15,
            ev_round,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_56",
    type="money",
    mode="calculated",
    provides="age_deduction_total",
)
def age_deduction_total(context):
    you_deduction = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_54",
        type="money",
        blank="zero",
    )
    spouse_deduction = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_55",
        type="money",
        blank="zero",
    )
    ev_form = embedded("Age Deduction. See Instructions. Be sure to provide date of birth above.")
    ev_eq = embedded("You 00 + Spouse 00 = 4 00")
    total = you_deduction + spouse_deduction
    if total <= dollars(0):
        return no_value(evidence=[ev_form, ev_eq])
    return value(total, evidence=[ev_form, ev_eq])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_57', type='money', mode='user_entry')
def taxable_social_security_and_tier_1_railroad_benefits(context):
    amount = fact(context, 'taxable_social_security_and_tier_1_railroad_benefits', type='money', label='Social Security and equivalent Tier 1 Railroad Retirement benefits if taxable on federal return')
    return value(amount, evidence=[embedded('5.'), embedded('Social Security and equivalent Tier 1 Railroad Retirement benefits if taxable on federal return...........5'), instruction('va.source_documents.2025_form_760_instructions.section_0038', 'Enter the amount of taxable social security and/or Tier 1\nRailroad Retirement Act Benefits that you included in your\nfederal adjusted gross income.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_58', type='money', mode='user_entry')
def state_tax_refund_reported_federal_income(context):
    amount = fact(context, 'state_tax_refund_reported_federal_income', type='money', label='State Income Tax refund or overpayment credit (reported as income on federal return)')
    return value(amount, evidence=[embedded('6.'), embedded('State Income Tax refund or overpayment credit (reported as income on federal return).......................6'), instruction('va.source_documents.2025_form_760_instructions.section_0039', 'Enter the amount of any state income tax refund or overpayment\ncredit that you reported as income on your federal return.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_59', type='money', mode='copied')
def subtractions_from_schedule_adj(context):
    total_subtractions = semantic_value(context, 'schedule_adj_total_subtractions', type='money')
    evidence_source = [embedded('7.'), embedded('Subtractions from enclosed Schedule ADJ, Line 7...............................................................................7'), instruction('va.source_documents.2025_form_760_instructions.section_0040', 'If you reported any other subtractions on Virginia Schedule\nADJ, enter the total amount from Line 7 of Schedule ADJ.')]
    if total_subtractions is None:
        return no_value(evidence=[embedded('7.'), embedded('Subtractions from enclosed Schedule ADJ, Line 7...............................................................................7'), instruction('va.source_documents.2025_form_760_instructions.section_0040', 'If you reported any other subtractions on Virginia Schedule\nADJ, enter the total amount from Line 7 of Schedule ADJ.')])
    return value(total_subtractions, evidence=[embedded('7.'), embedded('Subtractions from enclosed Schedule ADJ, Line 7...............................................................................7'), instruction('va.source_documents.2025_form_760_instructions.section_0040', 'If you reported any other subtractions on Virginia Schedule\nADJ, enter the total amount from Line 7 of Schedule ADJ.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_60', type='money', mode='calculated', provides='add_lines_4_5_6_and_7')
def add_lines_4_5_6_and_7(context):
    line_4 = field(context, 'va.source_documents.2025_form_760.page_1.field_56', type='money', blank='zero')
    line_5 = field(context, 'va.source_documents.2025_form_760.page_1.field_57', type='money', blank='zero')
    line_6 = field(context, 'va.source_documents.2025_form_760.page_1.field_58', type='money', blank='zero')
    line_7 = field(context, 'va.source_documents.2025_form_760.page_1.field_59', type='money', blank='zero')
    total = line_4 + line_5 + line_6 + line_7
    return value(total, evidence=[embedded('8.'), embedded('Add Lines 4, 5, 6, and 7.......................................................................................................................8'), instruction('va.source_documents.2025_form_760_instructions.section_0041', 'Line 8 Add Lines 4, 5, 6, and 7 and enter the total.')])

@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_61",
    type="boolean",
    mode="calculated",
    provides="virginia_adjusted_gross_income_is_loss",
)
def virginia_adjusted_gross_income_is_loss(context):
    form_num = embedded("9.")
    form_label = embedded(
        "Virginia Adjusted Gross Income (VAGI) - Subtract Line 8 from Line 3. Enter the result on this line."
    )
    form_loss = embedded("loss")
    instr_vagi = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "Subtract Line 8 from Line 3 and enter the result.",
    )
    line_3_amount = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_53",
        type="money",
    )
    if line_3_amount is None:
        return no_value(evidence=[form_num, form_label, form_loss, instr_vagi])
    line_3_is_loss = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_52",
        type="boolean",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_60",
        type="money",
        blank="zero",
    )
    signed_line_3 = (dollars(0) - line_3_amount) if line_3_is_loss else line_3_amount
    vagi_signed = signed_line_3 - line_8
    if vagi_signed < dollars(0):
        return value(boolean(True), evidence=[form_num, form_label, form_loss, instr_vagi])
    return value(boolean(False), evidence=[form_num, form_label, form_loss, instr_vagi])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_62",
    type="money",
    mode="calculated",
    provides="virginia_adjusted_gross_income",
)
def virginia_adjusted_gross_income(context):
    form_num = embedded("9.")
    form_label = embedded(
        "Virginia Adjusted Gross Income (VAGI) - Subtract Line 8 from Line 3. Enter the result on this line."
    )
    instr_vagi = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "Subtract Line 8 from Line 3 and enter the result.",
    )
    line_3_amount = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_53",
        type="money",
    )
    if line_3_amount is None:
        return no_value(evidence=[form_num, form_label, instr_vagi])
    line_3_is_loss = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_52",
        type="boolean",
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_60",
        type="money",
        blank="zero",
    )
    signed_line_3 = (dollars(0) - line_3_amount) if line_3_is_loss else line_3_amount
    vagi_signed = signed_line_3 - line_8
    return value(abs(vagi_signed), evidence=[form_num, form_label, instr_vagi])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_63",
    type="money",
    mode="copied",
)
def itemized_deductions_from_schedule_a(context):
    form_label = embedded(
        "10. Itemized Deductions from Virginia Schedule A. See instructions.........................................................10"
    )
    instr_choice = instruction(
        "va.source_documents.2025_form_760_instructions.section_0043",
        "Do not complete Line 10 if\nclaiming the standard deduction.",
    )
    instr_line_10 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0044",
        "If you claimed itemized deductions, enter the amount from\nLine 19 of the Virginia Schedule A and enclose this schedule\nwith your return.",
    )
    itemized = semantic_value(context, "virginia_itemized_deductions", type="money")
    if itemized is None:
        return no_value(evidence=[form_label, instr_choice, instr_line_10])
    return value(itemized, evidence=[form_label, instr_choice, instr_line_10])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_64",
    type="money",
    mode="calculated",
    provides="standard_deduction",
)
def standard_deduction(context):
    form_label = embedded(
        "11. If you do not claim itemized deductions on Line 10, enter standard deduction. See instructions........11"
    )
    instr_status = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "1 = Single\n\n2 = Joint\n\n3 = Married filing separately",
    )
    instr_skip = instruction(
        "va.source_documents.2025_form_760_instructions.section_0043",
        "Do not complete Line 10 if\nclaiming the standard deduction. Skip to Line 11.",
    )
    instr_std = instruction(
        "va.source_documents.2025_form_760_instructions.section_0045",
        "Enter on Line 11 the amount listed below that corresponds\nwith your filing status.\n\nFiling Status 1\nEnter $8,750\n\nFiling Status 2\nEnter $17,500\n\nFiling Status 3\nEnter $8,750\n\nDo not complete Line 10 when claiming a\nstandard deduction.",
    )
    instr_dependent = instruction(
        "va.source_documents.2025_form_760_instructions.section_0048",
        "Dependent on Another’s Return If you can be claimed as\na dependent on the federal return of another taxpayer, your\nstandard deduction is limited to the amount of your earned\nincome. Enter the smaller of the amount of earned income\nor the standard deduction amount on Line 11.",
    )
    itemized = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_63",
        type="money",
    )
    if itemized is not None:
        return no_value(evidence=[form_label, instr_skip, instr_std])

    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    if status == "1" or status == "3":
        std_ded = dollars(8750)
    elif status == "2":
        std_ded = dollars(17500)
    else:
        return no_value(evidence=[form_label, instr_status, instr_std])

    is_dependent = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_24",
        type="boolean",
    )
    if is_dependent:
        earned_income = fact(
            context,
            "taxpayer_earned_income",
            type="money",
            label="Earned income",
            description="Your earned income for the taxable year (required if you can be claimed as a dependent on another taxpayer's federal return).",
        )
        earned_income_or_zero = earned_income if earned_income is not None else dollars(0)
        std_ded = max(dollars(0), min(earned_income_or_zero, std_ded))
        return value(
            std_ded,
            evidence=[form_label, instr_status, instr_skip, instr_std, instr_dependent],
        )

    return value(std_ded, evidence=[form_label, instr_status, instr_skip, instr_std])


@field_rule(
    target="va.source_documents.2025_form_760.page_1.field_65",
    type="money",
    mode="calculated",
    provides="exemptions_total_amount",
)
def exemptions_total_amount(context):
    form_label = embedded(
        "12. Exemptions. Sum of total from Exemption Section A plus Exemption Section B.................................12"
    )
    instr_exemptions = instruction(
        "va.source_documents.2025_form_760_instructions.section_0030",
        "Exemption Amount: Add the dollar amount from Section A\nto the dollar amount from Section B. Enter this amount on\nLine 12.",
    )
    instr_line_12 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0049",
        "Enter the sum of the total dollar amount from Exemption\nSection A and the total dollar amount from Exemption\nSection B.",
    )
    section_a_amount = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_42",
        type="money",
        blank="zero",
    )
    section_b_amount = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_48",
        type="money",
        blank="zero",
    )
    total = section_a_amount + section_b_amount
    return value(total, evidence=[form_label, instr_exemptions, instr_line_12])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_66', type='boolean', mode='copied')
def deductions_from_schedule_adj_is_loss(context):
    is_loss = semantic_value(context, 'total_deductions_is_loss', type='boolean')
    evidence = [embedded('13. Deductions from Schedule ADJ, Line 9...............................................................................................13'), embedded('loss')]
    if is_loss is None:
        return no_value(evidence=[embedded('13. Deductions from Schedule ADJ, Line 9...............................................................................................13'), embedded('loss')])
    return value(is_loss, evidence=[embedded('13. Deductions from Schedule ADJ, Line 9...............................................................................................13'), embedded('loss')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_67', type='money', mode='copied')
def deductions_from_schedule_adj(context):
    total_deductions = semantic_value(context, 'schedule_adj_total_deductions', type='money')
    evidence = [embedded('13. Deductions from Schedule ADJ, Line 9...............................................................................................13'), instruction('va.source_documents.2025_form_760_instructions.section_0050', 'If you reported any deductions on Schedule ADJ, enter the\ntotal amount from Line 9 of Schedule ADJ.')]
    if total_deductions is None:
        return no_value(evidence=[embedded('13. Deductions from Schedule ADJ, Line 9...............................................................................................13'), instruction('va.source_documents.2025_form_760_instructions.section_0050', 'If you reported any deductions on Schedule ADJ, enter the\ntotal amount from Line 9 of Schedule ADJ.')])
    return value(total_deductions, evidence=[embedded('13. Deductions from Schedule ADJ, Line 9...............................................................................................13'), instruction('va.source_documents.2025_form_760_instructions.section_0050', 'If you reported any deductions on Schedule ADJ, enter the\ntotal amount from Line 9 of Schedule ADJ.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_68', type='boolean', mode='calculated', provides='add_lines_10_11_12_and_13_is_loss')
def add_lines_10_11_12_and_13_is_loss(context):
    line_10 = field(context, 'va.source_documents.2025_form_760.page_1.field_63', type='money', blank='zero')
    line_11 = field(context, 'va.source_documents.2025_form_760.page_1.field_64', type='money', blank='zero')
    line_12 = field(context, 'va.source_documents.2025_form_760.page_1.field_65', type='money', blank='zero')
    line_13 = field(context, 'va.source_documents.2025_form_760.page_1.field_67', type='money', blank='zero')
    line_13_is_loss = field(context, 'va.source_documents.2025_form_760.page_1.field_66', type='boolean')
    evidence = [embedded('14. Add Lines 10, 11, 12, and 13.............................................................................................................14'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0051', 'Line 14 Add Lines 10, 11, 12, and 13 and enter the total.')]
    positive_deductions = line_10 + line_11 + line_12
    if line_13_is_loss is True and line_13 > positive_deductions:
        return value(True, evidence=[embedded('14. Add Lines 10, 11, 12, and 13.............................................................................................................14'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0051', 'Line 14 Add Lines 10, 11, 12, and 13 and enter the total.')])
    return value(False, evidence=[embedded('14. Add Lines 10, 11, 12, and 13.............................................................................................................14'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0051', 'Line 14 Add Lines 10, 11, 12, and 13 and enter the total.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_69', type='money', mode='calculated', provides='add_lines_10_11_12_and_13')
def add_lines_10_11_12_and_13(context):
    line_10 = field(context, 'va.source_documents.2025_form_760.page_1.field_63', type='money', blank='zero')
    line_11 = field(context, 'va.source_documents.2025_form_760.page_1.field_64', type='money', blank='zero')
    line_12 = field(context, 'va.source_documents.2025_form_760.page_1.field_65', type='money', blank='zero')
    line_13 = field(context, 'va.source_documents.2025_form_760.page_1.field_67', type='money', blank='zero')
    line_13_is_loss = field(context, 'va.source_documents.2025_form_760.page_1.field_66', type='boolean')
    evidence = [embedded('14. Add Lines 10, 11, 12, and 13.............................................................................................................14'), instruction('va.source_documents.2025_form_760_instructions.section_0051', 'Line 14 Add Lines 10, 11, 12, and 13 and enter the total.')]
    positive_deductions = line_10 + line_11 + line_12
    if line_13_is_loss is True:
        if line_13 > positive_deductions:
            result = line_13 - positive_deductions
        else:
            result = positive_deductions - line_13
    else:
        result = positive_deductions + line_13
    return value(result, evidence=[embedded('14. Add Lines 10, 11, 12, and 13.............................................................................................................14'), instruction('va.source_documents.2025_form_760_instructions.section_0051', 'Line 14 Add Lines 10, 11, 12, and 13 and enter the total.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_70', type='boolean', mode='calculated', provides='virginia_taxable_income_is_loss')
def virginia_taxable_income_is_loss(context):
    line_9 = field(context, 'va.source_documents.2025_form_760.page_1.field_62', type='money')
    evidence = [embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')]
    if line_9 is None:
        return no_value(evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
    line_9_is_loss = field(context, 'va.source_documents.2025_form_760.page_1.field_61', type='boolean')
    line_14 = field(context, 'va.source_documents.2025_form_760.page_1.field_69', type='money', blank='zero')
    line_14_is_loss = field(context, 'va.source_documents.2025_form_760.page_1.field_68', type='boolean')
    if line_9_is_loss:
        if line_14_is_loss:
            if line_9 > line_14:
                return value(True, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
            return value(False, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
        if line_9 > dollars(0) or line_14 > dollars(0):
            return value(True, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
        return value(False, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
    if line_14_is_loss:
        return value(False, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
    if line_14 > line_9:
        return value(True, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
    return value(False, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), embedded('loss'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])

@field_rule(target='va.source_documents.2025_form_760.page_1.field_71', type='money', mode='calculated', provides='virginia_taxable_income')
def virginia_taxable_income(context):
    line_9 = field(context, 'va.source_documents.2025_form_760.page_1.field_62', type='money')
    evidence = [embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')]
    if line_9 is None:
        return no_value(evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])
    line_9_is_loss = field(context, 'va.source_documents.2025_form_760.page_1.field_61', type='boolean')
    line_14 = field(context, 'va.source_documents.2025_form_760.page_1.field_69', type='money', blank='zero')
    line_14_is_loss = field(context, 'va.source_documents.2025_form_760.page_1.field_68', type='boolean')
    if line_9_is_loss:
        if line_14_is_loss:
            if line_14 >= line_9:
                result = line_14 - line_9
            else:
                result = line_9 - line_14
        else:
            result = line_9 + line_14
    elif line_14_is_loss:
        result = line_9 + line_14
    elif line_9 >= line_14:
        result = line_9 - line_14
    else:
        result = line_14 - line_9
    return value(result, evidence=[embedded('15. Virginia Taxable Income - Subtract Line 14 from Line 9.................................................................15'), instruction('va.source_documents.2025_form_760_instructions.section_0052', 'Subtract Line 14 from Line 9.')])

@field_rule(target='va.source_documents.2025_form_760.page_2.field_1', type='text', mode='copied')
def page_2_taxpayer_ssn(context):
    ssn = field(context, 'va.source_documents.2025_form_760.page_1.field_4', type='text')
    evidence = [embedded('Social Security Number')]
    if ssn is None:
        return no_value(evidence=[embedded('Social Security Number')])
    return value(ssn, evidence=[embedded('Social Security Number')])

@field_rule(target="va.source_documents.2025_form_760.page_2.field_2", type="money", mode="calculated",
            provides="tax_amount")
def line_16_amount_of_tax(context):
    form_text = embedded("16. Amount of Tax from Tax Table or Tax Rate Schedule (round to whole dollars)....................................16")
    method = instruction(
        "va.source_documents.2025_form_760_instructions.section_0053",
        "To compute your tax, you can use either the tax table or the\ntax rate schedule on Page 35, or use the Tax Calculator on\nthe Department\u2019s website.",
    )
    zero_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "If the amount\non Line 9 is less than the amount shown below for your filing",
    )
    zero_tax = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "enter \u201c0\u201d as your\ntax on Lines 16 and 18.",
    )
    single_threshold = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "Single and your VAGI is $11,950 or more",
    )
    joint_threshold = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "Married filing jointly and combined VAGI is $23,900\nor more",
    )
    separate_threshold = instruction(
        "va.source_documents.2025_form_760_instructions.section_0042",
        "Married filing separately and your VAGI is $11,950 or\nmore",
    )
    threshold_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0092",
        "If your Virginia Adjusted Gross Income is less than the filing threshold, do not use the rate schedule or tax table.",
    )
    schedule_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0092",
        "If your taxable income is $90,000, your tax is $720 + 5.75% of the amount over $17,000.",
    )
    rounding_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0092",
        "which should be rounded to $4,918.",
    )

    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    vagi = field(context, "va.source_documents.2025_form_760.page_1.field_62", type="money")
    vagi_loss = field(context, "va.source_documents.2025_form_760.page_1.field_61", type="boolean")

    if vagi is None or vagi_loss:
        return value(dollars(0), evidence=[form_text, zero_rule, zero_tax, threshold_rule])

    if status in ("2", "joint", "married_filing_jointly"):
        threshold = dollars(23900)
        threshold_cite = joint_threshold
    elif status in ("3", "married_filing_separately"):
        threshold = dollars(11950)
        threshold_cite = separate_threshold
    else:
        threshold = dollars(11950)
        threshold_cite = single_threshold

    if vagi < threshold:
        return value(dollars(0), evidence=[form_text, zero_rule, zero_tax, threshold_cite, threshold_rule])

    taxable = field(context, "va.source_documents.2025_form_760.page_1.field_71", type="money")
    taxable_loss = field(context, "va.source_documents.2025_form_760.page_1.field_70", type="boolean")
    if taxable is None or taxable_loss or taxable <= dollars(0):
        return value(dollars(0), evidence=[form_text, method])

    table_tax = lookup(context, "va.form760.tax_table", keys=[taxable], type="money", column="tax")
    if table_tax is not None:
        return value(table_tax, evidence=[form_text, method])

    base_tax = lookup(context, "va.form760.tax_rate_schedule", keys=[taxable], type="money", column="base_tax")
    rate = lookup(context, "va.form760.tax_rate_schedule", keys=[taxable], type="rate", column="rate")
    excess_over = lookup(context, "va.form760.tax_rate_schedule", keys=[taxable], type="money", column="excess_over")
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[form_text, method])
    tax = base_tax + rate * (taxable - excess_over)
    return value(round_dollars(tax), evidence=[form_text, method, schedule_rule, rounding_rule])

@field_rule(target="va.source_documents.2025_form_760.page_2.field_3", type="boolean", mode="user_entry")
def spouse_vagi_is_loss(context):
    form_title = embedded("17. Spouse Tax Adjustment (STA). Filing Status 2")
    form_vagi = embedded("only. Enter Spouse’s VAGI in box here")
    form_loss = embedded("loss")
    elig_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0054",
        "Couples filing jointly under Filing Status 2 may reduce their\ntax by up to $259 with the STA if both have taxable income\nto report and their combined taxable income on Line 15 is\nmore than $3,000.",
    )
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    if status != "2":
        return no_value(evidence=[form_title, form_vagi, form_loss, elig_instr])
    line_15_is_loss = field(context, "va.source_documents.2025_form_760.page_1.field_70", type="boolean")
    line_15 = field(context, "va.source_documents.2025_form_760.page_1.field_71", type="money")
    line_16 = field(context, "va.source_documents.2025_form_760.page_2.field_2", type="money")
    if (
        line_15 is None
        or line_15_is_loss is True
        or line_15 <= dollars(3000)
        or line_16 is None
        or line_16 <= dollars(0)
    ):
        return no_value(evidence=[form_title, form_vagi, form_loss, elig_instr])
    is_loss = fact(
        context,
        "spouse_vagi_is_loss",
        type="boolean",
        label="Spouse's VAGI is a loss",
        description="Indicate whether your spouse's separate Virginia Adjusted Gross Income (VAGI) entered on Line 17 is a loss.",
    )
    return value(is_loss, evidence=[form_title, form_vagi, form_loss, elig_instr])


@field_rule(target="va.source_documents.2025_form_760.page_2.field_4", type="money", mode="user_entry")
def spouse_vagi(context):
    form_title = embedded("17. Spouse Tax Adjustment (STA). Filing Status 2")
    form_vagi = embedded("only. Enter Spouse’s VAGI in box here")
    elig_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0054",
        "Couples filing jointly under Filing Status 2 may reduce their\ntax by up to $259 with the STA if both have taxable income\nto report and their combined taxable income on Line 15 is\nmore than $3,000.",
    )
    vagi_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0054",
        "Enter the computed STA amount on Line 17 of Form 760. You\nmust also enter the Virginia Adjusted Gross Income (VAGI)\nfor your spouse.",
    )
    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    if status != "2":
        return no_value(evidence=[form_title, form_vagi, elig_instr, vagi_instr])
    line_15_is_loss = field(context, "va.source_documents.2025_form_760.page_1.field_70", type="boolean")
    line_15 = field(context, "va.source_documents.2025_form_760.page_1.field_71", type="money")
    line_16 = field(context, "va.source_documents.2025_form_760.page_2.field_2", type="money")
    if (
        line_15 is None
        or line_15_is_loss is True
        or line_15 <= dollars(3000)
        or line_16 is None
        or line_16 <= dollars(0)
    ):
        return no_value(evidence=[form_title, form_vagi, elig_instr, vagi_instr])
    amount = fact(
        context,
        "spouse_vagi",
        type="money",
        label="Spouse's Virginia Adjusted Gross Income (VAGI)",
        description="Your spouse's separate Virginia Adjusted Gross Income (VAGI) for the Spouse Tax Adjustment on Line 17 (Filing Status 2 only).",
    )
    return value(amount, evidence=[form_title, form_vagi, elig_instr, vagi_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_5",
    type="money",
    mode="calculated",
    provides="spouse_tax_adjustment",
)
def spouse_tax_adjustment(context):
    form_title = embedded("17. Spouse Tax Adjustment (STA). Filing Status 2")
    form_sta = embedded("and STA amount on Line 17.")
    elig_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0054",
        "Couples filing jointly under Filing Status 2 may reduce their\ntax by up to $259 with the STA if both have taxable income\nto report and their combined taxable income on Line 15 is\nmore than $3,000.",
    )
    vagi_sum_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0047",
        "(The total of both columns should equal your combined VAGI reported on Line 9 of your 760)",
    )
    ws_line_1 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "1. Enter the portion of the Virginia Adjusted Gross Income (VAGI) on Line 9 of Form 760 that is related to\neach spouse.",
    )
    ws_line_2 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "2. Enter separate personal exemption amounts. Enter a 1 in the boxes that apply and multiply the total by $800.\nAdd $930 to the total to compute the personal exemptions for you and spouse.",
    )
    ws_line_3 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "3. Subtract Line 2 from Line 1. If either amount is 0 or less, stop here; you do not qualify for this credit",
    )
    ws_line_4_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "4. Enter the taxable income from Line 15 on Form 760",
    )
    ws_line_5a = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "5. Enter the smaller amount from Line 3 above. If this amount is larger than $17,000 and Line 4 is larger",
    )
    ws_line_5b = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "than $34,000, skip to Line 12 and enter $259 as the credit",
    )
    ws_line_6_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "6. Subtract Line 5 from Line 4 (if $0 or less, enter $0)",
    )
    ws_line_7_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "7. Divide the amount on Line 4 by 2.",
    )
    ws_line_8_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "8. Enter the tax on the smaller amount from Line 5 or Line 7. Refer to the tax table or rate schedule",
    )
    ws_line_9_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "9. Enter the tax on the larger amount from Line 6 or Line 7. Refer to the tax table or rate schedule",
    )
    ws_line_10_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "10. Add Lines 8 and 9.",
    )
    ws_line_11_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "11. Enter the tax from Line 16 on Form 760.",
    )
    ws_line_12_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "12. TAX ADJUSTMENT: Subtract Line 10 from Line 11. Enter this amount on Line 17 of Form 760",
    )
    ws_cap = instruction(
        "va.source_documents.2025_form_760_instructions.section_0046",
        "The Spouse Tax Adjustment cannot exceed $259",
    )
    schedule_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0092",
        "If your taxable income is $90,000, your tax is $720 + 5.75% of the amount over $17,000.",
    )
    rounding_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0092",
        "which should be rounded to $4,918.",
    )

    status = field(context, "va.source_documents.2025_form_760.page_1.field_36", type="choice")
    if status != "2":
        return no_value(evidence=[form_title, form_sta, elig_instr])

    line_15_is_loss = field(context, "va.source_documents.2025_form_760.page_1.field_70", type="boolean")
    line_15 = field(context, "va.source_documents.2025_form_760.page_1.field_71", type="money")
    line_16 = field(context, "va.source_documents.2025_form_760.page_2.field_2", type="money")
    if (
        line_15 is None
        or line_15_is_loss is True
        or line_15 <= dollars(3000)
        or line_16 is None
        or line_16 <= dollars(0)
    ):
        return no_value(evidence=[form_title, form_sta, elig_instr])

    line_9_is_loss = field(context, "va.source_documents.2025_form_760.page_1.field_61", type="boolean")
    line_9 = field(context, "va.source_documents.2025_form_760.page_1.field_62", type="money")
    spouse_vagi_is_loss = field(context, "va.source_documents.2025_form_760.page_2.field_3", type="boolean")
    spouse_vagi_amt = field(context, "va.source_documents.2025_form_760.page_2.field_4", type="money")
    if line_9 is None or spouse_vagi_amt is None:
        return no_value(evidence=[form_title, form_sta, elig_instr, ws_line_1, vagi_sum_instr])

    combined_vagi = (dollars(0) - abs(line_9)) if line_9_is_loss is True else line_9
    ws_line_1_spouse = (dollars(0) - abs(spouse_vagi_amt)) if spouse_vagi_is_loss is True else spouse_vagi_amt
    ws_line_1_you = combined_vagi - ws_line_1_spouse

    you_65 = field(context, "va.source_documents.2025_form_760.page_1.field_43", type="whole_number", blank="zero")
    spouse_65 = field(context, "va.source_documents.2025_form_760.page_1.field_44", type="whole_number", blank="zero")
    you_blind = field(context, "va.source_documents.2025_form_760.page_1.field_45", type="whole_number", blank="zero")
    spouse_blind = field(context, "va.source_documents.2025_form_760.page_1.field_46", type="whole_number", blank="zero")

    ws_line_2_you = (you_65 + you_blind) * dollars(800) + dollars(930)
    ws_line_2_spouse = (spouse_65 + spouse_blind) * dollars(800) + dollars(930)

    ws_line_3_you = ws_line_1_you - ws_line_2_you
    ws_line_3_spouse = ws_line_1_spouse - ws_line_2_spouse
    if ws_line_3_you <= dollars(0) or ws_line_3_spouse <= dollars(0):
        return no_value(
            evidence=[
                form_title,
                form_sta,
                elig_instr,
                vagi_sum_instr,
                ws_line_1,
                ws_line_2,
                ws_line_3,
            ]
        )

    ws_line_4 = line_15
    ws_line_5 = min(ws_line_3_you, ws_line_3_spouse)
    if ws_line_5 > dollars(17000) and ws_line_4 > dollars(34000):
        return value(
            min(dollars(259), line_16),
            evidence=[
                form_title,
                form_sta,
                elig_instr,
                vagi_sum_instr,
                ws_line_1,
                ws_line_2,
                ws_line_3,
                ws_line_4_instr,
                ws_line_5a,
                ws_line_5b,
                ws_cap,
            ],
        )

    ws_line_6 = max(dollars(0), ws_line_4 - ws_line_5)
    ws_line_7 = ws_line_4 / 2

    amt_8 = min(ws_line_5, ws_line_7)
    ws_line_8 = lookup(context, "va.form760.tax_table", keys=[amt_8], type="money", column="tax")
    if ws_line_8 is None:
        base_8 = lookup(context, "va.form760.tax_rate_schedule", keys=[amt_8], type="money", column="base_tax")
        rate_8 = lookup(context, "va.form760.tax_rate_schedule", keys=[amt_8], type="rate", column="rate")
        excess_8 = lookup(context, "va.form760.tax_rate_schedule", keys=[amt_8], type="money", column="excess_over")
        if base_8 is None or rate_8 is None or excess_8 is None:
            return no_value(
                evidence=[
                    form_title,
                    form_sta,
                    ws_line_7_instr,
                    ws_line_8_instr,
                    schedule_rule,
                ]
            )
        ws_line_8 = round_dollars(base_8 + rate_8 * (amt_8 - excess_8))

    amt_9 = max(ws_line_6, ws_line_7)
    ws_line_9 = lookup(context, "va.form760.tax_table", keys=[amt_9], type="money", column="tax")
    if ws_line_9 is None:
        base_9 = lookup(context, "va.form760.tax_rate_schedule", keys=[amt_9], type="money", column="base_tax")
        rate_9 = lookup(context, "va.form760.tax_rate_schedule", keys=[amt_9], type="rate", column="rate")
        excess_9 = lookup(context, "va.form760.tax_rate_schedule", keys=[amt_9], type="money", column="excess_over")
        if base_9 is None or rate_9 is None or excess_9 is None:
            return no_value(
                evidence=[
                    form_title,
                    form_sta,
                    ws_line_7_instr,
                    ws_line_9_instr,
                    schedule_rule,
                ]
            )
        ws_line_9 = round_dollars(base_9 + rate_9 * (amt_9 - excess_9))

    ws_line_10 = ws_line_8 + ws_line_9
    ws_line_11 = line_16
    ws_line_12 = max(dollars(0), min(dollars(259), ws_line_11 - ws_line_10))
    return value(
        ws_line_12,
        evidence=[
            form_title,
            form_sta,
            elig_instr,
            vagi_sum_instr,
            ws_line_1,
            ws_line_2,
            ws_line_3,
            ws_line_4_instr,
            ws_line_5a,
            ws_line_5b,
            ws_line_6_instr,
            ws_line_7_instr,
            ws_line_8_instr,
            ws_line_9_instr,
            ws_line_10_instr,
            ws_line_11_instr,
            ws_line_12_instr,
            ws_cap,
            schedule_rule,
            rounding_rule,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_6",
    type="money",
    mode="calculated",
    provides="net_amount_of_tax",
)
def line_18_net_amount_of_tax(context):
    ev_form = embedded(
        "18. Net Amount of Tax - Subtract Line 17 from Line 16........................................................................18"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0055",
        "Subtract Line 17 from Line 16 and enter the difference on\nLine 18.",
    )
    line_16 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_2",
        type="money",
    )
    if line_16 is None:
        return no_value(evidence=[ev_form, ev_instr])
    line_17 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_5",
        type="money",
        blank="zero",
    )
    net_tax = max(dollars(0), line_16 - line_17)
    return value(net_tax, evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_7",
    type="money",
    mode="user_entry",
)
def line_19a_taxpayer_virginia_withholding(context):
    amount = fact(
        context,
        "taxpayer_virginia_withholding",
        type="money",
        label="Your Virginia income tax withheld",
        description="Enter the amount of Virginia income tax withheld for 2025 from your Forms W-2, W-2G, 1099, and/or VK-1.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "19. Virginia income tax withheld for 2025. Enclose copies of Forms W-2, W-2G, 1099, and/or VK-1."
            ),
            embedded(
                "19a. Your Virginia withholding...........................................................................................................19a"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0056",
                "Enter the amount of Virginia tax withheld from your W-2,\n1099, and VK-1 form(s) in the box labeled “Your Virginia\nWithholding.”",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_8",
    type="money",
    mode="user_entry",
)
def line_19b_spouse_virginia_withholding(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    ev_form = embedded(
        "19b. Spouse’s Virginia withholding (Filing Status 2 only)..................................................................19b"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0057",
        "If filing a joint return, enter the amount of Virginia tax withheld\nfrom your spouse’s W-2, and VK-1 form(s) in the box labeled\n“Spouse’s Virginia Withholding.”",
    )
    if status != "2":
        return no_value(evidence=[ev_form, ev_instr])
    amount = fact(
        context,
        "spouse_virginia_withholding",
        type="money",
        label="Spouse’s Virginia income tax withheld",
        description="Enter the amount of Virginia income tax withheld for 2025 from your spouse's Forms W-2, W-2G, 1099, and/or VK-1 (Filing Status 2 only).",
    )
    return value(amount, evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_9",
    type="money",
    mode="user_entry",
)
def line_20_estimated_tax_payments(context):
    amount = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="Estimated tax payments for 2025",
        description="Enter the total estimated tax payments made for taxable year 2025 (paid with Form 760ES vouchers or online at www.tax.virginia.gov).",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "20. Estimated tax payments for taxable year 2025 (from Form 760ES)....................................................20"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0058",
                "To make estimated payments, file Form 760ES or file\nonline at www.tax.virginia.gov.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_10",
    type="money",
    mode="user_entry",
)
def line_21_prior_year_overpayment_applied_to_estimated_tax(context):
    amount = fact(
        context,
        "prior_year_overpayment_applied_to_estimated_tax",
        type="money",
        label="2024 overpayment applied to 2025 estimated tax",
        description="Enter the amount of your 2024 Virginia overpayment applied toward 2025 estimated tax.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "21. Amount of 2024 overpayment applied toward 2025 estimated tax......................................................21"
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0059",
                "Enter amount of 2024 overpayment applied toward 2025\nestimated tax.",
            ),
        ],
    )

@field_rule(target='va.source_documents.2025_form_760.page_2.field_11', type='money', mode='copied')
def extension_payments(context):
    payment = semantic_value(context, 'payment_amount', type='money')
    if payment is None:
        payment = fact(context, 'extension_payments_paid', type='money', label='Extension payments paid (Form 760IP or online)')
    evidence = [embedded('22. Extension Payments (from Form 760IP)..............................................................................................22'), instruction('va.source_documents.2025_form_760_instructions.section_0060', 'Enter the amount of tentative tax paid with your Form 760IP\nor the amount paid if you made an extension payment on\nthe Department’s website.')]
    if payment is None:
        return no_value(evidence=[embedded('22. Extension Payments (from Form 760IP)..............................................................................................22'), instruction('va.source_documents.2025_form_760_instructions.section_0060', 'Enter the amount of tentative tax paid with your Form 760IP\nor the amount paid if you made an extension payment on\nthe Department’s website.')])
    return value(payment, evidence=[embedded('22. Extension Payments (from Form 760IP)..............................................................................................22'), instruction('va.source_documents.2025_form_760_instructions.section_0060', 'Enter the amount of tentative tax paid with your Form 760IP\nor the amount paid if you made an extension payment on\nthe Department’s website.')])

@field_rule(target='va.source_documents.2025_form_760.page_2.field_12', type='money', mode='copied')
def low_income_or_earned_income_credit(context):
    credit = semantic_value(context, 'credit_for_low_income_individuals_or_earned_income_credit', type='money')
    evidence = [embedded('23. Tax Credit for Low-Income Individuals or Earned Income Credit from Sch. ADJ, Line 17 ......................23'), instruction('va.source_documents.2025_form_760_instructions.section_0061', 'If you claimed one of the above credits, enter the total amount\nfrom Line 17 of Schedule ADJ.')]
    if credit is None:
        return no_value(evidence=[embedded('23. Tax Credit for Low-Income Individuals or Earned Income Credit from Sch. ADJ, Line 17 ......................23'), instruction('va.source_documents.2025_form_760_instructions.section_0061', 'If you claimed one of the above credits, enter the total amount\nfrom Line 17 of Schedule ADJ.')])
    return value(credit, evidence=[embedded('23. Tax Credit for Low-Income Individuals or Earned Income Credit from Sch. ADJ, Line 17 ......................23'), instruction('va.source_documents.2025_form_760_instructions.section_0061', 'If you claimed one of the above credits, enter the total amount\nfrom Line 17 of Schedule ADJ.')])

@field_rule(target='va.source_documents.2025_form_760.page_2.field_13', type='money', mode='copied')
def credit_for_tax_paid_to_another_state(context):
    credit = semantic_value(context, 'total_credit', type='money')
    evidence = [embedded('24. Credit for Tax Paid to Another State from Schedule OSC, Line 21.'), embedded('You must enclose Schedule OSC and a copy of all other state returns...............................................24'), instruction('va.source_documents.2025_form_760_instructions.section_0062', 'Enter the amount of credit for tax paid to another state that\nyou claimed on Schedule OSC, Line 21.')]
    if credit is None:
        return no_value(evidence=[embedded('24. Credit for Tax Paid to Another State from Schedule OSC, Line 21.'), embedded('You must enclose Schedule OSC and a copy of all other state returns...............................................24'), instruction('va.source_documents.2025_form_760_instructions.section_0062', 'Enter the amount of credit for tax paid to another state that\nyou claimed on Schedule OSC, Line 21.')])
    return value(credit, evidence=[embedded('24. Credit for Tax Paid to Another State from Schedule OSC, Line 21.'), embedded('You must enclose Schedule OSC and a copy of all other state returns...............................................24'), instruction('va.source_documents.2025_form_760_instructions.section_0062', 'Enter the amount of credit for tax paid to another state that\nyou claimed on Schedule OSC, Line 21.')])

@field_rule(target='va.source_documents.2025_form_760.page_2.field_14', type='money', mode='copied')
def credits_from_schedule_cr(context):
    credits = semantic_value(context, 'total_current_year_credits', type='money')
    evidence = [embedded('25. Credits from enclosed Schedule CR, Section 5, Part 1, Line 1A.....................................................25'), instruction('va.source_documents.2025_form_760_instructions.section_0063', 'If you claimed any credits on Virginia Schedule CR, enter the\namount from Section 5, Part 1, Line 1A of Virginia Schedule\nCR.')]
    if credits is None:
        return no_value(evidence=[embedded('25. Credits from enclosed Schedule CR, Section 5, Part 1, Line 1A.....................................................25'), instruction('va.source_documents.2025_form_760_instructions.section_0063', 'If you claimed any credits on Virginia Schedule CR, enter the\namount from Section 5, Part 1, Line 1A of Virginia Schedule\nCR.')])
    return value(credits, evidence=[embedded('25. Credits from enclosed Schedule CR, Section 5, Part 1, Line 1A.....................................................25'), instruction('va.source_documents.2025_form_760_instructions.section_0063', 'If you claimed any credits on Virginia Schedule CR, enter the\namount from Section 5, Part 1, Line 1A of Virginia Schedule\nCR.')])

@field_rule(target='va.source_documents.2025_form_760.page_2.field_15', type='money', mode='calculated', provides='total_payments_and_credits')
def total_payments_and_credits(context):
    line_19a = field(context, 'va.source_documents.2025_form_760.page_2.field_7', type='money', blank='zero')
    line_19b = field(context, 'va.source_documents.2025_form_760.page_2.field_8', type='money', blank='zero')
    line_20 = field(context, 'va.source_documents.2025_form_760.page_2.field_9', type='money', blank='zero')
    line_21 = field(context, 'va.source_documents.2025_form_760.page_2.field_10', type='money', blank='zero')
    line_22 = field(context, 'va.source_documents.2025_form_760.page_2.field_11', type='money', blank='zero')
    line_23 = field(context, 'va.source_documents.2025_form_760.page_2.field_12', type='money', blank='zero')
    line_24 = field(context, 'va.source_documents.2025_form_760.page_2.field_13', type='money', blank='zero')
    line_25 = field(context, 'va.source_documents.2025_form_760.page_2.field_14', type='money', blank='zero')
    total = line_19a + line_19b + line_20 + line_21 + line_22 + line_23 + line_24 + line_25
    return value(total, evidence=[embedded('26. Add Lines 19a through 25.................................................................................................................26'), instruction('va.source_documents.2025_form_760_instructions.section_0064', 'Add the amounts on Lines 19a through 25.')])

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_16",
    type="money",
    mode="calculated",
    provides="tax_you_owe",
)
def line_27_tax_you_owe(context):
    ev_form = embedded(
        "27. If Line 26 is less than Line 18, subtract Line 26 from Line 18. This is the Tax You Owe.....................27"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0065",
        "If Line 26 is smaller than Line 18, subtract Line 26 from Line\n18. This is the amount of tax you owe.",
    )
    line_18 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_6",
        type="money",
    )
    if line_18 is None:
        return no_value(evidence=[ev_form, ev_instr])
    line_26 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_15",
        type="money",
        blank="zero",
    )
    if line_26 < line_18:
        return value(line_18 - line_26, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_17",
    type="money",
    mode="calculated",
    provides="tax_overpayment",
)
def line_28_tax_overpayment(context):
    ev_form = embedded(
        "28. If Line 18 is less than Line 26, subtract Line 18 from Line 26. This is Your Tax Overpayment...........28"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0066",
        "If Line 18 is smaller than Line 26, subtract Line 18 from Line\n26. This is the amount of tax you have overpaid.",
    )
    line_18 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_6",
        type="money",
    )
    if line_18 is None:
        return no_value(evidence=[ev_form, ev_instr])
    line_26 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_15",
        type="money",
        blank="zero",
    )
    if line_18 < line_26:
        return value(line_26 - line_18, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_18",
    type="money",
    mode="user_entry",
)
def line_29_overpayment_credited_to_next_year_estimated_tax(context):
    ev_form = embedded(
        "29. Amount of overpayment you want credited to next year’s estimated tax.............................................29"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0067",
        "If you would like some or all of your overpayment from Line\n28 credited to your estimated taxes for next year, enter the\namount on Line 29.",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_17",
        type="money",
    )
    if line_28 is None or line_28 <= dollars(0):
        return no_value(evidence=[ev_form, ev_instr])
    amount = fact(
        context,
        "overpayment_credited_to_next_year_estimated_tax",
        type="money",
        label="Amount of overpayment you want credited to next year’s estimated tax",
        description="Enter the portion of your Line 28 overpayment that you want credited to your 2026 Virginia estimated income tax.",
    )
    if amount is None or amount <= dollars(0):
        return no_value(evidence=[ev_form, ev_instr])
    return value(min(amount, line_28), evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_19",
    type="money",
    mode="copied",
)
def line_30_commonwealth_savers_contributions(context):
    ev_form_1 = embedded(
        "30. Commonwealth Savers (formerly Virginia529 and ABLE) Contributions"
    )
    ev_form_2 = embedded(
        "from Schedule VAC, Section I, Line 6..................................................................................................30"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0068",
        "If you would like to contribute some or all of your refund to one\nor more Commonwealth Savers accounts, enter the amount\nfrom Schedule VAC, Part I, Section B, Line 6.",
    )
    contributions = semantic_value(
        context,
        "total_commonwealth_savers_contributions",
        type="money",
    )
    if contributions is None:
        return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])
    return value(contributions, evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_20",
    type="money",
    mode="copied",
)
def line_31_other_voluntary_contributions(context):
    ev_form = embedded(
        "31. Other Voluntary Contributions from Schedule VAC, Section II, Line 14...............................................31"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0069",
        "If you contributed to one or more other voluntary contribution\norganizations listed in the income tax instructions, enter the\namount from Schedule VAC, Part II, Section D, Line 14.",
    )
    contributions = semantic_value(
        context,
        "total_voluntary_contributions",
        type="money",
    )
    if contributions is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(contributions, evidence=[ev_form, ev_instr])

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_21",
    type="boolean",
    mode="user_entry",
)
def form_760c_or_760f_enclosed(context):
    enclosed = fact(
        context,
        "form_760c_or_760f_enclosed",
        type="boolean",
        label="Form 760C or Form 760F enclosed",
        description="Indicate whether you completed and enclosed Form 760C or Form 760F with your return.",
    )
    return value(
        enclosed,
        evidence=[
            embedded("32. Addition to Tax, Penalty, and Interest from enclosed Schedule ADJ, Line 21."),
            embedded("enclose 760C or 760F and fill in oval"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0070",
                "If you\ncompleted Form 760C or Form 760F, fill in the oval and\nenclose a copy even if you have no addition to tax on Line\n18 of Schedule ADJ.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_22",
    type="money",
    mode="copied",
)
def addition_to_tax_penalty_and_interest(context):
    amount = semantic_value(
        context,
        "schedule_adj_total_addition_to_tax_penalty_and_interest",
        type="money",
    )
    form_cite = embedded("32. Addition to Tax, Penalty, and Interest from enclosed Schedule ADJ, Line 21.")
    instr_cite = instruction(
        "va.source_documents.2025_form_760_instructions.section_0070",
        "Enter the amount from Schedule ADJ, Line 21.",
    )
    if amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(amount, evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_23",
    type="boolean",
    mode="calculated",
    provides="no_consumer_sales_and_use_tax_due",
)
def line_33_no_consumer_sales_and_use_tax_due(context):
    ev_form = embedded("fill in oval if no sales and use tax is due")
    ev_instr_71 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0071",
        "If you do not owe sales tax, mark the\ncorresponding oval on your form.",
    )
    ev_instr_73 = instruction(
        "va.source_documents.2025_form_760_instructions.section_0073",
        "If you have no sales and\nuse tax to report, you must fill in the oval on Form 760, Line 33.",
    )
    use_tax = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_24",
        type="money",
        blank="zero",
    )
    if use_tax <= dollars(0):
        return value(boolean(True), evidence=[ev_form, ev_instr_71, ev_instr_73])
    return value(boolean(False), evidence=[ev_form, ev_instr_71, ev_instr_73])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_24",
    type="money",
    mode="calculated",
    provides="consumer_sales_and_use_tax",
)
def line_33_consumer_sales_and_use_tax(context):
    ev_form = embedded(
        "33. Sales and Use Tax is due on Internet, mail order, and out-of-state purchases (Consumer\u2019s Use Tax)."
    )
    ev_report = instruction(
        "va.source_documents.2025_form_760_instructions.section_0071",
        "Report any sales tax amount you\nowe on your return. If you do not owe sales tax, mark the\ncorresponding oval on your form.",
    )
    ev_table_rule = instruction(
        "va.source_documents.2025_form_760_instructions.section_0071",
        "You can use the table below to estimate the tax you owe for\npurchases under $1,000. For purchases of $1,000 or more\nuse the worksheet at the end of this section.",
    )
    ev_worksheet = instruction(
        "va.source_documents.2025_form_760_instructions.section_0073",
        "A. General\nMerchandise\n\nB. Food and\nPersonal Hygiene\n\n5.3%, 6.0%,\n6.3% or 7.0%*\n\nProducts\n\n1.0%\n1. Enter Taxable\nPurchases\n__________________\n__________________\n2. Multiply by sales\ntax rate\n__________________\n__________________\n3. Add Line 2,\nColumns A and B",
    )
    ev_enter_total = instruction(
        "va.source_documents.2025_form_760_instructions.section_0073",
        "Enter the total on Form 760, Line 33. If you have no sales and\nuse tax to report, you must fill in the oval on Form 760, Line 33.",
    )

    general_purchases = fact(
        context,
        "consumer_use_tax_general_purchases",
        type="money",
        label="Untaxed general merchandise purchases",
        description="Total untaxed Internet, mail order, and out-of-state purchases of general merchandise subject to Virginia consumer's use tax.",
    )
    food_purchases = fact(
        context,
        "consumer_use_tax_food_purchases",
        type="money",
        label="Untaxed food and personal hygiene purchases",
        description="Total untaxed Internet, mail order, and out-of-state purchases of eligible food for home consumption and personal hygiene products subject to Virginia consumer's use tax.",
    )

    if general_purchases is None and food_purchases is None:
        return no_value(evidence=[ev_form, ev_report, ev_enter_total])

    general_val = (
        general_purchases
        if general_purchases is not None and general_purchases > dollars(0)
        else dollars(0)
    )
    food_val = (
        food_purchases
        if food_purchases is not None and food_purchases > dollars(0)
        else dollars(0)
    )
    total_purchases = general_val + food_val
    if total_purchases <= dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_report, ev_enter_total])

    general_rate = None
    if general_val > dollars(0):
        rate_choice = choice(
            context,
            "consumer_use_tax_general_rate",
            label="Virginia general sales and use tax rate for your locality",
            description="Select the general Virginia sales and use tax rate applicable to your city or county.",
            options={
                "general_5_3_percent": "5.3% (General Virginia rate)",
                "general_6_percent": "6.0% (Northern Virginia, Hampton Roads, and Central Virginia regions)",
                "general_6_3_percent": "6.3% (Additional local option tax localities)",
                "general_7_percent": "7.0% (Historic Triangle region)",
            },
        )
        if rate_choice == "general_5_3_percent":
            general_rate = 0.053
        elif rate_choice == "general_6_percent":
            general_rate = 0.06
        elif rate_choice == "general_6_3_percent":
            general_rate = 0.063
        elif rate_choice == "general_7_percent":
            general_rate = 0.07
        else:
            return no_value(evidence=[ev_form, ev_report, ev_table_rule, ev_worksheet])

    if total_purchases < dollars(1000):
        if general_val > dollars(0):
            general_tax = lookup(
                context,
                "va.form760.sales_tax_estimation_table",
                keys=[general_val, general_rate],
                type="money",
                column="sales_tax",
            )
            if general_tax is None:
                return no_value(evidence=[ev_form, ev_report, ev_table_rule, ev_worksheet])
        else:
            general_tax = dollars(0)

        if food_val > dollars(0):
            food_tax = lookup(
                context,
                "va.form760.sales_tax_estimation_table",
                keys=[food_val, 0.01],
                type="money",
                column="sales_tax",
            )
            if food_tax is None:
                return no_value(evidence=[ev_form, ev_report, ev_table_rule, ev_worksheet])
        else:
            food_tax = dollars(0)

        total_tax = round_dollars(general_tax + food_tax)
        return value(
            total_tax,
            evidence=[ev_form, ev_report, ev_table_rule, ev_worksheet, ev_enter_total],
        )

    general_tax = general_val * general_rate if general_val > dollars(0) else dollars(0)
    food_tax = food_val * 0.01 if food_val > dollars(0) else dollars(0)
    total_tax = round_dollars(general_tax + food_tax)
    return value(
        total_tax,
        evidence=[ev_form, ev_report, ev_table_rule, ev_worksheet, ev_enter_total],
    )

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_25",
    type="money",
    mode="calculated",
    provides="add_lines_29_through_33",
)
def line_34_add_lines_29_through_33(context):
    ev_form = embedded(
        "34. Add Lines 29 through 33...................................................................................................................34"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0074",
        "Add Lines 29 through 33.",
    )
    line_29 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_19",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_33 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_24",
        type="money",
        blank="zero",
    )
    total = line_29 + line_30 + line_31 + line_32 + line_33
    return value(total, evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_26",
    type="boolean",
    mode="user_entry",
)
def line_35_paying_by_credit_or_debit_card(context):
    ev_form = embedded(
        "fill in oval if paying by credit or debit card - see instructions"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0078",
        "After you complete the transaction be sure to fill in the oval\non Line 35 indicating that you have arranged for a credit or\ndebit card payment.",
    )
    amount_owed = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_27",
        type="money",
    )
    if amount_owed is None or amount_owed <= dollars(0):
        return no_value(evidence=[ev_form, ev_instr])
    paying_by_card = fact(
        context,
        "paying_by_credit_or_debit_card",
        type="boolean",
        label="Paying by credit or debit card",
        description="Indicate whether you have arranged to pay the amount you owe on Line 35 by credit or debit card.",
    )
    return value(paying_by_card, evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_27",
    type="money",
    mode="calculated",
    provides="amount_you_owe",
)
def line_35_amount_you_owe(context):
    ev_form_1 = embedded(
        "35. If you owe tax on Line 27, add Lines 27 and 34. OR If Line 28 is less than Line 34, subtract Line 28"
    )
    ev_form_2 = embedded(
        "from Line 34. Enclose payment or pay at www.tax.virginia.gov............ AMOUNT YOU OWE ......35"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0075",
        "If you owe tax on Line 27, add Lines 27 and 34 and enter\nthe total. -OR- If Line 28 is less than Line 34, subtract Line\n28 from Line 34 and enter the difference.",
    )
    line_27 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_25",
        type="money",
        blank="zero",
    )
    if line_27 > dollars(0):
        return value(line_27 + line_34, evidence=[ev_form_1, ev_form_2, ev_instr])
    if line_28 < line_34:
        return value(line_34 - line_28, evidence=[ev_form_1, ev_form_2, ev_instr])
    return no_value(evidence=[ev_form_1, ev_form_2, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_28",
    type="money",
    mode="calculated",
    provides="your_refund",
)
def line_36_your_refund(context):
    ev_form = embedded(
        "36. If Line 28 is greater than Line 34, subtract Line 34 from Line 28............... YOUR REFUND...............36"
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0079",
        "If Line 28 is greater than Line 34, enter the difference in the\nbox. This is your refund.",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_17",
        type="money",
    )
    if line_28 is None:
        return no_value(evidence=[ev_form, ev_instr])
    line_34 = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_25",
        type="money",
        blank="zero",
    )
    if line_28 > line_34:
        return value(line_28 - line_34, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(target="va.source_documents.2025_form_760.page_2.field_29", type="choice", mode="choice")
def direct_deposit_account_type_checking(context):
    ev_header = embedded("DIRECT BANK DEPOSIT (refunds only)")
    ev_option = embedded("Checking")
    ev_check_fallback = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0080",
        "Get Your Refund Faster With Direct Deposit: Have your\nrefund deposited directly into your bank account. Fill in the\nbank account information and indicate whether the account\nnumber is for a checking or savings account.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_28",
        type="money",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    taxpayer_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_17",
        type="boolean",
    )
    spouse_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_19",
        type="boolean",
    )
    if (
        refund is None
        or refund <= dollars(0)
        or (
            taxpayer_deceased is True
            and (filing_status != "2" or spouse_deceased is True)
        )
    ):
        return no_value(evidence=[ev_header, ev_option, ev_check_fallback, ev_instr])
    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Direct deposit account type",
        description="Select whether the domestic bank account for direct deposit of your refund is a checking or savings account.",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value("checking", evidence=[ev_header, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_option, ev_check_fallback, ev_instr])


@field_rule(target="va.source_documents.2025_form_760.page_2.field_30", type="choice", mode="choice")
def direct_deposit_account_type_savings(context):
    ev_header = embedded("DIRECT BANK DEPOSIT (refunds only)")
    ev_option = embedded("Savings")
    ev_check_fallback = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0080",
        "Get Your Refund Faster With Direct Deposit: Have your\nrefund deposited directly into your bank account. Fill in the\nbank account information and indicate whether the account\nnumber is for a checking or savings account.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_28",
        type="money",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    taxpayer_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_17",
        type="boolean",
    )
    spouse_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_19",
        type="boolean",
    )
    if (
        refund is None
        or refund <= dollars(0)
        or (
            taxpayer_deceased is True
            and (filing_status != "2" or spouse_deceased is True)
        )
    ):
        return no_value(evidence=[ev_header, ev_option, ev_check_fallback, ev_instr])
    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Direct deposit account type",
        description="Select whether the domestic bank account for direct deposit of your refund is a checking or savings account.",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value("savings", evidence=[ev_header, ev_option, ev_instr])
    return no_value(evidence=[ev_header, ev_option, ev_check_fallback, ev_instr])


@field_rule(target="va.source_documents.2025_form_760.page_2.field_31", type="text", mode="user_entry")
def direct_deposit_routing_number(context):
    ev_header = embedded("DIRECT BANK DEPOSIT (refunds only)")
    ev_label = embedded("Bank Routing Transit Number")
    ev_check_fallback = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0080",
        "Bank Routing Number: Enter your bank’s 9-digit routing\ntransit number printed on the bottom of your check.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_28",
        type="money",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    taxpayer_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_17",
        type="boolean",
    )
    spouse_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_19",
        type="boolean",
    )
    if (
        refund is None
        or refund <= dollars(0)
        or (
            taxpayer_deceased is True
            and (filing_status != "2" or spouse_deceased is True)
        )
    ):
        return no_value(evidence=[ev_header, ev_label, ev_check_fallback, ev_instr])
    routing_number = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="Bank Routing Transit Number",
        description="Your domestic bank's 9-digit routing transit number for direct deposit of your refund.",
    )
    if routing_number is None:
        return no_value(evidence=[ev_header, ev_label, ev_check_fallback, ev_instr])
    return value(routing_number, evidence=[ev_header, ev_label, ev_instr])


@field_rule(target="va.source_documents.2025_form_760.page_2.field_32", type="text", mode="user_entry")
def direct_deposit_account_number(context):
    ev_header = embedded("DIRECT BANK DEPOSIT (refunds only)")
    ev_label = embedded("Bank Account Number")
    ev_check_fallback = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0080",
        "Bank Account Number: Enter your bank account number\nup to 17 digits. Do not enter hyphens, spaces or special\nsymbols. Enter the number from left to right and leave any\nunused boxes blank. Do not include the check number.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760.page_2.field_28",
        type="money",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    taxpayer_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_17",
        type="boolean",
    )
    spouse_deceased = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_19",
        type="boolean",
    )
    if (
        refund is None
        or refund <= dollars(0)
        or (
            taxpayer_deceased is True
            and (filing_status != "2" or spouse_deceased is True)
        )
    ):
        return no_value(evidence=[ev_header, ev_label, ev_check_fallback, ev_instr])
    account_number = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="Bank Account Number",
        description="Your domestic bank account number (up to 17 digits, no hyphens or spaces) for direct deposit of your refund.",
    )
    if account_number is None:
        return no_value(evidence=[ev_header, ev_label, ev_check_fallback, ev_instr])
    return value(account_number, evidence=[ev_header, ev_label, ev_instr])


@field_rule(target="va.source_documents.2025_form_760.page_2.field_33", type="boolean", mode="user_entry")
def authorize_tax_dept_discuss_with_preparer(context):
    authorized = fact(
        context,
        "authorize_tax_dept_discuss_with_preparer",
        type="boolean",
        label="Authorize Dept. of Taxation to discuss return with preparer",
        description="Indicate whether you authorize the Virginia Department of Taxation to discuss this return directly with your preparer.",
    )
    return value(
        authorized,
        evidence=[
            embedded(
                "I (We) authorize the Dept. of Taxation to discuss this return with my (our) preparer."
            ),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0081",
                "I (We) authorize the Department of Taxation to discuss\nmy (our) return with my (our) preparer. By marking this\noval you are authorizing the Department of Taxation to\nrespond directly to inquiries from your preparer without\ncontacting you separately for authorization.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_34",
    type="boolean",
    mode="user_entry",
)
def agree_to_obtain_form_1099g_online(context):
    ev_form = embedded("I agree to obtain my Form 1099-G at www.tax.virginia.gov.")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0081",
        "Mark this oval if you would\nlike to obtain your Form 1099-G/1099-INT statement\nelectronically instead of receiving a copy by mail.",
    )
    agree = fact(
        context,
        "agree_to_obtain_form_1099g_online",
        type="boolean",
        label="Agree to obtain Form 1099-G online",
        description="Indicate whether you agree to obtain your Form 1099-G/1099-INT statement electronically at www.tax.virginia.gov instead of by mail.",
    )
    return value(agree, evidence=[ev_form, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_35",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    ev_sig = embedded("Your Signature")
    ev_date = embedded("Date")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0082",
        "Be sure to sign and date your return. If filing jointly, both\nspouses must sign the return.",
    )
    sig_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Your Signature Date",
        description="Date you signed your Form 760 return.",
    )
    return value(sig_date, evidence=[ev_sig, ev_date, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_36",
    type="date",
    mode="user_entry",
)
def spouse_signature_date(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    ev_sig = embedded("Spouse’s Signature")
    ev_date = embedded("Date")
    ev_status = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "2 = Joint",
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0082",
        "Be sure to sign and date your return. If filing jointly, both\nspouses must sign the return.",
    )
    if status != "2":
        return no_value(evidence=[ev_sig, ev_date, ev_status, ev_instr])
    sig_date = fact(
        context,
        "spouse_signature_date",
        type="date",
        label="Spouse’s Signature Date",
        description="Date your spouse signed your joint Form 760 return (Filing Status 2 only).",
    )
    return value(sig_date, evidence=[ev_sig, ev_date, ev_status, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_37",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number(context):
    ev_your = embedded("Your")
    ev_phone = embedded("Phone")
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0082",
        "Include\nyour phone numbers in the spaces provided.",
    )
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Your Phone",
        description="Your telephone number.",
    )
    return value(phone, evidence=[ev_your, ev_phone, ev_instr])


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_38",
    type="text",
    mode="user_entry",
)
def spouse_phone_number(context):
    status = field(
        context,
        "va.source_documents.2025_form_760.page_1.field_36",
        type="choice",
    )
    ev_spouse = embedded("Spouse‘s")
    ev_phone = embedded("Phone")
    ev_status = instruction(
        "va.source_documents.2025_form_760_instructions.section_0029",
        "2 = Joint",
    )
    ev_instr = instruction(
        "va.source_documents.2025_form_760_instructions.section_0082",
        "Include\nyour phone numbers in the spaces provided.",
    )
    if status != "2":
        return no_value(evidence=[ev_spouse, ev_phone, ev_status, ev_instr])
    phone = fact(
        context,
        "spouse_phone_number",
        type="text",
        label="Spouse’s Phone",
        description="Your spouse's telephone number (Filing Status 2 only).",
    )
    return value(phone, evidence=[ev_spouse, ev_phone, ev_status, ev_instr])

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_39",
    type="text",
    mode="user_entry",
)
def identity_theft_pin(context):
    pin = fact(
        context,
        "identity_theft_pin",
        type="text",
        label="Virginia ID Theft PIN",
        description="Your 7-character Virginia personal identification number (PIN) issued for identity theft protection, if applicable.",
    )
    return value(
        pin,
        evidence=[
            embedded("ID Theft"),
            embedded("PIN"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0083",
                "While most taxpayers do not receive a Virginia\nPIN, if you are issued a Virginia PIN include all alphabetical\nand numerical characters on your return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_40",
    type="text",
    mode="user_entry",
)
def preparer_name(context):
    name = fact(
        context,
        "preparer_name",
        type="text",
        label="Preparer's Name",
        description="Name of the paid tax preparer, if someone was paid to prepare your return.",
    )
    return value(
        name,
        evidence=[
            embedded("Preparer’s Name"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0084",
                "If you paid someone to prepare your return, the preparer\nshould provide their contact information in the spaces\nprovided.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_41",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Preparer's Firm Name",
        description="Name of the paid tax preparer's firm, if applicable.",
    )
    return value(
        firm_name,
        evidence=[
            embedded("Firm Name"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0084",
                "If you paid someone to prepare your return, the preparer\nshould provide their contact information in the spaces\nprovided.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_42",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    phone_number = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Preparer's Phone Number",
        description="Contact telephone number of the paid tax preparer, if applicable.",
    )
    return value(
        phone_number,
        evidence=[
            embedded("Phone Number"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0084",
                "If you paid someone to prepare your return, the preparer\nshould provide their contact information in the spaces\nprovided.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_43",
    type="text",
    mode="user_entry",
)
def preparer_filing_election(context):
    filing_election = fact(
        context,
        "preparer_filing_election",
        type="text",
        label="Preparer Filing Election Code",
        description="Paid tax preparer's Filing Election code (Code 2, 4, 5, or 6) indicating why the return is not filed electronically.",
    )
    return value(
        filing_election,
        evidence=[
            embedded("Filing Election"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0084",
                "Paid tax preparers are required to complete the Filing Election\nfield located at the bottom of Page 2 of Form 760, using one\nof the codes below.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_760.page_2.field_44",
    type="text",
    mode="user_entry",
)
def preparer_ptin(context):
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer's PTIN",
        description="Preparer Tax Identification Number (PTIN) provided by the IRS for the paid tax preparer, if applicable.",
    )
    return value(
        ptin,
        evidence=[
            embedded("Preparer’s PTIN"),
            instruction(
                "va.source_documents.2025_form_760_instructions.section_0085",
                "Enter the preparer’s identification number provided by the\nIRS.",
            ),
        ],
    )
