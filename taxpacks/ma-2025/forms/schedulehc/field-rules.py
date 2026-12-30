@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name_schedule_hc_page_1(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(first_name, evidence=[embedded("TAXPAYER’S FIRST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial_schedule_hc_page_1(context):
    mi = fact(context, "taxpayer_middle_initial.occurrence_1", type="text", label="Taxpayer's middle initial")
    return value(mi, evidence=[embedded("MI")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name_schedule_hc_page_1(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(last_name, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_4", type="text", mode="user_entry")
def taxpayer_ssn_schedule_hc_page_1(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(ssn, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_5", type="date", mode="user_entry")
def taxpayer_date_of_birth_schedule_hc(context):
    dob = fact(context, "taxpayer_date_of_birth", type="date", label="Taxpayer's date of birth")
    return value(dob, evidence=[embedded("1 a. Date of birth")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_6", type="date", mode="user_entry")
def spouse_date_of_birth_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's date of birth")
    return value(dob, evidence=[embedded("b. Spouse’s date of birth")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number", mode="user_entry")
def family_size_schedule_hc(context):
    size = fact(context, "family_size", type="whole_number", label="Family size")
    return value(size, evidence=[embedded("c. Family size. See instructions")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean", mode="user_entry")
def federal_adjusted_gross_income_is_loss_schedule_hc(context):
    is_loss = fact(
        context,
        "return.federal_agi_is_loss",
        type="boolean",
        label="Federal adjusted gross income is a loss",
    )
    return value(is_loss, evidence=[embedded("fill in box if line 2 is a loss")])

@field_rule(target="ma.source_documents.2025_schedule_hc.page_1.field_9", type="money", mode="user_entry")
def federal_adjusted_gross_income_schedule_hc(context):
    agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income",
    )
    return value(
        agi,
        evidence=[
            embedded("2 Federal adjusted gross income (required information; from U.S. Form 1040, line 11a). If married filing")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_10",
    type="choice",
    mode="choice",
)
def taxpayer_mcc_enrolled_full_year(context):
    selected = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if selected == "full_year":
        return value("full_year", evidence=[embedded("Full-year MCC")])
    return no_value(evidence=[embedded("Full-year MCC")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_11",
    type="choice",
    mode="choice",
)
def taxpayer_mcc_enrolled_part_year(context):
    selected = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if selected == "part_year":
        return value("part_year", evidence=[embedded("Part-year MCC")])
    return no_value(evidence=[embedded("Part-year MCC")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_12",
    type="choice",
    mode="choice",
)
def taxpayer_mcc_enrolled_none(context):
    selected = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if selected == "none":
        return value("none", evidence=[embedded("No MCC/None")])
    return no_value(evidence=[embedded("No MCC/None")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_13",
    type="choice",
    mode="choice",
)
def spouse_mcc_enrolled_full_year(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_mcc_enrolled_period",
        label="Time period spouse was enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if selected == "full_year":
        return value("full_year", evidence=[embedded("Full-year MCC")])
    return no_value(evidence=[embedded("Full-year MCC")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_14",
    type="choice",
    mode="choice",
)
def spouse_mcc_enrolled_part_year(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_mcc_enrolled_period",
        label="Time period spouse was enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if selected == "part_year":
        return value("part_year", evidence=[embedded("Part-year MCC")])
    return no_value(evidence=[embedded("Part-year MCC")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_15",
    type="choice",
    mode="choice",
)
def spouse_mcc_enrolled_none(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_mcc_enrolled_period",
        label="Time period spouse was enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if selected == "none":
        return value("none", evidence=[embedded("No MCC/None")])
    return no_value(evidence=[embedded("No MCC/None")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def taxpayer_enrolled_mcc_private_insurance_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_enrolled_mcc_private_insurance",
        type="boolean",
        label="Taxpayer enrolled in private health insurance",
    )
    return value(
        val,
        evidence=[
            embedded("a. Private insurance, including ConnectorCare. Complete lines 4f and/or 4g below")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_17",
    type="boolean",
    mode="user_entry",
)
def spouse_enrolled_mcc_private_insurance_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_enrolled_mcc_private_insurance",
        type="boolean",
        label="Spouse enrolled in private health insurance",
    )
    return value(
        val,
        evidence=[
            embedded("a. Private insurance, including ConnectorCare. Complete lines 4f and/or 4g below")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_18",
    type="boolean",
    mode="user_entry",
)
def taxpayer_enrolled_mcc_masshealth_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_enrolled_mcc_masshealth",
        type="boolean",
        label="Taxpayer enrolled in MassHealth",
    )
    return value(
        val,
        evidence=[
            embedded("b. MassHealth. Fill in oval(s) and go to line 5")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_19",
    type="boolean",
    mode="user_entry",
)
def spouse_enrolled_mcc_masshealth_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_enrolled_mcc_masshealth",
        type="boolean",
        label="Spouse enrolled in MassHealth",
    )
    return value(
        val,
        evidence=[
            embedded("b. MassHealth. Fill in oval(s) and go to line 5")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_20",
    type="boolean",
    mode="user_entry",
)
def taxpayer_enrolled_mcc_medicare_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_enrolled_mcc_medicare",
        type="boolean",
        label="Taxpayer enrolled in Medicare",
    )
    return value(
        val,
        evidence=[
            embedded("c. Medicare (including a replacement or supplemental plan). Fill in oval(s) and go to line 5")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_21",
    type="boolean",
    mode="user_entry",
)
def spouse_enrolled_mcc_medicare_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_enrolled_mcc_medicare",
        type="boolean",
        label="Spouse enrolled in Medicare",
    )
    return value(
        val,
        evidence=[
            embedded("c. Medicare (including a replacement or supplemental plan). Fill in oval(s) and go to line 5")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def taxpayer_enrolled_mcc_military_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_enrolled_mcc_military",
        type="boolean",
        label="Taxpayer enrolled in U.S. military health coverage",
    )
    return value(
        val,
        evidence=[
            embedded("d. U.S. military (including Veteran’s Administration and Tri-Care). Fill in oval(s) and go to line 5")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_23",
    type="boolean",
    mode="user_entry",
)
def spouse_enrolled_mcc_military_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_enrolled_mcc_military",
        type="boolean",
        label="Spouse enrolled in U.S. military health coverage",
    )
    return value(
        val,
        evidence=[
            embedded("d. U.S. military (including Veteran’s Administration and Tri-Care). Fill in oval(s) and go to line 5")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def taxpayer_enrolled_mcc_other_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_enrolled_mcc_other",
        type="boolean",
        label="Taxpayer enrolled in other government health coverage",
    )
    return value(
        val,
        evidence=[
            embedded("e. Other program. Enter program name(s) only in lines 4f and/or 4g below (see instructions)")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_25",
    type="boolean",
    mode="user_entry",
)
def spouse_enrolled_mcc_other_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_enrolled_mcc_other",
        type="boolean",
        label="Spouse enrolled in other government health coverage",
    )
    return value(
        val,
        evidence=[
            embedded("e. Other program. Enter program name(s) only in lines 4f and/or 4g below (see instructions)")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_26",
    type="text",
    mode="user_entry",
)
def taxpayer_health_insurance_company_name_1_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_health_insurance_company_name_1",
        type="text",
        label="Taxpayer health insurance company 1 name",
    )
    return value(
        val,
        evidence=[
            embedded("1. NAME OF PRIVATE INSURANCE COMPANY, ADMINISTRATOR OR OTHER GOVERNMENT PROGRAM (from box 1 of Form MA 1099-HC)")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_27",
    type="text",
    mode="user_entry",
)
def taxpayer_health_insurance_subscriber_number_1_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_health_insurance_subscriber_number_1",
        type="text",
        label="Taxpayer health insurance 1 subscriber number",
    )
    return value(
        val,
        evidence=[
            embedded("SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card.")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_28",
    type="text",
    mode="user_entry",
)
def taxpayer_health_insurance_company_name_2_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_health_insurance_company_name_2",
        type="text",
        label="Taxpayer health insurance company 2 name",
    )
    return value(
        val,
        evidence=[
            embedded("2. NAME OF SECOND PRIVATE INSURANCE COMPANY, ADMINISTRATOR OR OTHER GOVERNMENT PROGRAM IF NECESSARY (from box 1 of Form MA 1099-HC)")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_29",
    type="text",
    mode="user_entry",
)
def taxpayer_health_insurance_subscriber_number_2_schedule_hc(context):
    val = fact(
        context,
        "taxpayer_health_insurance_subscriber_number_2",
        type="text",
        label="Taxpayer health insurance 2 subscriber number",
    )
    return value(
        val,
        evidence=[
            embedded("SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card.")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_30",
    type="text",
    mode="user_entry",
)
def spouse_health_insurance_company_name_1_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_health_insurance_company_name_1",
        type="text",
        label="Spouse health insurance company 1 name",
    )
    return value(
        val,
        evidence=[
            embedded(
                "1. NAME OF PRIVATE INSURANCE COMPANY, ADMINISTRATOR OR OTHER GOVERNMENT PROGRAM FOR SPOUSE (from box 1 of Form MA 1099-HC)"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_31",
    type="text",
    mode="user_entry",
)
def spouse_health_insurance_subscriber_number_1_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_health_insurance_subscriber_number_1",
        type="text",
        label="Spouse health insurance 1 subscriber number",
    )
    return value(
        val,
        evidence=[
            embedded(
                "SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_32",
    type="text",
    mode="user_entry",
)
def spouse_health_insurance_company_name_2_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_health_insurance_company_name_2",
        type="text",
        label="Spouse health insurance company 2 name",
    )
    return value(
        val,
        evidence=[
            embedded(
                "2. NAME OF SECOND PRIVATE INSURANCE COMPANY, ADMINISTRATOR OR OTHER GOVERNMENT PROGRAM IF NECESSARY FOR SPOUSE (from box 1 of Form MA 1099-HC)"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_1.field_33",
    type="text",
    mode="user_entry",
)
def spouse_health_insurance_subscriber_number_2_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    val = fact(
        context,
        "spouse_health_insurance_subscriber_number_2",
        type="text",
        label="Spouse health insurance 2 subscriber number",
    )
    return value(
        val,
        evidence=[
            embedded(
                "SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_1",
    type="text",
    mode="copied",
)
def taxpayer_first_name_schedule_hc_page_3(context):
    first_name = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_1",
        type="text",
    )
    source = embedded("TAXPAYER’S FIRST NAME")
    if first_name is None:
        return no_value(evidence=[source])
    return value(first_name, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_2",
    type="text",
    mode="copied",
)
def taxpayer_middle_initial_schedule_hc_page_3(context):
    mi = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_2",
        type="text",
    )
    source = embedded("MI")
    if mi is None:
        return no_value(evidence=[source])
    return value(mi, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_3",
    type="text",
    mode="copied",
)
def taxpayer_last_name_schedule_hc_page_3(context):
    last_name = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_3",
        type="text",
    )
    source = embedded("LAST NAME")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_4",
    type="text",
    mode="copied",
)
def taxpayer_ssn_schedule_hc_page_3(context):
    ssn = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_4",
        type="text",
    )
    source = embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_5",
    type="boolean",
    mode="user_entry",
)
def taxpayer_authorize_dor_share_health_connector_schedule_hc(context):
    authorized = fact(
        context,
        "taxpayer_authorize_dor_share_health_connector",
        type="boolean",
        label="Taxpayer authorizes DOR to share return with the Massachusetts Health Connector",
        description="Authorize DOR to share this tax return including attached schedules with the Massachusetts Health Connector for assessing eligibility for insurance affordability programs.",
    )
    return value(
        authorized,
        evidence=[
            embedded(
                "You: I authorize DOR to share this tax return including attached schedules with the Massachusetts Health Connector for the purpose of assessing my\neligibility for insurance affordability programs and contacting me with information about the same."
            ),
            instruction(
                "ma.source_documents.2025_schedule_hc_instructions.section_0010",
                "By\nchecking this box, you authorize DOR to share\nbasic information from your tax return and at-\ntached schedules with the Health Connector about\nyour household, such as names, ages, contact in-\nformation, and adjusted gross income, as well\nas the information in the Schedule HC about any\nhealth coverage you may have had last year.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_6",
    type="boolean",
    mode="user_entry",
)
def spouse_authorize_dor_share_health_connector_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    authorized = fact(
        context,
        "spouse_authorize_dor_share_health_connector",
        type="boolean",
        label="Spouse authorizes DOR to share return with the Massachusetts Health Connector",
        description="Authorize DOR to share this tax return including attached schedules with the Massachusetts Health Connector for assessing spouse's eligibility for insurance affordability programs.",
    )
    return value(
        authorized,
        evidence=[
            embedded(
                "Spouse: I authorize DOR to share this tax return including attached schedules with the Massachusetts Health Connector for the purpose of assessing my\neligibility for insurance affordability programs and contacting me with information about the same."
            ),
            instruction(
                "ma.source_documents.2025_schedule_hc_instructions.section_0010",
                "If you\nare married filing jointly, both spouses must check\nthe box for the Health Connector to receive all of\nyour information.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_7",
    type="boolean",
    mode="calculated",
    provides="income_at_or_below_150_pct_fpl_yes",
)
def income_at_or_below_150_pct_fpl_yes_schedule_hc(context):
    form_line_6 = embedded(
        "6 Was your income in 2025 at or below 150% of the federal poverty level? (See worksheet) 6 Yes No"
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    worksheet_steps = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0019",
        "1. Enter your federal adjusted gross income from Schedule HC, line 2 1\n\n2. Enter the income amount that corresponds to your family size (as\nentered on Schedule HC, line 1c) from the 150% FPL column from\nTable 1",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0019",
        "If line 1 is less than or equal to line 2, your income in 2025 was at or below 150% of the Federal\nPoverty Level and the penalty does not apply to you in 2025 Fill in the Yes oval in line 6 of Schedule\nHC, skip the remainder of Schedule HC and continue completing your tax return",
    )
    table_1_rows = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0020",
        "1\n$22,590\n\n2\n$30,660\n\n3\n$38,730\n\n4\n$46,800\n\n5\n$54,870\n\n6\n$62,940\n\n7\n$71,010\n\n8\n$79,080\n\nadditional\n+$ 8,070",
    )

    taxpayer_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    spouse_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    taxpayer_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    taxpayer_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    taxpayer_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    spouse_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    spouse_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    spouse_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    taxpayer_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    spouse_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    taxpayer_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    spouse_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    taxpayer_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    spouse_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")

    taxpayer_skips = (
        (taxpayer_dob is not None and taxpayer_dob >= date("2007-10-01"))
        or taxpayer_full_year == "full_year"
        or (taxpayer_part_year != "part_year" and taxpayer_none != "none")
        or taxpayer_medicare is True
        or taxpayer_military is True
        or taxpayer_other is True
    )
    spouse_skips = (
        (spouse_dob is not None and spouse_dob >= date("2007-10-01"))
        or spouse_full_year == "full_year"
        or (spouse_part_year != "part_year" and spouse_none != "none")
        or spouse_medicare is True
        or spouse_military is True
        or spouse_other is True
    )
    if taxpayer_skips and spouse_skips:
        return no_value(evidence=[form_line_6, under_18_rule, line_3_rule])

    family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")

    if family_size is None or family_size <= 0:
        return no_value(evidence=[form_line_6, worksheet_steps])

    if agi_is_loss is True:
        if agi is None:
            effective_agi = dollars(0)
        else:
            effective_agi = dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_6, worksheet_steps])
        effective_agi = agi

    if family_size <= 8:
        if family_size == 1:
            size_key = "1"
        elif family_size == 2:
            size_key = "2"
        elif family_size == 3:
            size_key = "3"
        elif family_size == 4:
            size_key = "4"
        elif family_size == 5:
            size_key = "5"
        elif family_size == 6:
            size_key = "6"
        elif family_size == 7:
            size_key = "7"
        else:
            size_key = "8"
        threshold = lookup(
            context,
            "ma.schedulehc.table_1",
            keys=[size_key],
            type="money",
            column="fpl_150_amount",
        )
    else:
        base_threshold = lookup(
            context,
            "ma.schedulehc.table_1",
            keys=["8"],
            type="money",
            column="fpl_150_amount",
        )
        additional_amount = lookup(
            context,
            "ma.schedulehc.table_1",
            keys=["additional"],
            type="money",
            column="fpl_150_amount",
        )
        if base_threshold is None or additional_amount is None:
            return no_value(evidence=[form_line_6, worksheet_steps, table_1_rows])
        threshold = base_threshold + additional_amount * (family_size - 8)

    if threshold is None:
        return no_value(evidence=[form_line_6, worksheet_steps, table_1_rows])

    if effective_agi <= threshold:
        return value(
            boolean(True),
            evidence=[form_line_6, worksheet_steps, worksheet_yes, table_1_rows],
        )
    return no_value(evidence=[form_line_6, worksheet_steps, worksheet_yes, table_1_rows])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_8",
    type="boolean",
    mode="calculated",
    provides="income_at_or_below_150_pct_fpl_no",
)
def income_at_or_below_150_pct_fpl_no_schedule_hc(context):
    form_line_6 = embedded(
        "6 Was your income in 2025 at or below 150% of the federal poverty level? (See worksheet) 6 Yes No"
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    worksheet_steps = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0019",
        "1. Enter your federal adjusted gross income from Schedule HC, line 2 1\n\n2. Enter the income amount that corresponds to your family size (as\nentered on Schedule HC, line 1c) from the 150% FPL column from\nTable 1",
    )
    worksheet_no = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0019",
        "If line 1 is greater than line 2, your income in 2025 was above 150% of the Federal Poverty Level Fill\nin the No oval in line 6 of Schedule HC and go to line 7 of Schedule HC",
    )
    table_1_rows = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0020",
        "1\n$22,590\n\n2\n$30,660\n\n3\n$38,730\n\n4\n$46,800\n\n5\n$54,870\n\n6\n$62,940\n\n7\n$71,010\n\n8\n$79,080\n\nadditional\n+$ 8,070",
    )

    taxpayer_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    spouse_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    taxpayer_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    taxpayer_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    taxpayer_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    spouse_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    spouse_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    spouse_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    taxpayer_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    spouse_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    taxpayer_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    spouse_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    taxpayer_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    spouse_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")

    taxpayer_skips = (
        (taxpayer_dob is not None and taxpayer_dob >= date("2007-10-01"))
        or taxpayer_full_year == "full_year"
        or (taxpayer_part_year != "part_year" and taxpayer_none != "none")
        or taxpayer_medicare is True
        or taxpayer_military is True
        or taxpayer_other is True
    )
    spouse_skips = (
        (spouse_dob is not None and spouse_dob >= date("2007-10-01"))
        or spouse_full_year == "full_year"
        or (spouse_part_year != "part_year" and spouse_none != "none")
        or spouse_medicare is True
        or spouse_military is True
        or spouse_other is True
    )
    if taxpayer_skips and spouse_skips:
        return no_value(evidence=[form_line_6, under_18_rule, line_3_rule])

    family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")

    if family_size is None or family_size <= 0:
        return no_value(evidence=[form_line_6, worksheet_steps])

    if agi_is_loss is True:
        if agi is None:
            effective_agi = dollars(0)
        else:
            effective_agi = dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_6, worksheet_steps])
        effective_agi = agi

    if family_size <= 8:
        if family_size == 1:
            size_key = "1"
        elif family_size == 2:
            size_key = "2"
        elif family_size == 3:
            size_key = "3"
        elif family_size == 4:
            size_key = "4"
        elif family_size == 5:
            size_key = "5"
        elif family_size == 6:
            size_key = "6"
        elif family_size == 7:
            size_key = "7"
        else:
            size_key = "8"
        threshold = lookup(
            context,
            "ma.schedulehc.table_1",
            keys=[size_key],
            type="money",
            column="fpl_150_amount",
        )
    else:
        base_threshold = lookup(
            context,
            "ma.schedulehc.table_1",
            keys=["8"],
            type="money",
            column="fpl_150_amount",
        )
        additional_amount = lookup(
            context,
            "ma.schedulehc.table_1",
            keys=["additional"],
            type="money",
            column="fpl_150_amount",
        )
        if base_threshold is None or additional_amount is None:
            return no_value(evidence=[form_line_6, worksheet_steps, table_1_rows])
        threshold = base_threshold + additional_amount * (family_size - 8)

    if threshold is None:
        return no_value(evidence=[form_line_6, worksheet_steps, table_1_rows])

    if effective_agi > threshold:
        return value(
            boolean(True),
            evidence=[form_line_6, worksheet_steps, worksheet_no, table_1_rows],
        )
    return no_value(evidence=[form_line_6, worksheet_steps, worksheet_no, table_1_rows])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_9",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_january_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_january",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in January",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("JAN"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_10",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_february_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_february",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in February",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("FEB"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_11",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_march_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_march",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in March",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("MARCH"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_12",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_april_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_april",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in April",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("APRIL"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_13",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_may_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_may",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in May",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("MAY"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_14",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_june_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_june",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in June",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("JUNE"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_15",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_july_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_july",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in July",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("JULY"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_16",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_august_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_august",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in August",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("AUG"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_17",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_september_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_september",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in September",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("SEPT"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_18",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_october_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_october",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in October",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("OCT"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_19",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_november_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_november",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in November",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("NOV"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_20",
    type="boolean",
    mode="user_entry",
)
def taxpayer_mcc_covered_december_schedule_hc(context):
    covered = fact(
        context,
        "taxpayer_mcc_covered_december",
        type="boolean",
        label="Taxpayer covered by health insurance meeting MCC in December",
    )
    return value(
        covered,
        evidence=[
            embedded("You:"),
            embedded("DEC"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_21",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_january_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_january",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in January",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("JAN"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_22",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_february_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_february",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in February",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("FEB"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_23",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_march_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_march",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in March",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("MARCH"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_24",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_april_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_april",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in April",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("APRIL"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_25",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_may_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_may",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in May",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("MAY"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_26",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_june_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_june",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in June",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("JUNE"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_27",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_july_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_july",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in July",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("JULY"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_28",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_august_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_august",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in August",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("AUG"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_29",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_september_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_september",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in September",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("SEPT"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_30",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_october_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_october",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in October",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("OCT"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_31",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_november_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_november",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in November",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("NOV"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_32",
    type="boolean",
    mode="user_entry",
)
def spouse_mcc_covered_december_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    covered = fact(
        context,
        "spouse_mcc_covered_december",
        type="boolean",
        label="Spouse covered by health insurance meeting MCC in December",
    )
    return value(
        covered,
        evidence=[
            embedded("Spouse:"),
            embedded("DEC"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_33",
    type="choice",
    mode="choice",
)
def taxpayer_claiming_religious_exemption_yes(context):
    period = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if period == "full_year":
        return no_value()
    selected = choice(
        context,
        "taxpayer_claiming_religious_exemption",
        label="Are you claiming an exemption based on sincerely held religious beliefs?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_34",
    type="choice",
    mode="choice",
)
def taxpayer_claiming_religious_exemption_no(context):
    period = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if period == "full_year":
        return no_value()
    selected = choice(
        context,
        "taxpayer_claiming_religious_exemption",
        label="Are you claiming an exemption based on sincerely held religious beliefs?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_35",
    type="choice",
    mode="choice",
)
def spouse_claiming_religious_exemption_yes(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_claiming_religious_exemption",
        label="Is spouse claiming an exemption based on sincerely held religious beliefs?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_36",
    type="choice",
    mode="choice",
)
def spouse_claiming_religious_exemption_no(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_claiming_religious_exemption",
        label="Is spouse claiming an exemption based on sincerely held religious beliefs?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_37",
    type="choice",
    mode="choice",
)
def taxpayer_received_medical_health_care_yes(context):
    period = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if period == "full_year":
        return no_value()
    selected = choice(
        context,
        "taxpayer_received_medical_health_care",
        label="Did you receive medical health care during the 2025 tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_38",
    type="choice",
    mode="choice",
)
def taxpayer_received_medical_health_care_no(context):
    period = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if period == "full_year":
        return no_value()
    selected = choice(
        context,
        "taxpayer_received_medical_health_care",
        label="Did you receive medical health care during the 2025 tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_39",
    type="choice",
    mode="choice",
)
def spouse_received_medical_health_care_yes(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_received_medical_health_care",
        label="Did spouse receive medical health care during the 2025 tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_40",
    type="choice",
    mode="choice",
)
def spouse_received_medical_health_care_no(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_received_medical_health_care",
        label="Did spouse receive medical health care during the 2025 tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_41",
    type="choice",
    mode="choice",
)
def taxpayer_obtained_certificate_of_exemption_yes(context):
    period = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if period == "full_year":
        return no_value()
    selected = choice(
        context,
        "taxpayer_obtained_certificate_of_exemption",
        label="Have you obtained a Certificate of Exemption issued by the Massachusetts Health Connector?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_42",
    type="choice",
    mode="choice",
)
def taxpayer_obtained_certificate_of_exemption_no(context):
    period = choice(
        context,
        "taxpayer_mcc_enrolled_period",
        label="Time period you were enrolled in Minimum Creditable Coverage",
        options={
            "full_year": "Full-year MCC",
            "part_year": "Part-year MCC",
            "none": "No MCC/None",
        },
    )
    if period == "full_year":
        return no_value()
    selected = choice(
        context,
        "taxpayer_obtained_certificate_of_exemption",
        label="Have you obtained a Certificate of Exemption issued by the Massachusetts Health Connector?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_43",
    type="choice",
    mode="choice",
)
def spouse_obtained_certificate_of_exemption_yes(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_obtained_certificate_of_exemption",
        label="Has spouse obtained a Certificate of Exemption issued by the Massachusetts Health Connector?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_44",
    type="choice",
    mode="choice",
)
def spouse_obtained_certificate_of_exemption_no(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    selected = choice(
        context,
        "spouse_obtained_certificate_of_exemption",
        label="Has spouse obtained a Certificate of Exemption issued by the Massachusetts Health Connector?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_45",
    type="text",
    mode="user_entry",
)
def taxpayer_certificate_of_exemption_number_schedule_hc(context):
    cert_num = fact(
        context,
        "taxpayer_certificate_of_exemption_number",
        type="text",
        label="Your Massachusetts certificate number",
    )
    return value(
        cert_num,
        evidence=[
            embedded("YOUR MASSACHUSETTS CERTIFICATE NUMBER")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_3.field_46",
    type="text",
    mode="user_entry",
)
def spouse_certificate_of_exemption_number_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    cert_num = fact(
        context,
        "spouse_certificate_of_exemption_number",
        type="text",
        label="Spouse's Massachusetts certificate number",
    )
    return value(
        cert_num,
        evidence=[
            embedded("SPOUSE’S MASSACHUSETTS CERTIFICATE NUMBER")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_1",
    type="text",
    mode="copied",
)
def taxpayer_first_name_schedule_hc_page_4(context):
    first_name = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_1",
        type="text",
    )
    source = embedded("TAXPAYER’S FIRST NAME")
    if first_name is None:
        return no_value(evidence=[source])
    return value(first_name, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_2",
    type="text",
    mode="copied",
)
def taxpayer_middle_initial_schedule_hc_page_4(context):
    mi = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_2",
        type="text",
    )
    source = embedded("MI")
    if mi is None:
        return no_value(evidence=[source])
    return value(mi, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_3",
    type="text",
    mode="copied",
)
def taxpayer_last_name_schedule_hc_page_4(context):
    last_name = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_3",
        type="text",
    )
    source = embedded("LAST NAME")
    if last_name is None:
        return no_value(evidence=[source])
    return value(last_name, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_4",
    type="text",
    mode="copied",
)
def taxpayer_ssn_schedule_hc_page_4(context):
    ssn = field(
        context,
        "ma.source_documents.2025_schedule_hc.page_1.field_4",
        type="text",
    )
    source = embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_5",
    type="boolean",
    mode="calculated",
    provides="taxpayer_employer_offered_affordable_insurance_yes",
)
def taxpayer_employer_offered_affordable_insurance_yes_schedule_hc(context):
    form_line_10 = embedded(
        "10 Did your employer offer affordable health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 10?"
    )
    form_no_offer = embedded(
        "If your employer did not offer health insurance that met the minimum creditable coverage requirements, you were not eligible for health insurance offered by your\nemployer, you were self-employed or you were unemployed, fill in the No oval."
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_10_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_no_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer did not offer health insurance that met Minimum Creditable Coverage that\ncovered you, and your spouse and dependent children, if any, or if you were not eligible for insurance that met Minimum Creditable Coverage offered by\nan employer, you were self-employed or you were unemployed, fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_free_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer offered\nyou free health insurance coverage in 2025 that met Minimum Creditable Coverage (the employer’s Human Resources Department should be able to\nprovide this information to you), you are deemed able to afford health insurance and are subject to a penalty Fill in the Yes oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_1_floors = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 1 is less than or equal to: $22,590 if single or married filing separately with no dependents; $30,660 if married filing jointly with no dependents or\nhead of household/married filing separately with one dependent; or $38,730 if married filing jointly with one or more dependents or head of household/\nmarried filing separately with two or more dependents, you are deemed unable to afford employer-sponsored health insurance that met Minimum Creditable\nCoverage requiring an employee contribution Fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_3 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet)\nand filing status from Table 3: Affordability on page HC-10",
    )
    worksheet_line_4 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "4. Multiply 1 by line 3",
    )
    worksheet_line_5 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 2 is less than or equal to line 5: you are deemed able to afford employer-sponsored health insurance that met Minimum Creditable Coverage during\nyour uninsured period(s), which you did not obtain, and you are subject to a penalty Fill in the Yes oval(s) in line 10 of Schedule HC",
    )

    taxpayer_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    taxpayer_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    taxpayer_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    taxpayer_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    taxpayer_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    taxpayer_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    taxpayer_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_33", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_38", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_41", type="choice")

    if (
        (taxpayer_dob is not None and taxpayer_dob >= date("2007-10-01"))
        or taxpayer_full_year == "full_year"
        or (taxpayer_part_year != "part_year" and taxpayer_none != "none")
        or taxpayer_medicare is True
        or taxpayer_military is True
        or taxpayer_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[form_line_10, under_18_rule, line_3_rule, line_8_rule, line_9_rule, line_10_intro]
        )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if taxpayer_part_year == "part_year":
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_9", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_10", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_11", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_12", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_13", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_14", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_15", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_16", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_17", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_18", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_19", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_20", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if taxpayer_dob is not None:
            if taxpayer_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if taxpayer_dob >= date("2007-02-01"):
                m4_applies = False
            if taxpayer_dob >= date("2007-03-01"):
                m5_applies = False
            if taxpayer_dob >= date("2007-04-01"):
                m6_applies = False
            if taxpayer_dob >= date("2007-05-01"):
                m7_applies = False
            if taxpayer_dob >= date("2007-06-01"):
                m8_applies = False
            if taxpayer_dob >= date("2007-07-01"):
                m9_applies = False
            if taxpayer_dob >= date("2007-08-01"):
                m10_applies = False
            if taxpayer_dob >= date("2007-09-01"):
                m11_applies = False
            if taxpayer_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_10,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_10_intro,
                ]
            )

    employer_offered = fact(
        context,
        "taxpayer_employer_offered_mcc_insurance",
        type="boolean",
        label="Employer offered MCC health insurance covering you (and spouse/dependents, if any) for your entire uninsured period in 2025",
        description="Were you eligible for health insurance that met Minimum Creditable Coverage offered by an employer for the entire period you were uninsured in 2025 covering you, and your spouse and dependent children, if any? Answer No if not offered, not eligible, self-employed, or unemployed.",
    )
    if employer_offered is None:
        return no_value(evidence=[form_line_10, worksheet_no_offer])
    if employer_offered is False:
        return no_value(evidence=[form_line_10, form_no_offer, worksheet_no_offer])

    offered_free = fact(
        context,
        "taxpayer_employer_offered_free_mcc_insurance",
        type="boolean",
        label="Employer offered MCC health insurance free of charge",
        description="Did an employer offer you free health insurance coverage in 2025 that met Minimum Creditable Coverage?",
    )
    if offered_free is True:
        return value(boolean(True), evidence=[form_line_10, worksheet_free_offer])
    if offered_free is None:
        return no_value(evidence=[form_line_10, worksheet_free_offer])

    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_10, worksheet_line_1_floors])
        effective_agi = agi

    if is_full_year_resident is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors])

    form1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nrpy_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    if is_full_year_resident is False:
        dep_exemp = nrpy_dep if nrpy_dep is not None else form1_dep
    else:
        dep_exemp = form1_dep if form1_dep is not None else nrpy_dep

    if status == "single":
        household_category = "individual_or_mfs_no_dependents"
        coverage_type = "individual"
        income_floor = dollars(22590)
    elif status == "married_filing_separately":
        effective_dep_exemp = dep_exemp if dep_exemp is not None else dollars(0)
        if effective_dep_exemp >= dollars(2000):
            household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            coverage_type = "family"
            income_floor = dollars(38730)
        elif effective_dep_exemp > dollars(0):
            household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            coverage_type = "married_couple"
            income_floor = dollars(30660)
        else:
            household_category = "individual_or_mfs_no_dependents"
            coverage_type = "individual"
            income_floor = dollars(22590)
    elif status == "head_of_household":
        if dep_exemp is not None:
            two_or_more_deps = dep_exemp >= dollars(2000)
        else:
            family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            two_or_more_deps = family_size is not None and family_size >= 3
        if two_or_more_deps:
            household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            coverage_type = "family"
            income_floor = dollars(38730)
        else:
            household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            coverage_type = "married_couple"
            income_floor = dollars(30660)
    else:
        if dep_exemp is not None:
            has_deps = dep_exemp > dollars(0)
        else:
            family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            has_deps = family_size is not None and family_size >= 3
        if has_deps:
            household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            coverage_type = "family"
            income_floor = dollars(38730)
        else:
            household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            coverage_type = "married_couple"
            income_floor = dollars(30660)

    if effective_agi <= income_floor:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    lowest_monthly_premium = fact(
        context,
        "taxpayer_employer_lowest_monthly_premium",
        type="money",
        label="Lowest monthly employee premium for employer-offered MCC health insurance",
        description="Lowest monthly premium cost of health insurance that would cover you, and your spouse and dependent children, if any, offered to you during your uninsured period in 2025 through an employer (Schedule HC Worksheet for Line 10, line 2).",
    )
    if lowest_monthly_premium is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    affordable_rate = lookup(
        context,
        "ma.schedulehc.tables_3_and_4",
        keys=[
            "table_3_affordability",
            household_category,
            round_dollars(effective_agi),
            "region_1",
            whole_number(0),
            coverage_type,
        ],
        type="rate",
        column="affordable_premium_rate",
    )
    if affordable_rate is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    line_4 = effective_agi * affordable_rate
    line_5 = line_4 / 12
    if lowest_monthly_premium <= line_5:
        return value(
            boolean(True),
            evidence=[
                form_line_10,
                worksheet_line_1_floors,
                worksheet_line_3,
                worksheet_line_4,
                worksheet_line_5,
                worksheet_yes,
            ],
        )
    return no_value(
        evidence=[
            form_line_10,
            worksheet_line_1_floors,
            worksheet_line_3,
            worksheet_line_4,
            worksheet_line_5,
            worksheet_yes,
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_6",
    type="boolean",
    mode="calculated",
    provides="taxpayer_employer_offered_affordable_insurance_no",
)
def taxpayer_employer_offered_affordable_insurance_no_schedule_hc(context):
    form_line_10 = embedded(
        "10 Did your employer offer affordable health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 10?"
    )
    form_no_offer = embedded(
        "If your employer did not offer health insurance that met the minimum creditable coverage requirements, you were not eligible for health insurance offered by your\nemployer, you were self-employed or you were unemployed, fill in the No oval."
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_10_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_no_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer did not offer health insurance that met Minimum Creditable Coverage that\ncovered you, and your spouse and dependent children, if any, or if you were not eligible for insurance that met Minimum Creditable Coverage offered by\nan employer, you were self-employed or you were unemployed, fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_free_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer offered\nyou free health insurance coverage in 2025 that met Minimum Creditable Coverage (the employer’s Human Resources Department should be able to\nprovide this information to you), you are deemed able to afford health insurance and are subject to a penalty Fill in the Yes oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_1_floors = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 1 is less than or equal to: $22,590 if single or married filing separately with no dependents; $30,660 if married filing jointly with no dependents or\nhead of household/married filing separately with one dependent; or $38,730 if married filing jointly with one or more dependents or head of household/\nmarried filing separately with two or more dependents, you are deemed unable to afford employer-sponsored health insurance that met Minimum Creditable\nCoverage requiring an employee contribution Fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_3 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet)\nand filing status from Table 3: Affordability on page HC-10",
    )
    worksheet_line_4 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "4. Multiply 1 by line 3",
    )
    worksheet_line_5 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you",
    )
    worksheet_no = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 2 is greater than line 5: you could not afford health insurance that met Minimum Creditable Coverage offered to you by your employer, fill in the No\noval(s) in line 10 of Schedule HC",
    )

    taxpayer_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    taxpayer_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    taxpayer_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    taxpayer_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    taxpayer_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    taxpayer_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    taxpayer_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_33", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_38", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_41", type="choice")

    if (
        (taxpayer_dob is not None and taxpayer_dob >= date("2007-10-01"))
        or taxpayer_full_year == "full_year"
        or (taxpayer_part_year != "part_year" and taxpayer_none != "none")
        or taxpayer_medicare is True
        or taxpayer_military is True
        or taxpayer_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[form_line_10, under_18_rule, line_3_rule, line_8_rule, line_9_rule, line_10_intro]
        )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )

    if taxpayer_part_year == "part_year":
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_9", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_10", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_11", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_12", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_13", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_14", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_15", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_16", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_17", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_18", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_19", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_20", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if taxpayer_dob is not None:
            if taxpayer_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if taxpayer_dob >= date("2007-02-01"):
                m4_applies = False
            if taxpayer_dob >= date("2007-03-01"):
                m5_applies = False
            if taxpayer_dob >= date("2007-04-01"):
                m6_applies = False
            if taxpayer_dob >= date("2007-05-01"):
                m7_applies = False
            if taxpayer_dob >= date("2007-06-01"):
                m8_applies = False
            if taxpayer_dob >= date("2007-07-01"):
                m9_applies = False
            if taxpayer_dob >= date("2007-08-01"):
                m10_applies = False
            if taxpayer_dob >= date("2007-09-01"):
                m11_applies = False
            if taxpayer_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_10,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_10_intro,
                ]
            )

    employer_offered = fact(
        context,
        "taxpayer_employer_offered_mcc_insurance",
        type="boolean",
        label="Employer offered MCC health insurance covering you (and spouse/dependents, if any) for your entire uninsured period in 2025",
        description="Were you eligible for health insurance that met Minimum Creditable Coverage offered by an employer for the entire period you were uninsured in 2025 covering you, and your spouse and dependent children, if any? Answer No if not offered, not eligible, self-employed, or unemployed.",
    )
    if employer_offered is None:
        return no_value(evidence=[form_line_10, worksheet_no_offer])
    if employer_offered is False:
        return value(boolean(True), evidence=[form_line_10, form_no_offer, worksheet_no_offer])

    offered_free = fact(
        context,
        "taxpayer_employer_offered_free_mcc_insurance",
        type="boolean",
        label="Employer offered MCC health insurance free of charge",
        description="Did an employer offer you free health insurance coverage in 2025 that met Minimum Creditable Coverage?",
    )
    if offered_free is True:
        return no_value(evidence=[form_line_10, worksheet_free_offer])
    if offered_free is None:
        return no_value(evidence=[form_line_10, worksheet_free_offer])

    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_10, worksheet_line_1_floors])
        effective_agi = agi

    if is_full_year_resident is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors])

    form1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nrpy_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    if is_full_year_resident is False:
        dep_exemp = nrpy_dep if nrpy_dep is not None else form1_dep
    else:
        dep_exemp = form1_dep if form1_dep is not None else nrpy_dep

    if status == "single":
        household_category = "individual_or_mfs_no_dependents"
        coverage_type = "individual"
        income_floor = dollars(22590)
    elif status == "married_filing_separately":
        effective_dep_exemp = dep_exemp if dep_exemp is not None else dollars(0)
        if effective_dep_exemp >= dollars(2000):
            household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            coverage_type = "family"
            income_floor = dollars(38730)
        elif effective_dep_exemp > dollars(0):
            household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            coverage_type = "married_couple"
            income_floor = dollars(30660)
        else:
            household_category = "individual_or_mfs_no_dependents"
            coverage_type = "individual"
            income_floor = dollars(22590)
    elif status == "head_of_household":
        if dep_exemp is not None:
            two_or_more_deps = dep_exemp >= dollars(2000)
        else:
            family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            two_or_more_deps = family_size is not None and family_size >= 3
        if two_or_more_deps:
            household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            coverage_type = "family"
            income_floor = dollars(38730)
        else:
            household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            coverage_type = "married_couple"
            income_floor = dollars(30660)
    else:
        if dep_exemp is not None:
            has_deps = dep_exemp > dollars(0)
        else:
            family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            has_deps = family_size is not None and family_size >= 3
        if has_deps:
            household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            coverage_type = "family"
            income_floor = dollars(38730)
        else:
            household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            coverage_type = "married_couple"
            income_floor = dollars(30660)

    if effective_agi <= income_floor:
        return value(boolean(True), evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    lowest_monthly_premium = fact(
        context,
        "taxpayer_employer_lowest_monthly_premium",
        type="money",
        label="Lowest monthly employee premium for employer-offered MCC health insurance",
        description="Lowest monthly premium cost of health insurance that would cover you, and your spouse and dependent children, if any, offered to you during your uninsured period in 2025 through an employer (Schedule HC Worksheet for Line 10, line 2).",
    )
    if lowest_monthly_premium is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    affordable_rate = lookup(
        context,
        "ma.schedulehc.tables_3_and_4",
        keys=[
            "table_3_affordability",
            household_category,
            round_dollars(effective_agi),
            "region_1",
            whole_number(0),
            coverage_type,
        ],
        type="rate",
        column="affordable_premium_rate",
    )
    if affordable_rate is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    line_4 = effective_agi * affordable_rate
    line_5 = line_4 / 12
    if lowest_monthly_premium > line_5:
        return value(
            boolean(True),
            evidence=[
                form_line_10,
                worksheet_line_1_floors,
                worksheet_line_3,
                worksheet_line_4,
                worksheet_line_5,
                worksheet_no,
            ],
        )
    return no_value(
        evidence=[
            form_line_10,
            worksheet_line_1_floors,
            worksheet_line_3,
            worksheet_line_4,
            worksheet_line_5,
            worksheet_no,
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_7",
    type="boolean",
    mode="calculated",
    provides="spouse_employer_offered_affordable_insurance_yes",
)
def spouse_employer_offered_affordable_insurance_yes_schedule_hc(context):
    form_line_10 = embedded(
        "10 Did your spouse's employer offer affordable health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 10?"
    )
    form_no_offer = embedded(
        "If your employer did not offer health insurance that met the minimum creditable coverage requirements, you were not eligible for health insurance offered by your\nemployer, you were self-employed or you were unemployed, fill in the No oval."
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    mfj_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If married filing jointly, you must respond for\nyourself and your spouse.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_10_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_no_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer did not offer health insurance that met Minimum Creditable Coverage that\ncovered you, and your spouse and dependent children, if any, or if you were not eligible for insurance that met Minimum Creditable Coverage offered by\nan employer, you were self-employed or you were unemployed, fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_free_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer offered\nyou free health insurance coverage in 2025 that met Minimum Creditable Coverage (the employer’s Human Resources Department should be able to\nprovide this information to you), you are deemed able to afford health insurance and are subject to a penalty Fill in the Yes oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_1_floors = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 1 is less than or equal to: $22,590 if single or married filing separately with no dependents; $30,660 if married filing jointly with no dependents or\nhead of household/married filing separately with one dependent; or $38,730 if married filing jointly with one or more dependents or head of household/\nmarried filing separately with two or more dependents, you are deemed unable to afford employer-sponsored health insurance that met Minimum Creditable\nCoverage requiring an employee contribution Fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_3 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet)\nand filing status from Table 3: Affordability on page HC-10",
    )
    worksheet_line_4 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "4. Multiply 1 by line 3",
    )
    worksheet_line_5 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 2 is less than or equal to line 5: you are deemed able to afford employer-sponsored health insurance that met Minimum Creditable Coverage during\nyour uninsured period(s), which you did not obtain, and you are subject to a penalty Fill in the Yes oval(s) in line 10 of Schedule HC",
    )

    spouse_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    spouse_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    spouse_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    spouse_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    spouse_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    spouse_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    spouse_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_35", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_40", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_43", type="choice")

    if (
        (spouse_dob is not None and spouse_dob >= date("2007-10-01"))
        or spouse_full_year == "full_year"
        or (spouse_part_year != "part_year" and spouse_none != "none")
        or spouse_medicare is True
        or spouse_military is True
        or spouse_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[form_line_10, under_18_rule, mfj_rule, line_3_rule, line_8_rule, line_9_rule, line_10_intro]
        )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status != "married_filing_jointly":
        return no_value(evidence=[form_line_10, mfj_rule])

    if spouse_part_year == "part_year":
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_21", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_22", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_23", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_24", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_25", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_26", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_27", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_28", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_29", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_30", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_31", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_32", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if spouse_dob is not None:
            if spouse_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if spouse_dob >= date("2007-02-01"):
                m4_applies = False
            if spouse_dob >= date("2007-03-01"):
                m5_applies = False
            if spouse_dob >= date("2007-04-01"):
                m6_applies = False
            if spouse_dob >= date("2007-05-01"):
                m7_applies = False
            if spouse_dob >= date("2007-06-01"):
                m8_applies = False
            if spouse_dob >= date("2007-07-01"):
                m9_applies = False
            if spouse_dob >= date("2007-08-01"):
                m10_applies = False
            if spouse_dob >= date("2007-09-01"):
                m11_applies = False
            if spouse_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_10,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_10_intro,
                ]
            )

    employer_offered = fact(
        context,
        "spouse_employer_offered_mcc_insurance",
        type="boolean",
        label="Employer offered MCC health insurance covering spouse (and taxpayer/dependents, if any) for spouse's entire uninsured period in 2025",
        description="Was your spouse eligible for health insurance that met Minimum Creditable Coverage offered by an employer for the entire period uninsured in 2025 covering your spouse, you, and dependent children, if any? Answer No if not offered, not eligible, self-employed, or unemployed.",
    )
    if employer_offered is None:
        return no_value(evidence=[form_line_10, worksheet_no_offer])
    if employer_offered is False:
        return no_value(evidence=[form_line_10, form_no_offer, worksheet_no_offer])

    offered_free = fact(
        context,
        "spouse_employer_offered_free_mcc_insurance",
        type="boolean",
        label="Employer offered spouse MCC health insurance free of charge",
        description="Did an employer offer your spouse free health insurance coverage in 2025 that met Minimum Creditable Coverage?",
    )
    if offered_free is True:
        return value(boolean(True), evidence=[form_line_10, worksheet_free_offer])
    if offered_free is None:
        return no_value(evidence=[form_line_10, worksheet_free_offer])

    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_10, worksheet_line_1_floors])
        effective_agi = agi

    form1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nrpy_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    if is_full_year_resident is False:
        dep_exemp = nrpy_dep if nrpy_dep is not None else form1_dep
    else:
        dep_exemp = form1_dep if form1_dep is not None else nrpy_dep

    if dep_exemp is not None:
        has_deps = dep_exemp > dollars(0)
    else:
        family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
        has_deps = family_size is not None and family_size >= 3

    if has_deps:
        household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
        coverage_type = "family"
        income_floor = dollars(38730)
    else:
        household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
        coverage_type = "married_couple"
        income_floor = dollars(30660)

    if effective_agi <= income_floor:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    lowest_monthly_premium = fact(
        context,
        "spouse_employer_lowest_monthly_premium",
        type="money",
        label="Lowest monthly employee premium for spouse's employer-offered MCC health insurance",
        description="Lowest monthly premium cost of health insurance that would cover your spouse, you, and dependent children, if any, offered during your spouse's uninsured period in 2025 through an employer (Schedule HC Worksheet for Line 10, line 2).",
    )
    if lowest_monthly_premium is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    affordable_rate = lookup(
        context,
        "ma.schedulehc.tables_3_and_4",
        keys=[
            "table_3_affordability",
            household_category,
            round_dollars(effective_agi),
            "region_1",
            whole_number(0),
            coverage_type,
        ],
        type="rate",
        column="affordable_premium_rate",
    )
    if affordable_rate is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    line_4 = effective_agi * affordable_rate
    line_5 = line_4 / 12
    if lowest_monthly_premium <= line_5:
        return value(
            boolean(True),
            evidence=[
                form_line_10,
                worksheet_line_1_floors,
                worksheet_line_3,
                worksheet_line_4,
                worksheet_line_5,
                worksheet_yes,
            ],
        )
    return no_value(
        evidence=[
            form_line_10,
            worksheet_line_1_floors,
            worksheet_line_3,
            worksheet_line_4,
            worksheet_line_5,
            worksheet_yes,
        ]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_8",
    type="boolean",
    mode="calculated",
    provides="spouse_employer_offered_affordable_insurance_no",
)
def spouse_employer_offered_affordable_insurance_no_schedule_hc(context):
    form_line_10 = embedded(
        "10 Did your spouse's employer offer affordable health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 10?"
    )
    form_no_offer = embedded(
        "If your employer did not offer health insurance that met the minimum creditable coverage requirements, you were not eligible for health insurance offered by your\nemployer, you were self-employed or you were unemployed, fill in the No oval."
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    mfj_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If married filing jointly, you must respond for\nyourself and your spouse.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_10_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_no_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer did not offer health insurance that met Minimum Creditable Coverage that\ncovered you, and your spouse and dependent children, if any, or if you were not eligible for insurance that met Minimum Creditable Coverage offered by\nan employer, you were self-employed or you were unemployed, fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_free_offer = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If an employer offered\nyou free health insurance coverage in 2025 that met Minimum Creditable Coverage (the employer’s Human Resources Department should be able to\nprovide this information to you), you are deemed able to afford health insurance and are subject to a penalty Fill in the Yes oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_1_floors = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 1 is less than or equal to: $22,590 if single or married filing separately with no dependents; $30,660 if married filing jointly with no dependents or\nhead of household/married filing separately with one dependent; or $38,730 if married filing jointly with one or more dependents or head of household/\nmarried filing separately with two or more dependents, you are deemed unable to afford employer-sponsored health insurance that met Minimum Creditable\nCoverage requiring an employee contribution Fill in the No oval(s) in line 10 of Schedule HC",
    )
    worksheet_line_3 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet)\nand filing status from Table 3: Affordability on page HC-10",
    )
    worksheet_line_4 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "4. Multiply 1 by line 3",
    )
    worksheet_line_5 = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you",
    )
    worksheet_no = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0021",
        "If line 2 is greater than line 5: you could not afford health insurance that met Minimum Creditable Coverage offered to you by your employer, fill in the No\noval(s) in line 10 of Schedule HC",
    )

    spouse_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    spouse_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    spouse_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    spouse_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    spouse_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    spouse_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    spouse_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_35", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_40", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_43", type="choice")

    if (
        (spouse_dob is not None and spouse_dob >= date("2007-10-01"))
        or spouse_full_year == "full_year"
        or (spouse_part_year != "part_year" and spouse_none != "none")
        or spouse_medicare is True
        or spouse_military is True
        or spouse_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[form_line_10, under_18_rule, mfj_rule, line_3_rule, line_8_rule, line_9_rule, line_10_intro]
        )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status != "married_filing_jointly":
        return no_value(evidence=[form_line_10, mfj_rule])

    if spouse_part_year == "part_year":
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_21", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_22", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_23", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_24", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_25", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_26", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_27", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_28", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_29", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_30", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_31", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_32", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if spouse_dob is not None:
            if spouse_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if spouse_dob >= date("2007-02-01"):
                m4_applies = False
            if spouse_dob >= date("2007-03-01"):
                m5_applies = False
            if spouse_dob >= date("2007-04-01"):
                m6_applies = False
            if spouse_dob >= date("2007-05-01"):
                m7_applies = False
            if spouse_dob >= date("2007-06-01"):
                m8_applies = False
            if spouse_dob >= date("2007-07-01"):
                m9_applies = False
            if spouse_dob >= date("2007-08-01"):
                m10_applies = False
            if spouse_dob >= date("2007-09-01"):
                m11_applies = False
            if spouse_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_10,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_10_intro,
                ]
            )

    employer_offered = fact(
        context,
        "spouse_employer_offered_mcc_insurance",
        type="boolean",
        label="Employer offered MCC health insurance covering spouse (and taxpayer/dependents, if any) for spouse's entire uninsured period in 2025",
        description="Was your spouse eligible for health insurance that met Minimum Creditable Coverage offered by an employer for the entire period uninsured in 2025 covering your spouse, you, and dependent children, if any? Answer No if not offered, not eligible, self-employed, or unemployed.",
    )
    if employer_offered is None:
        return no_value(evidence=[form_line_10, worksheet_no_offer])
    if employer_offered is False:
        return value(boolean(True), evidence=[form_line_10, form_no_offer, worksheet_no_offer])

    offered_free = fact(
        context,
        "spouse_employer_offered_free_mcc_insurance",
        type="boolean",
        label="Employer offered spouse MCC health insurance free of charge",
        description="Did an employer offer your spouse free health insurance coverage in 2025 that met Minimum Creditable Coverage?",
    )
    if offered_free is True:
        return no_value(evidence=[form_line_10, worksheet_free_offer])
    if offered_free is None:
        return no_value(evidence=[form_line_10, worksheet_free_offer])

    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_10, worksheet_line_1_floors])
        effective_agi = agi

    form1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nrpy_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    if is_full_year_resident is False:
        dep_exemp = nrpy_dep if nrpy_dep is not None else form1_dep
    else:
        dep_exemp = form1_dep if form1_dep is not None else nrpy_dep

    if dep_exemp is not None:
        has_deps = dep_exemp > dollars(0)
    else:
        family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
        has_deps = family_size is not None and family_size >= 3

    if has_deps:
        household_category = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
        coverage_type = "family"
        income_floor = dollars(38730)
    else:
        household_category = "mfj_no_dependents_or_hoh_mfs_one_dependent"
        coverage_type = "married_couple"
        income_floor = dollars(30660)

    if effective_agi <= income_floor:
        return value(boolean(True), evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    lowest_monthly_premium = fact(
        context,
        "spouse_employer_lowest_monthly_premium",
        type="money",
        label="Lowest monthly employee premium for spouse's employer-offered MCC health insurance",
        description="Lowest monthly premium cost of health insurance that would cover your spouse, you, and dependent children, if any, offered during your spouse's uninsured period in 2025 through an employer (Schedule HC Worksheet for Line 10, line 2).",
    )
    if lowest_monthly_premium is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    affordable_rate = lookup(
        context,
        "ma.schedulehc.tables_3_and_4",
        keys=[
            "table_3_affordability",
            household_category,
            round_dollars(effective_agi),
            "region_1",
            whole_number(0),
            coverage_type,
        ],
        type="rate",
        column="affordable_premium_rate",
    )
    if affordable_rate is None:
        return no_value(evidence=[form_line_10, worksheet_line_1_floors, worksheet_line_3])

    line_4 = effective_agi * affordable_rate
    line_5 = line_4 / 12
    if lowest_monthly_premium > line_5:
        return value(
            boolean(True),
            evidence=[
                form_line_10,
                worksheet_line_1_floors,
                worksheet_line_3,
                worksheet_line_4,
                worksheet_line_5,
                worksheet_no,
            ],
        )
    return no_value(
        evidence=[
            form_line_10,
            worksheet_line_1_floors,
            worksheet_line_3,
            worksheet_line_4,
            worksheet_line_5,
            worksheet_no,
        ]
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_9",
    type="boolean",
    mode="calculated",
    provides="taxpayer_eligible_subsidized_health_insurance_yes",
)
def taxpayer_eligible_subsidized_health_insurance_yes_schedule_hc(context):
    form_line_11 = embedded(
        "11 Were you eligible for government-subsidized health insurance as determined by completing the Schedule HC Worksheet for Line 11?"
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_11_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_prereq = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "Complete the following worksheet only if an employer did not offer you affordable\nhealth insurance that met Minimum Creditable Coverage requirements, as determined in the\nSchedule HC Worksheet for Line 10",
    )
    worksheet_steps = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "1. Enter your federal adjusted gross income from U .S Form 1040,\nline 11a . . . . . . . . . . . . . . . . . . . . . . . . 1\n2. Enter the amount from the Income column, based on your\nfamily size . . . . . . . . . . . . . . . . . . . . . . . 2",
    )
    worksheet_no_income = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is greater than line 2: you were ineligible for government-subsidized health insurance in\n2025 and must fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC Worksheet for\nLine 12 to determine if you were deemed able to afford private health insurance",
    )
    worksheet_no_disqualifying = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is less than or equal to line 2, and at any point during the period when you were\nuninsured: you were not legally residing in the U .S ., or an employer offered an individual plan that\ncost less than 9 .02% of your household income and met minimum value standards (the employer’s\nHuman Resources Department should be able to provide this information to you), or you applied\nfor Mass Health or subsidized coverage through the Health Connector and were denied because\nyou were ineligible for services, you are deemed ineligible for government-subsidized health\ninsurance in 2025. Fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC\nWorksheet for Line 12 to determine if you were able to afford private health insurance",
    )
    table_2_rows = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "1\n$75,300\n\n2\n$102,200\n\n3\n$129,100\n\n4\n$156,000\n\n5\n$182,900\n\n6\n$209,800\n\n7\n$236,700\n\n8\n$263,600\n\nadditional\n+$26,900",
    )
    table_2_note = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "For family size over 8, add $26,900\nfor each additional family member.",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0024",
        "If line 1 is less than or equal to line 2, and none of the above conditions apply, you would have\nbeen deemed eligible for government-subsidized health insurance in 2025, which you did not obtain\nand you are subject to a penalty Fill in the Yes oval(s) in line 11 of Schedule HC and go to the Health\nCare Penalty Worksheet on page HC-11",
    )

    line_10_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_6", type="boolean")
    taxpayer_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    taxpayer_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    taxpayer_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    taxpayer_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    taxpayer_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    taxpayer_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    taxpayer_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_33", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_38", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_41", type="choice")

    if (
        line_10_no is not True
        or (taxpayer_dob is not None and taxpayer_dob >= date("2007-10-01"))
        or taxpayer_full_year == "full_year"
        or (taxpayer_part_year != "part_year" and taxpayer_none != "none")
        or taxpayer_medicare is True
        or taxpayer_military is True
        or taxpayer_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[
                form_line_11,
                under_18_rule,
                line_3_rule,
                line_8_rule,
                line_9_rule,
                line_11_intro,
                worksheet_prereq,
            ]
        )

    if taxpayer_part_year == "part_year":
        is_full_year_resident = fact(
            context,
            "taxpayer.is_full_year_resident",
            type="boolean",
            label="Were you a full-year resident of Massachusetts?",
        )
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_9", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_10", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_11", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_12", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_13", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_14", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_15", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_16", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_17", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_18", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_19", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_20", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if taxpayer_dob is not None:
            if taxpayer_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if taxpayer_dob >= date("2007-02-01"):
                m4_applies = False
            if taxpayer_dob >= date("2007-03-01"):
                m5_applies = False
            if taxpayer_dob >= date("2007-04-01"):
                m6_applies = False
            if taxpayer_dob >= date("2007-05-01"):
                m7_applies = False
            if taxpayer_dob >= date("2007-06-01"):
                m8_applies = False
            if taxpayer_dob >= date("2007-07-01"):
                m9_applies = False
            if taxpayer_dob >= date("2007-08-01"):
                m10_applies = False
            if taxpayer_dob >= date("2007-09-01"):
                m11_applies = False
            if taxpayer_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_11,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_11_intro,
                ]
            )

    family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")

    if family_size is None or family_size <= 0:
        return no_value(evidence=[form_line_11, worksheet_steps])

    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_11, worksheet_steps])
        effective_agi = agi

    if family_size <= 8:
        if family_size == 1:
            size_key = "1"
        elif family_size == 2:
            size_key = "2"
        elif family_size == 3:
            size_key = "3"
        elif family_size == 4:
            size_key = "4"
        elif family_size == 5:
            size_key = "5"
        elif family_size == 6:
            size_key = "6"
        elif family_size == 7:
            size_key = "7"
        else:
            size_key = "8"
        threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=[size_key],
            type="money",
            column="income_500_fpl",
        )
    else:
        base_threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["8"],
            type="money",
            column="income_500_fpl",
        )
        additional_amount = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["each_additional_over_8"],
            type="money",
            column="income_500_fpl",
        )
        if base_threshold is None or additional_amount is None:
            return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])
        threshold = base_threshold + additional_amount * (family_size - 8)

    if threshold is None:
        return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])

    if effective_agi > threshold:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_income, table_2_rows, table_2_note]
        )

    not_legally_residing = fact(
        context,
        "taxpayer_not_legally_residing_in_us_while_uninsured",
        type="boolean",
        label="Not legally residing in the U.S. while uninsured in 2025",
        description="At any point during the period when you were uninsured in 2025, were you not legally residing in the U.S.?",
    )
    if not_legally_residing is True:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    employer_min_value_plan = fact(
        context,
        "taxpayer_employer_offered_affordable_min_value_individual_plan",
        type="boolean",
        label="Employer offered individual plan costing less than 9.02% of household income meeting minimum value standards",
        description="At any point during the period when you were uninsured in 2025, did an employer offer you an individual plan that cost less than 9.02% of your household income and met minimum value standards?",
    )
    if employer_min_value_plan is True:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    denied_subsidized = fact(
        context,
        "taxpayer_denied_subsidized_coverage_ineligible",
        type="boolean",
        label="Denied MassHealth or Health Connector subsidized coverage as ineligible",
        description="At any point during the period when you were uninsured in 2025, did you apply for MassHealth or subsidized coverage through the Health Connector and were denied because you were ineligible for services?",
    )
    if denied_subsidized is True:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    if (
        not_legally_residing is None
        or employer_min_value_plan is None
        or denied_subsidized is None
    ):
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    return value(
        boolean(True),
        evidence=[form_line_11, worksheet_steps, worksheet_yes, table_2_rows, table_2_note],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_10",
    type="boolean",
    mode="calculated",
    provides="taxpayer_eligible_subsidized_health_insurance_no",
)
def taxpayer_eligible_subsidized_health_insurance_no_schedule_hc(context):
    form_line_11 = embedded(
        "11 Were you eligible for government-subsidized health insurance as determined by completing the Schedule HC Worksheet for Line 11?"
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_11_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_prereq = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "Complete the following worksheet only if an employer did not offer you affordable\nhealth insurance that met Minimum Creditable Coverage requirements, as determined in the\nSchedule HC Worksheet for Line 10",
    )
    worksheet_steps = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "1. Enter your federal adjusted gross income from U .S Form 1040,\nline 11a . . . . . . . . . . . . . . . . . . . . . . . . 1\n2. Enter the amount from the Income column, based on your\nfamily size . . . . . . . . . . . . . . . . . . . . . . . 2",
    )
    worksheet_no_income = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is greater than line 2: you were ineligible for government-subsidized health insurance in\n2025 and must fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC Worksheet for\nLine 12 to determine if you were deemed able to afford private health insurance",
    )
    worksheet_no_disqualifying = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is less than or equal to line 2, and at any point during the period when you were\nuninsured: you were not legally residing in the U .S ., or an employer offered an individual plan that\ncost less than 9 .02% of your household income and met minimum value standards (the employer’s\nHuman Resources Department should be able to provide this information to you), or you applied\nfor Mass Health or subsidized coverage through the Health Connector and were denied because\nyou were ineligible for services, you are deemed ineligible for government-subsidized health\ninsurance in 2025. Fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC\nWorksheet for Line 12 to determine if you were able to afford private health insurance",
    )
    table_2_rows = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "1\n$75,300\n\n2\n$102,200\n\n3\n$129,100\n\n4\n$156,000\n\n5\n$182,900\n\n6\n$209,800\n\n7\n$236,700\n\n8\n$263,600\n\nadditional\n+$26,900",
    )
    table_2_note = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "For family size over 8, add $26,900\nfor each additional family member.",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0024",
        "If line 1 is less than or equal to line 2, and none of the above conditions apply, you would have\nbeen deemed eligible for government-subsidized health insurance in 2025, which you did not obtain\nand you are subject to a penalty Fill in the Yes oval(s) in line 11 of Schedule HC and go to the Health\nCare Penalty Worksheet on page HC-11",
    )

    line_10_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_6", type="boolean")
    taxpayer_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    taxpayer_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    taxpayer_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    taxpayer_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    taxpayer_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    taxpayer_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    taxpayer_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_33", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_38", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_41", type="choice")

    if (
        line_10_no is not True
        or (taxpayer_dob is not None and taxpayer_dob >= date("2007-10-01"))
        or taxpayer_full_year == "full_year"
        or (taxpayer_part_year != "part_year" and taxpayer_none != "none")
        or taxpayer_medicare is True
        or taxpayer_military is True
        or taxpayer_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[
                form_line_11,
                under_18_rule,
                line_3_rule,
                line_8_rule,
                line_9_rule,
                line_11_intro,
                worksheet_prereq,
            ]
        )

    if taxpayer_part_year == "part_year":
        is_full_year_resident = fact(
            context,
            "taxpayer.is_full_year_resident",
            type="boolean",
            label="Were you a full-year resident of Massachusetts?",
        )
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            date_of_death = (
                fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_9", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_10", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_11", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_12", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_13", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_14", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_15", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_16", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_17", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_18", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_19", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_20", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if taxpayer_dob is not None:
            if taxpayer_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if taxpayer_dob >= date("2007-02-01"):
                m4_applies = False
            if taxpayer_dob >= date("2007-03-01"):
                m5_applies = False
            if taxpayer_dob >= date("2007-04-01"):
                m6_applies = False
            if taxpayer_dob >= date("2007-05-01"):
                m7_applies = False
            if taxpayer_dob >= date("2007-06-01"):
                m8_applies = False
            if taxpayer_dob >= date("2007-07-01"):
                m9_applies = False
            if taxpayer_dob >= date("2007-08-01"):
                m10_applies = False
            if taxpayer_dob >= date("2007-09-01"):
                m11_applies = False
            if taxpayer_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_11,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_11_intro,
                ]
            )

    family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")

    if family_size is None or family_size <= 0:
        return no_value(evidence=[form_line_11, worksheet_steps])

    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_11, worksheet_steps])
        effective_agi = agi

    if family_size <= 8:
        if family_size == 1:
            size_key = "1"
        elif family_size == 2:
            size_key = "2"
        elif family_size == 3:
            size_key = "3"
        elif family_size == 4:
            size_key = "4"
        elif family_size == 5:
            size_key = "5"
        elif family_size == 6:
            size_key = "6"
        elif family_size == 7:
            size_key = "7"
        else:
            size_key = "8"
        threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=[size_key],
            type="money",
            column="income_500_fpl",
        )
    else:
        base_threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["8"],
            type="money",
            column="income_500_fpl",
        )
        additional_amount = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["each_additional_over_8"],
            type="money",
            column="income_500_fpl",
        )
        if base_threshold is None or additional_amount is None:
            return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])
        threshold = base_threshold + additional_amount * (family_size - 8)

    if threshold is None:
        return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])

    if effective_agi > threshold:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_income, table_2_rows, table_2_note],
        )

    not_legally_residing = fact(
        context,
        "taxpayer_not_legally_residing_in_us_while_uninsured",
        type="boolean",
        label="Not legally residing in the U.S. while uninsured in 2025",
        description="At any point during the period when you were uninsured in 2025, were you not legally residing in the U.S.?",
    )
    if not_legally_residing is True:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note],
        )

    employer_min_value_plan = fact(
        context,
        "taxpayer_employer_offered_affordable_min_value_individual_plan",
        type="boolean",
        label="Employer offered individual plan costing less than 9.02% of household income meeting minimum value standards",
        description="At any point during the period when you were uninsured in 2025, did an employer offer you an individual plan that cost less than 9.02% of your household income and met minimum value standards?",
    )
    if employer_min_value_plan is True:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note],
        )

    denied_subsidized = fact(
        context,
        "taxpayer_denied_subsidized_coverage_ineligible",
        type="boolean",
        label="Denied MassHealth or Health Connector subsidized coverage as ineligible",
        description="At any point during the period when you were uninsured in 2025, did you apply for MassHealth or subsidized coverage through the Health Connector and were denied because you were ineligible for services?",
    )
    if denied_subsidized is True:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note],
        )

    if (
        not_legally_residing is None
        or employer_min_value_plan is None
        or denied_subsidized is None
    ):
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    return no_value(
        evidence=[form_line_11, worksheet_steps, worksheet_yes, table_2_rows, table_2_note]
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_11",
    type="boolean",
    mode="calculated",
    provides="spouse_eligible_subsidized_health_insurance_yes",
)
def spouse_eligible_subsidized_health_insurance_yes_schedule_hc(context):
    form_line_11 = embedded(
        "11 Was your spouse eligible for government-subsidized health insurance as determined by completing the Schedule HC Worksheet for Line 11?"
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    mfj_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If married filing jointly, you must respond for\nyourself and your spouse.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_11_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_prereq = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "Complete the following worksheet only if an employer did not offer you affordable\nhealth insurance that met Minimum Creditable Coverage requirements, as determined in the\nSchedule HC Worksheet for Line 10",
    )
    worksheet_steps = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "1. Enter your federal adjusted gross income from U .S Form 1040,\nline 11a . . . . . . . . . . . . . . . . . . . . . . . . 1\n2. Enter the amount from the Income column, based on your\nfamily size . . . . . . . . . . . . . . . . . . . . . . . 2",
    )
    worksheet_no_income = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is greater than line 2: you were ineligible for government-subsidized health insurance in\n2025 and must fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC Worksheet for\nLine 12 to determine if you were deemed able to afford private health insurance",
    )
    worksheet_no_disqualifying = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is less than or equal to line 2, and at any point during the period when you were\nuninsured: you were not legally residing in the U .S ., or an employer offered an individual plan that\ncost less than 9 .02% of your household income and met minimum value standards (the employer’s\nHuman Resources Department should be able to provide this information to you), or you applied\nfor Mass Health or subsidized coverage through the Health Connector and were denied because\nyou were ineligible for services, you are deemed ineligible for government-subsidized health\ninsurance in 2025. Fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC\nWorksheet for Line 12 to determine if you were able to afford private health insurance",
    )
    table_2_rows = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "1\n$75,300\n\n2\n$102,200\n\n3\n$129,100\n\n4\n$156,000\n\n5\n$182,900\n\n6\n$209,800\n\n7\n$236,700\n\n8\n$263,600\n\nadditional\n+$26,900",
    )
    table_2_note = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "For family size over 8, add $26,900\nfor each additional family member.",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0024",
        "If line 1 is less than or equal to line 2, and none of the above conditions apply, you would have\nbeen deemed eligible for government-subsidized health insurance in 2025, which you did not obtain\nand you are subject to a penalty Fill in the Yes oval(s) in line 11 of Schedule HC and go to the Health\nCare Penalty Worksheet on page HC-11",
    )

    line_10_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_8", type="boolean")
    spouse_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    spouse_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    spouse_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    spouse_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    spouse_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    spouse_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    spouse_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_35", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_40", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_43", type="choice")

    if (
        line_10_no is not True
        or (spouse_dob is not None and spouse_dob >= date("2007-10-01"))
        or spouse_full_year == "full_year"
        or (spouse_part_year != "part_year" and spouse_none != "none")
        or spouse_medicare is True
        or spouse_military is True
        or spouse_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[
                form_line_11,
                under_18_rule,
                mfj_rule,
                line_3_rule,
                line_8_rule,
                line_9_rule,
                line_11_intro,
                worksheet_prereq,
            ]
        )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status != "married_filing_jointly":
        return no_value(evidence=[form_line_11, mfj_rule])

    if spouse_part_year == "part_year":
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_21", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_22", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_23", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_24", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_25", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_26", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_27", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_28", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_29", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_30", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_31", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_32", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if spouse_dob is not None:
            if spouse_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if spouse_dob >= date("2007-02-01"):
                m4_applies = False
            if spouse_dob >= date("2007-03-01"):
                m5_applies = False
            if spouse_dob >= date("2007-04-01"):
                m6_applies = False
            if spouse_dob >= date("2007-05-01"):
                m7_applies = False
            if spouse_dob >= date("2007-06-01"):
                m8_applies = False
            if spouse_dob >= date("2007-07-01"):
                m9_applies = False
            if spouse_dob >= date("2007-08-01"):
                m10_applies = False
            if spouse_dob >= date("2007-09-01"):
                m11_applies = False
            if spouse_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_11,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_11_intro,
                ]
            )

    family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")

    if family_size is None or family_size <= 0:
        return no_value(evidence=[form_line_11, worksheet_steps])

    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_11, worksheet_steps])
        effective_agi = agi

    if family_size <= 8:
        if family_size == 1:
            size_key = "1"
        elif family_size == 2:
            size_key = "2"
        elif family_size == 3:
            size_key = "3"
        elif family_size == 4:
            size_key = "4"
        elif family_size == 5:
            size_key = "5"
        elif family_size == 6:
            size_key = "6"
        elif family_size == 7:
            size_key = "7"
        else:
            size_key = "8"
        threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=[size_key],
            type="money",
            column="income_500_fpl",
        )
    else:
        base_threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["8"],
            type="money",
            column="income_500_fpl",
        )
        additional_amount = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["each_additional_over_8"],
            type="money",
            column="income_500_fpl",
        )
        if base_threshold is None or additional_amount is None:
            return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])
        threshold = base_threshold + additional_amount * (family_size - 8)

    if threshold is None:
        return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])

    if effective_agi > threshold:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_income, table_2_rows, table_2_note]
        )

    not_legally_residing = fact(
        context,
        "spouse_not_legally_residing_in_us_while_uninsured",
        type="boolean",
        label="Spouse not legally residing in the U.S. while uninsured in 2025",
        description="At any point during the period when your spouse was uninsured in 2025, was your spouse not legally residing in the U.S.?",
    )
    if not_legally_residing is True:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    employer_min_value_plan = fact(
        context,
        "spouse_employer_offered_affordable_min_value_individual_plan",
        type="boolean",
        label="Employer offered spouse individual plan costing less than 9.02% of household income meeting minimum value standards",
        description="At any point during the period when your spouse was uninsured in 2025, did an employer offer your spouse an individual plan that cost less than 9.02% of your household income and met minimum value standards?",
    )
    if employer_min_value_plan is True:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    denied_subsidized = fact(
        context,
        "spouse_denied_subsidized_coverage_ineligible",
        type="boolean",
        label="Spouse denied MassHealth or Health Connector subsidized coverage as ineligible",
        description="At any point during the period when your spouse was uninsured in 2025, did your spouse apply for MassHealth or subsidized coverage through the Health Connector and get denied because of ineligibility for services?",
    )
    if denied_subsidized is True:
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    if (
        not_legally_residing is None
        or employer_min_value_plan is None
        or denied_subsidized is None
    ):
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    return value(
        boolean(True),
        evidence=[form_line_11, worksheet_steps, worksheet_yes, table_2_rows, table_2_note],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_12",
    type="boolean",
    mode="calculated",
    provides="spouse_eligible_subsidized_health_insurance_no",
)
def spouse_eligible_subsidized_health_insurance_no_schedule_hc(context):
    form_line_11 = embedded(
        "11 Was your spouse eligible for government-subsidized health insurance as determined by completing the Schedule HC Worksheet for Line 11?"
    )
    under_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0004",
        "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.",
    )
    mfj_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If married filing jointly, you must respond for\nyourself and your spouse.",
    )
    line_3_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0007",
        "If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.",
    )
    line_7_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.",
    )
    turning_18_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.",
    )
    part_year_in_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Part-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts.",
    )
    part_year_out_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "If you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident.",
    )
    deceased_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0012",
        "Deceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive. For example, if a taxpayer died\non August 4, the mandate applies up to July 31.",
    )
    line_8_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0013",
        "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.",
    )
    line_9_rule = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0014",
        "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.",
    )
    line_11_intro = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0015",
        "You must complete the Schedule HC Worksheets\nfor Lines 10, 11 and 12 if you were uninsured for\nall of 2025 or if you had four or more consecutive\nmonths without health insurance",
    )
    worksheet_prereq = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "Complete the following worksheet only if an employer did not offer you affordable\nhealth insurance that met Minimum Creditable Coverage requirements, as determined in the\nSchedule HC Worksheet for Line 10",
    )
    worksheet_steps = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "1. Enter your federal adjusted gross income from U .S Form 1040,\nline 11a . . . . . . . . . . . . . . . . . . . . . . . . 1\n2. Enter the amount from the Income column, based on your\nfamily size . . . . . . . . . . . . . . . . . . . . . . . 2",
    )
    worksheet_no_income = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is greater than line 2: you were ineligible for government-subsidized health insurance in\n2025 and must fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC Worksheet for\nLine 12 to determine if you were deemed able to afford private health insurance",
    )
    worksheet_no_disqualifying = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0022",
        "If line 1 is less than or equal to line 2, and at any point during the period when you were\nuninsured: you were not legally residing in the U .S ., or an employer offered an individual plan that\ncost less than 9 .02% of your household income and met minimum value standards (the employer’s\nHuman Resources Department should be able to provide this information to you), or you applied\nfor Mass Health or subsidized coverage through the Health Connector and were denied because\nyou were ineligible for services, you are deemed ineligible for government-subsidized health\ninsurance in 2025. Fill in the No oval(s) in line 11 of Schedule HC, and go to Schedule HC\nWorksheet for Line 12 to determine if you were able to afford private health insurance",
    )
    table_2_rows = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "1\n$75,300\n\n2\n$102,200\n\n3\n$129,100\n\n4\n$156,000\n\n5\n$182,900\n\n6\n$209,800\n\n7\n$236,700\n\n8\n$263,600\n\nadditional\n+$26,900",
    )
    table_2_note = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0023",
        "For family size over 8, add $26,900\nfor each additional family member.",
    )
    worksheet_yes = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0024",
        "If line 1 is less than or equal to line 2, and none of the above conditions apply, you would have\nbeen deemed eligible for government-subsidized health insurance in 2025, which you did not obtain\nand you are subject to a penalty Fill in the Yes oval(s) in line 11 of Schedule HC and go to the Health\nCare Penalty Worksheet on page HC-11",
    )

    line_10_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_8", type="boolean")
    spouse_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    spouse_full_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    spouse_part_year = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    spouse_none = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    spouse_medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    spouse_military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    spouse_other = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")
    line_6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    line_8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_35", type="choice")
    line_8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_40", type="choice")
    line_9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_43", type="choice")

    if (
        line_10_no is not True
        or (spouse_dob is not None and spouse_dob >= date("2007-10-01"))
        or spouse_full_year == "full_year"
        or (spouse_part_year != "part_year" and spouse_none != "none")
        or spouse_medicare is True
        or spouse_military is True
        or spouse_other is True
        or line_6_yes is True
        or (line_8a_yes == "yes" and line_8b_no == "no")
        or line_9_yes == "yes"
    ):
        return no_value(
            evidence=[
                form_line_11,
                under_18_rule,
                mfj_rule,
                line_3_rule,
                line_8_rule,
                line_9_rule,
                line_11_intro,
                worksheet_prereq,
            ]
        )

    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status != "married_filing_jointly":
        return no_value(evidence=[form_line_11, mfj_rule])

    if spouse_part_year == "part_year":
        res_start = None
        res_end = None
        if is_full_year_resident is False:
            res_start = fact(
                context,
                "part_year_residency_start_date",
                type="date",
                label="Dates as Massachusetts resident from",
            )
            res_end = fact(
                context,
                "part_year_residency_end_date",
                type="date",
                label="Dates as Massachusetts resident to",
            )
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )
        else:
            is_deceased = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            date_of_death = (
                fact(context, "spouse.date_of_death", type="date", label="Spouse date of death")
                if is_deceased is True
                else None
            )

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_21", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_22", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_23", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_24", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_25", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_26", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_27", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_28", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_29", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_30", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_31", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_32", type="boolean")

        m1_applies = True
        m2_applies = True
        m3_applies = True
        m4_applies = True
        m5_applies = True
        m6_applies = True
        m7_applies = True
        m8_applies = True
        m9_applies = True
        m10_applies = True
        m11_applies = True
        m12_applies = True

        if spouse_dob is not None:
            if spouse_dob >= date("2007-01-01"):
                m1_applies = False
                m2_applies = False
                m3_applies = False
            if spouse_dob >= date("2007-02-01"):
                m4_applies = False
            if spouse_dob >= date("2007-03-01"):
                m5_applies = False
            if spouse_dob >= date("2007-04-01"):
                m6_applies = False
            if spouse_dob >= date("2007-05-01"):
                m7_applies = False
            if spouse_dob >= date("2007-06-01"):
                m8_applies = False
            if spouse_dob >= date("2007-07-01"):
                m9_applies = False
            if spouse_dob >= date("2007-08-01"):
                m10_applies = False
            if spouse_dob >= date("2007-09-01"):
                m11_applies = False
            if spouse_dob >= date("2007-10-01"):
                m12_applies = False

        if res_start is not None and res_start > date("2025-01-01"):
            m1_applies = False
            m2_applies = False
            m3_applies = False
            if res_start >= date("2025-02-01"):
                m4_applies = False
            if res_start >= date("2025-03-01"):
                m5_applies = False
            if res_start >= date("2025-04-01"):
                m6_applies = False
            if res_start >= date("2025-05-01"):
                m7_applies = False
            if res_start >= date("2025-06-01"):
                m8_applies = False
            if res_start >= date("2025-07-01"):
                m9_applies = False
            if res_start >= date("2025-08-01"):
                m10_applies = False
            if res_start >= date("2025-09-01"):
                m11_applies = False
            if res_start >= date("2025-10-01"):
                m12_applies = False

        if res_end is not None and res_end < date("2025-12-31"):
            if res_end < date("2025-01-31"):
                m1_applies = False
            if res_end < date("2025-02-28"):
                m2_applies = False
            if res_end < date("2025-03-31"):
                m3_applies = False
            if res_end < date("2025-04-30"):
                m4_applies = False
            if res_end < date("2025-05-31"):
                m5_applies = False
            if res_end < date("2025-06-30"):
                m6_applies = False
            if res_end < date("2025-07-31"):
                m7_applies = False
            if res_end < date("2025-08-31"):
                m8_applies = False
            if res_end < date("2025-09-30"):
                m9_applies = False
            if res_end < date("2025-10-31"):
                m10_applies = False
            if res_end < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        died_in_2025 = (
            is_deceased is True
            and date_of_death is not None
            and date("2025-01-01") <= date_of_death < date("2025-12-31")
        )
        if died_in_2025:
            if date_of_death < date("2025-01-31"):
                m1_applies = False
            if date_of_death < date("2025-02-28"):
                m2_applies = False
            if date_of_death < date("2025-03-31"):
                m3_applies = False
            if date_of_death < date("2025-04-30"):
                m4_applies = False
            if date_of_death < date("2025-05-31"):
                m5_applies = False
            if date_of_death < date("2025-06-30"):
                m6_applies = False
            if date_of_death < date("2025-07-31"):
                m7_applies = False
            if date_of_death < date("2025-08-31"):
                m8_applies = False
            if date_of_death < date("2025-09-30"):
                m9_applies = False
            if date_of_death < date("2025-10-31"):
                m10_applies = False
            if date_of_death < date("2025-11-30"):
                m11_applies = False
            m12_applies = False

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        current_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                current_gap = current_gap + 1
                if current_gap > max_gap:
                    max_gap = current_gap
            elif month_state == "covered":
                current_gap = 0

        if max_gap < 4:
            return no_value(
                evidence=[
                    form_line_11,
                    line_7_rule,
                    turning_18_rule,
                    part_year_in_rule,
                    part_year_out_rule,
                    deceased_rule,
                    line_11_intro,
                ]
            )

    family_size = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
    agi_is_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")

    if family_size is None or family_size <= 0:
        return no_value(evidence=[form_line_11, worksheet_steps])

    if agi_is_loss is True:
        effective_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[form_line_11, worksheet_steps])
        effective_agi = agi

    if family_size <= 8:
        if family_size == 1:
            size_key = "1"
        elif family_size == 2:
            size_key = "2"
        elif family_size == 3:
            size_key = "3"
        elif family_size == 4:
            size_key = "4"
        elif family_size == 5:
            size_key = "5"
        elif family_size == 6:
            size_key = "6"
        elif family_size == 7:
            size_key = "7"
        else:
            size_key = "8"
        threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=[size_key],
            type="money",
            column="income_500_fpl",
        )
    else:
        base_threshold = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["8"],
            type="money",
            column="income_500_fpl",
        )
        additional_amount = lookup(
            context,
            "ma.schedulehc.table_2",
            keys=["each_additional_over_8"],
            type="money",
            column="income_500_fpl",
        )
        if base_threshold is None or additional_amount is None:
            return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])
        threshold = base_threshold + additional_amount * (family_size - 8)

    if threshold is None:
        return no_value(evidence=[form_line_11, worksheet_steps, table_2_rows, table_2_note])

    if effective_agi > threshold:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_income, table_2_rows, table_2_note],
        )

    not_legally_residing = fact(
        context,
        "spouse_not_legally_residing_in_us_while_uninsured",
        type="boolean",
        label="Spouse not legally residing in the U.S. while uninsured in 2025",
        description="At any point during the period when your spouse was uninsured in 2025, was your spouse not legally residing in the U.S.?",
    )
    if not_legally_residing is True:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note],
        )

    employer_min_value_plan = fact(
        context,
        "spouse_employer_offered_affordable_min_value_individual_plan",
        type="boolean",
        label="Employer offered spouse individual plan costing less than 9.02% of household income meeting minimum value standards",
        description="At any point during the period when your spouse was uninsured in 2025, did an employer offer your spouse an individual plan that cost less than 9.02% of your household income and met minimum value standards?",
    )
    if employer_min_value_plan is True:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note],
        )

    denied_subsidized = fact(
        context,
        "spouse_denied_subsidized_coverage_ineligible",
        type="boolean",
        label="Spouse denied MassHealth or Health Connector subsidized coverage as ineligible",
        description="At any point during the period when your spouse was uninsured in 2025, did your spouse apply for MassHealth or subsidized coverage through the Health Connector and get denied because of ineligibility for services?",
    )
    if denied_subsidized is True:
        return value(
            boolean(True),
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note],
        )

    if (
        not_legally_residing is None
        or employer_min_value_plan is None
        or denied_subsidized is None
    ):
        return no_value(
            evidence=[form_line_11, worksheet_steps, worksheet_no_disqualifying, table_2_rows, table_2_note]
        )

    return no_value(
        evidence=[form_line_11, worksheet_steps, worksheet_yes, table_2_rows, table_2_note]
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_13",
    type="boolean",
    mode="calculated",
    provides="taxpayer_able_to_purchase_affordable_private_insurance_yes",
)
def taxpayer_able_to_purchase_affordable_private_insurance_yes_schedule_hc(context):
    e_f12 = embedded("12. Were you able to purchase affordable private health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 12?")
    e_u18 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0004", "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.")
    e_l3 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0007", "If married filing jointly, you must respond for\nyourself and your spouse. If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.")
    e_l7 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.")
    e_sc = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.\nFor example, if your birthday is June 15, the man-\ndate applies on September 1. In this example, do\nnot count the months of January through August\nbe cause the mandate did not apply.\n\nPart-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts. For example, if you moved into\nMassachusetts on May 14, the mandate applies\non August 1. In this example, do not count the\nmonths of January through July because the man-\ndate did not apply.\n\nIf you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident. For example, if\nyou moved out of Massachusetts on July 10, the\nmandate applies up to June 30. In this example,\ndo not count the months of July through Decem-\nber because the mandate did not apply.\n\nDeceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive.")
    e_l8 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0013", "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.")
    e_l9 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0014", "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.")
    e_ws = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Complete the following worksheet only if you (and/or your spouse if married filing jointly) were deemed ineligible for government-subsidized health insurance,\nas determined in the Schedule HC Worksheet for line 11\n\nNote: If you answered Yes in line 6 of Schedule HC indicating that your income was at or below 150% of the Federal Poverty Level or you had three or fewer\nblank ovals in a row during the period that the mandate applied in line 7 of Schedule HC, the penalty does not apply to you Do not complete this worksheet\nSkip the remainder of Schedule HC and continue completing your return Be sure to enclose Schedule HC with your return\n\n1. Enter your federal adjusted gross income from U .S Form 1040, line 11a . . . . . . . . . . . . . . . . . . . .1\n\n2. Enter the monthly premium that corresponds with your county of residency, age (if married filing a joint return, use the\nage of the older spouse) and filing status from Table 4: Premiums on page HC-10 . . . . . . . . . . . . . . . .2\n\nGo to the table that corresponds to your county of residency and go to the row for your age range and then go to the column based on your filing status to\nfind the monthly premium amount\n\n3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet) and filing status from\nTable 3: Affordability on page HC-10 To find this amount, look at the row for your income range in col a of the\nappropriate table based on your filing status and go to col b to find the percentage . . . . . . . . . . . . . . . .3\n\n4. Multiply line 1 by line 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4\n\nNote: When you multiply by a percentage, move the decimal point two places to the left first For example, if your percentage is 7 .45%, multiply your income\nby 0 .0745\n\n5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you . . . . . . . . . . . . . . . .5\n\nIf line 2 is greater than line 5: you are deemed unable to afford health insurance that met Minimum Creditable Coverage and not subject to a penalty, and\nyou must fill in the No oval(s) in line 12 of Schedule HC and skip the remainder of Schedule HC and continue completing your tax return\n\nIf line 2 is less than or equal to line 5: you are deemed able to afford private health insurance that met Minimum Creditable Coverage, which you did not\nobtain; you are subject to a penalty and you must fill in the Yes oval(s) in line 12 of Schedule HC and go to the Health Care Penalty Worksheet on page HC-11")
    e_t4 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Region 1. Berkshire, Franklin, Hampden and Hampshire Counties\n\n                                                 b. Affordable Premium                                      Married Couple\n        a. Federal Adjusted Gross Income\n                                              as a percentage           Age           Individual      (no dependents)       Family\n        From                  To                    of income\n                                                                    0–30           $350            $699            $905\n       $     0              $22,590              0.00%\n                                                                    31–34          $374            $748            $956\n        $22,591               $30,120              2.90%\n                                                                    35–39          $384            $767            $976\n        $30,121               $37,650              4.20%\n                                                                    40–44          $411            $821            $1,029\n        $37,651               $45,180              5.00%\n                                                                    45–49          $469            $938            $1,146\n        $45,181               $52,710              7.45%\n                                                                    50–54          $545            $1,089           $1,298\n        $52,711               $60,240              7.60%\n                                                                    55+           $561            $1,121           $1,330\n        $60,241        —                8.00%\n\n                                                                  Region 2. Barnstable, Bristol, Essex, Middlesex, Norfolk, Plymouth,\n Married Filing Jointly with no dependents or Head of                        Suffolk and Worcester Counties\n Household/Married Filing Separately with one dependent\n                                                                                                        Married couple\n                                                 b. Affordable Premium        Age           Individual      (no dependents)       Family\n        a. Federal Adjusted Gross Income\n                                              as a percentage\n                                                                    0–30           $320            $639            $825\n        From                  To                    of income\n                                                                    31–34          $334            $668            $854\n       $     0              $30,660              0.00%\n                                                                    35–39          $343            $685            $871\n        $30,661               $40,880              4.30%\n                                                                    40–44          $367            $733            $920\n        $40,881               $51,100              6.20%\n                                                                    45–49          $419            $838            $1,024\n        $51,101               $61,320              7.40%\n                                                                    50–54          $487            $973            $1,159\n        $61,321               $71,540              7.45%\n                                                                    55+           $501            $1,002           $1,188\n        $71,541               $81,760              7.60%\n\n        $81,761        —                8.00%\n                                                                  Region 3. Dukes and Nantucket Counties")

    line_11_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_10", type="boolean")
    dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    full_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    part_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    no_mcc = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    other_cov = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    l6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    l8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_33", type="choice")
    l8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_38", type="choice")
    l9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_41", type="choice")

    if (
        line_11_no is not True
        or (dob is not None and dob >= date("2007-10-01"))
        or full_yr == "full_year"
        or (part_yr != "part_year" and no_mcc != "none")
        or medicare is True
        or military is True
        or other_cov is True
        or l6_yes is True
        or (l8a_yes == "yes" and l8b_no == "no")
        or l9_yes == "yes"
    ):
        return no_value(evidence=[e_f12, e_u18, e_l3, e_l8, e_l9, e_ws])

    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")

    if part_yr == "part_year":
        rs = None
        re = None
        if is_fyr is False:
            rs = fact(context, "part_year_residency_start_date", type="date", label="Dates as Massachusetts resident from")
            re = fact(context, "part_year_residency_end_date", type="date", label="Dates as Massachusetts resident to")
            is_dec = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            dod = fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death") if is_dec is True else None
        else:
            is_dec = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            dod = fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death") if is_dec is True else None

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_9", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_10", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_11", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_12", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_13", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_14", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_15", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_16", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_17", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_18", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_19", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_20", type="boolean")

        ec = re if (re is not None and re < date("2025-12-31")) else None
        if is_dec is True and dod is not None and date("2025-01-01") <= dod < date("2025-12-31"):
            ec = dod if (ec is None or dod < ec) else ec

        m1_applies = (dob is None or dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-01-31"))
        m2_applies = (dob is None or dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-02-28"))
        m3_applies = (dob is None or dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-03-31"))
        m4_applies = (dob is None or dob < date("2007-02-01")) and (rs is None or rs < date("2025-02-01")) and (ec is None or ec >= date("2025-04-30"))
        m5_applies = (dob is None or dob < date("2007-03-01")) and (rs is None or rs < date("2025-03-01")) and (ec is None or ec >= date("2025-05-31"))
        m6_applies = (dob is None or dob < date("2007-04-01")) and (rs is None or rs < date("2025-04-01")) and (ec is None or ec >= date("2025-06-30"))
        m7_applies = (dob is None or dob < date("2007-05-01")) and (rs is None or rs < date("2025-05-01")) and (ec is None or ec >= date("2025-07-31"))
        m8_applies = (dob is None or dob < date("2007-06-01")) and (rs is None or rs < date("2025-06-01")) and (ec is None or ec >= date("2025-08-31"))
        m9_applies = (dob is None or dob < date("2007-07-01")) and (rs is None or rs < date("2025-07-01")) and (ec is None or ec >= date("2025-09-30"))
        m10_applies = (dob is None or dob < date("2007-08-01")) and (rs is None or rs < date("2025-08-01")) and (ec is None or ec >= date("2025-10-31"))
        m11_applies = (dob is None or dob < date("2007-09-01")) and (rs is None or rs < date("2025-09-01")) and (ec is None or ec >= date("2025-11-30"))
        m12_applies = (dob is None or dob < date("2007-10-01")) and (rs is None or rs < date("2025-10-01")) and (ec is None)

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        cur_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                cur_gap = cur_gap + 1
                if cur_gap > max_gap:
                    max_gap = cur_gap
            elif month_state == "covered":
                cur_gap = 0
        if max_gap < 4:
            return no_value(evidence=[e_f12, e_l7, e_sc, e_ws])

    if is_fyr is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status is None:
        return no_value(evidence=[e_f12, e_ws])

    agi_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_loss is True:
        eff_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[e_f12, e_ws])
        eff_agi = agi

    f1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nr_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    dep_exemp = (nr_dep if nr_dep is not None else f1_dep) if is_fyr is False else (f1_dep if f1_dep is not None else nr_dep)

    if status == "single":
        hh_cat = "individual_or_mfs_no_dependents"
        cov_type = "individual"
    elif status == "married_filing_separately":
        eff_dep = dep_exemp if dep_exemp is not None else dollars(0)
        if eff_dep >= dollars(2000):
            hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            cov_type = "family"
        elif eff_dep > dollars(0):
            hh_cat = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            cov_type = "family"
        else:
            hh_cat = "individual_or_mfs_no_dependents"
            cov_type = "individual"
    elif status == "head_of_household":
        if dep_exemp is not None:
            two_plus = dep_exemp >= dollars(2000)
        else:
            fam_sz = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            two_plus = fam_sz is not None and fam_sz >= 3
        hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents" if two_plus else "mfj_no_dependents_or_hoh_mfs_one_dependent"
        cov_type = "family"
    else:
        if dep_exemp is not None:
            has_deps = dep_exemp > dollars(0)
        else:
            fam_sz = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            has_deps = fam_sz is not None and fam_sz >= 3
        hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents" if has_deps else "mfj_no_dependents_or_hoh_mfs_one_dependent"
        cov_type = "family" if has_deps else "married_couple"

    if status == "married_filing_jointly":
        sp_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
        if dob is not None and sp_dob is not None:
            eff_dob = dob if dob <= sp_dob else sp_dob
        elif dob is not None:
            eff_dob = dob
        else:
            eff_dob = sp_dob
    else:
        eff_dob = dob

    if eff_dob is None:
        return no_value(evidence=[e_f12, e_ws])

    if eff_dob <= date("1970-12-31"):
        age_key = whole_number(55)
    elif eff_dob <= date("1975-12-31"):
        age_key = whole_number(50)
    elif eff_dob <= date("1980-12-31"):
        age_key = whole_number(45)
    elif eff_dob <= date("1985-12-31"):
        age_key = whole_number(40)
    elif eff_dob <= date("1990-12-31"):
        age_key = whole_number(35)
    elif eff_dob <= date("1994-12-31"):
        age_key = whole_number(31)
    else:
        age_key = whole_number(30)

    if is_fyr is False:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")
    else:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")

    county = None
    if city is not None and state in ("MA", "ma", "Ma", "Massachusetts", "massachusetts", "MASSACHUSETTS"):
        county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=[city], type="text", column="county")
        if county is None and city == "Worcester":
            county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=["Worceste"], type="text", column="county")

    if county is None:
        county = choice(
            context,
            "taxpayer_massachusetts_county_of_residency",
            label="Massachusetts county of residency",
            description="Massachusetts county of residency in 2025 (used to determine Table 4 region for Schedule HC Worksheet for Line 12).",
            options={
                "Barnstable": "Barnstable",
                "Berkshire": "Berkshire",
                "Bristol": "Bristol",
                "Dukes": "Dukes",
                "Essex": "Essex",
                "Franklin": "Franklin",
                "Hampden": "Hampden",
                "Hampshire": "Hampshire",
                "Middlesex": "Middlesex",
                "Nantucket": "Nantucket",
                "Norfolk": "Norfolk",
                "Plymouth": "Plymouth",
                "Suffolk": "Suffolk",
                "Worcester": "Worcester",
            },
        )

    if county in ("Berkshire", "Franklin", "Hampden", "Hampshire", "berkshire", "franklin", "hampden", "hampshire"):
        region = "region_1"
    elif county in ("Barnstable", "Bristol", "Essex", "Middlesex", "Norfolk", "Plymouth", "Suffolk", "Worcester", "barnstable", "bristol", "essex", "middlesex", "norfolk", "plymouth", "suffolk", "worcester"):
        region = "region_2"
    elif county in ("Dukes", "Nantucket", "dukes", "nantucket"):
        region = "region_3"
    else:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_2 = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_4_premiums", hh_cat, dollars(0), region, age_key, cov_type], type="money", column="monthly_premium")
    agi_key = max(dollars(0), round_dollars(eff_agi))
    rate = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_3_affordability", hh_cat, agi_key, region, age_key, cov_type], type="rate", column="affordable_premium_rate")

    if line_2 is None or rate is None:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_4 = eff_agi * rate
    line_5 = line_4 / 12
    if line_2 <= line_5:
        return value(boolean(True), evidence=[e_f12, e_ws, e_t4])
    return no_value(evidence=[e_f12, e_ws, e_t4])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_14",
    type="boolean",
    mode="calculated",
    provides="taxpayer_able_to_purchase_affordable_private_insurance_no",
)
def taxpayer_able_to_purchase_affordable_private_insurance_no_schedule_hc(context):
    e_f12 = embedded("12. Were you able to purchase affordable private health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 12?")
    e_u18 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0004", "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.")
    e_l3 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0007", "If married filing jointly, you must respond for\nyourself and your spouse. If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.")
    e_l7 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.")
    e_sc = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.\nFor example, if your birthday is June 15, the man-\ndate applies on September 1. In this example, do\nnot count the months of January through August\nbe cause the mandate did not apply.\n\nPart-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts. For example, if you moved into\nMassachusetts on May 14, the mandate applies\non August 1. In this example, do not count the\nmonths of January through July because the man-\ndate did not apply.\n\nIf you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident. For example, if\nyou moved out of Massachusetts on July 10, the\nmandate applies up to June 30. In this example,\ndo not count the months of July through Decem-\nber because the mandate did not apply.\n\nDeceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive.")
    e_l8 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0013", "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.")
    e_l9 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0014", "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.")
    e_ws = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Complete the following worksheet only if you (and/or your spouse if married filing jointly) were deemed ineligible for government-subsidized health insurance,\nas determined in the Schedule HC Worksheet for line 11\n\nNote: If you answered Yes in line 6 of Schedule HC indicating that your income was at or below 150% of the Federal Poverty Level or you had three or fewer\nblank ovals in a row during the period that the mandate applied in line 7 of Schedule HC, the penalty does not apply to you Do not complete this worksheet\nSkip the remainder of Schedule HC and continue completing your return Be sure to enclose Schedule HC with your return\n\n1. Enter your federal adjusted gross income from U .S Form 1040, line 11a . . . . . . . . . . . . . . . . . . . .1\n\n2. Enter the monthly premium that corresponds with your county of residency, age (if married filing a joint return, use the\nage of the older spouse) and filing status from Table 4: Premiums on page HC-10 . . . . . . . . . . . . . . . .2\n\nGo to the table that corresponds to your county of residency and go to the row for your age range and then go to the column based on your filing status to\nfind the monthly premium amount\n\n3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet) and filing status from\nTable 3: Affordability on page HC-10 To find this amount, look at the row for your income range in col a of the\nappropriate table based on your filing status and go to col b to find the percentage . . . . . . . . . . . . . . . .3\n\n4. Multiply line 1 by line 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4\n\nNote: When you multiply by a percentage, move the decimal point two places to the left first For example, if your percentage is 7 .45%, multiply your income\nby 0 .0745\n\n5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you . . . . . . . . . . . . . . . .5\n\nIf line 2 is greater than line 5: you are deemed unable to afford health insurance that met Minimum Creditable Coverage and not subject to a penalty, and\nyou must fill in the No oval(s) in line 12 of Schedule HC and skip the remainder of Schedule HC and continue completing your tax return\n\nIf line 2 is less than or equal to line 5: you are deemed able to afford private health insurance that met Minimum Creditable Coverage, which you did not\nobtain; you are subject to a penalty and you must fill in the Yes oval(s) in line 12 of Schedule HC and go to the Health Care Penalty Worksheet on page HC-11")
    e_t4 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Region 1. Berkshire, Franklin, Hampden and Hampshire Counties\n\n                                                 b. Affordable Premium                                      Married Couple\n        a. Federal Adjusted Gross Income\n                                              as a percentage           Age           Individual      (no dependents)       Family\n        From                  To                    of income\n                                                                    0–30           $350            $699            $905\n       $     0              $22,590              0.00%\n                                                                    31–34          $374            $748            $956\n        $22,591               $30,120              2.90%\n                                                                    35–39          $384            $767            $976\n        $30,121               $37,650              4.20%\n                                                                    40–44          $411            $821            $1,029\n        $37,651               $45,180              5.00%\n                                                                    45–49          $469            $938            $1,146\n        $45,181               $52,710              7.45%\n                                                                    50–54          $545            $1,089           $1,298\n        $52,711               $60,240              7.60%\n                                                                    55+           $561            $1,121           $1,330\n        $60,241        —                8.00%\n\n                                                                  Region 2. Barnstable, Bristol, Essex, Middlesex, Norfolk, Plymouth,\n Married Filing Jointly with no dependents or Head of                        Suffolk and Worcester Counties\n Household/Married Filing Separately with one dependent\n                                                                                                        Married couple\n                                                 b. Affordable Premium        Age           Individual      (no dependents)       Family\n        a. Federal Adjusted Gross Income\n                                              as a percentage\n                                                                    0–30           $320            $639            $825\n        From                  To                    of income\n                                                                    31–34          $334            $668            $854\n       $     0              $30,660              0.00%\n                                                                    35–39          $343            $685            $871\n        $30,661               $40,880              4.30%\n                                                                    40–44          $367            $733            $920\n        $40,881               $51,100              6.20%\n                                                                    45–49          $419            $838            $1,024\n        $51,101               $61,320              7.40%\n                                                                    50–54          $487            $973            $1,159\n        $61,321               $71,540              7.45%\n                                                                    55+           $501            $1,002           $1,188\n        $71,541               $81,760              7.60%\n\n        $81,761        —                8.00%\n                                                                  Region 3. Dukes and Nantucket Counties")

    line_11_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_10", type="boolean")
    dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    full_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_10", type="choice")
    part_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_11", type="choice")
    no_mcc = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_12", type="choice")
    medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_20", type="boolean")
    military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_22", type="boolean")
    other_cov = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_24", type="boolean")
    l6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    l8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_33", type="choice")
    l8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_38", type="choice")
    l9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_41", type="choice")

    if (
        line_11_no is not True
        or (dob is not None and dob >= date("2007-10-01"))
        or full_yr == "full_year"
        or (part_yr != "part_year" and no_mcc != "none")
        or medicare is True
        or military is True
        or other_cov is True
        or l6_yes is True
        or (l8a_yes == "yes" and l8b_no == "no")
        or l9_yes == "yes"
    ):
        return no_value(evidence=[e_f12, e_u18, e_l3, e_l8, e_l9, e_ws])

    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")

    if part_yr == "part_year":
        rs = None
        re = None
        if is_fyr is False:
            rs = fact(context, "part_year_residency_start_date", type="date", label="Dates as Massachusetts resident from")
            re = fact(context, "part_year_residency_end_date", type="date", label="Dates as Massachusetts resident to")
            is_dec = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            dod = fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death") if is_dec is True else None
        else:
            is_dec = fact(context, "taxpayer.is_deceased", type="boolean", label="Taxpayer is deceased")
            dod = fact(context, "taxpayer.date_of_death", type="date", label="Taxpayer date of death") if is_dec is True else None

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_9", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_10", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_11", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_12", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_13", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_14", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_15", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_16", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_17", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_18", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_19", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_20", type="boolean")

        ec = re if (re is not None and re < date("2025-12-31")) else None
        if is_dec is True and dod is not None and date("2025-01-01") <= dod < date("2025-12-31"):
            ec = dod if (ec is None or dod < ec) else ec

        m1_applies = (dob is None or dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-01-31"))
        m2_applies = (dob is None or dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-02-28"))
        m3_applies = (dob is None or dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-03-31"))
        m4_applies = (dob is None or dob < date("2007-02-01")) and (rs is None or rs < date("2025-02-01")) and (ec is None or ec >= date("2025-04-30"))
        m5_applies = (dob is None or dob < date("2007-03-01")) and (rs is None or rs < date("2025-03-01")) and (ec is None or ec >= date("2025-05-31"))
        m6_applies = (dob is None or dob < date("2007-04-01")) and (rs is None or rs < date("2025-04-01")) and (ec is None or ec >= date("2025-06-30"))
        m7_applies = (dob is None or dob < date("2007-05-01")) and (rs is None or rs < date("2025-05-01")) and (ec is None or ec >= date("2025-07-31"))
        m8_applies = (dob is None or dob < date("2007-06-01")) and (rs is None or rs < date("2025-06-01")) and (ec is None or ec >= date("2025-08-31"))
        m9_applies = (dob is None or dob < date("2007-07-01")) and (rs is None or rs < date("2025-07-01")) and (ec is None or ec >= date("2025-09-30"))
        m10_applies = (dob is None or dob < date("2007-08-01")) and (rs is None or rs < date("2025-08-01")) and (ec is None or ec >= date("2025-10-31"))
        m11_applies = (dob is None or dob < date("2007-09-01")) and (rs is None or rs < date("2025-09-01")) and (ec is None or ec >= date("2025-11-30"))
        m12_applies = (dob is None or dob < date("2007-10-01")) and (rs is None or rs < date("2025-10-01")) and (ec is None)

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        cur_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                cur_gap = cur_gap + 1
                if cur_gap > max_gap:
                    max_gap = cur_gap
            elif month_state == "covered":
                cur_gap = 0
        if max_gap < 4:
            return no_value(evidence=[e_f12, e_l7, e_sc, e_ws])

    if is_fyr is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status is None:
        return no_value(evidence=[e_f12, e_ws])

    agi_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_loss is True:
        eff_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[e_f12, e_ws])
        eff_agi = agi

    f1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nr_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    dep_exemp = (nr_dep if nr_dep is not None else f1_dep) if is_fyr is False else (f1_dep if f1_dep is not None else nr_dep)

    if status == "single":
        hh_cat = "individual_or_mfs_no_dependents"
        cov_type = "individual"
    elif status == "married_filing_separately":
        eff_dep = dep_exemp if dep_exemp is not None else dollars(0)
        if eff_dep >= dollars(2000):
            hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents"
            cov_type = "family"
        elif eff_dep > dollars(0):
            hh_cat = "mfj_no_dependents_or_hoh_mfs_one_dependent"
            cov_type = "family"
        else:
            hh_cat = "individual_or_mfs_no_dependents"
            cov_type = "individual"
    elif status == "head_of_household":
        if dep_exemp is not None:
            two_plus = dep_exemp >= dollars(2000)
        else:
            fam_sz = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            two_plus = fam_sz is not None and fam_sz >= 3
        hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents" if two_plus else "mfj_no_dependents_or_hoh_mfs_one_dependent"
        cov_type = "family"
    else:
        if dep_exemp is not None:
            has_deps = dep_exemp > dollars(0)
        else:
            fam_sz = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
            has_deps = fam_sz is not None and fam_sz >= 3
        hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents" if has_deps else "mfj_no_dependents_or_hoh_mfs_one_dependent"
        cov_type = "family" if has_deps else "married_couple"

    if status == "married_filing_jointly":
        sp_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
        if dob is not None and sp_dob is not None:
            eff_dob = dob if dob <= sp_dob else sp_dob
        elif dob is not None:
            eff_dob = dob
        else:
            eff_dob = sp_dob
    else:
        eff_dob = dob

    if eff_dob is None:
        return no_value(evidence=[e_f12, e_ws])

    if eff_dob <= date("1970-12-31"):
        age_key = whole_number(55)
    elif eff_dob <= date("1975-12-31"):
        age_key = whole_number(50)
    elif eff_dob <= date("1980-12-31"):
        age_key = whole_number(45)
    elif eff_dob <= date("1985-12-31"):
        age_key = whole_number(40)
    elif eff_dob <= date("1990-12-31"):
        age_key = whole_number(35)
    elif eff_dob <= date("1994-12-31"):
        age_key = whole_number(31)
    else:
        age_key = whole_number(30)

    if is_fyr is False:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")
    else:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")

    county = None
    if city is not None and state in ("MA", "ma", "Ma", "Massachusetts", "massachusetts", "MASSACHUSETTS"):
        county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=[city], type="text", column="county")
        if county is None and city == "Worcester":
            county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=["Worceste"], type="text", column="county")

    if county is None:
        county = choice(
            context,
            "taxpayer_massachusetts_county_of_residency",
            label="Massachusetts county of residency",
            description="Massachusetts county of residency in 2025 (used to determine Table 4 region for Schedule HC Worksheet for Line 12).",
            options={
                "Barnstable": "Barnstable",
                "Berkshire": "Berkshire",
                "Bristol": "Bristol",
                "Dukes": "Dukes",
                "Essex": "Essex",
                "Franklin": "Franklin",
                "Hampden": "Hampden",
                "Hampshire": "Hampshire",
                "Middlesex": "Middlesex",
                "Nantucket": "Nantucket",
                "Norfolk": "Norfolk",
                "Plymouth": "Plymouth",
                "Suffolk": "Suffolk",
                "Worcester": "Worcester",
            },
        )

    if county in ("Berkshire", "Franklin", "Hampden", "Hampshire", "berkshire", "franklin", "hampden", "hampshire"):
        region = "region_1"
    elif county in ("Barnstable", "Bristol", "Essex", "Middlesex", "Norfolk", "Plymouth", "Suffolk", "Worcester", "barnstable", "bristol", "essex", "middlesex", "norfolk", "plymouth", "suffolk", "worcester"):
        region = "region_2"
    elif county in ("Dukes", "Nantucket", "dukes", "nantucket"):
        region = "region_3"
    else:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_2 = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_4_premiums", hh_cat, dollars(0), region, age_key, cov_type], type="money", column="monthly_premium")
    agi_key = max(dollars(0), round_dollars(eff_agi))
    rate = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_3_affordability", hh_cat, agi_key, region, age_key, cov_type], type="rate", column="affordable_premium_rate")

    if line_2 is None or rate is None:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_4 = eff_agi * rate
    line_5 = line_4 / 12
    if line_2 > line_5:
        return value(boolean(True), evidence=[e_f12, e_ws, e_t4])
    return no_value(evidence=[e_f12, e_ws, e_t4])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_15",
    type="boolean",
    mode="calculated",
    provides="spouse_able_to_purchase_affordable_private_insurance_yes",
)
def spouse_able_to_purchase_affordable_private_insurance_yes_schedule_hc(context):
    e_f12 = embedded("12. Was your spouse able to purchase affordable private health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 12?")
    e_u18 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0004", "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.")
    e_l3 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0007", "If married filing jointly, you must respond for\nyourself and your spouse. If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.")
    e_l7 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.")
    e_sc = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.\nFor example, if your birthday is June 15, the man-\ndate applies on September 1. In this example, do\nnot count the months of January through August\nbe cause the mandate did not apply.\n\nPart-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts. For example, if you moved into\nMassachusetts on May 14, the mandate applies\non August 1. In this example, do not count the\nmonths of January through July because the man-\ndate did not apply.\n\nIf you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident. For example, if\nyou moved out of Massachusetts on July 10, the\nmandate applies up to June 30. In this example,\ndo not count the months of July through Decem-\nber because the mandate did not apply.\n\nDeceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive.")
    e_l8 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0013", "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.")
    e_l9 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0014", "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.")
    e_ws = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Complete the following worksheet only if you (and/or your spouse if married filing jointly) were deemed ineligible for government-subsidized health insurance,\nas determined in the Schedule HC Worksheet for line 11\n\nNote: If you answered Yes in line 6 of Schedule HC indicating that your income was at or below 150% of the Federal Poverty Level or you had three or fewer\nblank ovals in a row during the period that the mandate applied in line 7 of Schedule HC, the penalty does not apply to you Do not complete this worksheet\nSkip the remainder of Schedule HC and continue completing your return Be sure to enclose Schedule HC with your return\n\n1. Enter your federal adjusted gross income from U .S Form 1040, line 11a . . . . . . . . . . . . . . . . . . . .1\n\n2. Enter the monthly premium that corresponds with your county of residency, age (if married filing a joint return, use the\nage of the older spouse) and filing status from Table 4: Premiums on page HC-10 . . . . . . . . . . . . . . . .2\n\nGo to the table that corresponds to your county of residency and go to the row for your age range and then go to the column based on your filing status to\nfind the monthly premium amount\n\n3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet) and filing status from\nTable 3: Affordability on page HC-10 To find this amount, look at the row for your income range in col a of the\nappropriate table based on your filing status and go to col b to find the percentage . . . . . . . . . . . . . . . .3\n\n4. Multiply line 1 by line 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4\n\nNote: When you multiply by a percentage, move the decimal point two places to the left first For example, if your percentage is 7 .45%, multiply your income\nby 0 .0745\n\n5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you . . . . . . . . . . . . . . . .5\n\nIf line 2 is greater than line 5: you are deemed unable to afford health insurance that met Minimum Creditable Coverage and not subject to a penalty, and\nyou must fill in the No oval(s) in line 12 of Schedule HC and skip the remainder of Schedule HC and continue completing your tax return\n\nIf line 2 is less than or equal to line 5: you are deemed able to afford private health insurance that met Minimum Creditable Coverage, which you did not\nobtain; you are subject to a penalty and you must fill in the Yes oval(s) in line 12 of Schedule HC and go to the Health Care Penalty Worksheet on page HC-11")
    e_t4 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Region 1. Berkshire, Franklin, Hampden and Hampshire Counties\n\n                                                 b. Affordable Premium                                      Married Couple\n        a. Federal Adjusted Gross Income\n                                              as a percentage           Age           Individual      (no dependents)       Family\n        From                  To                    of income\n                                                                    0–30           $350            $699            $905\n       $     0              $22,590              0.00%\n                                                                    31–34          $374            $748            $956\n        $22,591               $30,120              2.90%\n                                                                    35–39          $384            $767            $976\n        $30,121               $37,650              4.20%\n                                                                    40–44          $411            $821            $1,029\n        $37,651               $45,180              5.00%\n                                                                    45–49          $469            $938            $1,146\n        $45,181               $52,710              7.45%\n                                                                    50–54          $545            $1,089           $1,298\n        $52,711               $60,240              7.60%\n                                                                    55+           $561            $1,121           $1,330\n        $60,241        —                8.00%\n\n                                                                  Region 2. Barnstable, Bristol, Essex, Middlesex, Norfolk, Plymouth,\n Married Filing Jointly with no dependents or Head of                        Suffolk and Worcester Counties\n Household/Married Filing Separately with one dependent\n                                                                                                        Married couple\n                                                 b. Affordable Premium        Age           Individual      (no dependents)       Family\n        a. Federal Adjusted Gross Income\n                                              as a percentage\n                                                                    0–30           $320            $639            $825\n        From                  To                    of income\n                                                                    31–34          $334            $668            $854\n       $     0              $30,660              0.00%\n                                                                    35–39          $343            $685            $871\n        $30,661               $40,880              4.30%\n                                                                    40–44          $367            $733            $920\n        $40,881               $51,100              6.20%\n                                                                    45–49          $419            $838            $1,024\n        $51,101               $61,320              7.40%\n                                                                    50–54          $487            $973            $1,159\n        $61,321               $71,540              7.45%\n                                                                    55+           $501            $1,002           $1,188\n        $71,541               $81,760              7.60%\n\n        $81,761        —                8.00%\n                                                                  Region 3. Dukes and Nantucket Counties")

    line_11_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_12", type="boolean")
    sp_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    full_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    part_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    no_mcc = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    other_cov = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")
    l6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    l8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_35", type="choice")
    l8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_40", type="choice")
    l9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_43", type="choice")

    if (
        line_11_no is not True
        or (sp_dob is not None and sp_dob >= date("2007-10-01"))
        or full_yr == "full_year"
        or (part_yr != "part_year" and no_mcc != "none")
        or medicare is True
        or military is True
        or other_cov is True
        or l6_yes is True
        or (l8a_yes == "yes" and l8b_no == "no")
        or l9_yes == "yes"
    ):
        return no_value(evidence=[e_f12, e_u18, e_l3, e_l8, e_l9, e_ws])

    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")
    if is_fyr is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status != "married_filing_jointly":
        return no_value(evidence=[e_f12, e_l3])

    if part_yr == "part_year":
        rs = None
        re = None
        if is_fyr is False:
            rs = fact(context, "part_year_residency_start_date", type="date", label="Dates as Massachusetts resident from")
            re = fact(context, "part_year_residency_end_date", type="date", label="Dates as Massachusetts resident to")
            is_dec = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            dod = fact(context, "spouse.date_of_death", type="date", label="Spouse date of death") if is_dec is True else None
        else:
            is_dec = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            dod = fact(context, "spouse.date_of_death", type="date", label="Spouse date of death") if is_dec is True else None

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_21", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_22", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_23", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_24", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_25", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_26", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_27", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_28", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_29", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_30", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_31", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_32", type="boolean")

        ec = re if (re is not None and re < date("2025-12-31")) else None
        if is_dec is True and dod is not None and date("2025-01-01") <= dod < date("2025-12-31"):
            ec = dod if (ec is None or dod < ec) else ec

        m1_applies = (sp_dob is None or sp_dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-01-31"))
        m2_applies = (sp_dob is None or sp_dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-02-28"))
        m3_applies = (sp_dob is None or sp_dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-03-31"))
        m4_applies = (sp_dob is None or sp_dob < date("2007-02-01")) and (rs is None or rs < date("2025-02-01")) and (ec is None or ec >= date("2025-04-30"))
        m5_applies = (sp_dob is None or sp_dob < date("2007-03-01")) and (rs is None or rs < date("2025-03-01")) and (ec is None or ec >= date("2025-05-31"))
        m6_applies = (sp_dob is None or sp_dob < date("2007-04-01")) and (rs is None or rs < date("2025-04-01")) and (ec is None or ec >= date("2025-06-30"))
        m7_applies = (sp_dob is None or sp_dob < date("2007-05-01")) and (rs is None or rs < date("2025-05-01")) and (ec is None or ec >= date("2025-07-31"))
        m8_applies = (sp_dob is None or sp_dob < date("2007-06-01")) and (rs is None or rs < date("2025-06-01")) and (ec is None or ec >= date("2025-08-31"))
        m9_applies = (sp_dob is None or sp_dob < date("2007-07-01")) and (rs is None or rs < date("2025-07-01")) and (ec is None or ec >= date("2025-09-30"))
        m10_applies = (sp_dob is None or sp_dob < date("2007-08-01")) and (rs is None or rs < date("2025-08-01")) and (ec is None or ec >= date("2025-10-31"))
        m11_applies = (sp_dob is None or sp_dob < date("2007-09-01")) and (rs is None or rs < date("2025-09-01")) and (ec is None or ec >= date("2025-11-30"))
        m12_applies = (sp_dob is None or sp_dob < date("2007-10-01")) and (rs is None or rs < date("2025-10-01")) and (ec is None)

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        cur_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                cur_gap = cur_gap + 1
                if cur_gap > max_gap:
                    max_gap = cur_gap
            elif month_state == "covered":
                cur_gap = 0
        if max_gap < 4:
            return no_value(evidence=[e_f12, e_l7, e_sc, e_ws])

    agi_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_loss is True:
        eff_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[e_f12, e_ws])
        eff_agi = agi

    f1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nr_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    dep_exemp = (nr_dep if nr_dep is not None else f1_dep) if is_fyr is False else (f1_dep if f1_dep is not None else nr_dep)

    if dep_exemp is not None:
        has_deps = dep_exemp > dollars(0)
    else:
        fam_sz = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
        has_deps = fam_sz is not None and fam_sz >= 3

    hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents" if has_deps else "mfj_no_dependents_or_hoh_mfs_one_dependent"
    cov_type = "family" if has_deps else "married_couple"

    tp_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    if tp_dob is not None and sp_dob is not None:
        eff_dob = tp_dob if tp_dob <= sp_dob else sp_dob
    elif sp_dob is not None:
        eff_dob = sp_dob
    else:
        eff_dob = tp_dob

    if eff_dob is None:
        return no_value(evidence=[e_f12, e_ws])

    if eff_dob <= date("1970-12-31"):
        age_key = whole_number(55)
    elif eff_dob <= date("1975-12-31"):
        age_key = whole_number(50)
    elif eff_dob <= date("1980-12-31"):
        age_key = whole_number(45)
    elif eff_dob <= date("1985-12-31"):
        age_key = whole_number(40)
    elif eff_dob <= date("1990-12-31"):
        age_key = whole_number(35)
    elif eff_dob <= date("1994-12-31"):
        age_key = whole_number(31)
    else:
        age_key = whole_number(30)

    if is_fyr is False:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")
    else:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")

    county = None
    if city is not None and state in ("MA", "ma", "Ma", "Massachusetts", "massachusetts", "MASSACHUSETTS"):
        county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=[city], type="text", column="county")
        if county is None and city == "Worcester":
            county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=["Worceste"], type="text", column="county")

    if county is None:
        county = choice(
            context,
            "taxpayer_massachusetts_county_of_residency",
            label="Massachusetts county of residency",
            description="Massachusetts county of residency in 2025 (used to determine Table 4 region for Schedule HC Worksheet for Line 12).",
            options={
                "Barnstable": "Barnstable",
                "Berkshire": "Berkshire",
                "Bristol": "Bristol",
                "Dukes": "Dukes",
                "Essex": "Essex",
                "Franklin": "Franklin",
                "Hampden": "Hampden",
                "Hampshire": "Hampshire",
                "Middlesex": "Middlesex",
                "Nantucket": "Nantucket",
                "Norfolk": "Norfolk",
                "Plymouth": "Plymouth",
                "Suffolk": "Suffolk",
                "Worcester": "Worcester",
            },
        )

    if county in ("Berkshire", "Franklin", "Hampden", "Hampshire", "berkshire", "franklin", "hampden", "hampshire"):
        region = "region_1"
    elif county in ("Barnstable", "Bristol", "Essex", "Middlesex", "Norfolk", "Plymouth", "Suffolk", "Worcester", "barnstable", "bristol", "essex", "middlesex", "norfolk", "plymouth", "suffolk", "worcester"):
        region = "region_2"
    elif county in ("Dukes", "Nantucket", "dukes", "nantucket"):
        region = "region_3"
    else:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_2 = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_4_premiums", hh_cat, dollars(0), region, age_key, cov_type], type="money", column="monthly_premium")
    agi_key = max(dollars(0), round_dollars(eff_agi))
    rate = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_3_affordability", hh_cat, agi_key, region, age_key, cov_type], type="rate", column="affordable_premium_rate")

    if line_2 is None or rate is None:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_4 = eff_agi * rate
    line_5 = line_4 / 12
    if line_2 <= line_5:
        return value(boolean(True), evidence=[e_f12, e_ws, e_t4])
    return no_value(evidence=[e_f12, e_ws, e_t4])


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_16",
    type="boolean",
    mode="calculated",
    provides="spouse_able_to_purchase_affordable_private_insurance_no",
)
def spouse_able_to_purchase_affordable_private_insurance_no_schedule_hc(context):
    e_f12 = embedded("12. Was your spouse able to purchase affordable private health insurance that met the minimum creditable coverage requirements as determined by completing the Schedule HC Worksheet for line 12?")
    e_u18 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0004", "Taxpayers\nwith a date of birth on or after October 1, 2007\nshould only complete line 1 of Schedule HC be-\ncause they are not subject to a penalty.")
    e_l3 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0007", "If married filing jointly, you must respond for\nyourself and your spouse. If you (or your spouse,\nif married filing jointly) had Full-Year or Part-Year\nMCC, go to line 4. If you (or your spouse, if mar-\nried filing jointly) had No MCC/None, go to line 6.")
    e_l7 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "If you have four or more consecutive months ei-\nther with no insurance or insurance that did not\nmeet MCC requirements (four or more blank ovals\nin a row), go to line 8a. Otherwise, you are not\nsubject to a penalty.")
    e_sc = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0012", "Turning 18. If you turned 18 during 2025, the\nmandate to maintain and obtain health insurance\napplies to you beginning on the first day of the\nthird month following the month of your birthday.\nFor example, if your birthday is June 15, the man-\ndate applies on September 1. In this example, do\nnot count the months of January through August\nbe cause the mandate did not apply.\n\nPart-year residents. If you moved into Massa-\nchusetts during 2025, the mandate to obtain and\nmaintain health insurance applies to you begin-\nning on the first day of the third month following\nthe month you became domiciled in (a resident of)\nMassachusetts. For example, if you moved into\nMassachusetts on May 14, the mandate applies\non August 1. In this example, do not count the\nmonths of January through July because the man-\ndate did not apply.\n\nIf you moved out of Massachusetts during 2025,\nthe mandate to obtain and maintain health insur-\nance applies to you up until the last day of the last\nfull month you were a resident. For example, if\nyou moved out of Massachusetts on July 10, the\nmandate applies up to June 30. In this example,\ndo not count the months of July through Decem-\nber because the mandate did not apply.\n\nDeceased taxpayer. If a taxpayer died during\n2025, the mandate to obtain and maintain health\ninsurance applies to the deceased taxpayer up\nuntil the last day of the last full month the tax-\npayer was alive.")
    e_l8 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0013", "If you (and your spouse if married filing jointly)\nanswer Yes on line 8a and No on line 8b, the pen-\nalty does not apply to you.")
    e_l9 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0014", "If you have a “Certificate of Exemption” issued\nby the Massachusetts Health Connector for the\n2025 tax year, a penalty does not apply to you.")
    e_ws = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Complete the following worksheet only if you (and/or your spouse if married filing jointly) were deemed ineligible for government-subsidized health insurance,\nas determined in the Schedule HC Worksheet for line 11\n\nNote: If you answered Yes in line 6 of Schedule HC indicating that your income was at or below 150% of the Federal Poverty Level or you had three or fewer\nblank ovals in a row during the period that the mandate applied in line 7 of Schedule HC, the penalty does not apply to you Do not complete this worksheet\nSkip the remainder of Schedule HC and continue completing your return Be sure to enclose Schedule HC with your return\n\n1. Enter your federal adjusted gross income from U .S Form 1040, line 11a . . . . . . . . . . . . . . . . . . . .1\n\n2. Enter the monthly premium that corresponds with your county of residency, age (if married filing a joint return, use the\nage of the older spouse) and filing status from Table 4: Premiums on page HC-10 . . . . . . . . . . . . . . . .2\n\nGo to the table that corresponds to your county of residency and go to the row for your age range and then go to the column based on your filing status to\nfind the monthly premium amount\n\n3. Enter the affordable premium as a percentage of income that corresponds with your income range (from line 1 of worksheet) and filing status from\nTable 3: Affordability on page HC-10 To find this amount, look at the row for your income range in col a of the\nappropriate table based on your filing status and go to col b to find the percentage . . . . . . . . . . . . . . . .3\n\n4. Multiply line 1 by line 3 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .4\n\nNote: When you multiply by a percentage, move the decimal point two places to the left first For example, if your percentage is 7 .45%, multiply your income\nby 0 .0745\n\n5. Divide line 4 by 12 to calculate the monthly premium considered affordable to you . . . . . . . . . . . . . . . .5\n\nIf line 2 is greater than line 5: you are deemed unable to afford health insurance that met Minimum Creditable Coverage and not subject to a penalty, and\nyou must fill in the No oval(s) in line 12 of Schedule HC and skip the remainder of Schedule HC and continue completing your tax return\n\nIf line 2 is less than or equal to line 5: you are deemed able to afford private health insurance that met Minimum Creditable Coverage, which you did not\nobtain; you are subject to a penalty and you must fill in the Yes oval(s) in line 12 of Schedule HC and go to the Health Care Penalty Worksheet on page HC-11")
    e_t4 = instruction("ma.source_documents.2025_schedule_hc_instructions.section_0025", "Region 1. Berkshire, Franklin, Hampden and Hampshire Counties\n\n                                                 b. Affordable Premium                                      Married Couple\n        a. Federal Adjusted Gross Income\n                                              as a percentage           Age           Individual      (no dependents)       Family\n        From                  To                    of income\n                                                                    0–30           $350            $699            $905\n       $     0              $22,590              0.00%\n                                                                    31–34          $374            $748            $956\n        $22,591               $30,120              2.90%\n                                                                    35–39          $384            $767            $976\n        $30,121               $37,650              4.20%\n                                                                    40–44          $411            $821            $1,029\n        $37,651               $45,180              5.00%\n                                                                    45–49          $469            $938            $1,146\n        $45,181               $52,710              7.45%\n                                                                    50–54          $545            $1,089           $1,298\n        $52,711               $60,240              7.60%\n                                                                    55+           $561            $1,121           $1,330\n        $60,241        —                8.00%\n\n                                                                  Region 2. Barnstable, Bristol, Essex, Middlesex, Norfolk, Plymouth,\n Married Filing Jointly with no dependents or Head of                        Suffolk and Worcester Counties\n Household/Married Filing Separately with one dependent\n                                                                                                        Married couple\n                                                 b. Affordable Premium        Age           Individual      (no dependents)       Family\n        a. Federal Adjusted Gross Income\n                                              as a percentage\n                                                                    0–30           $320            $639            $825\n        From                  To                    of income\n                                                                    31–34          $334            $668            $854\n       $     0              $30,660              0.00%\n                                                                    35–39          $343            $685            $871\n        $30,661               $40,880              4.30%\n                                                                    40–44          $367            $733            $920\n        $40,881               $51,100              6.20%\n                                                                    45–49          $419            $838            $1,024\n        $51,101               $61,320              7.40%\n                                                                    50–54          $487            $973            $1,159\n        $61,321               $71,540              7.45%\n                                                                    55+           $501            $1,002           $1,188\n        $71,541               $81,760              7.60%\n\n        $81,761        —                8.00%\n                                                                  Region 3. Dukes and Nantucket Counties")

    line_11_no = field(context, "ma.source_documents.2025_schedule_hc.page_4.field_12", type="boolean")
    sp_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_6", type="date")
    full_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_13", type="choice")
    part_yr = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_14", type="choice")
    no_mcc = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_15", type="choice")
    medicare = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_21", type="boolean")
    military = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_23", type="boolean")
    other_cov = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_25", type="boolean")
    l6_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_7", type="boolean")
    l8a_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_35", type="choice")
    l8b_no = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_40", type="choice")
    l9_yes = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_43", type="choice")

    if (
        line_11_no is not True
        or (sp_dob is not None and sp_dob >= date("2007-10-01"))
        or full_yr == "full_year"
        or (part_yr != "part_year" and no_mcc != "none")
        or medicare is True
        or military is True
        or other_cov is True
        or l6_yes is True
        or (l8a_yes == "yes" and l8b_no == "no")
        or l9_yes == "yes"
    ):
        return no_value(evidence=[e_f12, e_u18, e_l3, e_l8, e_l9, e_ws])

    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")
    if is_fyr is False:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    else:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
            },
        )
    if status != "married_filing_jointly":
        return no_value(evidence=[e_f12, e_l3])

    if part_yr == "part_year":
        rs = None
        re = None
        if is_fyr is False:
            rs = fact(context, "part_year_residency_start_date", type="date", label="Dates as Massachusetts resident from")
            re = fact(context, "part_year_residency_end_date", type="date", label="Dates as Massachusetts resident to")
            is_dec = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            dod = fact(context, "spouse.date_of_death", type="date", label="Spouse date of death") if is_dec is True else None
        else:
            is_dec = fact(context, "spouse.is_deceased", type="boolean", label="Spouse is deceased")
            dod = fact(context, "spouse.date_of_death", type="date", label="Spouse date of death") if is_dec is True else None

        m1 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_21", type="boolean")
        m2 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_22", type="boolean")
        m3 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_23", type="boolean")
        m4 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_24", type="boolean")
        m5 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_25", type="boolean")
        m6 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_26", type="boolean")
        m7 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_27", type="boolean")
        m8 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_28", type="boolean")
        m9 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_29", type="boolean")
        m10 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_30", type="boolean")
        m11 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_31", type="boolean")
        m12 = field(context, "ma.source_documents.2025_schedule_hc.page_3.field_32", type="boolean")

        ec = re if (re is not None and re < date("2025-12-31")) else None
        if is_dec is True and dod is not None and date("2025-01-01") <= dod < date("2025-12-31"):
            ec = dod if (ec is None or dod < ec) else ec

        m1_applies = (sp_dob is None or sp_dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-01-31"))
        m2_applies = (sp_dob is None or sp_dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-02-28"))
        m3_applies = (sp_dob is None or sp_dob < date("2007-01-01")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-03-31"))
        m4_applies = (sp_dob is None or sp_dob < date("2007-02-01")) and (rs is None or rs < date("2025-02-01")) and (ec is None or ec >= date("2025-04-30"))
        m5_applies = (sp_dob is None or sp_dob < date("2007-03-01")) and (rs is None or rs < date("2025-03-01")) and (ec is None or ec >= date("2025-05-31"))
        m6_applies = (sp_dob is None or sp_dob < date("2007-04-01")) and (rs is None or rs < date("2025-04-01")) and (ec is None or ec >= date("2025-06-30"))
        m7_applies = (sp_dob is None or sp_dob < date("2007-05-01")) and (rs is None or rs < date("2025-05-01")) and (ec is None or ec >= date("2025-07-31"))
        m8_applies = (sp_dob is None or sp_dob < date("2007-06-01")) and (rs is None or rs < date("2025-06-01")) and (ec is None or ec >= date("2025-08-31"))
        m9_applies = (sp_dob is None or sp_dob < date("2007-07-01")) and (rs is None or rs < date("2025-07-01")) and (ec is None or ec >= date("2025-09-30"))
        m10_applies = (sp_dob is None or sp_dob < date("2007-08-01")) and (rs is None or rs < date("2025-08-01")) and (ec is None or ec >= date("2025-10-31"))
        m11_applies = (sp_dob is None or sp_dob < date("2007-09-01")) and (rs is None or rs < date("2025-09-01")) and (ec is None or ec >= date("2025-11-30"))
        m12_applies = (sp_dob is None or sp_dob < date("2007-10-01")) and (rs is None or rs < date("2025-10-01")) and (ec is None)

        s1 = "skip" if not m1_applies else ("covered" if m1 is True else "uncovered")
        s2 = "skip" if not m2_applies else ("covered" if m2 is True else "uncovered")
        s3 = "skip" if not m3_applies else ("covered" if m3 is True else "uncovered")
        s4 = "skip" if not m4_applies else ("covered" if m4 is True else "uncovered")
        s5 = "skip" if not m5_applies else ("covered" if m5 is True else "uncovered")
        s6 = "skip" if not m6_applies else ("covered" if m6 is True else "uncovered")
        s7 = "skip" if not m7_applies else ("covered" if m7 is True else "uncovered")
        s8 = "skip" if not m8_applies else ("covered" if m8 is True else "uncovered")
        s9 = "skip" if not m9_applies else ("covered" if m9 is True else "uncovered")
        s10 = "skip" if not m10_applies else ("covered" if m10 is True else "uncovered")
        s11 = "skip" if not m11_applies else ("covered" if m11 is True else "uncovered")
        s12 = "skip" if not m12_applies else ("covered" if m12 is True else "uncovered")

        cur_gap = 0
        max_gap = 0
        for month_state in (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12):
            if month_state == "uncovered":
                cur_gap = cur_gap + 1
                if cur_gap > max_gap:
                    max_gap = cur_gap
            elif month_state == "covered":
                cur_gap = 0
        if max_gap < 4:
            return no_value(evidence=[e_f12, e_l7, e_sc, e_ws])

    agi_loss = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_8", type="boolean")
    agi = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_9", type="money")
    if agi_loss is True:
        eff_agi = dollars(0) if agi is None else dollars(0) - abs(agi)
    else:
        if agi is None:
            return no_value(evidence=[e_f12, e_ws])
        eff_agi = agi

    f1_dep = semantic_value(context, "return.exemptions.dependents", type="money")
    nr_dep = semantic_value(context, "dependent_exemption_amount", type="money")
    dep_exemp = (nr_dep if nr_dep is not None else f1_dep) if is_fyr is False else (f1_dep if f1_dep is not None else nr_dep)

    if dep_exemp is not None:
        has_deps = dep_exemp > dollars(0)
    else:
        fam_sz = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_7", type="whole_number")
        has_deps = fam_sz is not None and fam_sz >= 3

    hh_cat = "mfj_with_dependents_or_hoh_mfs_two_plus_dependents" if has_deps else "mfj_no_dependents_or_hoh_mfs_one_dependent"
    cov_type = "family" if has_deps else "married_couple"

    tp_dob = field(context, "ma.source_documents.2025_schedule_hc.page_1.field_5", type="date")
    if tp_dob is not None and sp_dob is not None:
        eff_dob = tp_dob if tp_dob <= sp_dob else sp_dob
    elif sp_dob is not None:
        eff_dob = sp_dob
    else:
        eff_dob = tp_dob

    if eff_dob is None:
        return no_value(evidence=[e_f12, e_ws])

    if eff_dob <= date("1970-12-31"):
        age_key = whole_number(55)
    elif eff_dob <= date("1975-12-31"):
        age_key = whole_number(50)
    elif eff_dob <= date("1980-12-31"):
        age_key = whole_number(45)
    elif eff_dob <= date("1985-12-31"):
        age_key = whole_number(40)
    elif eff_dob <= date("1990-12-31"):
        age_key = whole_number(35)
    elif eff_dob <= date("1994-12-31"):
        age_key = whole_number(31)
    else:
        age_key = whole_number(30)

    if is_fyr is False:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")
    else:
        city = fact(context, "taxpayer_address_city", type="text", label="City/Town")
        state = fact(context, "taxpayer_address_state", type="text", label="State")

    county = None
    if city is not None and state in ("MA", "ma", "Ma", "Massachusetts", "massachusetts", "MASSACHUSETTS"):
        county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=[city], type="text", column="county")
        if county is None and city == "Worcester":
            county = lookup(context, "ma.schedulehc.counties_by_municipality", keys=["Worceste"], type="text", column="county")

    if county is None:
        county = choice(
            context,
            "taxpayer_massachusetts_county_of_residency",
            label="Massachusetts county of residency",
            description="Massachusetts county of residency in 2025 (used to determine Table 4 region for Schedule HC Worksheet for Line 12).",
            options={
                "Barnstable": "Barnstable",
                "Berkshire": "Berkshire",
                "Bristol": "Bristol",
                "Dukes": "Dukes",
                "Essex": "Essex",
                "Franklin": "Franklin",
                "Hampden": "Hampden",
                "Hampshire": "Hampshire",
                "Middlesex": "Middlesex",
                "Nantucket": "Nantucket",
                "Norfolk": "Norfolk",
                "Plymouth": "Plymouth",
                "Suffolk": "Suffolk",
                "Worcester": "Worcester",
            },
        )

    if county in ("Berkshire", "Franklin", "Hampden", "Hampshire", "berkshire", "franklin", "hampden", "hampshire"):
        region = "region_1"
    elif county in ("Barnstable", "Bristol", "Essex", "Middlesex", "Norfolk", "Plymouth", "Suffolk", "Worcester", "barnstable", "bristol", "essex", "middlesex", "norfolk", "plymouth", "suffolk", "worcester"):
        region = "region_2"
    elif county in ("Dukes", "Nantucket", "dukes", "nantucket"):
        region = "region_3"
    else:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_2 = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_4_premiums", hh_cat, dollars(0), region, age_key, cov_type], type="money", column="monthly_premium")
    agi_key = max(dollars(0), round_dollars(eff_agi))
    rate = lookup(context, "ma.schedulehc.tables_3_and_4", keys=["table_3_affordability", hh_cat, agi_key, region, age_key, cov_type], type="rate", column="affordable_premium_rate")

    if line_2 is None or rate is None:
        return no_value(evidence=[e_f12, e_ws, e_t4])

    line_4 = eff_agi * rate
    line_5 = line_4 / 12
    if line_2 > line_5:
        return value(boolean(True), evidence=[e_f12, e_ws, e_t4])
    return no_value(evidence=[e_f12, e_ws, e_t4])

@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_17",
    type="boolean",
    mode="user_entry",
)
def taxpayer_appeal_penalty_schedule_hc(context):
    appeal = fact(
        context,
        "taxpayer_appeal_penalty",
        type="boolean",
        label="Taxpayer wishes to appeal the health care penalty",
        description="Indicate whether you wish to appeal the health care penalty and authorize DOR to share this tax return, including Schedule HC, with the Massachusetts Health Connector for purposes of deciding this appeal.",
    )
    return value(
        appeal,
        evidence=[
            embedded(
                "You: I wish to appeal the penalty. I authorize DOR to share this tax return including this schedule with the Massachusetts Health Connector for\npurposes of deciding this appeal."
            ),
            instruction(
                "ma.source_documents.2025_schedule_hc_instructions.section_0017",
                "To appeal, you must fill in the oval for you (and\nyour spouse, if applicable) on Schedule HC, Ap\u00ad\npeals Section that authorizes DOR to share infor\u00ad\nmation in your tax return, including Schedule HC,\nwith the Massachusetts Health Connector, the in\u00ad\ndependent state body that will hear the appeal.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_hc.page_4.field_18",
    type="boolean",
    mode="user_entry",
)
def spouse_appeal_penalty_schedule_hc(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
        },
    )
    if status != "married_filing_jointly":
        return no_value()
    appeal = fact(
        context,
        "spouse_appeal_penalty",
        type="boolean",
        label="Spouse wishes to appeal the health care penalty",
        description="Indicate whether your spouse wishes to appeal the health care penalty and authorizes DOR to share this tax return, including Schedule HC, with the Massachusetts Health Connector for purposes of deciding this appeal.",
    )
    return value(
        appeal,
        evidence=[
            embedded(
                "Spouse: I wish to appeal the penalty. I authorize DOR to share this tax return including this schedule with the Massachusetts Health Connector for\npurposes of deciding this appeal."
            ),
            instruction(
                "ma.source_documents.2025_schedule_hc_instructions.section_0017",
                "To appeal, you must fill in the oval for you (and\nyour spouse, if applicable) on Schedule HC, Ap\u00ad\npeals Section that authorizes DOR to share infor\u00ad\nmation in your tax return, including Schedule HC,\nwith the Massachusetts Health Connector, the in\u00ad\ndependent state body that will hear the appeal.",
            ),
        ],
    )
