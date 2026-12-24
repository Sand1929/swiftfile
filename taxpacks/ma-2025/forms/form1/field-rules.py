@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer's first name",
    )
    return value(first_name, evidence=[embedded("TAXPAYER’S FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer.name.middle_initial",
        type="text",
        label="Taxpayer's middle initial",
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_3",
    type="text",
    mode="user_entry",
)
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(ssn, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_5",
    type="text",
    mode="user_entry",
)
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse.name.first",
        type="text",
        label="Spouse's first name",
    )
    return value(first_name, evidence=[embedded("SPOUSE’S FIRST NAME")])

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_6",
    type="text",
    mode="user_entry",
)
def spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse.name.middle_initial",
        type="text",
        label="Spouse's middle initial",
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_7",
    type="text",
    mode="user_entry",
)
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse.name.last",
        type="text",
        label="Spouse's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_8",
    type="text",
    mode="user_entry",
)
def spouse_ssn(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security number",
    )
    return value(ssn, evidence=[embedded("SPOUSE’S SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_9",
    type="text",
    mode="user_entry",
)
def taxpayer_street_address(context):
    street = fact(
        context,
        "taxpayer_address_street",
        type="text",
        label="Taxpayer's mailing address",
    )
    return value(
        street,
        evidence=[
            embedded(
                "MAILING ADDRESS (no. & street; apt./suite/postal box). If you have a foreign address, also complete line below"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_10",
    type="text",
    mode="user_entry",
)
def taxpayer_city(context):
    city = fact(
        context,
        "taxpayer_address_city",
        type="text",
        label="Taxpayer's city or town",
    )
    return value(city, evidence=[embedded("CITY/TOWN")])

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_11",
    type="text",
    mode="user_entry",
)
def taxpayer_state(context):
    state = fact(
        context,
        "taxpayer_address_state",
        type="text",
        label="Taxpayer's state",
    )
    return value(state, evidence=[embedded("STATE")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_12",
    type="text",
    mode="user_entry",
)
def taxpayer_zip(context):
    zip_code = fact(
        context,
        "taxpayer_address_zip",
        type="text",
        label="Taxpayer's ZIP code",
    )
    return value(zip_code, evidence=[embedded("ZIP")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_13",
    type="text",
    mode="user_entry",
)
def taxpayer_foreign_province(context):
    foreign_province = fact(
        context,
        "taxpayer.address.foreign_province",
        type="text",
        label="Taxpayer's foreign province, state, or county",
    )
    return value(
        foreign_province,
        evidence=[embedded("FOREIGN PROVINCE/STATE/COUNTY")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_14",
    type="text",
    mode="user_entry",
)
def taxpayer_foreign_country(context):
    foreign_country = fact(
        context,
        "taxpayer.address.foreign_country",
        type="text",
        label="Taxpayer's foreign country (or country code)",
    )
    return value(
        foreign_country,
        evidence=[embedded("FOREIGN COUNTRY (OR COUNTRY CODE)")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_15",
    type="text",
    mode="user_entry",
)
def taxpayer_foreign_postal_code(context):
    foreign_postal_code = fact(
        context,
        "taxpayer.address.foreign_postal_code",
        type="text",
        label="Taxpayer's foreign postal code",
    )
    return value(
        foreign_postal_code,
        evidence=[embedded("FOREIGN POSTAL CODE")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_16",
    type="boolean",
    mode="user_entry",
)
def is_amended_return(context):
    is_amended = fact(
        context,
        "return.is_amended",
        type="boolean",
        label="Amended return",
    )
    return value(is_amended, evidence=[embedded("Amended return")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_17",
    type="boolean",
    mode="user_entry",
)
def is_amended_other_jurisdiction_change(context):
    ev = embedded("Other jurisdiction change (enter date of change)")
    amended = field(context, "ma.source_documents.2025_form_1.page_1.field_16", type="boolean")
    if amended is not True:
        return no_value(evidence=[ev])
    other_jurisdiction_change = fact(
        context,
        "return.is_amended_other_jurisdiction_change",
        type="boolean",
        label="Other jurisdiction change (enter date of change)",
    )
    return value(other_jurisdiction_change, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_18",
    type="date",
    mode="user_entry",
)
def other_jurisdiction_change_date(context):
    ev = embedded("Other jurisdiction change (enter date of change) M M D D Y Y Y Y")
    amended = field(context, "ma.source_documents.2025_form_1.page_1.field_16", type="boolean")
    other_juris = field(context, "ma.source_documents.2025_form_1.page_1.field_17", type="boolean")
    if amended is not True or other_juris is not True:
        return no_value(evidence=[ev])
    change_date = fact(
        context,
        "return.other_jurisdiction_change_date",
        type="date",
        label="Other jurisdiction change date",
    )
    return value(change_date, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_19",
    type="boolean",
    mode="user_entry",
)
def is_amended_federal(context):
    ev = embedded("Federal amendment")
    amended = field(context, "ma.source_documents.2025_form_1.page_1.field_16", type="boolean")
    if amended is not True:
        return no_value(evidence=[ev])
    federal_amendment = fact(
        context,
        "return.is_amended_federal",
        type="boolean",
        label="Federal amendment",
    )
    return value(federal_amendment, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_20",
    type="boolean",
    mode="user_entry",
)
def is_amended_bba_partnership_audit(context):
    ev = embedded("Amended return due to IRS BBA Partnership Audit")
    amended = field(context, "ma.source_documents.2025_form_1.page_1.field_16", type="boolean")
    if amended is not True:
        return no_value(evidence=[ev])
    bba_audit = fact(
        context,
        "return.is_amended_bba_partnership_audit",
        type="boolean",
        label="Amended return due to IRS BBA Partnership Audit",
    )
    return value(bba_audit, evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_21",
    type="boolean",
    mode="user_entry",
)
def taxpayer_state_election_campaign_fund_contribution(context):
    contribute = fact(
        context,
        "taxpayer.state_election_campaign_fund_contribution",
        type="boolean",
        label="Taxpayer $1 contribution to State Election Campaign Fund",
        description="Whether you voluntarily contribute $1 to the State Election Campaign Fund (this contribution will not change your tax or reduce your refund).",
    )
    return value(
        contribute,
        evidence=[
            embedded(
                "State Election Campaign Fund (this contribution will not change your tax or reduce your refund)"
            ),
            embedded("$1 Taxpayer"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0056",
                "You, and your spouse if filing jointly, may volun\u00ad\ntarily contribute $1 each to the State Election Cam\u00ad\npaign Fund.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def spouse_state_election_campaign_fund_contribution(context):
    married_filing_jointly = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    form_text = embedded(
        "State Election Campaign Fund (this contribution will not change your tax or reduce your refund)"
    )
    spouse_label = embedded("$1 Spouse . . . . . . . . . . . . . Total $")
    instructions = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0056",
        "You, and your spouse if filing jointly, may volun\u00ad\ntarily contribute $1 each to the State Election Cam\u00ad\npaign Fund.",
    )
    if married_filing_jointly != "married_filing_jointly":
        return no_value(evidence=[form_text, spouse_label, instructions])
    contribute = fact(
        context,
        "spouse.state_election_campaign_fund_contribution",
        type="boolean",
        label="Spouse $1 contribution to State Election Campaign Fund",
        description="Whether your spouse voluntarily contributes $1 to the State Election Campaign Fund (this contribution will not change your tax or reduce your refund).",
    )
    return value(contribute, evidence=[form_text, spouse_label, instructions])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_23",
    type="money",
    mode="calculated",
    provides="return.state_election_campaign_fund_total",
)
def state_election_campaign_fund_total(context):
    taxpayer_contribution = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_21",
        type="boolean",
    )
    spouse_contribution = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_22",
        type="boolean",
    )
    married_filing_jointly = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    total = dollars(0)
    if taxpayer_contribution:
        total = total + dollars(1)
    if married_filing_jointly == "married_filing_jointly" and spouse_contribution:
        total = total + dollars(1)
    return value(
        total,
        evidence=[
            embedded(
                "State Election Campaign Fund (this contribution will not change your tax or reduce your refund) $1 Taxpayer $1 Spouse Total $"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0056",
                "You, and your spouse if filing jointly, may volun\u00ad\ntarily contribute $1 each to the State Election Cam\u00ad\npaign Fund.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_qualifying_veteran(context):
    is_veteran = fact(
        context,
        "taxpayer.is_qualifying_veteran",
        type="boolean",
        label="Taxpayer is a qualifying veteran of U.S. armed services",
        description="Whether you are a veteran who served in active service in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle, or Sinai Peninsula, were discharged under honorable conditions, and were domiciled in Massachusetts for six months immediately prior to entry.",
    )
    return value(
        is_veteran,
        evidence=[
            embedded(
                "Fill in if veteran of U.S. armed services who served in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle or Sinai Peninsula. Taxpayer Spouse"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0057",
                "Fill in the appropriate oval(s) for you, and/or your\nspouse if married filing a joint return, if you are a\nveteran who served in the Armed Forces of the\nUnited States in active service as part of Operation\nEnduring Freedom, Operation Iraqi Freedom, Op\u00ad\neration Noble Eagle or Operation Sinai Peninsula\nand were discharged under honorable conditions\nand were domiciled for six months in Massachu\u00ad\nsetts immediately prior to entry into the Armed\nForces.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_25",
    type="boolean",
    mode="user_entry",
)
def spouse_is_qualifying_veteran(context):
    married_filing_jointly = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    form_text = embedded(
        "Fill in if veteran of U.S. armed services who served in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle or Sinai Peninsula. Taxpayer Spouse"
    )
    instructions = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0057",
        "Fill in the appropriate oval(s) for you, and/or your\nspouse if married filing a joint return, if you are a\nveteran who served in the Armed Forces of the\nUnited States in active service as part of Operation\nEnduring Freedom, Operation Iraqi Freedom, Op\u00ad\neration Noble Eagle or Operation Sinai Peninsula\nand were discharged under honorable conditions\nand were domiciled for six months in Massachu\u00ad\nsetts immediately prior to entry into the Armed\nForces.",
    )
    if married_filing_jointly != "married_filing_jointly":
        return no_value(evidence=[form_text, instructions])
    is_veteran = fact(
        context,
        "spouse.is_qualifying_veteran",
        type="boolean",
        label="Spouse is a qualifying veteran of U.S. armed services",
        description="Whether your spouse is a veteran who served in active service in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle, or Sinai Peninsula, was discharged under honorable conditions, and was domiciled in Massachusetts for six months immediately prior to entry.",
    )
    return value(is_veteran, evidence=[form_text, instructions])

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_26",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_deceased(context):
    is_deceased = fact(
        context,
        "taxpayer.is_deceased",
        type="boolean",
        label="Taxpayer is deceased",
    )
    return value(
        is_deceased,
        evidence=[embedded("Fill in oval(s) if taxpayer(s) is deceased.")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_27",
    type="date",
    mode="user_entry",
)
def taxpayer_date_of_death(context):
    ev = embedded("Taxpayer (date of death) M M D D Y Y Y Y")
    is_dec = field(context, "ma.source_documents.2025_form_1.page_1.field_26", type="boolean")
    if is_dec is not True:
        return no_value(evidence=[ev])
    date_of_death = fact(
        context,
        "taxpayer.date_of_death",
        type="date",
        label="Taxpayer date of death",
    )
    return value(date_of_death, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_28",
    type="boolean",
    mode="user_entry",
)
def spouse_is_deceased(context):
    is_deceased = fact(
        context,
        "spouse.is_deceased",
        type="boolean",
        label="Spouse is deceased",
    )
    return value(
        is_deceased,
        evidence=[embedded("Fill in oval(s) if taxpayer(s) is deceased.")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_29",
    type="date",
    mode="user_entry",
)
def spouse_date_of_death(context):
    ev = embedded("Spouse (date of death)")
    is_dec = field(context, "ma.source_documents.2025_form_1.page_1.field_28", type="boolean")
    if is_dec is not True:
        return no_value(evidence=[ev])
    date_of_death = fact(
        context,
        "spouse.date_of_death",
        type="date",
        label="Spouse date of death",
    )
    return value(date_of_death, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_30",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_under_age_18(context):
    is_under_18 = fact(
        context,
        "taxpayer.is_under_age_18",
        type="boolean",
        label="Taxpayer is under age 18",
    )
    return value(
        is_under_18,
        evidence=[embedded("Fill in if under age 18. See instructions")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_31",
    type="boolean",
    mode="user_entry",
)
def spouse_is_under_age_18(context):
    is_under_18 = fact(
        context,
        "spouse.is_under_age_18",
        type="boolean",
        label="Spouse is under age 18",
    )
    return value(
        is_under_18,
        evidence=[embedded("Fill in if under age 18. See instructions")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_32",
    type="boolean",
    mode="user_entry",
)
def taxpayer_has_name_changed(context):
    has_changed = fact(
        context,
        "taxpayer.has_name_changed",
        type="boolean",
        label="Taxpayer name has changed",
    )
    return value(
        has_changed,
        evidence=[embedded("Fill in if name has changed. See instructions")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_33",
    type="boolean",
    mode="user_entry",
)
def spouse_has_name_changed(context):
    has_changed = fact(
        context,
        "spouse.has_name_changed",
        type="boolean",
        label="Spouse name has changed",
    )
    return value(
        has_changed,
        evidence=[embedded("Fill in if name has changed. See instructions")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_34",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_noncustodial_parent(context):
    is_noncustodial = fact(
        context,
        "taxpayer.is_noncustodial_parent",
        type="boolean",
        label="Taxpayer is a noncustodial parent",
    )
    return value(
        is_noncustodial,
        evidence=[embedded("Fill in if noncustodial parent.")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_35",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_custodial_parent_released_claim_to_exemption(context):
    released_claim = fact(
        context,
        "taxpayer.is_custodial_parent_released_claim_to_exemption",
        type="boolean",
        label="Custodial parent who has released claim to exemption for child(ren)",
    )
    return value(
        released_claim,
        evidence=[
            embedded(
                "Fill in if you are a custodial parent who has released claim to exemption for child(ren)"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_36",
    type="boolean",
    mode="user_entry",
)
def is_filing_schedule_tds(context):
    filing_tds = fact(
        context,
        "return.is_filing_schedule_tds",
        type="boolean",
        label="Filing Schedule TDS",
    )
    return value(
        filing_tds,
        evidence=[embedded("Filing Schedule TDS")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_37",
    type="boolean",
    mode="user_entry",
)
def is_filing_schedule_fci(context):
    filing_fci = fact(
        context,
        "return.is_filing_schedule_fci",
        type="boolean",
        label="Filing Schedule FCI",
    )
    return value(
        filing_fci,
        evidence=[embedded("Filing Schedule FCI")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_38",
    type="boolean",
    mode="user_entry",
)
def is_reporting_digital_assets(context):
    reporting_assets = fact(
        context,
        "return.is_reporting_digital_assets",
        type="boolean",
        label="Reporting digital assets",
    )
    return value(
        reporting_assets,
        evidence=[embedded("Reporting digital assets (see instructions)")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_39",
    type="boolean",
    mode="user_entry",
)
def federal_total_income_is_loss(context):
    is_loss = fact(
        context,
        "return.federal_total_income_is_loss",
        type="boolean",
        label="Total federal income is a loss",
    )
    return value(
        is_loss,
        evidence=[embedded("IF A LOSS, MARK AN X IN BOX")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_40",
    type="money",
    mode="user_entry",
)
def federal_total_income(context):
    income = fact(
        context,
        "return.federal_total_income",
        type="money",
        label="Total federal income",
    )
    return value(
        income,
        evidence=[embedded("(from U.S. Form 1040, line 9)")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_41",
    type="boolean",
    mode="user_entry",
)
def federal_agi_is_loss(context):
    is_loss = fact(
        context,
        "return.federal_agi_is_loss",
        type="boolean",
        label="Total federal adjusted gross income is a loss",
    )
    return value(
        is_loss,
        evidence=[embedded("IF A LOSS, MARK AN X IN BOX")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_42",
    type="money",
    mode="user_entry",
)
def federal_agi(context):
    agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Total federal adjusted gross income",
    )
    return value(
        agi,
        evidence=[embedded("(from U.S. Form 1040, line 11a)")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_43",
    type="boolean",
    mode="user_entry",
)
def filing_status_differs_from_federal(context):
    differs = fact(
        context,
        "return.filing_status_differs_from_federal",
        type="boolean",
        label="Filing status differs from federal return",
    )
    return value(
        differs,
        evidence=[
            embedded(
                "Fill in if not using same fling status on the federal return"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_44",
    type="choice",
    mode="choice",
)
def filing_status_single(context):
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
    if status == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_45",
    type="choice",
    mode="choice",
)
def filing_status_married_filing_jointly(context):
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
    if status == "married_filing_jointly":
        return value(
            "married_filing_jointly",
            evidence=[embedded("Married fling jointly")],
        )
    return no_value(evidence=[embedded("Married fling jointly")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_46",
    type="choice",
    mode="choice",
)
def filing_status_married_filing_separately(context):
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
    if status == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[embedded("Married fling separately")],
        )
    return no_value(evidence=[embedded("Married fling separately")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_47",
    type="boolean",
    mode="user_entry",
)
def is_mfs_joint_filing_exemption_under_8000(context):
    ev = embedded(
        "Fill in if joint fling exemption for spouses with Massachusetts gross income under $8,000"
    )
    is_mfs = field(context, "ma.source_documents.2025_form_1.page_1.field_46", type="choice")
    if is_mfs != "married_filing_separately":
        return no_value(evidence=[ev])
    exemption = fact(
        context,
        "return.is_mfs_joint_filing_exemption_under_8000",
        type="boolean",
        label="Joint filing exemption for spouses with Massachusetts gross income under $8,000",
    )
    return value(exemption, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_48",
    type="boolean",
    mode="user_entry",
)
def spouse_is_nonresident_alien(context):
    ev = embedded("NRA")
    is_mfs = field(context, "ma.source_documents.2025_form_1.page_1.field_46", type="choice")
    if is_mfs != "married_filing_separately":
        return no_value(evidence=[ev])
    is_nra = fact(
        context,
        "spouse.is_nonresident_alien",
        type="boolean",
        label="Spouse is a nonresident alien without an SSN or ITIN",
    )
    return value(is_nra, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_49",
    type="choice",
    mode="choice",
)
def filing_status_head_of_household(context):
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
    if status == "head_of_household":
        return value(
            "head_of_household",
            evidence=[embedded("Head of household")],
        )
    return no_value(evidence=[embedded("Head of household")])

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_50",
    type="money",
    mode="calculated",
    provides="return.exemptions.personal",
)
def personal_exemptions(context):
    is_single = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_44",
        type="choice",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    is_hoh = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_49",
        type="choice",
    )
    source = embedded(
        "a. Personal exemptions. Single/Married fling separately ($4,400), Head of household ($6,800), Married fling jointly ($8,800) 2a"
    )
    if is_single == "single" or is_mfs == "married_filing_separately":
        return value(dollars(4400), evidence=[source])
    if is_hoh == "head_of_household":
        return value(dollars(6800), evidence=[source])
    if is_mfj == "married_filing_jointly":
        return value(dollars(8800), evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_51",
    type="whole_number",
    mode="user_entry",
)
def dependents_count(context):
    count = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Number of dependents",
    )
    return value(
        count,
        evidence=[
            embedded(
                "b. Number of dependents (do not include yourself or your spouse). Enclose Schedule DI .Total"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_52",
    type="money",
    mode="calculated",
    provides="return.exemptions.dependents",
)
def dependents_exemption_amount(context):
    count = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_51",
        type="whole_number",
    )
    source = embedded(
        "b. Number of dependents (do not include yourself or your spouse). Enclose Schedule DI .Total × $1,000 = 2b"
    )
    if count is None:
        return no_value(evidence=[source])
    return value(count * dollars(1000), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_53",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_age_65_or_over(context):
    is_age_65 = fact(
        context,
        "taxpayer.is_age_65_or_over",
        type="boolean",
        label="Taxpayer was age 65 or over before 2026",
    )
    if is_age_65 is None:
        dob = fact(context, "taxpayer_date_of_birth", type="date", label="Taxpayer date of birth")
        if dob is not None:
            is_age_65 = dob <= date("1961-01-01")
    return value(
        is_age_65,
        evidence=[embedded("c. Age 65 or over before 2026 You")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_54",
    type="boolean",
    mode="user_entry",
)
def spouse_is_age_65_or_over(context):
    ev = embedded("c. Age 65 or over before 2026 You Spouse")
    is_mfj = field(context, "ma.source_documents.2025_form_1.page_1.field_45", type="choice")
    if is_mfj != "married_filing_jointly":
        return no_value(evidence=[ev])
    is_age_65 = fact(
        context,
        "spouse.is_age_65_or_over",
        type="boolean",
        label="Spouse was age 65 or over before 2026",
    )
    if is_age_65 is None:
        dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse date of birth")
        if dob is not None:
            is_age_65 = dob <= date("1961-01-01")
    return value(is_age_65, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_55",
    type="whole_number",
    mode="calculated",
    provides="return.exemptions.age_65_or_over_count",
)
def age_65_or_over_exemptions_count(context):
    taxpayer_age_65 = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_53",
        type="boolean",
    )
    spouse_age_65 = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_54",
        type="boolean",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    source_you = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0071",
        "You are allowed an additional $700 exemption if\nyou were age 65 or over before January 1, 2026.",
    )
    source_spouse = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0071",
        "If\nyour spouse was age 65 or over and you are filing\na joint return, you may also claim a $700",
    )
    source_box = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0071",
        "Fill in the appropriate oval(s)\nand enter the total number of persons age 65 or\nover in the small box.",
    )
    count = whole_number(0)
    if taxpayer_age_65:
        count = count + whole_number(1)
    if spouse_age_65 and is_mfj == "married_filing_jointly":
        count = count + whole_number(1)
    if count > whole_number(0):
        return value(count, evidence=[source_you, source_spouse, source_box])
    return no_value(evidence=[source_you, source_spouse, source_box])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_56",
    type="money",
    mode="calculated",
    provides="return.exemptions.age_65_or_over",
)
def age_65_or_over_exemption_amount(context):
    count = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_55",
        type="whole_number",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0071",
        "Multiply that total by $700\nand enter the total in line 2c.",
    )
    if count is None:
        return no_value(evidence=[source])
    return value(count * dollars(700), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_57",
    type="boolean",
    mode="user_entry",
)
def taxpayer_is_blind(context):
    is_blind = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Taxpayer is legally blind",
    )
    return value(is_blind, evidence=[embedded("d. Blindness You")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_58",
    type="boolean",
    mode="user_entry",
)
def spouse_is_blind(context):
    ev = embedded("d. Blindness You Spouse")
    is_mfj = field(context, "ma.source_documents.2025_form_1.page_1.field_45", type="choice")
    if is_mfj != "married_filing_jointly":
        return no_value(evidence=[ev])
    is_blind = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Spouse is legally blind",
    )
    return value(is_blind, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_59",
    type="whole_number",
    mode="calculated",
    provides="return.exemptions.blindness_count",
)
def blindness_exemptions_count(context):
    taxpayer_blind = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_57",
        type="boolean",
    )
    spouse_blind = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_58",
        type="boolean",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0071",
        "You are allowed an additional $2,200 exemption if\nyou are legally blind. If your spouse is also legally\nblind and you are filing a joint return, you may also\nclaim a $2,200 exemption for your spouse. Fill in\nthe appropriate oval(s) and enter the total number\nof blindness exemptions in the small box.",
    )
    count = whole_number(0)
    if taxpayer_blind:
        count = count + whole_number(1)
    if spouse_blind and is_mfj == "married_filing_jointly":
        count = count + whole_number(1)
    if count > whole_number(0):
        return value(count, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_60",
    type="money",
    mode="calculated",
    provides="return.exemptions.blindness",
)
def blindness_exemption_amount(context):
    count = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_59",
        type="whole_number",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0071",
        "Multiply\nthat total by $2,200 and enter the total in line 2d.",
    )
    if count is None:
        return no_value(evidence=[source])
    return value(count * dollars(2200), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_61",
    type="money",
    mode="user_entry",
)
def medical_dental_exemption(context):
    amount = fact(
        context,
        "return.exemptions.medical_dental",
        type="money",
        label="Medical and dental expenses exemption (from U.S. Schedule A, line 4)",
    )
    return value(
        amount,
        evidence=[embedded("e. Medical/dental (from U.S. Schedule A, line 4) .2e")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_62",
    type="money",
    mode="user_entry",
)
def adoption_exemption(context):
    amount = fact(
        context,
        "return.exemptions.adoption",
        type="money",
        label="Adoption agency fees exemption",
    )
    return value(
        amount,
        evidence=[embedded("f. Adoption. See instructions 2f")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_63",
    type="money",
    mode="calculated",
    provides="return.exemptions.total",
)
def total_exemptions(context):
    line_2a = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_50",
        type="money",
        blank="zero",
    )
    line_2b = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_52",
        type="money",
        blank="zero",
    )
    line_2c = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_56",
        type="money",
        blank="zero",
    )
    line_2d = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_60",
        type="money",
        blank="zero",
    )
    line_2e = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_61",
        type="money",
        blank="zero",
    )
    line_2f = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_62",
        type="money",
        blank="zero",
    )
    total = line_2a + line_2b + line_2c + line_2d + line_2e + line_2f
    return value(
        total,
        evidence=[
            embedded(
                "g. TOTAL EXEMPTIONS. Add lines 2a through 2f. Enter here and on line 18 .2g"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_64",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer.signature_date",
        type="date",
        label="Your signature date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("YOUR SIGNATURE"),
            embedded("DATE"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_65",
    type="date",
    mode="user_entry",
)
def spouse_signature_date(context):
    sig_date = fact(
        context,
        "spouse.signature_date",
        type="date",
        label="Spouse's signature date",
    )
    return value(
        sig_date,
        evidence=[
            embedded("SPOUSE’S SIGNATURE"),
            embedded("DATE"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_66",
    type="text",
    mode="user_entry",
)
def taxpayer_email_address(context):
    email = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Taxpayer's e-mail address",
    )
    return value(
        email,
        evidence=[embedded("TAXPAYER’S E-MAIL ADDRESS")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_1.field_67",
    type="text",
    mode="user_entry",
)
def taxpayer_phone(context):
    phone = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Taxpayer's phone number",
    )
    return value(
        phone,
        evidence=[embedded("TAXPAYER’S PHONE")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_1",
    type="text",
    mode="copied",
)
def taxpayer_first_name_page_2(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer's first name",
    )
    return value(
        first_name,
        evidence=[embedded("TAXPAYER’S FIRST NAME")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_2",
    type="text",
    mode="copied",
)
def taxpayer_middle_initial_page_2(context):
    middle_initial = fact(
        context,
        "taxpayer.name.middle_initial",
        type="text",
        label="Taxpayer's middle initial",
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_3",
    type="text",
    mode="copied",
)
def taxpayer_last_name_page_2(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_4",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(
        ssn,
        evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_5",
    type="money",
    mode="user_entry",
)
def wages_salaries_tips(context):
    wages = fact(
        context,
        "wages_salaries_tips",
        type="money",
        label="Wages, salaries, tips and other employee compensation",
    )
    return value(
        wages,
        evidence=[
            embedded(
                "3 W ages, salaries, tips and other employee compensation (from all Forms W-2) .3"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_6",
    type="money",
    mode="user_entry",
)
def taxable_pensions_annuities(context):
    pensions = fact(
        context,
        "return.taxable_pensions_annuities",
        type="money",
        label="Taxable pensions and annuities",
    )
    return value(
        pensions,
        evidence=[
            embedded(
                "4 Taxable pensions and annuities. Attach any Form(s) 1099-R with Massachusetts withholding. See instructions. .4"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_7",
    type="money",
    mode="user_entry",
)
def massachusetts_bank_interest(context):
    interest = fact(
        context,
        "return.massachusetts_bank_interest",
        type="money",
        label="Massachusetts bank interest",
    )
    return value(
        interest,
        evidence=[embedded("5 Massachusetts bank interest")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_8",
    type="boolean",
    mode="copied",
)
def business_profession_income_is_loss(context):
    is_loss = semantic_value(
        context,
        "net_profit_or_loss_is_loss",
        type="boolean",
    )
    source_form = embedded(
        "6 a. Business/profession income or loss. Enclose Schedule C .6a 0 0"
    )
    source_loss = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
    )
    if is_loss is None:
        return no_value(evidence=[source_form, source_loss])
    return value(is_loss, evidence=[source_form, source_loss])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_9",
    type="money",
    mode="copied",
)
def business_profession_income_or_loss(context):
    amount = semantic_value(
        context,
        "net_profit_or_loss",
        type="money",
    )
    source_line = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "Enter in line 6a the amount of income or loss from\na business or profession from Massachusetts\nSchedule C, line 37.",
    )
    source_loss = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
    )
    if amount is None:
        return no_value(evidence=[source_line, source_loss])
    return value(abs(amount), evidence=[source_line, source_loss])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_10",
    type="boolean",
    mode="user_entry",
)
def farming_income_is_loss(context):
    is_loss = fact(
        context,
        "return.farming_income_is_loss",
        type="boolean",
        label="Farming income or loss is a loss",
    )
    return value(
        is_loss,
        evidence=[
            embedded("b. Farming income or loss. Enclose U.S. Schedule F"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0072",
                "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_11",
    type="money",
    mode="user_entry",
)
def farming_income_or_loss(context):
    income = fact(
        context,
        "return.farming_income",
        type="money",
        label="Farming income or loss",
    )
    return value(
        income,
        evidence=[
            embedded("b. Farming income or loss. Enclose U.S. Schedule F")
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_12",
    type="boolean",
    mode="copied",
)
def schedule_e_income_is_loss(context):
    is_loss = semantic_value(
        context,
        "total_schedule_e_income_or_loss_is_loss",
        type="boolean",
    )
    source_form = embedded(
        "7 If you are reporting rental, royalty, REMIC, partnership, S corporation, or trust income or loss, see instructions"
    )
    source_loss = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
    )
    if is_loss is None:
        return no_value(evidence=[source_form, source_loss])
    return value(is_loss, evidence=[source_form, source_loss])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_13",
    type="money",
    mode="copied",
)
def schedule_e_income_or_loss(context):
    amount = semantic_value(
        context,
        "total_schedule_e_income_or_loss",
        type="money",
    )
    source_form = embedded(
        "7 If you are reporting rental, royalty, REMIC, partnership, S corporation, or trust income or loss, see instructions"
    )
    source_loss = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_loss])
    return value(abs(amount), evidence=[source_form, source_loss])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_14",
    type="money",
    mode="user_entry",
)
def unemployment_compensation(context):
    amount = fact(
        context,
        "return.unemployment_compensation",
        type="money",
        label="Unemployment compensation",
        description="Unemployment compensation from U.S. Form 1040, Schedule 1, line 7",
    )
    return value(
        amount,
        evidence=[embedded("8 a. Unemployment compensation. See instructions")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_15",
    type="money",
    mode="user_entry",
)
def massachusetts_state_lottery_winnings(context):
    amount = fact(
        context,
        "return.massachusetts_state_lottery_winnings",
        type="money",
        label="Massachusetts state lottery winnings",
        description="Net winnings (total winnings minus cost of winning ticket(s)) from the Massachusetts state lottery, not less than $0",
    )
    return value(
        amount,
        evidence=[embedded("b. Massachusetts state lottery winnings")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_16",
    type="money",
    mode="copied",
)
def other_income_schedule_x(context):
    amount = semantic_value(
        context,
        "schedule_x.total_other_income",
        type="money",
    )
    source_form = embedded(
        "9 Other income from Schedule X, line 7. Enclose Schedule X; not less than 0"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "Enter the total from Schedule X, line 7. Not less\nthan 0.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(max(dollars(0), amount), evidence=[source_form, source_instr])

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_17",
    type="boolean",
    mode="calculated",
    provides="return.total_5_percent_income_is_loss",
)
def total_5_percent_income_is_loss(context):
    line_3 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_6a_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_8",
        type="boolean",
    )
    line_6a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_6b_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_10",
        type="boolean",
    )
    line_6b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_7_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_12",
        type="boolean",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_8a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_16",
        type="money",
        blank="zero",
    )
    positives = line_3 + line_4 + line_5 + line_8a + line_8b + line_9
    losses = dollars(0)
    if line_6a_is_loss or line_6a < dollars(0):
        losses = losses + abs(line_6a)
    else:
        positives = positives + line_6a
    if line_6b_is_loss or line_6b < dollars(0):
        losses = losses + abs(line_6b)
    else:
        positives = positives + line_6b
    if line_7_is_loss or line_7 < dollars(0):
        losses = losses + abs(line_7)
    else:
        positives = positives + line_7
    net_income = positives - losses
    source_form = embedded(
        "10 TOTAL 5.0% INCOME. Add lines 3 through 9. Be sure to subtract any losses in lines 6 or 7"
    )
    source_box = embedded("fill in box if line 10 is a loss")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
    )
    return value(
        boolean(net_income < dollars(0)),
        evidence=[source_form, source_box, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_18",
    type="money",
    mode="calculated",
    provides="return.total_5_percent_income",
)
def total_5_percent_income(context):
    line_3 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_6a_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_8",
        type="boolean",
    )
    line_6a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_6b_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_10",
        type="boolean",
    )
    line_6b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_7_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_12",
        type="boolean",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_8a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_16",
        type="money",
        blank="zero",
    )
    positives = line_3 + line_4 + line_5 + line_8a + line_8b + line_9
    losses = dollars(0)
    if line_6a_is_loss or line_6a < dollars(0):
        losses = losses + abs(line_6a)
    else:
        positives = positives + line_6a
    if line_6b_is_loss or line_6b < dollars(0):
        losses = losses + abs(line_6b)
    else:
        positives = positives + line_6b
    if line_7_is_loss or line_7 < dollars(0):
        losses = losses + abs(line_7)
    else:
        positives = positives + line_7
    net_income = positives - losses
    source_form = embedded(
        "10 TOTAL 5.0% INCOME. Add lines 3 through 9. Be sure to subtract any losses in lines 6 or 7"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0072",
        "If showing a loss in lines 6, 7 or 10, be sure to\nmark over the X in the box to the left. Do not use\nparentheses or negative signs to indicate losses.",
    )
    return value(abs(net_income), evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_19",
    type="money",
    mode="user_entry",
)
def taxpayer_social_security_medicare_retirement_deduction(context):
    amount = fact(
        context,
        "taxpayer.social_security_medicare_retirement_deduction",
        type="money",
        label="Amount you paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement",
        description="Amount you paid during 2025 to Social Security (FICA), Medicare, Railroad Retirement, and U.S. or Massachusetts retirement systems, including self-employment tax (not more than $2,000).",
    )
    source_form = embedded(
        "11 a. Amount you paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement. Not more than $2,000 11a"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0073",
        "Enter in lines 11a and 11b the amount you, and\nyour spouse if filing jointly, paid to Social Secu\u00ad\nrity (FICA), Medicare or Railroad Retirement and\nthe U.S. or Massachusetts retirement systems\nduring 2025 as shown on your Form W-2, but not\nmore than $2,000 each.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(
        min(max(amount, dollars(0)), dollars(2000)),
        evidence=[source_form, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_20",
    type="money",
    mode="user_entry",
)
def spouse_social_security_medicare_retirement_deduction(context):
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    source_form = embedded(
        "b. Amount spouse paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement. Not more than $2,000. 11b"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0073",
        "Enter in lines 11a and 11b the amount you, and\nyour spouse if filing jointly, paid to Social Secu\u00ad\nrity (FICA), Medicare or Railroad Retirement and\nthe U.S. or Massachusetts retirement systems\nduring 2025 as shown on your Form W-2, but not\nmore than $2,000 each.",
    )
    if is_mfj != "married_filing_jointly":
        return no_value(evidence=[source_form, source_instr])
    amount = fact(
        context,
        "spouse.social_security_medicare_retirement_deduction",
        type="money",
        label="Amount spouse paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement",
        description="Amount your spouse paid during 2025 to Social Security (FICA), Medicare, Railroad Retirement, and U.S. or Massachusetts retirement systems, including self-employment tax (not more than $2,000).",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(
        min(max(amount, dollars(0)), dollars(2000)),
        evidence=[source_form, source_instr],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_21",
    type="money",
    mode="user_entry",
)
def qualified_rent_paid(context):
    rent = fact(
        context,
        "return.qualified_rent_paid",
        type="money",
        label="Total qualified rent paid in 2025",
    )
    return value(
        rent,
        evidence=[
            embedded(
                "a. Enter the total qualifed rent paid in 2025 in the box then divide by 2."
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_22",
    type="money",
    mode="calculated",
    provides="return.rent_deduction",
)
def rental_deduction(context):
    rent_paid = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_21",
        type="money",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0073",
        "Divide line 14a by 2 and enter the\nresult, or $4,000 ($2,000 if married filing a sepa\u00ad\nrate return), whichever is smaller, in line 14.",
    )
    if rent_paid is None:
        return no_value(evidence=[source])
    half_rent = round_dollars(rent_paid / 2)
    mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    if mfs == "married_filing_separately":
        if half_rent > dollars(2000):
            has_consent = fact(
                context,
                "return.mfs_rental_deduction_spousal_consent",
                type="boolean",
                label="Do you have a signed spousal consent statement allocating more than $2,000 of the combined $4,000 rental deduction limit?",
            )
            if has_consent is True:
                spouse_ded = fact(
                    context,
                    "return.mfs_spouse_rental_deduction_claimed",
                    type="money",
                    label="Rental deduction claimed by your consenting spouse",
                )
                spouse_amt = dollars(0) if spouse_ded is None else max(dollars(0), spouse_ded)
                cap = max(dollars(0), dollars(4000) - spouse_amt)
            else:
                cap = dollars(2000)
        else:
            cap = dollars(2000)
    else:
        cap = dollars(4000)
    return value(min(half_rent, cap), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_23",
    type="money",
    mode="copied",
)
def other_deductions_from_schedule_y(context):
    amount = semantic_value(
        context,
        "total_other_deductions",
        type="money",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0073",
        "Enter the total from Schedule Y, line 19.",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_24",
    type="money",
    mode="calculated",
    provides="return.total_deductions",
)
def total_deductions(context):
    raw_11a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_19",
        type="money",
    )
    raw_11b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_20",
        type="money",
    )
    raw_14 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_22",
        type="money",
    )
    raw_15 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_23",
        type="money",
    )
    source = embedded("16 TOTAL DEDUCTIONS. Add lines 11 through 15")
    if raw_11a is None and raw_11b is None and raw_14 is None and raw_15 is None:
        return no_value(evidence=[source])
    line_11a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_19",
        type="money",
        blank="zero",
    )
    line_11b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_20",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_23",
        type="money",
        blank="zero",
    )
    return value(line_11a + line_11b + line_14 + line_15, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_25",
    type="money",
    mode="calculated",
    provides="return.total_5_percent_income_after_deductions",
)
def total_5_percent_income_after_deductions(context):
    line_10 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_18",
        type="money",
    )
    line_10_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_17",
        type="boolean",
    )
    line_16 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_24",
        type="money",
        blank="zero",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0074",
        "Subtract line 16 from line 10. Enter the result in\nline 17. If line 16 exceeds line 10, enter 0 in line 17.",
    )
    if line_10 is None:
        return no_value(evidence=[source])
    if line_10_is_loss or line_16 >= line_10:
        return value(dollars(0), evidence=[source])
    return value(line_10 - line_16, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_26",
    type="money",
    mode="copied",
)
def total_exemption_amount(context):
    amount = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_63",
        type="money",
    )
    source = embedded("18 Total exemption amount (from line 2g)")
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_27",
    type="money",
    mode="calculated",
    provides="return.total_5_percent_income_after_exemptions",
)
def total_5_percent_income_after_exemptions(context):
    line_17 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_25",
        type="money",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_26",
        type="money",
        blank="zero",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0075",
        "Subtract line 18 from line 17. If line 18 exceeds line\n17, enter 0 in line 19.",
    )
    if line_17 is None:
        return no_value(evidence=[source])
    if line_18 >= line_17:
        return value(dollars(0), evidence=[source])
    return value(line_17 - line_18, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_28",
    type="money",
    mode="copied",
)
def interest_and_dividend_income(context):
    amount = semantic_value(
        context,
        "taxable_interest_and_dividends",
        type="money",
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0077",
        "Enter in line 20 the amount from Schedule B, line 38.",
    )
    if amount is None:
        # When Schedule B is omitted (non-MA-bank interest + ordinary dividends <= $1,500),
        # fall back to canonical Schedule B interest/dividend facts so Line 20 isn't dropped.
        divs = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Total ordinary dividends",
            description="Total ordinary dividends when Schedule B is not attached.",
        )
        non_ma_int = fact(
            context,
            "total_interest_income",
            type="money",
            label="Total interest income",
            description="Total taxable interest income when Schedule B is not attached.",
        )
        if divs is None and non_ma_int is None:
            return no_value(evidence=[source])
        ma_bank = field(
            context,
            "ma.source_documents.2025_form_1.page_2.field_7",
            type="money",
            blank="zero",
        )
        net_int = max((non_ma_int if non_ma_int is not None else dollars(0)) - ma_bank, dollars(0))
        amount = (divs if divs is not None else dollars(0)) + net_int
    return value(amount, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_29",
    type="money",
    mode="calculated",
    provides="return.total_taxable_5_percent_income",
)
def total_taxable_5_percent_income(context):
    raw_19 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_27",
        type="money",
    )
    raw_20 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_28",
        type="money",
    )
    source = embedded("21 TOTAL TAXABLE 5.0% INCOME. Add lines 19 and 20")
    if raw_19 is None and raw_20 is None:
        return no_value(evidence=[source])
    line_19 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_28",
        type="money",
        blank="zero",
    )
    return value(line_19 + line_20, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_30",
    type="boolean",
    mode="user_entry",
)
def is_optional_5_85_tax_rate_elected(context):
    elected = fact(
        context,
        "return.is_optional_5_85_tax_rate_elected",
        type="boolean",
        label="Optional 5.85% tax rate election",
        description="Fill in oval if choosing the optional 5.85% tax rate",
    )
    return value(
        elected,
        evidence=[
            embedded(
                "Note: If choosing the optional 5.85% tax rate, fll in oval and see instructions"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_31",
    type="money",
    mode="calculated",
    provides="return.tax_on_5_percent_income",
)
def tax_on_5_percent_income(context):
    line_21 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_29",
        type="money",
    )
    is_optional_rate = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_30",
        type="boolean",
    )
    source_embedded = embedded(
        "22 TAX ON 5.0% INCOME (from tax table). If line 21 is more than $24,000, multiply by .05."
    )
    source_opt = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0078",
        "If choosing the optional 5.85% tax\nrate, multiply line 21 and Schedule D, line 21 by\n0.0585 and fill in the oval.",
    )
    source_table = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0126",
        "Line 22 instructions: To find your tax on 5.0% Income (line 22), read down the tax table income column to the line containing the amount you entered in line 21. Then read across to the\nTAX column and enter this amount in line 22. If your taxable 5.0% income in line 21 is greater than $24,000, multiply the amount by .05. Enter the result in line 22.",
    )
    source_less_than_10 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0126",
        "If your 5.0% income for the tax table is less than $10, your tax is 0.",
    )

    if line_21 is None:
        return no_value(evidence=[source_embedded])

    if is_optional_rate:
        return value(round_dollars(line_21 * 0.0585), evidence=[source_opt])

    if line_21 > dollars(24000):
        return value(round_dollars(line_21 * 0.05), evidence=[source_embedded])

    if line_21 < dollars(10):
        return value(dollars(0), evidence=[source_less_than_10])

    tax = lookup(
        context,
        "ma.form1.tax_table_5_percent",
        keys=[line_21],
        type="money",
        column="tax",
    )
    if tax is not None:
        return value(tax, evidence=[source_table])
    return no_value(evidence=[source_table])

@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_32",
    type="money",
    mode="calculated",
    provides="return.schedule_b_8_5_percent_income",
)
def schedule_b_8_5_percent_income(context):
    sched_b_line_39 = semantic_value(
        context,
        "total_taxable_capital_gains",
        type="money",
    )
    source_heading = embedded(
        "23 INCOME FROM SCHEDULE B (see instructions). Not less than 0. Enclose Schedule B."
    )
    source_label = embedded("a. 8.5% income")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0079",
        "Enter in line 23a the amount from Schedule B,\nline 39.",
    )
    if sched_b_line_39 is None:
        return no_value(evidence=[source_heading, source_label, source_instr])
    line_23b_income = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_34",
        type="money",
        blank="zero",
    )
    income_8_5 = max(dollars(0), sched_b_line_39 - line_23b_income)
    return value(
        income_8_5,
        evidence=[source_heading, source_label, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_33",
    type="money",
    mode="calculated",
    provides="return.tax_on_8_5_percent_income",
)
def tax_on_8_5_percent_income(context):
    income_8_5 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_32",
        type="money",
    )
    source_form = embedded(". . . . . . . . . . . . . × .085 = 23a")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0079",
        "Multiply this amount by 0.085 (8.5%) and\nenter the tax in line 23.",
    )
    if income_8_5 is None:
        return no_value(evidence=[source_form, source_instr])
    return value(round_dollars(income_8_5 * 0.085), evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_34",
    type="money",
    mode="calculated",
    provides="return.schedule_b_12_percent_income",
)
def schedule_b_12_percent_income(context):
    sched_b_line_39 = semantic_value(
        context,
        "total_taxable_capital_gains",
        type="money",
    )
    source_heading = embedded(
        "23 INCOME FROM SCHEDULE B (see instructions). Not less than 0. Enclose Schedule B."
    )
    source_label = embedded("b. 12% income")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0079",
        "Enter in line 23b Capital Gains taxed at 12%.",
    )
    if sched_b_line_39 is None:
        return no_value(evidence=[source_heading, source_label, source_instr])
    sched_b_line_27 = semantic_value(
        context,
        "long_term_gains_deduction",
        type="money",
        blank="zero",
    )
    sched_b_line_36 = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    net_12_percent_gains = max(dollars(0), sched_b_line_27 - sched_b_line_36)
    income_12 = min(net_12_percent_gains, max(dollars(0), sched_b_line_39))
    return value(
        income_12,
        evidence=[source_heading, source_label, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_35",
    type="money",
    mode="calculated",
    provides="return.tax_on_12_percent_income",
)
def tax_on_12_percent_income(context):
    income_12 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_34",
        type="money",
    )
    source_form = embedded(". . . . . . . . . . . . . . × .12 = 23b")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0079",
        "Mul\u00ad\ntiply this amount by .12 (12%) and enter the tax\nin line 23b.",
    )
    if income_12 is None:
        return no_value(evidence=[source_form, source_instr])
    return value(round_dollars(income_12 * 0.12), evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_2.field_36",
    type="money",
    mode="calculated",
    provides="return.total_tax_on_schedule_b_income",
)
def total_tax_on_schedule_b_income(context):
    raw_23a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_33",
        type="money",
    )
    raw_23b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_35",
        type="money",
    )
    source = embedded(
        "TOTAL TAX ON INCOME FROM SCHEDULE B. Add lines 23a and 23b. .23"
    )
    if raw_23a is None and raw_23b is None:
        return no_value(evidence=[source])
    line_23a = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_23b = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_35",
        type="money",
        blank="zero",
    )
    return value(line_23a + line_23b, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_1",
    type="text",
    mode="copied",
)
def taxpayer_first_name_page_3(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer's first name",
    )
    return value(
        first_name,
        evidence=[embedded("TAXPAYER’S FIRST NAME")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_2",
    type="text",
    mode="copied",
)
def taxpayer_middle_initial_page_3(context):
    middle_initial = fact(
        context,
        "taxpayer.name.middle_initial",
        type="text",
        label="Taxpayer's middle initial",
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_3",
    type="text",
    mode="copied",
)
def taxpayer_last_name_page_3(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_4",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_3(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(
        ssn,
        evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_5",
    type="boolean",
    mode="user_entry",
)
def is_filing_schedule_d_is(context):
    filing_d_is = fact(
        context,
        "return.is_filing_schedule_d_is",
        type="boolean",
        label="Filing Schedule D-IS, Installment Sales",
    )
    return value(
        filing_d_is,
        evidence=[
            embedded(
                "If fling Schedule D-IS, Installment Sales, fll in oval and enclose Schedule D-IS"
            )
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_6",
    type="money",
    mode="copied",
)
def tax_on_long_term_capital_gains(context):
    is_filing_d_is = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_5",
        type="boolean",
    )
    source_form = embedded(
        "24 TAX ON LONG-TERM CAPITAL GAINS (from Schedule D, line 22). Not less than 0. Enclose Schedule D."
    )
    source_d_is = embedded(
        "If fling Schedule D-IS, Installment Sales, fll in oval and enclose Schedule D-IS"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0080",
        "Enter in line 24 the amount from Schedule D, line\n22, but not less than 0.",
    )
    if is_filing_d_is:
        amount = semantic_value(
            context,
            "total_tax_on_long_term_capital_gains",
            type="money",
        )
        if amount is None:
            return no_value(evidence=[source_form, source_d_is])
        return value(
            max(dollars(0), amount),
            evidence=[source_form, source_d_is],
        )
    amount = semantic_value(
        context,
        "tax_on_long_term_capital_gains_amount",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(
        max(dollars(0), amount),
        evidence=[source_form, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_7",
    type="boolean",
    mode="calculated",
    provides="return.is_excess_exemptions_used",
)
def is_excess_exemptions_used(context):
    is_filing_d_is = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_5",
        type="boolean",
    )
    sched_b_excess = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    source_form = embedded(
        "If excess exemptions were used in calculating lines 20, 23 or 24, fll in oval and see instructions"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0080",
        "If excess exemptions were used in calculating\nlines 20, 23 or 24 (see Schedule B, line 36 and/\nor Schedule D, line 20), be sure to fill in the oval\nin line 24.",
    )
    if sched_b_excess > dollars(0):
        return value(boolean(True), evidence=[source_form, source_instr])
    if is_filing_d_is:
        d_is_line_23 = semantic_value(
            context,
            "excess_exemptions_schedule_d_is",
            type="money",
            blank="zero",
        )
        d_is_col_a = semantic_value(
            context,
            "excess_exemptions_col_a",
            type="money",
            blank="zero",
        )
        d_is_col_b = semantic_value(
            context,
            "excess_exemptions_col_b",
            type="money",
            blank="zero",
        )
        d_is_col_c = semantic_value(
            context,
            "excess_exemptions_col_c",
            type="money",
            blank="zero",
        )
        d_is_col_d = semantic_value(
            context,
            "excess_exemptions_col_d",
            type="money",
            blank="zero",
        )
        d_is_col_e = semantic_value(
            context,
            "excess_exemptions_col_e",
            type="money",
            blank="zero",
        )
        d_is_col_f = semantic_value(
            context,
            "excess_exemptions_col_f",
            type="money",
            blank="zero",
        )
        if (
            d_is_line_23 > dollars(0)
            or d_is_col_a > dollars(0)
            or d_is_col_b > dollars(0)
            or d_is_col_c > dollars(0)
            or d_is_col_d > dollars(0)
            or d_is_col_e > dollars(0)
            or d_is_col_f > dollars(0)
        ):
            return value(boolean(True), evidence=[source_form, source_instr])
        return value(boolean(False), evidence=[source_form, source_instr])
    sched_d_excess = semantic_value(
        context,
        "excess_exemptions_amount",
        type="money",
        blank="zero",
    )
    return value(
        boolean(sched_d_excess > dollars(0)),
        evidence=[source_form, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_8",
    type="money",
    mode="calculated",
    provides="return.credit_recapture_amount",
)
def credit_recapture_amount(context):
    source_form = embedded(
        "25 Credit recapture amount. Enclose Schedule CRS. See instructions .25"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0081",
        "If any Brownfields Credit (BC), Economic Oppor\u00ad\ntunity Area Credit (EOA), Low-Income Housing\nCredit (LIH) or Historic Rehabilitation Credit (HR)\nproperty is disposed of or ceases to be in qualified\nuse prior to the end of its useful life, the difference\nbetween the credit taken and the total credit al\u00ad\nlowed for actual use must be added back to your\ntax on Form 1. Complete and enclose Schedule\nCRS, Credit Recapture Schedule.",
    )
    raw_1 = semantic_value(
        context, "recapture_addition_to_excise_row_1", type="money"
    )
    raw_2 = semantic_value(
        context, "recapture_addition_to_excise_row_2", type="money"
    )
    raw_3 = semantic_value(
        context, "recapture_addition_to_excise_row_3", type="money"
    )
    raw_4 = semantic_value(
        context, "recapture_addition_to_excise_row_4", type="money"
    )
    raw_5 = semantic_value(
        context, "recapture_addition_to_excise_row_5", type="money"
    )
    raw_6 = semantic_value(
        context, "recapture_addition_to_excise_row_6", type="money"
    )
    raw_7 = semantic_value(
        context, "recapture_addition_to_excise_row_7", type="money"
    )
    raw_8 = semantic_value(
        context, "recapture_addition_to_excise_row_8", type="money"
    )
    raw_9 = semantic_value(
        context, "recapture_addition_to_excise_row_9", type="money"
    )
    raw_10 = semantic_value(
        context, "recapture_addition_to_excise_row_10", type="money"
    )
    raw_11 = semantic_value(
        context, "recapture_addition_to_excise_row_11", type="money"
    )
    raw_12 = semantic_value(
        context, "recapture_addition_to_excise_row_12", type="money"
    )
    raw_13 = semantic_value(
        context, "recapture_addition_to_excise_row_13", type="money"
    )
    raw_14 = semantic_value(
        context, "recapture_addition_to_excise_row_14", type="money"
    )
    raw_15 = semantic_value(
        context, "recapture_addition_to_excise_row_15", type="money"
    )
    raw_16 = semantic_value(
        context, "recapture_addition_to_excise_row_16", type="money"
    )
    raw_17 = semantic_value(
        context, "recapture_addition_to_excise_row_17", type="money"
    )
    raw_18 = semantic_value(
        context, "recapture_addition_to_excise_row_18", type="money"
    )
    raw_19 = semantic_value(
        context, "recapture_addition_to_excise_row_19", type="money"
    )
    if (
        raw_1 is None
        and raw_2 is None
        and raw_3 is None
        and raw_4 is None
        and raw_5 is None
        and raw_6 is None
        and raw_7 is None
        and raw_8 is None
        and raw_9 is None
        and raw_10 is None
        and raw_11 is None
        and raw_12 is None
        and raw_13 is None
        and raw_14 is None
        and raw_15 is None
        and raw_16 is None
        and raw_17 is None
        and raw_18 is None
        and raw_19 is None
    ):
        return no_value(evidence=[source_form, source_instr])
    row_1 = semantic_value(
        context,
        "recapture_addition_to_excise_row_1",
        type="money",
        blank="zero",
    )
    row_2 = semantic_value(
        context,
        "recapture_addition_to_excise_row_2",
        type="money",
        blank="zero",
    )
    row_3 = semantic_value(
        context,
        "recapture_addition_to_excise_row_3",
        type="money",
        blank="zero",
    )
    row_4 = semantic_value(
        context,
        "recapture_addition_to_excise_row_4",
        type="money",
        blank="zero",
    )
    row_5 = semantic_value(
        context,
        "recapture_addition_to_excise_row_5",
        type="money",
        blank="zero",
    )
    row_6 = semantic_value(
        context,
        "recapture_addition_to_excise_row_6",
        type="money",
        blank="zero",
    )
    row_7 = semantic_value(
        context,
        "recapture_addition_to_excise_row_7",
        type="money",
        blank="zero",
    )
    row_8 = semantic_value(
        context,
        "recapture_addition_to_excise_row_8",
        type="money",
        blank="zero",
    )
    row_9 = semantic_value(
        context,
        "recapture_addition_to_excise_row_9",
        type="money",
        blank="zero",
    )
    row_10 = semantic_value(
        context,
        "recapture_addition_to_excise_row_10",
        type="money",
        blank="zero",
    )
    row_11 = semantic_value(
        context,
        "recapture_addition_to_excise_row_11",
        type="money",
        blank="zero",
    )
    row_12 = semantic_value(
        context,
        "recapture_addition_to_excise_row_12",
        type="money",
        blank="zero",
    )
    row_13 = semantic_value(
        context,
        "recapture_addition_to_excise_row_13",
        type="money",
        blank="zero",
    )
    row_14 = semantic_value(
        context,
        "recapture_addition_to_excise_row_14",
        type="money",
        blank="zero",
    )
    row_15 = semantic_value(
        context,
        "recapture_addition_to_excise_row_15",
        type="money",
        blank="zero",
    )
    row_16 = semantic_value(
        context,
        "recapture_addition_to_excise_row_16",
        type="money",
        blank="zero",
    )
    row_17 = semantic_value(
        context,
        "recapture_addition_to_excise_row_17",
        type="money",
        blank="zero",
    )
    row_18 = semantic_value(
        context,
        "recapture_addition_to_excise_row_18",
        type="money",
        blank="zero",
    )
    row_19 = semantic_value(
        context,
        "recapture_addition_to_excise_row_19",
        type="money",
        blank="zero",
    )
    total = (
        row_1
        + row_2
        + row_3
        + row_4
        + row_5
        + row_6
        + row_7
        + row_8
        + row_9
        + row_10
        + row_11
        + row_12
        + row_13
        + row_14
        + row_15
        + row_16
        + row_17
        + row_18
        + row_19
    )
    return value(max(dollars(0), total), evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_9",
    type="money",
    mode="user_entry",
)
def additional_tax_on_installment_sales(context):
    amount = fact(
        context,
        "additional_tax_on_installment_sales",
        type="money",
        label="Additional tax on installment sales",
        description="Additional tax representing an interest charge on deferred tax from certain installment sales (see MGL ch 62C, § 32A and IRS Publication 537).",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "26 Additional tax on installment sales. See instructions .26"
            )
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_10",
    type="boolean",
    mode="calculated",
    provides="return.qualifies_for_no_tax_status",
)
def qualifies_for_no_tax_status(context):
    is_single = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_44",
        type="choice",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    is_hoh = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_49",
        type="choice",
    )
    source_form = embedded(
        "27 If you qualify for No Tax Status, fll in oval and enter 0 in line 28 (from worksheet)"
    )
    source_line_27 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0085",
        "If you qualify for No Tax Status, fill in the oval in\nline 27, enter 0 in line 28 and omit lines 29 through\n31.",
    )
    source_mfs = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0085",
        "Note: If married filing separately, you do not qual-\nify for No Tax Status.",
    )
    source_ws = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0084",
        "1. Enter your total 5 .0% income from Form 1, line\n10 Not less than 0 (Add back any Abandoned\nBuilding Renovation deduction claimed on\nSchedule(s) C and/or E before\nentering an amount in line 1 .) .\n\n2. Add Schedule Y, lines 2\nthrough 9b and line 10 . . .\n\n3. Subtract line 2 from\nline 1 Not less than 0 . . . .\n\n4. Reserved . . . . . . . .\n\n5. Enter amount from Schedule B, line 35 If there is\nno entry in Schedule B, line 35 or if not filing\nSchedule B, enter the amount\nfrom Form 1, line 20 . . . . .\n\n6. Enter the amount from Schedule D, line 19 Not\nless than 0 (If filing Schedule D-IS, Installment\nSales, see the Schedule D-IS instructions, available\nat mass .gov/dor,\nfor the amount to enter in\nline 6 .) . . . . . . . . . .\n\n7. Add lines 3 through 6 . . .",
    )
    source_single = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0084",
        "If you are single and the total in line 7 is $8,000\nor less, you qualify for No Tax Status.",
    )
    source_mfj = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0084",
        "If married and filing a joint return and line 7\nis less than or equal to the following amounts,\nyou qualify for No Tax Status.",
    )
    source_hoh = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0084",
        "If Head of Household and line 7 is less than or equal\nto the amounts listed below, you qualify for No Tax\nStatus.",
    )
    source_thresholds = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0088",
        "2. Enter $8,000 if single If married and filing a joint\nreturn, multiply the number of dependents (from\nForm 1, line 2b) by $1,000 and add $16,400 to that\namount If head of household, multiply the number\nof dependents (from Form 1, line 2b) by $1,000\nand add $14,400 to that amount\nand enter the result here . . .",
    )

    if is_mfs == "married_filing_separately":
        return value(
            boolean(False),
            evidence=[source_form, source_mfs],
        )

    if (
        is_single != "single"
        and is_hoh != "head_of_household"
        and is_mfj != "married_filing_jointly"
    ):
        return no_value(evidence=[source_form, source_line_27])

    line_10_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_17",
        type="boolean",
    )
    line_10_amount = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_10_signed = -line_10_amount if line_10_is_loss else line_10_amount
    sched_e_abandoned = semantic_value(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
        blank="zero",
    )
    sched_c_net = semantic_value(context, "net_profit_or_loss", type="money")
    sched_c_abandoned = dollars(0)
    if sched_c_net is not None and sched_c_net != dollars(0):
        sched_c_abandoned_in = fact(
            context,
            "schedule_c_abandoned_building_renovation_deduction",
            type="money",
            label="Schedule C, line 30 Abandoned Building Renovation Deduction",
            description="Abandoned Building Renovation Deduction claimed on Schedule C, line 30.",
        )
        if sched_c_abandoned_in is not None:
            sched_c_abandoned = abs(sched_c_abandoned_in)
    abandoned_building_amt = abs(sched_e_abandoned) + sched_c_abandoned
    ws_line_1 = max(line_10_signed + abandoned_building_amt, dollars(0))

    sched_y_2 = semantic_value(
        context,
        "penalty_early_savings_withdrawal_deduction",
        type="money",
        blank="zero",
    )
    sched_y_3 = semantic_value(
        context,
        "deductible_alimony_paid",
        type="money",
        blank="zero",
    )
    sched_y_4a = semantic_value(
        context,
        "firefighter_police_officer_excludible_income",
        type="money",
        blank="zero",
    )
    sched_y_4b = semantic_value(
        context,
        "income_exempt_under_us_tax_treaty",
        type="money",
        blank="zero",
    )
    sched_y_5 = semantic_value(
        context,
        "moving_expenses_armed_forces_deduction",
        type="money",
        blank="zero",
    )
    sched_y_6 = semantic_value(
        context,
        "medical_savings_account_deduction",
        type="money",
        blank="zero",
    )
    sched_y_7 = semantic_value(
        context,
        "self_employed_health_insurance_deduction",
        type="money",
        blank="zero",
    )
    sched_y_8 = semantic_value(
        context,
        "health_savings_accounts_deduction",
        type="money",
        blank="zero",
    )
    sched_y_9a = semantic_value(
        context,
        "certain_qualified_deductions_from_us_form_1040",
        type="money",
        blank="zero",
    )
    sched_y_9b = semantic_value(
        context,
        "certain_business_expenses_from_us_form_1040",
        type="money",
        blank="zero",
    )
    sched_y_10 = semantic_value(
        context,
        "student_loan_interest_deduction",
        type="money",
        blank="zero",
    )
    ws_line_2 = (
        sched_y_2
        + sched_y_3
        + sched_y_4a
        + sched_y_4b
        + sched_y_5
        + sched_y_6
        + sched_y_7
        + sched_y_8
        + sched_y_9a
        + sched_y_9b
        + sched_y_10
    )

    ws_line_3 = max(ws_line_1 - ws_line_2, dollars(0))

    sched_b_line_35 = semantic_value(
        context,
        "adjusted_gross_interest_dividends_and_certain_capital_gains",
        type="money",
    )
    if sched_b_line_35 is not None:
        ws_line_5 = sched_b_line_35
    else:
        ws_line_5 = field(
            context,
            "ma.source_documents.2025_form_1.page_2.field_28",
            type="money",
            blank="zero",
        )

    is_filing_d_is = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_5",
        type="boolean",
    )
    if is_filing_d_is:
        d_is_line_22 = semantic_value(
            context,
            "subtotal_subtract_line_21_from_line_20",
            type="money",
            blank="zero",
        )
        d_is_col_a = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_a",
            type="money",
            blank="zero",
        )
        d_is_col_b = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_b",
            type="money",
            blank="zero",
        )
        d_is_col_c = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_c",
            type="money",
            blank="zero",
        )
        d_is_col_d = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_d",
            type="money",
            blank="zero",
        )
        d_is_col_e = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_e",
            type="money",
            blank="zero",
        )
        d_is_col_f = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_f",
            type="money",
            blank="zero",
        )
        ws_line_6 = max(
            d_is_line_22
            + d_is_col_a
            + d_is_col_b
            + d_is_col_c
            + d_is_col_d
            + d_is_col_e
            + d_is_col_f,
            dollars(0),
        )
    else:
        sched_d_line_19 = semantic_value(
            context,
            "capital_gains_subtotal_line_19_amount",
            type="money",
            blank="zero",
        )
        ws_line_6 = max(sched_d_line_19, dollars(0))

    mass_agi = ws_line_3 + ws_line_5 + ws_line_6

    dependents = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_51",
        type="whole_number",
        blank="zero",
    )

    if is_single == "single":
        threshold = dollars(8000)
        status_source = source_single
    elif is_hoh == "head_of_household":
        threshold = dollars(14400) + dependents * dollars(1000)
        status_source = source_hoh
    else:
        threshold = dollars(16400) + dependents * dollars(1000)
        status_source = source_mfj

    return value(
        boolean(mass_agi <= threshold),
        evidence=[
            source_form,
            source_line_27,
            source_ws,
            status_source,
            source_thresholds,
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_11",
    type="money",
    mode="calculated",
    provides="return.income_tax",
)
def income_tax_line_28a(context):
    raw_22 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_31",
        type="money",
    )
    raw_23 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_36",
        type="money",
    )
    raw_24 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_6",
        type="money",
    )
    raw_25 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_8",
        type="money",
    )
    raw_26 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_9",
        type="money",
    )
    source_form = embedded("a. Income tax. Add lines 22 through 26")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0086",
        "Add lines 22 through 26 and enter the total in line 28a.",
    )
    if (
        raw_22 is None
        and raw_23 is None
        and raw_24 is None
        and raw_25 is None
        and raw_26 is None
    ):
        return no_value(evidence=[source_form, source_instr])
    line_22 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_36",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_9",
        type="money",
        blank="zero",
    )
    return value(
        line_22 + line_23 + line_24 + line_25 + line_26,
        evidence=[source_form, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_12",
    type="money",
    mode="copied",
)
def surtax_line_28b(context):
    amount = semantic_value(context, "surtax_amount", type="money")
    source_form = embedded(
        "b. 4% Surtax (from Schedule 4% Surtax, line 7). See instructions"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0086",
        "Enter in line 28b the amount from line 7 of the\nSchedule 4% Surtax.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(amount, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_13",
    type="money",
    mode="calculated",
    provides="return.total_tax",
)
def total_tax_line_28(context):
    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_10",
        type="boolean",
    )
    source_form = embedded("Total tax. Add lines 28a and 28b")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0086",
        "Add lines 28a and 28b , enter the total in line 28.",
    )
    source_nts = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0085",
        "If you qualify for No Tax Status, fill in the oval in\nline 27, enter 0 in line 28 and omit lines 29 through\n31. Also, enter 0 in line 32 and complete Form 1.\nHowever, if there is an amount entered in line 25,\nCredit Recapture Amount and/or line 26, Addi-\ntional Tax on Installment Sale, enter that amount\nin line 28 and complete line 31.",
    )
    if no_tax_status:
        line_25 = field(
            context,
            "ma.source_documents.2025_form_1.page_3.field_8",
            type="money",
            blank="zero",
        )
        line_26 = field(
            context,
            "ma.source_documents.2025_form_1.page_3.field_9",
            type="money",
            blank="zero",
        )
        return value(line_25 + line_26, evidence=[source_form, source_nts])
    raw_28a = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_11",
        type="money",
    )
    raw_28b = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_12",
        type="money",
    )
    if raw_28a is None and raw_28b is None:
        return no_value(evidence=[source_form, source_instr])
    line_28a = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_28b = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_12",
        type="money",
        blank="zero",
    )
    return value(line_28a + line_28b, evidence=[source_form, source_instr])

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_14",
    type="money",
    mode="calculated",
    provides="return.limited_income_credit",
)
def limited_income_credit(context):
    is_single = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_44",
        type="choice",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    is_hoh = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_49",
        type="choice",
    )
    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_10",
        type="boolean",
    )

    source_form = embedded("29 Limited Income Credit (from worksheet)")
    source_nts = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0085",
        "If you qualify for No Tax Status, fill in the oval in\nline 27, enter 0 in line 28 and omit lines 29 through\n31.",
    )
    source_ws_27 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0084",
        "1. Enter your total 5 .0% income from Form 1, line\n10 Not less than 0 (Add back any Abandoned\nBuilding Renovation deduction claimed on\nSchedule(s) C and/or E before\nentering an amount in line 1 .) .\n\n2. Add Schedule Y, lines 2\nthrough 9b and line 10 . . .\n\n3. Subtract line 2 from\nline 1 Not less than 0 . . . .\n\n4. Reserved . . . . . . . .\n\n5. Enter amount from Schedule B, line 35 If there is\nno entry in Schedule B, line 35 or if not filing\nSchedule B, enter the amount\nfrom Form 1, line 20 . . . . .\n\n6. Enter the amount from Schedule D, line 19 Not\nless than 0 (If filing Schedule D-IS, Installment\nSales, see the Schedule D-IS instructions, available\nat mass .gov/dor,\nfor the amount to enter in\nline 6 .) . . . . . . . . . .\n\n7. Add lines 3 through 6 . . .",
    )
    source_limit_single = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0087",
        "If single and line 7 of the line 27 Mass AGI work-\nsheet is $14,000 or less you may qualify for the\nLimited Income Credit.",
    )
    source_limit_mfj = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0087",
        "If married and filing a joint\nreturn and line 7 of the LIne 27 Massachusetts\nAGI worksheet is less than or equal to the follow-\ning amounts, you may qualify for the Limited In-\ncome Credit. Complete the Form 1, line 29 work-\nsheet to see if you may qualify for the Limited In-\ncome Credit.\n\n• $28,700 with 0 dependents;",
    )
    source_limit_hoh = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0087",
        "If Head of Household and line 7 of the Line 27 Mas-\nsachusetts AGI worksheet is less than or equal to the\nfollowing amounts, you may qualify for the Limited\nIncome Credit. Complete the Form 1, Line 29 work-\nsheet to see if you may qualify for the Limited In-\ncome Credit.\n\n• $25,200 with 0 dependents;",
    )
    source_limit_dep = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0087",
        "If the number of dependents is more than 6, add\n$1,750 per additional dependent.",
    )
    source_ws_29 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0088",
        "Form 1, Line 29 Worksheet. Limited Income\nCredit (Only if Single, Head of Household, or\nMarried Filing Jointly)\n\n1. Enter amount from line 7 of\nMassachusetts AGI\nWorksheet . . . . . . . . .\n\n2. Enter $8,000 if single If married and filing a joint\nreturn, multiply the number of dependents (from\nForm 1, line 2b) by $1,000 and add $16,400 to that\namount If head of household, multiply the number\nof dependents (from Form 1, line 2b) by $1,000\nand add $14,400 to that amount\nand enter the result here . . .\n\n3. Subtract line 2 from\nline 1 . . . . . . . . . . .\n\n4. Enter in line 4 the amount of tax from Form 1,\nline 28 less any Credit Recapture Amount entered in\nline 25 and/or Additional Tax\non Installment Sales in line 26 .\n\n5. Multiply line 3 by 10%\n( .10) . . . . . . . . . . .\n\n6. If line 4 is smaller than line 5, you are not eligible\nfor this credit Enter 0 If line 4 is larger than\nline 5, subtract line 5 from line 4 and enter\nresult here and\non Form 1, line 29 . . . . .",
    )

    if is_mfs == "married_filing_separately":
        return no_value(evidence=[source_form, source_ws_29])

    if (
        is_single != "single"
        and is_hoh != "head_of_household"
        and is_mfj != "married_filing_jointly"
    ):
        return no_value(evidence=[source_form, source_ws_29])

    if no_tax_status:
        return no_value(evidence=[source_form, source_nts])

    line_10_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_17",
        type="boolean",
    )
    line_10_amount = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_10_signed = -line_10_amount if line_10_is_loss else line_10_amount
    sched_e_abandoned = semantic_value(
        context,
        "abandoned_building_renovation_deduction",
        type="money",
        blank="zero",
    )
    sched_c_net = semantic_value(context, "net_profit_or_loss", type="money")
    sched_c_abandoned = dollars(0)
    if sched_c_net is not None and sched_c_net != dollars(0):
        sched_c_abandoned_in = fact(
            context,
            "schedule_c_abandoned_building_renovation_deduction",
            type="money",
            label="Schedule C, line 30 Abandoned Building Renovation Deduction",
            description="Abandoned Building Renovation Deduction claimed on Schedule C, line 30.",
        )
        if sched_c_abandoned_in is not None:
            sched_c_abandoned = abs(sched_c_abandoned_in)
    abandoned_building_amt = abs(sched_e_abandoned) + sched_c_abandoned
    agi_ws_line_1 = max(line_10_signed + abandoned_building_amt, dollars(0))

    sched_y_2 = semantic_value(
        context,
        "penalty_early_savings_withdrawal_deduction",
        type="money",
        blank="zero",
    )
    sched_y_3 = semantic_value(
        context,
        "deductible_alimony_paid",
        type="money",
        blank="zero",
    )
    sched_y_4a = semantic_value(
        context,
        "firefighter_police_officer_excludible_income",
        type="money",
        blank="zero",
    )
    sched_y_4b = semantic_value(
        context,
        "income_exempt_under_us_tax_treaty",
        type="money",
        blank="zero",
    )
    sched_y_5 = semantic_value(
        context,
        "moving_expenses_armed_forces_deduction",
        type="money",
        blank="zero",
    )
    sched_y_6 = semantic_value(
        context,
        "medical_savings_account_deduction",
        type="money",
        blank="zero",
    )
    sched_y_7 = semantic_value(
        context,
        "self_employed_health_insurance_deduction",
        type="money",
        blank="zero",
    )
    sched_y_8 = semantic_value(
        context,
        "health_savings_accounts_deduction",
        type="money",
        blank="zero",
    )
    sched_y_9a = semantic_value(
        context,
        "certain_qualified_deductions_from_us_form_1040",
        type="money",
        blank="zero",
    )
    sched_y_9b = semantic_value(
        context,
        "certain_business_expenses_from_us_form_1040",
        type="money",
        blank="zero",
    )
    sched_y_10 = semantic_value(
        context,
        "student_loan_interest_deduction",
        type="money",
        blank="zero",
    )
    agi_ws_line_2 = (
        sched_y_2
        + sched_y_3
        + sched_y_4a
        + sched_y_4b
        + sched_y_5
        + sched_y_6
        + sched_y_7
        + sched_y_8
        + sched_y_9a
        + sched_y_9b
        + sched_y_10
    )

    agi_ws_line_3 = max(agi_ws_line_1 - agi_ws_line_2, dollars(0))

    sched_b_line_35 = semantic_value(
        context,
        "adjusted_gross_interest_dividends_and_certain_capital_gains",
        type="money",
    )
    if sched_b_line_35 is not None:
        agi_ws_line_5 = sched_b_line_35
    else:
        agi_ws_line_5 = field(
            context,
            "ma.source_documents.2025_form_1.page_2.field_28",
            type="money",
            blank="zero",
        )

    is_filing_d_is = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_5",
        type="boolean",
    )
    if is_filing_d_is:
        d_is_line_22 = semantic_value(
            context,
            "subtotal_subtract_line_21_from_line_20",
            type="money",
            blank="zero",
        )
        d_is_col_a = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_a",
            type="money",
            blank="zero",
        )
        d_is_col_b = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_b",
            type="money",
            blank="zero",
        )
        d_is_col_c = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_c",
            type="money",
            blank="zero",
        )
        d_is_col_d = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_d",
            type="money",
            blank="zero",
        )
        d_is_col_e = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_e",
            type="money",
            blank="zero",
        )
        d_is_col_f = semantic_value(
            context,
            "subtotal_subtract_line_6_from_line_5_col_f",
            type="money",
            blank="zero",
        )
        agi_ws_line_6 = max(
            d_is_line_22
            + d_is_col_a
            + d_is_col_b
            + d_is_col_c
            + d_is_col_d
            + d_is_col_e
            + d_is_col_f,
            dollars(0),
        )
    else:
        sched_d_line_19 = semantic_value(
            context,
            "capital_gains_subtotal_line_19_amount",
            type="money",
            blank="zero",
        )
        agi_ws_line_6 = max(sched_d_line_19, dollars(0))

    ws_1 = agi_ws_line_3 + agi_ws_line_5 + agi_ws_line_6

    dependents = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_51",
        type="whole_number",
        blank="zero",
    )

    if is_single == "single":
        upper_limit = dollars(14000)
        ws_2 = dollars(8000)
        limit_source = source_limit_single
    elif is_hoh == "head_of_household":
        upper_limit = dollars(25200) + dollars(1750) * dependents
        ws_2 = dollars(14400) + dollars(1000) * dependents
        limit_source = source_limit_hoh
    else:
        upper_limit = dollars(28700) + dollars(1750) * dependents
        ws_2 = dollars(16400) + dollars(1000) * dependents
        limit_source = source_limit_mfj

    if ws_1 <= ws_2:
        return no_value(
            evidence=[source_form, source_nts, source_ws_27, source_ws_29]
        )

    if ws_1 > upper_limit:
        return value(
            dollars(0),
            evidence=[
                source_form,
                source_ws_27,
                limit_source,
                source_limit_dep,
            ],
        )

    ws_3 = ws_1 - ws_2

    line_28 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_13",
        type="money",
    )
    if line_28 is None:
        return no_value(evidence=[source_form, source_ws_29])

    line_25 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_9",
        type="money",
        blank="zero",
    )
    ws_4 = max(line_28 - line_25 - line_26, dollars(0))
    ws_5 = round_dollars(ws_3 * 0.10)

    if ws_4 <= ws_5:
        return value(
            dollars(0),
            evidence=[
                source_form,
                source_ws_27,
                source_ws_29,
                limit_source,
                source_limit_dep,
            ],
        )

    return value(
        round_dollars(ws_4 - ws_5),
        evidence=[
            source_form,
            source_ws_27,
            source_ws_29,
            limit_source,
            source_limit_dep,
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_15",
    type="money",
    mode="calculated",
    provides="return.taxes_paid_to_other_jurisdictions_credit",
)
def taxes_paid_to_other_jurisdictions_credit(context):
    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_10",
        type="boolean",
    )
    source_form = embedded(
        "30 Income tax due to another state or jurisdiction (from worksheet). Not less than 0. Enclose Schedule OJC"
    )
    source_nts = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0085",
        "If you qualify for No Tax Status, fill in the oval in\nline 27, enter 0 in line 28 and omit lines 29 through\n31.",
    )
    if no_tax_status:
        return no_value(evidence=[source_form, source_nts])

    source_line_30 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0089",
        "If any of the income reported on this return is sub-\nject to taxation in another state or jurisdiction and\nyou have filed a return and paid taxes in the other\nstate or jurisdiction, complete the following work-\nsheet and enter the amount of credit in line 30.",
    )
    source_separate = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0089",
        "You must complete separate worksheets if you\nhad 5.0% income and interest income (other than\ninterest from Massachusetts banks), dividends or\ncapital gain income taxed by another jurisdiction.\nIf you use this worksheet to calculate a credit for\ninterest income (other than interest from Massa-\nchusetts banks), dividends or capital gain income,\nsubstitute interest income (other than interest\nfrom Massachusetts banks), dividends or capital\ngain income for 5.0% income in line 1 of the work-\nsheet. You must also substitute Schedule B, line 7\n(interest and dividend income) and Schedule B,\nline 13c (taxable 8.5% and 12% capital gains) or\nSchedule D, line 13, (gross long-term capital gains\nand losses), but not less than 0, for Form 1, line 10\nin line 2 of the worksheet, and the total of Form 1,\nline 20 multiplied by 0.05 (tax on interest and divi-\ndend income) and Form 1, line 23 (8.5% and 12%\ntax) or line 24 (tax on long-term capital gains) for\nForm 1, line 19 in line 4 of the worksheet.\n\nIf completing multiple worksheets, the amount\ncalculated as an Other Jurisdiction Credit on each\nworksheet should be combined for the total allow-\nable Other Jurisdiction Credit.",
    )
    source_opt = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0089",
        "If you choose to pay the optional 5.85% tax\nrate, substitute 0.0585 for 0.05 in line 4 of the\nworksheet.",
    )
    source_ws = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0090",
        "1. Enter the total 5 .0% income included in\nForm 1, line 10 subject to\nincome tax in another\njurisdiction . . . . . . . .\n\n2. Enter the total of\nForm 1, line 10 . . . . . . .\n3. Divide line 1 by line 2\nNot greater than 1 . . . . . .\n\n4. Multiply Form 1, line\n19 by 0 .05 . . . . . . . . .\n\n5. Enter any Limited In-\ncome Credit from Form 1,\nline 29 . . . . . . . . . .\n\n6. Subtract line 5 from\nline 4 . . . . . . . . . . .\n\n7. Multiply line 6 by line 3 . .\n\n8. Enter the amount of tax due to another\njurisdiction on income also reported on this return\nbefore credits and payments This includes pay-\nments made under the Rhode Island Temporary Dis-\nability Insurance Act, if applicable If you are\nclaiming a credit for tax due to Canada or a Province\nof Canada, the amount reported on this line must be\nreduced by the amount claimed as a foreign tax\ncredit on U .S Form\n1040, Schedule 3, line 1 . . .\n\n9. Enter the smaller of lines 7 or 8\nhere and on Form 1,\nline 30 . . . . . . . . . .",
    )

    is_optional_rate = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_30",
        type="boolean",
    )
    rate = 0.0585 if is_optional_rate else 0.05
    line_29 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_14",
        type="money",
        blank="zero",
    )

    total_credit = dollars(0)
    any_applicable = False

    # Worksheet 1: 5.0% income
    line_10_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_17",
        type="boolean",
    )
    line_10_amount = field(
        context,
        "ma.source_documents.2025_form_1.page_2.field_18",
        type="money",
    )
    ws1_line_2 = (
        line_10_amount
        if line_10_amount is not None
        and not line_10_is_loss
        and line_10_amount > dollars(0)
        else dollars(0)
    )
    if ws1_line_2 > dollars(0):
        ws1_line_1 = fact(
            context,
            "return.other_jurisdiction_credit.five_percent_income_subject_to_tax",
            type="money",
            label="5.0% income subject to tax in another jurisdiction",
            description="Total 5.0% income included in Form 1, line 10 that is subject to income tax in another state or jurisdiction.",
        )
        if ws1_line_1 is not None and ws1_line_1 > dollars(0):
            any_applicable = True
            ws1_line_3 = min(ws1_line_1 / ws1_line_2, 1)
            line_19 = field(
                context,
                "ma.source_documents.2025_form_1.page_2.field_27",
                type="money",
                blank="zero",
            )
            ws1_line_4 = line_19 * rate
            ws1_line_6 = max(ws1_line_4 - line_29, dollars(0))
            ws1_line_7 = round_dollars(ws1_line_6 * ws1_line_3)
            ws1_tax_due = fact(
                context,
                "return.other_jurisdiction_credit.five_percent_tax_due",
                type="money",
                label="Tax due to another jurisdiction on 5.0% income (before credits and payments)",
                description="Amount of tax due to another jurisdiction on 5.0% income also reported on this return before credits and payments, including Rhode Island Temporary Disability Insurance Act payments if applicable (from Schedule OJC 'Total tax due' column for 5.0% income).",
            )
            ws1_canadian_ftc = fact(
                context,
                "return.other_jurisdiction_credit.five_percent_canadian_foreign_tax_credit",
                type="money",
                label="U.S. foreign tax credit claimed for Canadian tax on 5.0% income (U.S. Form 1040, Schedule 3, line 1)",
                description="If claiming a credit for tax due to Canada or a province of Canada on 5.0% income, enter the amount claimed as a foreign tax credit on U.S. Form 1040, Schedule 3, line 1.",
            )
            ws1_ftc = (
                ws1_canadian_ftc
                if ws1_canadian_ftc is not None
                else dollars(0)
            )
            ws1_line_8 = (
                max(ws1_tax_due - ws1_ftc, dollars(0))
                if ws1_tax_due is not None
                else dollars(0)
            )
            ws1_line_9 = max(min(ws1_line_7, ws1_line_8), dollars(0))
            total_credit = total_credit + ws1_line_9

    # Worksheet 2: Schedule B interest (other than MA banks), dividends, and 8.5%/12% capital gains
    sched_b_line_7 = semantic_value(
        context,
        "interest_and_dividends_subtotal_before_deductions",
        type="money",
        blank="zero",
    )
    sched_b_line_13c = semantic_value(
        context,
        "short_term_capital_gains_after_exclusions",
        type="money",
        blank="zero",
    )
    ws2_line_2 = max(sched_b_line_7 + sched_b_line_13c, dollars(0))
    if ws2_line_2 > dollars(0):
        ws2_line_1 = fact(
            context,
            "return.other_jurisdiction_credit.schedule_b_income_subject_to_tax",
            type="money",
            label="Interest (other than MA banks), dividends, and 8.5%/12% capital gains subject to tax in another jurisdiction",
            description="Interest income (other than from Massachusetts banks), dividends, and 8.5%/12% capital gains reported on Schedule B that are subject to income tax in another state or jurisdiction, calculated as if earned in Massachusetts.",
        )
        if ws2_line_1 is not None and ws2_line_1 > dollars(0):
            any_applicable = True
            ws2_line_3 = min(ws2_line_1 / ws2_line_2, 1)
            line_20 = field(
                context,
                "ma.source_documents.2025_form_1.page_2.field_28",
                type="money",
                blank="zero",
            )
            line_23 = field(
                context,
                "ma.source_documents.2025_form_1.page_2.field_36",
                type="money",
                blank="zero",
            )
            ws2_line_4 = line_20 * rate + line_23
            ws2_line_6 = max(ws2_line_4 - line_29, dollars(0))
            ws2_line_7 = round_dollars(ws2_line_6 * ws2_line_3)
            ws2_tax_due = fact(
                context,
                "return.other_jurisdiction_credit.schedule_b_tax_due",
                type="money",
                label="Tax due to another jurisdiction on Schedule B income (before credits and payments)",
                description="Amount of tax due to another jurisdiction on Schedule B interest (other than MA banks), dividends, and 8.5%/12% capital gains also reported on this return before credits and payments.",
            )
            ws2_canadian_ftc = fact(
                context,
                "return.other_jurisdiction_credit.schedule_b_canadian_foreign_tax_credit",
                type="money",
                label="U.S. foreign tax credit claimed for Canadian tax on Schedule B income (U.S. Form 1040, Schedule 3, line 1)",
                description="If claiming a credit for tax due to Canada or a province of Canada on Schedule B income, enter the amount claimed as a foreign tax credit on U.S. Form 1040, Schedule 3, line 1.",
            )
            ws2_ftc = (
                ws2_canadian_ftc
                if ws2_canadian_ftc is not None
                else dollars(0)
            )
            ws2_line_8 = (
                max(ws2_tax_due - ws2_ftc, dollars(0))
                if ws2_tax_due is not None
                else dollars(0)
            )
            ws2_line_9 = max(min(ws2_line_7, ws2_line_8), dollars(0))
            total_credit = total_credit + ws2_line_9

    # Worksheet 3: Schedule D / Schedule D-IS long-term capital gains
    is_filing_d_is = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_5",
        type="boolean",
    )
    if is_filing_d_is:
        d_is_line_14_raw = semantic_value(
            context,
            "subtotal_subtract_lines_12_and_13_from_line_11",
            type="money",
            blank="zero",
        )
        d_is_line_14_is_loss = semantic_value(
            context,
            "subtotal_subtract_lines_12_and_13_from_line_11_is_loss",
            type="boolean",
        )
        d_is_line_14 = (
            -abs(d_is_line_14_raw)
            if d_is_line_14_is_loss
            else d_is_line_14_raw
        )
        d_is_line_13 = semantic_value(
            context,
            "long_term_gain_installment_sales_1996_through_2002",
            type="money",
            blank="zero",
        )
        ws3_line_2 = max(d_is_line_14 + d_is_line_13, dollars(0))
    else:
        sched_d_line_13_raw = semantic_value(
            context,
            "capital_gains_subtotal_after_collectibles_amount",
            type="money",
        )
        sched_d_line_13_is_loss = semantic_value(
            context,
            "capital_gains_subtotal_after_collectibles_is_loss",
            type="boolean",
        )
        ws3_line_2 = (
            sched_d_line_13_raw
            if sched_d_line_13_raw is not None
            and not sched_d_line_13_is_loss
            and sched_d_line_13_raw > dollars(0)
            else dollars(0)
        )

    if ws3_line_2 > dollars(0):
        ws3_line_1 = fact(
            context,
            "return.other_jurisdiction_credit.schedule_d_income_subject_to_tax",
            type="money",
            label="Long-term capital gains subject to tax in another jurisdiction",
            description="Long-term capital gain income reported on Schedule D (or Schedule D-IS) that is subject to income tax in another state or jurisdiction, calculated as if earned in Massachusetts.",
        )
        if ws3_line_1 is not None and ws3_line_1 > dollars(0):
            any_applicable = True
            ws3_line_3 = min(ws3_line_1 / ws3_line_2, 1)
            line_24 = field(
                context,
                "ma.source_documents.2025_form_1.page_3.field_6",
                type="money",
                blank="zero",
            )
            ws3_line_4 = line_24
            ws3_line_6 = max(ws3_line_4 - line_29, dollars(0))
            ws3_line_7 = round_dollars(ws3_line_6 * ws3_line_3)
            ws3_tax_due = fact(
                context,
                "return.other_jurisdiction_credit.schedule_d_tax_due",
                type="money",
                label="Tax due to another jurisdiction on long-term capital gains (before credits and payments)",
                description="Amount of tax due to another jurisdiction on long-term capital gains also reported on this return before credits and payments.",
            )
            ws3_canadian_ftc = fact(
                context,
                "return.other_jurisdiction_credit.schedule_d_canadian_foreign_tax_credit",
                type="money",
                label="U.S. foreign tax credit claimed for Canadian tax on long-term capital gains (U.S. Form 1040, Schedule 3, line 1)",
                description="If claiming a credit for tax due to Canada or a province of Canada on long-term capital gains, enter the amount claimed as a foreign tax credit on U.S. Form 1040, Schedule 3, line 1.",
            )
            ws3_ftc = (
                ws3_canadian_ftc
                if ws3_canadian_ftc is not None
                else dollars(0)
            )
            ws3_line_8 = (
                max(ws3_tax_due - ws3_ftc, dollars(0))
                if ws3_tax_due is not None
                else dollars(0)
            )
            ws3_line_9 = max(min(ws3_line_7, ws3_line_8), dollars(0))
            total_credit = total_credit + ws3_line_9

    if not any_applicable:
        return no_value(
            evidence=[
                source_form,
                source_line_30,
                source_separate,
                source_opt,
                source_ws,
            ]
        )

    return value(
        max(total_credit, dollars(0)),
        evidence=[
            source_form,
            source_line_30,
            source_separate,
            source_opt,
            source_ws,
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_16",
    type="money",
    mode="copied",
)
def other_credits_from_schedule_cms(context):
    source_form = embedded("31 Other credits (from Schedule CMS)")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0091",
        "Enter the total from Schedule CMS, Credit Man\u00ad\nager Schedule.",
    )
    source_nts = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0085",
        "If you qualify for No Tax Status, fill in the oval in\nline 27, enter 0 in line 28 and omit lines 29 through\n31. Also, enter 0 in line 32 and complete Form 1.\nHowever, if there is an amount entered in line 25,\nCredit Recapture Amount and/or line 26, Addi-\ntional Tax on Installment Sale, enter that amount\nin line 28 and complete line 31.",
    )
    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_10",
        type="boolean",
    )
    if no_tax_status:
        line_25 = field(
            context,
            "ma.source_documents.2025_form_1.page_3.field_8",
            type="money",
            blank="zero",
        )
        line_26 = field(
            context,
            "ma.source_documents.2025_form_1.page_3.field_9",
            type="money",
            blank="zero",
        )
        if line_25 + line_26 <= dollars(0):
            return no_value(evidence=[source_form, source_nts])
    amount = semantic_value(
        context,
        "total_credits_taken_this_year",
        type="money",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(amount, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_17",
    type="money",
    mode="calculated",
    provides="return.income_tax_after_credits",
)
def income_tax_after_credits(context):
    line_28 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_13",
        type="money",
    )
    source_form = embedded(
        "32 INCOME TAX AFTER CREDITS. Subtract total of lines 29 through 31 from line 28. Not less than 0"
    )
    if line_28 is None:
        return no_value(evidence=[source_form])
    line_29 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_16",
        type="money",
        blank="zero",
    )
    total_credits = line_29 + line_30 + line_31
    return value(
        max(dollars(0), line_28 - total_credits),
        evidence=[source_form],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_18",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_organ_transplant(context):
    amount = fact(
        context,
        "return.voluntary_contributions.organ_transplant",
        type="money",
        label="Contribution to the Organ Transplant Fund",
        description="Voluntary contribution; this amount is added to your tax",
    )
    return value(amount, evidence=[embedded("b. Organ Transplant")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_19",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_hiv_hepatitis_fund(context):
    amount = fact(
        context,
        "return.voluntary_contributions.massachusetts_public_health_hiv_and_hepatitis_fund",
        type="money",
        label="Contribution to the Massachusetts Public Health HIV and Hepatitis Fund",
        description="Voluntary contribution; this amount is added to your tax",
    )
    return value(
        amount,
        evidence=[embedded("c. Massachusetts Public Health HIV and Hepatitis Fund")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_20",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_us_olympic(context):
    amount = fact(
        context,
        "return.voluntary_contributions.massachusetts_us_olympic",
        type="money",
        label="Contribution to the Massachusetts U.S. Olympic Fund",
        description="Voluntary contribution; this amount is added to your tax",
    )
    return value(amount, evidence=[embedded("d. Massachusetts U.S. Olympic")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_21",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_military_family_relief(context):
    amount = fact(
        context,
        "return.voluntary_contributions.massachusetts_military_family_relief",
        type="money",
        label="Contribution to the Massachusetts Military Family Relief Fund",
        description="Voluntary contribution; this amount is added to your tax",
    )
    return value(
        amount, evidence=[embedded("e. Massachusetts Military Family Relief")]
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_22",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_homeless_animal_care(context):
    amount = fact(
        context,
        "return.voluntary_contributions.homeless_animal_prevention_and_care",
        type="money",
        label="Contribution to the Homeless Animal Prevention and Care Fund",
        description="Voluntary contribution; this amount is added to your tax",
    )
    return value(
        amount, evidence=[embedded("f. Homeless Animal Prevention And Care.")]
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_23",
    type="money",
    mode="calculated",
    provides="return.voluntary_contributions.total",
)
def voluntary_contributions_total_line_33(context):
    source = embedded("Total. Add lines 33a through 33f")
    raw_a = field(context, "ma.source_documents.2025_form_1.page_3.field_34", type="money")
    raw_b = field(context, "ma.source_documents.2025_form_1.page_3.field_18", type="money")
    raw_c = field(context, "ma.source_documents.2025_form_1.page_3.field_19", type="money")
    raw_d = field(context, "ma.source_documents.2025_form_1.page_3.field_20", type="money")
    raw_e = field(context, "ma.source_documents.2025_form_1.page_3.field_21", type="money")
    raw_f = field(context, "ma.source_documents.2025_form_1.page_3.field_22", type="money")
    if (
        raw_a is None
        and raw_b is None
        and raw_c is None
        and raw_d is None
        and raw_e is None
        and raw_f is None
    ):
        return no_value(evidence=[source])
    line_a = field(context, "ma.source_documents.2025_form_1.page_3.field_34", type="money", blank="zero")
    line_b = field(context, "ma.source_documents.2025_form_1.page_3.field_18", type="money", blank="zero")
    line_c = field(context, "ma.source_documents.2025_form_1.page_3.field_19", type="money", blank="zero")
    line_d = field(context, "ma.source_documents.2025_form_1.page_3.field_20", type="money", blank="zero")
    line_e = field(context, "ma.source_documents.2025_form_1.page_3.field_21", type="money", blank="zero")
    line_f = field(context, "ma.source_documents.2025_form_1.page_3.field_22", type="money", blank="zero")
    total = line_a + line_b + line_c + line_d + line_e + line_f
    return value(total, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_24",
    type="money",
    mode="calculated",
    provides="return.use_tax",
)
def use_tax_line_34(context):
    source_form = embedded(
        "34 Use tax due on Internet, mail order and other out-of-state purchases (from worksheet)"
    )
    source_safe_harbor_intro = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0093",
        "Taxpayers may choose the safe-harbor option for\npurchases of individual items each having a total\nsales price of less than $1,000.",
    )
    source_safe_harbor_rules = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0093",
        "If the Massachusetts AGI per return* is more than\n$100,000, multiply by .000625.\n\n*From line 7 of Massachusetts AGI worksheet.\n\nIf you did not purchase any items with a total\nsales price of $1,000 or more, you may enter the\nsafe-harbor amount from the table above directly\non Form 1, line 34.\n\nComplete the following Form 1, line 34 Worksheet\nto calculate your use tax if you are not reporting\na safe-harbor amount or if you purchased any\nindividual items with a sales price of $1,000 or\nmore. If you did purchase items with a sales price\nover $1,000 and you are reporting a safe-harbor\namount, add the amount from the worksheet line\n4 to the safe-harbor amount.",
    )
    source_ws_27 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0084",
        "1. Enter your total 5 .0% income from Form 1, line\n10 Not less than 0 (Add back any Abandoned\nBuilding Renovation deduction claimed on\nSchedule(s) C and/or E before\nentering an amount in line 1 .) .\n\n2. Add Schedule Y, lines 2\nthrough 9b and line 10 . . .\n\n3. Subtract line 2 from\nline 1 Not less than 0 . . . .\n\n4. Reserved . . . . . . . .\n\n5. Enter amount from Schedule B, line 35 If there is\nno entry in Schedule B, line 35 or if not filing\nSchedule B, enter the amount\nfrom Form 1, line 20 . . . . .\n\n6. Enter the amount from Schedule D, line 19 Not\nless than 0 (If filing Schedule D-IS, Installment\nSales, see the Schedule D-IS instructions, available\nat mass .gov/dor,\nfor the amount to enter in\nline 6 .) . . . . . . . . . .\n\n7. Add lines 3 through 6 . . .",
    )
    source_ws_34 = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0094",
        "1. Total of purchases in 2025\nsubject to Massachusetts\nuse tax . . . . . . . . . .\n\n2. Use tax Multiply line 1\nby .0625 (6 .25%) . . . . . .\n\n3. Credit for sales/use tax paid to other states or ju-\nrisdictions Add the amount of any sales/use tax\npaid to another state or jurisdiction, or 6 .25% of the\nsales price, whichever is less, on\neach purchase reported in line 1\n\n4. Total amount due Subtract line 3 from line 2 Not\nless than 0 Enter\nhere and on Form 1, line 34 . .",
    )

    elect_safe_harbor = election(
        context,
        "return.use_tax.elect_safe_harbor",
        label="Elect safe-harbor use tax reporting for purchases under $1,000",
        description="Choose the safe-harbor option to self-report estimated Massachusetts use tax based on Massachusetts AGI for purchases of individual items each having a total sales price of less than $1,000.",
    )

    if elect_safe_harbor:
        line_10_is_loss = field(
            context,
            "ma.source_documents.2025_form_1.page_2.field_17",
            type="boolean",
        )
        line_10_amount = field(
            context,
            "ma.source_documents.2025_form_1.page_2.field_18",
            type="money",
            blank="zero",
        )
        line_10_signed = -line_10_amount if line_10_is_loss else line_10_amount
        sched_e_abandoned = semantic_value(
            context,
            "abandoned_building_renovation_deduction",
            type="money",
            blank="zero",
        )
        sched_c_net = semantic_value(context, "net_profit_or_loss", type="money")
        sched_c_abandoned = dollars(0)
        if sched_c_net is not None and sched_c_net != dollars(0):
            sched_c_abandoned_in = fact(
                context,
                "schedule_c_abandoned_building_renovation_deduction",
                type="money",
                label="Schedule C, line 30 Abandoned Building Renovation Deduction",
                description="Abandoned Building Renovation Deduction claimed on Schedule C, line 30.",
            )
            if sched_c_abandoned_in is not None:
                sched_c_abandoned = abs(sched_c_abandoned_in)
        abandoned_building_amt = abs(sched_e_abandoned) + sched_c_abandoned
        agi_ws_line_1 = max(line_10_signed + abandoned_building_amt, dollars(0))

        sched_y_2 = semantic_value(
            context,
            "penalty_early_savings_withdrawal_deduction",
            type="money",
            blank="zero",
        )
        sched_y_3 = semantic_value(
            context,
            "deductible_alimony_paid",
            type="money",
            blank="zero",
        )
        sched_y_4a = semantic_value(
            context,
            "firefighter_police_officer_excludible_income",
            type="money",
            blank="zero",
        )
        sched_y_4b = semantic_value(
            context,
            "income_exempt_under_us_tax_treaty",
            type="money",
            blank="zero",
        )
        sched_y_5 = semantic_value(
            context,
            "moving_expenses_armed_forces_deduction",
            type="money",
            blank="zero",
        )
        sched_y_6 = semantic_value(
            context,
            "medical_savings_account_deduction",
            type="money",
            blank="zero",
        )
        sched_y_7 = semantic_value(
            context,
            "self_employed_health_insurance_deduction",
            type="money",
            blank="zero",
        )
        sched_y_8 = semantic_value(
            context,
            "health_savings_accounts_deduction",
            type="money",
            blank="zero",
        )
        sched_y_9a = semantic_value(
            context,
            "certain_qualified_deductions_from_us_form_1040",
            type="money",
            blank="zero",
        )
        sched_y_9b = semantic_value(
            context,
            "certain_business_expenses_from_us_form_1040",
            type="money",
            blank="zero",
        )
        sched_y_10 = semantic_value(
            context,
            "student_loan_interest_deduction",
            type="money",
            blank="zero",
        )
        agi_ws_line_2 = (
            sched_y_2
            + sched_y_3
            + sched_y_4a
            + sched_y_4b
            + sched_y_5
            + sched_y_6
            + sched_y_7
            + sched_y_8
            + sched_y_9a
            + sched_y_9b
            + sched_y_10
        )

        agi_ws_line_3 = max(agi_ws_line_1 - agi_ws_line_2, dollars(0))

        sched_b_line_35 = semantic_value(
            context,
            "adjusted_gross_interest_dividends_and_certain_capital_gains",
            type="money",
        )
        if sched_b_line_35 is not None:
            agi_ws_line_5 = sched_b_line_35
        else:
            agi_ws_line_5 = field(
                context,
                "ma.source_documents.2025_form_1.page_2.field_28",
                type="money",
                blank="zero",
            )

        is_filing_d_is = field(
            context,
            "ma.source_documents.2025_form_1.page_3.field_5",
            type="boolean",
        )
        if is_filing_d_is:
            d_is_line_22 = semantic_value(
                context,
                "subtotal_subtract_line_21_from_line_20",
                type="money",
                blank="zero",
            )
            d_is_col_a = semantic_value(
                context,
                "subtotal_subtract_line_6_from_line_5_col_a",
                type="money",
                blank="zero",
            )
            d_is_col_b = semantic_value(
                context,
                "subtotal_subtract_line_6_from_line_5_col_b",
                type="money",
                blank="zero",
            )
            d_is_col_c = semantic_value(
                context,
                "subtotal_subtract_line_6_from_line_5_col_c",
                type="money",
                blank="zero",
            )
            d_is_col_d = semantic_value(
                context,
                "subtotal_subtract_line_6_from_line_5_col_d",
                type="money",
                blank="zero",
            )
            d_is_col_e = semantic_value(
                context,
                "subtotal_subtract_line_6_from_line_5_col_e",
                type="money",
                blank="zero",
            )
            d_is_col_f = semantic_value(
                context,
                "subtotal_subtract_line_6_from_line_5_col_f",
                type="money",
                blank="zero",
            )
            agi_ws_line_6 = max(
                d_is_line_22
                + d_is_col_a
                + d_is_col_b
                + d_is_col_c
                + d_is_col_d
                + d_is_col_e
                + d_is_col_f,
                dollars(0),
            )
        else:
            sched_d_line_19 = semantic_value(
                context,
                "capital_gains_subtotal_line_19_amount",
                type="money",
                blank="zero",
            )
            agi_ws_line_6 = max(sched_d_line_19, dollars(0))

        mass_agi = max(
            agi_ws_line_3 + agi_ws_line_5 + agi_ws_line_6,
            dollars(0),
        )

        if mass_agi > dollars(100000):
            safe_harbor_tax = round_dollars(mass_agi * 0.000625)
        else:
            table_tax = lookup(
                context,
                "ma.form1.safe_harbor_use_tax_table",
                keys=[mass_agi],
                type="money",
                column="use_tax_liability",
            )
            safe_harbor_tax = table_tax if table_tax is not None else dollars(0)

        purchases_1000_or_more = fact(
            context,
            "return.use_tax.purchases_1000_or_more",
            type="money",
            label="Total 2025 taxable out-of-state purchases of individual items costing $1,000 or more",
            description="Total sales price of individual taxable items each costing $1,000 or more purchased out of state, over the Internet, or by mail order in 2025 without paying Massachusetts sales tax (Form 1, Line 34 Worksheet, line 1).",
        )
        if purchases_1000_or_more is not None and purchases_1000_or_more > dollars(0):
            ws_line_2 = round_dollars(purchases_1000_or_more * 0.0625)
            credit_1000_or_more = fact(
                context,
                "return.use_tax.other_state_tax_credit_1000_or_more",
                type="money",
                label="Credit for sales or use tax paid to other states on items costing $1,000 or more",
                description="Sum of sales or use tax paid to another U.S. state or jurisdiction, or 6.25% of the sales price, whichever is less, for each $1,000 or more purchase reported on Form 1, Line 34 Worksheet, line 1.",
            )
            ws_line_3 = (
                max(credit_1000_or_more, dollars(0))
                if credit_1000_or_more is not None
                else dollars(0)
            )
            ws_line_4 = max(ws_line_2 - ws_line_3, dollars(0))
            return value(
                safe_harbor_tax + ws_line_4,
                evidence=[
                    source_form,
                    source_safe_harbor_intro,
                    source_safe_harbor_rules,
                    source_ws_27,
                    source_ws_34,
                ],
            )

        return value(
            safe_harbor_tax,
            evidence=[
                source_form,
                source_safe_harbor_intro,
                source_safe_harbor_rules,
                source_ws_27,
            ],
        )

    taxable_purchases = fact(
        context,
        "return.use_tax.taxable_purchases",
        type="money",
        label="Total 2025 purchases subject to Massachusetts use tax",
        description="Total of 2025 Internet, mail order, and other out-of-state purchases subject to Massachusetts use tax on which Massachusetts sales tax was not paid (Form 1, Line 34 Worksheet, line 1).",
    )
    if taxable_purchases is None:
        return no_value(
            evidence=[source_form, source_safe_harbor_rules, source_ws_34]
        )
    if taxable_purchases <= dollars(0):
        return value(
            dollars(0),
            evidence=[source_form, source_safe_harbor_rules, source_ws_34],
        )
    ws_line_2 = round_dollars(taxable_purchases * 0.0625)
    other_state_credit = fact(
        context,
        "return.use_tax.other_state_tax_credit",
        type="money",
        label="Credit for sales or use tax paid to other states or jurisdictions",
        description="Sum of sales or use tax paid to another U.S. state or jurisdiction, or 6.25% of the sales price, whichever is less, for each purchase reported on Form 1, Line 34 Worksheet, line 1.",
    )
    ws_line_3 = (
        max(other_state_credit, dollars(0))
        if other_state_credit is not None
        else dollars(0)
    )
    ws_line_4 = max(ws_line_2 - ws_line_3, dollars(0))
    return value(
        ws_line_4,
        evidence=[source_form, source_safe_harbor_rules, source_ws_34],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_25",
    type="money",
    mode="calculated",
    provides="taxpayer.health_care_penalty",
)
def taxpayer_health_care_penalty_line_35a(context):
    source_form = embedded(
        "35 Health Care penalty. Not less than 0 (from worksheet). Enclose Schedule HC."
    )
    source_you = embedded("a. You")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0095",
        "If you are subject to the Health Care Penalty for\n2025 and are not appealing the application of the\npenalty, enter the penalty amount from line 8 of the\nHealth Care Penalty Worksheet in line 35a for you\nand/or line 35b for your spouse.",
    )
    at_or_below_150_fpl = semantic_value(
        context,
        "income_at_or_below_150_pct_fpl_yes",
        type="boolean",
    )
    if at_or_below_150_fpl:
        return no_value(evidence=[source_form, source_you, source_instr])

    employer_yes = semantic_value(
        context,
        "taxpayer_employer_offered_affordable_insurance_yes",
        type="boolean",
    )
    subsidized_yes = semantic_value(
        context,
        "taxpayer_eligible_subsidized_health_insurance_yes",
        type="boolean",
    )
    private_yes = semantic_value(
        context,
        "taxpayer_able_to_purchase_affordable_private_insurance_yes",
        type="boolean",
    )
    if not (employer_yes or subsidized_yes or private_yes):
        return no_value(evidence=[source_form, source_you, source_instr])

    appealing = fact(
        context,
        "taxpayer_appeal_penalty",
        type="boolean",
        label="Taxpayer appealing the health care penalty",
        description="Whether you filled in the appeal oval on Schedule HC to appeal the health care penalty.",
    )
    if appealing:
        return no_value(evidence=[source_form, source_you, source_instr])

    agi_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_41",
        type="boolean",
    )
    agi_raw = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_42",
        type="money",
    )
    if agi_raw is None:
        return no_value(evidence=[source_form, source_you, source_instr])
    ws_line_1 = -abs(agi_raw) if agi_is_loss else agi_raw

    fam_size = fact(
        context,
        "family_size",
        type="whole_number",
        label="Family size (Schedule HC, line 1c)",
        description="Family size as entered on Schedule HC, line 1c.",
    )
    if fam_size is None or fam_size < whole_number(1):
        return no_value(evidence=[source_form, source_you, source_instr])

    if fam_size == whole_number(1):
        fs_key = "1"
    elif fam_size == whole_number(2):
        fs_key = "2"
    elif fam_size == whole_number(3):
        fs_key = "3"
    elif fam_size == whole_number(4):
        fs_key = "4"
    elif fam_size == whole_number(5):
        fs_key = "5"
    elif fam_size == whole_number(6):
        fs_key = "6"
    elif fam_size == whole_number(7):
        fs_key = "7"
    else:
        fs_key = "8"
    extra_members = max(whole_number(0), fam_size - whole_number(8))
    base_a_from = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_a_from")
    base_a_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_a_to")
    base_b_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_b_to")
    base_c_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_c_to")
    base_d_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_d_to")
    base_e_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_e_to")
    if (
        base_a_from is None
        or base_a_to is None
        or base_b_to is None
        or base_c_to is None
        or base_d_to is None
        or base_e_to is None
    ):
        return no_value(evidence=[source_form, source_you, source_instr])
    add_a_from = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_a_from")
    add_a_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_a_to")
    add_b_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_b_to")
    add_c_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_c_to")
    add_d_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_d_to")
    add_e_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_e_to")
    lim_a_from = base_a_from + (add_a_from * extra_members if add_a_from is not None else dollars(0))
    lim_a_to = base_a_to + (add_a_to * extra_members if add_a_to is not None else dollars(0))
    lim_b_to = base_b_to + (add_b_to * extra_members if add_b_to is not None else dollars(0))
    lim_c_to = base_c_to + (add_c_to * extra_members if add_c_to is not None else dollars(0))
    lim_d_to = base_d_to + (add_d_to * extra_members if add_d_to is not None else dollars(0))
    lim_e_to = base_e_to + (add_e_to * extra_members if add_e_to is not None else dollars(0))

    if ws_line_1 < lim_a_from:
        return value(
            dollars(0), evidence=[source_form, source_you, source_instr]
        )
    elif ws_line_1 <= lim_a_to:
        penalty_col = "A"
    elif ws_line_1 <= lim_b_to:
        penalty_col = "B"
    elif ws_line_1 <= lim_c_to:
        penalty_col = "C"
    elif ws_line_1 <= lim_d_to:
        penalty_col = "D"
    elif ws_line_1 <= lim_e_to:
        penalty_col = "E"
    else:
        penalty_col = "F"
    ws_line_3 = lookup(context, "ma.schedulehc.table_6", keys=[penalty_col], type="money", column="monthly_penalty_amount")
    if ws_line_3 is None:
        return no_value(evidence=[source_form, source_you, source_instr])

    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Taxpayer's date of birth",
    )
    dod = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_27",
        type="date",
    )

    cov_1 = fact(
        context,
        "taxpayer_mcc_covered_january",
        type="boolean",
        label="Taxpayer had MCC health coverage in January 2025",
    )
    cov_2 = fact(
        context,
        "taxpayer_mcc_covered_february",
        type="boolean",
        label="Taxpayer had MCC health coverage in February 2025",
    )
    cov_3 = fact(
        context,
        "taxpayer_mcc_covered_march",
        type="boolean",
        label="Taxpayer had MCC health coverage in March 2025",
    )
    cov_4 = fact(
        context,
        "taxpayer_mcc_covered_april",
        type="boolean",
        label="Taxpayer had MCC health coverage in April 2025",
    )
    cov_5 = fact(
        context,
        "taxpayer_mcc_covered_may",
        type="boolean",
        label="Taxpayer had MCC health coverage in May 2025",
    )
    cov_6 = fact(
        context,
        "taxpayer_mcc_covered_june",
        type="boolean",
        label="Taxpayer had MCC health coverage in June 2025",
    )
    cov_7 = fact(
        context,
        "taxpayer_mcc_covered_july",
        type="boolean",
        label="Taxpayer had MCC health coverage in July 2025",
    )
    cov_8 = fact(
        context,
        "taxpayer_mcc_covered_august",
        type="boolean",
        label="Taxpayer had MCC health coverage in August 2025",
    )
    cov_9 = fact(
        context,
        "taxpayer_mcc_covered_september",
        type="boolean",
        label="Taxpayer had MCC health coverage in September 2025",
    )
    cov_10 = fact(
        context,
        "taxpayer_mcc_covered_october",
        type="boolean",
        label="Taxpayer had MCC health coverage in October 2025",
    )
    cov_11 = fact(
        context,
        "taxpayer_mcc_covered_november",
        type="boolean",
        label="Taxpayer had MCC health coverage in November 2025",
    )
    cov_12 = fact(
        context,
        "taxpayer_mcc_covered_december",
        type="boolean",
        label="Taxpayer had MCC health coverage in December 2025",
    )

    app_1 = (dob is None or dob <= date("2006-10-31")) and (
        dod is None or dod >= date("2025-01-31")
    )
    app_2 = (dob is None or dob <= date("2006-11-30")) and (
        dod is None or dod >= date("2025-02-28")
    )
    app_3 = (dob is None or dob <= date("2006-12-31")) and (
        dod is None or dod >= date("2025-03-31")
    )
    app_4 = (dob is None or dob <= date("2007-01-31")) and (
        dod is None or dod >= date("2025-04-30")
    )
    app_5 = (dob is None or dob <= date("2007-02-28")) and (
        dod is None or dod >= date("2025-05-31")
    )
    app_6 = (dob is None or dob <= date("2007-03-31")) and (
        dod is None or dod >= date("2025-06-30")
    )
    app_7 = (dob is None or dob <= date("2007-04-30")) and (
        dod is None or dod >= date("2025-07-31")
    )
    app_8 = (dob is None or dob <= date("2007-05-31")) and (
        dod is None or dod >= date("2025-08-31")
    )
    app_9 = (dob is None or dob <= date("2007-06-30")) and (
        dod is None or dod >= date("2025-09-30")
    )
    app_10 = (dob is None or dob <= date("2007-07-31")) and (
        dod is None or dod >= date("2025-10-31")
    )
    app_11 = (dob is None or dob <= date("2007-08-31")) and (
        dod is None or dod >= date("2025-11-30")
    )
    app_12 = (dob is None or dob <= date("2007-09-30")) and (
        dod is None or dod >= date("2025-12-31")
    )

    m1 = "skip" if not app_1 else ("covered" if cov_1 else "uninsured")
    m2 = "skip" if not app_2 else ("covered" if cov_2 else "uninsured")
    m3 = "skip" if not app_3 else ("covered" if cov_3 else "uninsured")
    m4 = "skip" if not app_4 else ("covered" if cov_4 else "uninsured")
    m5 = "skip" if not app_5 else ("covered" if cov_5 else "uninsured")
    m6 = "skip" if not app_6 else ("covered" if cov_6 else "uninsured")
    m7 = "skip" if not app_7 else ("covered" if cov_7 else "uninsured")
    m8 = "skip" if not app_8 else ("covered" if cov_8 else "uninsured")
    m9 = "skip" if not app_9 else ("covered" if cov_9 else "uninsured")
    m10 = "skip" if not app_10 else ("covered" if cov_10 else "uninsured")
    m11 = "skip" if not app_11 else ("covered" if cov_11 else "uninsured")
    m12 = "skip" if not app_12 else ("covered" if cov_12 else "uninsured")

    applicable_months = whole_number(0)
    applicable_uninsured_months = whole_number(0)
    gap_count = whole_number(0)
    gap_uninsured_months = whole_number(0)
    current_run = whole_number(0)

    for status in (m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12):
        if status == "uninsured":
            applicable_months = applicable_months + whole_number(1)
            applicable_uninsured_months = (
                applicable_uninsured_months + whole_number(1)
            )
            current_run = current_run + whole_number(1)
        elif status == "covered":
            applicable_months = applicable_months + whole_number(1)
            if current_run >= whole_number(4):
                gap_count = gap_count + whole_number(1)
                gap_uninsured_months = gap_uninsured_months + current_run
            current_run = whole_number(0)

    if current_run >= whole_number(4):
        gap_count = gap_count + whole_number(1)
        gap_uninsured_months = gap_uninsured_months + current_run

    if applicable_months == whole_number(0):
        return value(
            dollars(0), evidence=[source_form, source_you, source_instr]
        )

    if applicable_months == whole_number(12) and applicable_uninsured_months == whole_number(12):
        ws_line_4 = whole_number(0)
        ws_line_5 = applicable_months
    else:
        ws_line_4 = gap_count
        ws_line_5 = gap_uninsured_months

    ws_line_6 = ws_line_4 * whole_number(3)
    ws_line_7 = max(whole_number(0), ws_line_5 - ws_line_6)
    ws_line_8 = max(dollars(0), ws_line_3 * ws_line_7)

    return value(ws_line_8, evidence=[source_form, source_you, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_26",
    type="money",
    mode="calculated",
    provides="spouse.health_care_penalty",
)
def spouse_health_care_penalty_line_35b(context):
    source_form = embedded(
        "35 Health Care penalty. Not less than 0 (from worksheet). Enclose Schedule HC."
    )
    source_spouse = embedded("b. Spouse")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0095",
        "If you are subject to the Health Care Penalty for\n2025 and are not appealing the application of the\npenalty, enter the penalty amount from line 8 of the\nHealth Care Penalty Worksheet in line 35a for you\nand/or line 35b for your spouse.",
    )
    source_mfj = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0095",
        "If married filing a joint return and both you and\nyour spouse are subject to the penalty, separate\nHealth Care Penalty Worksheets must be filled\nout to calculate the separate penalty amounts for\nyou and your spouse, using your married filing\njointly income.",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_45",
        type="choice",
    )
    if is_mfj != "married_filing_jointly":
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )

    at_or_below_150_fpl = semantic_value(
        context,
        "income_at_or_below_150_pct_fpl_yes",
        type="boolean",
    )
    if at_or_below_150_fpl:
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )

    employer_yes = semantic_value(
        context,
        "spouse_employer_offered_affordable_insurance_yes",
        type="boolean",
    )
    subsidized_yes = semantic_value(
        context,
        "spouse_eligible_subsidized_health_insurance_yes",
        type="boolean",
    )
    private_yes = semantic_value(
        context,
        "spouse_able_to_purchase_affordable_private_insurance_yes",
        type="boolean",
    )
    if not (employer_yes or subsidized_yes or private_yes):
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )

    appealing = fact(
        context,
        "spouse_appeal_penalty",
        type="boolean",
        label="Spouse appealing the health care penalty",
        description="Whether your spouse filled in the appeal oval on Schedule HC to appeal the health care penalty.",
    )
    if appealing:
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )

    agi_is_loss = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_41",
        type="boolean",
    )
    agi_raw = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_42",
        type="money",
    )
    if agi_raw is None:
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )
    ws_line_1 = -abs(agi_raw) if agi_is_loss else agi_raw

    fam_size = fact(
        context,
        "family_size",
        type="whole_number",
        label="Family size (Schedule HC, line 1c)",
        description="Family size as entered on Schedule HC, line 1c.",
    )
    if fam_size is None or fam_size < whole_number(1):
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )

    if fam_size == whole_number(1):
        fs_key = "1"
    elif fam_size == whole_number(2):
        fs_key = "2"
    elif fam_size == whole_number(3):
        fs_key = "3"
    elif fam_size == whole_number(4):
        fs_key = "4"
    elif fam_size == whole_number(5):
        fs_key = "5"
    elif fam_size == whole_number(6):
        fs_key = "6"
    elif fam_size == whole_number(7):
        fs_key = "7"
    else:
        fs_key = "8"
    extra_members = max(whole_number(0), fam_size - whole_number(8))
    base_a_from = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_a_from")
    base_a_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_a_to")
    base_b_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_b_to")
    base_c_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_c_to")
    base_d_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_d_to")
    base_e_to = lookup(context, "ma.schedulehc.table_5", keys=[fs_key], type="money", column="col_e_to")
    if (
        base_a_from is None
        or base_a_to is None
        or base_b_to is None
        or base_c_to is None
        or base_d_to is None
        or base_e_to is None
    ):
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )
    add_a_from = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_a_from")
    add_a_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_a_to")
    add_b_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_b_to")
    add_c_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_c_to")
    add_d_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_d_to")
    add_e_to = lookup(context, "ma.schedulehc.table_5", keys=["additional"], type="money", column="col_e_to")
    lim_a_from = base_a_from + (add_a_from * extra_members if add_a_from is not None else dollars(0))
    lim_a_to = base_a_to + (add_a_to * extra_members if add_a_to is not None else dollars(0))
    lim_b_to = base_b_to + (add_b_to * extra_members if add_b_to is not None else dollars(0))
    lim_c_to = base_c_to + (add_c_to * extra_members if add_c_to is not None else dollars(0))
    lim_d_to = base_d_to + (add_d_to * extra_members if add_d_to is not None else dollars(0))
    lim_e_to = base_e_to + (add_e_to * extra_members if add_e_to is not None else dollars(0))

    if ws_line_1 < lim_a_from:
        return value(
            dollars(0),
            evidence=[source_form, source_spouse, source_instr, source_mfj],
        )
    elif ws_line_1 <= lim_a_to:
        penalty_col = "A"
    elif ws_line_1 <= lim_b_to:
        penalty_col = "B"
    elif ws_line_1 <= lim_c_to:
        penalty_col = "C"
    elif ws_line_1 <= lim_d_to:
        penalty_col = "D"
    elif ws_line_1 <= lim_e_to:
        penalty_col = "E"
    else:
        penalty_col = "F"
    ws_line_3 = lookup(context, "ma.schedulehc.table_6", keys=[penalty_col], type="money", column="monthly_penalty_amount")
    if ws_line_3 is None:
        return no_value(
            evidence=[source_form, source_spouse, source_instr, source_mfj]
        )

    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse's date of birth",
    )
    dod = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_29",
        type="date",
    )

    cov_1 = fact(
        context,
        "spouse_mcc_covered_january",
        type="boolean",
        label="Spouse had MCC health coverage in January 2025",
    )
    cov_2 = fact(
        context,
        "spouse_mcc_covered_february",
        type="boolean",
        label="Spouse had MCC health coverage in February 2025",
    )
    cov_3 = fact(
        context,
        "spouse_mcc_covered_march",
        type="boolean",
        label="Spouse had MCC health coverage in March 2025",
    )
    cov_4 = fact(
        context,
        "spouse_mcc_covered_april",
        type="boolean",
        label="Spouse had MCC health coverage in April 2025",
    )
    cov_5 = fact(
        context,
        "spouse_mcc_covered_may",
        type="boolean",
        label="Spouse had MCC health coverage in May 2025",
    )
    cov_6 = fact(
        context,
        "spouse_mcc_covered_june",
        type="boolean",
        label="Spouse had MCC health coverage in June 2025",
    )
    cov_7 = fact(
        context,
        "spouse_mcc_covered_july",
        type="boolean",
        label="Spouse had MCC health coverage in July 2025",
    )
    cov_8 = fact(
        context,
        "spouse_mcc_covered_august",
        type="boolean",
        label="Spouse had MCC health coverage in August 2025",
    )
    cov_9 = fact(
        context,
        "spouse_mcc_covered_september",
        type="boolean",
        label="Spouse had MCC health coverage in September 2025",
    )
    cov_10 = fact(
        context,
        "spouse_mcc_covered_october",
        type="boolean",
        label="Spouse had MCC health coverage in October 2025",
    )
    cov_11 = fact(
        context,
        "spouse_mcc_covered_november",
        type="boolean",
        label="Spouse had MCC health coverage in November 2025",
    )
    cov_12 = fact(
        context,
        "spouse_mcc_covered_december",
        type="boolean",
        label="Spouse had MCC health coverage in December 2025",
    )

    app_1 = (dob is None or dob <= date("2006-10-31")) and (
        dod is None or dod >= date("2025-01-31")
    )
    app_2 = (dob is None or dob <= date("2006-11-30")) and (
        dod is None or dod >= date("2025-02-28")
    )
    app_3 = (dob is None or dob <= date("2006-12-31")) and (
        dod is None or dod >= date("2025-03-31")
    )
    app_4 = (dob is None or dob <= date("2007-01-31")) and (
        dod is None or dod >= date("2025-04-30")
    )
    app_5 = (dob is None or dob <= date("2007-02-28")) and (
        dod is None or dod >= date("2025-05-31")
    )
    app_6 = (dob is None or dob <= date("2007-03-31")) and (
        dod is None or dod >= date("2025-06-30")
    )
    app_7 = (dob is None or dob <= date("2007-04-30")) and (
        dod is None or dod >= date("2025-07-31")
    )
    app_8 = (dob is None or dob <= date("2007-05-31")) and (
        dod is None or dod >= date("2025-08-31")
    )
    app_9 = (dob is None or dob <= date("2007-06-30")) and (
        dod is None or dod >= date("2025-09-30")
    )
    app_10 = (dob is None or dob <= date("2007-07-31")) and (
        dod is None or dod >= date("2025-10-31")
    )
    app_11 = (dob is None or dob <= date("2007-08-31")) and (
        dod is None or dod >= date("2025-11-30")
    )
    app_12 = (dob is None or dob <= date("2007-09-30")) and (
        dod is None or dod >= date("2025-12-31")
    )

    m1 = "skip" if not app_1 else ("covered" if cov_1 else "uninsured")
    m2 = "skip" if not app_2 else ("covered" if cov_2 else "uninsured")
    m3 = "skip" if not app_3 else ("covered" if cov_3 else "uninsured")
    m4 = "skip" if not app_4 else ("covered" if cov_4 else "uninsured")
    m5 = "skip" if not app_5 else ("covered" if cov_5 else "uninsured")
    m6 = "skip" if not app_6 else ("covered" if cov_6 else "uninsured")
    m7 = "skip" if not app_7 else ("covered" if cov_7 else "uninsured")
    m8 = "skip" if not app_8 else ("covered" if cov_8 else "uninsured")
    m9 = "skip" if not app_9 else ("covered" if cov_9 else "uninsured")
    m10 = "skip" if not app_10 else ("covered" if cov_10 else "uninsured")
    m11 = "skip" if not app_11 else ("covered" if cov_11 else "uninsured")
    m12 = "skip" if not app_12 else ("covered" if cov_12 else "uninsured")

    applicable_months = whole_number(0)
    applicable_uninsured_months = whole_number(0)
    gap_count = whole_number(0)
    gap_uninsured_months = whole_number(0)
    current_run = whole_number(0)

    for status in (m1, m2, m3, m4, m5, m6, m7, m8, m9, m10, m11, m12):
        if status == "uninsured":
            applicable_months = applicable_months + whole_number(1)
            applicable_uninsured_months = (
                applicable_uninsured_months + whole_number(1)
            )
            current_run = current_run + whole_number(1)
        elif status == "covered":
            applicable_months = applicable_months + whole_number(1)
            if current_run >= whole_number(4):
                gap_count = gap_count + whole_number(1)
                gap_uninsured_months = gap_uninsured_months + current_run
            current_run = whole_number(0)

    if current_run >= whole_number(4):
        gap_count = gap_count + whole_number(1)
        gap_uninsured_months = gap_uninsured_months + current_run

    if applicable_months == whole_number(0):
        return value(
            dollars(0),
            evidence=[source_form, source_spouse, source_instr, source_mfj],
        )

    if applicable_months == whole_number(12) and applicable_uninsured_months == whole_number(12):
        ws_line_4 = whole_number(0)
        ws_line_5 = applicable_months
    else:
        ws_line_4 = gap_count
        ws_line_5 = gap_uninsured_months

    ws_line_6 = ws_line_4 * whole_number(3)
    ws_line_7 = max(whole_number(0), ws_line_5 - ws_line_6)
    ws_line_8 = max(dollars(0), ws_line_3 * ws_line_7)

    return value(
        ws_line_8,
        evidence=[source_form, source_spouse, source_instr, source_mfj],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_27",
    type="money",
    mode="calculated",
    provides="return.health_care_penalty.total",
)
def total_health_care_penalty_line_35(context):
    source_form = embedded("a + b = 35")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0095",
        "Enter the total of lines 35a and 35b in line 35, but not\nless than 0.",
    )
    raw_35a = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_25",
        type="money",
    )
    raw_35b = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_26",
        type="money",
    )
    if raw_35a is None and raw_35b is None:
        return no_value(evidence=[source_form, source_instr])
    line_35a = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_35b = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_26",
        type="money",
        blank="zero",
    )
    return value(
        max(dollars(0), line_35a + line_35b),
        evidence=[source_form, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_28",
    type="money",
    mode="user_entry",
)
def amended_return_overpayment_from_original_return(context):
    source_form = embedded(
        "36 AMENDED RETURN ONLY. Overpayment from original return. Not less than 0. See instructions"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0096",
        "Include the amount listed on line 52 of your orig\u00ad\ninal return.",
    )
    is_amended = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_16",
        type="boolean",
    )
    if not is_amended:
        return no_value(evidence=[source_form, source_instr])
    amount = fact(
        context,
        "return.amended.overpayment_from_original_return",
        type="money",
        label="Overpayment from original return (amended return only)",
        description="Amount listed on line 52 of your original return, not less than 0.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(max(dollars(0), amount), evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_29",
    type="money",
    mode="calculated",
    provides="return.income_tax_after_credits_contributions_use_tax_and_hc_penalty",
)
def income_tax_after_credits_contributions_use_tax_and_hc_penalty(context):
    source = embedded(
        "37 INCOME TAX AFTER CREDITS, CONTRIBUTIONS, USE TAX and HC PENALTY. Add lines 32 through 36"
    )
    raw_32 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_17",
        type="money",
    )
    raw_33 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_23",
        type="money",
    )
    raw_34 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_24",
        type="money",
    )
    raw_35 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_27",
        type="money",
    )
    raw_36 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_28",
        type="money",
    )
    if (
        raw_32 is None
        and raw_33 is None
        and raw_34 is None
        and raw_35 is None
        and raw_36 is None
    ):
        return no_value(evidence=[source])
    line_32 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_17",
        type="money",
        blank="zero",
    )
    line_33 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_23",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_24",
        type="money",
        blank="zero",
    )
    line_35 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_27",
        type="money",
        blank="zero",
    )
    line_36 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_28",
        type="money",
        blank="zero",
    )
    return value(
        line_32 + line_33 + line_34 + line_35 + line_36,
        evidence=[source],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_30",
    type="money",
    mode="user_entry",
)
def withholding_from_w2(context):
    amount = fact(
        context,
        "return.withholding.w2",
        type="money",
        label="Massachusetts income tax withheld from Form(s) W-2",
        description="Total of Massachusetts income tax withheld shown in box 17 of all your Forms W-2",
    )
    return value(
        amount,
        evidence=[
            embedded("a. Form(s) W-2"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0097",
                "Add the amounts shown as Massachusetts in\u00ad\ncome tax withheld on your Form(s) W-2. Enter\nthe total on line 38a.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_31",
    type="money",
    mode="copied",
)
def withholding_from_1099(context):
    amount = semantic_value(context, "total_tax_withheld_1099", type="money")
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0098",
        "Include on line 38b any Massachusetts income tax\nwithheld from line 5 of Schedule 62-WH, Part 1:",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_32",
    type="money",
    mode="copied",
)
def withholding_from_other_forms(context):
    amount = semantic_value(context, "total_tax_withheld_w2g_k1", type="money")
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0099",
        "Include on line 38c any Massachusetts income tax\nwithheld from line 5 of Schedule 62-WH, Part 2:",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_33",
    type="money",
    mode="calculated",
    provides="return.withholding.total",
)
def withholding_total_line_38(context):
    source = embedded("Total. Add lines 38a through 38c")
    raw_a = field(context, "ma.source_documents.2025_form_1.page_3.field_30", type="money")
    raw_b = field(context, "ma.source_documents.2025_form_1.page_3.field_31", type="money")
    raw_c = field(context, "ma.source_documents.2025_form_1.page_3.field_32", type="money")
    if raw_a is None and raw_b is None and raw_c is None:
        return no_value(evidence=[source])
    line_a = field(context, "ma.source_documents.2025_form_1.page_3.field_30", type="money", blank="zero")
    line_b = field(context, "ma.source_documents.2025_form_1.page_3.field_31", type="money", blank="zero")
    line_c = field(context, "ma.source_documents.2025_form_1.page_3.field_32", type="money", blank="zero")
    return value(line_a + line_b + line_c, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_3.field_34",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_endangered_wildlife(context):
    amount = fact(
        context,
        "return.voluntary_contributions.endangered_wildlife_conservation",
        type="money",
        label="Contribution to Endangered Wildlife Conservation",
        description="Voluntary contribution; this amount is added to your tax",
    )
    return value(amount, evidence=[embedded("a. Endangered Wildlife Conservation")])

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_1",
    type="text",
    mode="copied",
)
def taxpayer_first_name_page_4(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer's first name",
    )
    return value(first_name, evidence=[embedded("TAXPAYER’S FIRST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_2",
    type="text",
    mode="copied",
)
def taxpayer_middle_initial_page_4(context):
    middle_initial = fact(
        context,
        "taxpayer.name.middle_initial",
        type="text",
        label="Taxpayer's middle initial",
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_3",
    type="text",
    mode="copied",
)
def taxpayer_last_name_page_4(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer's last name",
    )
    return value(last_name, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_4",
    type="text",
    mode="copied",
)
def taxpayer_ssn_page_4(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("TAXPAYER’S SOCIAL SECURITY NUMBER"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0050",
                "Also, enter your Social Security\nnumber on pages 2 through 4 of Form 1",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_5",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_applied_to_estimated_tax(context):
    amount = fact(
        context,
        "return.prior_year_overpayment_applied_to_estimated_tax",
        type="money",
        label="2024 overpayment applied to your 2025 estimated tax",
        description="Exact amount from your 2024 Massachusetts Form 1, line 52 or Form 1-NR/PY, line 56. Do not include any 2024 refund.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "39 2024 overpayment applied to your 2025 estimated tax (from 2024 Form 1, line 52 or Form 1-NR/PY, line 56.)"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0100",
                "Include the exact amount of any 2024 overpay\u00ad\nment you applied to your 2025 estimated taxes\nfrom your 2024 Massachusetts Form 1, line 52 or\nForm 1-NR/PY, line 56.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_6",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments(context):
    amount = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="2025 Massachusetts estimated tax payments",
        description="Total of all 2025 Massachusetts estimated income tax payments, including any fourth-quarter payment made on or before January 15, 2026. Do not include any 2024 overpayment applied to 2025 estimated tax from line 39.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "40 2025 Massachusetts estimated tax payments. Do not include line 39 amount .40"
            ),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0101",
                "If you paid Massachusetts estimated income tax\nfor 2025, enter in line 40 the total of all Massachu\u00ad\nsetts estimated tax payments.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_7",
    type="money",
    mode="user_entry",
)
def payments_made_with_extension(context):
    amount = fact(
        context,
        "return.payments_made_with_extension",
        type="money",
        label="Payments made with extension",
        description="Amount paid with Massachusetts Form M-4868 or electronic extension payment for 2025 on or before April 15, 2026.",
    )
    return value(
        amount,
        evidence=[
            embedded("41 Payments made with extension .41"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0102",
                "If you filed Massachusetts Form M-4868, Appli\u00ad\ncation for Automatic Six-Month Extension of Time\nto File Massachusetts Income Tax Return, or made\nan electronic extension payment for 2025 on or\nbefore April 15, 2026, enter in line 41 the amount\nyou paid with Massachusetts Form M-4868.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_8",
    type="money",
    mode="user_entry",
)
def amended_payments_made_with_original_return(context):
    is_amended = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_16",
        type="boolean",
    )
    source_form = embedded(
        "42 AMENDED RETURN ONLY. Payments made with original return. Not less than 0. See instructions. .42"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0103",
        "Use this line only if you are amending the original\nreturn. Enter in line 42 the amount of tax you paid\nwith the original return from line 55, \u201cTax Due.\u201d",
    )
    if not is_amended:
        return no_value(evidence=[source_form, source_instr])
    payments = fact(
        context,
        "return.amended.payments_made_with_original_return",
        type="money",
        label="Payments made with original return (amended return only)",
        description="Amount of tax paid with your original 2025 Massachusetts Form 1 from line 55, Tax Due (not less than $0).",
    )
    if payments is None:
        return no_value(evidence=[source_form, source_instr])
    return value(
        max(payments, dollars(0)),
        evidence=[source_form, source_instr],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_9",
    type="whole_number",
    mode="user_entry",
)
def earned_income_credit_qualifying_children_count(context):
    source_heading = embedded("43 EARNED INCOME CREDIT.")
    source_label = embedded("a. Number of qualifying children")
    source_note = embedded(
        "Note: You cannot claim the Earned Income Credit if your fling status is married fling separately unless you qualify for an exception (see instructions). Fill in oval if\nyou qualify for this exception."
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0104",
        "You must\nenter the number of qualifying children, if any, in\nline 43a.",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    if is_mfs == "married_filing_separately":
        mfs_exception = field(
            context,
            "ma.source_documents.2025_form_1.page_4.field_13",
            type="boolean",
        )
        if not mfs_exception:
            return no_value(
                evidence=[source_heading, source_label, source_note, source_instr]
            )
    children_count = fact(
        context,
        "return.earned_income_credit.qualifying_children_count",
        type="whole_number",
        label="Number of qualifying children for Earned Income Credit",
        description="Number of qualifying children, if any, for the Earned Income Credit (enclose Schedule DI if claiming for one or more qualifying children).",
    )
    if children_count is None:
        return no_value(evidence=[source_heading, source_label, source_instr])
    return value(
        children_count,
        evidence=[source_heading, source_label, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_10",
    type="money",
    mode="user_entry",
)
def earned_income_credit_federal_amount(context):
    source_label = embedded("b. Amount from U.S. return")
    source_note = embedded(
        "Note: You cannot claim the Earned Income Credit if your fling status is married fling separately unless you qualify for an exception (see instructions). Fill in oval if\nyou qualify for this exception."
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0104",
        "Then, enter in line 43b the federal EIC\namount from your U.S. Form 1040, line 27a.",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    if is_mfs == "married_filing_separately":
        mfs_exception = field(
            context,
            "ma.source_documents.2025_form_1.page_4.field_13",
            type="boolean",
        )
        if not mfs_exception:
            return no_value(evidence=[source_label, source_note, source_instr])
    federal_eic = fact(
        context,
        "return.earned_income_credit.federal_amount",
        type="money",
        label="Federal Earned Income Credit amount from U.S. return",
        description="Federal Earned Income Credit amount from U.S. Form 1040, line 27a (or IRS EIC Worksheet A, line 6 or Worksheet B, line 11 if claiming the Massachusetts domestic abuse filing status exception).",
    )
    if federal_eic is None:
        return no_value(evidence=[source_label, source_instr])
    return value(
        max(dollars(0), federal_eic),
        evidence=[source_label, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_11",
    type="rate",
    mode="calculated",
    provides="return.earned_income_credit.rate",
)
def earned_income_credit_rate(context):
    source_form = embedded("(See instructions) 43b × ____ = 43")
    source_note = embedded(
        "Note: You cannot claim the Earned Income Credit if your fling status is married fling separately unless you qualify for an exception (see instructions). Fill in oval if\nyou qualify for this exception."
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0104",
        "Mul\u00ad\ntiply this amount by 0.40 (40%) and enter the\nresult in line 43.",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    if is_mfs == "married_filing_separately":
        mfs_exception = field(
            context,
            "ma.source_documents.2025_form_1.page_4.field_13",
            type="boolean",
        )
        if not mfs_exception:
            return no_value(evidence=[source_form, source_note, source_instr])
    line_43b = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_10",
        type="money",
    )
    if line_43b is None:
        return no_value(evidence=[source_form, source_instr])
    return value(0.40, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_12",
    type="money",
    mode="calculated",
    provides="return.earned_income_credit",
)
def earned_income_credit(context):
    source_heading = embedded("43 EARNED INCOME CREDIT.")
    source_formula = embedded("(See instructions) 43b × ____ = 43")
    source_note = embedded(
        "Note: You cannot claim the Earned Income Credit if your fling status is married fling separately unless you qualify for an exception (see instructions). Fill in oval if\nyou qualify for this exception."
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0104",
        "Mul\u00ad\ntiply this amount by 0.40 (40%) and enter the\nresult in line 43.",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    if is_mfs == "married_filing_separately":
        mfs_exception = field(
            context,
            "ma.source_documents.2025_form_1.page_4.field_13",
            type="boolean",
        )
        if not mfs_exception:
            return no_value(
                evidence=[
                    source_heading,
                    source_formula,
                    source_note,
                    source_instr,
                ]
            )
    line_43b = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_10",
        type="money",
    )
    eic_rate = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_11",
        type="rate",
    )
    if line_43b is None or eic_rate is None:
        return no_value(evidence=[source_heading, source_formula, source_instr])
    return value(
        max(dollars(0), round_dollars(line_43b * eic_rate)),
        evidence=[source_heading, source_formula, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_13",
    type="boolean",
    mode="user_entry",
)
def earned_income_credit_mfs_exception(context):
    source_note = embedded(
        "Note: You cannot claim the Earned Income Credit if your fling status is married fling separately unless you qualify for an exception (see instructions). Fill in oval if"
    )
    source_tail = embedded("you qualify for this exception.")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0104",
        "To claim this exception, you must fill in the oval on\nline 43.",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1.page_1.field_46",
        type="choice",
    )
    if is_mfs != "married_filing_separately":
        return no_value(evidence=[source_note, source_tail, source_instr])
    qualified = fact(
        context,
        "return.earned_income_credit.is_mfs_exception_qualified",
        type="boolean",
        label="Qualifies for married filing separately Earned Income Credit exception",
        description="Whether you are filing as married filing separately and qualify for an exception to claim the Earned Income Credit (under federal separated-spouse rules or the Massachusetts domestic abuse exception).",
    )
    if qualified is None:
        return no_value(evidence=[source_note, source_tail, source_instr])
    return value(qualified, evidence=[source_note, source_tail, source_instr])

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_14",
    type="money",
    mode="calculated",
    provides="return.senior_circuit_breaker_credit",
)
def senior_circuit_breaker_credit(context):
    homeowner = semantic_value(context, "circuit_breaker_credit_homeowner", type="money")
    renter = semantic_value(context, "circuit_breaker_credit_renter", type="money")
    form_src = embedded("44 Senior Circuit Breaker Credit. Enclose Schedule CB")
    instr_src = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0105",
        "If you qualify for this credit and you are a home\u00ad\nowner, enter the amount from Schedule CB, Circuit\nBreaker Credit, line 17; if you are a renter, enter the\namount from line 21.",
    )
    if homeowner is None and renter is None:
        return no_value(evidence=[form_src, instr_src])
    home_amt = semantic_value(
        context, "circuit_breaker_credit_homeowner", type="money", blank="zero"
    )
    rent_amt = semantic_value(
        context, "circuit_breaker_credit_renter", type="money", blank="zero"
    )
    return value(home_amt + rent_amt, evidence=[form_src, instr_src])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_15",
    type="whole_number",
    mode="user_entry",
)
def child_and_family_tax_credit_dependents_count(context):
    ev_form = embedded("46 Child and Family Tax Credit. Enter number of dependents: a.")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0106",
        "Enter the number of qualified dependents in line\n46a",
    )
    mfs = field(
        context, "ma.source_documents.2025_form_1.page_1.field_46", type="choice"
    )
    if mfs == "married_filing_separately":
        return no_value(evidence=[ev_form, ev_instr])
    count = fact(
        context,
        "return.child_and_family_tax_credit.dependents_count",
        type="whole_number",
        label="Number of qualified dependents for the Child and Family Tax Credit",
        description="Dependents under age 13, dependents or a spouse physically or mentally incapable of self-care who live with you, or dependents age 65 or over or disabled",
    )
    return value(count, evidence=[ev_form, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_16",
    type="money",
    mode="calculated",
    provides="return.child_and_family_tax_credit.per_dependent_amount",
)
def child_and_family_tax_credit_per_dependent_amount(context):
    count = field(
        context, "ma.source_documents.2025_form_1.page_4.field_15", type="whole_number"
    )
    mfs = field(
        context, "ma.source_documents.2025_form_1.page_1.field_46", type="choice"
    )
    amount_src = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0106",
        "46a and multiply that amount by $440.",
    )
    mfs_src = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0106",
        "You cannot claim this credit if you file\nas married filing separately.",
    )
    if mfs is not None:
        return no_value(evidence=[mfs_src])
    if count is None or count <= 0:
        return no_value(evidence=[amount_src])
    return value(dollars(440), evidence=[amount_src])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_17",
    type="money",
    mode="calculated",
    provides="return.child_and_family_tax_credit",
)
def child_and_family_tax_credit(context):
    count = field(
        context, "ma.source_documents.2025_form_1.page_4.field_15", type="whole_number"
    )
    per_dependent = field(
        context, "ma.source_documents.2025_form_1.page_4.field_16", type="money"
    )
    src = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0106",
        "46a and multiply that amount by $440. Enter the\nresult in line 46.",
    )
    if count is None or per_dependent is None or count <= 0:
        return no_value(evidence=[src])
    return value(per_dependent * count, evidence=[src])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_18",
    type="money",
    mode="copied",
)
def other_refundable_credits_from_schedule_cms(context):
    amount = semantic_value(
        context, "total_refundable_credits_allowable_this_year", type="money"
    )
    source = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0107",
        "Enter in line 47 the amount from Schedule CMS,\nCredit Manager Schedule.",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_19",
    type="money",
    mode="calculated",
    provides="return.total_refundable_credits",
)
def total_refundable_credits(context):
    source = embedded("48 TOTAL REFUNDABLE CREDITS. Add lines 43 through 47")
    raw_43 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_12",
        type="money",
    )
    raw_44 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_14",
        type="money",
    )
    raw_46 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_17",
        type="money",
    )
    raw_47 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_18",
        type="money",
    )
    if raw_43 is None and raw_44 is None and raw_46 is None and raw_47 is None:
        return no_value(evidence=[source])
    line_43 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_12",
        type="money",
        blank="zero",
    )
    line_44 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_14",
        type="money",
        blank="zero",
    )
    line_46 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_17",
        type="money",
        blank="zero",
    )
    line_47 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_18",
        type="money",
        blank="zero",
    )
    return value(line_43 + line_44 + line_46 + line_47, evidence=[source])

@field_rule(target='ma.source_documents.2025_form_1.page_4.field_20', type='money', mode='calculated', provides='return.excess_paid_family_leave_withholding')
def excess_paid_family_leave_withholding(context):
    source_form = embedded('49 Excess Paid Family Leave withholding. See instructions')
    source_w2_elig = instruction('ma.source_documents.2025_form_1_instructions.section_0108', 'W-2 filers: If you worked for two or more Mas\xad\nsachusetts businesses that each remitted PFML\ncontributions on your behalf during the 2025 tax\nyear, and the total amount of your combined Mas\xad\nsachusetts W-2 wage income exceeded $176,100,\nyou should complete the worksheet below to de\xad\ntermine if you have excess PFML withholding.')
    source_elig_limit = instruction('ma.source_documents.2025_form_1_instructions.section_0108', 'To be eligible for\na credit the total PFML contribution amount remit\xad\nted on your behalf must exceed $810.06. If only\none employer withheld PFML contributions, and\nyour PFML contributions exceeded the proper\namount due, you must seek reimbursement from\nyour employer. You are not eligible to claim a credit\non line 49.')
    source_1099_elig = instruction('ma.source_documents.2025_form_1_instructions.section_0108', '1099-MISC workers: If you worked for one or\nmore Massachusetts businesses that remitted\nPFML contributions on your behalf based on\nyour 1099-MISC gross earnings during the 2025\ntax year, you should complete the work sheet\nbelow to determine if you have any excess PFML\ncontributions.')
    source_se_elig = instruction('ma.source_documents.2025_form_1_instructions.section_0108', 'Self-employed individuals that opt in to PFML: If\nyou are a self-employed individual that has opted\nto participate in the PFML program, your required\nPFML contributions are based on your net earn\xad\nings from self-employment. You may complete the\nworksheet below to determine if you have any ex\xad\ncess PFML contributions.')
    source_joint = instruction('ma.source_documents.2025_form_1_instructions.section_0108', 'Joint returns: The maximum PFML contribution\namount applies on an individual basis. If filing a\njoint return, figure the amount of excess PFML\nwithholding separately for each spouse and enter\nthe combined total.')
    source_ws = instruction('ma.source_documents.2025_form_1_instructions.section_0109', 'If you are eligible to claim a credit for excess PFML\ncontributions, enter in line 49 the amount of excess\nPFML contributions as determined by completing\nthe below worksheet\n\n1. Enter your income as shown on your combined\nForm W-2s If greater\nthan $176,100, then enter\n$176,100 . . . . . . . .\n\n2. W-2 PFML contribution\namount Multiply line 1 by\n0 .0046 . . . . . . . . . .\n\n3. Enter the lesser of your 1099-MISC worker net\nincome or\n($176,100 - line 1)\nIf you have a loss, enter 0 . . .\n\n4. 1099-MISC PFML contribution\namount Multiply line 3 by\n0 .0046 . . . . . . . . . .\n\n5. Enter the lesser of your self-employed opt-in net\nincome or ($176,100- (line 1 + line 3))\nIf you have a loss,\nenter 0 . . . . . . . . . .\n\n6. Self-employed opt-in PFML contribution\namount Multiply\nline 5 by 0 .0088 . . . . . .\n\n7. Total combined PFML contribution amount\nAdd lines 2, 4\nand 6 . . . . . . . . . . .\n\n8. Combine actual amounts of PFML contributions\nshown as withheld on Forms W-2, 1099-MISC and\nall amounts actually contributed by a self-employed\nindividual that opted in (No single employer can ex-\nceed the maximum PFML\ncontribution amount) . . . .\n\n9. Excess PFML Contributions withheld\nIf line 8 is equal to or less than line 7, enter zero in\nline 9 If line 8 is greater than line 7, subtract line 7\nfrom line 8 and enter\ndifference in line 9 . . . . .\n\nEnter total in line 9 on line 49 of Form 1\n\n*If filing a joint return add the amounts on line 9\nfrom each spouse’s worksheet and enter the total, in\nwhole dollars only, on line 49 of Form 1')
    all_evidence = [source_form, source_w2_elig, source_elig_limit, source_1099_elig, source_se_elig, source_joint, source_ws]
    tp_actual_pfml = fact(context, 'taxpayer.pfml.actual_contributions', type='money', label="Taxpayer's actual 2025 PFML contributions withheld or paid", description='Combined actual amounts of Massachusetts Paid Family and Medical Leave (PFML) contributions shown as withheld on your Forms W-2 and 1099-MISC and all amounts you actually contributed as a self-employed individual who opted into PFML (no single employer can exceed the maximum PFML contribution amount).')
    tp_eligible = False
    tp_excess = dollars(0)
    if tp_actual_pfml is not None and tp_actual_pfml > dollars(0):
        tp_has_1099_misc = fact(context, 'taxpayer.pfml.has_1099_misc_withholding', type='boolean', label='Taxpayer had PFML contributions withheld as a 1099-MISC worker', description='Whether one or more Massachusetts businesses remitted PFML contributions on your behalf based on your 1099-MISC gross earnings during 2025.')
        tp_is_se_opt_in = fact(context, 'taxpayer.pfml.is_self_employed_opt_in', type='boolean', label='Taxpayer opted into PFML as a self-employed individual', description='Whether you are a self-employed individual who opted to participate in the Massachusetts PFML program for 2025.')
        if tp_has_1099_misc or tp_is_se_opt_in:
            tp_eligible = True
        else:
            tp_two_or_more_employers = fact(context, 'taxpayer.pfml.has_two_or_more_w2_employers', type='boolean', label='Taxpayer worked for two or more Massachusetts businesses that remitted PFML contributions', description='For W-2-only filers, whether you worked for two or more Massachusetts businesses that each remitted PFML contributions on your behalf during 2025.')
            if tp_two_or_more_employers and tp_actual_pfml > dollars(810.06):
                tp_w2_elig_check = fact(context, 'taxpayer.pfml.w2_income', type='money', label="Taxpayer's combined Massachusetts W-2 wage income subject to PFML", description='Your combined Massachusetts Form W-2 wages subject to PFML withholding (use the greater of Box 3 or Box 5, reduced by any wages not subject to PFML withholding).')
                if tp_w2_elig_check is not None and tp_w2_elig_check > dollars(176100):
                    tp_eligible = True
        if tp_eligible:
            tp_w2_income = fact(context, 'taxpayer.pfml.w2_income', type='money', label="Taxpayer's combined Massachusetts W-2 wage income subject to PFML", description='Your combined Massachusetts Form W-2 wages subject to PFML withholding (use the greater of Box 3 or Box 5, reduced by any wages not subject to PFML withholding).')
            tp_w2_amt = tp_w2_income if tp_w2_income is not None else dollars(0)
            tp_line_1 = max(min(tp_w2_amt, dollars(176100)), dollars(0))
            tp_line_2 = tp_line_1 * 0.0046
            if tp_has_1099_misc:
                tp_1099_misc_income = fact(context, 'taxpayer.pfml.net_1099_misc_income', type='money', label="Taxpayer's 1099-MISC worker net income", description='Your 2025 net income as a 1099-MISC worker for whom Massachusetts business(es) remitted PFML contributions.')
                tp_1099_amt = tp_1099_misc_income if tp_1099_misc_income is not None else dollars(0)
            else:
                tp_1099_amt = dollars(0)
            tp_line_3 = max(min(tp_1099_amt, dollars(176100) - tp_line_1), dollars(0))
            tp_line_4 = tp_line_3 * 0.0046
            if tp_is_se_opt_in:
                tp_se_net_income = fact(context, 'taxpayer.pfml.self_employed_opt_in_net_income', type='money', label="Taxpayer's self-employed PFML opt-in net income", description='Your 2025 net earnings from self-employment for the Massachusetts PFML opt-in program.')
                tp_se_amt = tp_se_net_income if tp_se_net_income is not None else dollars(0)
            else:
                tp_se_amt = dollars(0)
            tp_line_5 = max(min(tp_se_amt, dollars(176100) - (tp_line_1 + tp_line_3)), dollars(0))
            tp_line_6 = tp_line_5 * 0.0088
            tp_line_7 = tp_line_2 + tp_line_4 + tp_line_6
            tp_line_8 = tp_actual_pfml
            tp_excess = max(tp_line_8 - tp_line_7, dollars(0))
    is_mfj = field(context, 'ma.source_documents.2025_form_1.page_1.field_45', type='choice')
    sp_eligible = False
    sp_excess = dollars(0)
    if is_mfj == 'married_filing_jointly':
        sp_actual_pfml = fact(context, 'spouse.pfml.actual_contributions', type='money', label="Spouse's actual 2025 PFML contributions withheld or paid", description="Combined actual amounts of Massachusetts Paid Family and Medical Leave (PFML) contributions shown as withheld on your spouse's Forms W-2 and 1099-MISC and all amounts your spouse actually contributed as a self-employed individual who opted into PFML (no single employer can exceed the maximum PFML contribution amount).")
        if sp_actual_pfml is not None and sp_actual_pfml > dollars(0):
            sp_has_1099_misc = fact(context, 'spouse.pfml.has_1099_misc_withholding', type='boolean', label='Spouse had PFML contributions withheld as a 1099-MISC worker', description="Whether one or more Massachusetts businesses remitted PFML contributions on your spouse's behalf based on 1099-MISC gross earnings during 2025.")
            sp_is_se_opt_in = fact(context, 'spouse.pfml.is_self_employed_opt_in', type='boolean', label='Spouse opted into PFML as a self-employed individual', description='Whether your spouse is a self-employed individual who opted to participate in the Massachusetts PFML program for 2025.')
            if sp_has_1099_misc or sp_is_se_opt_in:
                sp_eligible = True
            else:
                sp_two_or_more_employers = fact(context, 'spouse.pfml.has_two_or_more_w2_employers', type='boolean', label='Spouse worked for two or more Massachusetts businesses that remitted PFML contributions', description='For W-2-only filers, whether your spouse worked for two or more Massachusetts businesses that each remitted PFML contributions on their behalf during 2025.')
                if sp_two_or_more_employers and sp_actual_pfml > dollars(810.06):
                    sp_w2_elig_check = fact(context, 'spouse.pfml.w2_income', type='money', label="Spouse's combined Massachusetts W-2 wage income subject to PFML", description="Your spouse's combined Massachusetts Form W-2 wages subject to PFML withholding (use the greater of Box 3 or Box 5, reduced by any wages not subject to PFML withholding).")
                    if sp_w2_elig_check is not None and sp_w2_elig_check > dollars(176100):
                        sp_eligible = True
            if sp_eligible:
                sp_w2_income = fact(context, 'spouse.pfml.w2_income', type='money', label="Spouse's combined Massachusetts W-2 wage income subject to PFML", description="Your spouse's combined Massachusetts Form W-2 wages subject to PFML withholding (use the greater of Box 3 or Box 5, reduced by any wages not subject to PFML withholding).")
                sp_w2_amt = sp_w2_income if sp_w2_income is not None else dollars(0)
                sp_line_1 = max(min(sp_w2_amt, dollars(176100)), dollars(0))
                sp_line_2 = sp_line_1 * 0.0046
                if sp_has_1099_misc:
                    sp_1099_misc_income = fact(context, 'spouse.pfml.net_1099_misc_income', type='money', label="Spouse's 1099-MISC worker net income", description="Your spouse's 2025 net income as a 1099-MISC worker for whom Massachusetts business(es) remitted PFML contributions.")
                    sp_1099_amt = sp_1099_misc_income if sp_1099_misc_income is not None else dollars(0)
                else:
                    sp_1099_amt = dollars(0)
                sp_line_3 = max(min(sp_1099_amt, dollars(176100) - sp_line_1), dollars(0))
                sp_line_4 = sp_line_3 * 0.0046
                if sp_is_se_opt_in:
                    sp_se_net_income = fact(context, 'spouse.pfml.self_employed_opt_in_net_income', type='money', label="Spouse's self-employed PFML opt-in net income", description="Your spouse's 2025 net earnings from self-employment for the Massachusetts PFML opt-in program.")
                    sp_se_amt = sp_se_net_income if sp_se_net_income is not None else dollars(0)
                else:
                    sp_se_amt = dollars(0)
                sp_line_5 = max(min(sp_se_amt, dollars(176100) - (sp_line_1 + sp_line_3)), dollars(0))
                sp_line_6 = sp_line_5 * 0.0088
                sp_line_7 = sp_line_2 + sp_line_4 + sp_line_6
                sp_line_8 = sp_actual_pfml
                sp_excess = max(sp_line_8 - sp_line_7, dollars(0))
    if not tp_eligible and (not sp_eligible):
        return no_value(evidence=[source_form, source_w2_elig, source_elig_limit, source_1099_elig, source_se_elig, source_joint, source_ws])
    total_excess = tp_excess + sp_excess
    return value(round_dollars(total_excess), evidence=[source_form, source_w2_elig, source_elig_limit, source_1099_elig, source_se_elig, source_joint, source_ws])

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_21",
    type="money",
    mode="copied",
)
def nonresident_real_estate_withholding(context):
    amount = semantic_value(context, "total_tax_withheld_nrw", type="money")
    source_form = embedded(
        "50 Nonresident withholding on sales of Massachusetts real estate (from Schedule 62-WH)"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0110",
        "Include on line 50 any Massachusetts income tax\nwithheld from line 5 of Schedule 62-WH, Part 3:\nWithholding from Form(s) NRW (Real Estate with\u00ad\nholding).",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(amount, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_22",
    type="money",
    mode="calculated",
    provides="return.total_payments_and_refundable_credits",
)
def total_payments_and_refundable_credits(context):
    source = embedded("51 TOTAL. Add lines 38 through 42 and lines 48 through 50")
    raw_38 = field(
        context, "ma.source_documents.2025_form_1.page_3.field_33", type="money"
    )
    raw_39 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_5", type="money"
    )
    raw_40 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_6", type="money"
    )
    raw_41 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_7", type="money"
    )
    raw_42 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_8", type="money"
    )
    raw_48 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_19", type="money"
    )
    raw_49 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_20", type="money"
    )
    raw_50 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_21", type="money"
    )
    if (
        raw_38 is None
        and raw_39 is None
        and raw_40 is None
        and raw_41 is None
        and raw_42 is None
        and raw_48 is None
        and raw_49 is None
        and raw_50 is None
    ):
        return no_value(evidence=[source])
    line_38 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_33",
        type="money",
        blank="zero",
    )
    line_39 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_5",
        type="money",
        blank="zero",
    )
    line_40 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_41 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_7",
        type="money",
        blank="zero",
    )
    line_42 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_8",
        type="money",
        blank="zero",
    )
    line_48 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_19",
        type="money",
        blank="zero",
    )
    line_49 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_20",
        type="money",
        blank="zero",
    )
    line_50 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_21",
        type="money",
        blank="zero",
    )
    total = (
        line_38
        + line_39
        + line_40
        + line_41
        + line_42
        + line_48
        + line_49
        + line_50
    )
    return value(total, evidence=[source])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_23",
    type="money",
    mode="calculated",
    provides="return.overpayment",
)
def overpayment_line_52(context):
    source_1 = embedded(
        "52 OVERPAYMENT. If line 37 is smaller than line 51, subtract line 37 from line 51. If line 37 is larger than line 51,"
    )
    source_2 = embedded(
        "go to line 55. If line 37 and line 51 are equal, enter 0 in line 54"
    )
    raw_37 = field(
        context, "ma.source_documents.2025_form_1.page_3.field_29", type="money"
    )
    raw_51 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_22", type="money"
    )
    if raw_37 is None and raw_51 is None:
        return no_value(evidence=[source_1, source_2])
    line_37 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_29",
        type="money",
        blank="zero",
    )
    line_51 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_22",
        type="money",
        blank="zero",
    )
    if line_37 < line_51:
        return value(line_51 - line_37, evidence=[source_1, source_2])
    return no_value(evidence=[source_1, source_2])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_24",
    type="money",
    mode="user_entry",
)
def overpayment_applied_to_2026_estimated_tax(context):
    source_form = embedded(
        "53 Amount of overpayment you want APPLIED to your 2026 ESTIMATED TAX"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0111",
        "Enter the amount of your 2025 overpayment that\nyou wish to apply to your 2026 Massachusetts es\u00ad\ntimated tax.",
    )
    line_52 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_23", type="money"
    )
    if line_52 is None or line_52 <= dollars(0):
        return no_value(evidence=[source_form, source_instr])
    amount = fact(
        context,
        "return.overpayment_applied_to_next_year_estimated_tax",
        type="money",
        label="Amount of overpayment applied to 2026 estimated tax",
        description="Amount of your 2025 overpayment that you want applied to your 2026 Massachusetts estimated tax. Once elected, this amount cannot be refunded after the due date or changed on an amended return.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(
        min(max(amount, dollars(0)), line_52),
        evidence=[source_form, source_instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_25",
    type="money",
    mode="calculated",
    provides="return.refund_amount",
)
def refund_amount_line_54(context):
    source_form = embedded(
        "54 THIS IS YOUR REFUND. Subtract line 53 from line 52."
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0111",
        "Subtract line 53 from line 52. Enter the result in\nline 54. This is the amount of your refund.",
    )
    source_equal_1 = embedded(
        "52 OVERPAYMENT. If line 37 is smaller than line 51, subtract line 37 from line 51. If line 37 is larger than line 51,"
    )
    source_equal_2 = embedded(
        "go to line 55. If line 37 and line 51 are equal, enter 0 in line 54"
    )
    line_52 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_23", type="money"
    )
    if line_52 is not None:
        line_53 = field(
            context,
            "ma.source_documents.2025_form_1.page_4.field_24",
            type="money",
            blank="zero",
        )
        return value(
            max(dollars(0), line_52 - line_53),
            evidence=[source_form, source_instr],
        )
    raw_37 = field(
        context, "ma.source_documents.2025_form_1.page_3.field_29", type="money"
    )
    raw_51 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_22", type="money"
    )
    if raw_37 is None and raw_51 is None:
        return no_value(evidence=[source_form, source_instr])
    line_37 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_29",
        type="money",
        blank="zero",
    )
    line_51 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_22",
        type="money",
        blank="zero",
    )
    if line_37 == line_51:
        return value(
            dollars(0),
            evidence=[source_form, source_equal_1, source_equal_2],
        )
    return no_value(evidence=[source_form, source_equal_1, source_equal_2])

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_26",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_checking(context):
    source_dd = embedded("Direct deposit of refund. See instructions.")
    source_type = embedded("Type of account (select one):")
    source_option = embedded("Checking")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0111",
        "You may elect to have your refund deposited di\u00ad\nrectly into your savings or checking account.",
    )
    line_54 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_25", type="money"
    )
    if line_54 is None or line_54 <= dollars(0):
        return no_value(
            evidence=[source_dd, source_type, source_option, source_instr]
        )
    account_type = choice(
        context,
        "return.direct_deposit.account_type",
        label="Direct deposit account type",
        description="Type of bank account for direct deposit of your refund (Checking or Savings).",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value(
            "checking",
            evidence=[source_dd, source_type, source_option, source_instr],
        )
    return no_value(
        evidence=[source_dd, source_type, source_option, source_instr]
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_27",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_savings(context):
    source_dd = embedded("Direct deposit of refund. See instructions.")
    source_type = embedded("Type of account (select one):")
    source_option = embedded("Savings")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0111",
        "You may elect to have your refund deposited di\u00ad\nrectly into your savings or checking account.",
    )
    line_54 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_25", type="money"
    )
    if line_54 is None or line_54 <= dollars(0):
        return no_value(
            evidence=[source_dd, source_type, source_option, source_instr]
        )
    account_type = choice(
        context,
        "return.direct_deposit.account_type",
        label="Direct deposit account type",
        description="Type of bank account for direct deposit of your refund (Checking or Savings).",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value(
            "savings",
            evidence=[source_dd, source_type, source_option, source_instr],
        )
    return no_value(
        evidence=[source_dd, source_type, source_option, source_instr]
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_28",
    type="text",
    mode="user_entry",
)
def direct_deposit_routing_number(context):
    source_form = embedded(
        "Routing number (frst two digits must be 01 to 12 or 21 to 32)"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0111",
        "The routing number of your financial institution\nis nine digits and begins with 01 through 12 or\n21 through 32.",
    )
    line_54 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_25", type="money"
    )
    if line_54 is None or line_54 <= dollars(0):
        return no_value(evidence=[source_form, source_instr])
    routing_number = fact(
        context,
        "return.direct_deposit.routing_number",
        type="text",
        label="Direct deposit routing number",
        description="Nine-digit financial institution routing transit number for direct deposit of your refund (first two digits must be 01 through 12 or 21 through 32).",
    )
    if routing_number is None:
        return no_value(evidence=[source_form, source_instr])
    return value(routing_number, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_29",
    type="text",
    mode="user_entry",
)
def direct_deposit_account_number(context):
    source_form = embedded("Account number")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0111",
        "The account number can be up\nto 17 characters (both numbers and letters). Omit\nhyphens, spaces and special symbols. Enter the\nnumber from left to right and leave any unused\nboxes blank.",
    )
    line_54 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_25", type="money"
    )
    if line_54 is None or line_54 <= dollars(0):
        return no_value(evidence=[source_form, source_instr])
    account_number = fact(
        context,
        "return.direct_deposit.account_number",
        type="text",
        label="Direct deposit account number",
        description="Bank account number for direct deposit of your refund (up to 17 numbers and letters, omitting hyphens, spaces, and special symbols).",
    )
    if account_number is None:
        return no_value(evidence=[source_form, source_instr])
    return value(account_number, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_30",
    type="money",
    mode="calculated",
    provides="return.tax_due",
)
def tax_due_line_55(context):
    source_form = embedded(
        "55 TAX DUE. Subtract line 51 from line 37. Pay in full online at mass.gov/masstaxconnect"
    )
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0112",
        "If line 37 is larger than line 51, subtract line 51\nfrom line 37, and enter the result in line 55. This is\nthe amount of tax you owe with your return.",
    )
    raw_37 = field(
        context, "ma.source_documents.2025_form_1.page_3.field_29", type="money"
    )
    raw_51 = field(
        context, "ma.source_documents.2025_form_1.page_4.field_22", type="money"
    )
    if raw_37 is None and raw_51 is None:
        return no_value(evidence=[source_form, source_instr])
    line_37 = field(
        context,
        "ma.source_documents.2025_form_1.page_3.field_29",
        type="money",
        blank="zero",
    )
    line_51 = field(
        context,
        "ma.source_documents.2025_form_1.page_4.field_22",
        type="money",
        blank="zero",
    )
    if line_37 > line_51:
        return value(line_37 - line_51, evidence=[source_form, source_instr])
    return no_value(evidence=[source_form, source_instr])

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_31",
    type="boolean",
    mode="user_entry",
)
def underpayment_penalty_m2210_exception(context):
    has_exception = fact(
        context,
        "return.underpayment_penalty_m2210_exception",
        type="boolean",
        label="Form M-2210 underpayment penalty exception or waiver",
        description="Whether you qualify for an exception or waiver to the underpayment of estimated tax penalty on Massachusetts Form M-2210.",
    )
    return value(
        has_exception,
        evidence=[
            embedded("These amounts will affect your refund or tax due:"),
            embedded("Exception. Enclose Form M-2210."),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0112",
                "If you qualify for one of these exceptions, fill in\nthe Exception oval under line 55 on Form 1",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_32",
    type="money",
    mode="user_entry",
)
def interest_due_under_line_55(context):
    interest = fact(
        context,
        "return.interest_due",
        type="money",
        label="Interest due on late payment",
        description="Interest due for failing to pay Massachusetts income tax when due.",
    )
    return value(
        interest,
        evidence=[
            embedded("Interest"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0112",
                "If you owe any interest, penalty or addition for\nthe underpayment of estimated tax, add those\namounts to the tax you owe when making\nyour payment.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_33",
    type="money",
    mode="user_entry",
)
def penalty_due_under_line_55(context):
    penalty = fact(
        context,
        "return.penalty_due",
        type="money",
        label="Penalty due for late filing or late payment",
        description="Penalty due for failure to file or failure to pay Massachusetts income tax on time.",
    )
    return value(
        penalty,
        evidence=[
            embedded("Penalty"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0112",
                "If you owe any interest, penalty or addition for\nthe underpayment of estimated tax, add those\namounts to the tax you owe when making\nyour payment.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_34",
    type="money",
    mode="copied",
)
def m2210_underpayment_penalty_amount(context):
    amount = semantic_value(
        context, "underpayment_penalty_total", type="money"
    )
    source_form = embedded("M-2210 amount")
    source_instr = instruction(
        "ma.source_documents.2025_form_1_instructions.section_0112",
        "Form M-2210 to calculate the amount\nyou must add to line 55.",
    )
    if amount is None:
        return no_value(evidence=[source_form, source_instr])
    return value(amount, evidence=[source_form, source_instr])


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_35",
    type="text",
    mode="user_entry",
)
def paid_preparer_name(context):
    name = fact(
        context,
        "preparer.name",
        type="text",
        label="Paid preparer's name",
        description="Printed name of the paid tax return preparer, if applicable.",
    )
    return value(
        name,
        evidence=[
            embedded("PRINT PAID PREPARER’S NAME"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0114",
                "Generally, anyone you pay to prepare your return\nmust sign it in the space provided at the bottom\nof page 4 of the Form 1.",
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_36",
    type="text",
    mode="user_entry",
)
def paid_preparer_ssn_or_ptin(context):
    ssn_or_ptin = fact(
        context,
        "preparer.ssn_or_ptin",
        type="text",
        label="Paid preparer's SSN or PTIN",
        description="Social Security number (SSN) or Preparer Tax Identification Number (PTIN) of the paid tax return preparer, if applicable.",
    )
    return value(
        ssn_or_ptin,
        evidence=[
            embedded("PAID PREPARER’S SSN or PTIN"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0114",
                "Preparers must also provide their Social\nSecurity number (SSN) or Preparer Tax Identifica\u00ad\ntion Number (PTIN) and Employer Identification\nNumber (EIN) in the spaces provided at the bot\u00ad\ntom of page 4 of the Form 1.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_37",
    type="text",
    mode="user_entry",
)
def paid_preparer_phone_number(context):
    phone_number = fact(
        context,
        "preparer.phone_number",
        type="text",
        label="Paid preparer's phone number",
        description="Telephone number of the paid tax return preparer, if applicable.",
    )
    return value(
        phone_number,
        evidence=[embedded("PAID PREPARER’S PHONE")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_38",
    type="date",
    mode="user_entry",
)
def paid_preparer_signature_date(context):
    signature_date = fact(
        context,
        "preparer.signature_date",
        type="date",
        label="Paid preparer's signature date",
        description="Date the paid tax return preparer signed the return, if applicable.",
    )
    return value(
        signature_date,
        evidence=[embedded("DATE")],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_39",
    type="text",
    mode="user_entry",
)
def paid_preparer_ein(context):
    ein = fact(
        context,
        "preparer.ein",
        type="text",
        label="Paid preparer's EIN",
        description="Employer Identification Number (EIN) of the paid tax return preparer or firm, if applicable.",
    )
    return value(
        ein,
        evidence=[
            embedded("PAID PREPARER’S EIN"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0114",
                "Preparers must also provide their Social\nSecurity number (SSN) or Preparer Tax Identifica\u00ad\ntion Number (PTIN) and Employer Identification\nNumber (EIN) in the spaces provided at the bot\u00ad\ntom of page 4 of the Form 1.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_40",
    type="boolean",
    mode="user_entry",
)
def paid_preparer_is_self_employed(context):
    is_self_employed = fact(
        context,
        "preparer.is_self_employed",
        type="boolean",
        label="Paid preparer is self-employed",
        description="Whether the paid tax return preparer is self-employed.",
    )
    return value(
        is_self_employed,
        evidence=[embedded("Fill in if self-employed")],
    )

@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_41",
    type="boolean",
    mode="user_entry",
)
def dor_may_discuss_return_with_preparer(context):
    may_discuss = fact(
        context,
        "preparer.dor_may_discuss_with_preparer",
        type="boolean",
        label="DOR may discuss this return with the preparer",
        description="Whether you authorize the Massachusetts DOR to discuss your 2025 tax return with the paid preparer who signed it.",
    )
    return value(
        may_discuss,
        evidence=[
            embedded("DOR may discuss this return with the preparer"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0115",
                "If you want to allow the DOR to discuss your 2025\ntax return with the paid preparer who signed it, fill\nin the Yes oval in the signature area of the return\nat the bottom of page 4 of the Form 1.",
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1.page_4.field_42",
    type="boolean",
    mode="user_entry",
)
def opt_out_of_preparer_electronic_filing(context):
    opt_out = fact(
        context,
        "return.opt_out_of_preparer_efile",
        type="boolean",
        label="Do not allow paid preparer to file return electronically",
        description="Whether you opt out of having your paid preparer file your 2025 Massachusetts return electronically.",
    )
    return value(
        opt_out,
        evidence=[
            embedded("I do not want my preparer to fle my return electronically"),
            instruction(
                "ma.source_documents.2025_form_1_instructions.section_0116",
                "Fill in the oval at the bottom of page 4 of\nForm 1 if you do not want your preparer to file\nyour return electronically.",
            ),
        ],
    )
