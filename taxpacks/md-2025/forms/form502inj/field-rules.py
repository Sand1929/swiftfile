@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_1", type="text", mode="user_entry")
def form_502inj_taxpayer_first_name(context):
    val = fact(context, "taxpayer_first_name", type="text", label="First Name")
    return value(val, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_2", type="text", mode="user_entry")
def form_502inj_taxpayer_middle_initial(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    return value(val, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_3", type="text", mode="user_entry")
def form_502inj_taxpayer_last_name(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Last Name")
    return value(val, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_4", type="text", mode="user_entry")
def form_502inj_taxpayer_ssn(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Social Security Number")
    return value(val, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_5", type="choice", mode="choice")
def form_502inj_primary_injured_spouse(context):
    selected = choice(
        context,
        "injured_spouse_designation",
        label="Check here if injured spouse",
        options={
            "primary": "Primary taxpayer",
            "spouse": "Spouse",
        },
    )
    ev = embedded("Check here if\ninjured spouse")
    if selected == "primary":
        return value("primary", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_6", type="text", mode="user_entry")
def form_502inj_spouse_first_name(context):
    val = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    return value(val, evidence=[embedded("Spouse’s First Name")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_7", type="text", mode="user_entry")
def form_502inj_spouse_middle_initial(context):
    val = fact(context, "spouse_middle_initial", type="text", label="MI")
    return value(val, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_8", type="text", mode="user_entry")
def form_502inj_spouse_last_name(context):
    val = fact(context, "spouse_last_name", type="text", label="Last Name")
    return value(val, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_9", type="text", mode="user_entry")
def form_502inj_spouse_ssn(context):
    val = fact(context, "spouse_ssn", type="text", label="Social Security Number")
    return value(val, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_10", type="choice", mode="choice")
def form_502inj_spouse_injured_spouse(context):
    selected = choice(
        context,
        "injured_spouse_designation",
        label="Check here if injured spouse",
        options={
            "primary": "Primary taxpayer",
            "spouse": "Spouse",
        },
    )
    ev = embedded("Check here if\ninjured spouse")
    if selected == "spouse":
        return value("spouse", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_11", type="text", mode="user_entry")
def form_502inj_street_address(context):
    val = fact(context, "street_address", type="text", label="Street Address")
    return value(val, evidence=[embedded("Street Address")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_12", type="text", mode="user_entry")
def form_502inj_city_or_town(context):
    val = fact(context, "city_or_town", type="text", label="City or Town")
    return value(val, evidence=[embedded("City or Town")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_13", type="text", mode="user_entry")
def form_502inj_state(context):
    val = fact(context, "state", type="text", label="State")
    return value(val, evidence=[embedded("State")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_14", type="text", mode="user_entry")
def form_502inj_zip_code(context):
    val = fact(context, "zip_code", type="text", label="ZIP+4")
    return value(val, evidence=[embedded("ZIP+4")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_15", type="text", mode="user_entry")
def form_502inj_foreign_country_name(context):
    val = fact(context, "mailing_address_foreign_country", type="text", label="Foreign Country Name")
    return value(val, evidence=[embedded("Foreign Country Name")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_16", type="text", mode="user_entry")
def form_502inj_foreign_province(context):
    val = fact(context, "mailing_address_foreign_province", type="text", label="Foreign Province/State/County")
    return value(val, evidence=[embedded("Foreign Province/State/County")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_17", type="text", mode="user_entry")
def form_502inj_foreign_postal_code(context):
    val = fact(context, "mailing_address_foreign_postal_code", type="text", label="Foreign Postal Code")
    return value(val, evidence=[embedded("Foreign Postal Code")])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_18", type="choice", mode="choice")
def form_502inj_address_on_joint_return_different_yes(context):
    selected = choice(
        context,
        "address_on_joint_return_different",
        label="Is the address on your joint return different from the address shown above?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_question = embedded("• Is the address on your joint return different from the address shown above?. . . . . . . . . . . . . . . . . . .")
    ev_option = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[ev_question, ev_option])
    return no_value(evidence=[ev_question, ev_option])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_19", type="choice", mode="choice")
def form_502inj_address_on_joint_return_different_no(context):
    selected = choice(
        context,
        "address_on_joint_return_different",
        label="Is the address on your joint return different from the address shown above?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_question = embedded("• Is the address on your joint return different from the address shown above?. . . . . . . . . . . . . . . . . . .")
    ev_option = embedded("No")
    if selected == "no":
        return value("no", evidence=[ev_question, ev_option])
    return no_value(evidence=[ev_question, ev_option])

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_20", type="boolean", mode="user_entry")
def form_502inj_divorced_or_separated_refund_in_name_only(context):
    val = fact(
        context,
        "divorced_or_separated_refund_in_name_only",
        type="boolean",
        label="Divorced or separated and refund issued in your name only",
    )
    return value(
        val,
        evidence=[
            embedded("• Check this box only if you are divorced or separated from the spouse with whom"),
            embedded("you filed the joint return and you want your refund issued in your name only . . . . . . . . . . . . . . . . . . . ."),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_21", type="money", mode="user_entry")
def form_502inj_federal_wages_joint(context):
    val = fact(
        context,
        "federal_wages_joint",
        type="money",
        label="Federal Form 1040 wages - Joint",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("1. Wage . . . . . . . . . . . . . . . . . . . . ."),
            embedded("JOINT"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_22", type="money", mode="user_entry")
def form_502inj_federal_wages_injured_spouse(context):
    val = fact(
        context,
        "federal_wages_injured_spouse",
        type="money",
        label="Federal Form 1040 wages - Injured spouse",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("1. Wage . . . . . . . . . . . . . . . . . . . . ."),
            embedded("INJURED SPOUSE"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_23", type="money", mode="user_entry")
def form_502inj_federal_wages_other_spouse(context):
    val = fact(
        context,
        "federal_wages_other_spouse",
        type="money",
        label="Federal Form 1040 wages - Other spouse",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("1. Wage . . . . . . . . . . . . . . . . . . . . ."),
            embedded("OTHER SPOUSE"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_24", type="money", mode="user_entry")
def form_502inj_federal_other_income_joint(context):
    val = fact(
        context,
        "federal_other_income_joint",
        type="money",
        label="Federal Form 1040 other income - Joint",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("2. Other income. . . . . . . . . . . . . . . . . ."),
            embedded("JOINT"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_25", type="money", mode="user_entry")
def form_502inj_federal_other_income_injured_spouse(context):
    val = fact(
        context,
        "federal_other_income_injured_spouse",
        type="money",
        label="Federal Form 1040 other income - Injured spouse",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("2. Other income. . . . . . . . . . . . . . . . . ."),
            embedded("INJURED SPOUSE"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_26", type="money", mode="user_entry")
def form_502inj_federal_other_income_other_spouse(context):
    val = fact(
        context,
        "federal_other_income_other_spouse",
        type="money",
        label="Federal Form 1040 other income - Other spouse",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("2. Other income. . . . . . . . . . . . . . . . . ."),
            embedded("OTHER SPOUSE"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_27", type="money", mode="user_entry")
def form_502inj_federal_adjustments_to_income_joint(context):
    val = fact(
        context,
        "federal_adjustments_to_income_joint",
        type="money",
        label="Federal Form 1040 adjustments to income - Joint",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("3. Adjustments to income. . . . . . . . . . . . . ."),
            embedded("JOINT"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_28", type="money", mode="user_entry")
def form_502inj_federal_adjustments_to_income_injured_spouse(context):
    val = fact(
        context,
        "federal_adjustments_to_income_injured_spouse",
        type="money",
        label="Federal Form 1040 adjustments to income - Injured spouse",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("3. Adjustments to income. . . . . . . . . . . . . ."),
            embedded("INJURED SPOUSE"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_29", type="money", mode="user_entry")
def form_502inj_federal_adjustments_to_income_other_spouse(context):
    val = fact(
        context,
        "federal_adjustments_to_income_other_spouse",
        type="money",
        label="Federal Form 1040 adjustments to income - Other spouse",
    )
    return value(
        val,
        evidence=[
            embedded("A. Income items from Federal Form 1040"),
            embedded("3. Adjustments to income. . . . . . . . . . . . . ."),
            embedded("OTHER SPOUSE"),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_30",
    type="money",
    mode="calculated",
    provides="maryland_additions_joint",
)
def form_502inj_maryland_additions_joint(context):
    form_502_additions = semantic_value(context, "total_additions", type="money")
    form_505_additions = semantic_value(context, "nonresident_total_additions", type="money")
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("1. Additions- Form 502, Line 6 • Form 505, Line 20")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    if form_502_additions is not None and form_502_additions != dollars(0):
        return value(
            form_502_additions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_505_additions is not None:
        return value(
            form_505_additions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_502_additions is not None:
        return value(
            form_502_additions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    return no_value(evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b])


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_31",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_additions_injured_spouse(context):
    val = fact(
        context,
        "maryland_additions_injured_spouse",
        type="money",
        label="Maryland additions - Injured spouse",
        description="Individual Maryland addition modifications attributable to the injured spouse, plus half of joint additions.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("1. Additions- Form 502, Line 6 • Form 505, Line 20"),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "1.\nAdditions. Allocate individual Maryland addition\nmodifications to the spouse to whom the additions are\nattributable. Joint additions should be divided equally\nbetween spouses.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_32",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_additions_other_spouse(context):
    val = fact(
        context,
        "maryland_additions_other_spouse",
        type="money",
        label="Maryland additions - Other spouse",
        description="Individual Maryland addition modifications attributable to the other spouse, plus half of joint additions.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("1. Additions- Form 502, Line 6 • Form 505, Line 20"),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "1.\nAdditions. Allocate individual Maryland addition\nmodifications to the spouse to whom the additions are\nattributable. Joint additions should be divided equally\nbetween spouses.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_33",
    type="money",
    mode="calculated",
    provides="maryland_subtractions_joint",
)
def form_502inj_maryland_subtractions_joint(context):
    form_502_subtractions = semantic_value(context, "total_subtractions", type="money")
    form_505nr_subtractions = semantic_value(
        context, "non_maryland_income_and_subtractions_total", type="money"
    )
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("2. Subtractions- Form 502, Line 15 • Form 505NR, Line 7.")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    if form_502_subtractions is not None and form_502_subtractions != dollars(0):
        return value(
            form_502_subtractions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_505nr_subtractions is not None:
        return value(
            form_505nr_subtractions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_502_subtractions is not None:
        return value(
            form_502_subtractions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    return no_value(evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b])


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_34",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_subtractions_injured_spouse(context):
    val = fact(
        context,
        "maryland_subtractions_injured_spouse",
        type="money",
        label="Maryland subtractions - Injured spouse",
        description="Individual Maryland subtractions attributable to the injured spouse, plus half of joint subtractions.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("2. Subtractions- Form 502, Line 15 • Form 505NR, Line 7."),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "2.\nSubtractions. Allocate individual Maryland subtrac\u00ad\ntions to the spouse to whom the subtractions are at\u00ad\ntributable. The subtraction for child and dependent\ncare expenses must be claimed by the spouse who\nis claiming the exemption for the child or dependent.\nJoint subtractions (such as income tax refunds, etc.)\nshould be divided equally between spouses.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_35",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_subtractions_other_spouse(context):
    val = fact(
        context,
        "maryland_subtractions_other_spouse",
        type="money",
        label="Maryland subtractions - Other spouse",
        description="Individual Maryland subtractions attributable to the other spouse, plus half of joint subtractions.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("2. Subtractions- Form 502, Line 15 • Form 505NR, Line 7."),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "2.\nSubtractions. Allocate individual Maryland subtrac\u00ad\ntions to the spouse to whom the subtractions are at\u00ad\ntributable. The subtraction for child and dependent\ncare expenses must be claimed by the spouse who\nis claiming the exemption for the child or dependent.\nJoint subtractions (such as income tax refunds, etc.)\nshould be divided equally between spouses.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_36",
    type="money",
    mode="calculated",
    provides="maryland_deductions_joint",
)
def form_502inj_maryland_deductions_joint(context):
    form_502_deduction = semantic_value(context, "deduction_amount", type="money")
    form_505nr_std_deduction = semantic_value(
        context, "apportioned_standard_deduction_amount", type="money"
    )
    form_505nr_item_deduction = semantic_value(
        context, "itemized_deductions_amount", type="money"
    )
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("3. Deductions- Form 502, Line 17 • Form 505NR Lines 10A,10B.")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    ev_inst_ded = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "3.\nDeductions. Enter the deduction amount (item\u00ad\nized or standard) in the first column. The Revenue\nAdministration Division will allocate the deductions\nbetween spouses.",
    )
    if form_502_deduction is not None and form_502_deduction != dollars(0):
        return value(
            form_502_deduction,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded],
        )
    if form_505nr_std_deduction is not None and form_505nr_std_deduction != dollars(0):
        return value(
            form_505nr_std_deduction,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded],
        )
    if form_505nr_item_deduction is not None and form_505nr_item_deduction != dollars(0):
        return value(
            form_505nr_item_deduction,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded],
        )
    if form_505nr_std_deduction is not None:
        return value(
            form_505nr_std_deduction,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded],
        )
    if form_505nr_item_deduction is not None:
        return value(
            form_505nr_item_deduction,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded],
        )
    if form_502_deduction is not None:
        return value(
            form_502_deduction,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded],
        )
    return no_value(
        evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_ded]
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_37",
    type="whole_number",
    mode="calculated",
    provides="maryland_exemptions_joint",
)
def form_502inj_maryland_exemptions_joint(context):
    form_502_exemptions = semantic_value(
        context, "exemptions_total_count", type="whole_number"
    )
    form_505_exemptions = semantic_value(
        context, "total_exemptions_count", type="whole_number"
    )
    form_515_exemptions = semantic_value(
        context, "exemption_total_count", type="whole_number"
    )
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("4. Exemptions- Enter number from exemptions area.")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    if form_502_exemptions is not None and form_502_exemptions != whole_number(0):
        return value(
            form_502_exemptions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_505_exemptions is not None and form_505_exemptions != whole_number(0):
        return value(
            form_505_exemptions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_515_exemptions is not None and form_515_exemptions != whole_number(0):
        return value(
            form_515_exemptions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_505_exemptions is not None:
        return value(
            form_505_exemptions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_515_exemptions is not None:
        return value(
            form_515_exemptions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    if form_502_exemptions is not None:
        return value(
            form_502_exemptions,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b],
        )
    return no_value(
        evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b]
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_38",
    type="whole_number",
    mode="user_entry",
)
def form_502inj_maryland_exemptions_injured_spouse(context):
    val = fact(
        context,
        "maryland_exemptions_injured_spouse",
        type="whole_number",
        label="Maryland exemptions - Injured spouse",
        description="Number of exemptions the injured spouse would be entitled to if separate returns had been filed (whole numbers only).",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("4. Exemptions- Enter number from exemptions area."),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "4.\nExemptions. Exemptions must be allocated in whole\nnumbers only (e.g., 3 exemptions cannot be allocated\nas 1\u00bd and 1\u00bd). Each spouse must claim the exemp\u00ad\ntions he or she would be entitled to if separate re\u00ad\nturns had been filed.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_39",
    type="whole_number",
    mode="user_entry",
)
def form_502inj_maryland_exemptions_other_spouse(context):
    val = fact(
        context,
        "maryland_exemptions_other_spouse",
        type="whole_number",
        label="Maryland exemptions - Other spouse",
        description="Number of exemptions the other spouse would be entitled to if separate returns had been filed (whole numbers only).",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("4. Exemptions- Enter number from exemptions area."),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "4.\nExemptions. Exemptions must be allocated in whole\nnumbers only (e.g., 3 exemptions cannot be allocated\nas 1\u00bd and 1\u00bd). Each spouse must claim the exemp\u00ad\ntions he or she would be entitled to if separate re\u00ad\nturns had been filed.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_40",
    type="money",
    mode="calculated",
    provides="maryland_earned_income_and_or_poverty_level_credit_joint",
)
def form_502inj_maryland_earned_income_and_or_poverty_level_credit_joint(context):
    form_502_eic = semantic_value(context, "earned_income_credit", type="money")
    form_502_plc = semantic_value(context, "poverty_level_credit", type="money")
    form_505_plc = semantic_value(
        context, "nonresident_poverty_level_credit", type="money"
    )
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("5. Earned income and/or poverty level credit-")
    ev_refs = embedded("Form 502, Lines 22, 23 \u2022 Form 505, Line 33.")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    ev_inst_credit = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "5.\nEarned Income and poverty level credits. Enter\nthe earned income credit and/or poverty level credit\nas claimed on your joint Maryland return. The Revenue\nAdministration Division will allocate these items.",
    )
    form_502_total = None
    if form_502_eic is not None or form_502_plc is not None:
        eic_amt = form_502_eic if form_502_eic is not None else dollars(0)
        plc_amt = form_502_plc if form_502_plc is not None else dollars(0)
        form_502_total = eic_amt + plc_amt
    if form_502_total is not None and form_502_total != dollars(0):
        return value(
            form_502_total,
            evidence=[
                ev_section,
                ev_line,
                ev_refs,
                ev_col,
                ev_inst_alloc,
                ev_inst_b,
                ev_inst_credit,
            ],
        )
    if form_505_plc is not None:
        return value(
            form_505_plc,
            evidence=[
                ev_section,
                ev_line,
                ev_refs,
                ev_col,
                ev_inst_alloc,
                ev_inst_b,
                ev_inst_credit,
            ],
        )
    if form_502_total is not None:
        return value(
            form_502_total,
            evidence=[
                ev_section,
                ev_line,
                ev_refs,
                ev_col,
                ev_inst_alloc,
                ev_inst_b,
                ev_inst_credit,
            ],
        )
    return no_value(
        evidence=[
            ev_section,
            ev_line,
            ev_refs,
            ev_col,
            ev_inst_alloc,
            ev_inst_b,
            ev_inst_credit,
        ]
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_41",
    type="money",
    mode="calculated",
    provides="maryland_withholding_taxes_joint",
)
def form_502inj_maryland_withholding_taxes_joint(context):
    f502_w2_dollars = fact(
        context,
        "total_maryland_and_local_tax_withheld.dollars",
        type="whole_number",
        label="Total Maryland and local tax withheld - Dollars (Form 502, Line 41)",
        description="Dollars portion of total Maryland and local tax withheld from Form 502, Line 41.",
    )
    f502_w2_cents = fact(
        context,
        "total_maryland_and_local_tax_withheld.cents",
        type="whole_number",
        label="Total Maryland and local tax withheld - Cents (Form 502, Line 41)",
        description="Cents portion of total Maryland and local tax withheld from Form 502, Line 41.",
    )
    f502_nrs_dollars = fact(
        context,
        "amount_withheld_mw506nrs.dollars",
        type="money",
        label="Amount withheld on Form MW506NRS - Dollars (Form 502, Line 42)",
        description="Dollars portion of amount withheld on Form MW506NRS from Form 502, Line 42.",
    )
    f502_nrs_cents = fact(
        context,
        "amount_withheld_mw506nrs.cents",
        type="money",
        label="Amount withheld on Form MW506NRS - Cents (Form 502, Line 42)",
        description="Cents portion of amount withheld on Form MW506NRS from Form 502, Line 42.",
    )
    f505_w2_dollars = fact(
        context,
        "total_maryland_tax_withheld.dollars",
        type="money",
        label="Total Maryland tax withheld - Dollars (Form 505, Line 44)",
        description="Dollars portion of total Maryland tax withheld from Form 505, Line 44.",
    )
    f505_w2_cents = fact(
        context,
        "total_maryland_tax_withheld.cents",
        type="whole_number",
        label="Total Maryland tax withheld - Cents (Form 505, Line 44)",
        description="Cents portion of total Maryland tax withheld from Form 505, Line 44.",
    )
    f505_nrs_dollars = fact(
        context,
        "amount_withheld_mw506nrs.dollars",
        type="money",
        label="Amount withheld on MW506NRS - Dollars (Form 505, Line 45)",
        description="Dollars portion of amount withheld on Form MW506NRS from Form 505, Line 45.",
    )
    f505_nrs_cents = fact(
        context,
        "amount_withheld_on_mw506nrs.cents",
        type="whole_number",
        label="Amount withheld on MW506NRS - Cents (Form 505, Line 45)",
        description="Cents portion of amount withheld on Form MW506NRS from Form 505, Line 45.",
    )
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("6. Withholding taxes (See Instructions).")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    ev_inst_6 = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "6.\nWithholding taxes. Each spouse must claim his or her\nown Maryland withholding taxes as shown on the wage\nand tax statements (Form 502, Line 41 or Form 505,\nLine 44) and amounts withheld on Form MW506NRS\n(Form 502, Line 42 or Form 505, Line 45).",
    )
    has_form_502 = (
        f502_w2_dollars is not None
        or f502_w2_cents is not None
        or f502_nrs_dollars is not None
        or f502_nrs_cents is not None
    )
    if has_form_502:
        form_502_total = (
            (dollars(f502_w2_dollars) if f502_w2_dollars is not None else dollars(0))
            + (cents(f502_w2_cents) if f502_w2_cents is not None else dollars(0))
            + (f502_nrs_dollars if f502_nrs_dollars is not None else dollars(0))
            + (f502_nrs_cents if f502_nrs_cents is not None else dollars(0))
        )
    else:
        form_502_total = None
    has_form_505 = (
        f505_w2_dollars is not None
        or f505_w2_cents is not None
        or f505_nrs_dollars is not None
        or f505_nrs_cents is not None
    )
    if has_form_505:
        form_505_total = (
            (f505_w2_dollars if f505_w2_dollars is not None else dollars(0))
            + (cents(f505_w2_cents) if f505_w2_cents is not None else dollars(0))
            + (f505_nrs_dollars if f505_nrs_dollars is not None else dollars(0))
            + (cents(f505_nrs_cents) if f505_nrs_cents is not None else dollars(0))
        )
    else:
        form_505_total = None
    if form_502_total is not None and form_502_total != dollars(0):
        return value(
            form_502_total,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_6],
        )
    if form_505_total is not None:
        return value(
            form_505_total,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_6],
        )
    if form_502_total is not None:
        return value(
            form_502_total,
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_6],
        )
    return no_value(
        evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_6]
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_42",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_withholding_taxes_injured_spouse(context):
    val = fact(
        context,
        "maryland_withholding_taxes_injured_spouse",
        type="money",
        label="Maryland withholding taxes - Injured spouse",
        description="Injured spouse's Maryland withholding taxes from wage and tax statements (Form 502, Line 41 or Form 505, Line 44) and amounts withheld on Form MW506NRS (Form 502, Line 42 or Form 505, Line 45).",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("6. Withholding taxes (See Instructions)."),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "6.\nWithholding taxes. Each spouse must claim his or her\nown Maryland withholding taxes as shown on the wage\nand tax statements (Form 502, Line 41 or Form 505,\nLine 44) and amounts withheld on Form MW506NRS\n(Form 502, Line 42 or Form 505, Line 45).",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_43",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_withholding_taxes_other_spouse(context):
    val = fact(
        context,
        "maryland_withholding_taxes_other_spouse",
        type="money",
        label="Maryland withholding taxes - Other spouse",
        description="Other spouse's Maryland withholding taxes from wage and tax statements (Form 502, Line 41 or Form 505, Line 44) and amounts withheld on Form MW506NRS (Form 502, Line 42 or Form 505, Line 45).",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("6. Withholding taxes (See Instructions)."),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "6.\nWithholding taxes. Each spouse must claim his or her\nown Maryland withholding taxes as shown on the wage\nand tax statements (Form 502, Line 41 or Form 505,\nLine 44) and amounts withheld on Form MW506NRS\n(Form 502, Line 42 or Form 505, Line 45).",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_44",
    type="money",
    mode="copied",
)
def form_502inj_refundable_earned_income_credit_joint(context):
    val = semantic_value(context, "refundable_earned_income_credit", type="money")
    ev_section = embedded("B. Items from Maryland returns")
    ev_line = embedded("7. Refundable earned income credit- Form 502, Line 44")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    ev_inst_7 = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "7.\nRefundable earned income credit. Enter the re\u00ad\nfundable earned income credit as claimed on your joint\nMaryland return. The Revenue Administration Divi\u00ad\nsion will allocate the refundable earned income cred\u00ad\nit amount for you.",
    )
    if val is None:
        return no_value(
            evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_7]
        )
    return value(
        val,
        evidence=[ev_section, ev_line, ev_col, ev_inst_alloc, ev_inst_b, ev_inst_7],
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_45",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_estimated_taxes_joint(context):
    val = fact(
        context,
        "maryland_estimated_taxes_joint",
        type="money",
        label="Maryland estimated taxes - Joint",
        description="Joint estimated tax payments from Form 502, Line 43 or Form 505, Lines 46 and 47.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("8. Estimated taxes- Form 502, Line 43 • Form 505, Line 46 and 47."),
            embedded("JOINT"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0003",
                "Enter the amounts\nfrom your joint return in the first column.",
            ),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
            ),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "8.\nEstimated tax payments. Each spouse should claim\nhis or her own estimated tax payments. If you are un\u00ad\nable to allocate joint payments, the Revenue Adminis\u00ad\ntration Division will allocate them for you.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_46",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_estimated_taxes_injured_spouse(context):
    val = fact(
        context,
        "maryland_estimated_taxes_injured_spouse",
        type="money",
        label="Maryland estimated taxes - Injured spouse",
        description="Estimated tax payments claimed by the injured spouse from Form 502, Line 43 or Form 505, Lines 46 and 47.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("8. Estimated taxes- Form 502, Line 43 • Form 505, Line 46 and 47."),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "8.\nEstimated tax payments. Each spouse should claim\nhis or her own estimated tax payments. If you are un\u00ad\nable to allocate joint payments, the Revenue Adminis\u00ad\ntration Division will allocate them for you.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_47",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_estimated_taxes_other_spouse(context):
    val = fact(
        context,
        "maryland_estimated_taxes_other_spouse",
        type="money",
        label="Maryland estimated taxes - Other spouse",
        description="Estimated tax payments claimed by the other spouse from Form 502, Line 43 or Form 505, Lines 46 and 47.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("8. Estimated taxes- Form 502, Line 43 • Form 505, Line 46 and 47."),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "8.\nEstimated tax payments. Each spouse should claim\nhis or her own estimated tax payments. If you are un\u00ad\nable to allocate joint payments, the Revenue Adminis\u00ad\ntration Division will allocate them for you.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_48",
    type="money",
    mode="user_entry",
)
def form_502inj_electing_pte_tax_paid_joint(context):
    val = fact(
        context,
        "maryland_electing_pass_through_entities_tax_paid_joint",
        type="money",
        label="Electing pass-through entities tax paid - Joint",
        description="Joint electing pass-through entities tax paid from Form 502CR, Part CC, Line 9.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("8a. Electing pass-through entities tax paid- Form 502CR, Part"),
            embedded("CC, Line 9. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("JOINT"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0003",
                "Enter the amounts\nfrom your joint return in the first column.",
            ),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
            ),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "(a) PTE TAX PAID ON MEMBERS\u2019 DISTRIBUTIVE\n\nOR PRO RATA SHARES OF INCOME. Per Sen\u00ad\nate Bill 496 of 2021, if you are a member of a PTE\n(pass-through entity) that elected to pay the tax\nimposed with respect to members\u2019 distributive or\npro rata shares, you may be entitled to a credit for\nyour share of that tax paid. See Form 502CR In\u00ad\nstructions and attach Maryland Schedule K-1 (Form\n510/511) issued to you. You must add back the\namount of this credit.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_49",
    type="money",
    mode="user_entry",
)
def form_502inj_electing_pte_tax_paid_injured_spouse(context):
    val = fact(
        context,
        "maryland_electing_pass_through_entities_tax_paid_injured_spouse",
        type="money",
        label="Electing pass-through entities tax paid - Injured spouse",
        description="Injured spouse's share of electing pass-through entities tax paid from Form 502CR, Part CC, Line 9.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("8a. Electing pass-through entities tax paid- Form 502CR, Part"),
            embedded("CC, Line 9. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "(a) PTE TAX PAID ON MEMBERS\u2019 DISTRIBUTIVE\n\nOR PRO RATA SHARES OF INCOME. Per Sen\u00ad\nate Bill 496 of 2021, if you are a member of a PTE\n(pass-through entity) that elected to pay the tax\nimposed with respect to members\u2019 distributive or\npro rata shares, you may be entitled to a credit for\nyour share of that tax paid. See Form 502CR In\u00ad\nstructions and attach Maryland Schedule K-1 (Form\n510/511) issued to you. You must add back the\namount of this credit.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_50",
    type="money",
    mode="user_entry",
)
def form_502inj_electing_pte_tax_paid_other_spouse(context):
    val = fact(
        context,
        "maryland_electing_pass_through_entities_tax_paid_other_spouse",
        type="money",
        label="Electing pass-through entities tax paid - Other spouse",
        description="Other spouse's share of electing pass-through entities tax paid from Form 502CR, Part CC, Line 9.",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("8a. Electing pass-through entities tax paid- Form 502CR, Part"),
            embedded("CC, Line 9. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "(a) PTE TAX PAID ON MEMBERS\u2019 DISTRIBUTIVE\n\nOR PRO RATA SHARES OF INCOME. Per Sen\u00ad\nate Bill 496 of 2021, if you are a member of a PTE\n(pass-through entity) that elected to pay the tax\nimposed with respect to members\u2019 distributive or\npro rata shares, you may be entitled to a credit for\nyour share of that tax paid. See Form 502CR In\u00ad\nstructions and attach Maryland Schedule K-1 (Form\n510/511) issued to you. You must add back the\namount of this credit.",
            ),
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_51",
    type="money",
    mode="calculated",
    provides="maryland_other_credits_joint",
)
def form_502inj_maryland_other_credits_joint(context):
    form_502_total_credits = semantic_value(context, "total_credits", type="money")
    form_502_eic = semantic_value(context, "earned_income_credit", type="money")
    form_502_plc = semantic_value(context, "poverty_level_credit", type="money")
    form_505_total_credits = semantic_value(
        context, "nonresident_total_credits", type="money"
    )
    form_505_plc = semantic_value(
        context, "nonresident_poverty_level_credit", type="money"
    )
    part_aa_credits = semantic_value(context, "part_aa_total_credits", type="money")
    part_cc_refundable_credits = semantic_value(
        context, "part_cc_total_refundable_credits", type="money"
    )
    form_502s_credit = semantic_value(
        context, "total_credit_amount_less_recaptures", type="money"
    )
    ev_section = embedded("B. Items from Maryland returns")
    ev_line_1 = embedded("9. Other credits-")
    ev_line_2 = embedded("Forms 502 Lines 24, 25, and 45 • 505 Lines 34, 35, and 48 . .")
    ev_col = embedded("JOINT")
    ev_inst_alloc = instruction(
        "md.source_documents.2025_form_502inj.section_0003",
        "Enter the amounts\nfrom your joint return in the first column.",
    )
    ev_inst_b = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "B. Items in this section should be transferred from your joint\n\nMaryland tax return.",
    )
    ev_inst_9 = instruction(
        "md.source_documents.2025_form_502inj.section_0005",
        "9.\nOther credits. Each spouse should claim his or her\nown credit for taxes paid to another state. Business tax\ncredits must be allocated to the spouse to whom the\nbusiness income is attributable.\n\nNote: You must file your return electronically, if Form\n502INJ, line 9, shows that you are claiming business\ntax credits from Form 500CR.",
    )
    if form_502_total_credits is not None:
        eic_amt = form_502_eic if form_502_eic is not None else dollars(0)
        plc_amt = form_502_plc if form_502_plc is not None else dollars(0)
        form_502_other_nonref = max(
            dollars(0), form_502_total_credits - eic_amt - plc_amt
        )
    else:
        form_502_other_nonref = None
    if form_505_total_credits is not None:
        nr_plc_amt = form_505_plc if form_505_plc is not None else dollars(0)
        form_505_other_nonref = max(dollars(0), form_505_total_credits - nr_plc_amt)
    else:
        form_505_other_nonref = None
    if form_502_other_nonref is not None and form_502_other_nonref != dollars(0):
        nonrefundable = form_502_other_nonref
    elif form_505_other_nonref is not None and form_505_other_nonref != dollars(0):
        nonrefundable = form_505_other_nonref
    elif part_aa_credits is not None and part_aa_credits != dollars(0):
        nonrefundable = part_aa_credits
    elif form_505_other_nonref is not None:
        nonrefundable = form_505_other_nonref
    elif form_502_other_nonref is not None:
        nonrefundable = form_502_other_nonref
    elif part_aa_credits is not None:
        nonrefundable = part_aa_credits
    else:
        nonrefundable = None
    if part_cc_refundable_credits is not None and part_cc_refundable_credits != dollars(0):
        refundable = part_cc_refundable_credits
    elif form_502s_credit is not None and form_502s_credit != dollars(0):
        refundable = form_502s_credit
    elif part_cc_refundable_credits is not None:
        refundable = part_cc_refundable_credits
    elif form_502s_credit is not None:
        refundable = form_502s_credit
    else:
        refundable = None
    if nonrefundable is None and refundable is None:
        return no_value(
            evidence=[
                ev_section,
                ev_line_1,
                ev_line_2,
                ev_col,
                ev_inst_alloc,
                ev_inst_b,
                ev_inst_9,
            ]
        )
    nonref_amt = nonrefundable if nonrefundable is not None else dollars(0)
    ref_amt = refundable if refundable is not None else dollars(0)
    return value(
        nonref_amt + ref_amt,
        evidence=[
            ev_section,
            ev_line_1,
            ev_line_2,
            ev_col,
            ev_inst_alloc,
            ev_inst_b,
            ev_inst_9,
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_52",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_other_credits_injured_spouse(context):
    val = fact(
        context,
        "maryland_other_credits_injured_spouse",
        type="money",
        label="Maryland other credits - Injured spouse",
        description="Injured spouse's share of other Maryland credits (Forms 502 Lines 24, 25, and 45 or Form 505 Lines 34, 35, and 48).",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("9. Other credits-"),
            embedded("Forms 502 Lines 24, 25, and 45 • 505 Lines 34, 35, and 48 . ."),
            embedded("INJURED SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "9.\nOther credits. Each spouse should claim his or her\nown credit for taxes paid to another state. Business tax\ncredits must be allocated to the spouse to whom the\nbusiness income is attributable.\n\nNote: You must file your return electronically, if Form\n502INJ, line 9, shows that you are claiming business\ntax credits from Form 500CR.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_53",
    type="money",
    mode="user_entry",
)
def form_502inj_maryland_other_credits_other_spouse(context):
    val = fact(
        context,
        "maryland_other_credits_other_spouse",
        type="money",
        label="Maryland other credits - Other spouse",
        description="Other spouse's share of other Maryland credits (Forms 502 Lines 24, 25, and 45 or Form 505 Lines 34, 35, and 48).",
    )
    return value(
        val,
        evidence=[
            embedded("B. Items from Maryland returns"),
            embedded("9. Other credits-"),
            embedded("Forms 502 Lines 24, 25, and 45 • 505 Lines 34, 35, and 48 . ."),
            embedded("OTHER SPOUSE"),
            instruction(
                "md.source_documents.2025_form_502inj.section_0005",
                "9.\nOther credits. Each spouse should claim his or her\nown credit for taxes paid to another state. Business tax\ncredits must be allocated to the spouse to whom the\nbusiness income is attributable.\n\nNote: You must file your return electronically, if Form\n502INJ, line 9, shows that you are claiming business\ntax credits from Form 500CR.",
            ),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_54",
    type="date",
    mode="user_entry",
)
def form_502inj_injured_spouse_signature_date(context):
    val = fact(
        context,
        "injured_spouse_signature_date",
        type="date",
        label="Date of injured spouse signature",
    )
    return value(
        val,
        evidence=[
            embedded("Signature of Injured Spouse"),
            embedded("Date"),
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502inj.page_1.field_55",
    type="text",
    mode="user_entry",
)
def form_502inj_injured_spouse_daytime_telephone_number(context):
    val = fact(
        context,
        "injured_spouse_daytime_telephone_number",
        type="text",
        label="Injured spouse daytime telephone number",
    )
    return value(
        val,
        evidence=[
            embedded("Signature of Injured Spouse"),
            embedded("Daytime telephone no."),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_56", type="date", mode="user_entry")
def form_502inj_paid_preparer_signature_date(context):
    val = fact(
        context,
        "paid_preparer_signature_date",
        type="date",
        label="Signature of paid preparer - Date",
    )
    return value(
        val,
        evidence=[
            embedded("Signature of paid preparer (Required by Law)"),
            embedded("Date"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_57", type="text", mode="user_entry")
def form_502inj_paid_preparer_firm_name(context):
    val = fact(
        context,
        "preparer_or_firm_name",
        type="text",
        label="Preparer/Firm name (if applicable)",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer/Firm name (if applicable)"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_58", type="text", mode="user_entry")
def form_502inj_preparer_ptin(context):
    val = fact(
        context,
        "preparer_ptin",
        type="text",
        label="PTIN (Required by Law)",
    )
    return value(
        val,
        evidence=[
            embedded("PTIN (Required by Law)"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_59", type="text", mode="user_entry")
def form_502inj_paid_preparer_street_address(context):
    val = fact(
        context,
        "preparer_or_firm_street_address",
        type="text",
        label="Preparer's Mailing Address (PO Box, Number, Street and Apt. No)",
    )
    return value(
        val,
        evidence=[
            embedded("Preparer's Mailing Address (PO Box, Number, Street and Apt. No)"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_60", type="text", mode="user_entry")
def form_502inj_paid_preparer_city_or_town(context):
    val = fact(
        context,
        "paid_preparer_city_or_town",
        type="text",
        label="City or Town",
    )
    return value(
        val,
        evidence=[
            embedded("City or Town"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_61", type="text", mode="user_entry")
def form_502inj_paid_preparer_state(context):
    val = fact(
        context,
        "paid_preparer_state",
        type="text",
        label="State",
    )
    return value(
        val,
        evidence=[
            embedded("State"),
        ],
    )

@field_rule(target="md.source_documents.2025_form_502inj.page_1.field_62", type="text", mode="user_entry")
def form_502inj_paid_preparer_zip_code(context):
    val = fact(
        context,
        "paid_preparer_zip_code",
        type="text",
        label="ZIP Code+4",
    )
    return value(
        val,
        evidence=[
            embedded("ZIP Code+4"),
        ],
    )
