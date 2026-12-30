@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(val, evidence=[embedded("TAXPAYER’S FIRST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    return value(val, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(val, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_4", type="text", mode="user_entry")
def taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(val, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_5", type="text", mode="user_entry")
def spouse_first_name(context):
    val = fact(context, "spouse_first_name", type="text", label="Spouse's first name")
    return value(val, evidence=[embedded("SPOUSE’S FIRST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_6", type="text", mode="user_entry")
def spouse_middle_initial(context):
    val = fact(context, "spouse_middle_initial", type="text", label="Spouse's middle initial")
    return value(val, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_7", type="text", mode="user_entry")
def spouse_last_name(context):
    val = fact(context, "spouse_last_name", type="text", label="Spouse's last name")
    return value(val, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_8", type="text", mode="user_entry")
def spouse_ssn(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security number")
    return value(val, evidence=[embedded("SPOUSE’S SOCIAL SECURITY NUMBER")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_9", type="text", mode="user_entry")
def taxpayer_address_street(context):
    val = fact(
        context,
        "taxpayer_address_street",
        type="text",
        label="Mailing address",
        description="Mailing address (no. & street; apt./suite/postal box)",
    )
    return value(
        val,
        evidence=[
            embedded("MAILING ADDRESS (no. & street; apt./suite/postal box). If you have a foreign address, also complete line below.")
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_10", type="text", mode="user_entry")
def taxpayer_address_city(context):
    val = fact(context, "taxpayer_address_city", type="text", label="City/Town")
    return value(val, evidence=[embedded("CITY/TOWN")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_11", type="text", mode="user_entry")
def taxpayer_address_state(context):
    val = fact(context, "taxpayer_address_state", type="text", label="State")
    return value(val, evidence=[embedded("STATE")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_12", type="text", mode="user_entry")
def taxpayer_address_zip(context):
    val = fact(context, "taxpayer_address_zip", type="text", label="ZIP")
    return value(val, evidence=[embedded("ZIP")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_13", type="text", mode="user_entry")
def taxpayer_address_foreign_province(context):
    val = fact(
        context,
        "taxpayer.address.foreign_province",
        type="text",
        label="Foreign province/state/county",
    )
    return value(val, evidence=[embedded("FOREIGN PROVINCE/STATE/COUNTY")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_14", type="text", mode="user_entry")
def taxpayer_address_foreign_country(context):
    val = fact(
        context,
        "taxpayer.address.foreign_country",
        type="text",
        label="Foreign country (or country code)",
    )
    return value(val, evidence=[embedded("FOREIGN COUNTRY (OR COUNTRY CODE)")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_15", type="text", mode="user_entry")
def taxpayer_address_foreign_postal_code(context):
    val = fact(
        context,
        "taxpayer.address.foreign_postal_code",
        type="text",
        label="Foreign postal code",
    )
    return value(val, evidence=[embedded("FOREIGN POSTAL CODE")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_16", type="boolean", mode="user_entry")
def is_amended_return(context):
    val = fact(context, "is_amended_return", type="boolean", label="Amended return")
    return value(val, evidence=[embedded("Amended return")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_17", type="boolean", mode="user_entry")
def is_other_jurisdiction_change(context):
    val = fact(
        context,
        "is_other_jurisdiction_change",
        type="boolean",
        label="Other jurisdiction change (enter date of change)",
    )
    return value(val, evidence=[embedded("Other jurisdiction change (enter date of change)")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_18", type="date", mode="user_entry")
def other_jurisdiction_change_date(context):
    val = fact(
        context,
        "return.other_jurisdiction_change_date",
        type="date",
        label="Other jurisdiction change (enter date of change)",
    )
    return value(val, evidence=[embedded("Other jurisdiction change (enter date of change)")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_19", type="boolean", mode="user_entry")
def is_federal_amendment(context):
    val = fact(context, "is_federal_amendment", type="boolean", label="Federal amendment")
    return value(val, evidence=[embedded("Federal amendment")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_20", type="boolean", mode="user_entry")
def is_amended_return_bba_partnership_audit(context):
    val = fact(
        context,
        "is_amended_return_bba_partnership_audit",
        type="boolean",
        label="Amended return due to IRS BBA Partnership Audit",
    )
    return value(val, evidence=[embedded("Amended return due to IRS BBA Partnership Audit")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_21", type="boolean", mode="user_entry")
def state_election_campaign_fund_taxpayer(context):
    val = fact(
        context,
        "state_election_campaign_fund_taxpayer",
        type="boolean",
        label="State Election Campaign Fund $1 Taxpayer",
        description="State Election Campaign Fund (this contribution will not change your tax or reduce your refund) $1 Taxpayer",
    )
    return value(
        val,
        evidence=[
            embedded("State Election Campaign Fund (this contribution will not change your tax or reduce your refund) $1 Taxpayer $1 Spouse Total $"),
            embedded("$1 Taxpayer"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_22", type="boolean", mode="user_entry")
def state_election_campaign_fund_spouse(context):
    val = fact(
        context,
        "state_election_campaign_fund_spouse",
        type="boolean",
        label="State Election Campaign Fund $1 Spouse",
        description="State Election Campaign Fund (this contribution will not change your tax or reduce your refund) $1 Spouse",
    )
    return value(
        val,
        evidence=[
            embedded("State Election Campaign Fund (this contribution will not change your tax or reduce your refund) $1 Taxpayer $1 Spouse Total $"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_23", type="money", mode="calculated",
            provides="state_election_campaign_fund_total")
def state_election_campaign_fund_total(context):
    taxpayer_contrib = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_21", type="boolean")
    spouse_contrib = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_22", type="boolean")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0062",
        "You, and your spouse if filing jointly, may voluntarily contribute $1 each to the state Election Campaign Fund.",
    )
    total = dollars(0)
    if taxpayer_contrib:
        total = total + dollars(1)
    if spouse_contrib:
        total = total + dollars(1)
    if total > dollars(0):
        return value(total, evidence=[instr])
    return no_value(evidence=[instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_24", type="boolean", mode="user_entry")
def is_veteran_taxpayer(context):
    val = fact(
        context,
        "is_veteran_taxpayer",
        type="boolean",
        label="Taxpayer qualifying veteran",
        description="Fill in if veteran of U.S. armed services who served in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle or Sinai Peninsula. Taxpayer",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if veteran of U.S. armed services who served in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle or Sinai Peninsula. Taxpayer Spouse"),
            embedded("Taxpayer"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_25", type="boolean", mode="user_entry")
def is_veteran_spouse(context):
    val = fact(
        context,
        "is_veteran_spouse",
        type="boolean",
        label="Spouse qualifying veteran",
        description="Fill in if veteran of U.S. armed services who served in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle or Sinai Peninsula. Spouse",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if veteran of U.S. armed services who served in Operation Enduring Freedom, Iraqi Freedom, Noble Eagle or Sinai Peninsula. Taxpayer Spouse"),
            embedded("Spouse"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_26", type="boolean", mode="user_entry")
def is_deceased_taxpayer(context):
    val = fact(
        context,
        "taxpayer.is_deceased",
        type="boolean",
        label="Taxpayer deceased",
        description="Fill in oval(s) if taxpayer(s) is deceased. Taxpayer (date of death)",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in oval(s) if taxpayer(s) is deceased."),
            embedded("Taxpayer (date of death)"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_27", type="date", mode="user_entry")
def taxpayer_date_of_death(context):
    val = fact(
        context,
        "taxpayer.date_of_death",
        type="date",
        label="Taxpayer date of death",
        description="Taxpayer (date of death)",
    )
    return value(val, evidence=[embedded("Taxpayer (date of death)")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_28", type="boolean", mode="user_entry")
def is_deceased_spouse(context):
    val = fact(
        context,
        "spouse.is_deceased",
        type="boolean",
        label="Spouse deceased",
        description="Fill in oval(s) if taxpayer(s) is deceased. Spouse (date of death)",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in oval(s) if taxpayer(s) is deceased."),
            embedded("Spouse (date of death)"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_29", type="date", mode="user_entry")
def spouse_date_of_death(context):
    val = fact(
        context,
        "spouse.date_of_death",
        type="date",
        label="Spouse date of death",
        description="Spouse (date of death)",
    )
    return value(val, evidence=[embedded("Spouse (date of death)")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_30", type="boolean", mode="user_entry")
def is_under_age_18_taxpayer(context):
    val = fact(
        context,
        "taxpayer.is_under_age_18",
        type="boolean",
        label="Taxpayer under age 18",
        description="Fill in if under age 18. See instructions Taxpayer",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if under age 18. See instructions"),
            embedded("Taxpayer"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_31", type="boolean", mode="user_entry")
def is_under_age_18_spouse(context):
    val = fact(
        context,
        "spouse.is_under_age_18",
        type="boolean",
        label="Spouse under age 18",
        description="Fill in if under age 18. See instructions Spouse",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if under age 18. See instructions"),
            embedded("Spouse"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_32", type="boolean", mode="user_entry")
def is_name_changed_taxpayer(context):
    val = fact(
        context,
        "is_name_changed_taxpayer",
        type="boolean",
        label="Taxpayer name changed",
        description="Fill in if name has changed. See instructions Taxpayer",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if name has changed. See instructions"),
            embedded("Taxpayer"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_33", type="boolean", mode="user_entry")
def is_name_changed_spouse(context):
    val = fact(
        context,
        "is_name_changed_spouse",
        type="boolean",
        label="Spouse name changed",
        description="Fill in if name has changed. See instructions Spouse",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if name has changed. See instructions"),
            embedded("Spouse"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_34", type="boolean", mode="user_entry")
def is_noncustodial_parent(context):
    val = fact(
        context,
        "is_noncustodial_parent",
        type="boolean",
        label="Noncustodial parent",
        description="Fill in if noncustodial parent.",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if noncustodial parent."),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_35", type="boolean", mode="user_entry")
def is_custodial_parent_released_claim_to_exemption(context):
    val = fact(
        context,
        "is_custodial_parent_released_claim_to_exemption",
        type="boolean",
        label="Custodial parent released claim to exemption",
        description="Fill in if you are a custodial parent who has released claim to exemption for child(ren)",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if you are a custodial parent who has released claim to exemption for child(ren)"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_36", type="boolean", mode="user_entry")
def is_filing_schedule_tds(context):
    val = fact(
        context,
        "return.is_filing_schedule_tds",
        type="boolean",
        label="Filing Schedule TDS",
        description="Fill in if the following applies: Filing Schedule TDS",
    )
    return value(
        val,
        evidence=[
            embedded("Filing Schedule TDS"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_37", type="boolean", mode="user_entry")
def is_filing_schedule_fci(context):
    val = fact(
        context,
        "return.is_filing_schedule_fci",
        type="boolean",
        label="Filing Schedule FCI",
        description="Fill in if the following applies: Filing Schedule FCI",
    )
    return value(
        val,
        evidence=[
            embedded("Filing Schedule FCI"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_38", type="boolean", mode="user_entry")
def is_reporting_digital_assets(context):
    val = fact(
        context,
        "return.is_reporting_digital_assets",
        type="boolean",
        label="Reporting digital assets",
        description="Fill in if the following applies: Reporting digital assets (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("Reporting digital assets (see instructions)"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice", mode="choice")
def residency_status_nonresident(context):
    selected = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if selected == "nonresident":
        return value("nonresident", evidence=[embedded("Nonresident")])
    return no_value(evidence=[embedded("Nonresident")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice", mode="choice")
def residency_status_part_year_resident(context):
    selected = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if selected == "part_year_resident":
        return value("part_year_resident", evidence=[embedded("Part-year resident")])
    return no_value(evidence=[embedded("Part-year resident")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice", mode="choice")
def residency_status_both_nonresident_and_part_year_resident(context):
    selected = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if selected == "both_nonresident_and_part_year_resident":
        return value(
            "both_nonresident_and_part_year_resident",
            evidence=[embedded("Filing as both nonresident and part-year resident")],
        )
    return no_value(evidence=[embedded("Filing as both nonresident and part-year resident")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice", mode="choice")
def residency_status_nonresident_composite_return(context):
    selected = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if selected == "nonresident_composite_return":
        return value(
            "nonresident_composite_return",
            evidence=[embedded("Nonresident composite return")],
        )
    return no_value(evidence=[embedded("Nonresident composite return")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_43", type="boolean", mode="user_entry")
def line_a_total_federal_income_is_loss(context):
    val = fact(
        context,
        "total_federal_income_is_loss",
        type="boolean",
        label="Total federal income loss indicator",
        description="Total federal income IF A LOSS, MARK AN X IN BOX",
    )
    return value(val, evidence=[embedded("IF A LOSS, MARK AN X IN BOX")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_44", type="money", mode="user_entry")
def line_a_total_federal_income(context):
    val = fact(
        context,
        "total_federal_income",
        type="money",
        label="Total federal income",
        description="Total federal income (from U.S. Form 1040, line 9; 1040NR, line 9)",
    )
    return value(
        val,
        evidence=[
            embedded("a Total federal income (from U.S. Form 1040, line 9; 1040NR, line 9) a 0 0"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_45", type="boolean", mode="user_entry")
def line_b_total_federal_adjusted_gross_income_is_loss(context):
    val = fact(
        context,
        "return.federal_agi_is_loss",
        type="boolean",
        label="Total federal adjusted gross income loss indicator",
        description="Total federal adjusted gross income IF A LOSS, MARK AN X IN BOX",
    )
    return value(val, evidence=[embedded("IF A LOSS, MARK AN X IN BOX")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_46", type="money", mode="user_entry")
def line_b_total_federal_adjusted_gross_income(context):
    val = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Total federal adjusted gross income",
        description="Total federal adjusted gross income (from U.S. Form 1040, line 11a; 1040NR, line 11a)",
    )
    return value(
        val,
        evidence=[
            embedded("b Total federal adjusted gross income (from U.S. Form 1040, line 11a; 1040NR, line 11a). b 0 0"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_47", type="boolean", mode="user_entry")
def is_not_using_same_filing_status_on_federal_return(context):
    val = fact(
        context,
        "is_not_using_same_filing_status_on_federal_return",
        type="boolean",
        label="Not using same filing status on the federal return",
        description="Fill in if not using same filing status on the federal return",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if not using same filing status on the federal return"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_48", type="choice", mode="choice")
def filing_status_single(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        },
    )
    if selected == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice", mode="choice")
def filing_status_married_filing_jointly(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        },
    )
    if selected == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[embedded("Married filing jointly")])
    return no_value(evidence=[embedded("Married filing jointly")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_50", type="choice", mode="choice")
def filing_status_married_filing_separately(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        },
    )
    if selected == "married_filing_separately":
        return value("married_filing_separately", evidence=[embedded("Married filing separately")])
    return no_value(evidence=[embedded("Married filing separately")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_51", type="boolean", mode="user_entry")
def is_joint_filing_exemption_spouses_under_8000(context):
    val = fact(
        context,
        "is_joint_filing_exemption_spouses_under_8000",
        type="boolean",
        label="Joint filing exemption for spouses with Massachusetts gross income under $8,000",
        description="Fill in if joint filing exemption for spouses with Massachusetts gross income under $8,000",
    )
    return value(
        val,
        evidence=[
            embedded("Fill in if joint filing exemption for spouses with Massachusetts gross income under $8,000"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_52", type="boolean", mode="user_entry")
def is_spouse_nonresident_alien(context):
    val = fact(
        context,
        "spouse.is_nonresident_alien",
        type="boolean",
        label="Spouse is nonresident alien (NRA)",
        description="NRA",
    )
    return value(
        val,
        evidence=[
            embedded("NRA"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_53", type="choice", mode="choice")
def filing_status_head_of_household(context):
    selected = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        },
    )
    if selected == "head_of_household":
        return value("head_of_household", evidence=[embedded("Head of household")])
    return no_value(evidence=[embedded("Head of household")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_54", type="date", mode="user_entry")
def part_year_residency_start_date(context):
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    ev1 = embedded("Dates as Massachusetts resident")
    ev2 = embedded("from")
    if is_nr == "nonresident" or is_comp == "nonresident_composite_return":
        return no_value(evidence=[ev1, ev2])
    val = fact(
        context,
        "part_year_residency_start_date",
        type="date",
        label="Dates as Massachusetts resident from",
        description="Dates as Massachusetts resident from",
    )
    return value(val, evidence=[ev1, ev2])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_55", type="date", mode="user_entry")
def part_year_residency_end_date(context):
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    ev = embedded("to")
    if is_nr == "nonresident" or is_comp == "nonresident_composite_return":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "part_year_residency_end_date",
        type="date",
        label="Dates as Massachusetts resident to",
        description="Dates as Massachusetts resident to",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_56", type="whole_number", mode="user_entry")
def part_year_residency_days(context):
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    ev = embedded("Total days as Massachusetts resident")
    if is_nr == "nonresident" or is_comp == "nonresident_composite_return":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "part_year_residency_days",
        type="whole_number",
        label="Total days as Massachusetts resident",
        description="Total days as Massachusetts resident",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_57", type="rate", mode="calculated",
            provides="part_year_residency_ratio")
def part_year_residency_ratio(context):
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    evidence_source = embedded("÷ 365 = 3")
    if is_nr == "nonresident" or is_comp == "nonresident_composite_return":
        return no_value(evidence=[evidence_source])
    days = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_56", type="whole_number")
    if days is None:
        return no_value(evidence=[evidence_source])
    return value(round_rate(min(1.0, max(0.0, days / 365)), 4), evidence=[evidence_source])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_58", type="date", mode="user_entry")
def taxpayer_signature_date(context):
    val = fact(
        context,
        "taxpayer.signature_date",
        type="date",
        label="Taxpayer signature date",
        description="YOUR SIGNATURE DATE",
    )
    return value(val, evidence=[embedded("YOUR SIGNATURE"), embedded("DATE")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_59", type="date", mode="user_entry")
def spouse_signature_date(context):
    val = fact(
        context,
        "spouse.signature_date",
        type="date",
        label="Spouse signature date",
        description="SPOUSE’S SIGNATURE DATE",
    )
    return value(val, evidence=[embedded("SPOUSE’S SIGNATURE"), embedded("DATE")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_60", type="text", mode="user_entry")
def taxpayer_email(context):
    val = fact(
        context,
        "taxpayer_email",
        type="text",
        label="Taxpayer's e-mail address",
        description="TAXPAYER’S E-MAIL ADDRESS",
    )
    return value(val, evidence=[embedded("TAXPAYER’S E-MAIL ADDRESS")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_1.field_61", type="text", mode="user_entry")
def taxpayer_phone_number(context):
    val = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Taxpayer's phone number",
        description="TAXPAYER’S PHONE",
    )
    return value(val, evidence=[embedded("TAXPAYER’S PHONE")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_1", type="text", mode="copied")
def page_2_taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(val, evidence=[embedded("TAXPAYER’S FIRST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_2", type="text", mode="copied")
def page_2_taxpayer_middle_initial(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    return value(val, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_3", type="text", mode="copied")
def page_2_taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(val, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_4", type="text", mode="copied")
def page_2_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(val, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_5", type="money", mode="calculated",
            provides="personal_exemption_amount")
def line_4a_personal_exemption_amount(context):
    is_single = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_48", type="choice")
    is_mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    is_mfs = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_50", type="choice")
    is_hoh = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_53", type="choice")
    form_text = embedded(
        "a. Personal exemptions. Single/Married filing separately ($4,400), Head of household ($6,800), Married filing jointly ($8,800) 4a"
    )
    if is_single == "single" or is_mfs == "married_filing_separately":
        return value(dollars(4400), evidence=[form_text])
    if is_hoh == "head_of_household":
        return value(dollars(6800), evidence=[form_text])
    if is_mfj == "married_filing_jointly":
        return value(dollars(8800), evidence=[form_text])
    return no_value(evidence=[form_text])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_6", type="whole_number", mode="user_entry")
def line_4b_number_of_dependents(context):
    val = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Number of dependents",
        description="Number of dependents listed on U.S. Form 1040 or 1040NR and Schedule DI (do not include yourself or your spouse)",
    )
    return value(
        val,
        evidence=[
            embedded("b. Number of dependents (do not include yourself or your spouse). Must enclose Schedule DI. Total"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_7", type="money", mode="calculated",
            provides="dependent_exemption_amount")
def line_4b_dependent_exemption_amount(context):
    dependents = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_6", type="whole_number")
    form_text = embedded("× $1,000 = 4b")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "Then, multiply that total by $1,000 and\nenter the total amount in line 4b.",
    )
    if dependents is None:
        return no_value(evidence=[form_text, instr])
    return value(dependents * dollars(1000), evidence=[form_text, instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_8", type="boolean", mode="user_entry")
def line_4c_is_age_65_or_over_taxpayer(context):
    val = fact(
        context,
        "taxpayer.is_age_65_or_over",
        type="boolean",
        label="Taxpayer age 65 or over before 2026",
        description="Taxpayer was age 65 or over before January 1, 2026",
    )
    return value(val, evidence=[embedded("c. Age 65 or over before 2026"), embedded("You")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_9", type="boolean", mode="user_entry")
def line_4c_is_age_65_or_over_spouse(context):
    mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    joint_rule = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "If\nyour spouse was age 65 or over and you are filing\na joint return",
    )
    if mfj != "married_filing_jointly":
        return no_value(evidence=[embedded("c. Age 65 or over before 2026"), embedded("Spouse"), joint_rule])
    val = fact(
        context,
        "spouse.is_age_65_or_over",
        type="boolean",
        label="Spouse age 65 or over before 2026",
        description="Spouse was age 65 or over before January 1, 2026 (joint returns only)",
    )
    return value(val, evidence=[embedded("c. Age 65 or over before 2026"), embedded("Spouse"), joint_rule])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_10", type="whole_number", mode="calculated",
            provides="age_65_or_over_count")
def line_4c_age_65_or_over_count(context):
    mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    taxpayer_65 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_8", type="boolean")
    count_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "Fill in the appropriate oval(s)\nand enter the total number of persons age 65 or\nover in the small box.",
    )
    joint_rule = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "If\nyour spouse was age 65 or over and you are filing\na joint return",
    )
    count = 0
    if taxpayer_65:
        count = count + 1
    if mfj == "married_filing_jointly":
        spouse_65 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_9", type="boolean")
        if spouse_65:
            count = count + 1
    return value(
        whole_number(count),
        evidence=[embedded("c. Age 65 or over before 2026"), embedded("Total"), count_instr, joint_rule],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_11", type="money", mode="calculated",
            provides="age_65_or_over_exemption_amount")
def line_4c_age_65_or_over_exemption_amount(context):
    count = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_10", type="whole_number")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "Multiply that total by $700\nand enter the total in line 4c.",
    )
    if count is None:
        return no_value(evidence=[embedded("c. Age 65 or over before 2026"), instr])
    return value(count * dollars(700), evidence=[embedded("c. Age 65 or over before 2026"), instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_12", type="boolean", mode="user_entry")
def line_4d_is_blind_taxpayer(context):
    val = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Taxpayer blindness",
        description="Taxpayer is legally blind",
    )
    return value(val, evidence=[embedded("d. Blindness"), embedded("You")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_13", type="boolean", mode="user_entry")
def line_4d_is_blind_spouse(context):
    mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    joint_rule = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "If your spouse is also legally\nblind and you are filing a joint return, you may also\nclaim a $2,200 exemption for your spouse.",
    )
    if mfj != "married_filing_jointly":
        return no_value(evidence=[embedded("d. Blindness"), embedded("Spouse"), joint_rule])
    val = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Spouse blindness",
        description="Spouse is legally blind (joint returns only)",
    )
    return value(val, evidence=[embedded("d. Blindness"), embedded("Spouse"), joint_rule])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_14", type="whole_number", mode="calculated",
            provides="blindness_count")
def line_4d_blindness_count(context):
    mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    taxpayer_blind = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_12", type="boolean")
    count_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "Fill in\nthe appropriate oval(s) and enter the total number\nof blindness exemptions in the small box.",
    )
    joint_rule = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "If your spouse is also legally\nblind and you are filing a joint return, you may also\nclaim a $2,200 exemption for your spouse.",
    )
    count = 0
    if taxpayer_blind:
        count = count + 1
    if mfj == "married_filing_jointly":
        spouse_blind = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_13", type="boolean")
        if spouse_blind:
            count = count + 1
    return value(
        whole_number(count),
        evidence=[embedded("d. Blindness"), embedded("Total"), count_instr, joint_rule],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_15", type="money", mode="calculated",
            provides="blindness_exemption_amount")
def line_4d_blindness_exemption_amount(context):
    count = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_14", type="whole_number")
    form_text = embedded("× $2,200 = 4d")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0080",
        "Then,\nmultiply that total by $2,200 and enter the total\namount in line 4d.",
    )
    if count is None:
        return no_value(evidence=[form_text, instr])
    return value(count * dollars(2200), evidence=[form_text, instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_16", type="money", mode="user_entry")
def line_4e_medical_dental_exemption_amount(context):
    val = fact(
        context,
        "medical_dental_exemption_amount",
        type="money",
        label="Medical/dental exemption",
        description="Medical and dental expenses reported on U.S. Form 1040, Schedule A, line 4",
    )
    return value(val, evidence=[embedded("e. Medical/dental (from U.S. Schedule A, line 4) .4e")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_17", type="money", mode="user_entry")
def line_4f_adoption_exemption_amount(context):
    val = fact(
        context,
        "adoption_exemption_amount",
        type="money",
        label="Adoption exemption",
        description="Adoption fees paid during 2025 to a licensed adoption agency",
    )
    return value(val, evidence=[embedded("f. Adoption. See instructions 4f")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_18", type="money", mode="calculated",
            provides="total_exemptions_amount")
def line_4g_total_exemptions_amount(context):
    line_4a = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_5", type="money", blank="zero")
    line_4b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_7", type="money", blank="zero")
    line_4c = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_11", type="money", blank="zero")
    line_4d = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_15", type="money", blank="zero")
    line_4e = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_16", type="money", blank="zero")
    line_4f = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_17", type="money", blank="zero")
    return value(
        line_4a + line_4b + line_4c + line_4d + line_4e + line_4f,
        evidence=[embedded("g. TOTAL EXEMPTIONS. Add lines 4a through 4f. Enter here and on line 22a .4g")],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_19", type="money", mode="calculated",
            provides="wages_salaries_tips")
def line_5_wages_salaries_tips(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("5 Wages, salaries, tips and other employee compensation (from all Forms W-2) .5")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_val = semantic_value(context, "wages_salaries_tips_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(rnr_val, evidence=[form_text, rnr_instr])
    line_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Report in line 5 total state wages from Form(s)\nW-2. Enter the amount(s) stated as Massachu\u00ad\nsetts wages.",
    )
    val = fact(
        context,
        "massachusetts_wages_from_w2",
        type="money",
        label="Massachusetts wages, salaries, tips, and other employee compensation (from Forms W-2)",
        description="Total Massachusetts wages, salaries, tips, and other employee compensation from all Forms W-2 (or adjusted from U.S. Form 1040, line 1z / U.S. Form 1040-NR, line 1z).",
    )
    if val is None:
        return no_value(evidence=[form_text, line_instr])
    return value(val, evidence=[form_text, line_instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_20", type="money", mode="calculated",
            provides="taxable_pensions_annuities")
def line_6_taxable_pensions_annuities(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("6 Taxable pensions and annuities. See instructions .6")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_val = semantic_value(context, "pensions_annuities_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(rnr_val, evidence=[form_text, rnr_instr])
    nr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Enter in line 6 the portion\nof those pensions reported on your U.S. Form\n1040, line 5a, that are taxable to Massachusetts\nnonresidents.",
    )
    py_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "You must report the taxable pension income\nyou received while a resident of Massachusetts.",
    )
    val = fact(
        context,
        "massachusetts_taxable_pensions_annuities",
        type="money",
        label="Massachusetts taxable pensions and annuities (from U.S. Form 1040 and Forms 1099-R)",
        description="Taxable pensions and annuities reported on U.S. Form 1040 (line 5a or 5b) and Forms 1099-R that are taxable to Massachusetts nonresidents or received while a Massachusetts resident.",
    )
    if val is None:
        return no_value(evidence=[form_text, nr_instr, py_instr])
    return value(val, evidence=[form_text, nr_instr, py_instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_21", type="money", mode="calculated",
            provides="massachusetts_bank_interest")
def line_7_massachusetts_bank_interest(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("7 Massachusetts bank interest 7")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_val = semantic_value(context, "bank_interest_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(rnr_val, evidence=[form_text, rnr_instr])
    line_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Nonresidents and part-year residents, report in\nline 7 such interest taxable by Massachusetts.",
    )
    val = fact(
        context,
        "massachusetts_taxable_bank_interest",
        type="money",
        label="Massachusetts bank interest (from Forms 1099-INT)",
        description="Taxable interest received or credited to deposit accounts at banks located in Massachusetts as reported on Forms 1099-INT (or Forms 1099) for nonresidents or received while a Massachusetts resident.",
    )
    if val is None:
        return no_value(evidence=[form_text, line_instr])
    return value(val, evidence=[form_text, line_instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_22", type="boolean", mode="copied")
def line_8a_business_profession_income_loss_is_loss(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    loss_text = embedded("Line 8a IF A LOSS, MARK AN X IN BOX")
    form_text = embedded("Business/profession income/loss (see instr.)")
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
            "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
        )
        rnr_val = semantic_value(context, "business_profession_income_loss_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[loss_text, form_text, rnr_instr])
        return value(rnr_val < dollars(0), evidence=[loss_text, form_text, rnr_instr])
    is_loss = semantic_value(context, "net_profit_or_loss_is_loss", type="boolean")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Enter in line 8a the amount of income or loss from\na business or profession from Massachusetts\nSchedule C, line 37.",
    )
    if is_loss is None:
        return no_value(evidence=[loss_text, form_text, instr])
    return value(is_loss, evidence=[loss_text, form_text, instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_23", type="money", mode="copied")
def line_8a_business_profession_income_loss(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("Business/profession income/loss (see instr.)")
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
            "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
        )
        rnr_val = semantic_value(context, "business_profession_income_loss_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(abs(rnr_val), evidence=[form_text, rnr_instr])
    amount = semantic_value(context, "net_profit_or_loss", type="money")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Enter in line 8a the amount of income or loss from\na business or profession from Massachusetts\nSchedule C, line 37.",
    )
    if amount is None:
        return no_value(evidence=[form_text, instr])
    return value(abs(amount), evidence=[form_text, instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_24", type="boolean", mode="calculated",
            provides="farm_income_loss_is_loss")
def line_8b_farm_income_loss_is_loss(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    loss_text = embedded("Line 8b IF A LOSS, MARK AN X IN BOX")
    form_text = embedded("Farming income/loss (see instr.)")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        val = semantic_value(context, "farming_income_loss_total_mass_taxable", type="money")
        if val is None:
            return no_value(evidence=[loss_text, form_text, rnr_instr])
        return value(val < dollars(0), evidence=[loss_text, form_text, rnr_instr])
    line_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "enter in line 8b the amount of income or\nloss from operating a farm from U.S. Schedule F,\nProfit or Loss from Farming, line 34.",
    )
    val = fact(
        context,
        "return.farming_income",
        type="money",
        label="Farming income or loss (from U.S. Schedule F, line 34)",
        description="Signed net farm profit or loss from U.S. Schedule F, Profit or Loss from Farming, line 34 (enter a negative amount for a loss).",
    )
    if val is None:
        return no_value(evidence=[loss_text, form_text, line_instr])
    return value(val < dollars(0), evidence=[loss_text, form_text, line_instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_25", type="money", mode="calculated",
            provides="farm_income_loss")
def line_8b_farm_income_loss(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("Farming income/loss (see instr.)")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        val = semantic_value(context, "farming_income_loss_total_mass_taxable", type="money")
        if val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(abs(val), evidence=[form_text, rnr_instr])
    line_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "enter in line 8b the amount of income or\nloss from operating a farm from U.S. Schedule F,\nProfit or Loss from Farming, line 34.",
    )
    val = fact(
        context,
        "return.farming_income",
        type="money",
        label="Farming income or loss (from U.S. Schedule F, line 34)",
        description="Signed net farm profit or loss from U.S. Schedule F, Profit or Loss from Farming, line 34 (enter a negative amount for a loss).",
    )
    if val is None:
        return no_value(evidence=[form_text, line_instr])
    return value(abs(val), evidence=[form_text, line_instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_26", type="boolean", mode="calculated",
            provides="total_business_farm_income_is_loss")
def line_8_total_business_farm_income_is_loss(context):
    a_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_22", type="boolean")
    a = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_23", type="money", blank="zero")
    b_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_24", type="boolean")
    b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_25", type="money", blank="zero")
    signed_a = -abs(a) if (a_loss or a < dollars(0)) else a
    signed_b = -abs(b) if (b_loss or b < dollars(0)) else b
    total = signed_a + signed_b
    return value(
        total < dollars(0),
        evidence=[
            embedded("mark an x in box if the sum of line 8 a and 8 b is a loss"),
            embedded("a + b = 8"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_27", type="money", mode="calculated",
            provides="total_business_farm_income")
def line_8_total_business_farm_income(context):
    a_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_22", type="boolean")
    a = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_23", type="money", blank="zero")
    b_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_24", type="boolean")
    b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_25", type="money", blank="zero")
    signed_a = -abs(a) if (a_loss or a < dollars(0)) else a
    signed_b = -abs(b) if (b_loss or b < dollars(0)) else b
    total = signed_a + signed_b
    return value(
        abs(total),
        evidence=[
            embedded("line 8. sum of line 8 a and line 8 b"),
            embedded("a + b = 8"),
        ],
    )

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_28", type="boolean", mode="copied")
def line_9_schedule_e_income_or_loss_is_loss(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("line 9 if a loss, mark an x in box")
    line_label = embedded(
        "If you are reporting rental, royalty, REMIC, partnership, S corporation, or trust income or loss, see instructions"
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
            "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
        )
        rnr_val = semantic_value(context, "rental_royalty_income_loss_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, line_label, rnr_instr])
        return value(rnr_val < dollars(0), evidence=[form_text, line_label, rnr_instr])
    is_loss = semantic_value(context, "total_schedule_e_income_or_loss_is_loss", type="boolean")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Taxpayers with income or loss reported on a\nSchedule E must file his or her tax return using\ncomputer-generated forms produced by third-\nparty software.",
    )
    if is_loss is None:
        return no_value(evidence=[form_text, line_label, instr])
    return value(is_loss, evidence=[form_text, line_label, instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_29", type="money", mode="copied")
def line_9_schedule_e_income_or_loss(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded(
        "line 9. If you are reporting rental, royalty, REMIC, partnership, S corporation, or trust income or loss, see instructions"
    )
    line_label = embedded(
        "If you are reporting rental, royalty, REMIC, partnership, S corporation, or trust income or loss, see instructions"
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
            "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
        )
        rnr_val = semantic_value(context, "rental_royalty_income_loss_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, line_label, rnr_instr])
        return value(abs(rnr_val), evidence=[form_text, line_label, rnr_instr])
    amount = semantic_value(context, "total_schedule_e_income_or_loss", type="money")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Taxpayers with income or loss reported on a\nSchedule E must file his or her tax return using\ncomputer-generated forms produced by third-\nparty software.",
    )
    if amount is None:
        return no_value(evidence=[form_text, line_label, instr])
    return value(abs(amount), evidence=[form_text, line_label, instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_30", type="money", mode="calculated",
            provides="unemployment_compensation")
def line_10a_unemployment_compensation(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("10 a. Unemployment compensation. See instructions")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_val = semantic_value(context, "unemployment_compensation_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(rnr_val, evidence=[form_text, rnr_instr])
    nr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Nonresidents. Enter in line 10a the portion of your\nunemploy ment compen sation reported in U.S.\nForm 1040, Schedule 1, line 7, related to previous\nMassachusetts employment.",
    )
    py_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "unemployment compensation reported in\nU.S. Form 1040, Schedule 1, line 7, received while\nyou were a resident of Massachusetts",
    )
    val = fact(
        context,
        "return.unemployment_compensation",
        type="money",
        label="Massachusetts taxable unemployment compensation (from U.S. Form 1040, Schedule 1, line 7 and Form 1099-G)",
        description="Portion of unemployment compensation reported on U.S. Form 1040, Schedule 1, line 7 (and Form 1099-G) related to previous Massachusetts employment (nonresidents) or received while a Massachusetts resident (part-year residents).",
    )
    if val is None:
        return no_value(evidence=[form_text, nr_instr, py_instr])
    return value(val, evidence=[form_text, nr_instr, py_instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_31", type="money", mode="calculated",
            provides="massachusetts_state_lottery_winnings")
def line_10b_massachusetts_state_lottery_winnings(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("b. Massachusetts state lottery winnings")
    rnr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
    )
    line_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Enter in line 10b net winnings (total winnings\nminus cost of winning ticket(s)) from the Massa\u00ad\nchusetts state lottery. Do not enter less than 0.",
    )
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_val = semantic_value(context, "lottery_winnings_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr, line_instr])
        return value(max(rnr_val, dollars(0)), evidence=[form_text, rnr_instr, line_instr])
    val = fact(
        context,
        "return.massachusetts_state_lottery_winnings",
        type="money",
        label="Massachusetts state lottery net winnings (from Form W-2G)",
        description="Net winnings (total winnings minus cost of winning ticket(s)) from the Massachusetts state lottery, as reported on Form W-2G and lottery records.",
    )
    if val is None:
        return no_value(evidence=[form_text, line_instr])
    return value(max(val, dollars(0)), evidence=[form_text, line_instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_32", type="money", mode="copied")
def line_11_other_income_schedule_x(context):
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("11 Other income from Schedule X, line 7. Enclose Schedule X; not less than 0")
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
            "If filing as both a nonresident and part-year res\u00ad\nident, you must complete Schedule R/NR, Resi\u00ad\ndent/Nonresident Worksheet, before proceeding.",
        )
        rnr_val = semantic_value(context, "other_income_total_mass_taxable", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, rnr_instr])
        return value(max(rnr_val, dollars(0)), evidence=[form_text, rnr_instr])
    amount = semantic_value(context, "schedule_x.total_other_income", type="money")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0081",
        "Enter\nthe total from Schedule X, line 7. Not less than 0.\nBe sure to enclose Schedule X with your return.",
    )
    if amount is None:
        return no_value(evidence=[form_text, instr])
    return value(max(amount, dollars(0)), evidence=[form_text, instr])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_33", type="boolean", mode="calculated",
            provides="total_5_percent_income_is_loss")
def total_5_percent_income_is_loss(context):
    line_5 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_19", type="money", blank="zero")
    line_6 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_20", type="money", blank="zero")
    line_7 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_21", type="money", blank="zero")
    line_8_is_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_26", type="boolean")
    line_8 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_27", type="money", blank="zero")
    line_9_is_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_28", type="boolean")
    line_9 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_29", type="money", blank="zero")
    line_10a = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_30", type="money", blank="zero")
    line_10b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_31", type="money", blank="zero")
    line_11 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_32", type="money", blank="zero")
    ev = embedded("12 TOTAL 5.0% INCOME. Add lines 5 through 11. Be sure to subtract any losses in lines 8 or 9")

    val_8 = -line_8 if line_8_is_loss else line_8
    val_9 = -line_9 if line_9_is_loss else line_9
    net = line_5 + line_6 + line_7 + val_8 + val_9 + line_10a + line_10b + line_11

    if net < dollars(0):
        return value(True, evidence=[ev])
    return value(False, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_34", type="money", mode="calculated",
            provides="total_5_percent_income")
def total_5_percent_income(context):
    line_5 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_19", type="money", blank="zero")
    line_6 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_20", type="money", blank="zero")
    line_7 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_21", type="money", blank="zero")
    line_8_is_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_26", type="boolean")
    line_8 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_27", type="money", blank="zero")
    line_9_is_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_28", type="boolean")
    line_9 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_29", type="money", blank="zero")
    line_10a = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_30", type="money", blank="zero")
    line_10b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_31", type="money", blank="zero")
    line_11 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_32", type="money", blank="zero")
    ev = embedded("12 TOTAL 5.0% INCOME. Add lines 5 through 11. Be sure to subtract any losses in lines 8 or 9")

    val_8 = -line_8 if line_8_is_loss else line_8
    val_9 = -line_9 if line_9_is_loss else line_9
    net = line_5 + line_6 + line_7 + val_8 + val_9 + line_10a + line_10b + line_11

    if net < dollars(0):
        return value(-net, evidence=[ev])
    return value(net, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_35", type="choice", mode="choice")
def nonresident_apportionment_basis_working_days(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("Working days")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    selected = choice(
        context,
        "nonresident_apportionment_basis",
        label="Nonresident apportionment basis",
        options={
            "miles": "Miles",
            "other": "Other",
            "sales": "Sales",
            "working_days": "Working days",
        },
    )
    if selected == "working_days":
        return value("working_days", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_36", type="choice", mode="choice")
def nonresident_apportionment_basis_miles(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("Miles")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    selected = choice(
        context,
        "nonresident_apportionment_basis",
        label="Nonresident apportionment basis",
        options={
            "miles": "Miles",
            "other": "Other",
            "sales": "Sales",
            "working_days": "Working days",
        },
    )
    if selected == "miles":
        return value("miles", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_37", type="choice", mode="choice")
def nonresident_apportionment_basis_sales(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("Sales")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    selected = choice(
        context,
        "nonresident_apportionment_basis",
        label="Nonresident apportionment basis",
        options={
            "miles": "Miles",
            "other": "Other",
            "sales": "Sales",
            "working_days": "Working days",
        },
    )
    if selected == "sales":
        return value("sales", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_38", type="choice", mode="choice")
def nonresident_apportionment_basis_other(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("Other")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    selected = choice(
        context,
        "nonresident_apportionment_basis",
        label="Nonresident apportionment basis",
        options={
            "miles": "Miles",
            "other": "Other",
            "sales": "Sales",
            "working_days": "Working days",
        },
    )
    if selected == "other":
        return value("other", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_39", type="text", mode="user_entry")
def nonresident_apportionment_other_basis_description(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev1 = embedded("Other")
    ev2 = embedded("Basis:")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev1, ev2])
    val = fact(
        context,
        "nonresident_apportionment_other_basis_description",
        type="text",
        label="Apportionment other basis description",
        description="Basis: Other (specify)",
    )
    return value(val, evidence=[ev1, ev2])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_40", type="whole_number", mode="user_entry")
def nonresident_apportionment_outside_massachusetts(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("a. Working days (or other basis) outside Massachusetts. See instructions .13a 0 0")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "nonresident_apportionment_outside_massachusetts",
        type="whole_number",
        label="Working days outside Massachusetts",
        description="a. Working days (or other basis) outside Massachusetts. See instructions .13a",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_41", type="whole_number", mode="user_entry")
def nonresident_apportionment_inside_massachusetts(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("b. Working days (or other basis) inside Massachusetts. See instructions .13b 0 0")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "nonresident_apportionment_inside_massachusetts",
        type="whole_number",
        label="Working days inside Massachusetts",
        description="b. Working days (or other basis) inside Massachusetts. See instructions .13b",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_42", type="whole_number", mode="calculated",
            provides="nonresident_apportionment_total_working_days")
def nonresident_apportionment_total_working_days(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("c. Total working days. Add lines 13a and 13b .13c 0 0")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    line_13a = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_40", type="whole_number")
    line_13b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_41", type="whole_number")
    if line_13a is None and line_13b is None:
        return no_value(evidence=[ev])
    val_a = line_13a if line_13a is not None else 0
    val_b = line_13b if line_13b is not None else 0
    return value(val_a + val_b, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_43", type="whole_number", mode="user_entry")
def nonresident_apportionment_nonworking_days(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("d. Nonworking days (holidays, weekends, etc.) .13d 0 0")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "nonresident_apportionment_nonworking_days",
        type="whole_number",
        label="Nonworking days",
        description="d. Nonworking days (holidays, weekends, etc.) .13d",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_44", type="rate", mode="calculated",
            provides="nonresident_apportionment_ratio")
def nonresident_apportionment_ratio(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("e. Massachusetts ratio. Divide line 13b by line 13c")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    line_13b = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_41", type="whole_number")
    line_13c = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_42", type="whole_number")
    if line_13b is None or line_13c is None or line_13c == 0:
        return no_value(evidence=[ev])
    return value(line_13b / line_13c, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_45", type="money", mode="user_entry")
def nonresident_apportionment_total_income_being_apportioned(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("f. Total income being apportioned 13f 0 0")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    val = fact(
        context,
        "nonresident_apportionment_total_income_being_apportioned",
        type="money",
        label="Total income being apportioned",
        description="f. Total income being apportioned 13f",
    )
    return value(val, evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_2.field_46", type="money", mode="calculated",
            provides="nonresident_apportionment_massachusetts_income")
def nonresident_apportionment_massachusetts_income(context):
    is_py = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    ev = embedded("g. Massachusetts income. Multiply line 13e by line 13f. Enter here and in appropriate lines above .13g 0 0")
    if is_py == "part_year_resident":
        return no_value(evidence=[ev])
    line_13e = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_44", type="rate")
    line_13f = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_45", type="money")
    if line_13e is None or line_13f is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_13e * line_13f), evidence=[ev])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_1", type="text", mode="copied")
def page_3_taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(val, evidence=[embedded("TAXPAYER’S FIRST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_2", type="text", mode="copied")
def page_3_taxpayer_middle_initial(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    return value(val, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_3", type="text", mode="copied")
def page_3_taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(val, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_4", type="text", mode="copied")
def page_3_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(val, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_5", type="money", mode="calculated",
            provides="nonresident_ratio_5_percent_income")
def line_14a_nonresident_ratio_5_percent_income(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("a. Total 5.0% income (from line 12). Not less than 0")
    instr_all_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "All nonresident taxpayers must complete lines\n14a to 14g to arrive at this ratio.",
    )
    instr_both = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "Note: If filing as both a nonresident and part-year\nresident, enter the total of Schedule R/NR, Part 1,\ncolumn D, lines 5 through 11.",
    )
    if is_part_year == "part_year_resident":
        return no_value(evidence=[form_text, instr_all_nr])
    if is_both == "both_nonresident_and_part_year_resident":
        d5 = fact(context, "wages_salaries_tips_nonresident_mass_source", type="money", label="Wages, salaries, tips: nonresident period from Mass. sources (col. d)")
        d6 = fact(context, "pensions_annuities_nonresident_mass_source", type="money", label="Pensions and annuities: nonresident period from Mass. sources (col. d)")
        d7 = fact(context, "bank_interest_nonresident_mass_source", type="money", label="Massachusetts bank interest: nonresident period from Mass. sources (col. d)")
        d8a = fact(context, "business_profession_income_loss_nonresident_mass_source", type="money", label="Business/profession income/loss: nonresident period from Mass. sources (col. d)")
        d8b = fact(context, "farming_income_loss_nonresident_mass_source", type="money", label="Farming income/loss: nonresident period from Mass. sources (col. d)")
        d9 = fact(context, "rental_royalty_income_loss_nonresident_mass_source", type="money", label="Rental, royalty, REMIC, partnership, S corp, trust income/loss: nonresident period from Mass. sources (col. d)")
        d10a = fact(context, "unemployment_compensation_nonresident_mass_source", type="money", label="Unemployment compensation: nonresident period from Mass. sources (col. d)")
        d10b = fact(context, "lottery_winnings_nonresident_mass_source", type="money", label="Massachusetts state lottery winnings: nonresident period from Mass. sources (col. d)")
        d11 = fact(context, "other_income_nonresident_mass_source", type="money", label="Other income (Schedule X): nonresident period from Mass. sources (col. d)")
        total_d = (
            (d5 if d5 is not None else dollars(0))
            + (d6 if d6 is not None else dollars(0))
            + (d7 if d7 is not None else dollars(0))
            + (d8a if d8a is not None else dollars(0))
            + (d8b if d8b is not None else dollars(0))
            + (d9 if d9 is not None else dollars(0))
            + (d10a if d10a is not None else dollars(0))
            + (d10b if d10b is not None else dollars(0))
            + (d11 if d11 is not None else dollars(0))
        )
        return value(max(total_d, dollars(0)), evidence=[form_text, instr_both])
    line_12_is_loss = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_33", type="boolean")
    line_12 = field(context, "ma.source_documents.2025_form_1_nrpy.page_2.field_34", type="money", blank="zero")
    instr_14a = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "Enter in line 14a total 5.0% income from line 12.",
    )
    instr_loss = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "Enter any loss as 0.",
    )
    if line_12_is_loss or line_12 < dollars(0):
        return value(dollars(0), evidence=[form_text, instr_14a, instr_loss])
    return value(line_12, evidence=[form_text, instr_14a])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_6", type="money", mode="calculated",
            provides="nonresident_ratio_capital_gain_income")
def line_14c_nonresident_ratio_capital_gain_income(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded(
        "c. Total capital gain income, if any (total of Schedule B, Part 1, line 7; Schedule B, Part 2, line 13c; Schedule D, line 13)."
    )
    form_floor = embedded("Not less than 0")
    instr_all_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "All nonresident taxpayers must complete lines\n14a to 14g to arrive at this ratio.",
    )
    instr_both = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "If filing as both a nonresident and part-year\nresident, enter the total of Schedule R/NR, Part 1,\ncolumn D",
    )
    if is_part_year == "part_year_resident":
        return no_value(evidence=[form_text, form_floor, instr_all_nr])
    if is_both == "both_nonresident_and_part_year_resident":
        d24 = fact(context, "interest_dividends_nonresident_mass_source", type="money", label="Interest and dividends: nonresident period from Mass. sources (col. d)")
        d27 = fact(context, "certain_capital_gains_nonresident_mass_source", type="money", label="Certain capital gains: nonresident period from Mass. sources (col. d)")
        d28 = fact(context, "long_term_capital_gains_losses_nonresident_mass_source", type="money", label="Long-term capital gains/losses: nonresident period from Mass. sources (col. d)")
        total_d_cap = (
            (d24 if d24 is not None else dollars(0))
            + (d27 if d27 is not None else dollars(0))
            + (d28 if d28 is not None else dollars(0))
        )
        return value(max(total_d_cap, dollars(0)), evidence=[form_text, form_floor, instr_both])
    sched_b_7 = semantic_value(
        context,
        "interest_and_dividends_subtotal_before_deductions",
        type="money",
        blank="zero",
    )
    sched_b_13c = semantic_value(
        context,
        "short_term_capital_gains_after_exclusions",
        type="money",
        blank="zero",
    )
    is_dis = field(context, "ma.source_documents.2025_form_1_nrpy.page_4.field_5", type="boolean")
    instr_14c = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "Read the instructions for lines 24, 27 and 28. If\nthese items apply to you, combine Schedule B,\nPart 1, line 7 and Part 2, line 13c (but not less than\n0) and Schedule D, line 13 (but not less than 0),\nand enter the total in line 14c.",
    )
    sched_b_part = max(sched_b_7, dollars(0)) + max(sched_b_13c, dollars(0))
    if is_dis is True:
        dis_14_is_loss = semantic_value(context, "subtotal_subtract_lines_12_and_13_from_line_11_is_loss", type="boolean")
        dis_14_raw = semantic_value(context, "subtotal_subtract_lines_12_and_13_from_line_11", type="money", blank="zero")
        dis_14_signed = -abs(dis_14_raw) if dis_14_is_loss is True else dis_14_raw
        dis_col_a = semantic_value(context, "subtotal_combine_line_1_and_line_2_col_a", type="money", blank="zero")
        dis_col_b = semantic_value(context, "subtotal_combine_line_1_and_line_2_col_b", type="money", blank="zero")
        dis_col_c = semantic_value(context, "subtotal_combine_line_1_and_line_2_col_c", type="money", blank="zero")
        dis_col_d = semantic_value(context, "subtotal_combine_line_1_and_line_2_col_d", type="money", blank="zero")
        dis_col_e = semantic_value(context, "subtotal_combine_line_1_and_line_2_col_e", type="money", blank="zero")
        dis_col_f = semantic_value(context, "subtotal_combine_line_1_and_line_2_col_f", type="money", blank="zero")
        sched_d_part = max(dis_14_signed + dis_col_a + dis_col_b + dis_col_c + dis_col_d + dis_col_e + dis_col_f, dollars(0))
    else:
        sched_d_13_is_loss = semantic_value(
            context,
            "capital_gains_subtotal_after_collectibles_is_loss",
            type="boolean",
        )
        sched_d_13_raw = semantic_value(
            context,
            "capital_gains_subtotal_after_collectibles_amount",
            type="money",
            blank="zero",
        )
        sched_d_part = dollars(0) if (sched_d_13_is_loss or sched_d_13_raw < dollars(0)) else sched_d_13_raw
    total = max(sched_b_part + sched_d_part, dollars(0))
    return value(total, evidence=[form_text, form_floor, instr_14c])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_7", type="money", mode="calculated",
            provides="nonresident_ratio_total_income_this_return")
def line_14d_nonresident_ratio_total_income_this_return(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    form_text = embedded("d. Total income this return. Add lines 14a through 14c")
    instr_all_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "All nonresident taxpayers must complete lines\n14a to 14g to arrive at this ratio.",
    )
    if is_part_year == "part_year_resident":
        return no_value(evidence=[form_text, instr_all_nr])
    line_14a = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_5", type="money", blank="zero")
    line_14c = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_6", type="money", blank="zero")
    return value(line_14a + line_14c, evidence=[form_text])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_8", type="money", mode="calculated",
            provides="nonresident_ratio_non_massachusetts_source_income")
def line_14e_nonresident_ratio_non_massachusetts_source_income(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("e. Non-Massachusetts source income. Not less than 0. See instructions .14e")
    instr_all_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "All nonresident taxpayers must complete lines\n14a to 14g to arrive at this ratio.",
    )
    if is_part_year == "part_year_resident":
        return no_value(evidence=[form_text, instr_all_nr])
    if is_both == "both_nonresident_and_part_year_resident":
        instr_both_14e = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
            "Note: If filing as both a nonresident and part-year\nresident, see instructions for Schedule R/NR,\nPart 1.",
        )
        instr_both_14f = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
            "Note: If filing as both a nonresident and part-\nyear resident, enter Schedule R/NR, Part 1",
        )
        col_c = semantic_value(context, "total_income_nonresident_period", type="money")
        col_d = semantic_value(context, "total_income_nonresident_mass_source", type="money", blank="zero")
        if col_c is None:
            return no_value(evidence=[form_text, instr_both_14e, instr_both_14f])
        return value(max(col_c - col_d, dollars(0)), evidence=[form_text, instr_both_14e, instr_both_14f])
    instr_14e = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "This is the additional\nincome that would have been reported by you if\nyou had been a Massachusetts resident that you\nreceived from non-Massachusetts sources.",
    )
    non_ma_income = fact(
        context,
        "non_massachusetts_source_income_from_us_form_1040",
        type="money",
        label="Non-Massachusetts source income from U.S. Form 1040 or Form 1040-NR",
        description="Total income from non-Massachusetts sources received during 2025 that would be taxable in Massachusetts if you were a Massachusetts resident, reconciled from U.S. Form 1040 or U.S. Form 1040-NR total income (excluding amounts already in line 14d).",
    )
    if non_ma_income is None:
        return no_value(evidence=[form_text, instr_14e])
    return value(max(non_ma_income, dollars(0)), evidence=[form_text, instr_14e])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_9", type="money", mode="calculated",
            provides="nonresident_ratio_total_income")
def line_14f_nonresident_ratio_total_income(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded("f. Total income. Add lines 14d and line 14e. See instructions")
    instr_all_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "All nonresident taxpayers must complete lines\n14a to 14g to arrive at this ratio.",
    )
    if is_part_year == "part_year_resident":
        return no_value(evidence=[form_text, instr_all_nr])
    if is_both == "both_nonresident_and_part_year_resident":
        instr_both_14f = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
            "Note: If filing as both a nonresident and part-\nyear resident, enter Schedule R/NR, Part 1",
        )
        instr_loss = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
            "Enter any loss as 0.",
        )
        col_c = semantic_value(context, "total_income_nonresident_period", type="money")
        if col_c is None:
            return no_value(evidence=[form_text, instr_both_14f])
        return value(max(col_c, dollars(0)), evidence=[form_text, instr_both_14f, instr_loss])
    line_14d = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_7", type="money", blank="zero")
    line_14e = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_8", type="money", blank="zero")
    instr_14f = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "Add line 14d and line 14e.",
    )
    return value(line_14d + line_14e, evidence=[form_text, instr_14f])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_10", type="rate", mode="calculated",
            provides="nonresident_deduction_and_exemption_ratio")
def line_14g_nonresident_deduction_and_exemption_ratio(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    form_text = embedded("g. Deduction and exemption ratio. Divide line 14d by line 14f")
    instr_all_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "All nonresident taxpayers must complete lines\n14a to 14g to arrive at this ratio.",
    )
    if is_part_year == "part_year_resident":
        return no_value(evidence=[form_text, instr_all_nr])
    line_14d = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_7", type="money")
    line_14f = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_9", type="money")
    instr_14g = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
        "Divide line 14d by line 14f. Carry this division out to\nfour decimal places. Failure to do so may delay the\nprocessing of your return. Enter the result in line\n14g.",
    )
    if line_14d is None or line_14f is None or line_14f <= dollars(0):
        return no_value(evidence=[form_text, instr_14g])
    return value(min(1.0, max(0.0, round_rate(line_14d / line_14f, 4))), evidence=[form_text, instr_14g])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_11", type="money", mode="calculated",
            provides="social_security_medicare_taxpayer")
def line_15a_social_security_medicare_taxpayer(context):
    is_composite = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text = embedded(
        "15 a. Amount you paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement. Not more than $2,000"
    )
    instr_15 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Enter in lines 15a and 15b the amount you, and\nyour spouse if filing jointly, paid to Social Secu\u00ad\nrity (FICA), Medicare or Railroad Retirement and\nthe U.S. or Massachusetts Retirement Systems\nduring 2025 as shown on your Form W-2 that is\ndirectly related to income taxable by Massachu\u00ad\nsetts included in line 12, but not more than $2,000\neach.",
    )
    if is_composite == "nonresident_composite_return":
        return no_value(evidence=[form_text, instr_15])
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
            "If filing as both a nonresident and a part-year res\u00ad\nident, be sure to read the instructions for Sched\u00ad\nule R/NR before completing line 14.",
        )
        rnr_val = semantic_value(context, "soc_sec_medicare_retirement_taxpayer_total", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, instr_15, rnr_instr])
        return value(min(rnr_val, dollars(2000)), evidence=[form_text, instr_15, rnr_instr])
    paid = fact(
        context,
        "taxpayer.social_security_medicare_retirement_deduction",
        type="money",
        label="Amount you paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement (from Form W-2 and U.S. Form 1040)",
        description="Total amount you actually paid during 2025 to Social Security (FICA), Medicare, Railroad Retirement, or U.S. or Massachusetts Retirement Systems as shown on Form W-2 (plus self-employment tax from U.S. Form 1040) directly related to income taxable by Massachusetts included in line 12 (before the $2,000 limit).",
    )
    if paid is None:
        return no_value(evidence=[form_text, instr_15])
    return value(min(paid, dollars(2000)), evidence=[form_text, instr_15])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_12", type="money", mode="calculated",
            provides="social_security_medicare_spouse")
def line_15b_social_security_medicare_spouse(context):
    is_composite = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    form_text = embedded(
        "b. Amount spouse paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement. Not more than $2,000."
    )
    instr_15 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Enter in lines 15a and 15b the amount you, and\nyour spouse if filing jointly, paid to Social Secu\u00ad\nrity (FICA), Medicare or Railroad Retirement and\nthe U.S. or Massachusetts Retirement Systems\nduring 2025 as shown on your Form W-2 that is\ndirectly related to income taxable by Massachu\u00ad\nsetts included in line 12, but not more than $2,000\neach.",
    )
    if is_composite == "nonresident_composite_return" or mfj != "married_filing_jointly":
        return no_value(evidence=[form_text, instr_15])
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    if is_both == "both_nonresident_and_part_year_resident":
        rnr_instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0084",
            "If filing as both a nonresident and a part-year res\u00ad\nident, be sure to read the instructions for Sched\u00ad\nule R/NR before completing line 14.",
        )
        rnr_val = semantic_value(context, "soc_sec_medicare_retirement_spouse_total", type="money")
        if rnr_val is None:
            return no_value(evidence=[form_text, instr_15, rnr_instr])
        return value(min(rnr_val, dollars(2000)), evidence=[form_text, instr_15, rnr_instr])
    paid = fact(
        context,
        "spouse.social_security_medicare_retirement_deduction",
        type="money",
        label="Amount spouse paid to Social Security, Medicare, Railroad, U.S. or Massachusetts retirement (from Form W-2 and U.S. Form 1040)",
        description="Total amount your spouse actually paid during 2025 to Social Security (FICA), Medicare, Railroad Retirement, or U.S. or Massachusetts Retirement Systems as shown on Form W-2 (plus self-employment tax from U.S. Form 1040) directly related to income taxable by Massachusetts included in line 12 (before the $2,000 limit).",
    )
    if paid is None:
        return no_value(evidence=[form_text, instr_15])
    return value(min(paid, dollars(2000)), evidence=[form_text, instr_15])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_13", type="money", mode="user_entry")
def line_18a_qualified_massachusetts_rent_paid(context):
    is_nonresident = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_composite = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    form_heading = embedded("18 Rental deduction. (See instructions)")
    form_line = embedded(
        "a. Enter the total qualified Massachusetts rent paid in 2025 in the box then divide by 2 . . . . . . . ."
    )
    nr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Only those\nnonresidents who rented a house or apartment in\nMassachusetts and have no family home or other\ndwelling to which they normally return (or to\nwhich they could return in the future) in any other\nstate or country, can claim this deduction. Com\u00ad\nplete line 18 only if you filled in the oval below line\n18.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        nonresident_qualifies = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_15", type="boolean")
        if not nonresident_qualifies:
            return no_value(evidence=[form_heading, form_line, nr_instr])
    val = fact(
        context,
        "qualified_massachusetts_rent_paid",
        type="money",
        label="Total qualified Massachusetts rent paid in 2025",
        description="Total qualified rent paid in 2025 for your principal residence in Massachusetts (while a Massachusetts resident for part-year residents, or if you had no family home or dwelling outside Massachusetts for nonresidents).",
    )
    rent_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Enter the total amount of qualified rent paid\nby you during 2025 in line 18a.",
    )
    return value(val, evidence=[form_heading, form_line, rent_instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_14", type="money", mode="calculated",
            provides="rental_deduction")
def line_18_rental_deduction(context):
    is_nonresident = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_composite = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    form_text = embedded("\u00f7 2 = 18")
    nr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Only those\nnonresidents who rented a house or apartment in\nMassachusetts and have no family home or other\ndwelling to which they normally return (or to\nwhich they could return in the future) in any other\nstate or country, can claim this deduction. Com\u00ad\nplete line 18 only if you filled in the oval below line\n18.",
    )
    calc_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Divide line 18a by\n2 and enter the result, or $4,000 ($2,000 if mar\u00ad\nried filing a separate return), whichever is smaller,\nin line 18.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        nonresident_qualifies = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_15", type="boolean")
        if not nonresident_qualifies:
            return no_value(evidence=[form_text, nr_instr])
    rent_paid = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_13", type="money")
    if rent_paid is None:
        return no_value(evidence=[form_text, calc_instr])
    is_mfs = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_50", type="choice")
    half_rent = round_dollars(rent_paid / 2)
    if is_mfs == "married_filing_separately":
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
                cap = max(dollars(0), dollars(4000) - (spouse_ded if spouse_ded is not None else dollars(0)))
                return value(min(half_rent, cap), evidence=[form_text, calc_instr])
        return value(min(half_rent, dollars(2000)), evidence=[form_text, calc_instr])
    return value(min(half_rent, dollars(4000)), evidence=[form_text, calc_instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_15", type="boolean", mode="user_entry")
def line_18_is_nonresident_qualifying_for_rental_deduction(context):
    is_part_year = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_40", type="choice")
    is_both = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_41", type="choice")
    form_text_1 = embedded(
        "Nonresidents: Fill in if during 2025 you did not have a family home or any dwelling outside Massachusetts to which you generally or customarily returned or intend"
    )
    form_text_2 = embedded("to return in the future")
    form_text_3 = embedded("If filled in, you qualify for this deduction. If not filled in, you do not qualify for this deduction..")
    nr_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0085",
        "Only those\nnonresidents who rented a house or apartment in\nMassachusetts and have no family home or other\ndwelling to which they normally return (or to\nwhich they could return in the future) in any other\nstate or country, can claim this deduction. Com\u00ad\nplete line 18 only if you filled in the oval below line\n18.",
    )
    if is_part_year == "part_year_resident" or is_both == "both_nonresident_and_part_year_resident":
        return no_value(evidence=[form_text_1, form_text_2, form_text_3, nr_instr])
    val = fact(
        context,
        "is_nonresident_qualifying_for_rental_deduction",
        type="boolean",
        label="Nonresident qualifying for rental deduction (no dwelling outside Massachusetts)",
        description="Nonresidents only: during 2025 you did not have a family home or any dwelling outside Massachusetts to which you generally or customarily returned or intend to return in the future.",
    )
    return value(val, evidence=[form_text_1, form_text_2, form_text_3, nr_instr])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_16",
    type="money",
    mode="copied",
)
def other_deductions_from_schedule_y(context):
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    ev = embedded(
        "19 Other deductions from Schedule Y, line 19. Enclose Schedule Y . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .19"
    )
    if is_composite == "nonresident_composite_return":
        return no_value(evidence=[ev])
    val = semantic_value(context, "total_other_deductions", type="money")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_17",
    type="money",
    mode="calculated",
    provides="total_deductions",
)
def total_deductions(context):
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    ev = embedded(
        "20 TOTAL DEDUCTIONS. Add lines 15 through 19 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .20"
    )
    if is_composite == "nonresident_composite_return":
        return value(dollars(0), evidence=[ev])
    line_15a = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_15b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_12",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_16",
        type="money",
        blank="zero",
    )
    total = line_15a + line_15b + line_18 + line_19
    return value(total, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_18",
    type="money",
    mode="calculated",
    provides="income_after_deductions_5_percent",
)
def income_after_deductions_5_percent(context):
    line_12 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_2.field_34",
        type="money",
    )
    line_12_is_loss = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_2.field_33",
        type="boolean",
    )
    line_20 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_17",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "21 5.0% INCOME AFTER DEDUCTIONS. Subtract line 20 from line 12. Not less than 0 . . . . . . . . . . . . . . . . . . .21"
    )
    if line_12 is None:
        return no_value(evidence=[ev])
    if line_12_is_loss:
        return value(dollars(0), evidence=[ev])
    result = line_12 - line_20
    if result < dollars(0):
        return value(dollars(0), evidence=[ev])
    return value(result, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_19",
    type="money",
    mode="copied",
)
def total_exemption_amount_line_22a(context):
    val = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_2.field_18",
        type="money",
    )
    ev = embedded("22 a. Total exemption amount (from line 4g)")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_20",
    type="money",
    mode="calculated",
    provides="allowable_exemptions",
)
def allowable_exemptions(context):
    line_22a = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_19",
        type="money",
    )
    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    ev = embedded(
        "Part-year residents: Multiply line 22a by line 3. Nonresidents: Multiply line 22a by line 14g . . . . . . . . . . . . . . . . . . .22"
    )
    if residency == "part_year_resident":
        ratio = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_1.field_57",
            type="rate",
        )
        instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0086",
            "Part-year residents. Prorate your total exemp­\ntions claimed on Form 1-NR/PY by multiplying\nline 22a by line 3 and entering the result in line 22.",
        )
        if line_22a is None or ratio is None:
            return no_value(evidence=[ev, instr])
        return value(round_dollars(line_22a * ratio), evidence=[ev, instr])
    if residency == "nonresident":
        ratio = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_3.field_10",
            type="rate",
        )
        instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0086",
            "Nonresidents. Prorate your exemptions using the\nratio of your Massachusetts income to your total\nincome by multiplying line 22a by line 14g and en­\ntering the result in line 22.",
        )
        if line_22a is None or ratio is None:
            return no_value(evidence=[ev, instr])
        return value(round_dollars(line_22a * ratio), evidence=[ev, instr])
    if residency == "both_nonresident_and_part_year_resident":
        sch_rnr_val = semantic_value(
            context,
            "exemptions_total_adjusted",
            type="money",
        )
        instr = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0086",
            "Filing as both nonresident and part-year resi­\ndent. Enter the amount from Schedule R/NR, line\n22, column e in line 22.",
        )
        if sch_rnr_val is None:
            return no_value(evidence=[ev, instr])
        return value(sch_rnr_val, evidence=[ev, instr])
    if residency == "nonresident_composite_return":
        return value(dollars(0), evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_21",
    type="money",
    mode="calculated",
    provides="income_after_exemptions_5_percent",
)
def income_after_exemptions_5_percent(context):
    line_21 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_18",
        type="money",
    )
    line_22 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_20",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "23 5.0% INCOME AFTER EXEMPTIONS. Subtract line 22 from line 21. Not less than 0. If line 21 is less"
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0087",
        "Subtract line 22 from line 21. Enter the result in\nline 23, but not less than 0.",
    )
    if line_21 is None:
        return no_value(evidence=[ev, instr])
    if line_21 < line_22:
        return value(dollars(0), evidence=[ev, instr])
    return value(line_21 - line_22, evidence=[ev, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_22",
    type="money",
    mode="copied",
)
def interest_and_dividend_income(context):
    val = semantic_value(context, "taxable_interest_and_dividends", type="money")
    ev = embedded(
        "24 INTEREST AND DIVIDEND INCOME from Schedule B, line 38. Not less than 0. Enclose Schedule B"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_23",
    type="money",
    mode="calculated",
    provides="total_taxable_5_percent_income",
)
def total_taxable_5_percent_income(context):
    line_23 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_21",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_22",
        type="money",
        blank="zero",
    )
    ev = embedded("25 TOTAL TAXABLE 5.0% INCOME. Add lines 23 and 24")
    return value(line_23 + line_24, evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_24",
    type="boolean",
    mode="user_entry",
)
def opt_for_optional_5_85_tax_rate(context):
    val = fact(
        context,
        "opt_for_optional_5_85_tax_rate",
        type="boolean",
        label="Choosing optional 5.85% tax rate",
        description="Note: If choosing the optional 5.85% tax rate, fill in oval and see instructions",
    )
    return value(
        val,
        evidence=[
            embedded("Note: If choosing the optional 5.85% tax rate, fill in oval"),
            embedded("and see instructions"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_3.field_25",
    type="money",
    mode="calculated",
    provides="tax_on_5_percent_income",
)
def tax_on_5_percent_income(context):
    line_25 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_23",
        type="money",
    )
    opt_in = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_24",
        type="boolean",
    )
    ev_line = embedded(
        "26 TAX ON 5.0% INCOME (from tax table). If line 25 is more than $24,000, multiply by .05."
    )
    if line_25 is None:
        return no_value(evidence=[ev_line])

    if opt_in:
        ev_opt = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0089",
            "If choosing the optional 5.85% tax rate,\nmultiply line 25 and Schedule D, line 21 by .0585\nand fill in the oval.",
        )
        return value(round_dollars(line_25 * 0.0585), evidence=[ev_opt])

    if line_25 > dollars(24000):
        ev_over = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0089",
            "If line 25 is greater than $24,000 multiply\nby 0.05 and enter the result in line 26.",
        )
        return value(round_dollars(line_25 * 0.05), evidence=[ev_line, ev_over])

    if line_25 < dollars(10):
        ev_under_10 = instruction(
            "ma.source_documents.2025_form_1_nrpy_instructions.section_0134",
            "If your 5.0% income for the tax table is less than $10, your tax is 0.",
        )
        return value(dollars(0), evidence=[ev_under_10])

    table_tax = lookup(
        context,
        "ma.form1nrpy.tax_table_5_percent",
        keys=[line_25],
        type="money",
        column="tax",
    )
    ev_table = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0089",
        "If line 25 is not more than $24,000, find the proper\ntax by using the tax tables found in the back of this\nbooklet.",
    )
    if table_tax is not None:
        return value(table_tax, evidence=[ev_line, ev_table])

    return no_value(evidence=[ev_line, ev_table])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_26", type="money", mode="copied")
def line_27a_8_5_percent_income(context):
    line_39 = semantic_value(context, "total_taxable_capital_gains", type="money")
    src = embedded("27 INCOME FROM SCHEDULE B (see instructions). Not less than 0. Enclose Schedule B.")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0090",
        "Enter in line 27a the amount from Schedule B,\nline 39.",
    )
    if line_39 is None:
        return no_value(evidence=[src, instr])
    line_27b = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_28", type="money", blank="zero")
    result = max(line_39, dollars(0)) - line_27b
    return value(max(result, dollars(0)), evidence=[src, instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_27", type="money", mode="calculated",
            provides="tax_on_8_5_percent_income")
def line_27a_tax_on_8_5_percent_income(context):
    income = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_26", type="money")
    src = embedded("\u00d7 .085 = 27a")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0090",
        "Multiply this amount by 0.085 (8.5%) and\nenter the tax in line 27a.",
    )
    if income is None:
        return no_value(evidence=[src, instr])
    return value(round_dollars(income * 0.085), evidence=[src, instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_28", type="money", mode="calculated",
            provides="schedule_b_12_percent_income")
def line_27b_12_percent_income(context):
    line_39 = semantic_value(context, "total_taxable_capital_gains", type="money")
    src = embedded("27 INCOME FROM SCHEDULE B (see instructions). Not less than 0. Enclose Schedule B.")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0090",
        "Enter in line 27b Capital Gains taxed at 12%.",
    )
    if line_39 is None:
        return no_value(evidence=[src, instr])
    line_11 = fact(
        context,
        "long_term_gains_collectibles_pre_1996_installment_sales_amount",
        type="money",
        label="Schedule B, Part 2, line 11 amount",
        description="Massachusetts long-term capital gains on collectibles and pre-1996 installment sales, from Massachusetts Schedule B, Part 2, line 11 (from Massachusetts Schedule D, line 12)",
    )
    if line_11 is None or line_11 <= dollars(0):
        return value(dollars(0), evidence=[src, instr])
    ltgd = semantic_value(context, "long_term_gains_deduction", type="money", blank="zero")
    excess = semantic_value(context, "excess_exemptions", type="money", blank="zero")
    cap = max(ltgd - excess, dollars(0))
    return value(min(max(line_39, dollars(0)), cap), evidence=[src, instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_29", type="money", mode="calculated",
            provides="tax_on_12_percent_income")
def line_27b_tax_on_12_percent_income(context):
    income = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_28", type="money")
    src = embedded("\u00d7 .12 = 27b")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0090",
        "tiply this amount by .12 (12%) and enter the tax\nin line 27b.",
    )
    if income is None:
        return no_value(evidence=[src, instr])
    return value(round_dollars(income * 0.12), evidence=[src, instr])


@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_3.field_30", type="money", mode="calculated",
            provides="total_tax_on_income_from_schedule_b")
def line_27_total_tax_on_schedule_b_income(context):
    a = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_27", type="money", blank="zero")
    b = field(context, "ma.source_documents.2025_form_1_nrpy.page_3.field_29", type="money", blank="zero")
    src = embedded("TOTAL TAX ON INCOME FROM SCHEDULE B. Add lines 27a and 27b")
    return value(a + b, evidence=[src])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_4.field_1", type="text", mode="copied")
def page_4_taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(val, evidence=[embedded("TAXPAYER’S FIRST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_4.field_2", type="text", mode="copied")
def page_4_taxpayer_middle_initial(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="Taxpayer's middle initial")
    return value(val, evidence=[embedded("M.I.")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_4.field_3", type="text", mode="copied")
def page_4_taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Taxpayer's last name")
    return value(val, evidence=[embedded("LAST NAME")])

@field_rule(target="ma.source_documents.2025_form_1_nrpy.page_4.field_4", type="text", mode="copied")
def page_4_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(val, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_5",
    type="boolean",
    mode="user_entry",
)
def line_28_is_filing_schedule_dis(context):
    val = fact(
        context,
        "return.is_filing_schedule_d_is",
        type="boolean",
        label="Filing Schedule D-IS, Installment Sales",
        description="If filing Schedule D-IS, Installment Sales, fill in oval and enclose Schedule D-IS",
    )
    return value(
        val,
        evidence=[
            embedded("If filing Schedule D-IS, Installment Sales, fill in oval and enclose Schedule D-IS"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_6",
    type="money",
    mode="copied",
)
def line_28_tax_on_long_term_capital_gains(context):
    is_dis = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_5",
        type="boolean",
    )
    form_text = embedded(
        "28 TAX ON LONG-TERM CAPITAL GAINS (from Schedule D, line 22). Not less than 0. Enclose Schedule D."
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0091",
        "Enter in line 28 the amount from Schedule D, line\n22, but not less than 0.",
    )
    if is_dis is True:
        val = semantic_value(context, "total_tax_on_long_term_capital_gains", type="money")
        dis_text = embedded(
            "If filing Schedule D-IS, Installment Sales, fill in oval and enclose Schedule D-IS"
        )
        if val is None:
            return no_value(evidence=[form_text, dis_text, instr])
        return value(max(val, dollars(0)), evidence=[form_text, dis_text, instr])
    val = semantic_value(context, "tax_on_long_term_capital_gains_amount", type="money")
    if val is None:
        return no_value(evidence=[form_text, instr])
    return value(max(val, dollars(0)), evidence=[form_text, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_7",
    type="boolean",
    mode="calculated",
    provides="excess_exemptions_used",
)
def line_28_excess_exemptions_used(context):
    is_dis = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_5",
        type="boolean",
    )
    sched_b_excess = semantic_value(
        context,
        "excess_exemptions",
        type="money",
        blank="zero",
    )
    sched_d_excess = semantic_value(
        context,
        "excess_exemptions_amount",
        type="money",
        blank="zero",
    )
    dis_excess = dollars(0)
    if is_dis is True:
        dis_main = semantic_value(context, "excess_exemptions_schedule_d_is", type="money", blank="zero")
        dis_a = semantic_value(context, "excess_exemptions_col_a", type="money", blank="zero")
        dis_b = semantic_value(context, "excess_exemptions_col_b", type="money", blank="zero")
        dis_c = semantic_value(context, "excess_exemptions_col_c", type="money", blank="zero")
        dis_d = semantic_value(context, "excess_exemptions_col_d", type="money", blank="zero")
        dis_e = semantic_value(context, "excess_exemptions_col_e", type="money", blank="zero")
        dis_f = semantic_value(context, "excess_exemptions_col_f", type="money", blank="zero")
        dis_excess = dis_main + dis_a + dis_b + dis_c + dis_d + dis_e + dis_f
    form_text = embedded(
        "If excess exemptions were used in calculating lines 24, 27 or 28, fill in oval and see instructions"
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0093",
        "If excess exemptions were used in calculating\nlines 24, 27 or 28 (see Schedule B, line 36 and/\nor Schedule D, line 20), be sure to fill in the oval\nin line 28.",
    )
    if sched_b_excess > dollars(0) or sched_d_excess > dollars(0) or dis_excess > dollars(0):
        return value(True, evidence=[form_text, instr])
    return value(False, evidence=[form_text, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_8",
    type="money",
    mode="calculated",
    provides="credit_recapture_amount",
)
def line_29_credit_recapture_amount(context):
    row_1 = semantic_value(context, "recapture_addition_to_excise_row_1", type="money", blank="zero")
    row_2 = semantic_value(context, "recapture_addition_to_excise_row_2", type="money", blank="zero")
    row_3 = semantic_value(context, "recapture_addition_to_excise_row_3", type="money", blank="zero")
    row_4 = semantic_value(context, "recapture_addition_to_excise_row_4", type="money", blank="zero")
    row_5 = semantic_value(context, "recapture_addition_to_excise_row_5", type="money", blank="zero")
    row_6 = semantic_value(context, "recapture_addition_to_excise_row_6", type="money", blank="zero")
    row_7 = semantic_value(context, "recapture_addition_to_excise_row_7", type="money", blank="zero")
    row_8 = semantic_value(context, "recapture_addition_to_excise_row_8", type="money", blank="zero")
    row_9 = semantic_value(context, "recapture_addition_to_excise_row_9", type="money", blank="zero")
    row_10 = semantic_value(context, "recapture_addition_to_excise_row_10", type="money", blank="zero")
    row_11 = semantic_value(context, "recapture_addition_to_excise_row_11", type="money", blank="zero")
    row_12 = semantic_value(context, "recapture_addition_to_excise_row_12", type="money", blank="zero")
    row_13 = semantic_value(context, "recapture_addition_to_excise_row_13", type="money", blank="zero")
    row_14 = semantic_value(context, "recapture_addition_to_excise_row_14", type="money", blank="zero")
    row_15 = semantic_value(context, "recapture_addition_to_excise_row_15", type="money", blank="zero")
    row_16 = semantic_value(context, "recapture_addition_to_excise_row_16", type="money", blank="zero")
    row_17 = semantic_value(context, "recapture_addition_to_excise_row_17", type="money", blank="zero")
    row_18 = semantic_value(context, "recapture_addition_to_excise_row_18", type="money", blank="zero")
    row_19 = semantic_value(context, "recapture_addition_to_excise_row_19", type="money", blank="zero")
    total = (
        row_1 + row_2 + row_3 + row_4 + row_5
        + row_6 + row_7 + row_8 + row_9 + row_10
        + row_11 + row_12 + row_13 + row_14 + row_15
        + row_16 + row_17 + row_18 + row_19
    )
    form_text = embedded("29 Credit recapture amount. Enclose Schedule CRS. See instructions .29")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0094",
        "Complete and enclose Schedule CRS, Credit\nRecapture Schedule.",
    )
    return value(total, evidence=[form_text, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_9",
    type="money",
    mode="user_entry",
)
def line_30_additional_tax_on_installment_sales(context):
    val = fact(
        context,
        "additional_tax_on_installment_sales",
        type="money",
        label="Additional tax on installment sales",
        description="Additional tax representing an interest charge on deferred tax on gain from certain installment sales",
    )
    form_text = embedded("30 Additional tax on installment sales. See instructions")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0095",
        "An addition to tax applies for taxpayers who have\ndeferred the gain, and the tax associated with that\ngain, on certain installment sales. This addition to\ntax is measured by an interest charge on the tax\nthat has been deferred.",
    )
    return value(val, evidence=[form_text, instr])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_10",
    type="boolean",
    mode="calculated",
    provides="is_qualifying_no_tax_status",
)
def line_31_is_qualifying_no_tax_status(context):
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_50",
        type="choice",
    )
    form_text = embedded(
        "31 If you qualify for No Tax Status, fill in oval and enter 0 in line 32. Enclose Schedule NTS-L-NR/PY."
    )
    instr_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
        "Note: If married filing separately you do not qualify\nfor No Tax Status or the Limited Income Credit.",
    )
    if is_composite == "nonresident_composite_return" or is_mfs == "married_filing_separately":
        return value(False, evidence=[form_text, instr_mfs])
    agi = semantic_value(
        context,
        "schedule_nts_l_nrpy_massachusetts_adjusted_gross_income",
        type="money",
    )
    threshold = semantic_value(
        context,
        "no_tax_status_threshold",
        type="money",
    )
    instr_31 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
        "If you qualify for No Tax Status, fill in the oval\nin line 31, enter 0 in line 32 and omit lines 33\nthrough 35. Be sure to enclose Schedule NTS-\nL-NR/PY with your return.",
    )
    instr_nts = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0131",
        "If line 10 is less than or equal to line 11, you qualify\nfor No Tax Status.",
    )
    if agi is not None and threshold is not None and agi <= threshold:
        return value(True, evidence=[form_text, instr_31, instr_nts])
    return value(False, evidence=[form_text, instr_31, instr_nts])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_11",
    type="money",
    mode="calculated",
    provides="income_tax_before_surtax",
)
def line_32a_income_tax_before_surtax(context):
    line_26 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_27 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_30",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_6",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_8",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_9",
        type="money",
        blank="zero",
    )
    form_text = embedded("a. Income tax. Add lines 26 through 30 32a")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0099",
        "Add lines 26-30, enter the total in line 32a.",
    )
    return value(
        line_26 + line_27 + line_28 + line_29 + line_30,
        evidence=[form_text, instr],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_12",
    type="money",
    mode="copied",
)
def line_32b_surtax_amount(context):
    val = semantic_value(context, "surtax_amount", type="money")
    form_text = embedded("b. 4% Surtax (from Schedule 4% Surtax, line 7) 32b")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0099",
        "Enter in line 32b the amount from line 7 from the\nSchedule 4% Surtax.",
    )
    if val is None:
        return no_value(evidence=[form_text, instr])
    return value(val, evidence=[form_text, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_13",
    type="money",
    mode="user_entry",
)
def line_32c_massachusetts_composite_income_tax_paid(context):
    line_32b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_12",
        type="money",
        blank="zero",
    )
    form_text = embedded(
        "line 32 c. If line 32 b is greater than 0, enter the amount of Massachusetts income tax paid on your behalf on a Form MA NRCR, Nonresident Composite Return. Otherwise enter 0"
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0099",
        "Eligible nonresidents should deter\u00ad\nmine their share of any income tax reported and\npaid on a composite filing and include it on Form\n1-NR/PY, line 32c.",
    )
    if line_32b <= dollars(0):
        return value(dollars(0), evidence=[form_text, instr])
    val = fact(
        context,
        "massachusetts_composite_income_tax_paid",
        type="money",
        label="Massachusetts income tax paid on your behalf on Form MA NRCR",
        description="Amount of Massachusetts income tax paid on your behalf on a Form MA NRCR, Nonresident Composite Return (if line 32b is greater than 0)",
    )
    return value(val, evidence=[form_text, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_14",
    type="money",
    mode="calculated",
    provides="total_tax",
)
def line_32_total_tax(context):
    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_10",
        type="boolean",
    )
    form_text = embedded("Total tax. Subtract line 32c from the total of lines 32a and 32b .32")
    instr_31 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
        "If you qualify for No Tax Status, fill in the oval\nin line 31, enter 0 in line 32 and omit lines 33\nthrough 35. Be sure to enclose Schedule NTS-\nL-NR/PY with your return. Also, enter 0 in line 36\nand complete Form 1-NR/PY. However, if there is\nan amount entered in line 29, Credit Recapture\nAmount and/or line 30, Additional Tax on Install\u00ad\nment Sale, enter that amount in line 32 and com\u00ad\nplete lines 34 and 35.",
    )
    if no_tax_status:
        line_29 = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_8",
            type="money",
            blank="zero",
        )
        line_30 = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_9",
            type="money",
            blank="zero",
        )
        recapture_and_installment = line_29 + line_30
        if recapture_and_installment > dollars(0):
            return value(recapture_and_installment, evidence=[form_text, instr_31])
        return value(dollars(0), evidence=[form_text, instr_31])

    line_32a = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_11",
        type="money",
        blank="zero",
    )
    line_32b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_12",
        type="money",
        blank="zero",
    )
    instr_32 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0099",
        "Subtract line 32c from the total of lines 32a and\n32b and enter the result in line 32.",
    )
    if line_32b > dollars(0):
        line_32c = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_13",
            type="money",
            blank="zero",
        )
        return value(line_32a + line_32b - line_32c, evidence=[form_text, instr_32])
    form_32c = embedded(
        "line 32 c. If line 32 b is greater than 0, enter the amount of Massachusetts income tax paid on your behalf on a Form MA NRCR, Nonresident Composite Return. Otherwise enter 0"
    )
    return value(line_32a, evidence=[form_text, form_32c, instr_32])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_15",
    type="money",
    mode="copied",
)
def line_33_limited_income_credit(context):
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_50",
        type="choice",
    )
    form_text = embedded("33 Limited Income Credit. Enclose Schedule NTS-L-NR/PY")
    if is_composite == "nonresident_composite_return":
        return value(dollars(0), evidence=[form_text])
    instr_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
        "Note: If married filing separately you do not qualify\nfor No Tax Status or the Limited Income Credit.",
    )
    if is_mfs == "married_filing_separately":
        return no_value(evidence=[form_text, instr_mfs])

    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_10",
        type="boolean",
    )
    instr_nts = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
        "If you qualify for No Tax Status, fill in the oval\nin line 31, enter 0 in line 32 and omit lines 33\nthrough 35.",
    )
    if no_tax_status:
        return no_value(evidence=[form_text, instr_nts])

    val = semantic_value(context, "limited_income_credit", type="money")
    instr_33 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0131",
        "If line 15 is larger than line 16,\nsubtract line 16 from line 15, and enter the result\nhere and in line 33 on Form 1-NR/PY.",
    )
    if val is None:
        return no_value(evidence=[form_text, instr_33])
    return value(val, evidence=[form_text, instr_33])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_16",
    type="money",
    mode="calculated",
    provides="nrpy_taxes_paid_to_other_jurisdictions_credit",
)
def line_34_taxes_paid_to_other_jurisdictions_credit(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    form_text = embedded(
        "34 Income tax due to another state or jurisdiction (part-year residents only; from worksheet). Enclose Schedule OJC"
    )
    instr_34 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0101",
        "If any of the income earned while a part-year res\u00ad\nident and reported on this return is subject to tax\u00ad\nation in another state or jurisdiction and you have\nfiled a return and paid taxes in the other state or\njurisdiction, complete the following worksheet and\nenter the amount of credit in line 34.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        return no_value(evidence=[form_text, instr_34])

    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_10",
        type="boolean",
    )
    if no_tax_status:
        line_29 = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_8",
            type="money",
            blank="zero",
        )
        line_30 = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_9",
            type="money",
            blank="zero",
        )
        if line_29 + line_30 <= dollars(0):
            instr_nts = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
                "If you qualify for No Tax Status, fill in the oval\nin line 31, enter 0 in line 32 and omit lines 33\nthrough 35. Be sure to enclose Schedule NTS-\nL-NR/PY with your return. Also, enter 0 in line 36\nand complete Form 1-NR/PY. However, if there is\nan amount entered in line 29, Credit Recapture\nAmount and/or line 30, Additional Tax on Install\u00ad\nment Sale, enter that amount in line 32 and com\u00ad\nplete lines 34 and 35.",
            )
            return no_value(evidence=[form_text, instr_nts])

    instr_opt = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0101",
        "If you choose to pay the optional 5.85% tax\nrate, substitute 0.0585 for 0.05 in line 4 of the\nworksheet.",
    )
    instr_ws = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0102",
        "1 Enter the total 5 .0% income included in\nForm 1-NR/PY, line 12 on which\nyou paid taxes to another\njurisdiction . . . . . . .\n\n2. Enter the total of\nForm 1-NR/PY, line 12 . .\n\n3. Divide line 1 by line 2\nNot greater than \u201c1\u201d . . .\n\n4. Multiply Form 1-NR/PY,\nline 23 by 0 .05 . . . . .\n\n5. Enter any Limited Income\nCredit from Form 1-NR/PY,\nline 33 . . . . . . . . .\n\n6. Subtract line 5 from line 4\n\n7. Multiply line 6 by line 3 .\n\n8. Enter the amount of tax due to another\njurisdiction on income also reported on\nthis return before credits and payments\nThis includes payments made under the\nRhode Island Temporary Disability Insurance\nAct, if applicable If you are claiming a\ncredit for tax due to Canada or a Province\nof Canada, the amount reported on this\nline must be reduced by the amount\nclaimed as a foreign tax credit\non U .S Form 1040,\nSchedule 3, line 1 . . . .\n\n9. Enter the smaller of lines 7\nor 8 here and on\nForm 1-NR/PY, line 34 . .",
    )

    is_optional_rate = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_3.field_24",
        type="boolean",
    )
    rate = 0.0585 if is_optional_rate else 0.05
    line_33 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_15",
        type="money",
        blank="zero",
    )

    total_credit = dollars(0)
    any_applicable = False

    # Worksheet 1: 5.0% income earned while a part-year resident
    line_12_is_loss = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_2.field_33",
        type="boolean",
    )
    line_12_amount = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_2.field_34",
        type="money",
    )
    ws1_line_2 = (
        line_12_amount
        if line_12_amount is not None
        and not line_12_is_loss
        and line_12_amount > dollars(0)
        else dollars(0)
    )
    if ws1_line_2 > dollars(0):
        ws1_line_1 = fact(
            context,
            "return.other_jurisdiction_credit.five_percent_income_subject_to_tax",
            type="money",
            label="5.0% income subject to tax in another jurisdiction",
            description="Total 5.0% income included in Form 1-NR/PY, line 12 earned while a part-year resident on which you paid taxes to another jurisdiction.",
        )
        if ws1_line_1 is not None and ws1_line_1 > dollars(0):
            any_applicable = True
            ws1_line_3 = min(ws1_line_1 / ws1_line_2, 1)
            line_23 = field(
                context,
                "ma.source_documents.2025_form_1_nrpy.page_3.field_21",
                type="money",
                blank="zero",
            )
            ws1_line_4 = round_dollars(line_23 * rate)
            ws1_line_6 = max(ws1_line_4 - line_33, dollars(0))
            ws1_line_7 = round_dollars(ws1_line_6 * ws1_line_3)
            ws1_tax_due = fact(
                context,
                "return.other_jurisdiction_credit.five_percent_tax_due",
                type="money",
                label="Tax due to another jurisdiction on 5.0% income (before credits and payments)",
                description="Amount of tax due to another jurisdiction on 5.0% income also reported on this return before credits and payments, including Rhode Island Temporary Disability Insurance Act payments if applicable.",
            )
            ws1_canadian_ftc = fact(
                context,
                "return.other_jurisdiction_credit.five_percent_canadian_foreign_tax_credit",
                type="money",
                label="U.S. foreign tax credit claimed for Canadian tax on 5.0% income (U.S. Form 1040, Schedule 3, line 1)",
                description="If claiming a credit for tax due to Canada or a province of Canada on 5.0% income, enter the amount claimed as a foreign tax credit on U.S. Form 1040, Schedule 3, line 1.",
            )
            ws1_ftc = ws1_canadian_ftc if ws1_canadian_ftc is not None else dollars(0)
            ws1_line_8 = max(ws1_tax_due - ws1_ftc, dollars(0)) if ws1_tax_due is not None else dollars(0)
            total_credit = total_credit + max(min(ws1_line_7, ws1_line_8), dollars(0))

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
            description="Interest income (other than from Massachusetts banks), dividends, and 8.5%/12% capital gains reported on Schedule B earned while a part-year resident that are subject to income tax in another jurisdiction.",
        )
        if ws2_line_1 is not None and ws2_line_1 > dollars(0):
            any_applicable = True
            ws2_line_3 = min(ws2_line_1 / ws2_line_2, 1)
            line_24 = field(
                context,
                "ma.source_documents.2025_form_1_nrpy.page_3.field_22",
                type="money",
                blank="zero",
            )
            line_27 = field(
                context,
                "ma.source_documents.2025_form_1_nrpy.page_3.field_30",
                type="money",
                blank="zero",
            )
            ws2_line_4 = round_dollars(line_24 * rate) + line_27
            ws2_line_6 = max(ws2_line_4 - line_33, dollars(0))
            ws2_line_7 = round_dollars(ws2_line_6 * ws2_line_3)
            ws2_tax_due = fact(
                context,
                "return.other_jurisdiction_credit.schedule_b_tax_due",
                type="money",
                label="Tax due to another jurisdiction on Schedule B income (before credits and payments)",
                description="Amount of tax due to another jurisdiction on Schedule B income also reported on this return before credits and payments.",
            )
            ws2_canadian_ftc = fact(
                context,
                "return.other_jurisdiction_credit.schedule_b_canadian_foreign_tax_credit",
                type="money",
                label="U.S. foreign tax credit claimed for Canadian tax on Schedule B income (U.S. Form 1040, Schedule 3, line 1)",
                description="If claiming a credit for tax due to Canada or a province of Canada on Schedule B income, enter the amount claimed as a foreign tax credit on U.S. Form 1040, Schedule 3, line 1.",
            )
            ws2_ftc = ws2_canadian_ftc if ws2_canadian_ftc is not None else dollars(0)
            ws2_line_8 = max(ws2_tax_due - ws2_ftc, dollars(0)) if ws2_tax_due is not None else dollars(0)
            total_credit = total_credit + max(min(ws2_line_7, ws2_line_8), dollars(0))

    # Worksheet 3: Schedule D / Schedule D-IS long-term capital gains
    is_filing_d_is = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_5",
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
        d_is_line_14 = -abs(d_is_line_14_raw) if d_is_line_14_is_loss else d_is_line_14_raw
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
            description="Long-term capital gain income reported on Schedule D (or Schedule D-IS) earned while a part-year resident that is subject to income tax in another jurisdiction.",
        )
        if ws3_line_1 is not None and ws3_line_1 > dollars(0):
            any_applicable = True
            ws3_line_3 = min(ws3_line_1 / ws3_line_2, 1)
            line_28 = field(
                context,
                "ma.source_documents.2025_form_1_nrpy.page_4.field_6",
                type="money",
                blank="zero",
            )
            ws3_line_6 = max(line_28 - line_33, dollars(0))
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
            ws3_ftc = ws3_canadian_ftc if ws3_canadian_ftc is not None else dollars(0)
            ws3_line_8 = max(ws3_tax_due - ws3_ftc, dollars(0)) if ws3_tax_due is not None else dollars(0)
            total_credit = total_credit + max(min(ws3_line_7, ws3_line_8), dollars(0))

    if not any_applicable:
        return no_value(evidence=[form_text, instr_34, instr_opt, instr_ws])
    return value(max(total_credit, dollars(0)), evidence=[form_text, instr_34, instr_opt, instr_ws])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_17",
    type="money",
    mode="copied",
)
def line_35_other_credits(context):
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    form_text = embedded("35 Other credits (from Schedule CMS)")
    if is_composite == "nonresident_composite_return":
        return value(dollars(0), evidence=[form_text])
    no_tax_status = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_10",
        type="boolean",
    )
    if no_tax_status:
        line_29 = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_8",
            type="money",
            blank="zero",
        )
        line_30 = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_4.field_9",
            type="money",
            blank="zero",
        )
        if line_29 + line_30 <= dollars(0):
            instr_nts = instruction(
                "ma.source_documents.2025_form_1_nrpy_instructions.section_0098",
                "If you qualify for No Tax Status, fill in the oval\nin line 31, enter 0 in line 32 and omit lines 33\nthrough 35. Be sure to enclose Schedule NTS-\nL-NR/PY with your return. Also, enter 0 in line 36\nand complete Form 1-NR/PY. However, if there is\nan amount entered in line 29, Credit Recapture\nAmount and/or line 30, Additional Tax on Install\u00ad\nment Sale, enter that amount in line 32 and com\u00ad\nplete lines 34 and 35.",
            )
            return no_value(evidence=[form_text, instr_nts])

    val = semantic_value(context, "total_credits_taken_this_year", type="money")
    instr_35 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0103",
        "Enter the total from Schedule CMS, Credit Man\u00ad\nager Schedule. Be sure to enclose Schedule CMS\nwith your return.",
    )
    if val is None:
        return no_value(evidence=[form_text, instr_35])
    return value(val, evidence=[form_text, instr_35])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_18",
    type="money",
    mode="calculated",
    provides="income_tax_after_credits",
)
def line_36_income_tax_after_credits(context):
    line_32 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_14",
        type="money",
    )
    line_33 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_15",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_16",
        type="money",
        blank="zero",
    )
    line_35 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_17",
        type="money",
        blank="zero",
    )
    form_text = embedded(
        "36 INCOME TAX AFTER CREDITS. Subtract total of lines 33 through 35 from line 32. Not less than 0"
    )
    if line_32 is None:
        return no_value(evidence=[form_text])
    return value(
        max(line_32 - (line_33 + line_34 + line_35), dollars(0)),
        evidence=[form_text],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_19",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_endangered_wildlife(context):
    val = fact(
        context,
        "voluntary_contribution_endangered_wildlife",
        type="money",
        label="Endangered Wildlife Conservation contribution",
        description="a. Endangered Wildlife Conservation 37a",
    )
    return value(
        val,
        evidence=[
            embedded("a. Endangered Wildlife Conservation"),
            embedded("37a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_20",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_organ_transplant(context):
    val = fact(
        context,
        "voluntary_contribution_organ_transplant",
        type="money",
        label="Organ Transplant Fund contribution",
        description="b. Organ Transplant 37b",
    )
    return value(
        val,
        evidence=[
            embedded("b. Organ Transplant"),
            embedded("37b"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_21",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_public_health_hiv_hepatitis(context):
    val = fact(
        context,
        "voluntary_contribution_public_health_hiv_hepatitis",
        type="money",
        label="Massachusetts Public Health HIV and Hepatitis Fund contribution",
        description="c. Massachusetts Public Health HIV and Hepatitis Fund 37c",
    )
    return value(
        val,
        evidence=[
            embedded("c. Massachusetts Public Health HIV and Hepatitis Fund"),
            embedded("37c"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_22",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_us_olympic(context):
    val = fact(
        context,
        "voluntary_contribution_us_olympic",
        type="money",
        label="Massachusetts U.S. Olympic Fund contribution",
        description="d. Massachusetts U.S. Olympic 37d",
    )
    return value(
        val,
        evidence=[
            embedded("d. Massachusetts U.S. Olympic"),
            embedded("37d"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_23",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_military_family_relief(context):
    val = fact(
        context,
        "voluntary_contribution_military_family_relief",
        type="money",
        label="Massachusetts Military Family Relief Fund contribution",
        description="e. Massachusetts Military Family Relief 37e",
    )
    return value(
        val,
        evidence=[
            embedded("e. Massachusetts Military Family Relief"),
            embedded("37e"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_24",
    type="money",
    mode="user_entry",
)
def voluntary_contribution_homeless_animal_prevention_care(context):
    val = fact(
        context,
        "voluntary_contribution_homeless_animal_prevention_care",
        type="money",
        label="Homeless Animal Prevention and Care Fund contribution",
        description="f. Homeless Animal Prevention And Care .37f",
    )
    return value(
        val,
        evidence=[
            embedded("f. Homeless Animal Prevention And Care"),
            embedded(".37f"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_25",
    type="money",
    mode="calculated",
    provides="total_voluntary_contributions",
)
def total_voluntary_contributions(context):
    line_37a = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_19",
        type="money",
    )
    line_37b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_20",
        type="money",
    )
    line_37c = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_21",
        type="money",
    )
    line_37d = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_22",
        type="money",
    )
    line_37e = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_23",
        type="money",
    )
    line_37f = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_24",
        type="money",
    )
    ev = embedded("Total. Add lines 37a through 37f")
    if (
        line_37a is None
        and line_37b is None
        and line_37c is None
        and line_37d is None
        and line_37e is None
        and line_37f is None
    ):
        return no_value(evidence=[ev])
    val_a = line_37a if line_37a is not None else dollars(0)
    val_b = line_37b if line_37b is not None else dollars(0)
    val_c = line_37c if line_37c is not None else dollars(0)
    val_d = line_37d if line_37d is not None else dollars(0)
    val_e = line_37e if line_37e is not None else dollars(0)
    val_f = line_37f if line_37f is not None else dollars(0)
    return value(val_a + val_b + val_c + val_d + val_e + val_f, evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_26",
    type="money",
    mode="calculated",
    provides="use_tax_due",
)
def use_tax_due(context):
    ev_form = embedded(
        "38 Use tax due on Internet, mail order and other out-of-state purchases (from worksheet) .38"
    )
    ev_part_year_only = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0105",
        "Line 38. Massachusetts Use Tax Due On\nInternet, Mail Order and Other Out-of-\nState Purchases Made in 2025 (part-year\nresidents only)",
    )
    ev_table = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0105",
        "Taxpayers may choose the safe-harbor option for\npurchases of individual items each having a total\nsales price of less than $1,000.",
    )
    ev_over_100k = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0105",
        "If the Massachusetts AGI per return* is more than\n$100,000, multiply by .000625.",
    )
    ev_footnote = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0105",
        "*From line 10 of Schedule NTS-L-NR/PY.",
    )
    ev_safe_direct = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0105",
        "If you did not purchase any items with a total sales\nprice of $1,000 or more, you may enter the “safe\nharbor” amount from the table above directly on\nForm 1-NR/PY, line 38.",
    )
    ev_combine = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0105",
        "If you did purchase items with a sales price\nover $1,000 and you are reporting a safe-harbor\namount, add the amount from the worksheet line\n4 to the safe-harbor amount.",
    )
    ev_rate = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0106",
        "2. Use tax Multiply line 1\nby .0625 (6 .25%)",
    )
    ev_ws_4 = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0106",
        "4. Total amount due Subtract line 3\nfrom line 2 Not less than 0\nEnter here and on\nForm 1-NR/PY, line 38",
    )

    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if residency == "nonresident" or residency == "nonresident_composite_return":
        return no_value(evidence=[ev_form, ev_part_year_only])

    use_safe_harbor = election(
        context,
        "return.use_tax.use_safe_harbor",
        label="Use safe-harbor method for use tax on purchases under $1,000?",
    )
    purchases = record(
        context,
        "return.use_tax.taxable_purchases",
        type="money",
        label="Total purchases subject to Massachusetts use tax",
    )
    credit_paid = record(
        context,
        "return.use_tax.credit_for_tax_paid_other_jurisdictions",
        type="money",
        label="Credit for sales or use tax paid to other states or jurisdictions",
    )

    ws_due = dollars(0)
    has_ws = False
    if purchases is not None and purchases > dollars(0):
        has_ws = True
        ws_tax = round_dollars(purchases * 0.0625)
        credit = credit_paid if credit_paid is not None else dollars(0)
        ws_due = max(dollars(0), ws_tax - credit)

    if use_safe_harbor:
        mass_agi = semantic_value(
            context,
            "schedule_nts_l_nrpy_massachusetts_adjusted_gross_income",
            type="money",
        )
        if mass_agi is None:
            mass_agi = dollars(0)

        if mass_agi > dollars(100000):
            safe_harbor_amount = mass_agi * 0.000625
        else:
            safe_harbor_amount = lookup(
                context,
                "ma.form1nrpy.use_tax_safe_harbor",
                keys=[mass_agi],
                type="money",
                column="use_tax_liability",
            )
            if safe_harbor_amount is None:
                safe_harbor_amount = dollars(0)

        if has_ws:
            total_due = safe_harbor_amount + ws_due
            return value(
                total_due,
                evidence=[
                    ev_form,
                    ev_table,
                    ev_over_100k,
                    ev_footnote,
                    ev_combine,
                    ev_rate,
                    ev_ws_4,
                ],
            )
        return value(
            safe_harbor_amount,
            evidence=[
                ev_form,
                ev_table,
                ev_over_100k,
                ev_footnote,
                ev_safe_direct,
            ],
        )

    if has_ws:
        return value(ws_due, evidence=[ev_form, ev_rate, ev_ws_4])

    if purchases is not None:
        return value(dollars(0), evidence=[ev_form, ev_ws_4])

    return no_value(evidence=[ev_form, ev_ws_4])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_27",
    type="money",
    mode="calculated",
    provides="health_care_penalty_taxpayer",
)
def line_39a_health_care_penalty_taxpayer(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    ev_form = embedded(
        "39 Health Care penalty for certain part-year residents. Not less than 0 (from worksheet). Enclose Schedule HC."
    )
    ev_you = embedded("a. You")
    ev_part_year = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0107",
        "Line 39. Health Care Penalty (part-year\nresidents only)",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        return no_value(evidence=[ev_form, ev_you, ev_part_year])

    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0107",
        "If you are subject to the Health Care Penalty for\n2025 and are not appealing the application of the\npenalty, enter the penalty amount from line 8 of the\nHealth Care Penalty Worksheet in line 39a for you\nand/or line 39b for your spouse.",
    )
    at_or_below_150_fpl = semantic_value(
        context, "income_at_or_below_150_pct_fpl_yes", type="boolean"
    )
    if at_or_below_150_fpl:
        return value(dollars(0), evidence=[ev_form, ev_you, ev_instr])

    employer_yes = semantic_value(
        context, "taxpayer_employer_offered_affordable_insurance_yes", type="boolean"
    )
    subsidized_yes = semantic_value(
        context, "taxpayer_eligible_subsidized_health_insurance_yes", type="boolean"
    )
    private_yes = semantic_value(
        context,
        "taxpayer_able_to_purchase_affordable_private_insurance_yes",
        type="boolean",
    )
    if not (employer_yes or subsidized_yes or private_yes):
        return no_value(evidence=[ev_form, ev_you, ev_instr])

    appealing = fact(
        context,
        "taxpayer_appeal_penalty",
        type="boolean",
        label="Taxpayer appealing the health care penalty",
        description="Whether you filled in the appeal oval on Schedule HC to appeal the health care penalty.",
    )
    if appealing:
        return value(dollars(0), evidence=[ev_form, ev_you, ev_instr])

    agi_is_loss = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_45",
        type="boolean",
    )
    agi_raw = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_46",
        type="money",
    )
    if agi_raw is None:
        return no_value(evidence=[ev_form, ev_you, ev_instr])
    ws_line_1 = -abs(agi_raw) if agi_is_loss else agi_raw

    fam_size = fact(
        context,
        "family_size",
        type="whole_number",
        label="Family size (Schedule HC, line 1c)",
        description="Family size as entered on Schedule HC, line 1c.",
    )
    if fam_size is None or fam_size < whole_number(1):
        return no_value(evidence=[ev_form, ev_you, ev_instr])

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
        return no_value(evidence=[ev_form, ev_you, ev_instr])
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
        return value(dollars(0), evidence=[ev_form, ev_you, ev_instr])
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
        return no_value(evidence=[ev_form, ev_you, ev_instr])

    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Taxpayer's date of birth",
    )
    dod = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_27",
        type="date",
    )
    rs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_54",
        type="date",
    )
    re_end = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_55",
        type="date",
    )
    ec = re_end if (re_end is not None and re_end < date("2025-12-31")) else None
    if dod is not None and date("2025-01-01") <= dod < date("2025-12-31"):
        ec = dod if (ec is None or dod < ec) else ec

    cov_1 = fact(context, "taxpayer_mcc_covered_january", type="boolean", label="Taxpayer covered in January")
    cov_2 = fact(context, "taxpayer_mcc_covered_february", type="boolean", label="Taxpayer covered in February")
    cov_3 = fact(context, "taxpayer_mcc_covered_march", type="boolean", label="Taxpayer covered in March")
    cov_4 = fact(context, "taxpayer_mcc_covered_april", type="boolean", label="Taxpayer covered in April")
    cov_5 = fact(context, "taxpayer_mcc_covered_may", type="boolean", label="Taxpayer covered in May")
    cov_6 = fact(context, "taxpayer_mcc_covered_june", type="boolean", label="Taxpayer covered in June")
    cov_7 = fact(context, "taxpayer_mcc_covered_july", type="boolean", label="Taxpayer covered in July")
    cov_8 = fact(context, "taxpayer_mcc_covered_august", type="boolean", label="Taxpayer covered in August")
    cov_9 = fact(context, "taxpayer_mcc_covered_september", type="boolean", label="Taxpayer covered in September")
    cov_10 = fact(context, "taxpayer_mcc_covered_october", type="boolean", label="Taxpayer covered in October")
    cov_11 = fact(context, "taxpayer_mcc_covered_november", type="boolean", label="Taxpayer covered in November")
    cov_12 = fact(context, "taxpayer_mcc_covered_december", type="boolean", label="Taxpayer covered in December")

    app_1 = (dob is None or dob <= date("2006-10-31")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-01-31"))
    app_2 = (dob is None or dob <= date("2006-11-30")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-02-28"))
    app_3 = (dob is None or dob <= date("2006-12-31")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-03-31"))
    app_4 = (dob is None or dob <= date("2007-01-31")) and (rs is None or rs < date("2025-02-01")) and (ec is None or ec >= date("2025-04-30"))
    app_5 = (dob is None or dob <= date("2007-02-28")) and (rs is None or rs < date("2025-03-01")) and (ec is None or ec >= date("2025-05-31"))
    app_6 = (dob is None or dob <= date("2007-03-31")) and (rs is None or rs < date("2025-04-01")) and (ec is None or ec >= date("2025-06-30"))
    app_7 = (dob is None or dob <= date("2007-04-30")) and (rs is None or rs < date("2025-05-01")) and (ec is None or ec >= date("2025-07-31"))
    app_8 = (dob is None or dob <= date("2007-05-31")) and (rs is None or rs < date("2025-06-01")) and (ec is None or ec >= date("2025-08-31"))
    app_9 = (dob is None or dob <= date("2007-06-30")) and (rs is None or rs < date("2025-07-01")) and (ec is None or ec >= date("2025-09-30"))
    app_10 = (dob is None or dob <= date("2007-07-31")) and (rs is None or rs < date("2025-08-01")) and (ec is None or ec >= date("2025-10-31"))
    app_11 = (dob is None or dob <= date("2007-08-31")) and (rs is None or rs < date("2025-09-01")) and (ec is None or ec >= date("2025-11-30"))
    app_12 = (dob is None or dob <= date("2007-09-30")) and (rs is None or rs < date("2025-10-01")) and (ec is None or ec >= date("2025-12-31"))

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
            applicable_uninsured_months = applicable_uninsured_months + whole_number(1)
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
        return value(dollars(0), evidence=[ev_form, ev_you, ev_instr])
    if applicable_uninsured_months == applicable_months:
        ws_line_7 = applicable_uninsured_months
    else:
        ws_line_7 = max(whole_number(0), gap_uninsured_months - whole_number(3) * gap_count)
    ws_line_8 = max(dollars(0), ws_line_3 * ws_line_7)
    return value(ws_line_8, evidence=[ev_form, ev_you, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_28",
    type="money",
    mode="calculated",
    provides="health_care_penalty_spouse",
)
def line_39b_health_care_penalty_spouse(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    is_mfj = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_49",
        type="choice",
    )
    ev_form = embedded(
        "39 Health Care penalty for certain part-year residents. Not less than 0 (from worksheet). Enclose Schedule HC."
    )
    ev_spouse = embedded("b. Spouse")
    ev_part_year = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0107",
        "Line 39. Health Care Penalty (part-year\nresidents only)",
    )
    ev_joint = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0107",
        "If married filing a joint return and both you and\nyour spouse are subject to the penalty, separate\nHealth Care Penalty Worksheets must be filled\nout to calculate the separate penalty amounts for\nyou and your spouse, using your married filing\njointly income.",
    )
    if (
        is_nonresident == "nonresident"
        or is_composite == "nonresident_composite_return"
        or is_mfj != "married_filing_jointly"
    ):
        return no_value(evidence=[ev_form, ev_spouse, ev_part_year, ev_joint])

    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0107",
        "If you are subject to the Health Care Penalty for\n2025 and are not appealing the application of the\npenalty, enter the penalty amount from line 8 of the\nHealth Care Penalty Worksheet in line 39a for you\nand/or line 39b for your spouse.",
    )
    at_or_below_150_fpl = semantic_value(
        context, "income_at_or_below_150_pct_fpl_yes", type="boolean"
    )
    if at_or_below_150_fpl:
        return value(dollars(0), evidence=[ev_form, ev_spouse, ev_instr, ev_joint])

    employer_yes = semantic_value(
        context, "spouse_employer_offered_affordable_insurance_yes", type="boolean"
    )
    subsidized_yes = semantic_value(
        context, "spouse_eligible_subsidized_health_insurance_yes", type="boolean"
    )
    private_yes = semantic_value(
        context,
        "spouse_able_to_purchase_affordable_private_insurance_yes",
        type="boolean",
    )
    if not (employer_yes or subsidized_yes or private_yes):
        return no_value(evidence=[ev_form, ev_spouse, ev_instr, ev_joint])

    appealing = fact(
        context,
        "spouse_appeal_penalty",
        type="boolean",
        label="Spouse appealing the health care penalty",
        description="Whether your spouse filled in the appeal oval on Schedule HC to appeal the health care penalty.",
    )
    if appealing:
        return value(dollars(0), evidence=[ev_form, ev_spouse, ev_instr, ev_joint])

    agi_is_loss = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_45",
        type="boolean",
    )
    agi_raw = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_46",
        type="money",
    )
    if agi_raw is None:
        return no_value(evidence=[ev_form, ev_spouse, ev_instr, ev_joint])
    ws_line_1 = -abs(agi_raw) if agi_is_loss else agi_raw

    fam_size = fact(
        context,
        "family_size",
        type="whole_number",
        label="Family size (Schedule HC, line 1c)",
        description="Family size as entered on Schedule HC, line 1c.",
    )
    if fam_size is None or fam_size < whole_number(1):
        return no_value(evidence=[ev_form, ev_spouse, ev_instr, ev_joint])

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
        return no_value(evidence=[ev_form, ev_spouse, ev_instr, ev_joint])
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
        return value(dollars(0), evidence=[ev_form, ev_spouse, ev_instr, ev_joint])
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
        return no_value(evidence=[ev_form, ev_spouse, ev_instr, ev_joint])

    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse's date of birth",
    )
    dod = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_29",
        type="date",
    )
    rs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_54",
        type="date",
    )
    re_end = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_55",
        type="date",
    )
    ec = re_end if (re_end is not None and re_end < date("2025-12-31")) else None
    if dod is not None and date("2025-01-01") <= dod < date("2025-12-31"):
        ec = dod if (ec is None or dod < ec) else ec

    cov_1 = fact(context, "spouse_mcc_covered_january", type="boolean", label="Spouse covered in January")
    cov_2 = fact(context, "spouse_mcc_covered_february", type="boolean", label="Spouse covered in February")
    cov_3 = fact(context, "spouse_mcc_covered_march", type="boolean", label="Spouse covered in March")
    cov_4 = fact(context, "spouse_mcc_covered_april", type="boolean", label="Spouse covered in April")
    cov_5 = fact(context, "spouse_mcc_covered_may", type="boolean", label="Spouse covered in May")
    cov_6 = fact(context, "spouse_mcc_covered_june", type="boolean", label="Spouse covered in June")
    cov_7 = fact(context, "spouse_mcc_covered_july", type="boolean", label="Spouse covered in July")
    cov_8 = fact(context, "spouse_mcc_covered_august", type="boolean", label="Spouse covered in August")
    cov_9 = fact(context, "spouse_mcc_covered_september", type="boolean", label="Spouse covered in September")
    cov_10 = fact(context, "spouse_mcc_covered_october", type="boolean", label="Spouse covered in October")
    cov_11 = fact(context, "spouse_mcc_covered_november", type="boolean", label="Spouse covered in November")
    cov_12 = fact(context, "spouse_mcc_covered_december", type="boolean", label="Spouse covered in December")

    app_1 = (dob is None or dob <= date("2006-10-31")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-01-31"))
    app_2 = (dob is None or dob <= date("2006-11-30")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-02-28"))
    app_3 = (dob is None or dob <= date("2006-12-31")) and (rs is None or rs <= date("2025-01-01")) and (ec is None or ec >= date("2025-03-31"))
    app_4 = (dob is None or dob <= date("2007-01-31")) and (rs is None or rs < date("2025-02-01")) and (ec is None or ec >= date("2025-04-30"))
    app_5 = (dob is None or dob <= date("2007-02-28")) and (rs is None or rs < date("2025-03-01")) and (ec is None or ec >= date("2025-05-31"))
    app_6 = (dob is None or dob <= date("2007-03-31")) and (rs is None or rs < date("2025-04-01")) and (ec is None or ec >= date("2025-06-30"))
    app_7 = (dob is None or dob <= date("2007-04-30")) and (rs is None or rs < date("2025-05-01")) and (ec is None or ec >= date("2025-07-31"))
    app_8 = (dob is None or dob <= date("2007-05-31")) and (rs is None or rs < date("2025-06-01")) and (ec is None or ec >= date("2025-08-31"))
    app_9 = (dob is None or dob <= date("2007-06-30")) and (rs is None or rs < date("2025-07-01")) and (ec is None or ec >= date("2025-09-30"))
    app_10 = (dob is None or dob <= date("2007-07-31")) and (rs is None or rs < date("2025-08-01")) and (ec is None or ec >= date("2025-10-31"))
    app_11 = (dob is None or dob <= date("2007-08-31")) and (rs is None or rs < date("2025-09-01")) and (ec is None or ec >= date("2025-11-30"))
    app_12 = (dob is None or dob <= date("2007-09-30")) and (rs is None or rs < date("2025-10-01")) and (ec is None or ec >= date("2025-12-31"))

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
            applicable_uninsured_months = applicable_uninsured_months + whole_number(1)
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
        return value(dollars(0), evidence=[ev_form, ev_spouse, ev_instr, ev_joint])
    if applicable_uninsured_months == applicable_months:
        ws_line_7 = applicable_uninsured_months
    else:
        ws_line_7 = max(whole_number(0), gap_uninsured_months - whole_number(3) * gap_count)
    ws_line_8 = max(dollars(0), ws_line_3 * ws_line_7)
    return value(ws_line_8, evidence=[ev_form, ev_spouse, ev_instr, ev_joint])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_29",
    type="money",
    mode="calculated",
    provides="total_health_care_penalty",
)
def line_39_total_health_care_penalty(context):
    line_39a = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_27",
        type="money",
    )
    line_39b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_28",
        type="money",
    )
    ev_form = embedded("Total . . . . . . . . . . . . . . . . . . . . . . . a + b = 39")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0107",
        "Enter the total of lines 39a and 39b in line 39, but\nnot less than 0.",
    )
    if line_39a is None and line_39b is None:
        return no_value(evidence=[ev_form, ev_instr])
    val_a = line_39a if line_39a is not None else dollars(0)
    val_b = line_39b if line_39b is not None else dollars(0)
    return value(max(val_a + val_b, dollars(0)), evidence=[ev_form, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_30",
    type="money",
    mode="user_entry",
)
def line_40_amended_return_overpayment_from_original_return(context):
    is_amended = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_16",
        type="boolean",
    )
    ev_form = embedded(
        "40 AMENDED RETURN ONLY. Overpayment from original return. Not less than 0. See instructions .40"
    )
    ev_title = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0108",
        "Line 40. Overpayment from Original\nReturn (amended return only)",
    )
    if not is_amended:
        return no_value(evidence=[ev_form, ev_title])

    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0108",
        "Include the amount listed on line 56 of your orig\u00ad\ninal return.",
    )
    val = fact(
        context,
        "amended_return_overpayment_from_original_return",
        type="money",
        label="Overpayment from original return",
        description="Amended return only: overpayment from line 56 of your original return. Not less than 0.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(max(val, dollars(0)), evidence=[ev_form, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_31",
    type="money",
    mode="calculated",
    provides="total_tax_after_credits_and_additions",
)
def line_41_total_tax_after_credits_and_additions(context):
    line_36 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_18",
        type="money",
        blank="zero",
    )
    line_37 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_25",
        type="money",
        blank="zero",
    )
    line_38 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_26",
        type="money",
        blank="zero",
    )
    line_39 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_29",
        type="money",
        blank="zero",
    )
    line_40 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_30",
        type="money",
        blank="zero",
    )
    ev_form = embedded(
        "41 INCOME TAX AFTER CREDITS, CONTRIBUTIONS, USE TAX and HC PENALTY. Add lines 36 through 40 .41"
    )
    return value(
        line_36 + line_37 + line_38 + line_39 + line_40,
        evidence=[ev_form],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_32",
    type="money",
    mode="user_entry",
)
def massachusetts_income_tax_withheld_w2(context):
    val = fact(
        context,
        "massachusetts_income_tax_withheld_w2",
        type="money",
        label="Massachusetts income tax withheld from Form(s) W-2",
        description="42 Massachusetts income tax withheld from: a. Form(s) W-2 .42a",
    )
    return value(
        val,
        evidence=[
            embedded("42 Massachusetts income tax withheld from:"),
            embedded("a. Form(s) W-2 .42a"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_33",
    type="money",
    mode="copied",
)
def massachusetts_income_tax_withheld_1099(context):
    val = semantic_value(context, "total_tax_withheld_1099", type="money")
    ev = embedded("b. Form(s) 1099. Enclose Schedule 62-WH. See instructions .42b")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_34",
    type="money",
    mode="copied",
)
def massachusetts_income_tax_withheld_other_forms(context):
    val = semantic_value(context, "total_tax_withheld_w2g_k1", type="money")
    ev = embedded("c. Other forms. Enclose Schedule 62-WH. See instructions .42c")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_4.field_35",
    type="money",
    mode="calculated",
    provides="total_massachusetts_income_tax_withheld",
)
def total_massachusetts_income_tax_withheld(context):
    line_42a = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_32",
        type="money",
        blank="zero",
    )
    line_42b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_33",
        type="money",
        blank="zero",
    )
    line_42c = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_34",
        type="money",
        blank="zero",
    )
    ev = embedded("Total. Add lines 42a through 42c .42")
    return value(line_42a + line_42b + line_42c, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_1",
    type="text",
    mode="copied",
)
def page_5_taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Taxpayer's first name")
    return value(val, evidence=[embedded("TAXPAYER’S FIRST NAME")])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_2",
    type="text",
    mode="copied",
)
def page_5_taxpayer_middle_initial(context):
    val = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="Taxpayer's middle initial",
    )
    return value(val, evidence=[embedded("M.I.")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_3",
    type="text",
    mode="copied",
)
def page_5_taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer's last name",
    )
    return value(val, evidence=[embedded("LAST NAME")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_4",
    type="text",
    mode="copied",
)
def page_5_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Taxpayer's Social Security number",
    )
    return value(val, evidence=[embedded("TAXPAYER’S SOCIAL SECURITY NUMBER")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_5",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_applied_to_estimated_tax(context):
    val = fact(
        context,
        "return.prior_year_overpayment_applied_to_estimated_tax",
        type="money",
        label="2024 overpayment applied to your 2025 estimated tax",
        description="43 2024 overpayment applied to your 2025 estimated tax (from 2024 Form 1, line 52 or Form 1-NR/PY, line 56.) Do not enter 2024 refund",
    )
    return value(
        val,
        evidence=[
            embedded("43 2024 overpayment applied to your 2025 estimated tax (from 2024 Form 1, line 52 or Form 1-NR/PY, line 56.)"),
            embedded("Do not enter 2024 refund"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_6",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments(context):
    val = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="2025 Massachusetts estimated tax payments",
        description="44 2025 Massachusetts estimated tax payments. Do not include line 43 amount",
    )
    return value(
        val,
        evidence=[
            embedded("44 2025 Massachusetts estimated tax payments. Do not include line 43 amount"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_7",
    type="money",
    mode="user_entry",
)
def payments_made_with_extension(context):
    val = fact(
        context,
        "return.payments_made_with_extension",
        type="money",
        label="Payments made with extension",
        description="45 Payments made with extension",
    )
    return value(
        val,
        evidence=[
            embedded("45 Payments made with extension"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_8",
    type="money",
    mode="user_entry",
)
def amended_return_payments_made_with_original_return(context):
    ev = embedded(
        "46 AMENDED RETURN ONLY. Payments made with original return. Not less than 0. See instructions."
    )
    is_amended = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_16",
        type="boolean",
    )
    if is_amended is not True:
        return no_value(evidence=[ev])
    val = fact(
        context,
        "amended_return_payments_made_with_original_return",
        type="money",
        label="Payments made with original return",
        description="46 AMENDED RETURN ONLY. Payments made with original return. Not less than 0. See instructions.",
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(max(val, dollars(0)), evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_9",
    type="whole_number",
    mode="user_entry",
)
def earned_income_credit_qualifying_children_count(context):
    ev1 = embedded("47 EARNED INCOME CREDIT.")
    ev2 = embedded("a. Number of qualifying children")
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    if is_nr == "nonresident" or is_comp == "nonresident_composite_return":
        return no_value(evidence=[ev1, ev2])
    is_mfs = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_50", type="choice")
    if is_mfs == "married_filing_separately":
        mfs_exc = field(context, "ma.source_documents.2025_form_1_nrpy.page_5.field_14", type="boolean")
        if mfs_exc is not True:
            return no_value(evidence=[ev1, ev2])
    val = fact(
        context,
        "return.earned_income_credit.qualifying_children_count",
        type="whole_number",
        label="Number of qualifying children for Earned Income Credit",
        description="47 EARNED INCOME CREDIT. a. Number of qualifying children",
    )
    return value(val, evidence=[ev1, ev2])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_10",
    type="money",
    mode="user_entry",
)
def federal_earned_income_credit(context):
    ev = embedded("b. Amount from U.S. return")
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    if is_nr == "nonresident" or is_comp == "nonresident_composite_return":
        return no_value(evidence=[ev])
    is_mfs = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_50", type="choice")
    if is_mfs == "married_filing_separately":
        mfs_exc = field(context, "ma.source_documents.2025_form_1_nrpy.page_5.field_14", type="boolean")
        if mfs_exc is not True:
            return no_value(evidence=[ev])
    val = fact(
        context,
        "federal_earned_income_credit",
        type="money",
        label="Earned Income Credit amount from U.S. return",
        description="b. Amount from U.S. return",
    )
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_11",
    type="rate",
    mode="calculated",
    provides="earned_income_credit_percentage",
)
def earned_income_credit_percentage(context):
    line_47b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_10",
        type="money",
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0116",
        "Multiply this amount by 0.40 (40%) and enter the\nresult in the line provided.",
    )
    ev_line = embedded("(See instructions) 47b × _____ = c")
    if line_47b is None or line_47b <= dollars(0):
        return no_value(evidence=[ev_line, instr])
    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if residency == "nonresident" or residency == "nonresident_composite_return":
        return no_value(evidence=[ev_line, instr])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        mfs_exception = field(
            context,
            "ma.source_documents.2025_form_1_nrpy.page_5.field_14",
            type="boolean",
        )
        if not mfs_exception:
            return no_value(evidence=[ev_line, instr])
    return value(0.40, evidence=[ev_line, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_12",
    type="money",
    mode="calculated",
    provides="earned_income_credit_before_apportionment",
)
def earned_income_credit_before_apportionment(context):
    line_47b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_10",
        type="money",
    )
    percentage = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_11",
        type="rate",
    )
    ev_line = embedded("(See instructions) 47b × _____ = c")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0116",
        "Multiply this amount by 0.40 (40%) and enter the\nresult in the line provided.",
    )
    if line_47b is None or percentage is None:
        return no_value(evidence=[ev_line, instr])
    return value(round_dollars(line_47b * percentage), evidence=[ev_line, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_13",
    type="money",
    mode="calculated",
    provides="earned_income_credit",
)
def earned_income_credit(context):
    line_47c = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_12",
        type="money",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_57",
        type="rate",
    )
    ev_line = embedded(
        "Part-year residents: Multiply line 47c by line 3. Nonresidents do not qualify."
    )
    ev_num = embedded("47")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0116",
        "Part-year residents, and\ntaxpayers filing as both a nonresident and part-\nyear resident, multiply this amount by line 3. Enter\nthe result in line 47.",
    )
    residency = choice(
        context,
        "residency_status",
        label="Residency status",
        options={
            "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
            "nonresident": "Nonresident",
            "nonresident_composite_return": "Nonresident composite return",
            "part_year_resident": "Part-year resident",
        },
    )
    if residency == "nonresident" or residency == "nonresident_composite_return":
        return no_value(evidence=[ev_line, ev_num, instr])
    if line_47c is None or line_3 is None:
        return no_value(evidence=[ev_line, ev_num, instr])
    return value(round_dollars(line_47c * line_3), evidence=[ev_line, ev_num, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_14",
    type="boolean",
    mode="user_entry",
)
def is_qualifying_for_earned_income_credit_mfs_exception(context):
    ev1 = embedded(
        "Note: You cannot claim the Earned Income Credit if your filing status is married filing separately unless you qualify for an exception (see instructions). Fill in oval if"
    )
    ev2 = embedded("you qualify for this exception")
    is_nr = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_39", type="choice")
    is_comp = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_42", type="choice")
    is_mfs = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_50", type="choice")
    if (
        is_nr == "nonresident"
        or is_comp == "nonresident_composite_return"
        or is_mfs != "married_filing_separately"
    ):
        return no_value(evidence=[ev1, ev2])
    val = fact(
        context,
        "is_qualifying_for_earned_income_credit_mfs_exception",
        type="boolean",
        label="Qualify for Earned Income Credit exception when married filing separately",
        description="Note: You cannot claim the Earned Income Credit if your filing status is married filing separately unless you qualify for an exception (see instructions). Fill in oval if you qualify for this exception",
    )
    return value(val, evidence=[ev1, ev2])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_15",
    type="money",
    mode="calculated",
    provides="senior_circuit_breaker_credit",
)
def line_48_senior_circuit_breaker_credit(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    ev_form = embedded(
        "48 Senior Circuit Breaker Credit (part-year residents only). Enclose Schedule CB"
    )
    ev_part_year = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0117",
        "Line 48. Senior Circuit Breaker Credit\n(part-year residents only)",
    )
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0117",
        "If you qualify for this credit and you are a home\u00ad\nowner, enter the amount from Schedule CB, Circuit\nBreaker Credit, line 17; if you are a renter, enter the\namount from line 21.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        return no_value(evidence=[ev_form, ev_part_year])

    homeowner_credit = semantic_value(
        context,
        "circuit_breaker_credit_homeowner",
        type="money",
    )
    renter_credit = semantic_value(
        context,
        "circuit_breaker_credit_renter",
        type="money",
    )
    if homeowner_credit is None and renter_credit is None:
        return no_value(evidence=[ev_form, ev_instr])

    val_homeowner = homeowner_credit if homeowner_credit is not None else dollars(0)
    val_renter = renter_credit if renter_credit is not None else dollars(0)
    return value(val_homeowner + val_renter, evidence=[ev_form, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_16",
    type="whole_number",
    mode="user_entry",
)
def line_50a_child_and_family_tax_credit_dependents_count(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_50",
        type="choice",
    )
    ev_heading = embedded(
        "50 Child and Family Tax Credit. Part-year residents only. (only if single, head of household or married filing joint return)."
    )
    ev_line = embedded("Enter number of dependents a.")
    ev_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Nonresidents. A taxpayer who is a nonresident for\nthe en tire taxable year is not eligible for this credit.",
    )
    ev_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "You cannot claim this credit if you file as married\nfiling separately.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        return no_value(evidence=[ev_heading, ev_line, ev_nr])
    if is_mfs == "married_filing_separately":
        return no_value(evidence=[ev_heading, ev_line, ev_mfs])

    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Part-year residents, enter the number of qualified\ndependents based on the above criteria in line 50a",
    )
    val = fact(
        context,
        "return.child_and_family_tax_credit.dependents_count",
        type="whole_number",
        label="Number of qualified dependents for Child and Family Tax Credit",
        description="50 Child and Family Tax Credit. Part-year residents only. Enter number of qualified dependents (single, head of household, or married filing jointly only).",
    )
    if val is None:
        return no_value(evidence=[ev_heading, ev_line, ev_instr])
    return value(val, evidence=[ev_heading, ev_line, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_17",
    type="money",
    mode="calculated",
    provides="child_and_family_tax_credit_per_dependent_amount",
)
def line_50b_child_and_family_tax_credit_per_dependent_amount(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_50",
        type="choice",
    )
    ev_line = embedded("\u00d7 ____ (See instructions) = b.")
    ev_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Nonresidents. A taxpayer who is a nonresident for\nthe en tire taxable year is not eligible for this credit.",
    )
    ev_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "You cannot claim this credit if you file as married\nfiling separately.",
    )
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Part-year residents, enter the number of qualified\ndependents based on the above criteria in line 50a\nand multiply that number by $440.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        return no_value(evidence=[ev_line, ev_nr])
    if is_mfs == "married_filing_separately":
        return no_value(evidence=[ev_line, ev_mfs])

    dependents = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_16",
        type="whole_number",
    )
    if dependents is None or dependents <= 0:
        return no_value(evidence=[ev_line, ev_instr])
    return value(dollars(440), evidence=[ev_line, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_18",
    type="money",
    mode="calculated",
    provides="child_and_family_tax_credit_before_apportionment",
)
def line_50b_child_and_family_tax_credit_before_apportionment(context):
    dependents = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_16",
        type="whole_number",
    )
    per_dependent = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_17",
        type="money",
    )
    ev_line = embedded("Enter number of dependents a. \u00d7 ____ (See instructions) = b.")
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Part-year residents, enter the number of qualified\ndependents based on the above criteria in line 50a\nand multiply that number by $440. Enter the result\nin line 50b.",
    )
    if dependents is None or per_dependent is None:
        return no_value(evidence=[ev_line, ev_instr])
    return value(dependents * per_dependent, evidence=[ev_line, ev_instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_19",
    type="money",
    mode="calculated",
    provides="child_and_family_tax_credit",
)
def line_50_child_and_family_tax_credit(context):
    is_nonresident = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_39",
        type="choice",
    )
    is_composite = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_42",
        type="choice",
    )
    is_mfs = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_50",
        type="choice",
    )
    ev_line = embedded("Multiply line 50b by line 3 = 50")
    ev_nr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Nonresidents. A taxpayer who is a nonresident for\nthe en tire taxable year is not eligible for this credit.",
    )
    ev_mfs = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "You cannot claim this credit if you file as married\nfiling separately.",
    )
    ev_instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0118",
        "Then multiply line 50b by line 3 and\nenter the result in line 50 of Form 1-NR/PY.",
    )
    if is_nonresident == "nonresident" or is_composite == "nonresident_composite_return":
        return no_value(evidence=[ev_line, ev_nr])
    if is_mfs == "married_filing_separately":
        return no_value(evidence=[ev_line, ev_mfs])

    line_50b = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_18",
        type="money",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_1.field_57",
        type="rate",
    )
    if line_50b is None or line_3 is None:
        return no_value(evidence=[ev_line, ev_instr])
    return value(round_dollars(line_50b * line_3), evidence=[ev_line, ev_instr])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_20",
    type="money",
    mode="copied",
)
def other_refundable_credits_line_51(context):
    val = semantic_value(
        context, "total_refundable_credits_allowable_this_year", type="money"
    )
    ev = embedded("51 Other refundable credits (from Schedule CMS) .51")
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0119",
        "Enter in line 51 the amount from Schedule CMS,\nCredit Manager Schedule.",
    )
    if val is None:
        return no_value(evidence=[ev, instr])
    return value(val, evidence=[ev, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_21",
    type="money",
    mode="calculated",
    provides="total_refundable_credits",
)
def total_refundable_credits_line_52(context):
    line_47 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_13",
        type="money",
        blank="zero",
    )
    line_48 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_15",
        type="money",
        blank="zero",
    )
    line_50 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_19",
        type="money",
        blank="zero",
    )
    line_51 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_20",
        type="money",
        blank="zero",
    )
    ev = embedded("52 TOTAL REFUNDABLE CREDITS. Add lines 47 through 51 .52")
    total = line_47 + line_48 + line_50 + line_51
    return value(total, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_22",
    type="money",
    mode="calculated",
    provides="excess_paid_family_leave_withholding",
)
def excess_paid_family_leave_withholding_line_53(context):
    source_form = embedded("53 Excess Paid Family Leave Withholding. See instructions .53")
    source_w2_elig = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0120",
        "W-2 filers: If you worked for two or more Mas\xad\nsachusetts businesses that each remitted PFML\ncontributions on your behalf during the 2025 tax\nyear, and the total amount of your combined Mas\xad\nsachusetts W-2 wage income exceeded $176,100,\nyou should complete the worksheet below to de\xad\ntermine if you have excess PFML withholding.",
    )
    source_elig_limit = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0120",
        "To be eligible for a credit the\ntotal PFML contribution amount remitted on your\nbehalf must exceed $810.06. If only one employer\nwithheld PFML contributions, and your PFML con\xad\ntributions exceeded the proper amount due, you\nmust seek reimbursement from your employer.\nYou are not eligible to claim a credit on line 53.",
    )
    source_1099_elig = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0120",
        "1099-MISC workers: If you worked for one or\nmore Massachusetts businesses that remitted\nPFML contributions on your behalf based on\nyour 1099-MISC gross earnings during the 2025\ntax year, you should complete the work sheet\nbelow to determine if you have any excess PFML\ncontributions.",
    )
    source_se_elig = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0120",
        "Self-employed individuals that opt in to PFML:\nIf you are a self-employed individual that has opted\nto participate in the PFML program, your required\nPFML contributions are based on your net earn\xad\nings from self-employment. You may complete the\nworksheet below to determine if you have any ex\xad\ncess PFML contributions.",
    )
    source_joint = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0120",
        "Joint returns: The maximum PFML contribution\namount applies on an individual basis. If filing a\njoint return, figure the amount of excess PFML\nwithholding separately for each spouse and enter\nthe combined total.",
    )
    source_ws = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0121",
        "If you are eligible to claim a credit for ex\xad\ncess PFML contributions, enter in line 53 the\namount of excess PFML contributions as de\xad\ntermined by completing the worksheet below\n\n1. Enter your income as shown on your\ncombined Form W-2s If greater\nthan $176,100, then enter\n$176,100 . . . . . . .\n\n2. W-2 PFML contribution\namount Multiply line 1 by\n0 .0046 . . . . . . . . .\n\n3. Enter the lesser of your 1099-MISC\nworker net income or ($176,100 -\nline 1) If you have a loss,\nenter 0 . . . . . . . . .\n\n4. 1099-MISC PFML contribution\namount Multiply line 3 by\n0 .0046 . . . . . . . . .\n\n5. Enter the lesser of your self-employed\nopt-in net income or ($176,100 - (line 1 + line\n3)) If you have a loss,\nenter 0 . . . . . . . . .\n\n6. Self-employed opt-in PFML\ncontribution amount\nMultiply line 5 by 0 .0088 .\n\n7. Total combined PFML\ncontribution amount\nAdd lines 2, 4 and 6 . . .\n\n8. Combine actual amounts of PFML\ncontributions shown as withheld on\nForms W-2, 1099-MISC and all amounts\nactually contributed by a self-employed indi\xad\nvidual that opted in (No single employer\ncan exceed the maximum\nPFML contribution\namount) . . . . . . . .\n\n9. Excess PFML Contributions withheld\nIf line 8 is equal to or less than line 7,\nenter zero in line 9 If line 8 is greater\nthan line 7, subtract line 7\nfrom line 8 and enter\ndifference in line 9 . . . .\n\nEnter total in line 9 on line 53 of Form 1-NR/PY\n\n*If filing a joint return add the amounts on\nline 9 from each spouse’s worksheet and\nenter the total, in whole dollars only, on line\n53 of Form 1-NR/PY",
    )
    tp_actual_pfml = fact(
        context,
        "taxpayer.pfml.actual_contributions",
        type="money",
        label="Taxpayer's actual 2025 PFML contributions withheld or paid",
        description="Combined actual amounts of Massachusetts Paid Family and Medical Leave (PFML) contributions shown as withheld on your Forms W-2 and 1099-MISC and all amounts you actually contributed as a self-employed individual who opted into PFML (no single employer can exceed the maximum PFML contribution amount).",
    )
    tp_eligible = False
    tp_excess = dollars(0)
    if tp_actual_pfml is not None and tp_actual_pfml > dollars(0):
        tp_has_1099_misc = fact(
            context,
            "taxpayer.pfml.has_1099_misc_withholding",
            type="boolean",
            label="Taxpayer had PFML contributions withheld as a 1099-MISC worker",
        )
        tp_is_se_opt_in = fact(
            context,
            "taxpayer.pfml.is_self_employed_opt_in",
            type="boolean",
            label="Taxpayer opted into PFML as a self-employed individual",
        )
        if tp_has_1099_misc or tp_is_se_opt_in:
            tp_eligible = True
        else:
            tp_two_or_more_employers = fact(
                context,
                "taxpayer.pfml.has_two_or_more_w2_employers",
                type="boolean",
                label="Taxpayer worked for two or more Massachusetts businesses that remitted PFML contributions",
            )
            if tp_two_or_more_employers and tp_actual_pfml > dollars(810.06):
                tp_w2_elig_check = fact(
                    context,
                    "taxpayer.pfml.w2_income",
                    type="money",
                    label="Taxpayer's combined Massachusetts W-2 wage income subject to PFML",
                )
                if tp_w2_elig_check is not None and tp_w2_elig_check > dollars(176100):
                    tp_eligible = True
        if tp_eligible:
            tp_w2_income = fact(
                context,
                "taxpayer.pfml.w2_income",
                type="money",
                label="Taxpayer's combined Massachusetts W-2 wage income subject to PFML",
            )
            tp_w2_amt = tp_w2_income if tp_w2_income is not None else dollars(0)
            tp_line_1 = max(min(tp_w2_amt, dollars(176100)), dollars(0))
            tp_line_2 = tp_line_1 * 0.0046
            if tp_has_1099_misc:
                tp_1099_misc_income = fact(
                    context,
                    "taxpayer.pfml.net_1099_misc_income",
                    type="money",
                    label="Taxpayer's 1099-MISC worker net income",
                )
                tp_1099_amt = tp_1099_misc_income if tp_1099_misc_income is not None else dollars(0)
            else:
                tp_1099_amt = dollars(0)
            tp_line_3 = max(min(tp_1099_amt, dollars(176100) - tp_line_1), dollars(0))
            tp_line_4 = tp_line_3 * 0.0046
            if tp_is_se_opt_in:
                tp_se_net_income = fact(
                    context,
                    "taxpayer.pfml.self_employed_opt_in_net_income",
                    type="money",
                    label="Taxpayer's self-employed PFML opt-in net income",
                )
                tp_se_amt = tp_se_net_income if tp_se_net_income is not None else dollars(0)
            else:
                tp_se_amt = dollars(0)
            tp_line_5 = max(min(tp_se_amt, dollars(176100) - (tp_line_1 + tp_line_3)), dollars(0))
            tp_line_6 = tp_line_5 * 0.0088
            tp_line_7 = tp_line_2 + tp_line_4 + tp_line_6
            tp_excess = max(tp_actual_pfml - tp_line_7, dollars(0))
    is_mfj = field(context, "ma.source_documents.2025_form_1_nrpy.page_1.field_49", type="choice")
    sp_eligible = False
    sp_excess = dollars(0)
    if is_mfj == "married_filing_jointly":
        sp_actual_pfml = fact(
            context,
            "spouse.pfml.actual_contributions",
            type="money",
            label="Spouse's actual 2025 PFML contributions withheld or paid",
        )
        if sp_actual_pfml is not None and sp_actual_pfml > dollars(0):
            sp_has_1099_misc = fact(
                context,
                "spouse.pfml.has_1099_misc_withholding",
                type="boolean",
                label="Spouse had PFML contributions withheld as a 1099-MISC worker",
            )
            sp_is_se_opt_in = fact(
                context,
                "spouse.pfml.is_self_employed_opt_in",
                type="boolean",
                label="Spouse opted into PFML as a self-employed individual",
            )
            if sp_has_1099_misc or sp_is_se_opt_in:
                sp_eligible = True
            else:
                sp_two_or_more_employers = fact(
                    context,
                    "spouse.pfml.has_two_or_more_w2_employers",
                    type="boolean",
                    label="Spouse worked for two or more Massachusetts businesses that remitted PFML contributions",
                )
                if sp_two_or_more_employers and sp_actual_pfml > dollars(810.06):
                    sp_w2_elig_check = fact(
                        context,
                        "spouse.pfml.w2_income",
                        type="money",
                        label="Spouse's combined Massachusetts W-2 wage income subject to PFML",
                    )
                    if sp_w2_elig_check is not None and sp_w2_elig_check > dollars(176100):
                        sp_eligible = True
            if sp_eligible:
                sp_w2_income = fact(
                    context,
                    "spouse.pfml.w2_income",
                    type="money",
                    label="Spouse's combined Massachusetts W-2 wage income subject to PFML",
                )
                sp_w2_amt = sp_w2_income if sp_w2_income is not None else dollars(0)
                sp_line_1 = max(min(sp_w2_amt, dollars(176100)), dollars(0))
                sp_line_2 = sp_line_1 * 0.0046
                if sp_has_1099_misc:
                    sp_1099_misc_income = fact(
                        context,
                        "spouse.pfml.net_1099_misc_income",
                        type="money",
                        label="Spouse's 1099-MISC worker net income",
                    )
                    sp_1099_amt = sp_1099_misc_income if sp_1099_misc_income is not None else dollars(0)
                else:
                    sp_1099_amt = dollars(0)
                sp_line_3 = max(min(sp_1099_amt, dollars(176100) - sp_line_1), dollars(0))
                sp_line_4 = sp_line_3 * 0.0046
                if sp_is_se_opt_in:
                    sp_se_net_income = fact(
                        context,
                        "spouse.pfml.self_employed_opt_in_net_income",
                        type="money",
                        label="Spouse's self-employed PFML opt-in net income",
                    )
                    sp_se_amt = sp_se_net_income if sp_se_net_income is not None else dollars(0)
                else:
                    sp_se_amt = dollars(0)
                sp_line_5 = max(min(sp_se_amt, dollars(176100) - (sp_line_1 + sp_line_3)), dollars(0))
                sp_line_6 = sp_line_5 * 0.0088
                sp_line_7 = sp_line_2 + sp_line_4 + sp_line_6
                sp_excess = max(sp_actual_pfml - sp_line_7, dollars(0))
    if not tp_eligible and not sp_eligible:
        return no_value(
            evidence=[source_form, source_w2_elig, source_elig_limit, source_1099_elig, source_se_elig, source_joint, source_ws]
        )
    return value(
        round_dollars(tp_excess + sp_excess),
        evidence=[source_form, source_w2_elig, source_elig_limit, source_1099_elig, source_se_elig, source_joint, source_ws],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_23",
    type="money",
    mode="copied",
)
def nonresident_withholding_on_sales_of_mass_real_estate_line_54(context):
    val = semantic_value(context, "total_tax_withheld_nrw", type="money")
    ev = embedded(
        "54 Nonresident withholding on sales of Massachusetts real estate (from Schedule 62-WH) .54"
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0122",
        "Include on line 54 any Massachusetts income tax\nwithheld from line 5 of Schedule 62-WH, Part 3:\nWithholding from Form(s) NRW (Real Estate With\u00ad\nholding).",
    )
    if val is None:
        return no_value(evidence=[ev, instr])
    return value(val, evidence=[ev, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_24",
    type="money",
    mode="calculated",
    provides="total_payments_and_refundable_credits",
)
def total_payments_and_refundable_credits_line_55(context):
    line_42 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_35",
        type="money",
        blank="zero",
    )
    line_43 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_5",
        type="money",
        blank="zero",
    )
    line_44 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_6",
        type="money",
        blank="zero",
    )
    line_45 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_7",
        type="money",
        blank="zero",
    )
    line_46 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_8",
        type="money",
        blank="zero",
    )
    line_52 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_21",
        type="money",
        blank="zero",
    )
    line_53 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_22",
        type="money",
        blank="zero",
    )
    line_54 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_23",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "55 TOTAL. Add lines 42 through 46 and lines 52 through 54 .55"
    )
    total = (
        line_42
        + line_43
        + line_44
        + line_45
        + line_46
        + line_52
        + line_53
        + line_54
    )
    return value(total, evidence=[ev])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_25",
    type="money",
    mode="calculated",
    provides="overpayment_amount",
)
def overpayment_amount_line_56(context):
    line_41 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_31",
        type="money",
        blank="zero",
    )
    line_55 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_24",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "56 OVERPAYMENT. If line 41 is smaller than line 55, subtract line 41 from line 55. If line 41 is larger than line 55,"
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0123",
        "If line 41 is smaller than line 55, subtract line 41\nfrom line 55 and enter the amount in line 56.",
    )
    if line_41 < line_55:
        return value(line_55 - line_41, evidence=[ev, instr])
    return no_value(evidence=[ev, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_26",
    type="money",
    mode="user_entry",
)
def overpayment_applied_to_estimated_tax_line_57(context):
    val = fact(
        context,
        "overpayment_applied_to_estimated_tax",
        type="money",
        label="Amount of overpayment you want applied to your 2026 estimated tax",
        description="57 Amount of overpayment you want APPLIED to your 2026 ESTIMATED TAX .57",
    )
    return value(
        val,
        evidence=[
            embedded(
                "57 Amount of overpayment you want APPLIED to your 2026 ESTIMATED TAX"
            ),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_27",
    type="money",
    mode="calculated",
    provides="refund_amount",
)
def refund_amount_line_58(context):
    line_41 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_31",
        type="money",
    )
    line_55 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_24",
        type="money",
    )
    line_56 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_25",
        type="money",
    )
    line_57 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_26",
        type="money",
        blank="zero",
    )
    ev = embedded("58 THIS IS YOUR REFUND. Subtract line 57 from line 56.")
    instr_refund = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0123",
        "Subtract line 57 from line 56. Enter the result in\nline 58. This is the amount of your refund.",
    )
    instr_equal = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0123",
        "If line 41 and\nline 55 are equal, enter 0 in line 58.",
    )

    if line_56 is not None:
        result = line_56 - line_57
        if result < dollars(0):
            return value(dollars(0), evidence=[ev, instr_refund])
        return value(result, evidence=[ev, instr_refund])

    if line_41 is not None and line_55 is not None and line_41 == line_55:
        return value(dollars(0), evidence=[ev, instr_equal])

    return no_value(evidence=[ev, instr_refund])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_28",
    type="choice",
    mode="choice",
)
def refund_direct_deposit_account_type_checking(context):
    refund_amt = field(context, "ma.source_documents.2025_form_1_nrpy.page_5.field_27", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(
        context,
        "refund_direct_deposit_account_type",
        label="Direct deposit account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "checking":
        return value("checking", evidence=[embedded("Checking")])
    return no_value(evidence=[embedded("Checking")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_29",
    type="choice",
    mode="choice",
)
def refund_direct_deposit_account_type_savings(context):
    refund_amt = field(context, "ma.source_documents.2025_form_1_nrpy.page_5.field_27", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    selected = choice(
        context,
        "refund_direct_deposit_account_type",
        label="Direct deposit account type",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if selected == "savings":
        return value("savings", evidence=[embedded("Savings")])
    return no_value(evidence=[embedded("Savings")])

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_30",
    type="text",
    mode="user_entry",
)
def refund_direct_deposit_routing_number(context):
    val = fact(
        context,
        "refund_direct_deposit_routing_number",
        type="text",
        label="Direct deposit routing number",
        description="Routing number (first two digits must be 01 to 12 or 21 to 32)",
    )
    return value(
        val,
        evidence=[
            embedded("Routing number (first two digits must be 01 to 12 or 21 to 32)"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_31",
    type="text",
    mode="user_entry",
)
def refund_direct_deposit_account_number(context):
    val = fact(
        context,
        "refund_direct_deposit_account_number",
        type="text",
        label="Direct deposit account number",
        description="Account number",
    )
    return value(
        val,
        evidence=[
            embedded("Account number"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_32",
    type="money",
    mode="calculated",
    provides="tax_due",
)
def tax_due_line_59(context):
    line_41 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_4.field_31",
        type="money",
        blank="zero",
    )
    line_55 = field(
        context,
        "ma.source_documents.2025_form_1_nrpy.page_5.field_24",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "59 TAX DUE. Subtract line 55 from line 41. Pay in full online at mass.gov/masstaxconnect"
    )
    instr = instruction(
        "ma.source_documents.2025_form_1_nrpy_instructions.section_0124",
        "If line 41 is larger than line 55, subtract line 55\nfrom line 41, and enter the result in line 59. This is\nthe amount of tax you owe with your return.",
    )
    if line_41 > line_55:
        return value(line_41 - line_55, evidence=[ev, instr])
    return no_value(evidence=[ev, instr])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_33",
    type="boolean",
    mode="user_entry",
)
def is_underpayment_penalty_exception(context):
    val = fact(
        context,
        "is_underpayment_penalty_exception",
        type="boolean",
        label="M-2210 exception",
        description="These amounts will affect your refund or tax due: Exception. Enclose Form M-2210.",
    )
    return value(
        val,
        evidence=[
            embedded("Exception. Enclose Form M-2210."),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_34",
    type="money",
    mode="user_entry",
)
def interest_amount(context):
    val = fact(
        context,
        "interest_amount",
        type="money",
        label="Interest amount",
        description="Interest",
    )
    return value(
        val,
        evidence=[
            embedded("Interest"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_35",
    type="money",
    mode="user_entry",
)
def penalty_amount(context):
    val = fact(
        context,
        "penalty_amount",
        type="money",
        label="Penalty amount",
        description="Penalty",
    )
    return value(
        val,
        evidence=[
            embedded("Penalty"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_36",
    type="money",
    mode="copied",
)
def underpayment_penalty_m2210_amount(context):
    val = semantic_value(context, "underpayment_penalty_total", type="money")
    ev = embedded("M-2210 amount")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_37",
    type="text",
    mode="user_entry",
)
def paid_preparer_name(context):
    val = fact(
        context,
        "paid_preparer_name",
        type="text",
        label="Paid preparer's name",
        description="PRINT PAID PREPARER’S NAME",
    )
    return value(
        val,
        evidence=[
            embedded("PRINT PAID PREPARER’S NAME"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_38",
    type="text",
    mode="user_entry",
)
def paid_preparer_ssn_or_ptin(context):
    val = fact(
        context,
        "paid_preparer_ssn_or_ptin",
        type="text",
        label="Paid preparer's SSN or PTIN",
        description="PAID PREPARER’S SSN or PTIN",
    )
    return value(
        val,
        evidence=[
            embedded("PAID PREPARER’S SSN or PTIN"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_39",
    type="text",
    mode="user_entry",
)
def paid_preparer_phone_number(context):
    val = fact(
        context,
        "paid_preparer_phone_number",
        type="text",
        label="Paid preparer's phone number",
        description="PAID PREPARER’S PHONE",
    )
    return value(
        val,
        evidence=[
            embedded("PAID PREPARER’S PHONE"),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_40",
    type="date",
    mode="user_entry",
)
def paid_preparer_signature_date(context):
    val = fact(
        context,
        "paid_preparer_signature_date",
        type="date",
        label="Paid preparer signature date",
        description="DATE",
    )
    return value(val, evidence=[embedded("DATE")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_41",
    type="text",
    mode="user_entry",
)
def paid_preparer_ein(context):
    val = fact(
        context,
        "paid_preparer_ein",
        type="text",
        label="Paid preparer's EIN",
        description="PAID PREPARER’S EIN",
    )
    return value(val, evidence=[embedded("PAID PREPARER’S EIN")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_42",
    type="boolean",
    mode="user_entry",
)
def is_paid_preparer_self_employed(context):
    val = fact(
        context,
        "is_paid_preparer_self_employed",
        type="boolean",
        label="Paid preparer self-employed",
        description="Fill in if self-employed",
    )
    return value(val, evidence=[embedded("Fill in if self-employed")])


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_43",
    type="boolean",
    mode="user_entry",
)
def is_dor_discussion_with_preparer_allowed(context):
    val = fact(
        context,
        "is_dor_discussion_with_preparer_allowed",
        type="boolean",
        label="DOR may discuss this return with the preparer",
        description="DOR may discuss this return with the preparer",
    )
    return value(
        val,
        evidence=[
            embedded("DOR may discuss this return with the preparer"),
        ],
    )


@field_rule(
    target="ma.source_documents.2025_form_1_nrpy.page_5.field_44",
    type="boolean",
    mode="user_entry",
)
def is_preparer_electronic_filing_opt_out(context):
    val = fact(
        context,
        "is_preparer_electronic_filing_opt_out",
        type="boolean",
        label="Opt out of preparer electronic filing",
        description="I do not want my preparer to file my return electronically",
    )
    return value(
        val,
        evidence=[
            embedded("I do not want my preparer to file my return electronically"),
        ],
    )
