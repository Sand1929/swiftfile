@field_rule(target="ma.source_documents.2025_schedule_hc_cs.page_1.field_1", type="text", mode="copied")
def schedule_hc_cs_taxpayer_first_name(context):
    ev = embedded("FIRST NAME")
    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")
    if is_fyr is True:
        first_name = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    elif is_fyr is False:
        first_name = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    else:
        return no_value(evidence=[ev])
    if first_name is None:
        return no_value(evidence=[ev])
    return value(first_name, evidence=[ev])

@field_rule(target="ma.source_documents.2025_schedule_hc_cs.page_1.field_2", type="text", mode="copied")
def schedule_hc_cs_taxpayer_middle_initial(context):
    ev = embedded("M.I.")
    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")
    if is_fyr is True:
        middle_initial = fact(context, "taxpayer.name.middle_initial", type="text", label="Taxpayer's middle initial")
    elif is_fyr is False:
        middle_initial = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    else:
        return no_value(evidence=[ev])
    if middle_initial is None:
        return no_value(evidence=[ev])
    return value(middle_initial, evidence=[ev])

@field_rule(target="ma.source_documents.2025_schedule_hc_cs.page_1.field_3", type="text", mode="copied")
def schedule_hc_cs_taxpayer_last_name(context):
    ev = embedded("LAST NAME")
    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")
    if is_fyr is True:
        last_name = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    elif is_fyr is False:
        last_name = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    else:
        return no_value(evidence=[ev])
    if last_name is None:
        return no_value(evidence=[ev])
    return value(last_name, evidence=[ev])

@field_rule(target="ma.source_documents.2025_schedule_hc_cs.page_1.field_4", type="text", mode="copied")
def schedule_hc_cs_taxpayer_ssn(context):
    ev = embedded("SOCIAL SECURITY NUMBER")
    is_fyr = fact(context, "taxpayer.is_full_year_resident", type="boolean", label="Were you a full-year resident of Massachusetts?")
    if is_fyr is True:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    elif is_fyr is False:
        ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    else:
        return no_value(evidence=[ev])
    if ssn is None:
        return no_value(evidence=[ev])
    return value(ssn, evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_5",
    type="text",
    mode="user_entry"
)
def schedule_hc_cs_taxpayer_third_insurance_company_name(context):
    company_name = fact(
        context,
        "taxpayer_third_health_insurance_company_name",
        type="text",
        label="Name of third insurance company or administrator"
    )
    return value(
        company_name,
        evidence=[embedded("3. NAME OF THIRD INSURANCE COMPANY OR ADMINISTRATOR IF NECESSARY (from box 1 of Form MA 1099-HC)")]
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_6",
    type="text",
    mode="user_entry"
)
def schedule_hc_cs_taxpayer_third_subscriber_number(context):
    subscriber_number = fact(
        context,
        "taxpayer_third_health_insurance_subscriber_number",
        type="text",
        label="Taxpayer's third insurance subscriber number"
    )
    return value(
        subscriber_number,
        evidence=[embedded("SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card.")]
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_7",
    type="text",
    mode="user_entry"
)
def schedule_hc_cs_taxpayer_fourth_insurance_company_name(context):
    company_name = fact(
        context,
        "taxpayer_fourth_health_insurance_company_name",
        type="text",
        label="Name of fourth insurance company or administrator"
    )
    return value(
        company_name,
        evidence=[embedded("4. NAME OF FOURTH INSURANCE COMPANY OR ADMINISTRATOR IF NECESSARY (from box 1 of Form MA 1099-HC)")]
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_8",
    type="text",
    mode="user_entry"
)
def schedule_hc_cs_taxpayer_fourth_subscriber_number(context):
    subscriber_number = fact(
        context,
        "taxpayer_fourth_health_insurance_subscriber_number",
        type="text",
        label="Taxpayer's fourth insurance subscriber number"
    )
    return value(
        subscriber_number,
        evidence=[embedded("SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card.")]
    )

@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_9",
    type="text",
    mode="user_entry",
)
def schedule_hc_cs_spouse_third_insurance_company_name(context):
    field_evidence = embedded(
        "3. NAME OF THIRD INSURANCE COMPANY OR ADMINISTRATOR IF NECESSARY FOR SPOUSE (from box 1 of Form MA 1099-HC)"
    )
    mfj_evidence = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "If you (and/or your spouse if married filing jointly)",
    )
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Full-year Massachusetts resident",
        description="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is True:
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
    elif is_full_year_resident is False:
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
        return no_value(evidence=[mfj_evidence, field_evidence])
    if status != "married_filing_jointly":
        return no_value(evidence=[mfj_evidence, field_evidence])
    company_name = fact(
        context,
        "spouse_third_health_insurance_company_name",
        type="text",
        label="Name of spouse's third insurance company or administrator",
    )
    return value(company_name, evidence=[field_evidence, mfj_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_10",
    type="text",
    mode="user_entry",
)
def schedule_hc_cs_spouse_third_subscriber_number(context):
    field_evidence = embedded(
        "SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card."
    )
    mfj_evidence = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "If you (and/or your spouse if married filing jointly)",
    )
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Full-year Massachusetts resident",
        description="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is True:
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
    elif is_full_year_resident is False:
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
        return no_value(evidence=[mfj_evidence, field_evidence])
    if status != "married_filing_jointly":
        return no_value(evidence=[mfj_evidence, field_evidence])
    subscriber_number = fact(
        context,
        "spouse_third_health_insurance_subscriber_number",
        type="text",
        label="Spouse's third insurance subscriber number",
    )
    return value(subscriber_number, evidence=[field_evidence, mfj_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_11",
    type="text",
    mode="user_entry",
)
def schedule_hc_cs_spouse_fourth_insurance_company_name(context):
    field_evidence = embedded(
        "4. NAME OF FOURTH INSURANCE COMPANY OR ADMINISTRATOR IF NECESSARY FOR SPOUSE (from box 1 of Form MA 1099-HC)"
    )
    mfj_evidence = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "If you (and/or your spouse if married filing jointly)",
    )
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Full-year Massachusetts resident",
        description="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is True:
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
    elif is_full_year_resident is False:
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
        return no_value(evidence=[mfj_evidence, field_evidence])
    if status != "married_filing_jointly":
        return no_value(evidence=[mfj_evidence, field_evidence])
    company_name = fact(
        context,
        "spouse_fourth_health_insurance_company_name",
        type="text",
        label="Name of spouse's fourth insurance company or administrator",
    )
    return value(company_name, evidence=[field_evidence, mfj_evidence])


@field_rule(
    target="ma.source_documents.2025_schedule_hc_cs.page_1.field_12",
    type="text",
    mode="user_entry",
)
def schedule_hc_cs_spouse_fourth_subscriber_number(context):
    field_evidence = embedded(
        "SUBSCRIBER NUMBER (from Form MA 1099-HC) Note: If you were not issued Form MA 1099-HC, enter the Identification number from your health insurance card."
    )
    mfj_evidence = instruction(
        "ma.source_documents.2025_schedule_hc_instructions.section_0001",
        "If you (and/or your spouse if married filing jointly)",
    )
    is_full_year_resident = fact(
        context,
        "taxpayer.is_full_year_resident",
        type="boolean",
        label="Full-year Massachusetts resident",
        description="Were you a full-year resident of Massachusetts?",
    )
    if is_full_year_resident is True:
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
    elif is_full_year_resident is False:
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
        return no_value(evidence=[mfj_evidence, field_evidence])
    if status != "married_filing_jointly":
        return no_value(evidence=[mfj_evidence, field_evidence])
    subscriber_number = fact(
        context,
        "spouse_fourth_health_insurance_subscriber_number",
        type="text",
        label="Spouse's fourth insurance subscriber number",
    )
    return value(subscriber_number, evidence=[field_evidence, mfj_evidence])
