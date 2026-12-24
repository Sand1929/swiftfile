@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name_entry(context):
    val = fact(context, "taxpayer_name", type="text", label="Taxpayer name")
    return value(val, evidence=[embedded("Taxpayer name")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_2", type="text", mode="user_entry")
def taxpayer_fein_entry(context):
    val = fact(context, "taxpayer_fein", type="text", label="Federal Identification")
    return value(val, evidence=[embedded("Federal Identification")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_3", type="text", mode="user_entry")
def taxpayer_ssn_entry(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security number")
    return value(val, evidence=[embedded("Social Security number")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_4", type="text", mode="user_entry")
def taxpayer_street_address_entry(context):
    val = fact(context, "taxpayer_street_address", type="text", label="Mailing address")
    return value(val, evidence=[embedded("Mailing address")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_5", type="text", mode="user_entry")
def taxpayer_city_entry(context):
    val = fact(context, "taxpayer_city", type="text", label="City/Town")
    return value(val, evidence=[embedded("City/Town")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_6", type="text", mode="user_entry")
def taxpayer_state_entry(context):
    val = fact(context, "taxpayer_state", type="text", label="State")
    return value(val, evidence=[embedded("State")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_7", type="text", mode="user_entry")
def taxpayer_zip_code_entry(context):
    val = fact(context, "taxpayer_zip_code", type="text", label="Zip")
    return value(val, evidence=[embedded("Zip")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_8", type="text", mode="user_entry")
def taxpayer_phone_number_entry(context):
    val = fact(context, "taxpayer_phone_number", type="text", label="Phone number")
    return value(val, evidence=[embedded("Phone number")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_9", type="text", mode="user_entry")
def controlling_business_name_entry(context):
    val = fact(context, "controlling_business_name", type="text", label="Name of controlling business identified on credit certificate")
    return value(val, evidence=[embedded("Name of controlling business identified on credit certificate")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_10", type="text", mode="user_entry")
def controlling_business_tin_entry(context):
    val = fact(context, "controlling_business_tin", type="text", label="Federal Identification or Social Security number")
    return value(val, evidence=[embedded("Federal Identification or Social Security number")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_11", type="choice", mode="choice")
def project_type_cep_option(context):
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected == "cep":
        return value("cep", evidence=[embedded("Project type")])
    return no_value(evidence=[embedded("Project type")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_12", type="choice", mode="choice")
def project_type_ceep_option(context):
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected == "ceep":
        return value("ceep", evidence=[embedded("Project type")])
    return no_value(evidence=[embedded("Project type")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_13", type="choice", mode="choice")
def project_type_cmrp_option(context):
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected == "cmrp":
        return value("cmrp", evidence=[embedded("Project type")])
    return no_value(evidence=[embedded("Project type")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_14", type="choice", mode="choice")
def project_type_cjcp_option(context):
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected == "cjcp":
        return value("cjcp", evidence=[embedded("Project type")])
    return no_value(evidence=[embedded("Project type")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_15", type="choice", mode="choice")
def project_type_projects_certified_after_january_1_2017_option(context):
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected == "projects_certified_after_january_1_2017":
        return value("projects_certified_after_january_1_2017", evidence=[embedded("Project type")])
    return no_value(evidence=[embedded("Project type")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_16", type="text", mode="user_entry")
def certificate_number_entry(context):
    val = fact(context, "certificate_number", type="text", label="Certificate number")
    return value(val, evidence=[embedded("Certificate number")])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_17", type="money", mode="user_entry")
def cost_basis_qualified_property_entry(context):
    part_1_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "For projects certified prior to January 1, 2017, complete lines 1 through 5.",
    )
    cep_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "3 Tentative credit for CEP, CEEP and CMRP. Multiply line 1 by line 2",
    )
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected not in ("cep", "ceep", "cmrp"):
        return no_value(evidence=[part_1_rule, cep_rule])
    val = fact(
        context,
        "cost_basis_qualified_property",
        type="money",
        label="Cost basis of qualified property",
    )
    return value(val, evidence=[embedded("1 Cost basis of qualified property"), part_1_rule])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_18", type="rate", mode="user_entry")
def eacc_authorized_credit_rate_entry(context):
    part_1_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "For projects certified prior to January 1, 2017, complete lines 1 through 5.",
    )
    cep_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "3 Tentative credit for CEP, CEEP and CMRP. Multiply line 1 by line 2",
    )
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected not in ("cep", "ceep", "cmrp"):
        return no_value(evidence=[part_1_rule, cep_rule])
    val = fact(
        context,
        "eacc_authorized_credit_rate",
        type="rate",
        label="Credit rate authorized by the EACC",
    )
    return value(val, evidence=[embedded("2 Credit rate authorized by the EACC"), part_1_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_19",
    type="money",
    mode="calculated",
    provides="tentative_credit_cep_ceep_cmrp",
)
def tentative_credit_cep_ceep_cmrp(context):
    part_1_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "For projects certified prior to January 1, 2017, complete lines 1 through 5.",
    )
    calc_rule = embedded("3 Tentative credit for CEP, CEEP and CMRP. Multiply line 1 by line 2")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected not in ("cep", "ceep", "cmrp"):
        return no_value(evidence=[part_1_rule, calc_rule])
    line_1 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_17", type="money")
    line_2 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_18", type="rate")
    if line_1 is None or line_2 is None:
        return no_value(evidence=[calc_rule])
    return value(round_cents(line_1 * line_2), evidence=[calc_rule, part_1_rule])

@field_rule(target="ma.source_documents.2025_schedule_edip.page_1.field_20", type="money", mode="user_entry")
def authorized_credit_limit_eacc_award_cep_ceep_cmrp_entry(context):
    part_1_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "For projects certified prior to January 1, 2017, complete lines 1 through 5.",
    )
    line_4_text = embedded("4 Limit on authorized credit in EACC award for CEP, CEEP and CMRP.")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected not in ("cep", "ceep", "cmrp"):
        return no_value(evidence=[part_1_rule, line_4_text])
    val = fact(
        context,
        "authorized_credit_limit_eacc_award_cep_ceep_cmrp",
        type="money",
        label="Limit on authorized credit in EACC award for CEP, CEEP and CMRP",
    )
    return value(val, evidence=[line_4_text, part_1_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_21",
    type="money",
    mode="calculated",
    provides="credit_allowable_cep_ceep_cmrp",
)
def credit_allowable_cep_ceep_cmrp(context):
    part_1_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "For projects certified prior to January 1, 2017, complete lines 1 through 5.",
    )
    calc_rule = embedded("5 Credit allowable as authorized by the EACC. Enter the smaller of line 3 or line 4")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected not in ("cep", "ceep", "cmrp"):
        return no_value(evidence=[part_1_rule, calc_rule])
    line_3 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_19", type="money")
    line_4 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_20", type="money")
    if line_3 is None or line_4 is None:
        return no_value(evidence=[calc_rule])
    return value(min(line_3, line_4), evidence=[calc_rule, part_1_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_22",
    type="whole_number",
    mode="user_entry",
)
def number_of_new_jobs_created_entry(context):
    cjcp_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0003",
        "Credit for certified job creation projects",
    )
    line_6_text = embedded("6 Number of new jobs created")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected != "cjcp":
        return no_value(evidence=[cjcp_rule, line_6_text])
    val = fact(
        context,
        "number_of_new_jobs_created",
        type="whole_number",
        label="Number of new jobs created",
    )
    return value(val, evidence=[line_6_text, cjcp_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_23",
    type="money",
    mode="user_entry",
)
def eacc_authorized_credit_rate_new_jobs_entry(context):
    cjcp_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0003",
        "Credit for certified job creation projects",
    )
    line_7_text = embedded("7 Credit rate for new jobs authorized by the EACC")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected != "cjcp":
        return no_value(evidence=[cjcp_rule, line_7_text])
    val = fact(
        context,
        "eacc_authorized_credit_rate_new_jobs",
        type="money",
        label="Credit rate for new jobs authorized by the EACC",
    )
    return value(val, evidence=[line_7_text, cjcp_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_24",
    type="money",
    mode="calculated",
    provides="tentative_credit_certified_job_creation_projects",
)
def tentative_credit_certified_job_creation_projects(context):
    cjcp_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0003",
        "Credit for certified job creation projects",
    )
    calc_rule = embedded("8 Tentative credit for certified job creation projects. Multiply line 6 by line 7")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected != "cjcp":
        return no_value(evidence=[cjcp_rule, calc_rule])
    line_6 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_22", type="whole_number")
    line_7 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_23", type="money")
    if line_6 is None or line_7 is None:
        return no_value(evidence=[calc_rule])
    return value(line_6 * line_7, evidence=[calc_rule, cjcp_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_25",
    type="money",
    mode="user_entry",
)
def limit_authorized_credit_eacc_award_job_creation_entry(context):
    cjcp_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0003",
        "Credit for certified job creation projects",
    )
    line_9_text = embedded("9 Limit on authorized credit in EACC award. Not more than $1,000,000")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected != "cjcp":
        return no_value(evidence=[cjcp_rule, line_9_text])
    val = fact(
        context,
        "limit_authorized_credit_eacc_award_job_creation",
        type="money",
        label="Limit on authorized credit in EACC award",
    )
    if val is None:
        return no_value(evidence=[line_9_text, cjcp_rule])
    return value(min(val, dollars(1000000)), evidence=[line_9_text, cjcp_rule])

@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_26",
    type="money",
    mode="calculated",
    provides="credit_allowable_certified_job_creation_projects",
)
def credit_allowable_certified_job_creation_projects(context):
    cjcp_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0003",
        "Credit for certified job creation projects",
    )
    calc_rule = embedded(
        "10 Credit allowable for the certified jobs creation project. Enter the smaller of line 8 or line 9"
    )
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected != "cjcp":
        return no_value(evidence=[cjcp_rule, calc_rule])
    line_8 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_24", type="money")
    line_9 = field(context, "ma.source_documents.2025_schedule_edip.page_1.field_25", type="money")
    if line_8 is None or line_9 is None:
        return no_value(evidence=[calc_rule])
    return value(min(line_8, line_9), evidence=[calc_rule, cjcp_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_27",
    type="money",
    mode="calculated",
    provides="total_credit_available",
)
def total_credit_available(context):
    post_2017_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0002",
        "For projects certified after January 1, 2017, skip to line 11 and enter the amount\nauthorized by the EACC for the current year.",
    )
    calc_rule = embedded("11 Total credit available. Combine lines 5 and 10")
    selected = choice(
        context,
        "project_type",
        label="Project type",
        options={
            "ceep": "CEEP",
            "cep": "CEP",
            "cjcp": "CJCP",
            "cmrp": "CMRP",
            "projects_certified_after_january_1_2017": "Projects certified after January 1, 2017",
        },
    )
    if selected == "projects_certified_after_january_1_2017":
        authorized = fact(
            context,
            "eacc_authorized_current_year_credit_post_2017",
            type="money",
            label="Amount authorized by the EACC for the current year",
            description="Amount authorized by the EACC on the credit certificate for a project certified after January 1, 2017.",
        )
        if authorized is None:
            return no_value(evidence=[post_2017_rule])
        return value(authorized, evidence=[post_2017_rule, calc_rule])
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_edip.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_edip.page_1.field_26",
        type="money",
        blank="zero",
    )
    return value(line_5 + line_10, evidence=[calc_rule])


@field_rule(
    target="ma.source_documents.2025_schedule_edip.page_1.field_28",
    type="money",
    mode="user_entry",
)
def refundable_credit_entry(context):
    line_12_text = embedded(
        "12 Refundable credit. Not more than line 11. Enter this amount on Schedule CMS, together with the"
    )
    line_12_rule = instruction(
        "ma.source_documents.2025_schedule_edip.section_0004",
        "12 Refundable credit. Not more than line 11. Enter this amount on Schedule CMS, together with the\ncertificate number issued by the EACC",
    )
    val = fact(
        context,
        "refundable_credit",
        type="money",
        label="Refundable credit",
    )
    if val is None:
        return no_value(evidence=[line_12_text, line_12_rule])
    line_11 = field(
        context,
        "ma.source_documents.2025_schedule_edip.page_1.field_27",
        type="money",
        blank="zero",
    )
    return value(min(val, line_11), evidence=[line_12_text, line_12_rule])


@row_rule(collection="ma.schedulecms.section_1_rows")
def schedule_edip_cms_section_1_rows(context):
    ev = embedded(
        "12 Refundable credit. Not more than line 11. Enter this amount on Schedule CMS, together with the"
    )
    total_avail = field(
        context, "ma.source_documents.2025_schedule_edip.page_1.field_27", type="money", blank="zero"
    )
    refundable = field(
        context, "ma.source_documents.2025_schedule_edip.page_1.field_28", type="money", blank="zero"
    )
    nonref_avail = max(dollars(0), total_avail - refundable)
    if nonref_avail <= dollars(0):
        return
    cert_num = fact(
        context,
        "edip_certificate_number",
        type="text",
        label="EDIP certificate number",
        description="Certificate number assigned by the EACC for this EDIP credit.",
    )
    issued_after = fact(
        context,
        "edip_certificate_issued_on_or_after_nov_20_2024",
        type="boolean",
        label="Was this EDIP certificate issued on or after November 20, 2024?",
    )
    code = text("EDIPCR") if issued_after is True else text("EDICRD")
    taken_in = fact(
        context,
        "edip_nonrefundable_credit_taken",
        type="money",
        label="EDIP nonrefundable credit taken this year",
        description="Portion of your nonrefundable EDIP credit taken against 2025 tax (leave blank to take the full nonrefundable credit available).",
    )
    taken = min(nonref_avail, max(dollars(0), taken_in)) if taken_in is not None else nonref_avail
    emit_row(
        context,
        "ma.schedulecms.section_1_rows",
        values={
            "credit_type": code,
            "is_non_expiring": boolean(False),
            "period_end_date": None,
            "certificate_number": cert_num,
            "available": nonref_avail,
            "taken": taken,
            "shared": dollars(0),
        },
        evidence=[ev],
    )


@row_rule(collection="ma.schedulecms.section_2_rows")
def schedule_edip_cms_section_2_rows(context):
    ev = embedded(
        "12 Refundable credit. Not more than line 11. Enter this amount on Schedule CMS, together with the"
    )
    refundable = field(
        context, "ma.source_documents.2025_schedule_edip.page_1.field_28", type="money", blank="zero"
    )
    if refundable <= dollars(0):
        return
    cert_num = fact(
        context,
        "edip_certificate_number",
        type="text",
        label="EDIP certificate number",
        description="Certificate number assigned by the EACC for this EDIP credit.",
    )
    issued_after = fact(
        context,
        "edip_certificate_issued_on_or_after_nov_20_2024",
        type="boolean",
        label="Was this EDIP certificate issued on or after November 20, 2024?",
    )
    code = text("EDIPCR") if issued_after is True else text("EDICRD")
    emit_row(
        context,
        "ma.schedulecms.section_2_rows",
        values={
            "credit_type": code,
            "certificate_number": cert_num,
            "available": refundable,
            "reduction": refundable,
            "refundable_taken": refundable,
        },
        evidence=[ev],
    )
