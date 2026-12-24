@field_rule(target="va.source_documents.2025_form_760py.page_1.field_1", type="text", mode="user_entry")
def primary_taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="YOUR First Name")
    if first_name is None:
        return no_value(evidence=[embedded("YOUR First Name")])
    return value(first_name, evidence=[embedded("YOUR First Name")])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_2", type="text", mode="user_entry")
def primary_taxpayer_middle_initial(context):
    middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    if middle_initial is None:
        return no_value(evidence=[embedded("MI")])
    return value(middle_initial, evidence=[embedded("MI")])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_3", type="text", mode="user_entry")
def primary_taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    if last_name is None:
        return no_value(evidence=[embedded("Your Last Name")])
    return value(last_name, evidence=[embedded("Your Last Name")])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_4", type="boolean", mode="user_entry")
def primary_taxpayer_is_deceased(context):
    is_deceased = fact(context, "taxpayer_is_deceased", type="boolean", label="Check if deceased")
    if is_deceased is None:
        return no_value(evidence=[embedded("Check if deceased")])
    return value(is_deceased, evidence=[embedded("Check if deceased")])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_5", type="text", mode="user_entry")
def primary_taxpayer_suffix(context):
    suffix = fact(context, "primary_taxpayer_suffix", type="text", label="Suffix")
    if suffix is None:
        return no_value(evidence=[embedded("Suffix")])
    return value(suffix, evidence=[embedded("Suffix")])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_6", type="text", mode="user_entry")
def primary_taxpayer_ssn(context):
    form_quote = embedded("A Your Social Security Number")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "The Social Security Number entered in the “A: Your Social\nSecurity Number” box must be the number of the person\nwhose name is shown first on the return.",
    )
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
        description="Social Security Number of the person whose name is shown first on the return.",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(ssn, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_7", type="text", mode="user_entry")
def spouse_first_name(context):
    form_quote = embedded("SPOUSE’S First Name (filing status 2 or 4)")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return,\nFiling Status 2 or 4, enter the complete name of your spouse.\nIf you are married filing separate returns (Filing Status 3), DO\nNOT enter your spouse’s name in the spouse name boxes.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[form_quote, inst_quote])
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's first name",
        description="Spouse's first name (for Filing Status 2 or 4).",
    )
    if first_name is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(first_name, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_8", type="text", mode="user_entry")
def spouse_middle_initial(context):
    form_quote = embedded("MI")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return,\nFiling Status 2 or 4, enter the complete name of your spouse.\nIf you are married filing separate returns (Filing Status 3), DO\nNOT enter your spouse’s name in the spouse name boxes.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[form_quote, inst_quote])
    middle_initial = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="Spouse's middle initial",
        description="Spouse's middle initial (for Filing Status 2 or 4).",
    )
    if middle_initial is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(middle_initial, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_9", type="text", mode="user_entry")
def spouse_last_name(context):
    form_quote = embedded("Spouse’s Last Name")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return,\nFiling Status 2 or 4, enter the complete name of your spouse.\nIf you are married filing separate returns (Filing Status 3), DO\nNOT enter your spouse’s name in the spouse name boxes.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[form_quote, inst_quote])
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's last name",
        description="Spouse's last name (for Filing Status 2 or 4).",
    )
    if last_name is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(last_name, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_10", type="boolean", mode="user_entry")
def spouse_is_deceased(context):
    form_quote = embedded("Check if deceased")
    name_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return,\nFiling Status 2 or 4, enter the complete name of your spouse.\nIf you are married filing separate returns (Filing Status 3), DO\nNOT enter your spouse’s name in the spouse name boxes.",
    )
    deceased_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Check the “Deceased” box in the Spouse’s Last Name\nfield",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[form_quote, name_inst])
    is_deceased = fact(
        context,
        "spouse_is_deceased",
        type="boolean",
        label="Spouse deceased",
        description="Whether your spouse is deceased (for Filing Status 2 or 4).",
    )
    if is_deceased is None:
        return no_value(evidence=[form_quote, deceased_inst])
    return value(is_deceased, evidence=[form_quote, deceased_inst])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_11", type="text", mode="user_entry")
def spouse_suffix(context):
    form_quote = embedded("Suffix")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return,\nFiling Status 2 or 4, enter the complete name of your spouse.\nIf you are married filing separate returns (Filing Status 3), DO\nNOT enter your spouse’s name in the spouse name boxes.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[form_quote, inst_quote])
    suffix = fact(
        context,
        "spouse_suffix",
        type="text",
        label="Spouse's name suffix",
        description="Spouse's name suffix (for Filing Status 2 or 4).",
    )
    if suffix is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(suffix, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_12", type="text", mode="user_entry")
def spouse_ssn(context):
    form_quote = embedded("B Spouse's Social Security Number")
    joint_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Include your spouse’s name, Social Security Number\nand date of birth in the fields labeled for spouse.",
    )
    separate_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "Be sure to enter your spouse’s name on the line provided in\nthe Filing Status section and your spouse’s Social Security\nNumber in the name and address section of the return.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "3", "4"):
        return no_value(evidence=[form_quote, joint_inst, separate_inst])
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
        description="Spouse's Social Security Number (required for Filing Status 2, 3, or 4).",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, joint_inst, separate_inst])
    return value(ssn, evidence=[form_quote, joint_inst, separate_inst])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_13", type="date", mode="user_entry")
def primary_taxpayer_va_residence_start_date(context):
    heading_quote = embedded("Dates of VA Residence")
    label_quote = embedded("You - From")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return, enter the dates you and your spouse\nlived in Virginia during 2025. If you do not include these dates\nthe processing of your return will be delayed.",
    )
    start_date = fact(
        context,
        "primary_taxpayer_va_residence_start_date",
        type="date",
        label="Your Virginia residence start date",
        description="Date your Virginia residence began during 2025.",
    )
    if start_date is None:
        return no_value(evidence=[heading_quote, label_quote, inst_quote])
    return value(start_date, evidence=[heading_quote, label_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_14", type="date", mode="user_entry")
def primary_taxpayer_va_residence_end_date(context):
    heading_quote = embedded("Dates of VA Residence")
    label_quote = embedded("You - To")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return, enter the dates you and your spouse\nlived in Virginia during 2025. If you do not include these dates\nthe processing of your return will be delayed.",
    )
    end_date = fact(
        context,
        "primary_taxpayer_va_residence_end_date",
        type="date",
        label="Your Virginia residence end date",
        description="Date your Virginia residence ended during 2025.",
    )
    if end_date is None:
        return no_value(evidence=[heading_quote, label_quote, inst_quote])
    return value(end_date, evidence=[heading_quote, label_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_15", type="date", mode="user_entry")
def spouse_va_residence_start_date(context):
    heading_quote = embedded("Dates of VA Residence")
    label_quote = embedded("Spouse - From")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return, enter the dates you and your spouse\nlived in Virginia during 2025. If you do not include these dates\nthe processing of your return will be delayed.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[heading_quote, label_quote, inst_quote])
    start_date = fact(
        context,
        "spouse_va_residence_start_date",
        type="date",
        label="Spouse's Virginia residence start date",
        description="Date your spouse's Virginia residence began during 2025 (for Filing Status 2 or 4).",
    )
    if start_date is None:
        return no_value(evidence=[heading_quote, label_quote, inst_quote])
    return value(start_date, evidence=[heading_quote, label_quote, inst_quote])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_16", type="date", mode="user_entry")
def spouse_va_residence_end_date(context):
    heading_quote = embedded("Dates of VA Residence")
    label_quote = embedded("Spouse - To")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "If filing a joint return, enter the dates you and your spouse\nlived in Virginia during 2025. If you do not include these dates\nthe processing of your return will be delayed.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[heading_quote, label_quote, inst_quote])
    end_date = fact(
        context,
        "spouse_va_residence_end_date",
        type="date",
        label="Spouse's Virginia residence end date",
        description="Date your spouse's Virginia residence ended during 2025 (for Filing Status 2 or 4).",
    )
    if end_date is None:
        return no_value(evidence=[heading_quote, label_quote, inst_quote])
    return value(end_date, evidence=[heading_quote, label_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_17", type="text", mode="user_entry")
def present_home_street_address(context):
    form_quote = embedded("Present Home Address (Number and Street, or Rural Route)")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your street address. Do not enter a P.O. Box address\nunless mail is not delivered to your street address.",
    )
    address = fact(
        context,
        "street_address",
        type="text",
        label="Present home street address",
        description="Present home number and street, or rural route. Do not enter a P.O. Box unless mail is not delivered to your street address.",
    )
    if address is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(address, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_18", type="text", mode="user_entry")
def present_home_city(context):
    form_quote = embedded("City, Town or Post Office")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your complete name (including middle initial) and\nmailing address in the boxes provided.",
    )
    home_city = fact(
        context,
        "city",
        type="text",
        label="City, town, or post office",
        description="City, town, or post office of your present mailing address.",
    )
    if home_city is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(home_city, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_19", type="text", mode="user_entry")
def present_home_state(context):
    form_quote = embedded("State")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your complete name (including middle initial) and\nmailing address in the boxes provided.",
    )
    home_state = fact(
        context,
        "state",
        type="text",
        label="State",
        description="State of your present mailing address.",
    )
    if home_state is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(home_state, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_20", type="text", mode="user_entry")
def present_home_zip_code(context):
    form_quote = embedded("ZIP Code")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your complete name (including middle initial) and\nmailing address in the boxes provided.",
    )
    home_zip = fact(
        context,
        "zip_code",
        type="text",
        label="ZIP Code",
        description="ZIP Code of your present mailing address.",
    )
    if home_zip is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(home_zip, evidence=[form_quote, inst_quote])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_21", type="text", mode="user_entry")
def locality_code(context):
    form_quote = embedded("Locality Code")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter the 3-digit Locality Code found beginning on Page\n41. If you lived in more than one Virginia city or county or if\nyou did not live in Virginia on January 1, 2026, enter the\nname of the city or county in Virginia in which you last\nlived. This is not always the same as the city or county of\nyour mailing address.",
    )
    code = fact(
        context,
        "locality_code",
        type="text",
        label="Locality Code",
        description="3-digit Virginia Locality Code for the Virginia city or county in which you lived (or last lived).",
    )
    if code is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(code, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_22", type="text", mode="user_entry")
def primary_taxpayer_drivers_license_number(context):
    heading_quote = embedded("VA Driver’s License Information")
    customer_id_quote = embedded("Customer ID")
    you_quote = embedded("You")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    dl_number = fact(
        context,
        "primary_taxpayer_drivers_license_number",
        type="text",
        label="Your Virginia driver's license or ID card number",
        description="Your Virginia Driver's License or Virginia ID Card identification number (optional).",
    )
    if dl_number is None:
        return no_value(evidence=[heading_quote, customer_id_quote, you_quote, inst_quote])
    return value(dl_number, evidence=[heading_quote, customer_id_quote, you_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_23", type="text", mode="user_entry")
def spouse_drivers_license_number(context):
    heading_quote = embedded("VA Driver’s License Information")
    customer_id_quote = embedded("Customer ID")
    spouse_quote = embedded("Spouse")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[heading_quote, customer_id_quote, spouse_quote, inst_quote])
    dl_number = fact(
        context,
        "spouse_drivers_license_number",
        type="text",
        label="Spouse's Virginia driver's license or ID card number",
        description="Spouse's Virginia Driver's License or Virginia ID Card identification number (optional, for Filing Status 2 or 4).",
    )
    if dl_number is None:
        return no_value(evidence=[heading_quote, customer_id_quote, spouse_quote, inst_quote])
    return value(dl_number, evidence=[heading_quote, customer_id_quote, spouse_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_24", type="date", mode="user_entry")
def primary_taxpayer_drivers_license_issue_date(context):
    heading_quote = embedded("VA Driver’s License Information")
    issue_date_quote = embedded("Issue Date (mm-dd-yyyy)")
    you_quote = embedded("You")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    issue_date = fact(
        context,
        "primary_taxpayer_drivers_license_issue_date",
        type="date",
        label="Your Virginia driver's license or ID card issue date",
        description="Issue date of your Virginia Driver's License or Virginia ID Card (optional).",
    )
    if issue_date is None:
        return no_value(evidence=[heading_quote, issue_date_quote, you_quote, inst_quote])
    return value(issue_date, evidence=[heading_quote, issue_date_quote, you_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_25", type="date", mode="user_entry")
def spouse_drivers_license_issue_date(context):
    heading_quote = embedded("VA Driver’s License Information")
    issue_date_quote = embedded("Issue Date (mm-dd-yyyy)")
    spouse_quote = embedded("Spouse")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Enter your Virginia Driver’s License Identification number and\nIssue Date. If you do not have a Virginia driver’s license, but\nhave a Virginia ID Card, enter the identification number and\nissue date from the ID Card. If filing a joint return, enter the\ninformation for both spouses.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "4"):
        return no_value(evidence=[heading_quote, issue_date_quote, spouse_quote, inst_quote])
    issue_date = fact(
        context,
        "spouse_drivers_license_issue_date",
        type="date",
        label="Spouse's Virginia driver's license or ID card issue date",
        description="Issue date of spouse's Virginia Driver's License or Virginia ID Card (optional, for Filing Status 2 or 4).",
    )
    if issue_date is None:
        return no_value(evidence=[heading_quote, issue_date_quote, spouse_quote, inst_quote])
    return value(issue_date, evidence=[heading_quote, issue_date_quote, spouse_quote, inst_quote])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_26", type="boolean", mode="user_entry")
def is_amended_return(context):
    form_quote = embedded("Amended Return")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Amended Return: If you are filing an amended return,\ncheck the “amended return” box.",
    )
    amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Amended return",
        description="Whether you are filing an amended 2025 Virginia part-year resident return.",
    )
    if amended is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(amended, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_27", type="text", mode="user_entry")
def amended_return_reason_code(context):
    form_quote = embedded("Reason Code......")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Amended Return: If you are filing an amended return,\ncheck the “amended return” box. In addition, enter the\nappropriate amended return reason code (see below)\nin the box provided.",
    )
    amended = field(context, "va.source_documents.2025_form_760py.page_1.field_26", type="boolean")
    if amended is not True:
        return no_value(evidence=[form_quote, inst_quote])
    reason_code = fact(
        context,
        "amended_return_reason_code",
        type="text",
        label="Amended return reason code",
        description="2-digit Virginia amended return reason code (01 NOL, 02 Partnership Level Federal Adjustment, 03 Federal Return Amended or Adjusted, 04 Virginia Return Changes, 05 Pass-Through Entity Elective Tax Payment Credit, or 30 Other).",
    )
    if reason_code is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(reason_code, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_28", type="boolean", mode="user_entry")
def is_dependent_on_another_return(context):
    form_quote = embedded("Dependent on Another’s Return")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Dependent on Another’s Return: Check the box if you\ncan be claimed as a dependent on someone else’s return.",
    )
    is_dependent = fact(
        context,
        "is_dependent_on_another_return",
        type="boolean",
        label="Can be claimed as a dependent on another's return",
        description="Whether you can be claimed as a dependent on someone else's federal income tax return.",
    )
    if is_dependent is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(is_dependent, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_29", type="boolean", mode="user_entry")
def is_overseas_on_due_date(context):
    form_quote = embedded("Overseas on Due Date")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Overseas on Due Date: Check this box if you were\nliving or traveling outside the United States or Puerto\nRico (including serving in the military or naval service),\non May 1, 2026.",
    )
    overseas = fact(
        context,
        "overseas_on_due_date",
        type="boolean",
        label="Overseas on due date",
        description="Whether you were living or traveling outside the United States or Puerto Rico (including military or naval service) on May 1, 2026.",
    )
    if overseas is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(overseas, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_30", type="boolean", mode="user_entry")
def qualifying_farmer_fisherman_or_merchant_seaman(context):
    form_quote = embedded("Qualifying Farmer, Fisherman, or Merchant Seaman")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Qualifying Farmer, Fisherman or Merchant Seaman\nCheck this box if you are a self-employed farmer,\nfisherman or merchant seaman",
    )
    qualifying = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman, or merchant seaman",
        description="Whether you are a self-employed farmer, fisherman, or merchant seaman and at least 2/3 of your gross income is from those employments.",
    )
    if qualifying is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(qualifying, evidence=[form_quote, inst_quote])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_31", type="money", mode="user_entry")
def federal_earned_income_credit(context):
    form_quote = embedded("Earned Income Credit Claimed on federal return")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Earned Income Tax Credit Claimed on Federal Return\nIf you claimed Earned Income Tax Credit on your 2025\nfederal return, enter the amount claimed.",
    )
    eic_amount = fact(
        context,
        "federal_earned_income_credit_amount",
        type="money",
        label="Federal Earned Income Credit claimed",
        description="Amount of Earned Income Tax Credit claimed on your 2025 federal income tax return.",
    )
    if eic_amount is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(eic_amount, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_32", type="money", mode="user_entry")
def federal_taxable_social_security_combined(context):
    form_quote = embedded(
        "Combined Social Security for You and\nSpouse reported as taxable income on\nfederal return"
    )
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0025",
        "Combined Social Security for You and Spouse\nreported as taxable income on Federal Return: If\nyou reported taxable Social Security income on your\n2025 federal return, enter the combined amount.",
    )
    social_security = fact(
        context,
        "federal_taxable_social_security_combined",
        type="money",
        label="Combined taxable Social Security on federal return",
        description="Combined Social Security benefits for you and your spouse reported as taxable income on your 2025 federal income tax return.",
    )
    if social_security is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(social_security, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_33", type="boolean", mode="user_entry")
def authorize_sharing_info_dmas_vdss_vhbe(context):
    form_quote = embedded(
        "I/we authorize the sharing of certain information from Form 760PY and Schedule HCI with the Dept. of Medical Assistance Services (DMAS), the Dept. of Social Services\n(VDSS), and the Virginia Health Benefit Exchange (VHBE) to determine eligibility for medical assistance services or health coverage as described in the instructions."
    )
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0026",
        "If you would like for the Department of Taxation to disclose\ncertain information to DMAS , VDSS and the Virginia Health\nBenefit Exchange for the purposes set forth above, check\nthe box on Page 1 of Form 760PY.",
    )
    authorize_sharing = fact(
        context,
        "authorize_sharing_info_dmas_vdss_vhbe",
        type="boolean",
        label="Authorize sharing information with DMAS, VDSS, and VHBE",
        description="Whether you authorize the Department of Taxation to share certain information from Form 760PY and Schedule HCI with DMAS, VDSS, and the Virginia Health Benefit Exchange to determine eligibility for medical assistance services or health coverage.",
    )
    if authorize_sharing is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(authorize_sharing, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_34", type="choice", mode="user_entry")
def filing_status(context):
    form_quote = embedded("Filing Status Enter Filing Status Code in box below.")
    options_quote = embedded(
        "1 = Single (Column A) - Federal head of household?\nYES\n2 = Married, Filing Joint return (Column A)\n3 = Married, Filing Separate returns (Column A)\n4 = Married, Filing Separately on this combined return (Columns A and B)"
    )
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "Enter the correct number in the box to identify your filing\nstatus.",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        description="Virginia filing status for Form 760PY.",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint return",
            "married_filing_separately": "3 = Married, Filing Separate returns",
            "married_filing_combined": "4 = Married, Filing Separately on this combined return",
        },
    )
    if status == "single":
        return value("1", evidence=[form_quote, options_quote, inst_quote])
    if status == "married_filing_jointly":
        return value("2", evidence=[form_quote, options_quote, inst_quote])
    if status == "married_filing_separately":
        return value("3", evidence=[form_quote, options_quote, inst_quote])
    if status == "married_filing_combined":
        return value("4", evidence=[form_quote, options_quote, inst_quote])
    return no_value(evidence=[form_quote, options_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_35", type="boolean", mode="user_entry")
def is_federal_head_of_household(context):
    form_quote = embedded("1 = Single (Column A) - Federal head of household?\nYES")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "If you claimed the Head of Household filing status\non your federal return, check the “Single” filing status box",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if status_code != "1":
        return no_value(evidence=[form_quote, inst_quote])
    head_of_household = fact(
        context,
        "federal_head_of_household",
        type="boolean",
        label="Federal head of household",
        description="Whether you claimed the Head of Household filing status on your 2025 federal income tax return (Filing Status 1 only).",
    )
    if head_of_household is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(head_of_household, evidence=[form_quote, inst_quote])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_36", type="text", mode="user_entry")
def spouse_name_filing_status_3(context):
    form_quote = embedded(
        "If Filing Status 3, enter spouse's SSN in the Spouse's Social Security Number\nbox at top of form and, enter Spouse’s Name"
    )
    name_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0024",
        "Instead enter your spouse’s name on the Filing Status 3 line\nbelow the address box.",
    )
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "Be sure to enter your spouse’s name on the line provided in\nthe Filing Status section and your spouse’s Social Security\nNumber in the name and address section of the return.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if status_code != "3":
        return no_value(evidence=[form_quote, name_inst, status_inst])
    name = fact(
        context,
        "spouse_name",
        type="text",
        label="Spouse's name (Filing Status 3)",
        description="Spouse's full name when filing separate returns (Filing Status 3).",
    )
    if name is None:
        return no_value(evidence=[form_quote, name_inst, status_inst])
    return value(name, evidence=[form_quote, name_inst, status_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_37",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_a_personal",
)
def exemptions_section_a_personal(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("You/Spouse Dependents")
    row_quote = embedded("A - You\nEnter the numbers for both You\n\nand Spouse if Filing Status 2")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Enter the number of exemptions you are allowed in the\nappropriate boxes. If filing a joint return (Filing Status 2),\nenter the number for both spouses combined in the boxes in\nColumn A.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    taxpayer_personal = fact(
        context,
        "prorated_exemptions.personal_count.taxpayer",
        type="whole_number",
        label="Personal exemption (You)",
        description="Number of personal exemptions claimed for you (typically 1).",
    )
    your_count = whole_number(1) if taxpayer_personal is None else taxpayer_personal
    spouse_count = whole_number(0)
    if status_code == "2":
        spouse_personal = fact(
            context,
            "prorated_exemptions.personal_count.spouse",
            type="whole_number",
            label="Personal exemption (Spouse)",
            description="Number of personal exemptions claimed for your spouse (typically 1).",
        )
        spouse_count = whole_number(1) if spouse_personal is None else spouse_personal
    total = your_count + spouse_count
    return value(total, evidence=[heading_quote, col_quote, row_quote, inst_quote])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_38",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_a_dependents",
)
def exemptions_section_a_dependents(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("You/Spouse Dependents")
    row_quote = embedded("A - You\nEnter the numbers for both You\n\nand Spouse if Filing Status 2")
    general_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Enter the number of exemptions you are allowed in the\nappropriate boxes. If filing a joint return (Filing Status 2),\nenter the number for both spouses combined in the boxes in\nColumn A.",
    )
    dependents_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Dependents: Generally, you may claim the same number of\ndependent exemptions allowed on your federal return.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    taxpayer_dependents = fact(
        context,
        "prorated_exemptions.dependents_count.taxpayer",
        type="whole_number",
        label="Number of dependents (You)",
        description="Number of dependent exemptions claimed for you.",
    )
    your_count = whole_number(0) if taxpayer_dependents is None else taxpayer_dependents
    spouse_count = whole_number(0)
    if status_code == "2":
        spouse_dependents = fact(
            context,
            "prorated_exemptions.dependents_count.spouse",
            type="whole_number",
            label="Number of dependents (Spouse)",
            description="Number of dependent exemptions claimed for your spouse.",
        )
        spouse_count = whole_number(0) if spouse_dependents is None else spouse_dependents
    total = your_count + spouse_count
    return value(total, evidence=[heading_quote, col_quote, row_quote, general_inst, dependents_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_39",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_a_age_65",
)
def exemptions_section_a_age_65_or_over(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("65 or Over")
    row_quote = embedded("A - You\nEnter the numbers for both You\n\nand Spouse if Filing Status 2")
    general_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Enter the number of exemptions you are allowed in the\nappropriate boxes. If filing a joint return (Filing Status 2),\nenter the number for both spouses combined in the boxes in\nColumn A.",
    )
    age_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "65 or Over: To qualify for this additional personal exemption,\nyou must have been age 65 or older on or before January\n1, 2026.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    decline_65_a = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
    )
    if decline_65_a:
        return value(whole_number(0), evidence=[heading_quote, col_quote, row_quote, general_inst, age_inst])
    taxpayer_age_65 = fact(
        context,
        "prorated_exemptions.age_65_or_over_count.taxpayer",
        type="whole_number",
        label="Age 65 or over exemption (You)",
        description="Number of age 65 or older exemptions claimed for you.",
    )
    your_count = whole_number(0) if taxpayer_age_65 is None else taxpayer_age_65
    spouse_count = whole_number(0)
    if status_code == "2":
        spouse_age_65 = fact(
            context,
            "prorated_exemptions.age_65_or_over_count.spouse",
            type="whole_number",
            label="Age 65 or over exemption (Spouse)",
            description="Number of age 65 or older exemptions claimed for your spouse.",
        )
        spouse_count = whole_number(0) if spouse_age_65 is None else spouse_age_65
    total = your_count + spouse_count
    return value(total, evidence=[heading_quote, col_quote, row_quote, general_inst, age_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_40",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_a_blind",
)
def exemptions_section_a_blind(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("Blind")
    row_quote = embedded("A - You\nEnter the numbers for both You\n\nand Spouse if Filing Status 2")
    general_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Enter the number of exemptions you are allowed in the\nappropriate boxes. If filing a joint return (Filing Status 2),\nenter the number for both spouses combined in the boxes in\nColumn A.",
    )
    blind_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Blind: To qualify for the additional personal exemption for\nthe blind, you must have been considered blind for federal\nincome tax purposes.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    decline_bl_a = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
    )
    if decline_bl_a:
        return value(whole_number(0), evidence=[heading_quote, col_quote, row_quote, general_inst, blind_inst])
    taxpayer_blind = fact(
        context,
        "prorated_exemptions.blind_count.taxpayer",
        type="whole_number",
        label="Blind exemption (You)",
        description="Number of blind exemptions claimed for you.",
    )
    your_count = whole_number(0) if taxpayer_blind is None else taxpayer_blind
    spouse_count = whole_number(0)
    if status_code == "2":
        spouse_blind = fact(
            context,
            "prorated_exemptions.blind_count.spouse",
            type="whole_number",
            label="Blind exemption (Spouse)",
            description="Number of blind exemptions claimed for your spouse.",
        )
        spouse_count = whole_number(0) if spouse_blind is None else spouse_blind
    total = your_count + spouse_count
    return value(total, evidence=[heading_quote, col_quote, row_quote, general_inst, blind_inst])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_41",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_b_personal",
)
def exemptions_section_b_personal(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("You/Spouse Dependents")
    row_quote = embedded("B - Spouse\nFiling Status 4 Only")
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "When using Filing Status 4, each spouse must claim their\nown income, personal exemptions and, if allowable, any\nadditional exemption for age or blindness.",
    )
    exemptions_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Enter the number of exemptions you are allowed in the\nappropriate boxes.",
    )
    column_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if status_code != "4":
        return no_value(evidence=[heading_quote, col_quote, row_quote, status_inst, column_inst])
    spouse_personal = fact(
        context,
        "prorated_exemptions.personal_count.spouse",
        type="whole_number",
        label="Personal exemption (Spouse)",
        description="Number of personal exemptions claimed for your spouse (typically 1).",
    )
    spouse_count = whole_number(1) if spouse_personal is None else spouse_personal
    result = max(whole_number(0), spouse_count)
    return value(result, evidence=[heading_quote, col_quote, row_quote, status_inst, exemptions_inst, column_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_42",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_b_dependents",
)
def exemptions_section_b_dependents(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("You/Spouse Dependents")
    row_quote = embedded("B - Spouse\nFiling Status 4 Only")
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "Each spouse has a\nseparate exemption line.",
    )
    dependents_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Dependents: Generally, you may claim the same number of\ndependent exemptions allowed on your federal return.",
    )
    column_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if status_code != "4":
        return no_value(evidence=[heading_quote, col_quote, row_quote, status_inst, column_inst])
    spouse_dependents = fact(
        context,
        "prorated_exemptions.dependents_count.spouse",
        type="whole_number",
        label="Number of dependents (Spouse)",
        description="Number of dependent exemptions claimed for your spouse.",
    )
    spouse_count = whole_number(0) if spouse_dependents is None else spouse_dependents
    result = max(whole_number(0), spouse_count)
    return value(result, evidence=[heading_quote, col_quote, row_quote, status_inst, dependents_inst, column_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_43",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_b_age_65",
)
def exemptions_section_b_age_65_or_over(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("65 or Over")
    row_quote = embedded("B - Spouse\nFiling Status 4 Only")
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "When using Filing Status 4, each spouse must claim their\nown income, personal exemptions and, if allowable, any\nadditional exemption for age or blindness.",
    )
    age_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "65 or Over: To qualify for this additional personal exemption,\nyou must have been age 65 or older on or before January\n1, 2026.",
    )
    column_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if status_code != "4":
        return no_value(evidence=[heading_quote, col_quote, row_quote, status_inst, column_inst])
    decline_65_b = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
    )
    if decline_65_b:
        return value(whole_number(0), evidence=[heading_quote, col_quote, row_quote, status_inst, age_inst, column_inst])
    spouse_age_65 = fact(
        context,
        "prorated_exemptions.age_65_or_over_count.spouse",
        type="whole_number",
        label="Age 65 or over exemption (Spouse)",
        description="Number of age 65 or older exemptions claimed for your spouse.",
    )
    spouse_count = whole_number(0) if spouse_age_65 is None else spouse_age_65
    result = max(whole_number(0), spouse_count)
    return value(result, evidence=[heading_quote, col_quote, row_quote, status_inst, age_inst, column_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_44",
    type="whole_number",
    mode="calculated",
    provides="form760py_exemptions_b_blind",
)
def exemptions_section_b_blind(context):
    heading_quote = embedded("Exemptions Enter the number of exemptions being claimed.")
    col_quote = embedded("Blind")
    row_quote = embedded("B - Spouse\nFiling Status 4 Only")
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0027",
        "When using Filing Status 4, each spouse must claim their\nown income, personal exemptions and, if allowable, any\nadditional exemption for age or blindness.",
    )
    blind_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0028",
        "Blind: To qualify for the additional personal exemption for\nthe blind, you must have been considered blind for federal\nincome tax purposes.",
    )
    column_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    status_code = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if status_code != "4":
        return no_value(evidence=[heading_quote, col_quote, row_quote, status_inst, column_inst])
    decline_bl_b = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC",
    )
    if decline_bl_b:
        return value(whole_number(0), evidence=[heading_quote, col_quote, row_quote, status_inst, blind_inst, column_inst])
    spouse_blind = fact(
        context,
        "prorated_exemptions.blind_count.spouse",
        type="whole_number",
        label="Blind exemption (Spouse)",
        description="Number of blind exemptions claimed for your spouse.",
    )
    spouse_count = whole_number(0) if spouse_blind is None else spouse_blind
    result = max(whole_number(0), spouse_count)
    return value(result, evidence=[heading_quote, col_quote, row_quote, status_inst, blind_inst, column_inst])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_45", type="text", mode="user_entry")
def primary_taxpayer_birth_date_month(context):
    form_quote = embedded("Your Date of Birth (mm-dd-yyyy)")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0030",
        "If you are filing a joint\nreturn, enter your date of birth and your spouse’s date of\nbirth in the same order as your names and Social Security\nNumbers.",
    )
    birth_month = fact(
        context,
        "taxpayer.birth_date.month",
        type="text",
        label="Your birth month (MM)",
        description="Two-digit month of your date of birth (mm).",
    )
    if birth_month is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(birth_month, evidence=[form_quote, inst_quote])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_46", type="text", mode="user_entry")
def primary_taxpayer_birth_date_day(context):
    form_quote = embedded("Your Date of Birth (mm-dd-yyyy)")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0030",
        "Please be sure to provide this information. It is used to assist\nin the verification of taxpayer identity. If you are filing a joint\nreturn, enter your date of birth and your spouse’s date of\nbirth in the same order as your names and Social Security\nNumbers.",
    )
    birth_day = fact(
        context,
        "taxpayer.birth_date.day",
        type="text",
        label="Your birth day (dd)",
        description="Two-digit day of your date of birth (dd).",
    )
    if birth_day is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(birth_day, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_47", type="text", mode="user_entry")
def primary_taxpayer_birth_date_year(context):
    form_quote = embedded("Your Date of Birth (mm-dd-yyyy)")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0030",
        "Please be sure to provide this information. It is used to assist\nin the verification of taxpayer identity. If you are filing a joint\nreturn, enter your date of birth and your spouse’s date of\nbirth in the same order as your names and Social Security\nNumbers.",
    )
    birth_year = fact(
        context,
        "taxpayer.birth_date.year",
        type="text",
        label="Your birth year (yyyy)",
        description="Four-digit year of your date of birth (yyyy).",
    )
    if birth_year is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(birth_year, evidence=[form_quote, inst_quote])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_48", type="text", mode="user_entry")
def spouse_birth_date_month(context):
    form_quote = embedded("Spouse’s Birth Date (mm-dd-yyyy)")
    dob_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0030",
        "Please be sure to provide this information. It is used to assist\nin the verification of taxpayer identity. If you are filing a joint\nreturn, enter your date of birth and your spouse’s date of\nbirth in the same order as your names and Social Security\nNumbers.",
    )
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Enter your birth date in the boxes above Line 1 on Page 1. If\nfiling status 2, 3, or 4 enter birth date for both you and spouse.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "3", "4"):
        return no_value(evidence=[form_quote, dob_inst, status_inst])
    birth_month = fact(
        context,
        "spouse_birth_date_month",
        type="text",
        label="Spouse's birth month (mm)",
        description="Two-digit month of your spouse's date of birth (mm) (for Filing Status 2, 3, or 4).",
    )
    if birth_month is None:
        return no_value(evidence=[form_quote, dob_inst, status_inst])
    return value(birth_month, evidence=[form_quote, dob_inst, status_inst])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_49", type="text", mode="user_entry")
def spouse_birth_date_day(context):
    form_quote = embedded("Spouse’s Birth Date (mm-dd-yyyy)")
    dob_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0030",
        "Please be sure to provide this information. It is used to assist\nin the verification of taxpayer identity. If you are filing a joint\nreturn, enter your date of birth and your spouse’s date of\nbirth in the same order as your names and Social Security\nNumbers.",
    )
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Enter your birth date in the boxes above Line 1 on Page 1. If\nfiling status 2, 3, or 4 enter birth date for both you and spouse.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "3", "4"):
        return no_value(evidence=[form_quote, dob_inst, status_inst])
    birth_day = fact(
        context,
        "spouse_birth_date_day",
        type="text",
        label="Spouse's birth day (dd)",
        description="Two-digit day of your spouse's date of birth (dd) (for Filing Status 2, 3, or 4).",
    )
    if birth_day is None:
        return no_value(evidence=[form_quote, dob_inst, status_inst])
    return value(birth_day, evidence=[form_quote, dob_inst, status_inst])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_50", type="text", mode="user_entry")
def spouse_birth_date_year(context):
    form_quote = embedded("Spouse’s Birth Date (mm-dd-yyyy)")
    dob_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0030",
        "Please be sure to provide this information. It is used to assist\nin the verification of taxpayer identity. If you are filing a joint\nreturn, enter your date of birth and your spouse’s date of\nbirth in the same order as your names and Social Security\nNumbers.",
    )
    status_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Enter your birth date in the boxes above Line 1 on Page 1. If\nfiling status 2, 3, or 4 enter birth date for both you and spouse.",
    )
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    if filing_status not in ("2", "3", "4"):
        return no_value(evidence=[form_quote, dob_inst, status_inst])
    birth_year = fact(
        context,
        "spouse_birth_date_year",
        type="text",
        label="Spouse's birth year (yyyy)",
        description="Four-digit year of your spouse's date of birth (yyyy) (for Filing Status 2, 3, or 4).",
    )
    if birth_year is None:
        return no_value(evidence=[form_quote, dob_inst, status_inst])
    return value(birth_year, evidence=[form_quote, dob_inst, status_inst])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_51", type="money", mode="copied")
def line_1_spouse_federal_adjusted_gross_income(context):
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    form_source = embedded("Federal Adjusted Gross Income from Schedule of Income, Part 1, Line 7, Column 1......... 1")
    col_b_source = embedded("Filing Status 4 ONLY")
    column_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Filing Status 4\nEnter the amount from Schedule of Income, Part 1, Line\n7, Column B1, on Line 1, Column B, and enter the amount\nfrom Line 7, Column A1, on Line 1, Column A.",
    )
    if filing_status != "4":
        return no_value(evidence=[col_b_source, column_rule])
    amount = semantic_value(context, "spouse.income.federal_adjusted_gross_income.federal", type="money")
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_52", type="money", mode="copied")
def line_1_primary_federal_adjusted_gross_income(context):
    form_source = embedded("Federal Adjusted Gross Income from Schedule of Income, Part 1, Line 7, Column 1......... 1")
    inst_status_123 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Filing Status 1, 2 or 3\nEnter the amount from Schedule of Income, Part 1, Line 7,\nColumn A1, on Line 1, Column A.",
    )
    inst_status_4 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Filing Status 4\nEnter the amount from Schedule of Income, Part 1, Line\n7, Column B1, on Line 1, Column B, and enter the amount\nfrom Line 7, Column A1, on Line 1, Column A.",
    )
    amount = semantic_value(context, "income.federal_adjusted_gross_income.federal", type="money")
    if amount is None:
        return no_value(evidence=[form_source, inst_status_123, inst_status_4])
    return value(amount, evidence=[form_source, inst_status_123, inst_status_4])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_53", type="money", mode="copied")
def line_2_spouse_additions(context):
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    form_source = embedded("Additions from Schedule 760PY ADJ, Line 3......................................................................... 2")
    col_b_source = embedded("Filing Status 4 ONLY")
    column_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "If you reported any additions on Virginia Schedule 760PY\nADJ, enter the total amount from Line 3 of Schedule 760PY\nADJ.",
    )
    if filing_status != "4":
        return no_value(evidence=[col_b_source, column_rule])
    amount = semantic_value(context, "spouse_total_additions", type="money")
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_54", type="money", mode="copied")
def line_2_primary_additions(context):
    form_source = embedded("Additions from Schedule 760PY ADJ, Line 3......................................................................... 2")
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "If you reported any additions on Virginia Schedule 760PY\nADJ, enter the total amount from Line 3 of Schedule 760PY\nADJ.",
    )
    amount = semantic_value(context, "primary_total_additions", type="money")
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_55",
    type="money",
    mode="calculated",
    provides="spouse_income_and_additions",
)
def spouse_income_and_additions(context):
    line_1 = field(context, "va.source_documents.2025_form_760py.page_1.field_51", type="money")
    line_2 = field(context, "va.source_documents.2025_form_760py.page_1.field_53", type="money", blank="zero")
    source = embedded("Add Lines 1 and 2")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(line_1 + line_2, evidence=[source])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_56",
    type="money",
    mode="calculated",
    provides="income_and_additions",
)
def income_and_additions(context):
    line_1 = field(context, "va.source_documents.2025_form_760py.page_1.field_52", type="money")
    line_2 = field(context, "va.source_documents.2025_form_760py.page_1.field_54", type="money", blank="zero")
    source = embedded("Add Lines 1 and 2")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(line_1 + line_2, evidence=[source])

@field_rule(target='va.source_documents.2025_form_760py.page_1.field_57', type='money', mode='calculated', provides='qualifying_age_deduction')
def qualifying_age_deduction(context):
    form_quote = embedded("Qualifying Age Deduction. Enter Birth Dates above. Complete Age Deduction\nWorksheet in instructions. Enter Spouse's Age Deduction on Line 4b, Column B when\nusing Filing Status 4 ONLY. Otherwise, claim Your Age Deduction on Line 4a, Column\nA and Spouse's on Line 4b, Column A.................................................................................")
    placement_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0031', 'If filing status 4, enter your age deduction on Line 4a, Column\nA and the deduction for spouse on Line 4b, Column B.\nOtherwise, claim Your Age Deduction on Line 4a, Column A\nand Spouse’s on Line 4b, Column A.')
    eligibility_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0050', 'For 2025, taxpayers born on or before January 1, 1961,\nmay qualify to claim an age deduction based on birth date,\nfiling status and income. A taxpayer who qualifies to claim\nan age deduction may NOT also claim a disability income\nsubtraction, Credit for Low-Income Individuals, or Virginia\nearned income credit.\n\nFor married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if 1 spouse claimed a\nCredit for Low-Income Individuals or Virginia earned income\ncredit, even if filing separate returns. Claim the deduction or\nsubtraction that gives you the greatest tax benefit.')
    fixed_age_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0050', 'On or before January 1, 1939\nYour age deduction is not income based. You may claim\nan age deduction of $12,000. If you are married, each\nspouse born on or before January 1, 1939, may claim a\n$12,000 age deduction. For a spouse born after January\n1, 1939, the age deduction for that spouse is based on\nthe criteria below.\n\nMultiply the age deduction by the ratio amount from\nthe Ratio Schedule on Page 39 when computing the\ndeduction amount. Enter the adjusted amount on Form\n760PY, Line 4.')
    worksheet_line_1 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '•If both spouses are eligible to claim an income-based age deduction and both spouses\nare filing Virginia returns, regardless of whether you are filing jointly or separately: Enter 2.')
    worksheet_line_2 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '2.Enter your Federal Adjusted Gross Income (FAGI).\nA.Filing Status 1, Single: Enter your FAGI from your federal return.\nB.All Married Taxpayers: Enter the combined FAGI for you and your spouse\nfrom your federal return(s).')
    worksheet_line_9 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '9.Enter the income limit for your age deduction\nA.Filing Status 1, Single: Enter $50,000\nB.All Married Taxpayers: Enter $75,000')
    worksheet_line_12 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '12. Multiply Line 1 by $12,000 and enter the result.')
    worksheet_step_15 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', 'Married taxpayers and both spouses\nSpouse\nclaiming an income based age deduction: Divide Line 14 by 2 and\nenter on “You” and “Spouse” rows in Column A.\nEnter the ratio amount from the Ratio Schedule on Page 39 for the date\nyou moved into or out of Virginia in the applicable row in Column B.You\nMultiply Column A by Column B and enter the result in both Column\nC and on Form 760PY, Line 4.')
    ratio_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0053', 'RATIO SCHEDULE FOR PRORATING PERSONAL EXEMPTIONS')
    filing_status = field(context, 'va.source_documents.2025_form_760py.page_1.field_34', type='choice')
    p_month = field(context, 'va.source_documents.2025_form_760py.page_1.field_45', type='text')
    p_day = field(context, 'va.source_documents.2025_form_760py.page_1.field_46', type='text')
    p_year = field(context, 'va.source_documents.2025_form_760py.page_1.field_47', type='text')
    if p_year is None or p_year == '' or p_month is None or (p_month == '') or (p_day is None) or (p_day == ''):
        return no_value(evidence=[form_quote, eligibility_inst])
    p_is_jan_1 = p_month in ('1', '01') and p_day in ('1', '01')
    p_fixed_eligible = p_year < '1939' or (p_year == '1939' and p_is_jan_1)
    p_income_eligible = not p_fixed_eligible and (p_year < '1961' or (p_year == '1961' and p_is_jan_1))
    if not p_fixed_eligible and (not p_income_eligible):
        return no_value(evidence=[form_quote, eligibility_inst])
    if filing_status == '3':
        spouse_claimed_credit = fact(context, 'spouse_claimed_low_income_or_eic_separate', type='boolean', label='Spouse claimed Credit for Low-Income Individuals or Virginia EIC on separate return', description='Whether your spouse claimed the Credit for Low-Income Individuals or Virginia Earned Income Credit on a separate return.')
        if spouse_claimed_credit is True:
            return no_value(evidence=[form_quote, eligibility_inst])
    decline_for_credit = election(context, 'decline_age_deduction_for_low_income_or_eic', label='Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC', description='Elect to decline the Qualifying Age Deduction in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.')
    if decline_for_credit is True:
        return no_value(evidence=[form_quote, eligibility_inst])
    year_start = date('2025-01-01')
    year_end = date('2025-12-31')
    p_start = field(context, 'va.source_documents.2025_form_760py.page_1.field_13', type='date')
    p_end = field(context, 'va.source_documents.2025_form_760py.page_1.field_14', type='date')
    p_ratio = None
    if p_start is not None and p_end is not None:
        if p_start <= year_start and p_end >= year_end:
            p_ratio = 1
        elif p_start > year_start and p_end >= year_end:
            p_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', p_start], type='rate', column='exemption_ratio')
        elif p_start <= year_start and p_end < year_end:
            p_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', p_end], type='rate', column='exemption_ratio')
        elif p_start > year_start and p_end < year_end:
            p_ratio_in = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', p_start], type='rate', column='exemption_ratio')
            p_ratio_out = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', p_end], type='rate', column='exemption_ratio')
            if p_ratio_in is not None and p_ratio_out is not None:
                p_ratio = max(0, round_rate(p_ratio_in + p_ratio_out - 1, 3))
    if p_ratio is None:
        p_ratio = semantic_value(context, 'prorated_exemptions.ratio', type='rate')
    if p_ratio is None:
        return no_value(evidence=[form_quote, fixed_age_inst, ratio_inst])
    if p_fixed_eligible:
        p_disab_wages = fact(context, 'primary_disability_income_wages', type='money', label='Your qualifying disability income', description='Your qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.')
        p_disab = dollars(0) if p_disab_wages is None else max(dollars(0), p_disab_wages)
        p_fixed_deduction = round_dollars(dollars(12000) * p_ratio)
        if p_disab > p_fixed_deduction or p_fixed_deduction <= dollars(0):
            return no_value(evidence=[form_quote, eligibility_inst, fixed_age_inst, ratio_inst])
        return value(p_fixed_deduction, evidence=[form_quote, placement_inst, eligibility_inst, fixed_age_inst, ratio_inst])
    if filing_status not in ('1', '2', '3', '4'):
        return no_value(evidence=[form_quote, placement_inst, worksheet_line_2])
    fagi_a = field(context, 'va.source_documents.2025_form_760py.page_1.field_52', type='money')
    if filing_status in ('1', '2'):
        if fagi_a is None:
            return no_value(evidence=[form_quote, worksheet_line_2])
        combined_fagi = fagi_a
    elif filing_status == '4':
        fagi_b = field(context, 'va.source_documents.2025_form_760py.page_1.field_51', type='money')
        if fagi_a is None and fagi_b is None:
            return no_value(evidence=[form_quote, worksheet_line_2])
        combined_fagi = (dollars(0) if fagi_a is None else fagi_a) + (dollars(0) if fagi_b is None else fagi_b)
    else:
        if fagi_a is None:
            return no_value(evidence=[form_quote, worksheet_line_2])
        spouse_fagi_sep = fact(context, 'spouse_separate_federal_adjusted_gross_income', type='money', label="Spouse's Federal Adjusted Gross Income (separate return)", description="Spouse's federal adjusted gross income from spouse's separate federal return.")
        if spouse_fagi_sep is None:
            return no_value(evidence=[form_quote, worksheet_line_2])
        combined_fagi = fagi_a + spouse_fagi_sep
    p_disab_wages = fact(context, 'primary_disability_income_wages', type='money', label='Your qualifying disability income', description='Your qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.')
    p_disab = dollars(0) if p_disab_wages is None else max(dollars(0), p_disab_wages)
    p_conf_add = fact(context, 'primary_conformity_addition', type='money', label='Conformity addition (You)', description='Your Virginia conformity addition (combined if Filing Status 2).')
    p_conf_sub = fact(context, 'primary_conformity_subtraction', type='money', label='Conformity subtraction (You)', description='Your Virginia conformity subtraction (combined if Filing Status 2).')
    combined_conf_add = dollars(0) if p_conf_add is None else p_conf_add
    combined_conf_sub = dollars(0) if p_conf_sub is None else p_conf_sub
    if filing_status == '4':
        s_conf_add = fact(context, 'spouse_conformity_addition', type='money', label='Conformity addition (Spouse)', description="Spouse's Virginia conformity addition (Filing Status 4).")
        s_conf_sub = fact(context, 'spouse_conformity_subtraction', type='money', label='Conformity subtraction (Spouse)', description="Spouse's Virginia conformity subtraction (Filing Status 4).")
        combined_conf_add = combined_conf_add + (dollars(0) if s_conf_add is None else s_conf_add)
        combined_conf_sub = combined_conf_sub + (dollars(0) if s_conf_sub is None else s_conf_sub)
    elif filing_status == '3':
        s_conf_add_sep = fact(context, 'spouse_separate_conformity_addition', type='money', label="Spouse's conformity addition (separate return)", description="Spouse's Virginia conformity addition from spouse's separate return.")
        s_conf_sub_sep = fact(context, 'spouse_separate_conformity_subtraction', type='money', label="Spouse's conformity subtraction (separate return)", description="Spouse's Virginia conformity subtraction from spouse's separate return.")
        combined_conf_add = combined_conf_add + (dollars(0) if s_conf_add_sep is None else s_conf_add_sep)
        combined_conf_sub = combined_conf_sub + (dollars(0) if s_conf_sub_sep is None else s_conf_sub_sep)
    combined_ss = field(context, 'va.source_documents.2025_form_760py.page_1.field_32', type='money', blank='zero')
    afagi = combined_fagi + combined_conf_add - combined_conf_sub - combined_ss
    income_limit = dollars(50000) if filing_status == '1' else dollars(75000)
    excess = afagi - income_limit if afagi > income_limit else dollars(0)
    spouse_potentially_claiming = False
    if filing_status in ('2', '3', '4'):
        s_month = field(context, 'va.source_documents.2025_form_760py.page_1.field_48', type='text')
        s_day = field(context, 'va.source_documents.2025_form_760py.page_1.field_49', type='text')
        s_year = field(context, 'va.source_documents.2025_form_760py.page_1.field_50', type='text')
        if s_year is not None and s_year != '' and (s_month is not None) and (s_month != '') and (s_day is not None) and (s_day != ''):
            s_is_jan_1 = s_month in ('1', '01') and s_day in ('1', '01')
            s_fixed_eligible = s_year < '1939' or (s_year == '1939' and s_is_jan_1)
            s_income_eligible = not s_fixed_eligible and (s_year < '1961' or (s_year == '1961' and s_is_jan_1))
            if s_income_eligible:
                if filing_status in ('2', '4'):
                    spouse_potentially_claiming = True
                else:
                    s_files_va = fact(context, 'spouse_files_virginia_return', type='boolean', label='Spouse files a Virginia income tax return', description='Whether your spouse is also filing a 2025 Virginia income tax return.')
                    if s_files_va is True:
                        spouse_potentially_claiming = True
    ws_evidence = [form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst]
    if spouse_potentially_claiming:
        line_12_two = 2 * dollars(12000)
        per_spouse_two = (line_12_two - excess) / 2 if excess < line_12_two else dollars(0)
        s_disab_wages = fact(context, 'spouse_disability_income_wages', type='money', label="Spouse's qualifying disability income", description="Spouse's qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.")
        s_disab = dollars(0) if s_disab_wages is None else max(dollars(0), s_disab_wages)
        s_ratio = None
        if filing_status in ('2', '4'):
            s_start = field(context, 'va.source_documents.2025_form_760py.page_1.field_15', type='date')
            s_end = field(context, 'va.source_documents.2025_form_760py.page_1.field_16', type='date')
            if s_start is not None and s_end is not None:
                if s_start <= year_start and s_end >= year_end:
                    s_ratio = 1
                elif s_start > year_start and s_end >= year_end:
                    s_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', s_start], type='rate', column='exemption_ratio')
                elif s_start <= year_start and s_end < year_end:
                    s_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', s_end], type='rate', column='exemption_ratio')
                elif s_start > year_start and s_end < year_end:
                    s_ratio_in = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', s_start], type='rate', column='exemption_ratio')
                    s_ratio_out = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', s_end], type='rate', column='exemption_ratio')
                    if s_ratio_in is not None and s_ratio_out is not None:
                        s_ratio = max(0, round_rate(s_ratio_in + s_ratio_out - 1, 3))
            if s_ratio is None:
                s_ratio = semantic_value(context, 'spouse.prorated_exemptions.ratio', type='rate')
        if s_ratio is None:
            s_ratio = 1
        s_age_two = round_dollars(per_spouse_two * s_ratio)
        spouse_prefers_disab = s_disab > s_age_two
        if not spouse_prefers_disab:
            p_age_two = round_dollars(per_spouse_two * p_ratio)
            if p_disab > p_age_two or p_age_two <= dollars(0):
                return no_value(evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
            return value(p_age_two, evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
    line_12_one = dollars(12000)
    unprorated_one = line_12_one - excess if excess < line_12_one else dollars(0)
    p_age_one = round_dollars(unprorated_one * p_ratio)
    if p_disab > p_age_one or p_age_one <= dollars(0):
        return no_value(evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
    return value(p_age_one, evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])

@field_rule(target='va.source_documents.2025_form_760py.page_1.field_58', type='money', mode='calculated', provides='spouse_qualifying_age_deduction_filing_status_4')
def spouse_qualifying_age_deduction_filing_status_4(context):
    form_quote = embedded("Qualifying Age Deduction. Enter Birth Dates above. Complete Age Deduction\nWorksheet in instructions. Enter Spouse's Age Deduction on Line 4b, Column B when\nusing Filing Status 4 ONLY. Otherwise, claim Your Age Deduction on Line 4a, Column\nA and Spouse's on Line 4b, Column A.................................................................................")
    placement_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0031', 'If filing status 4, enter your age deduction on Line 4a, Column\nA and the deduction for spouse on Line 4b, Column B.')
    eligibility_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0050', 'For 2025, taxpayers born on or before January 1, 1961,\nmay qualify to claim an age deduction based on birth date,\nfiling status and income. A taxpayer who qualifies to claim\nan age deduction may NOT also claim a disability income\nsubtraction, Credit for Low-Income Individuals, or Virginia\nearned income credit.\n\nFor married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if 1 spouse claimed a\nCredit for Low-Income Individuals or Virginia earned income\ncredit, even if filing separate returns. Claim the deduction or\nsubtraction that gives you the greatest tax benefit.')
    fixed_age_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0050', 'On or before January 1, 1939\nYour age deduction is not income based. You may claim\nan age deduction of $12,000. If you are married, each\nspouse born on or before January 1, 1939, may claim a\n$12,000 age deduction. For a spouse born after January\n1, 1939, the age deduction for that spouse is based on\nthe criteria below.\n\nMultiply the age deduction by the ratio amount from\nthe Ratio Schedule on Page 39 when computing the\ndeduction amount. Enter the adjusted amount on Form\n760PY, Line 4.')
    worksheet_line_1 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '•If both spouses are eligible to claim an income-based age deduction and both spouses\nare filing Virginia returns, regardless of whether you are filing jointly or separately: Enter 2.')
    worksheet_line_2 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '2.Enter your Federal Adjusted Gross Income (FAGI).\nA.Filing Status 1, Single: Enter your FAGI from your federal return.\nB.All Married Taxpayers: Enter the combined FAGI for you and your spouse\nfrom your federal return(s).')
    worksheet_line_9 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '9.Enter the income limit for your age deduction\nA.Filing Status 1, Single: Enter $50,000\nB.All Married Taxpayers: Enter $75,000')
    worksheet_line_12 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '12. Multiply Line 1 by $12,000 and enter the result.')
    worksheet_step_15 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', 'Married taxpayers and both spouses\nSpouse\nclaiming an income based age deduction: Divide Line 14 by 2 and\nenter on “You” and “Spouse” rows in Column A.\nEnter the ratio amount from the Ratio Schedule on Page 39 for the date\nyou moved into or out of Virginia in the applicable row in Column B.You\nMultiply Column A by Column B and enter the result in both Column\nC and on Form 760PY, Line 4.')
    ratio_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0053', 'RATIO SCHEDULE FOR PRORATING PERSONAL EXEMPTIONS')
    filing_status = field(context, 'va.source_documents.2025_form_760py.page_1.field_34', type='choice')
    if filing_status != '4':
        return no_value(evidence=[form_quote, placement_inst])
    s_month = field(context, 'va.source_documents.2025_form_760py.page_1.field_48', type='text')
    s_day = field(context, 'va.source_documents.2025_form_760py.page_1.field_49', type='text')
    s_year = field(context, 'va.source_documents.2025_form_760py.page_1.field_50', type='text')
    if s_year is None or s_year == '' or s_month is None or (s_month == '') or (s_day is None) or (s_day == ''):
        return no_value(evidence=[form_quote, eligibility_inst])
    s_is_jan_1 = s_month in ('1', '01') and s_day in ('1', '01')
    s_fixed_eligible = s_year < '1939' or (s_year == '1939' and s_is_jan_1)
    s_income_eligible = not s_fixed_eligible and (s_year < '1961' or (s_year == '1961' and s_is_jan_1))
    if not s_fixed_eligible and (not s_income_eligible):
        return no_value(evidence=[form_quote, eligibility_inst])
    decline_for_credit = election(context, 'decline_age_deduction_for_low_income_or_eic', label='Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC', description='Elect to decline the Qualifying Age Deduction in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.')
    if decline_for_credit is True:
        return no_value(evidence=[form_quote, eligibility_inst])
    year_start = date('2025-01-01')
    year_end = date('2025-12-31')
    s_start = field(context, 'va.source_documents.2025_form_760py.page_1.field_15', type='date')
    s_end = field(context, 'va.source_documents.2025_form_760py.page_1.field_16', type='date')
    s_ratio = None
    if s_start is not None and s_end is not None:
        if s_start <= year_start and s_end >= year_end:
            s_ratio = 1
        elif s_start > year_start and s_end >= year_end:
            s_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', s_start], type='rate', column='exemption_ratio')
        elif s_start <= year_start and s_end < year_end:
            s_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', s_end], type='rate', column='exemption_ratio')
        elif s_start > year_start and s_end < year_end:
            s_ratio_in = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', s_start], type='rate', column='exemption_ratio')
            s_ratio_out = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', s_end], type='rate', column='exemption_ratio')
            if s_ratio_in is not None and s_ratio_out is not None:
                s_ratio = max(0, round_rate(s_ratio_in + s_ratio_out - 1, 3))
    if s_ratio is None:
        s_ratio = semantic_value(context, 'spouse.prorated_exemptions.ratio', type='rate')
    if s_ratio is None:
        return no_value(evidence=[form_quote, fixed_age_inst, ratio_inst])
    if s_fixed_eligible:
        s_disab_wages = fact(context, 'spouse_disability_income_wages', type='money', label="Spouse's qualifying disability income", description="Spouse's qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.")
        s_disab = dollars(0) if s_disab_wages is None else max(dollars(0), s_disab_wages)
        s_fixed_deduction = round_dollars(dollars(12000) * s_ratio)
        if s_disab > s_fixed_deduction or s_fixed_deduction <= dollars(0):
            return no_value(evidence=[form_quote, eligibility_inst, fixed_age_inst, ratio_inst])
        return value(s_fixed_deduction, evidence=[form_quote, placement_inst, eligibility_inst, fixed_age_inst, ratio_inst])
    fagi_a = field(context, 'va.source_documents.2025_form_760py.page_1.field_52', type='money')
    fagi_b = field(context, 'va.source_documents.2025_form_760py.page_1.field_51', type='money')
    if fagi_a is None and fagi_b is None:
        return no_value(evidence=[form_quote, worksheet_line_2])
    s_disab_wages = fact(context, 'spouse_disability_income_wages', type='money', label="Spouse's qualifying disability income", description="Spouse's qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.")
    s_disab = dollars(0) if s_disab_wages is None else max(dollars(0), s_disab_wages)
    combined_fagi = (dollars(0) if fagi_a is None else fagi_a) + (dollars(0) if fagi_b is None else fagi_b)
    p_conf_add = fact(context, 'primary_conformity_addition', type='money', label='Conformity addition (You)', description='Your Virginia conformity addition (combined if Filing Status 2).')
    s_conf_add = fact(context, 'spouse_conformity_addition', type='money', label='Conformity addition (Spouse)', description="Spouse's Virginia conformity addition (Filing Status 4).")
    p_conf_sub = fact(context, 'primary_conformity_subtraction', type='money', label='Conformity subtraction (You)', description='Your Virginia conformity subtraction (combined if Filing Status 2).')
    s_conf_sub = fact(context, 'spouse_conformity_subtraction', type='money', label='Conformity subtraction (Spouse)', description="Spouse's Virginia conformity subtraction (Filing Status 4).")
    combined_conf_add = (dollars(0) if p_conf_add is None else p_conf_add) + (dollars(0) if s_conf_add is None else s_conf_add)
    combined_conf_sub = (dollars(0) if p_conf_sub is None else p_conf_sub) + (dollars(0) if s_conf_sub is None else s_conf_sub)
    combined_ss = field(context, 'va.source_documents.2025_form_760py.page_1.field_32', type='money', blank='zero')
    afagi = combined_fagi + combined_conf_add - combined_conf_sub - combined_ss
    income_limit = dollars(75000)
    excess = afagi - income_limit if afagi > income_limit else dollars(0)
    p_month = field(context, 'va.source_documents.2025_form_760py.page_1.field_45', type='text')
    p_day = field(context, 'va.source_documents.2025_form_760py.page_1.field_46', type='text')
    p_year = field(context, 'va.source_documents.2025_form_760py.page_1.field_47', type='text')
    primary_potentially_claiming = False
    if p_year is not None and p_year != '' and (p_month is not None) and (p_month != '') and (p_day is not None) and (p_day != ''):
        p_is_jan_1 = p_month in ('1', '01') and p_day in ('1', '01')
        p_fixed_eligible = p_year < '1939' or (p_year == '1939' and p_is_jan_1)
        p_income_eligible = not p_fixed_eligible and (p_year < '1961' or (p_year == '1961' and p_is_jan_1))
        if p_income_eligible:
            primary_potentially_claiming = True
    ws_evidence = [form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst]
    if primary_potentially_claiming:
        line_12_two = 2 * dollars(12000)
        per_spouse_two = (line_12_two - excess) / 2 if excess < line_12_two else dollars(0)
        p_disab_wages = fact(context, 'primary_disability_income_wages', type='money', label='Your qualifying disability income', description='Your qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.')
        p_disab = dollars(0) if p_disab_wages is None else max(dollars(0), p_disab_wages)
        p_start = field(context, 'va.source_documents.2025_form_760py.page_1.field_13', type='date')
        p_end = field(context, 'va.source_documents.2025_form_760py.page_1.field_14', type='date')
        p_ratio = None
        if p_start is not None and p_end is not None:
            if p_start <= year_start and p_end >= year_end:
                p_ratio = 1
            elif p_start > year_start and p_end >= year_end:
                p_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', p_start], type='rate', column='exemption_ratio')
            elif p_start <= year_start and p_end < year_end:
                p_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', p_end], type='rate', column='exemption_ratio')
            elif p_start > year_start and p_end < year_end:
                p_ratio_in = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', p_start], type='rate', column='exemption_ratio')
                p_ratio_out = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', p_end], type='rate', column='exemption_ratio')
                if p_ratio_in is not None and p_ratio_out is not None:
                    p_ratio = max(0, round_rate(p_ratio_in + p_ratio_out - 1, 3))
        if p_ratio is None:
            p_ratio = semantic_value(context, 'prorated_exemptions.ratio', type='rate')
        if p_ratio is None:
            p_ratio = 1
        p_age_two = round_dollars(per_spouse_two * p_ratio)
        primary_prefers_disab = p_disab > p_age_two
        if not primary_prefers_disab:
            s_age_two = round_dollars(per_spouse_two * s_ratio)
            if s_disab > s_age_two or s_age_two <= dollars(0):
                return no_value(evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
            return value(s_age_two, evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
    line_12_one = dollars(12000)
    unprorated_one = line_12_one - excess if excess < line_12_one else dollars(0)
    s_age_one = round_dollars(unprorated_one * s_ratio)
    if s_disab > s_age_one or s_age_one <= dollars(0):
        return no_value(evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
    return value(s_age_one, evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])

@field_rule(target='va.source_documents.2025_form_760py.page_1.field_59', type='money', mode='calculated', provides='spouse_qualifying_age_deduction')
def spouse_qualifying_age_deduction(context):
    form_quote = embedded("Qualifying Age Deduction. Enter Birth Dates above. Complete Age Deduction\nWorksheet in instructions. Enter Spouse's Age Deduction on Line 4b, Column B when\nusing Filing Status 4 ONLY. Otherwise, claim Your Age Deduction on Line 4a, Column\nA and Spouse's on Line 4b, Column A.................................................................................")
    placement_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0031', 'Otherwise, claim Your Age Deduction on Line 4a, Column A\nand Spouse’s on Line 4b, Column A.')
    eligibility_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0050', 'For 2025, taxpayers born on or before January 1, 1961,\nmay qualify to claim an age deduction based on birth date,\nfiling status and income. A taxpayer who qualifies to claim\nan age deduction may NOT also claim a disability income\nsubtraction, Credit for Low-Income Individuals, or Virginia\nearned income credit.\n\nFor married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if 1 spouse claimed a\nCredit for Low-Income Individuals or Virginia earned income\ncredit, even if filing separate returns. Claim the deduction or\nsubtraction that gives you the greatest tax benefit.')
    fixed_age_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0050', 'On or before January 1, 1939\nYour age deduction is not income based. You may claim\nan age deduction of $12,000. If you are married, each\nspouse born on or before January 1, 1939, may claim a\n$12,000 age deduction. For a spouse born after January\n1, 1939, the age deduction for that spouse is based on\nthe criteria below.\n\nMultiply the age deduction by the ratio amount from\nthe Ratio Schedule on Page 39 when computing the\ndeduction amount. Enter the adjusted amount on Form\n760PY, Line 4.')
    worksheet_line_1 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '•If both spouses are eligible to claim an income-based age deduction and both spouses\nare filing Virginia returns, regardless of whether you are filing jointly or separately: Enter 2.')
    worksheet_line_2 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '2.Enter your Federal Adjusted Gross Income (FAGI).\nA.Filing Status 1, Single: Enter your FAGI from your federal return.\nB.All Married Taxpayers: Enter the combined FAGI for you and your spouse\nfrom your federal return(s).')
    worksheet_line_9 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '9.Enter the income limit for your age deduction\nA.Filing Status 1, Single: Enter $50,000\nB.All Married Taxpayers: Enter $75,000')
    worksheet_line_12 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', '12. Multiply Line 1 by $12,000 and enter the result.')
    worksheet_step_15 = instruction('va.source_documents.2025_form_760py_instructions.section_0052', 'Married taxpayers and both spouses\nSpouse\nclaiming an income based age deduction: Divide Line 14 by 2 and\nenter on “You” and “Spouse” rows in Column A.\nEnter the ratio amount from the Ratio Schedule on Page 39 for the date\nyou moved into or out of Virginia in the applicable row in Column B.You\nMultiply Column A by Column B and enter the result in both Column\nC and on Form 760PY, Line 4.')
    ratio_inst = instruction('va.source_documents.2025_form_760py_instructions.section_0053', 'RATIO SCHEDULE FOR PRORATING PERSONAL EXEMPTIONS')
    filing_status = field(context, 'va.source_documents.2025_form_760py.page_1.field_34', type='choice')
    if filing_status != '2':
        return no_value(evidence=[form_quote, placement_inst])
    s_month = field(context, 'va.source_documents.2025_form_760py.page_1.field_48', type='text')
    s_day = field(context, 'va.source_documents.2025_form_760py.page_1.field_49', type='text')
    s_year = field(context, 'va.source_documents.2025_form_760py.page_1.field_50', type='text')
    if s_year is None or s_year == '' or s_month is None or (s_month == '') or (s_day is None) or (s_day == ''):
        return no_value(evidence=[form_quote, eligibility_inst])
    s_is_jan_1 = s_month in ('1', '01') and s_day in ('1', '01')
    s_fixed_eligible = s_year < '1939' or (s_year == '1939' and s_is_jan_1)
    s_income_eligible = not s_fixed_eligible and (s_year < '1961' or (s_year == '1961' and s_is_jan_1))
    if not s_fixed_eligible and (not s_income_eligible):
        return no_value(evidence=[form_quote, eligibility_inst])
    decline_for_credit = election(context, 'decline_age_deduction_for_low_income_or_eic', label='Decline age deduction and age 65+/blind exemptions to claim the Credit for Low-Income Individuals or Virginia EIC', description='Elect to decline the Qualifying Age Deduction in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.')
    if decline_for_credit is True:
        return no_value(evidence=[form_quote, eligibility_inst])
    year_start = date('2025-01-01')
    year_end = date('2025-12-31')
    s_start = field(context, 'va.source_documents.2025_form_760py.page_1.field_15', type='date')
    s_end = field(context, 'va.source_documents.2025_form_760py.page_1.field_16', type='date')
    s_ratio = None
    if s_start is not None and s_end is not None:
        if s_start <= year_start and s_end >= year_end:
            s_ratio = 1
        elif s_start > year_start and s_end >= year_end:
            s_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', s_start], type='rate', column='exemption_ratio')
        elif s_start <= year_start and s_end < year_end:
            s_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', s_end], type='rate', column='exemption_ratio')
        elif s_start > year_start and s_end < year_end:
            s_ratio_in = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', s_start], type='rate', column='exemption_ratio')
            s_ratio_out = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', s_end], type='rate', column='exemption_ratio')
            if s_ratio_in is not None and s_ratio_out is not None:
                s_ratio = max(0, round_rate(s_ratio_in + s_ratio_out - 1, 3))
    if s_ratio is None:
        s_ratio = semantic_value(context, 'spouse.prorated_exemptions.ratio', type='rate')
    if s_ratio is None:
        return no_value(evidence=[form_quote, fixed_age_inst, ratio_inst])
    if s_fixed_eligible:
        s_disab_wages = fact(context, 'spouse_disability_income_wages', type='money', label="Spouse's qualifying disability income", description="Spouse's qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.")
        s_disab = dollars(0) if s_disab_wages is None else max(dollars(0), s_disab_wages)
        s_fixed_deduction = round_dollars(dollars(12000) * s_ratio)
        if s_disab > s_fixed_deduction or s_fixed_deduction <= dollars(0):
            return no_value(evidence=[form_quote, eligibility_inst, fixed_age_inst, ratio_inst])
        return value(s_fixed_deduction, evidence=[form_quote, placement_inst, eligibility_inst, fixed_age_inst, ratio_inst])
    fagi_a = field(context, 'va.source_documents.2025_form_760py.page_1.field_52', type='money')
    if fagi_a is None:
        return no_value(evidence=[form_quote, worksheet_line_2])
    s_disab_wages = fact(context, 'spouse_disability_income_wages', type='money', label="Spouse's qualifying disability income", description="Spouse's qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.")
    s_disab = dollars(0) if s_disab_wages is None else max(dollars(0), s_disab_wages)
    combined_fagi = fagi_a
    p_conf_add = fact(context, 'primary_conformity_addition', type='money', label='Conformity addition (You)', description='Your Virginia conformity addition (combined if Filing Status 2).')
    p_conf_sub = fact(context, 'primary_conformity_subtraction', type='money', label='Conformity subtraction (You)', description='Your Virginia conformity subtraction (combined if Filing Status 2).')
    combined_conf_add = dollars(0) if p_conf_add is None else p_conf_add
    combined_conf_sub = dollars(0) if p_conf_sub is None else p_conf_sub
    combined_ss = field(context, 'va.source_documents.2025_form_760py.page_1.field_32', type='money', blank='zero')
    afagi = combined_fagi + combined_conf_add - combined_conf_sub - combined_ss
    income_limit = dollars(75000)
    excess = afagi - income_limit if afagi > income_limit else dollars(0)
    p_month = field(context, 'va.source_documents.2025_form_760py.page_1.field_45', type='text')
    p_day = field(context, 'va.source_documents.2025_form_760py.page_1.field_46', type='text')
    p_year = field(context, 'va.source_documents.2025_form_760py.page_1.field_47', type='text')
    primary_potentially_claiming = False
    if p_year is not None and p_year != '' and (p_month is not None) and (p_month != '') and (p_day is not None) and (p_day != ''):
        p_is_jan_1 = p_month in ('1', '01') and p_day in ('1', '01')
        p_fixed_eligible = p_year < '1939' or (p_year == '1939' and p_is_jan_1)
        p_income_eligible = not p_fixed_eligible and (p_year < '1961' or (p_year == '1961' and p_is_jan_1))
        if p_income_eligible:
            primary_potentially_claiming = True
    ws_evidence = [form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst]
    if primary_potentially_claiming:
        line_12_two = 2 * dollars(12000)
        per_spouse_two = (line_12_two - excess) / 2 if excess < line_12_two else dollars(0)
        p_disab_wages = fact(context, 'primary_disability_income_wages', type='money', label='Your qualifying disability income', description='Your qualifying disability income eligible for the Virginia disability subtraction on Schedule 760PY ADJ.')
        p_disab = dollars(0) if p_disab_wages is None else max(dollars(0), p_disab_wages)
        p_start = field(context, 'va.source_documents.2025_form_760py.page_1.field_13', type='date')
        p_end = field(context, 'va.source_documents.2025_form_760py.page_1.field_14', type='date')
        p_ratio = None
        if p_start is not None and p_end is not None:
            if p_start <= year_start and p_end >= year_end:
                p_ratio = 1
            elif p_start > year_start and p_end >= year_end:
                p_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', p_start], type='rate', column='exemption_ratio')
            elif p_start <= year_start and p_end < year_end:
                p_ratio = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', p_end], type='rate', column='exemption_ratio')
            elif p_start > year_start and p_end < year_end:
                p_ratio_in = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_to_virginia', p_start], type='rate', column='exemption_ratio')
                p_ratio_out = lookup(context, 'va.form760py.ratio_schedule', keys=['moved_out_of_virginia', p_end], type='rate', column='exemption_ratio')
                if p_ratio_in is not None and p_ratio_out is not None:
                    p_ratio = max(0, round_rate(p_ratio_in + p_ratio_out - 1, 3))
        if p_ratio is None:
            p_ratio = semantic_value(context, 'prorated_exemptions.ratio', type='rate')
        if p_ratio is None:
            p_ratio = 1
        p_age_two = round_dollars(per_spouse_two * p_ratio)
        primary_prefers_disab = p_disab > p_age_two
        if not primary_prefers_disab:
            s_age_two = round_dollars(per_spouse_two * s_ratio)
            if s_disab > s_age_two or s_age_two <= dollars(0):
                return no_value(evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
            return value(s_age_two, evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
    line_12_one = dollars(12000)
    unprorated_one = line_12_one - excess if excess < line_12_one else dollars(0)
    s_age_one = round_dollars(unprorated_one * s_ratio)
    if s_disab > s_age_one or s_age_one <= dollars(0):
        return no_value(evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])
    return value(s_age_one, evidence=[form_quote, placement_inst, eligibility_inst, worksheet_line_1, worksheet_line_2, worksheet_line_9, worksheet_line_12, worksheet_step_15, ratio_inst])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_60",
    type="money",
    mode="user_entry",
)
def spouse_social_security_and_tier_1_railroad_benefits(context):
    status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    source_status = embedded("Filing Status 4 ONLY")
    source = embedded("taxable income on federal return and attributable to your period of residence in Virginia")
    if status not in ("4", "married_filing_combined"):
        return no_value(evidence=[source_status, source])
    benefits = fact(
        context,
        "social_security_and_tier_1_railroad_retirement_taxable_va_resident.spouse",
        type="money",
        label="Social Security Act and equivalent Tier 1 Railroad Retirement Act benefits reported as taxable income on federal return and attributable to your period of residence in Virginia - Column B Spouse Filing Status 4 ONLY",
    )
    if benefits is None:
        return no_value(evidence=[source_status, source, embedded("Spouse")])
    return value(benefits, evidence=[source_status, source, embedded("Spouse")])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_61",
    type="money",
    mode="user_entry",
)
def primary_social_security_and_tier_1_railroad_benefits(context):
    benefits = fact(
        context,
        "social_security_and_tier_1_railroad_retirement_taxable_va_resident.primary_taxpayer",
        type="money",
        label="Social Security Act and equivalent Tier 1 Railroad Retirement Act benefits reported as taxable income on federal return and attributable to your period of residence in Virginia - Column A You Include Spouse if Filing Status 2",
    )
    source = embedded("taxable income on federal return and attributable to your period of residence in Virginia")
    if benefits is None:
        return no_value(evidence=[source, embedded("You")])
    return value(benefits, evidence=[source, embedded("You")])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_62",
    type="money",
    mode="user_entry",
)
def spouse_state_tax_refund_received_while_va_resident(context):
    status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    source_status = embedded("Filing Status 4 ONLY")
    source = embedded("State income tax refund or overpayment credit reported as income on your federal")
    if status not in ("4", "married_filing_combined"):
        return no_value(evidence=[source_status, source])
    refund = fact(
        context,
        "state_tax_refund_received_while_va_resident.spouse",
        type="money",
        label="State income tax refund or overpayment credit reported as income on your federal return and received while a Virginia resident - Column B Spouse Filing Status 4 ONLY",
    )
    if refund is None:
        return no_value(evidence=[source_status, source, embedded("Spouse")])
    return value(refund, evidence=[source_status, source, embedded("Spouse")])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_63",
    type="money",
    mode="user_entry",
)
def primary_state_tax_refund_received_while_va_resident(context):
    refund = fact(
        context,
        "state_tax_refund_received_while_va_resident.primary_taxpayer",
        type="money",
        label="State income tax refund or overpayment credit reported as income on your federal return and received while a Virginia resident - Column A You Include Spouse if Filing Status 2",
    )
    source = embedded("State income tax refund or overpayment credit reported as income on your federal")
    if refund is None:
        return no_value(evidence=[source, embedded("You")])
    return value(refund, evidence=[source, embedded("You")])

@field_rule(target="va.source_documents.2025_form_760py.page_1.field_64", type="money", mode="copied")
def line_7_spouse_income_outside_virginia(context):
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    form_source = embedded("Income, Part 1, Line 9, Column 3........................................................................................... 7")
    col_b_source = embedded("Filing Status 4 ONLY")
    column_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Line 7\nIncome Attributable to Your Period of\nResidence Outside Virginia\nEnter the amount from the Virginia Schedule of Income, Part\n1, Line 9, Column A3, in Column A. Enter the amount from\nPart 1, Line 9, Column B3, in Column B.",
    )
    if filing_status != "4":
        return no_value(evidence=[col_b_source, column_rule])
    amount = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.not_va_resident",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_65", type="money", mode="copied")
def line_7_primary_income_outside_virginia(context):
    form_source = embedded("Income, Part 1, Line 9, Column 3........................................................................................... 7")
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Line 7\nIncome Attributable to Your Period of\nResidence Outside Virginia\nEnter the amount from the Virginia Schedule of Income, Part\n1, Line 9, Column A3, in Column A. Enter the amount from\nPart 1, Line 9, Column B3, in Column B.",
    )
    amount = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.not_va_resident",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_66", type="money", mode="copied")
def line_8_spouse_subtractions(context):
    filing_status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    form_source = embedded("Subtractions from Schedule 760PY ADJ, Line 7................................................................... 8")
    col_b_source = embedded("Filing Status 4 ONLY")
    column_rule = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Line 8\nSubtractions\nIf you reported any subtractions on Virginia Schedule 760PY\nADJ, enter the total amount from Line 7 of Schedule 760PY\nADJ.",
    )
    if filing_status != "4":
        return no_value(evidence=[col_b_source, column_rule])
    amount = semantic_value(context, "spouse_total_subtractions", type="money")
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])


@field_rule(target="va.source_documents.2025_form_760py.page_1.field_67", type="money", mode="copied")
def line_8_primary_subtractions(context):
    form_source = embedded("Subtractions from Schedule 760PY ADJ, Line 7................................................................... 8")
    inst_source = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Line 8\nSubtractions\nIf you reported any subtractions on Virginia Schedule 760PY\nADJ, enter the total amount from Line 7 of Schedule 760PY\nADJ.",
    )
    amount = semantic_value(context, "primary_total_subtractions", type="money")
    if amount is None:
        return no_value(evidence=[form_source, inst_source])
    return value(amount, evidence=[form_source, inst_source])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_68",
    type="money",
    mode="calculated",
    provides="spouse_total_deductions_and_subtractions",
)
def spouse_total_deductions_and_subtractions(context):
    status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    source_status = embedded("Filing Status 4 ONLY")
    source_form = embedded("Add Lines 4a, 4b, 5, 6, 7, and 8.............................................................................................. 9")
    if status not in ("4", "married_filing_combined"):
        return no_value(evidence=[source_status, source_form])
    line_3 = field(context, "va.source_documents.2025_form_760py.page_1.field_55", type="money")
    if line_3 is None:
        return no_value(evidence=[source_status, source_form])
    line_4b = field(context, "va.source_documents.2025_form_760py.page_1.field_58", type="money", blank="zero")
    line_5 = field(context, "va.source_documents.2025_form_760py.page_1.field_60", type="money", blank="zero")
    line_6 = field(context, "va.source_documents.2025_form_760py.page_1.field_62", type="money", blank="zero")
    line_7 = field(context, "va.source_documents.2025_form_760py.page_1.field_64", type="money", blank="zero")
    line_8 = field(context, "va.source_documents.2025_form_760py.page_1.field_66", type="money", blank="zero")
    total = line_4b + line_5 + line_6 + line_7 + line_8
    return value(total, evidence=[source_status, source_form])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_69",
    type="money",
    mode="calculated",
    provides="total_deductions_and_subtractions",
)
def primary_total_deductions_and_subtractions(context):
    source_form = embedded("Add Lines 4a, 4b, 5, 6, 7, and 8.............................................................................................. 9")
    line_3 = field(context, "va.source_documents.2025_form_760py.page_1.field_56", type="money")
    if line_3 is None:
        return no_value(evidence=[source_form])
    line_4a = field(context, "va.source_documents.2025_form_760py.page_1.field_57", type="money", blank="zero")
    line_4b = field(context, "va.source_documents.2025_form_760py.page_1.field_59", type="money", blank="zero")
    line_5 = field(context, "va.source_documents.2025_form_760py.page_1.field_61", type="money", blank="zero")
    line_6 = field(context, "va.source_documents.2025_form_760py.page_1.field_63", type="money", blank="zero")
    line_7 = field(context, "va.source_documents.2025_form_760py.page_1.field_65", type="money", blank="zero")
    line_8 = field(context, "va.source_documents.2025_form_760py.page_1.field_67", type="money", blank="zero")
    total = line_4a + line_4b + line_5 + line_6 + line_7 + line_8
    return value(total, evidence=[source_form])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_70",
    type="money",
    mode="calculated",
    provides="spouse_virginia_adjusted_gross_income",
)
def spouse_virginia_adjusted_gross_income(context):
    status = field(context, "va.source_documents.2025_form_760py.page_1.field_34", type="choice")
    source_status = embedded("Filing Status 4 ONLY")
    source_form = embedded("Virginia Adjusted Gross Income (VAGI). Subtract Line 9 from Line 3................................. 10")
    source_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Line 10 Virginia Adjusted Gross Income\nDeduct Line 9 from Line 3 and enter the result.",
    )
    if status not in ("4", "married_filing_combined"):
        return no_value(evidence=[source_status, source_form])
    line_3 = field(context, "va.source_documents.2025_form_760py.page_1.field_55", type="money")
    if line_3 is None:
        return no_value(evidence=[source_status, source_form, source_instr])
    line_9 = field(context, "va.source_documents.2025_form_760py.page_1.field_68", type="money", blank="zero")
    return value(line_3 - line_9, evidence=[source_status, source_form, source_instr])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_71",
    type="money",
    mode="calculated",
    provides="part_year_virginia_adjusted_gross_income",
)
def primary_virginia_adjusted_gross_income(context):
    source_form = embedded("Virginia Adjusted Gross Income (VAGI). Subtract Line 9 from Line 3................................. 10")
    source_instr = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0031",
        "Line 10 Virginia Adjusted Gross Income\nDeduct Line 9 from Line 3 and enter the result.",
    )
    line_3 = field(context, "va.source_documents.2025_form_760py.page_1.field_56", type="money")
    if line_3 is None:
        return no_value(evidence=[source_form, source_instr])
    line_9 = field(context, "va.source_documents.2025_form_760py.page_1.field_69", type="money", blank="zero")
    return value(line_3 - line_9, evidence=[source_form, source_instr])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_72",
    type="money",
    mode="user_entry",
)
def line_11_spouse_itemized_deductions(context):
    form_ev = embedded("Itemized Deductions from Virginia Schedule A paid while a Virginia resident. See")
    col_b_ev = embedded("Filing Status 4 ONLY")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0032",
        "If you claimed itemized deductions, enter the amount from\nLine 19 of the Virginia Schedule A and enclose this schedule\nwith your return.",
    )
    alloc_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0032",
        "If you are filing a combined return (Filing Status 4), you can\nallocate deductions and dependents between spouses as\nyou choose.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_ev, col_b_ev])

    total_itemized = semantic_value(
        context,
        "virginia_itemized_deductions",
        type="money",
    )
    if total_itemized is None:
        return no_value(evidence=[form_ev, col_b_ev, inst_ev])

    allocation = fact(
        context,
        "spouse_itemized_deductions_allocation",
        type="money",
        label="Spouse's allocated share of Virginia Schedule A, Line 19 itemized deductions",
        description="Portion of the Virginia Schedule A, Line 19 itemized deductions total allocated to Spouse (Filing Status 4 only).",
    )
    if allocation is None:
        return no_value(evidence=[form_ev, col_b_ev, inst_ev, alloc_ev])

    clamped_allocation = max(dollars(0), min(allocation, total_itemized))
    return value(clamped_allocation, evidence=[form_ev, col_b_ev, inst_ev, alloc_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_73",
    type="money",
    mode="copied",
)
def line_11_primary_itemized_deductions(context):
    form_ev = embedded("Itemized Deductions from Virginia Schedule A paid while a Virginia resident. See")
    col_a_ev = embedded("Include Spouse if Filing Status 2")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0032",
        "If you claimed itemized deductions, enter the amount from\nLine 19 of the Virginia Schedule A and enclose this schedule\nwith your return.",
    )
    alloc_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0032",
        "If you are filing a combined return (Filing Status 4), you can\nallocate deductions and dependents between spouses as\nyou choose.",
    )

    total_itemized = semantic_value(
        context,
        "virginia_itemized_deductions",
        type="money",
    )
    if total_itemized is None:
        return no_value(evidence=[form_ev, col_a_ev, inst_ev])

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status in ("4", "married_filing_combined"):
        spouse_itemized = field(
            context,
            "va.source_documents.2025_form_760py.page_1.field_72",
            type="money",
            blank="zero",
        )
        primary_itemized = max(total_itemized - spouse_itemized, dollars(0))
        return value(primary_itemized, evidence=[form_ev, inst_ev, alloc_ev])

    return value(total_itemized, evidence=[form_ev, col_a_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_74",
    type="money",
    mode="calculated",
    provides="spouse_standard_deduction",
)
def line_12_spouse_standard_deduction(context):
    form_quote = embedded(
        "12. If you do not claim itemized deductions on Line 11, enter standard deduction from\nStandard Deductions Worksheet in instructions.................................................................. 12"
    )
    col_b_quote = embedded("Filing Status 4 ONLY")
    ded_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0032",
        "If you are not\nclaiming itemized deductions, enter the amount from Line 5\nof the Standard Deductions Worksheet.",
    )
    ws_lines_1_2 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0033",
        "1.\nEnter the federal adjusted gross income\n(Total Part 1, Line 9, Columns A1 and B1 from\nSchedule of Income).\n\n2.\nEnter the income attributable to your period of\nVirginia residence (Total Part 1, Line 9, Columns\nA2 and B2 from Schedule of Income).",
    )
    ws_line_3_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0033",
        "3.\nDivide the amount on Line 2 by the amount on\nLine 1 and report as a percentage, not to exceed\n100%. Example: 0.3163 becomes 31.6%.",
    )
    ws_lines_4_5 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0033",
        "4.\nIf using Filing Status 1, enter $8,750.\nIf using Filing Status 2 or 4, enter $17,500.\nIf using Filing Status 3, enter $8,750.\n\n5.\nMultiply Line 3 by Line 4. Enter here and on\nLine 12, Form 760PY.",
    )
    alloc_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "When using Filing Status 4, the standard deduction may be\nallocated between each spouse as you mutually agree.",
    )
    dep_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "If you could be claimed as a dependent on the federal income\ntax return of another taxpayer, your allowable standard\ndeduction may not exceed the amount of your earned income.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_quote, col_b_quote])

    schedule_a_itemized = semantic_value(
        context,
        "virginia_itemized_deductions",
        type="money",
    )
    line_11_col_a = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_73",
        type="money",
    )
    line_11_col_b = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_72",
        type="money",
    )
    if (
        schedule_a_itemized is not None
        or line_11_col_a is not None
        or line_11_col_b is not None
    ):
        return no_value(evidence=[form_quote, col_b_quote, ded_inst])

    primary_fed = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    spouse_fed = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    if primary_fed is None and spouse_fed is None:
        return no_value(evidence=[form_quote, col_b_quote, ded_inst, ws_lines_1_2])

    ws_line_1 = (primary_fed if primary_fed is not None else dollars(0)) + (
        spouse_fed if spouse_fed is not None else dollars(0)
    )
    primary_va = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.va_resident",
        type="money",
        blank="zero",
    )
    spouse_va = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.va_resident",
        type="money",
        blank="zero",
    )
    ws_line_2 = primary_va + spouse_va

    if ws_line_1 <= dollars(0):
        ws_line_3 = 1 if ws_line_2 > dollars(0) else 0
    elif ws_line_2 <= dollars(0):
        ws_line_3 = 0
    else:
        ws_line_3 = round_rate(min(ws_line_2 / ws_line_1, 1), 3)

    ws_line_4 = dollars(17500)
    is_dependent = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_28",
        type="boolean",
    )
    if is_dependent is True:
        earned_income = fact(
            context,
            "taxpayer_earned_income",
            type="money",
            label="Earned income",
            description="Your earned income for 2025 (used to limit the standard deduction if you can be claimed as a dependent on another taxpayer's federal return).",
        )
        if earned_income is None:
            return no_value(
                evidence=[
                    form_quote,
                    col_b_quote,
                    ded_inst,
                    ws_lines_1_2,
                    ws_line_3_quote,
                    ws_lines_4_5,
                    dep_inst,
                ]
            )
        ws_line_4 = min(ws_line_4, max(earned_income, dollars(0)))

    ws_line_5 = round_dollars(ws_line_4 * ws_line_3)

    spouse_allocation = fact(
        context,
        "spouse_standard_deduction_allocation",
        type="money",
        label="Spouse's allocated share of the combined standard deduction",
        description="Portion of the combined Standard Deductions Worksheet Line 5 amount allocated to Spouse (Filing Status 4 only).",
    )
    if spouse_allocation is None:
        return no_value(
            evidence=[
                form_quote,
                col_b_quote,
                ded_inst,
                ws_lines_1_2,
                ws_line_3_quote,
                ws_lines_4_5,
                alloc_inst,
            ]
        )

    clamped_allocation = max(dollars(0), min(spouse_allocation, ws_line_5))
    if is_dependent is True:
        return value(
            clamped_allocation,
            evidence=[
                form_quote,
                col_b_quote,
                ded_inst,
                ws_lines_1_2,
                ws_line_3_quote,
                ws_lines_4_5,
                alloc_inst,
                dep_inst,
            ],
        )
    return value(
        clamped_allocation,
        evidence=[
            form_quote,
            col_b_quote,
            ded_inst,
            ws_lines_1_2,
            ws_line_3_quote,
            ws_lines_4_5,
            alloc_inst,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_760py.page_1.field_75",
    type="money",
    mode="calculated",
    provides="part_year_standard_deduction",
)
def line_12_primary_standard_deduction(context):
    form_quote = embedded(
        "12. If you do not claim itemized deductions on Line 11, enter standard deduction from\nStandard Deductions Worksheet in instructions.................................................................. 12"
    )
    col_a_quote = embedded("Include Spouse if Filing Status 2")
    ded_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0032",
        "If you are not\nclaiming itemized deductions, enter the amount from Line 5\nof the Standard Deductions Worksheet.",
    )
    ws_lines_1_2 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0033",
        "1.\nEnter the federal adjusted gross income\n(Total Part 1, Line 9, Columns A1 and B1 from\nSchedule of Income).\n\n2.\nEnter the income attributable to your period of\nVirginia residence (Total Part 1, Line 9, Columns\nA2 and B2 from Schedule of Income).",
    )
    ws_line_3_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0033",
        "3.\nDivide the amount on Line 2 by the amount on\nLine 1 and report as a percentage, not to exceed\n100%. Example: 0.3163 becomes 31.6%.",
    )
    ws_lines_4_5 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0033",
        "4.\nIf using Filing Status 1, enter $8,750.\nIf using Filing Status 2 or 4, enter $17,500.\nIf using Filing Status 3, enter $8,750.\n\n5.\nMultiply Line 3 by Line 4. Enter here and on\nLine 12, Form 760PY.",
    )
    alloc_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "When using Filing Status 4, the standard deduction may be\nallocated between each spouse as you mutually agree.",
    )
    dep_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "If you could be claimed as a dependent on the federal income\ntax return of another taxpayer, your allowable standard\ndeduction may not exceed the amount of your earned income.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in (
        "1",
        "single",
        "2",
        "married_filing_jointly",
        "3",
        "married_filing_separately",
        "4",
        "married_filing_combined",
    ):
        return no_value(evidence=[form_quote, col_a_quote, ded_inst])

    schedule_a_itemized = semantic_value(
        context,
        "virginia_itemized_deductions",
        type="money",
    )
    line_11_col_a = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_73",
        type="money",
    )
    line_11_col_b = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_72",
        type="money",
    )
    if (
        schedule_a_itemized is not None
        or line_11_col_a is not None
        or line_11_col_b is not None
    ):
        return no_value(evidence=[form_quote, col_a_quote, ded_inst])

    is_combined = filing_status in ("4", "married_filing_combined")
    primary_fed = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    if is_combined:
        spouse_fed = semantic_value(
            context,
            "spouse.income.conformity_federal_adjusted_gross_income.federal",
            type="money",
        )
        if primary_fed is None and spouse_fed is None:
            return no_value(evidence=[form_quote, col_a_quote, ded_inst, ws_lines_1_2])
        ws_line_1 = (primary_fed if primary_fed is not None else dollars(0)) + (
            spouse_fed if spouse_fed is not None else dollars(0)
        )
        primary_va = semantic_value(
            context,
            "income.conformity_federal_adjusted_gross_income.va_resident",
            type="money",
            blank="zero",
        )
        spouse_va = semantic_value(
            context,
            "spouse.income.conformity_federal_adjusted_gross_income.va_resident",
            type="money",
            blank="zero",
        )
        ws_line_2 = primary_va + spouse_va
    else:
        if primary_fed is None:
            return no_value(evidence=[form_quote, col_a_quote, ded_inst, ws_lines_1_2])
        ws_line_1 = primary_fed
        ws_line_2 = semantic_value(
            context,
            "income.conformity_federal_adjusted_gross_income.va_resident",
            type="money",
            blank="zero",
        )

    if ws_line_1 <= dollars(0):
        ws_line_3 = 1 if ws_line_2 > dollars(0) else 0
    elif ws_line_2 <= dollars(0):
        ws_line_3 = 0
    else:
        ws_line_3 = round_rate(min(ws_line_2 / ws_line_1, 1), 3)

    if filing_status in ("2", "married_filing_jointly", "4", "married_filing_combined"):
        ws_line_4 = dollars(17500)
    else:
        ws_line_4 = dollars(8750)

    is_dependent = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_28",
        type="boolean",
    )
    if is_dependent is True:
        earned_income = fact(
            context,
            "taxpayer_earned_income",
            type="money",
            label="Earned income",
            description="Your earned income for 2025 (used to limit the standard deduction if you can be claimed as a dependent on another taxpayer's federal return).",
        )
        if earned_income is None:
            return no_value(
                evidence=[
                    form_quote,
                    col_a_quote,
                    ded_inst,
                    ws_lines_1_2,
                    ws_line_3_quote,
                    ws_lines_4_5,
                    dep_inst,
                ]
            )
        ws_line_4 = min(ws_line_4, max(earned_income, dollars(0)))

    ws_line_5 = round_dollars(ws_line_4 * ws_line_3)

    if is_combined:
        spouse_std = field(
            context,
            "va.source_documents.2025_form_760py.page_1.field_74",
            type="money",
            blank="zero",
        )
        primary_std = max(dollars(0), ws_line_5 - spouse_std)
        if is_dependent is True:
            return value(
                primary_std,
                evidence=[
                    form_quote,
                    ded_inst,
                    ws_lines_1_2,
                    ws_line_3_quote,
                    ws_lines_4_5,
                    alloc_inst,
                    dep_inst,
                ],
            )
        return value(
            primary_std,
            evidence=[
                form_quote,
                ded_inst,
                ws_lines_1_2,
                ws_line_3_quote,
                ws_lines_4_5,
                alloc_inst,
            ],
        )

    if is_dependent is True:
        return value(
            ws_line_5,
            evidence=[
                form_quote,
                col_a_quote,
                ded_inst,
                ws_lines_1_2,
                ws_line_3_quote,
                ws_lines_4_5,
                dep_inst,
            ],
        )
    return value(
        ws_line_5,
        evidence=[
            form_quote,
            col_a_quote,
            ded_inst,
            ws_lines_1_2,
            ws_line_3_quote,
            ws_lines_4_5,
        ],
    )

@field_rule(target="va.source_documents.2025_form_760py.page_2.field_1", type="text", mode="copied")
def page_2_primary_taxpayer_name(context):
    first_name = field(context, "va.source_documents.2025_form_760py.page_1.field_1", type="text")
    middle_initial = field(context, "va.source_documents.2025_form_760py.page_1.field_2", type="text")
    last_name = field(context, "va.source_documents.2025_form_760py.page_1.field_3", type="text")
    suffix = field(context, "va.source_documents.2025_form_760py.page_1.field_5", type="text")
    source = embedded("Your Name")
    full_name = ""
    for part in (first_name, middle_initial, last_name, suffix):
        if part:
            if full_name:
                full_name = full_name + " " + part
            else:
                full_name = part
    if not full_name:
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])

@field_rule(target="va.source_documents.2025_form_760py.page_2.field_2", type="text", mode="copied")
def page_2_primary_taxpayer_ssn(context):
    ssn = field(context, "va.source_documents.2025_form_760py.page_1.field_6", type="text")
    source = embedded("Your SSN")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_3",
    type="money",
    mode="copied",
)
def line_13_spouse_prorated_exemption_amount(context):
    form_quote = embedded(
        "Prorated exemption amount from Schedule of Income, Part 2, Line 11."
    )
    col_b_quote = embedded("Filing Status 4 ONLY")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "Line 13 Exemption Amount\nThe total exemption amount is the prorated number of\nexemptions claimed, based on the portion of the year\nyou resided in Virginia. Complete the Prorated Exemption\nWorksheet in Part 2 of the Virginia Schedule of Income to\ncompute your allowable personal and dependent exemptions.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_quote, col_b_quote, inst_quote])
    amount = semantic_value(
        context,
        "spouse.prorated_exemptions.prorated_exemption_amount",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_quote, col_b_quote, inst_quote])
    return value(amount, evidence=[form_quote, col_b_quote, inst_quote])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_4",
    type="money",
    mode="calculated",
    provides="part_year_prorated_exemption_amount",
)
def line_13_primary_prorated_exemption_amount(context):
    form_quote = embedded(
        "Prorated exemption amount from Schedule of Income, Part 2, Line 11."
    )
    col_a_quote = embedded("Include Spouse if Filing Status 2")
    inst_quote = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "Line 13 Exemption Amount\nThe total exemption amount is the prorated number of\nexemptions claimed, based on the portion of the year\nyou resided in Virginia. Complete the Prorated Exemption\nWorksheet in Part 2 of the Virginia Schedule of Income to\ncompute your allowable personal and dependent exemptions.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    year_start = date("2025-01-01")
    year_end = date("2025-12-31")

    primary_amount = semantic_value(
        context,
        "prorated_exemptions.prorated_exemption_amount",
        type="money",
    )
    if primary_amount is None:
        primary_unprorated = semantic_value(
            context,
            "prorated_exemptions.total_unprorated_exemption_amount",
            type="money",
        )
        if primary_unprorated is None:
            p_pers_amount = semantic_value(
                context,
                "prorated_exemptions.personal_and_dependents_amount",
                type="money",
            )
            p_age_amount = semantic_value(
                context,
                "prorated_exemptions.age_65_and_blind_amount",
                type="money",
            )
            if p_pers_amount is not None or p_age_amount is not None:
                primary_unprorated = (
                    dollars(0) if p_pers_amount is None else p_pers_amount
                ) + (dollars(0) if p_age_amount is None else p_age_amount)
        if primary_unprorated is not None:
            p_from = field(
                context,
                "va.source_documents.2025_form_760py.page_1.field_13",
                type="date",
            )
            p_to = field(
                context,
                "va.source_documents.2025_form_760py.page_1.field_14",
                type="date",
            )
            p_ratio = None
            if p_from is not None and p_to is not None:
                if p_from <= year_start and p_to >= year_end:
                    p_ratio = 1
                elif p_from > year_start and p_to >= year_end:
                    p_ratio = lookup(
                        context,
                        "va.form760py.ratio_schedule",
                        keys=["moved_to_virginia", p_from],
                        type="rate",
                        column="exemption_ratio",
                    )
                elif p_from <= year_start and p_to < year_end:
                    p_ratio = lookup(
                        context,
                        "va.form760py.ratio_schedule",
                        keys=["moved_out_of_virginia", p_to],
                        type="rate",
                        column="exemption_ratio",
                    )
                elif p_from > year_start and p_to < year_end:
                    p_ratio_in = lookup(
                        context,
                        "va.form760py.ratio_schedule",
                        keys=["moved_to_virginia", p_from],
                        type="rate",
                        column="exemption_ratio",
                    )
                    p_ratio_out = lookup(
                        context,
                        "va.form760py.ratio_schedule",
                        keys=["moved_out_of_virginia", p_to],
                        type="rate",
                        column="exemption_ratio",
                    )
                    if p_ratio_in is not None and p_ratio_out is not None:
                        p_ratio = max(0, round_rate(p_ratio_in + p_ratio_out - 1, 3))
            if p_ratio is None:
                p_ratio = semantic_value(
                    context,
                    "prorated_exemptions.ratio",
                    type="rate",
                )
            if p_ratio is not None:
                primary_amount = round_dollars(primary_unprorated * p_ratio)

    if filing_status in ("2", "married_filing_jointly"):
        spouse_amount = semantic_value(
            context,
            "spouse.prorated_exemptions.prorated_exemption_amount",
            type="money",
        )
        if spouse_amount is None:
            spouse_unprorated = semantic_value(
                context,
                "spouse.prorated_exemptions.total_unprorated_exemption_amount",
                type="money",
            )
            if spouse_unprorated is None:
                s_pers_amount = semantic_value(
                    context,
                    "spouse.prorated_exemptions.personal_and_dependents_amount",
                    type="money",
                )
                s_age_amount = semantic_value(
                    context,
                    "spouse.prorated_exemptions.age_65_and_blind_amount",
                    type="money",
                )
                if s_pers_amount is not None or s_age_amount is not None:
                    spouse_unprorated = (
                        dollars(0) if s_pers_amount is None else s_pers_amount
                    ) + (dollars(0) if s_age_amount is None else s_age_amount)
            if spouse_unprorated is not None:
                s_from = field(
                    context,
                    "va.source_documents.2025_form_760py.page_1.field_15",
                    type="date",
                )
                s_to = field(
                    context,
                    "va.source_documents.2025_form_760py.page_1.field_16",
                    type="date",
                )
                s_ratio = None
                if s_from is not None and s_to is not None:
                    if s_from <= year_start and s_to >= year_end:
                        s_ratio = 1
                    elif s_from > year_start and s_to >= year_end:
                        s_ratio = lookup(
                            context,
                            "va.form760py.ratio_schedule",
                            keys=["moved_to_virginia", s_from],
                            type="rate",
                            column="exemption_ratio",
                        )
                    elif s_from <= year_start and s_to < year_end:
                        s_ratio = lookup(
                            context,
                            "va.form760py.ratio_schedule",
                            keys=["moved_out_of_virginia", s_to],
                            type="rate",
                            column="exemption_ratio",
                        )
                    elif s_from > year_start and s_to < year_end:
                        s_ratio_in = lookup(
                            context,
                            "va.form760py.ratio_schedule",
                            keys=["moved_to_virginia", s_from],
                            type="rate",
                            column="exemption_ratio",
                        )
                        s_ratio_out = lookup(
                            context,
                            "va.form760py.ratio_schedule",
                            keys=["moved_out_of_virginia", s_to],
                            type="rate",
                            column="exemption_ratio",
                        )
                        if s_ratio_in is not None and s_ratio_out is not None:
                            s_ratio = max(0, round_rate(s_ratio_in + s_ratio_out - 1, 3))
                if s_ratio is None:
                    s_ratio = semantic_value(
                        context,
                        "spouse.prorated_exemptions.ratio",
                        type="rate",
                    )
                if s_ratio is not None:
                    spouse_amount = round_dollars(spouse_unprorated * s_ratio)
        if primary_amount is None and spouse_amount is None:
            return no_value(evidence=[form_quote, col_a_quote, inst_quote])
        total = (dollars(0) if primary_amount is None else primary_amount) + (
            dollars(0) if spouse_amount is None else spouse_amount
        )
        return value(total, evidence=[form_quote, col_a_quote, inst_quote])

    if primary_amount is None:
        return no_value(evidence=[form_quote, col_a_quote, inst_quote])
    return value(primary_amount, evidence=[form_quote, col_a_quote, inst_quote])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_5",
    type="money",
    mode="copied",
)
def line_14_spouse_deductions(context):
    form_ev = embedded("14. Deductions from Schedule 760PY ADJ, Line 9................................................................... 14")
    col_b_ev = embedded("Filing Status 4 ONLY")
    column_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "If you reported any deductions on Virginia Schedule\n760PY ADJ, enter the total amount from Line 9 of Schedule\n760PY ADJ.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_ev, col_b_ev, column_ev])
    amount = semantic_value(context, "spouse_total_deductions", type="money")
    if amount is None:
        return no_value(evidence=[form_ev, col_b_ev, inst_ev])
    return value(amount, evidence=[form_ev, col_b_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_6",
    type="money",
    mode="copied",
)
def line_14_primary_deductions(context):
    form_ev = embedded("14. Deductions from Schedule 760PY ADJ, Line 9................................................................... 14")
    col_a_ev = embedded("Include Spouse if Filing Status 2")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0034",
        "If you reported any deductions on Virginia Schedule\n760PY ADJ, enter the total amount from Line 9 of Schedule\n760PY ADJ.",
    )
    amount = semantic_value(context, "primary_total_deductions", type="money")
    if amount is None:
        return no_value(evidence=[form_ev, col_a_ev, inst_ev])
    return value(amount, evidence=[form_ev, col_a_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_7",
    type="money",
    mode="calculated",
    provides="spouse_total_deductions_and_exemptions",
)
def line_15_spouse_total_deductions_and_exemptions(context):
    form_ev = embedded("Add Lines 11, 12, 13, and 14.............................................................................................. 15")
    col_b_ev = embedded("Filing Status 4 ONLY")
    column_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0029",
        "Enter numbers in Columns\nA and B only if you are using Filing Status 4.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_ev, col_b_ev, column_ev])
    line_10 = field(context, "va.source_documents.2025_form_760py.page_1.field_70", type="money")
    line_11 = field(context, "va.source_documents.2025_form_760py.page_1.field_72", type="money", blank="zero")
    line_12 = field(context, "va.source_documents.2025_form_760py.page_1.field_74", type="money", blank="zero")
    line_13 = field(context, "va.source_documents.2025_form_760py.page_2.field_3", type="money", blank="zero")
    line_14 = field(context, "va.source_documents.2025_form_760py.page_2.field_5", type="money", blank="zero")
    total = line_11 + line_12 + line_13 + line_14
    if line_10 is None and total == dollars(0):
        return no_value(evidence=[form_ev, col_b_ev])
    return value(total, evidence=[form_ev, col_b_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_8",
    type="money",
    mode="calculated",
    provides="total_deductions_and_exemptions",
)
def line_15_primary_total_deductions_and_exemptions(context):
    form_ev = embedded("Add Lines 11, 12, 13, and 14.............................................................................................. 15")
    col_a_ev = embedded("Include Spouse if Filing Status 2")
    line_10 = field(context, "va.source_documents.2025_form_760py.page_1.field_71", type="money")
    line_11 = field(context, "va.source_documents.2025_form_760py.page_1.field_73", type="money", blank="zero")
    line_12 = field(context, "va.source_documents.2025_form_760py.page_1.field_75", type="money", blank="zero")
    line_13 = field(context, "va.source_documents.2025_form_760py.page_2.field_4", type="money", blank="zero")
    line_14 = field(context, "va.source_documents.2025_form_760py.page_2.field_6", type="money", blank="zero")
    total = line_11 + line_12 + line_13 + line_14
    if line_10 is None and total == dollars(0):
        return no_value(evidence=[form_ev, col_a_ev])
    return value(total, evidence=[form_ev, col_a_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_9",
    type="money",
    mode="calculated",
    provides="spouse_virginia_taxable_income",
)
def line_16_spouse_virginia_taxable_income(context):
    form_ev = embedded("Virginia Taxable Income. Subtract Line 15 from Line 10............................................... 16")
    col_b_ev = embedded("Filing Status 4 ONLY")
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_ev, col_b_ev])
    line_10 = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_70",
        type="money",
    )
    if line_10 is None:
        return no_value(evidence=[form_ev, col_b_ev])
    line_15 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_7",
        type="money",
        blank="zero",
    )
    taxable_income = max(line_10 - line_15, dollars(0))
    return value(taxable_income, evidence=[form_ev, col_b_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_10",
    type="money",
    mode="calculated",
    provides="part_year_virginia_taxable_income",
)
def line_16_primary_virginia_taxable_income(context):
    form_ev = embedded("Virginia Taxable Income. Subtract Line 15 from Line 10............................................... 16")
    col_a_ev = embedded("Include Spouse if Filing Status 2")
    line_10 = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_71",
        type="money",
    )
    if line_10 is None:
        return no_value(evidence=[form_ev, col_a_ev])
    line_15 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_8",
        type="money",
        blank="zero",
    )
    taxable_income = max(line_10 - line_15, dollars(0))
    return value(taxable_income, evidence=[form_ev, col_a_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_11",
    type="money",
    mode="calculated",
    provides="spouse_income_tax",
)
def line_17_spouse_income_tax(context):
    form_ev = embedded(
        "Tax amount from Tax Table or Tax Rate Schedule.............................................................. 17"
    )
    col_b_ev = embedded("Filing Status 4 ONLY")
    line_17_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0035",
        "If Line 16 exceeds the amount listed in the Tax Table included\nin these instructions, compute the tax from the Tax Rate\nSchedule for You on Line 17a and Spouse on Line 17b.",
    )
    rate_sched_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0054",
        "If your taxable income is $90,000, your tax is $720 + 5.75% of the amount over $17,000.\nThis equals $720 + (.0575 x $73,000) = $720 + $4,197.50 = $4,917.50 which should be rounded to $4,918.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("4", "married_filing_combined"):
        return no_value(evidence=[form_ev, col_b_ev])

    line_10_b = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_70",
        type="money",
    )
    line_10_a = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_71",
        type="money",
    )
    if line_10_a is not None or line_10_b is not None:
        combined_vagi = (line_10_a if line_10_a is not None else dollars(0)) + (
            line_10_b if line_10_b is not None else dollars(0)
        )
        threshold = lookup(
            context,
            "va.form760py.filing_threshold",
            keys=["married_filing_combined"],
            type="money",
            column="filing_threshold",
        )
        if threshold is not None and combined_vagi < threshold:
            return value(dollars(0), evidence=[form_ev, col_b_ev, line_17_ev])

    taxable_income = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_9",
        type="money",
    )
    if taxable_income is None:
        return no_value(evidence=[form_ev, col_b_ev, line_17_ev])
    if taxable_income <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_b_ev, line_17_ev])

    table_tax = lookup(
        context,
        "va.form760py.tax_table",
        keys=[taxable_income],
        type="money",
        column="tax",
    )
    if table_tax is not None:
        return value(table_tax, evidence=[form_ev, col_b_ev, line_17_ev])

    base_tax = lookup(
        context,
        "va.form760py.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form760py.tax_rate_schedule",
        keys=[taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form760py.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[form_ev, col_b_ev, line_17_ev, rate_sched_ev])

    computed_tax = round_dollars(base_tax + (taxable_income - excess_over) * rate)
    return value(computed_tax, evidence=[form_ev, col_b_ev, line_17_ev, rate_sched_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_12",
    type="money",
    mode="calculated",
    provides="income_tax",
)
def line_17_primary_income_tax(context):
    form_ev = embedded(
        "Tax amount from Tax Table or Tax Rate Schedule.............................................................. 17"
    )
    col_a_ev = embedded("Include Spouse if Filing Status 2")
    line_17_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0035",
        "If Line 16 exceeds the amount listed in the Tax Table included\nin these instructions, compute the tax from the Tax Rate\nSchedule for You on Line 17a and Spouse on Line 17b.",
    )
    rate_sched_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0054",
        "If your taxable income is $90,000, your tax is $720 + 5.75% of the amount over $17,000.\nThis equals $720 + (.0575 x $73,000) = $720 + $4,197.50 = $4,917.50 which should be rounded to $4,918.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    status_key = None
    if filing_status in ("1", "single"):
        status_key = "single"
    elif filing_status in ("2", "married_filing_jointly"):
        status_key = "married_filing_jointly"
    elif filing_status in ("3", "married_filing_separately"):
        status_key = "married_filing_separately"
    elif filing_status in ("4", "married_filing_combined"):
        status_key = "married_filing_combined"

    line_10_a = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_71",
        type="money",
    )
    if status_key is not None:
        vagi_for_threshold = None
        if status_key == "married_filing_combined":
            line_10_b = field(
                context,
                "va.source_documents.2025_form_760py.page_1.field_70",
                type="money",
            )
            if line_10_a is not None or line_10_b is not None:
                vagi_for_threshold = (
                    line_10_a if line_10_a is not None else dollars(0)
                ) + (line_10_b if line_10_b is not None else dollars(0))
        elif line_10_a is not None:
            vagi_for_threshold = line_10_a

        if vagi_for_threshold is not None:
            threshold = lookup(
                context,
                "va.form760py.filing_threshold",
                keys=[status_key],
                type="money",
                column="filing_threshold",
            )
            if threshold is not None and vagi_for_threshold < threshold:
                return value(dollars(0), evidence=[form_ev, col_a_ev, line_17_ev])

    taxable_income = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_10",
        type="money",
    )
    if taxable_income is None:
        return no_value(evidence=[form_ev, col_a_ev, line_17_ev])
    if taxable_income <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_a_ev, line_17_ev])

    table_tax = lookup(
        context,
        "va.form760py.tax_table",
        keys=[taxable_income],
        type="money",
        column="tax",
    )
    if table_tax is not None:
        return value(table_tax, evidence=[form_ev, col_a_ev, line_17_ev])

    base_tax = lookup(
        context,
        "va.form760py.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form760py.tax_rate_schedule",
        keys=[taxable_income],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form760py.tax_rate_schedule",
        keys=[taxable_income],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[form_ev, col_a_ev, line_17_ev, rate_sched_ev])

    computed_tax = round_dollars(base_tax + (taxable_income - excess_over) * rate)
    return value(computed_tax, evidence=[form_ev, col_a_ev, line_17_ev, rate_sched_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_13",
    type="money",
    mode="calculated",
    provides="total_tax",
)
def line_18_total_tax(context):
    form_ev = embedded(
        "Total Tax. Add Line 17, Column A and Line 17, Column B...........................................................................................18"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0035",
        "Line 18 Total Tax\nAdd Line 17a and Line 17b, and enter the result.",
    )

    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    status_key = None
    if filing_status in ("1", "single"):
        status_key = "single"
    elif filing_status in ("2", "married_filing_jointly"):
        status_key = "married_filing_jointly"
    elif filing_status in ("3", "married_filing_separately"):
        status_key = "married_filing_separately"
    elif filing_status in ("4", "married_filing_combined"):
        status_key = "married_filing_combined"

    line_10_a = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_71",
        type="money",
    )
    if status_key is not None:
        vagi_for_threshold = None
        if status_key == "married_filing_combined":
            line_10_b = field(
                context,
                "va.source_documents.2025_form_760py.page_1.field_70",
                type="money",
            )
            if line_10_a is not None or line_10_b is not None:
                vagi_for_threshold = (
                    line_10_a if line_10_a is not None else dollars(0)
                ) + (line_10_b if line_10_b is not None else dollars(0))
        elif line_10_a is not None:
            vagi_for_threshold = line_10_a

        if vagi_for_threshold is not None:
            threshold = lookup(
                context,
                "va.form760py.filing_threshold",
                keys=[status_key],
                type="money",
                column="filing_threshold",
            )
            if threshold is not None and vagi_for_threshold < threshold:
                return value(dollars(0), evidence=[form_ev, inst_ev])

    line_17_a = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_12",
        type="money",
    )
    line_17_b = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_11",
        type="money",
    )
    if line_17_a is None and line_17_b is None:
        return no_value(evidence=[form_ev, inst_ev])

    total = (line_17_a if line_17_a is not None else dollars(0)) + (
        line_17_b if line_17_b is not None else dollars(0)
    )
    return value(total, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_14",
    type="money",
    mode="user_entry",
)
def line_19a_primary_virginia_tax_withheld(context):
    form_ev = embedded(
        "19a. Your Virginia income tax withheld. Enclose copies of Forms W-2, W-2G, 1099, and VK-1............................................19a"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0036",
        "Line 19(a) YOUR Virginia Income Tax Withheld\nEnter the amount of Virginia tax withheld from the W-2,\n1099, and VK-1 form(s) for the person whose Social Security\nNumber is in the “A: Your Social Security Number” box in the\nname and address section on Form 760PY.",
    )
    withheld = fact(
        context,
        "virginia_tax_withheld.primary_taxpayer",
        type="money",
        label="Your Virginia income tax withheld",
        description="Virginia income tax withheld from Forms W-2, W-2G, 1099, and VK-1 for the primary taxpayer.",
    )
    if withheld is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(withheld, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_15",
    type="money",
    mode="user_entry",
)
def line_19b_spouse_virginia_tax_withheld(context):
    form_ev = embedded(
        "19b. Spouse's Virginia income tax withheld. Enclose copies of Forms W-2, W-2G, 1099, and VK-1.....................................19b"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0036",
        "Line 19(b) SPOUSE’S Virginia Income Tax Withheld\nEnter the amount of Virginia tax withheld from the W-2,\n\n1099 and VK-1 form(s) for the person whose Social Security\nNumber is in the “B: Spouse’s Social Security Number” box\nin the name and address section on Form 760PY. If you are\nusing Filing Status 4, this must be the person whose income is\nreported in Column B. If filing a separate return (Filing Status\n3), do not enter your spouse’s withholding.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("2", "4", "married_filing_jointly", "married_filing_combined"):
        return no_value(evidence=[form_ev, inst_ev])

    withheld = fact(
        context,
        "virginia_tax_withheld.spouse",
        type="money",
        label="Spouse's Virginia income tax withheld",
        description="Virginia income tax withheld from Forms W-2, W-2G, 1099, and VK-1 for your spouse (Filing Status 2 or 4 only).",
    )
    if withheld is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(withheld, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_16",
    type="money",
    mode="user_entry",
)
def line_20_combined_estimated_tax_payments(context):
    form_ev = embedded(
        "20. Combined 2025 Estimated Tax Payments..........................................................................................................................20"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0036",
        "Line 20 Combined 2025 Estimated Tax Payments\nEnter your total 2025 estimated Virginia income tax payments.\nIf using Filing Status 2 or 4, enter the total payments made\nby you and your spouse, even if the payments were made\nusing separate Form 760ES vouchers.",
    )
    payments = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="Combined 2025 Estimated Tax Payments",
        description="Total 2025 estimated Virginia income tax payments made by you (and your spouse if Filing Status 2 or 4).",
    )
    if payments is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(payments, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_17",
    type="money",
    mode="user_entry",
)
def line_21_prior_year_overpayment_credited(context):
    form_ev = embedded(
        "21. 2024 overpayment credited to 2025 estimated taxes.........................................................................................................21"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0036",
        "Line 21 Income Tax Carryover from Prior Year\nEnter amount of 2024 overpayment applied toward 2025\nestimated tax.",
    )
    credit = fact(
        context,
        "prior_year_overpayment_credited",
        type="money",
        label="2024 overpayment credited to 2025 estimated taxes",
        description="Amount of 2024 Virginia income tax overpayment applied toward 2025 estimated tax.",
    )
    if credit is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(credit, evidence=[form_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_18",
    type="money",
    mode="copied",
)
def line_22_extension_payment(context):
    form_ev = embedded(
        "22. Extension Payment - Enter amount paid on Form 760IP...................................................................................................22"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0036",
        "Line 22 Combined Extension Payments\nEnter the total tentative tax paid with Form 760IP, if applicable.",
    )
    amount = semantic_value(context, "payment_amount", type="money")
    if amount is None:
        amount = fact(
            context,
            "extension_payments_paid",
            type="money",
            label="Extension Payment - Enter amount paid on Form 760IP",
        )
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(amount, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_19",
    type="money",
    mode="copied",
)
def line_23_low_income_or_va_eic_credit(context):
    form_ev = embedded(
        "23. Tax Credit for Low-Income Individuals or Virginia Earned Income Credit from Schedule 760PY ADJ, Line 17...............23"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0037",
        "Enter the credit amount\nfrom Line 17 of Schedule 760PY ADJ on Line 23 of Form\n760PY.",
    )
    amount = semantic_value(context, "credit_amount_low_income_or_eic", type="money")
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(amount, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_20",
    type="money",
    mode="copied",
)
def line_24_credit_for_taxes_paid_to_another_state(context):
    form_ev = embedded(
        "24. Total credit for taxes paid to another state from Schedule OSC........................................................................................24"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0037",
        "If you are eligible, calculate the credit by completing Schedule\nOSC. Enter on Line 24 the credit amount from Schedule OSC,\nLine 21.",
    )
    amount = semantic_value(context, "total_credit", type="money")
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(amount, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_21",
    type="money",
    mode="copied",
)
def line_25_credits_from_schedule_cr(context):
    form_ev = embedded(
        "25. Credits from Schedule CR, Section 5, Line 1A...................................................................................................................25"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0037",
        "Line 25 Credits from Schedule CR\nComplete Schedule CR and enclose it with your return to\nclaim the following tax credits.",
    )
    amount = semantic_value(context, "total_current_year_credits", type="money")
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(amount, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_22",
    type="money",
    mode="calculated",
    provides="part_year_total_payments_and_credits",
)
def line_26_total_payments_and_credits(context):
    form_ev = embedded(
        "26. Total payments and credits. Add Lines 19a through 25..............................................................................................26"
    )
    line_19a = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_19b = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_19",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_21",
        type="money",
        blank="zero",
    )
    total = (
        line_19a
        + line_19b
        + line_20
        + line_21
        + line_22
        + line_23
        + line_24
        + line_25
    )
    return value(total, evidence=[form_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_23",
    type="money",
    mode="calculated",
    provides="income_tax_owed",
)
def line_27_income_tax_you_owe(context):
    form_ev = embedded(
        "27. If Line 18 is larger than Line 26, enter the difference. This is the INCOME TAX YOU OWE............................................27"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 27 Income Tax You Owe\nIf Line 18 is larger than Line 26, enter the difference and\nskip to Line 32.",
    )
    line_18 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_13",
        type="money",
    )
    line_26 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_22",
        type="money",
        blank="zero",
    )
    if line_18 is None:
        return no_value(evidence=[form_ev, inst_ev])
    if line_18 > line_26:
        return value(line_18 - line_26, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_24",
    type="money",
    mode="calculated",
    provides="overpayment_amount",
)
def line_28_overpayment_amount(context):
    form_ev = embedded(
        "28. If Line 26 is larger than Line 18, enter the difference. This is the OVERPAYMENT AMOUNT..............................................28"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 28 Overpayment Amount\nIf Line 26 is larger than Line 18, enter the difference.",
    )
    line_18 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_22",
        type="money",
    )
    if line_26 is None:
        return no_value(evidence=[form_ev, inst_ev])
    if line_26 > line_18:
        return value(line_26 - line_18, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_25",
    type="money",
    mode="user_entry",
)
def line_29_overpayment_credited_to_estimated_tax(context):
    form_ev = embedded(
        "29. Amount of overpayment on Line 28 to be CREDITED TO 2026 ESTIMATED INCOME TAX................................................29"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 29 Credit to Estimated Tax\nEnter the amount of net overpayment from Line 28 to be\ncredited to 2026 estimated tax in the respective columns.",
    )
    skip_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 27 Income Tax You Owe\nIf Line 18 is larger than Line 26, enter the difference and\nskip to Line 32.",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_24",
        type="money",
    )
    if line_28 is None or line_28 <= dollars(0):
        return no_value(evidence=[form_ev, inst_ev, skip_ev])
    credited = fact(
        context,
        "overpayment_credited_to_estimated_tax",
        type="money",
        label="Amount of overpayment on Line 28 to be credited to 2026 estimated income tax",
        description="Amount of net overpayment from Line 28 to be credited to 2026 estimated Virginia income tax.",
    )
    if credited is None:
        return no_value(evidence=[form_ev, inst_ev])
    clamped = max(dollars(0), min(credited, line_28))
    return value(clamped, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_26",
    type="money",
    mode="copied",
)
def line_30_commonwealth_savers_contributions(context):
    form_ev = embedded(
        "Commonwealth Savers (formerly Virginia529 and ABLE) Contributions from Schedule VAC, Section I, Line 6..............30"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 30 Commonwealth Savers Contributions\nIf you would like to contribute some or all of your refund to one\nor more Commonwealth Savers accounts, enter the amount\nfrom Schedule VAC, Part I, Section B, Line 6.",
    )
    amount = semantic_value(
        context,
        "total_commonwealth_savers_contributions",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(amount, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_27",
    type="money",
    mode="copied",
)
def line_31_other_voluntary_contributions(context):
    form_ev = embedded(
        "Other Voluntary Contributions from Schedule VAC, Section II, Line 14.............................................................................31"
    )
    inst_ev_1 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 31 Other Contributions from Schedule VAC\nIf you contributed to one or more other voluntary contribution\norganizations listed in the income tax instructions, enter the",
    )
    inst_ev_2 = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0037",
        "amount from Schedule VAC, Part II, Section D, Line 14.",
    )
    amount = semantic_value(
        context,
        "total_voluntary_contributions",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev_1, inst_ev_2])
    return value(amount, evidence=[form_ev, inst_ev_1, inst_ev_2])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_28",
    type="boolean",
    mode="user_entry",
)
def line_32_form_760c_or_760f_enclosed(context):
    form_ev = embedded(
        "........................................Enclose 760C or 760F and check here..................................................."
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Check the box and enclose Form 760C or Form 760F (for\nFarmers, Fishermen or Merchant Seamen) even if you\ncomputed no addition to tax/or if you are claiming one\nof the exceptions that voids the addition to tax.",
    )
    enclosed = fact(
        context,
        "form_760c_or_760f_enclosed",
        type="boolean",
        label="Enclose Form 760C or Form 760F",
        description="Check if Form 760C or Form 760F (for Farmers, Fishermen, or Merchant Seamen) is enclosed with your return.",
    )
    if enclosed is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(enclosed, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_29",
    type="money",
    mode="copied",
)
def line_32_addition_to_tax_penalty_and_interest(context):
    form_ev = embedded(
        "Addition to Tax, Penalty, and Interest from enclosed Schedule 760PY ADJ, Line 21."
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0038",
        "Line 32 Addition to Tax, Penalty and Interest\nEnter the total adjustments from Schedule 760PY ADJ, Line\n21.",
    )
    amount = semantic_value(
        context,
        "total_addition_to_tax_penalty_and_interest",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(amount, evidence=[form_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_30",
    type="boolean",
    mode="calculated",
    provides="is_no_sales_and_use_tax_due",
)
def line_33_no_sales_and_use_tax_due(context):
    form_ev = embedded("Check here if no sales and use tax is due")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0039",
        "Report any sales tax you\nowe on your return. If you do not owe sales tax, check the\ncorresponding box on your form.",
    )
    ws_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0041",
        "If you have no sales and\nuse tax to report, you must fill in the oval on Form 760PY, Line 33.",
    )
    use_tax = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_31",
        type="money",
        blank="zero",
    )
    if use_tax <= dollars(0):
        return value(True, evidence=[form_ev, inst_ev, ws_ev])
    return value(False, evidence=[form_ev, inst_ev, ws_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_31",
    type="money",
    mode="calculated",
    provides="consumer_use_tax",
)
def line_33_consumer_use_tax(context):
    form_ev = embedded(
        "Sales and Use Tax is due on Internet, mail order, and out-of-state purchases (Consumer’s Use Tax)."
    )
    line_33_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0039",
        "Line 33 Sales and Use Tax (Consumer’s Use Tax)\nIf you purchased merchandise from retailers without\npaying sales tax you must pay the sales tax directly to the\nDepartment. When retail sellers do not collect sales tax,\nit becomes the purchaser’s responsibility to pay the sales\ntax (i.e., consumer’s use tax). Report any sales tax you\nowe on your return.",
    )
    threshold_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0039",
        "You can use the table below to estimate the tax you owe for\npurchases under $1,000. For purchases of $1,000 or more\nuse the worksheet at the end of this section.",
    )
    table_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0040",
        "Sales Tax Estimation Table\nUse this to estimate the amount you owe for unpaid sales tax.",
    )
    worksheet_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0041",
        "Sales and Use Tax Worksheet\n\nA. General\nMerchandise\n\nB. Food and\nPersonal Hygiene\n\n5.3%, 6.0%,\n6.3% or 7.0%*\n\nProducts\n\n1.0%\n1.\nEnter Taxable\nPurchases\n____________________\n____________________\n2.\nMultiply by sales\ntax rate\n____________________\n____________________\n3.\nAdd Line 2,\nColumns A and B\n____________________\n\nEnter the total on Form 760PY, Line 33.",
    )

    general_purchases = fact(
        context,
        "consumer_use_tax_general_purchases",
        type="money",
        label="Untaxed general merchandise purchases",
        description="Total untaxed general merchandise purchases shipped or brought into Virginia during 2025 on which Virginia sales tax was not paid.",
    )
    food_purchases = fact(
        context,
        "consumer_use_tax_food_purchases",
        type="money",
        label="Untaxed food and personal hygiene purchases",
        description="Total untaxed eligible food for home consumption and personal hygiene product purchases shipped or brought into Virginia during 2025 on which Virginia sales tax was not paid.",
    )

    gen_amt = (
        max(general_purchases, dollars(0))
        if general_purchases is not None
        else dollars(0)
    )
    food_amt = (
        max(food_purchases, dollars(0))
        if food_purchases is not None
        else dollars(0)
    )
    total_purchases = gen_amt + food_amt

    if total_purchases <= dollars(0):
        return no_value(evidence=[form_ev, line_33_ev])

    general_rate_choice = None
    if gen_amt > dollars(0):
        general_rate_choice = choice(
            context,
            "consumer_use_tax_general_rate",
            label="Virginia general sales and use tax rate for your locality",
            description="General sales and use tax rate for the Virginia city or county where the untaxed merchandise was delivered.",
            options={
                "general_5_3_percent": "5.3% General Rate (all other Virginia cities and counties)",
                "general_6_percent": "6.0% General Rate (Hampton Roads, Northern Virginia, and Central Virginia regions)",
                "general_6_3_percent": "6.3% General Rate (Danville, Charlotte, Gloucester, Halifax, Henry, Northampton, Patrick, Pittsylvania)",
                "general_7_percent": "7.0% General Rate (Historic Triangle region)",
            },
        )
        if general_rate_choice is None:
            return no_value(evidence=[form_ev, line_33_ev, threshold_ev])

    if total_purchases < dollars(1000):
        if gen_amt > dollars(0):
            general_tax = lookup(
                context,
                "va.form760py.sales_tax_estimation_table",
                keys=[gen_amt, general_rate_choice],
                type="money",
                column="sales_tax",
            )
            if general_tax is None:
                return no_value(evidence=[form_ev, line_33_ev, threshold_ev, table_ev])
        else:
            general_tax = dollars(0)

        if food_amt > dollars(0):
            food_tax = lookup(
                context,
                "va.form760py.sales_tax_estimation_table",
                keys=[food_amt, "food_hygiene_1_percent"],
                type="money",
                column="sales_tax",
            )
            if food_tax is None:
                return no_value(evidence=[form_ev, line_33_ev, threshold_ev, table_ev])
        else:
            food_tax = dollars(0)

        total_tax = general_tax + food_tax
        if total_tax <= dollars(0):
            return no_value(evidence=[form_ev, line_33_ev, threshold_ev, table_ev])
        return value(total_tax, evidence=[form_ev, line_33_ev, threshold_ev, table_ev])

    if gen_amt > dollars(0):
        if general_rate_choice == "general_5_3_percent":
            general_rate = 0.053
        elif general_rate_choice == "general_6_percent":
            general_rate = 0.06
        elif general_rate_choice == "general_6_3_percent":
            general_rate = 0.063
        elif general_rate_choice == "general_7_percent":
            general_rate = 0.07
        else:
            return no_value(evidence=[form_ev, line_33_ev, threshold_ev, worksheet_ev])
        general_tax_exact = gen_amt * general_rate
    else:
        general_tax_exact = dollars(0)

    food_tax_exact = food_amt * 0.01
    total_tax = round_dollars(general_tax_exact + food_tax_exact)
    if total_tax <= dollars(0):
        return no_value(evidence=[form_ev, line_33_ev, threshold_ev, worksheet_ev])
    return value(total_tax, evidence=[form_ev, line_33_ev, threshold_ev, worksheet_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_32",
    type="money",
    mode="calculated",
    provides="total_additional_charges_and_contributions",
)
def line_34_total_additional_charges_and_contributions(context):
    form_ev = embedded(
        "34. Add Lines 29 through 33..................................................................................................................................................34"
    )
    line_29 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_25",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_33 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_31",
        type="money",
        blank="zero",
    )
    total = line_29 + line_30 + line_31 + line_32 + line_33
    return value(total, evidence=[form_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_33",
    type="boolean",
    mode="user_entry",
)
def line_35_paying_by_credit_or_debit_card(context):
    form_ev = embedded(
        "Check here if paying by credit or debit card - See instructions..................................................................................."
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0042",
        "After you complete the transaction be sure to check the box\non Line 35 indicating that you have arranged for a credit or\ndebit card payment.",
    )
    amount_owed = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_34",
        type="money",
    )
    if amount_owed is None or amount_owed <= dollars(0):
        return no_value(evidence=[form_ev, inst_ev])
    paying_by_card = fact(
        context,
        "paying_by_credit_or_debit_card",
        type="boolean",
        label="Paying by credit or debit card",
        description="Whether you have arranged to pay the amount you owe on Line 35 by credit or debit card.",
    )
    if paying_by_card is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(paying_by_card, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_34",
    type="money",
    mode="calculated",
    provides="part_year_resident_amount_you_owe",
)
def line_35_amount_you_owe(context):
    form_ev = embedded(
        "If you owe tax on Line 27, add Lines 27 and 34 - OR - If Line 28 is an overpayment and Line 34 is larger than Line\n28, enter the difference. Enclose payment or pay at www.tax.virginia.gov.......................AMOUNT YOU OWE..........35"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0042",
        "Line 35 Amount You Owe\nIf You Owe Tax on Line 27, add Line 27 and Line 34.\n\n—OR—\nIf Line 28 is an OVERPAYMENT and Line 34 is LARGER\nTHAN Line 28, deduct Line 28 from Line 34.",
    )
    line_27 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_32",
        type="money",
        blank="zero",
    )
    if line_27 > dollars(0):
        return value(line_27 + line_34, evidence=[form_ev, inst_ev])
    if line_34 > line_28:
        return value(line_34 - line_28, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_35",
    type="money",
    mode="calculated",
    provides="refund_amount",
)
def line_36_your_refund(context):
    form_ev = embedded(
        "If Line 28 is larger than Line 34, subtract Line 34 from Line 28.....................................................YOUR REFUND..........36"
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "If Line 28 is larger than Line 34, deduct Line 34 from Line 28\nand enter the amount to be refunded.",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_24",
        type="money",
    )
    line_34 = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_32",
        type="money",
        blank="zero",
    )
    if line_28 is None:
        return no_value(evidence=[form_ev, inst_ev])
    if line_28 > line_34:
        return value(line_28 - line_34, evidence=[form_ev, inst_ev])
    return no_value(evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_36",
    type="text",
    mode="user_entry",
)
def direct_deposit_routing_transit_number(context):
    heading_ev = embedded("DIRECT BANK DEPOSIT")
    label_ev = embedded("Your Bank Routing Transit Number")
    refund_ev = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    dd_inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Get Your Refund Faster With Direct Deposit: Have your\nrefund deposited directly into your bank account.",
    )
    routing_inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Bank Routing Number: Enter your bank’s 9-digit routing\ntransit number printed on the bottom of your check.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_35",
        type="money",
    )
    if refund is None or refund <= dollars(0):
        return no_value(evidence=[heading_ev, label_ev, refund_ev, dd_inst_ev])
    routing_number = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="Bank routing transit number",
        description="Your bank's 9-digit routing transit number for direct deposit of your refund (domestic accounts only; leave blank to receive a refund check).",
    )
    if routing_number is None:
        return no_value(evidence=[heading_ev, label_ev, refund_ev, routing_inst_ev])
    return value(routing_number, evidence=[heading_ev, label_ev, dd_inst_ev, routing_inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_37",
    type="text",
    mode="user_entry",
)
def direct_deposit_bank_account_number(context):
    dd_form_ev = embedded("DIRECT BANK DEPOSIT")
    form_ev = embedded("Your Bank Account Number")
    dd_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Get Your Refund Faster With Direct Deposit: Have your\nrefund deposited directly into your bank account.",
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Bank Account Number: Enter your bank account number\nup to 17 digits. Do not enter hyphens, spaces or special\nsymbols. Do not include the check number.",
    )
    opt_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "If you prefer to have a refund check mailed to you, or if the\ndestination of the funds is outside the territorial jurisdiction of\nthe United States, do not complete the Direct Bank Deposit\ninformation.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_35",
        type="money",
    )
    if refund is None or refund <= dollars(0):
        return no_value(evidence=[dd_form_ev, form_ev, dd_ev])
    account_number = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="Bank account number",
        description="Your domestic bank account number (up to 17 digits, without hyphens, spaces, special symbols, or check number) for direct deposit of your refund.",
    )
    if account_number is None:
        return no_value(evidence=[dd_form_ev, form_ev, opt_ev])
    return value(account_number, evidence=[dd_form_ev, form_ev, dd_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_38",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_checking(context):
    dd_form_ev = embedded("DIRECT BANK DEPOSIT")
    form_ev = embedded("Checking")
    dd_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Get Your Refund Faster With Direct Deposit: Have your\nrefund deposited directly into your bank account.",
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Fill in the bank account information and indicate whether the\naccount number is for a checking or savings account.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_35",
        type="money",
    )
    if refund is None or refund <= dollars(0):
        return no_value(evidence=[dd_form_ev, form_ev, dd_ev])
    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Direct deposit account type",
        description="Indicate whether the bank account for direct deposit of your refund is a checking or savings account.",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value("checking", evidence=[dd_form_ev, form_ev, dd_ev, inst_ev])
    return no_value(evidence=[dd_form_ev, form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_39",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_savings(context):
    dd_form_ev = embedded("DIRECT BANK DEPOSIT")
    form_ev = embedded("Savings")
    dd_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Get Your Refund Faster With Direct Deposit: Have your\nrefund deposited directly into your bank account.",
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0043",
        "Fill in the bank account information and indicate whether the\naccount number is for a checking or savings account.",
    )
    refund = field(
        context,
        "va.source_documents.2025_form_760py.page_2.field_35",
        type="money",
    )
    if refund is None or refund <= dollars(0):
        return no_value(evidence=[dd_form_ev, form_ev, dd_ev])
    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Direct deposit account type",
        description="Indicate whether the bank account for direct deposit of your refund is a checking or savings account.",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value("savings", evidence=[dd_form_ev, form_ev, dd_ev, inst_ev])
    return no_value(evidence=[dd_form_ev, form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_40",
    type="boolean",
    mode="user_entry",
)
def authorize_preparer_discussion(context):
    form_ev = embedded(
        "I (We) authorize the Department of Taxation to discuss this return with my (our) preparer."
    )
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0044",
        "Check this box if\nyou would like to give the Department authorization to\ndiscuss your return information with your tax preparer.",
    )
    authorized = fact(
        context,
        "authorize_preparer_discussion",
        type="boolean",
        label="Authorize Department of Taxation to discuss return with preparer",
        description="Check if you authorize the Virginia Department of Taxation to discuss this return with your tax preparer.",
    )
    if authorized is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(authorized, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_41",
    type="boolean",
    mode="user_entry",
)
def agree_to_obtain_form_1099g_electronically(context):
    form_ev = embedded("I agree to obtain my Form 1099-G at www.tax.virginia.gov.")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0045",
        "At the bottom of the return above the signature area, a\ncheck box is provided for you to indicate that you agree to\nreceive your statement of refund (Form 1099-G) electronically\ninstead of receiving a copy by mail.",
    )
    agreed = fact(
        context,
        "agree_to_obtain_form_1099_g_electronically",
        type="boolean",
        label="Agree to obtain Form 1099-G electronically",
        description="Check if you agree to obtain your Form 1099-G electronically at www.tax.virginia.gov instead of by mail.",
    )
    if agreed is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(agreed, evidence=[form_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_42",
    type="text",
    mode="user_entry",
)
def primary_taxpayer_phone_number(context):
    form_ev = embedded("Your Phone Number")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "Enter phone numbers in the space provided.",
    )
    phone_number = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Your phone number",
        description="Your daytime telephone number.",
    )
    if phone_number is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(phone_number, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_43",
    type="date",
    mode="user_entry",
)
def primary_taxpayer_signature_date(context):
    form_ev = embedded("Your Signature\nYour Phone Number\nDate")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "Be sure to sign and date your return.",
    )
    signature_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Your signature date",
        description="Date you signed your Form 760PY return.",
    )
    if signature_date is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(signature_date, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_44",
    type="text",
    mode="user_entry",
)
def spouse_phone_number(context):
    joint_ev = embedded("Spouse’s Signature (If a joint return, both must sign)")
    form_ev = embedded("Spouse’s Phone Number")
    joint_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "If filing jointly, both\nspouses must sign the return.",
    )
    phone_inst = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "Enter phone numbers in the space provided.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("2", "4"):
        return no_value(evidence=[joint_ev, form_ev, joint_inst])
    phone_number = fact(
        context,
        "spouse_phone_number",
        type="text",
        label="Spouse's phone number",
        description="Your spouse's daytime telephone number (for Filing Status 2 or 4).",
    )
    if phone_number is None:
        return no_value(evidence=[joint_ev, form_ev, phone_inst])
    return value(phone_number, evidence=[joint_ev, form_ev, joint_inst, phone_inst])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_45",
    type="date",
    mode="user_entry",
)
def spouse_signature_date(context):
    form_ev = embedded("Spouse’s Signature (If a joint return, both must sign)\nSpouse’s Phone Number\nDate")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "Be sure to sign and date your return. If filing jointly, both\nspouses must sign the return.",
    )
    filing_status = field(
        context,
        "va.source_documents.2025_form_760py.page_1.field_34",
        type="choice",
    )
    if filing_status not in ("2", "4"):
        return no_value(evidence=[form_ev, inst_ev])
    signature_date = fact(
        context,
        "spouse_signature_date",
        type="date",
        label="Spouse's signature date",
        description="Date your spouse signed Form 760PY (for Filing Status 2 or 4).",
    )
    if signature_date is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(signature_date, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_46",
    type="text",
    mode="user_entry",
)
def preparer_name(context):
    form_ev = embedded("Preparer’s Name")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "If you paid someone to prepare your return, the preparer should\nprovide their contact information in the spaces provided.",
    )
    name = fact(
        context,
        "preparer_name",
        type="text",
        label="Preparer's name",
        description="Name of the paid preparer who prepared your return, if applicable.",
    )
    if name is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(name, evidence=[form_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_47",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    form_ev = embedded("Preparer’s Phone Number")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "If you paid someone to prepare your return, the preparer should\nprovide their contact information in the spaces provided.",
    )
    phone_number = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Preparer’s Phone Number",
        description="Phone number of the paid tax return preparer.",
    )
    if phone_number is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(phone_number, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_48",
    type="date",
    mode="user_entry",
)
def preparer_signature_date(context):
    form_ev = embedded("Date")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "If you paid someone to prepare your return, the preparer should\nprovide their contact information in the spaces provided.",
    )
    signature_date = fact(
        context,
        "preparer_signature_date",
        type="date",
        label="Preparer’s Signature Date",
        description="Date the paid tax return preparer signed the return.",
    )
    if signature_date is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(signature_date, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_49",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    form_ev = embedded("Firm’s Name (or Yours if Self-Employed)")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "If you paid someone to prepare your return, the preparer should\nprovide their contact information in the spaces provided.",
    )
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s Name (or Yours if Self-Employed)",
        description="Name of the paid preparer's firm, or the preparer's name if self-employed.",
    )
    if firm_name is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(firm_name, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_50",
    type="text",
    mode="user_entry",
)
def preparer_ptin(context):
    form_ev = embedded("Preparer’s PTIN")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "For taxable years beginning on or after January 1, 2019, an\nincome tax return preparer who has the primary responsibility\nfor the overall substantive accuracy of the preparation of a\nreturn or claim for refund is required to include their Preparer\nTax Identification Number (PTIN) on such return.",
    )
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer’s PTIN",
        description="Preparer Tax Identification Number (PTIN) of the paid tax return preparer.",
    )
    if ptin is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(ptin, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_51",
    type="text",
    mode="user_entry",
)
def preparer_vendor_code(context):
    form_ev = embedded("Vendor Code")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "For returns completed by a paid preparer, the tax preparer\nshould complete these fields.",
    )
    code = fact(
        context,
        "vendor_code",
        type="text",
        label="Vendor Code",
        description="Software vendor code completed by a paid tax return preparer.",
    )
    if code is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(code, evidence=[form_ev, inst_ev])

@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_52",
    type="text",
    mode="user_entry",
)
def preparer_filing_election_code(context):
    form_ev = embedded("Filing Election Code")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "For returns completed by a paid preparer, the tax preparer\nshould complete these fields. Use one of the codes below\nto complete the Filing Election Code field.",
    )
    code = fact(
        context,
        "filing_election_code",
        type="text",
        label="Filing Election Code",
        description="Paid preparer filing election code (Codes 2 through 6) indicating why the return is not filed electronically.",
    )
    if code is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(code, evidence=[form_ev, inst_ev])


@field_rule(
    target="va.source_documents.2025_form_760py.page_2.field_53",
    type="text",
    mode="user_entry",
)
def identity_theft_pin(context):
    form_ev = embedded("ID Theft PIN")
    inst_ev = instruction(
        "va.source_documents.2025_form_760py_instructions.section_0046",
        "While most taxpayers do not receive a Virginia\nPIN, if you are issued a Virginia PIN include all alphabetical\nand numerical characters on your return.",
    )
    pin = fact(
        context,
        "identity_theft_pin",
        type="text",
        label="ID Theft PIN",
        description="7-character Virginia Identity Theft PIN assigned by the Virginia Department of Taxation for calendar year 2026, if issued.",
    )
    if pin is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(pin, evidence=[form_ev, inst_ev])
