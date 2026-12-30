@field_rule(target="ca.source_documents.2025_540.page_1.field_1", type="boolean", mode="user_entry")
def amended_return_indicator(context):
    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Check here if this is an AMENDED return.",
    )
    return value(is_amended, evidence=[embedded("Check here if this is an AMENDED return.")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_2", type="text", mode="user_entry")
def fiscal_year_end_month(context):
    month = fact(
        context,
        "fiscal_year_end_month",
        type="text",
        label="Fiscal year filers only: Enter month of year end: month",
    )
    return value(
        month,
        evidence=[embedded("Fiscal year filers only: Enter month of year end: month________ year 2026.")],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_3", type="text", mode="user_entry")
def taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your first name",
    )
    return value(first_name, evidence=[embedded("Your first name")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_4", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer.middle_initial",
        type="text",
        label="Initial",
    )
    return value(middle_initial, evidence=[embedded("Initial")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_5", type="text", mode="user_entry")
def taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ca.source_documents.2025_540.page_1.field_6", type="text", mode="user_entry")
def taxpayer_suffix(context):
    suffix = fact(
        context,
        "taxpayer.suffix",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_7", type="text", mode="user_entry")
def taxpayer_ssn_or_itin(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("Your SSN or ITIN")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_8", type="text", mode="user_entry")
def spouse_first_name(context):
    first_name = fact(
        context,
        "spouse_first_name",
        type="text",
        label="If joint tax return, spouse’s/RDP’s first name",
    )
    return value(
        first_name,
        evidence=[embedded("If joint tax return, spouse’s/RDP’s first name")],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_9", type="text", mode="user_entry")
def spouse_middle_initial(context):
    middle_initial = fact(
        context,
        "spouse.middle_initial",
        type="text",
        label="Initial",
    )
    return value(middle_initial, evidence=[embedded("Initial")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_10", type="text", mode="user_entry")
def spouse_last_name(context):
    last_name = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Last name",
    )
    return value(last_name, evidence=[embedded("Last name")])

@field_rule(target="ca.source_documents.2025_540.page_1.field_11", type="text", mode="user_entry")
def spouse_suffix(context):
    suffix = fact(
        context,
        "spouse.suffix",
        type="text",
        label="Suffix",
    )
    return value(suffix, evidence=[embedded("Suffix")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_12", type="text", mode="user_entry")
def spouse_ssn_or_itin(context):
    ssn = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse’s/RDP’s SSN or ITIN",
    )
    return value(ssn, evidence=[embedded("Spouse’s/RDP’s SSN or ITIN")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_13", type="text", mode="user_entry")
def additional_information(context):
    info = fact(
        context,
        "additional_information",
        type="text",
        label="Additional information (see instructions)",
    )
    return value(
        info,
        evidence=[embedded("Additional information (see instructions)")],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_14", type="text", mode="user_entry")
def pba_code(context):
    code = fact(
        context,
        "pba_code",
        type="text",
        label="PBA code",
    )
    return value(code, evidence=[embedded("PBA code")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_15", type="text", mode="user_entry")
def address_street_address(context):
    street = fact(
        context,
        "address.street_address",
        type="text",
        label="Street address (number and street) or PO box",
    )
    return value(
        street,
        evidence=[embedded("Street address (number and street) or PO box")],
    )

@field_rule(target="ca.source_documents.2025_540.page_1.field_16", type="text", mode="user_entry")
def address_apartment_number(context):
    apt = fact(
        context,
        "address.apartment_number",
        type="text",
        label="Apt. no/ste. no.",
    )
    return value(apt, evidence=[embedded("Apt. no/ste. no.")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_17", type="text", mode="user_entry")
def address_pmb_number(context):
    pmb = fact(
        context,
        "address.pmb_number",
        type="text",
        label="PMB/private mailbox",
    )
    return value(pmb, evidence=[embedded("PMB/private mailbox")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_18", type="text", mode="user_entry")
def address_city(context):
    city = fact(
        context,
        "address.city",
        type="text",
        label="City (If you have a foreign address, see instructions)",
    )
    return value(
        city,
        evidence=[embedded("City (If you have a foreign address, see instructions)")],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_19", type="text", mode="user_entry")
def address_state(context):
    state_code = fact(
        context,
        "address.state",
        type="text",
        label="State",
    )
    return value(state_code, evidence=[embedded("State")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_20", type="text", mode="user_entry")
def address_zip_code(context):
    zip_val = fact(
        context,
        "address.zip_code",
        type="text",
        label="ZIP code",
    )
    return value(zip_val, evidence=[embedded("ZIP code")])

@field_rule(target="ca.source_documents.2025_540.page_1.field_21", type="text", mode="user_entry")
def foreign_address_country(context):
    country = fact(
        context,
        "foreign_address.country",
        type="text",
        label="Foreign country name",
    )
    return value(country, evidence=[embedded("Foreign country name.")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_22", type="text", mode="user_entry")
def foreign_address_province_state_county(context):
    province = fact(
        context,
        "foreign_address.province_state_county",
        type="text",
        label="Foreign province/state/county",
    )
    return value(province, evidence=[embedded("Foreign province/state/county.")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_23", type="text", mode="user_entry")
def foreign_address_postal_code(context):
    postal_code = fact(
        context,
        "foreign_address.postal_code",
        type="text",
        label="Foreign postal code",
    )
    return value(postal_code, evidence=[embedded("Foreign postal code.")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_24", type="date", mode="user_entry")
def taxpayer_date_of_birth(context):
    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your DOB (mm/dd/yyyy)",
    )
    return value(dob, evidence=[embedded("Your DOB (mm/dd/yyyy)")])


@field_rule(target="ca.source_documents.2025_540.page_1.field_25", type="date", mode="user_entry")
def spouse_date_of_birth(context):
    dob = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
    )
    return value(dob, evidence=[embedded("Spouse’s/RDP’s DOB (mm/dd/yyyy)")])

@field_rule(target="ca.source_documents.2025_540.page_1.field_26", type="text", mode="user_entry")
def taxpayer_prior_name(context):
    prior_name = fact(
        context,
        "taxpayer.prior_name",
        type="text",
        label="Your prior name (see instructions)",
    )
    return value(
        prior_name,
        evidence=[
            embedded("Your prior name (see instructions)"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0019",
                "If you or your spouse/RDP \ufb01led your 2024 tax return under a different last name,\nwrite the last name only from the 2024 tax return.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_27", type="text", mode="user_entry")
def spouse_prior_name(context):
    prior_name = fact(
        context,
        "spouse.prior_name",
        type="text",
        label="Spouse’s/RDP’s prior name (see instructions)",
    )
    return value(
        prior_name,
        evidence=[
            embedded("Spouse’s/RDP’s prior name (see instructions)"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0019",
                "If you or your spouse/RDP \ufb01led your 2024 tax return under a different last name,\nwrite the last name only from the 2024 tax return.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_28", type="text", mode="user_entry")
def principal_residence_county(context):
    county = fact(
        context,
        "principal_residence.county",
        type="text",
        label="Enter your county at time of filing (see instructions)",
    )
    return value(
        county,
        evidence=[
            embedded("Enter your county at time of filing (see instructions)"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "County \u2013 Enter the county where you have your principal/physical residence\non the date that you \ufb01le your Form 540. If you reside in a foreign country at\nthe time of \ufb01ling, leave the county \ufb01eld blank.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_29", type="boolean", mode="user_entry")
def is_principal_residence_same_as_mailing_address(context):
    same_address = fact(
        context,
        "is_principal_residence_same_as_mailing_address",
        type="boolean",
        label="If your address above is the same as your principal/physical residence address at the time of filing, check this box",
    )
    return value(
        same_address,
        evidence=[
            embedded(
                "If your address above is the same as your principal/physical residence address at the time of filing, check this box. If not, enter below your principal/physical residence address at the time of filing."
            ),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "If your principal/physical residence address at the time of \ufb01ling is the same as\nthe address you provided at the top of this form, check the box provided on\nthis line.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_30", type="text", mode="user_entry")
def principal_residence_street_address(context):
    street = fact(
        context,
        "principal_residence.street_address",
        type="text",
        label="Street address (number and street) (If foreign address, see instructions.)",
    )
    return value(
        street,
        evidence=[
            embedded("Street address (number and street) (If foreign address, see instructions.)"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "If your principal/physical residence address at the time of \ufb01ling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
            ),
        ],
    )

@field_rule(target="ca.source_documents.2025_540.page_1.field_31", type="text", mode="user_entry")
def principal_residence_apartment_number(context):
    apt = fact(
        context,
        "principal_residence.apartment_number",
        type="text",
        label="Apt. no/ste. no.",
    )
    return value(
        apt,
        evidence=[
            embedded("Apt. no/ste. no."),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "If your principal/physical residence address at the time of \ufb01ling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_32", type="text", mode="user_entry")
def principal_residence_city(context):
    city = fact(
        context,
        "principal_residence.city",
        type="text",
        label="City",
    )
    return value(
        city,
        evidence=[
            embedded("City"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "If your principal/physical residence address at the time of \ufb01ling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_33", type="text", mode="user_entry")
def principal_residence_state(context):
    state = fact(
        context,
        "principal_residence.state",
        type="text",
        label="State",
    )
    return value(
        state,
        evidence=[
            embedded("State"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "If your principal/physical residence address at the time of \ufb01ling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_34", type="text", mode="user_entry")
def principal_residence_zip_code(context):
    zip_code = fact(
        context,
        "principal_residence.zip_code",
        type="text",
        label="ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("ZIP code"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0021",
                "If your principal/physical residence address at the time of \ufb01ling is different\nfrom the address at the top of this form, provide the address of your\nprincipal/physical residence in the spaces provided.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540.page_1.field_35", type="boolean", mode="user_entry")
def is_ca_filing_status_different_from_federal(context):
    is_diff = fact(
        context,
        "is_ca_filing_status_different_from_federal",
        type="boolean",
        label="If your California filing status is different from your federal filing status, check the box here",
    )
    return value(
        is_diff,
        evidence=[
            embedded(
                "If your California filing status is different from your federal filing status, check the box here"
            ),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0022",
                "Usually, your California \ufb01ling status must be the same as the \ufb01ling status you used\non your federal income tax return.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_1.field_36",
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
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_37",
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
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "married_filing_jointly":
        return value(
            "married_filing_jointly",
            evidence=[embedded("Married/RDP filing jointly (even if")],
        )
    return no_value(evidence=[embedded("Married/RDP filing jointly (even if")])


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_38",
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
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "married_filing_separately":
        return value(
            "married_filing_separately",
            evidence=[
                embedded(
                    "3 Married/RDP filing separately. Enter spouse’s/RDP’s SSN or ITIN above and full name here."
                )
            ],
        )
    return no_value(
        evidence=[
            embedded(
                "3 Married/RDP filing separately. Enter spouse’s/RDP’s SSN or ITIN above and full name here."
            )
        ]
    )


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_39",
    type="text",
    mode="user_entry",
)
def spouse_full_name(context):
    name = fact(
        context,
        "spouse.full_name",
        type="text",
        label="Married/RDP filing separately. Enter spouse’s/RDP’s SSN or ITIN above and full name here.",
    )
    return value(
        name,
        evidence=[
            embedded(
                "3 Married/RDP filing separately. Enter spouse’s/RDP’s SSN or ITIN above and full name here."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_1.field_40",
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
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "head_of_household":
        return value(
            "head_of_household",
            evidence=[
                embedded("Head of household (with qualifying person). See instructions.")
            ],
        )
    return no_value(
        evidence=[
            embedded("Head of household (with qualifying person). See instructions.")
        ]
    )


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_41",
    type="choice",
    mode="choice",
)
def filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "qualifying_surviving_spouse":
        return value(
            "qualifying_surviving_spouse",
            evidence=[embedded("Qualifying surviving spouse/RDP.")],
        )
    return no_value(evidence=[embedded("Qualifying surviving spouse/RDP.")])


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_42",
    type="text",
    mode="user_entry",
)
def spouse_death_year(context):
    year = fact(
        context,
        "spouse.death_year",
        type="text",
        label="Enter year spouse/RDP died.",
    )
    return value(
        year,
        evidence=[embedded("Enter year spouse/RDP died.")],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_43",
    type="text",
    mode="user_entry",
)
def qualifying_person_name(context):
    name = fact(
        context,
        "qualifying_person_name",
        type="text",
        label="See instructions.",
    )
    return value(
        name,
        evidence=[embedded("See instructions.")],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_44",
    type="boolean",
    mode="user_entry",
)
def can_be_claimed_as_dependent(context):
    claimed = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
    )
    return value(
        claimed,
        evidence=[
            embedded(
                "If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr."
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_1.field_45",
    type="whole_number",
    mode="calculated",
    provides="exemptions.personal_count",
)
def exemptions_personal_count(context):
    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    joint_box = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    hoh_box = field(context, "ca.source_documents.2025_540.page_1.field_40", type="choice")
    qss_box = field(context, "ca.source_documents.2025_540.page_1.field_41", type="choice")
    line_6 = field(context, "ca.source_documents.2025_540.page_1.field_44", type="boolean")

    form_line_a = embedded(
        "7 Personal: If you checked box 1, 3, or 4 above, enter 1 in the box. If you checked"
    )
    form_line_b = embedded(
        "box 2 or 5, enter 2 in the box. If you checked the box on line 6, see instructions."
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "Did you check the box on line 6?\n\n"
        "No\n"
        "Follow the instructions on Form 540, line 7.\n\n"
        "Yes\n"
        "Ignore the instructions on Form 540, line 7. Instead, enter in the box on line 7 as\n"
        "shown below for your \ufb01ling status:\n\n"
        "Single or married/RDP \ufb01ling separately, enter -0-.\n"
        "Head of household, enter -0-.\n"
        "Married/RDP \ufb01ling jointly and both you and your spouse/RDP can be claimed\n"
        "as dependents, enter -0-.\n"
        "Married/RDP \ufb01ling jointly and only one spouse/RDP can be claimed as a\n"
        "dependent, enter 1.\n\n"
        "Do not claim this credit if someone else can claim you as a dependent on their tax\n"
        "return.",
    )

    is_single = single_box == "single"
    is_joint = joint_box == "married_filing_jointly"
    is_mfs = mfs_box == "married_filing_separately"
    is_hoh = hoh_box == "head_of_household"
    is_qss = qss_box == "qualifying_surviving_spouse"

    if not (is_single or is_joint or is_mfs or is_hoh or is_qss):
        return no_value(evidence=[form_line_a, form_line_b, line_7_instr])

    if line_6:
        if is_joint:
            both_dependents = fact(
                context,
                "both_spouses_can_be_claimed_as_dependents",
                type="boolean",
                label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
            )
            if both_dependents:
                return value(
                    whole_number(0),
                    evidence=[form_line_a, form_line_b, line_7_instr],
                )
            return value(
                whole_number(1),
                evidence=[form_line_a, form_line_b, line_7_instr],
            )
        return value(
            whole_number(0),
            evidence=[form_line_a, form_line_b, line_7_instr],
        )

    if is_single or is_mfs or is_hoh:
        return value(whole_number(1), evidence=[form_line_a, form_line_b, line_7_instr])

    return value(whole_number(2), evidence=[form_line_a, form_line_b, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_46",
    type="money",
    mode="calculated",
    provides="exemptions.personal_amount",
)
def exemptions_personal_amount(context):
    personal_count = field(
        context,
        "ca.source_documents.2025_540.page_1.field_45",
        type="whole_number",
    )
    form_quote = embedded(
        "Multiply the number you put in the line 7 box by $153. Enter this number into this field. Whole dollars only."
    )
    if personal_count is None:
        return no_value(evidence=[form_quote])
    return value(dollars(153) * personal_count, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_47",
    type="whole_number",
    mode="calculated",
    provides="exemptions.blind_count",
)
def exemptions_blind_count(context):
    line_6 = field(context, "ca.source_documents.2025_540.page_1.field_44", type="boolean")
    joint_box = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice")

    form_line_a = embedded(
        "Blind: If you (or your spouse/RDP) are visually impaired, enter 1;"
    )
    form_line_b = embedded(
        "if both are visually impaired, enter 2. See instructions."
    )
    dependent_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "Do not claim this credit if someone else can claim you as a dependent on their tax\nreturn.",
    )
    doctor_statement_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "The \ufb01rst year you claim this exemption credit, attach a doctor\u2019s statement to the\n"
        "back of Form 540 indicating you or your spouse/RDP are visually impaired.",
    )

    is_joint = joint_box == "married_filing_jointly"

    if line_6:
        if not is_joint:
            return value(
                whole_number(0),
                evidence=[form_line_a, form_line_b, dependent_rule],
            )
        both_dependents = fact(
            context,
            "both_spouses_can_be_claimed_as_dependents",
            type="boolean",
            label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
        )
        if both_dependents:
            return value(
                whole_number(0),
                evidence=[form_line_a, form_line_b, dependent_rule],
            )
        spouse_is_dependent = fact(
            context,
            "spouse_can_be_claimed_as_dependent",
            type="boolean",
            label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent on someone else's tax return?",
        )
        if spouse_is_dependent:
            taxpayer_blind = fact(
                context,
                "taxpayer_is_blind",
                type="boolean",
                label="Are you visually impaired?",
                description="Not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
            )
            count = 1 if taxpayer_blind else 0
        else:
            spouse_blind = fact(
                context,
                "spouse_is_blind",
                type="boolean",
                label="Is your spouse/RDP visually impaired?",
                description="Not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
            )
            count = 1 if spouse_blind else 0
    else:
        taxpayer_blind = fact(
            context,
            "taxpayer_is_blind",
            type="boolean",
            label="Are you visually impaired?",
            description="Not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
        )
        if is_joint:
            spouse_blind = fact(
                context,
                "spouse_is_blind",
                type="boolean",
                label="Is your spouse/RDP visually impaired?",
                description="Not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
            )
        else:
            spouse_blind = False
        count = (1 if taxpayer_blind else 0) + (1 if spouse_blind else 0)

    if count > 0:
        first_year_claiming = fact(
            context,
            "is_first_year_claiming_blind_exemption",
            type="boolean",
            label="Is this the first year you are claiming the blind exemption credit?",
        )
        if first_year_claiming:
            supporting(
                context,
                "blind_exemption_doctor_statement",
                type="text",
                label="Doctor's statement indicating you or your spouse/RDP are visually impaired",
                evidence=[doctor_statement_rule],
            )
            require(
                context,
                "blind_exemption_doctor_statement",
                evidence=[doctor_statement_rule],
            )

    return value(
        whole_number(count),
        evidence=[form_line_a, form_line_b, dependent_rule],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_48",
    type="money",
    mode="calculated",
    provides="exemptions.blind_amount",
)
def exemptions_blind_amount(context):
    blind_count = field(
        context,
        "ca.source_documents.2025_540.page_1.field_47",
        type="whole_number",
    )
    form_quote = embedded(
        "Multiply the number you put in the line 8 box by $153. Enter this number into this field. Whole dollars only."
    )
    if blind_count is None:
        return no_value(evidence=[form_quote])
    return value(dollars(153) * blind_count, evidence=[form_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_1.field_49",
    type="whole_number",
    mode="calculated",
    provides="exemptions.senior_count",
)
def exemptions_senior_count(context):
    joint_box = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice")
    line_6 = field(context, "ca.source_documents.2025_540.page_1.field_44", type="boolean")
    is_joint = joint_box == "married_filing_jointly"
    taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
    spouse_dob = (
        field(context, "ca.source_documents.2025_540.page_1.field_25", type="date")
        if is_joint
        else None
    )

    form_quote = embedded(
        "9 Senior: If you (or your spouse/RDP) are 65 or older, enter 1;\n"
        "if both are 65 or older, enter 2. See instructions."
    )
    senior_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "If you were 65 years of age or older by December 31, 2025*, you should claim an\n"
        "additional exemption credit on line 9. If you are married/or an RDP, each\n"
        "spouse/RDP 65 years of age or older should claim an additional credit.",
    )
    cutoff_and_dependent_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "*If your 65th birthday is on January 1, 2026, you are considered to be age 65 on\n"
        "December 31, 2025.\n\n"
        "Do not claim this credit if someone else can claim you as a dependent on their tax\n"
        "return.",
    )

    is_joint = joint_box == "married_filing_jointly"
    cutoff = date("1961-01-01")
    taxpayer_is_senior = taxpayer_dob is not None and taxpayer_dob <= cutoff
    spouse_is_senior = is_joint and spouse_dob is not None and spouse_dob <= cutoff

    if line_6:
        if not is_joint:
            return value(
                whole_number(0),
                evidence=[form_quote, senior_instr, cutoff_and_dependent_instr],
            )
        both_dependents = fact(
            context,
            "both_spouses_can_be_claimed_as_dependents",
            type="boolean",
            label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
        )
        if both_dependents:
            return value(
                whole_number(0),
                evidence=[form_quote, senior_instr, cutoff_and_dependent_instr],
            )
        spouse_is_dependent = fact(
            context,
            "spouse_can_be_claimed_as_dependent",
            type="boolean",
            label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent on someone else's tax return?",
        )
        if spouse_is_dependent:
            count = 1 if taxpayer_is_senior else 0
        else:
            count = 1 if spouse_is_senior else 0
        return value(
            whole_number(count),
            evidence=[form_quote, senior_instr, cutoff_and_dependent_instr],
        )

    count = (1 if taxpayer_is_senior else 0) + (1 if spouse_is_senior else 0)
    return value(
        whole_number(count),
        evidence=[form_quote, senior_instr, cutoff_and_dependent_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_1.field_50",
    type="money",
    mode="calculated",
    provides="exemptions.senior_amount",
)
def exemptions_senior_amount(context):
    senior_count = field(
        context,
        "ca.source_documents.2025_540.page_1.field_49",
        type="whole_number",
    )
    form_quote = embedded(
        "Multiply the number you put in the line 9 box by $153. Enter this number into this field. Whole dollars only."
    )
    if senior_count is None:
        return no_value(evidence=[form_quote])
    return value(dollars(153) * senior_count, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_1",
    type="text",
    mode="calculated",
    provides="taxpayer.name",
)
def page_2_taxpayer_name(context):
    first_name = field(context, "ca.source_documents.2025_540.page_1.field_3", type="text")
    middle_initial = field(context, "ca.source_documents.2025_540.page_1.field_4", type="text")
    last_name = field(context, "ca.source_documents.2025_540.page_1.field_5", type="text")
    suffix = field(context, "ca.source_documents.2025_540.page_1.field_6", type="text")

    form_quote = embedded("Your name:")
    full_name = ""
    for part in (first_name, middle_initial, last_name, suffix):
        if part is not None and part != "":
            if full_name == "":
                full_name = part
            else:
                full_name = full_name + " " + part

    if full_name == "":
        return no_value(evidence=[form_quote])
    return value(full_name, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_2",
    type="text",
    mode="copied",
)
def page_2_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540.page_1.field_7", type="text")
    form_quote = embedded("Your SSN or ITIN:")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0016",
        "Enter your social security number(s) or individual taxpayer identi\ufb01cation\n"
        "number(s) at the top of Form 540, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(ssn, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_3",
    type="text",
    mode="user_entry",
)
def dependent_1_first_name(context):
    name = fact(
        context,
        "dependent.first_name.dependent_1",
        type="text",
        label="First Name",
    )
    source = embedded("First Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_4",
    type="text",
    mode="user_entry",
)
def dependent_1_last_name(context):
    name = fact(
        context,
        "dependent.last_name.dependent_1",
        type="text",
        label="Last Name",
    )
    source = embedded("Last Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_5",
    type="text",
    mode="user_entry",
)
def dependent_1_ssn(context):
    ssn = fact(
        context,
        "dependent.ssn.dependent_1",
        type="text",
        label="SSN. See instructions.",
    )
    source = embedded("Dependent’s SSN. instructions. See • • •")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_6",
    type="text",
    mode="user_entry",
)
def dependent_1_relationship(context):
    rel = fact(
        context,
        "dependent.relationship.dependent_1",
        type="text",
        label="Dependent’s relationship to you",
    )
    source = embedded("relationship\nto you")
    if rel is None:
        return no_value(evidence=[source])
    return value(rel, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_7",
    type="text",
    mode="user_entry",
)
def dependent_2_first_name(context):
    name = fact(
        context,
        "dependent.first_name.dependent_2",
        type="text",
        label="First Name",
    )
    source = embedded("First Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_8",
    type="text",
    mode="user_entry",
)
def dependent_2_last_name(context):
    name = fact(
        context,
        "dependent.last_name.dependent_2",
        type="text",
        label="Last Name",
    )
    source = embedded("Last Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_9",
    type="text",
    mode="user_entry",
)
def dependent_2_ssn(context):
    ssn = fact(
        context,
        "dependent.ssn.dependent_2",
        type="text",
        label="SSN. See instructions.",
    )
    source = embedded("Dependent’s SSN. instructions. See • • •")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_10",
    type="text",
    mode="user_entry",
)
def dependent_2_relationship(context):
    rel = fact(
        context,
        "dependent.relationship.dependent_2",
        type="text",
        label="Dependent’s relationship to you",
    )
    source = embedded("relationship\nto you")
    if rel is None:
        return no_value(evidence=[source])
    return value(rel, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_11",
    type="text",
    mode="user_entry",
)
def dependent_3_first_name(context):
    name = fact(
        context,
        "dependent.first_name.dependent_3",
        type="text",
        label="First Name",
    )
    source = embedded("First Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_12",
    type="text",
    mode="user_entry",
)
def dependent_3_last_name(context):
    name = fact(
        context,
        "dependent.last_name.dependent_3",
        type="text",
        label="Last Name",
    )
    source = embedded("Last Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_13",
    type="text",
    mode="user_entry",
)
def dependent_3_ssn(context):
    ssn = fact(
        context,
        "dependent.ssn.dependent_3",
        type="text",
        label="SSN. See instructions.",
    )
    source = embedded("Dependent’s SSN. instructions. See • • •")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_14",
    type="text",
    mode="user_entry",
)
def dependent_3_relationship(context):
    rel = fact(
        context,
        "dependent.relationship.dependent_3",
        type="text",
        label="Dependent’s relationship to you",
    )
    source = embedded("relationship\nto you")
    if rel is None:
        return no_value(evidence=[source])
    return value(rel, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_15",
    type="whole_number",
    mode="user_entry",
)
def exemptions_dependent_count(context):
    source = embedded("Total dependent exemptions • 10 X $475 = $")
    line_6 = field(
        context,
        "ca.source_documents.2025_540.page_1.field_44",
        type="boolean",
    )
    if line_6:
        return no_value(evidence=[source])
    count = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Total dependent exemptions",
    )
    if count is None:
        return no_value(evidence=[source])
    return value(count, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_16",
    type="money",
    mode="calculated",
    provides="exemptions.dependent_amount",
)
def exemptions_dependent_amount(context):
    count = field(
        context,
        "ca.source_documents.2025_540.page_2.field_15",
        type="whole_number",
    )
    source = embedded("Total dependent exemptions • 10 X $475 = $")
    if count is None or count == 0:
        return no_value(evidence=[source])
    return value(count * dollars(475), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_17",
    type="money",
    mode="calculated",
    provides="exemptions.total_amount",
)
def exemptions_total_amount(context):
    line_7 = field(
        context,
        "ca.source_documents.2025_540.page_1.field_46",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_540.page_1.field_48",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_540.page_1.field_50",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_16",
        type="money",
        blank="zero",
    )
    form_quote = embedded(
        "11 Exemption amount: Add line 7 through line 10. Transfer this amount to line 32 . . . . . . . . . . . . ."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "Add line 7 through line 10 and enter the total dollar amount of all exemptions for\npersonal, blind, senior, and dependent.",
    )
    total = line_7 + line_8 + line_9 + line_10
    return value(total, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_18",
    type="money",
    mode="user_entry",
)
def state_wages_w2_box_16(context):
    wages = fact(
        context,
        "w2_state_wages",
        type="money",
        label="State wages from your federal Form(s) W-2, box 16",
    )
    form_quote_a = embedded("12 State wages from your federal")
    form_quote_b = embedded("Form(s) W-2, box 16 . . . . . . . . . . . . . . . . . . . . . .")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Enter the total amount of your state wages from all states from each of your federal\nForm(s) W-2, Wage and Tax Statement. This amount appears on federal Form W-2,\nbox 16.",
    )
    if wages is None:
        return no_value(evidence=[form_quote_a, form_quote_b, instr_quote])
    return value(wages, evidence=[form_quote_a, form_quote_b, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_19",
    type="money",
    mode="user_entry",
)
def federal_adjusted_gross_income(context):
    agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b.",
    )
    form_quote = embedded(
        "13 Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b. . ."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Line 13 – Federal Adjusted Gross Income (AGI) from\n\nfederal Form 1040 or Form 1040-SR, line 11b",
    )
    if agi is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(agi, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_20",
    type="money",
    mode="calculated",
    provides="ca_adjustments_subtractions",
)
def ca_adjustments_subtractions(context):
    sub = semantic_value(
        context,
        "adjusted_gross_income_subtractions",
        type="money",
        blank="zero",
    )
    add = semantic_value(
        context,
        "adjusted_gross_income_additions",
        type="money",
        blank="zero",
    )
    form_quote_a = embedded(
        "14 California adjustments – subtractions. Enter the amount from Schedule CA (540),"
    )
    form_quote_b = embedded("Part I, line 27, column B.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Enter on line 14 the amount from Schedule CA (540), Part I, line\n27, column B. If a negative amount, see Schedule CA (540), Part I, line 27\ninstructions.",
    )
    total_subtractions = max(dollars(0), sub) + max(dollars(0), -add)
    if total_subtractions == dollars(0):
        return no_value(evidence=[form_quote_a, form_quote_b, instr_quote])
    return value(total_subtractions, evidence=[form_quote_a, form_quote_b, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_21",
    type="money",
    mode="calculated",
    provides="federal_agi_less_subtractions",
)
def federal_agi_less_subtractions(context):
    line_13 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_19",
        type="money",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_20",
        type="money",
        blank="zero",
    )
    form_quote = embedded(
        "15 Subtract line 14 from line 13. If less than zero, enter the result in parentheses."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Subtract the amount on line 14 from the amount on line 13. Enter the result on line\n15. If the amount on line 13 is less than zero, combine the amounts on line 13 and\nline 14 and enter the result in parentheses. For example: “(12,325).”",
    )
    if line_13 is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(line_13 - line_14, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_22",
    type="money",
    mode="calculated",
    provides="ca_adjustments_additions",
)
def ca_adjustments_additions(context):
    sub = semantic_value(
        context,
        "adjusted_gross_income_subtractions",
        type="money",
        blank="zero",
    )
    add = semantic_value(
        context,
        "adjusted_gross_income_additions",
        type="money",
        blank="zero",
    )
    form_quote_a = embedded(
        "California adjustments – additions. Enter the amount from Schedule CA (540),"
    )
    form_quote_b = embedded("Part I, line 27, column C.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Enter on line 16\nthe amount from Schedule CA (540), Part I, line 27, column C. If a negative amount,\nsee Schedule CA (540), Part I, line 27 instructions.",
    )
    total_additions = max(dollars(0), add) + max(dollars(0), -sub)
    if total_additions == dollars(0):
        return no_value(evidence=[form_quote_a, form_quote_b, instr_quote])
    return value(total_additions, evidence=[form_quote_a, form_quote_b, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_23",
    type="money",
    mode="calculated",
    provides="ca_adjusted_gross_income",
)
def ca_adjusted_gross_income(context):
    line_15 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_21",
        type="money",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_22",
        type="money",
        blank="zero",
    )
    form_quote = embedded(
        "17 California adjusted gross income. Combine line 15 and line 16"
    )
    if line_15 is None:
        return no_value(evidence=[form_quote])
    return value(line_15 + line_16, evidence=[form_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_24",
    type="money",
    mode="calculated",
    provides="deductions",
)
def california_itemized_or_standard_deduction(context):
    single_box = field(
        context,
        "ca.source_documents.2025_540.page_1.field_36",
        type="choice",
    )
    joint_box = field(
        context,
        "ca.source_documents.2025_540.page_1.field_37",
        type="choice",
    )
    mfs_box = field(
        context,
        "ca.source_documents.2025_540.page_1.field_38",
        type="choice",
    )
    hoh_box = field(
        context,
        "ca.source_documents.2025_540.page_1.field_40",
        type="choice",
    )
    qss_box = field(
        context,
        "ca.source_documents.2025_540.page_1.field_41",
        type="choice",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_540.page_1.field_44",
        type="boolean",
    )

    form_quote = embedded(
        "Line 18. Enter the larger of your California itemized deductions from Schedule CA (540), Part Two, line 30, or Your California standard deduction shown for your filing status. California standard deduction is $5,706 for filing single, or for married or R D P filing separately. California standard deduction is $11,412 for filing married or R D P filing jointly, or for Head of household, or for Qualifying surviving spouse or R D P. If married or R D P filing separately or the box on line 6 is checked, STOP. See instructions."
    )
    general_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Decide whether to itemize your charitable contributions, medical expenses,\n"
        "mortgage interest paid, taxes, etc., or take the standard deduction. Your California\n"
        "income tax will be less if you take the larger of:\n\n"
        "Your California itemized deductions.\n"
        "Your California standard deduction.",
    )
    mfs_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "If married/or an RDP and \ufb01ling separate tax returns, you and your spouse/RDP must\n"
        "either both itemize your deductions (even if the itemized deductions of one\n"
        "spouse/RDP are less than the standard deduction) or both take the standard\n"
        "deduction.",
    )
    itemized_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Itemized deductions \u2013 Figure your California itemized deductions by completing\n"
        "Schedule CA (540), Part II, line 1 through line 30. Enter the result on Form 540, line\n"
        "18.",
    )
    std_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "Standard deduction \u2013 Find your standard deduction on the California Standard\n"
        "Deduction Chart for Most People. If you checked the box on Form 540, line 6, use\n"
        "the California Standard Deduction Worksheet for Dependents.",
    )
    dep_general_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0024",
        "If someone else can claim you as a dependent, you may claim the greater of the\n"
        "standard deduction or your itemized deductions. To \ufb01gure your standard deduction,\n"
        "use the California Standard Deduction Worksheet for Dependents.",
    )
    chart_note = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0025",
        "Do not use this chart if your parent, or someone else, can claim you (or your\n"
        "spouse/RDP) as a dependent on their tax return.",
    )
    dep_worksheet_rule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0026",
        "1. Enter your earned income from line 2 of the \u201cStandard Deduction Worksheet\n"
        "for Dependents\" in the instructions for federal Form 1040 or 1040-SR.\n"
        "2. Minimum standard deduction: $1,350.00.\n"
        "3. Enter the larger of line 1 or line 2 here.\n"
        "4. Enter the amount shown for your \ufb01ling status:\n"
        "Single or married/RDP \ufb01ling separately, enter $5,706.\n"
        "Married/RDP \ufb01ling jointly, head of household, or qualifying surviving\n"
        "spouse/RDP, enter $11,412.\n"
        "5. Standard deduction. Enter the smaller of line 3 or line 4 here and on Form\n"
        "540, line 18.",
    )

    is_mfs = mfs_box == "married_filing_separately"
    if single_box == "single":
        chart_key = "1 \u2013 Single"
    elif joint_box == "married_filing_jointly":
        chart_key = "2 \u2013 Married/RDP \ufb01ling jointly"
    elif is_mfs:
        chart_key = "3 \u2013 Married/RDP \ufb01ling separately"
    elif hoh_box == "head_of_household":
        chart_key = "4 \u2013 Head of household"
    elif qss_box == "qualifying_surviving_spouse":
        chart_key = "5 \u2013 Qualifying surviving spouse/RDP"
    else:
        return no_value(evidence=[form_quote, general_rule, std_rule])

    if is_mfs:
        spouse_itemizes = fact(
            context,
            "spouse_itemizes_deductions",
            type="boolean",
            label="Does your spouse/RDP itemize deductions on a separate return?",
        )
        if spouse_itemizes:
            mfs_itemized = semantic_value(
                context,
                "itemized_deductions_after_agi_limitation",
                type="money",
                blank="zero",
            )
            return value(
                mfs_itemized,
                evidence=[form_quote, mfs_rule, itemized_rule],
            )

    chart_std_deduction = lookup(
        context,
        "ca.form540.standard_deduction_chart",
        keys=[chart_key],
        type="money",
        column="standard_deduction",
    )
    if chart_std_deduction is None:
        return no_value(evidence=[form_quote, std_rule, chart_note])

    if line_6:
        dep_earned_income = fact(
            context,
            "dependent_standard_deduction_earned_income",
            type="money",
            label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2",
            description="Enter your earned income from line 2 of the Standard Deduction Worksheet for Dependents in the instructions for federal Form 1040 or 1040-SR.",
        )
        if dep_earned_income is None:
            wages_fallback = fact(
                context,
                "wages_salaries_tips",
                type="money",
                label="Wages, salaries, tips, etc.",
            )
            if wages_fallback is not None:
                dep_earned_income = wages_fallback + dollars(450)
        dep_line_1 = (
            round_dollars(dep_earned_income)
            if dep_earned_income is not None
            else dollars(0)
        )
        dep_line_2 = dollars(1350)
        dep_line_3 = max(dep_line_1, dep_line_2)
        dep_line_4 = chart_std_deduction
        std_deduction = min(dep_line_3, dep_line_4)
        std_evidence = dep_worksheet_rule
    else:
        std_deduction = chart_std_deduction
        std_evidence = std_rule

    itemized_29 = semantic_value(
        context,
        "itemized_deductions_after_agi_limitation",
        type="money",
    )
    if is_mfs:
        if itemized_29 is not None and itemized_29 > std_deduction:
            return value(
                itemized_29,
                evidence=[form_quote, mfs_rule, itemized_rule],
            )
        return value(
            std_deduction,
            evidence=[form_quote, mfs_rule, std_evidence, chart_note],
        )
    sched_ca_30 = semantic_value(
        context,
        "deduction_larger_of_itemized_or_standard",
        type="money",
        blank="zero",
    )

    if line_6:
        itemized_deductions = (
            itemized_29 if itemized_29 is not None else sched_ca_30
        )
        return value(
            max(itemized_deductions, std_deduction),
            evidence=[
                form_quote,
                general_rule,
                dep_general_rule,
                std_evidence,
                itemized_rule,
            ],
        )

    itemized_29_val = itemized_29 if itemized_29 is not None else dollars(0)
    itemized_deductions = max(sched_ca_30, itemized_29_val)
    return value(
        max(itemized_deductions, std_deduction),
        evidence=[form_quote, general_rule, std_evidence, itemized_rule],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_25",
    type="money",
    mode="calculated",
    provides="ca_taxable_income",
)
def ca_taxable_income(context):
    line_17 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_23",
        type="money",
    )
    line_18 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_24",
        type="money",
        blank="zero",
    )
    form_quote = embedded(
        "19 Subtract line 18 from line 17. This is your taxable income.\n"
        "If less than zero, enter -0-"
    )
    ccf_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0027",
        "Capital Construction Fund (CCF) \u2013 If you claim a deduction on your federal Form\n"
        "1040 or 1040-SR, line 15 for the contribution made to a CCF set up under the\n"
        "federal Merchant Marine Act of 1936, reduce the amount you would otherwise\n"
        "enter on line 19 by the amount of the deduction. Next to line 19, write \u201cCCF\u201d and the\n"
        "amount of the deduction.",
    )
    if line_17 is None:
        return no_value(evidence=[form_quote])
    ccf_deduction_raw = fact(
        context,
        "capital_construction_fund_deduction",
        type="money",
        label="Capital Construction Fund (CCF) deduction (federal Form 1040 or 1040-SR, line 15)",
        description="Optional deduction claimed on federal Form 1040 or 1040-SR, line 15 for contributions made to a Capital Construction Fund (CCF) set up under the federal Merchant Marine Act of 1936.",
    )
    ccf_deduction = (
        ccf_deduction_raw if ccf_deduction_raw is not None else dollars(0)
    )
    taxable_income = max(dollars(0), line_17 - line_18 - ccf_deduction)
    return value(taxable_income, evidence=[form_quote, ccf_instr])

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_26",
    type="boolean",
    mode="calculated",
    provides="tax_from_tax_table",
)
def tax_from_tax_table_box(context):
    line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
    child_tax = semantic_value(context, "child_tax", type="money")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "If your taxable income on line 19 is $100,000 or less, use the tax",
    )
    form_text = embedded("Tax. Line 31. Tax.  Check the box if tax is from tax table.")
    if child_tax is not None:
        return no_value(evidence=[form_text, source])
    if line_19 is None:
        return no_value(evidence=[form_text, source])
    if line_19 <= dollars(100000):
        return value(boolean(True), evidence=[form_text, source])
    return no_value(evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_27",
    type="boolean",
    mode="calculated",
    provides="tax_from_tax_rate_schedule",
)
def tax_from_tax_rate_schedule_box(context):
    line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
    child_tax = semantic_value(context, "child_tax", type="money")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "If your taxable income on line 19 is over $100,000, use\nthe tax rate schedule for your \ufb01ling status.",
    )
    form_text = embedded("Line 31. Tax.  Check the box if tax is from Tax Rate Schedule.")
    if child_tax is not None:
        return no_value(evidence=[form_text, source])
    if line_19 is None:
        return no_value(evidence=[form_text, source])
    if line_19 > dollars(100000):
        return value(boolean(True), evidence=[form_text, source])
    return no_value(evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_28",
    type="boolean",
    mode="calculated",
    provides="tax_from_ftb_3800",
)
def tax_from_ftb_3800_box(context):
    child_tax = semantic_value(context, "child_tax", type="money")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "Attach\nform FTB 3800 to the child\u2019s Form 540.",
    )
    form_text = embedded("Line 31. Tax. Check the box if tax is from FTB 3800.")
    if child_tax is not None:
        return value(boolean(True), evidence=[form_text, source])
    return no_value(evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_29",
    type="boolean",
    mode="calculated",
    provides="tax_from_ftb_3803",
)
def tax_from_ftb_3803_box(context):
    ftb_3803_tax = semantic_value(context, "tax_on_child_investment_income", type="money")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "Attach form(s) FTB 3803\nto your tax return.",
    )
    form_text = embedded("Line 31. Tax.  Check the box if tax is from FTB 3803.")
    if ftb_3803_tax is not None:
        return value(boolean(True), evidence=[form_text, source])
    return no_value(evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_30",
    type="money",
    mode="calculated",
    provides="tax",
)
def line_31_tax(context):
    line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
    box_1 = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    box_2 = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice")
    box_3 = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    box_4 = field(context, "ca.source_documents.2025_540.page_1.field_40", type="choice")
    box_5 = field(context, "ca.source_documents.2025_540.page_1.field_41", type="choice")
    child_tax = semantic_value(context, "child_tax", type="money")
    ftb_3803_tax = semantic_value(context, "tax_on_child_investment_income", type="money")

    form_text = embedded("31 Tax. Check the box if from:")
    src_correct = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "When \ufb01guring your tax, use the correct \ufb01ling status and taxable income amount.",
    )
    src_3800 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "Generally, use form FTB 3800, Tax Computation for Certain\nChildren with Unearned Income, to \ufb01gure the tax on a separate Form 540 for\nyour child",
    )
    src_table = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "If your taxable income on line 19 is $100,000 or less, use the tax",
    )
    src_schedule = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "If your taxable income on line 19 is over $100,000, use\nthe tax rate schedule for your \ufb01ling status.",
    )
    src_steps = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0099",
        "They subtract the amount at the beginning of their range from their taxable income.",
    )
    src_steps_3 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0099",
        "They multiply the result from Step 2 by the percentage for their range.",
    )
    src_steps_4 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0099",
        "add it to the\ntax amount for their income range.",
    )
    src_3803 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "Add the amount of tax, if any, from each\nform FTB 3803, line 9, to the amount of your tax from the tax table or tax rate\nschedules and enter the result on Form 540, line 31.",
    )

    if child_tax is not None:
        return value(child_tax, evidence=[form_text, src_3800])

    if box_1 is not None:
        key = "single"
        alt_key = "single"
    elif box_2 is not None:
        key = "married_rdp_filing_jointly"
        alt_key = "married_filing_jointly"
    elif box_3 is not None:
        key = "married_rdp_filing_separately"
        alt_key = "married_filing_separately"
    elif box_4 is not None:
        key = "head_of_household"
        alt_key = "head_of_household"
    elif box_5 is not None:
        key = "qualifying_surviving_spouse_rdp"
        alt_key = "qualifying_surviving_spouse"
    else:
        return no_value(evidence=[form_text, src_correct])

    if line_19 is None:
        return no_value(evidence=[form_text, src_correct])

    extra = dollars(0)
    if ftb_3803_tax is not None:
        extra = ftb_3803_tax

    if line_19 < dollars(1):
        return value(dollars(0) + extra, evidence=[form_text, src_correct, src_3803])

    if line_19 <= dollars(100000):
        table_tax = lookup(
            context,
            "ca.form540.tax_table",
            keys=[key, line_19],
            type="money",
            column="tax",
        )
        if table_tax is None:
            table_tax = lookup(
                context,
                "ca.form540.tax_table",
                keys=[alt_key, line_19],
                type="money",
                column="tax",
            )
        if table_tax is None:
            return no_value(evidence=[form_text, src_table])
        return value(table_tax + extra, evidence=[form_text, src_correct, src_table, src_3803])

    base_tax = lookup(
        context,
        "ca.form540.tax_rate_schedules",
        keys=[key, line_19],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "ca.form540.tax_rate_schedules",
        keys=[key, line_19],
        type="rate",
        column="rate",
    )
    amount_over = lookup(
        context,
        "ca.form540.tax_rate_schedules",
        keys=[key, line_19],
        type="money",
        column="amount_over",
    )
    if base_tax is None or rate is None or amount_over is None:
        return no_value(evidence=[form_text, src_schedule])
    schedule_tax = round_dollars(base_tax + round_cents((line_19 - amount_over) * rate))
    return value(
        schedule_tax + extra,
        evidence=[form_text, src_correct, src_schedule, src_steps, src_steps_3, src_steps_4, src_3803],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_31",
    type="money",
    mode="calculated",
    provides="exemption_credits",
)
def line_32_exemption_credits(context):
    form_text = embedded(
        "32 Exemption credits. Enter the amount from line 11. If your federal AGI is more than"
    )
    src_limit = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "Exemption credits reduce your tax. If your federal AGI on line 13 is more than the\namount shown below for your \ufb01ling status, your credits will be limited.",
    )
    src_yes = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0028",
        "Complete the AGI Limitation Worksheet that follows.",
    )
    src_c = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0029",
        "c. Subtract line b from line a.",
    )
    src_d = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0029",
        "d. Divide line c by $2,500 ($1,250 if married/RDP \ufb01ling separately). If the result is",
    )
    src_e = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0029",
        "e. Multiply line d by $6.",
    )
    src_i = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0029",
        "i. Subtract line g from line h. If zero or less, enter -0-.",
    )
    src_m = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0029",
        "m. Subtract line k from line l. If zero or less, enter -0-.",
    )
    src_n = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0029",
        "n. Add line i and line m. Enter the result here and on Form 540, line 32.",
    )

    line_11 = field(context, "ca.source_documents.2025_540.page_2.field_17", type="money")
    if line_11 is None:
        return no_value(evidence=[form_text])

    line_13 = field(context, "ca.source_documents.2025_540.page_2.field_19", type="money")

    box_1 = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    box_2 = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice")
    box_3 = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    box_4 = field(context, "ca.source_documents.2025_540.page_1.field_40", type="choice")
    box_5 = field(context, "ca.source_documents.2025_540.page_1.field_41", type="choice")
    if box_1 is not None:
        status_key = "single"
    elif box_2 is not None:
        status_key = "married_filing_jointly"
    elif box_3 is not None:
        status_key = "married_filing_separately"
    elif box_4 is not None:
        status_key = "head_of_household"
    elif box_5 is not None:
        status_key = "qualifying_surviving_spouse"
    else:
        return value(line_11, evidence=[form_text])

    threshold = lookup(
        context,
        "ca.form540.exemption_credit_agi_limitation",
        keys=[status_key],
        type="money",
        column="agi_threshold",
    )
    if line_13 is None or threshold is None or line_13 <= threshold:
        return value(line_11, evidence=[form_text, src_limit])

    # AGI Limitation Worksheet
    line_c = line_13 - threshold
    if status_key == "married_filing_separately":
        line_d = round_up_dollars(line_c / 1250)
    else:
        line_d = round_up_dollars(line_c / 2500)
    line_e = line_d * 6

    count_7 = field(context, "ca.source_documents.2025_540.page_1.field_45", type="whole_number", blank="zero")
    count_8 = field(context, "ca.source_documents.2025_540.page_1.field_47", type="whole_number", blank="zero")
    count_9 = field(context, "ca.source_documents.2025_540.page_1.field_49", type="whole_number", blank="zero")
    line_f = count_7 + count_8 + count_9
    line_g = line_e * line_f

    amt_7 = field(context, "ca.source_documents.2025_540.page_1.field_46", type="money", blank="zero")
    amt_8 = field(context, "ca.source_documents.2025_540.page_1.field_48", type="money", blank="zero")
    amt_9 = field(context, "ca.source_documents.2025_540.page_1.field_50", type="money", blank="zero")
    line_h = amt_7 + amt_8 + amt_9
    line_i = max(dollars(0), line_h - line_g)

    line_j = field(context, "ca.source_documents.2025_540.page_2.field_15", type="whole_number", blank="zero")
    line_k = line_e * line_j
    line_l = field(context, "ca.source_documents.2025_540.page_2.field_16", type="money", blank="zero")
    line_m = max(dollars(0), line_l - line_k)

    line_n = line_i + line_m
    return value(
        line_n,
        evidence=[form_text, src_limit, src_yes, src_c, src_d, src_e, src_i, src_m, src_n],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_32",
    type="money",
    mode="calculated",
    provides="tax_less_exemption_credits",
)
def line_33_tax_less_exemption_credits(context):
    line_31 = field(context, "ca.source_documents.2025_540.page_2.field_30", type="money")
    line_32 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_31",
        type="money",
        blank="zero",
    )
    source = embedded("33 Subtract line 32 from line 31. If less than zero, enter -0-")
    if line_31 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), line_31 - line_32), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_33",
    type="boolean",
    mode="calculated",
    provides="tax_from_schedule_g1",
)
def line_34_schedule_g1_box(context):
    form_text = embedded("Schedule G-1")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0030",
        "Attach Schedule G-1\nto your tax return.",
    )
    total_g1 = semantic_value(context, "total_tax_on_lump_sum_distribution", type="money")
    cap_gain = semantic_value(context, "capital_gain_tax_elected", type="money")
    has_g1 = (total_g1 is not None and total_g1 != dollars(0)) or (
        cap_gain is not None and cap_gain != dollars(0)
    )
    if has_g1:
        return value(boolean(True), evidence=[form_text, source])
    return value(boolean(False), evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_34",
    type="boolean",
    mode="calculated",
    provides="tax_from_ftb_5870a",
)
def line_34_ftb_5870a_box(context):
    form_text = embedded("FTB 5870A")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0030",
        "Attach form FTB 5870A to your tax return.",
    )
    p1 = semantic_value(context, "ca.form5870a.part_1.line_26", type="money")
    p2a = semantic_value(context, "ca.form5870a.part_2.section_a.line_14", type="money")
    p2b = semantic_value(context, "ca.form5870a.part_2.section_b.line_16", type="money")
    has_5870a = (
        (p1 is not None and p1 != dollars(0))
        or (p2a is not None and p2a != dollars(0))
        or (p2b is not None and p2b != dollars(0))
    )
    if has_5870a:
        return value(boolean(True), evidence=[form_text, source])
    return value(boolean(False), evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_35",
    type="money",
    mode="calculated",
    provides="additional_tax",
)
def line_34_additional_tax(context):
    form_text = embedded("34 Tax. See instructions. Check the box if from:")
    source = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0030",
        "Line 34 – Tax from Schedule G-1 and Form FTB",
    )
    total_g1 = semantic_value(context, "total_tax_on_lump_sum_distribution", type="money")
    if total_g1 is None:
        total_g1 = semantic_value(context, "capital_gain_tax_elected", type="money")
    p1 = semantic_value(context, "ca.form5870a.part_1.line_26", type="money")
    p2a = semantic_value(context, "ca.form5870a.part_2.section_a.line_14", type="money")
    p2b = semantic_value(context, "ca.form5870a.part_2.section_b.line_16", type="money")
    if total_g1 is None and p1 is None and p2a is None and p2b is None:
        return no_value(evidence=[form_text, source])
    total = dollars(0)
    if total_g1 is not None:
        total = total + total_g1
    if p1 is not None:
        total = total + p1
    if p2a is not None:
        total = total + p2a
    if p2b is not None:
        total = total + p2b
    return value(total, evidence=[form_text, source])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_36",
    type="money",
    mode="calculated",
    provides="tax_plus_additional_tax",
)
def line_35_tax_plus_additional_tax(context):
    line_33 = field(context, "ca.source_documents.2025_540.page_2.field_32", type="money")
    line_34 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_35",
        type="money",
        blank="zero",
    )
    source = embedded("35 Add line 33 and line 34.")
    if line_33 is None:
        return no_value(evidence=[source])
    return value(line_33 + line_34, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_2.field_37",
    type="money",
    mode="calculated",
    provides="form540.child_and_dependent_care_credit",
)
def line_40_child_and_dependent_care_credit(context):
    form_text = embedded(
        "40 Nonrefundable Child and Dependent Care Expenses Credit. See instructions."
    )
    instr_text = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0035",
        "To claim this credit, your federal\n"
        "AGI must be $100,000 or less and you must complete and attach form FTB 3506,\n"
        "Child and Dependent Care Expenses Credit.",
    )
    sched_p_credit = semantic_value(
        context,
        "child_and_dependent_care_expenses_credit_used",
        type="money",
    )
    if sched_p_credit is not None:
        return value(sched_p_credit, evidence=[form_text, instr_text])
    ftb_3506_credit = semantic_value(
        context,
        "child_and_dependent_care_credit",
        type="money",
    )
    if ftb_3506_credit is None or not election(context, "claim_child_and_dependent_care_credit", label="Claim California child and dependent care expenses credit"):
        return no_value(evidence=[form_text, instr_text])
    return value(ftb_3506_credit, evidence=[form_text, instr_text])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_38",
    type="text",
    mode="calculated",
    provides="special_credit.name.credit_1",
)
def line_43_special_credit_name(context):
    form_text = embedded("Enter credit name")
    instr_43_45 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "A code identi\ufb01es each credit. To claim only one or two credits, enter the credit\n"
        "name, code, and amount of the credit on line 43 and line 44.\n\n"
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    instr_jchoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\n"
        "RDP, you lived apart from your spouse/RDP for all of 2025 and you used the\n"
        "married/RDP \ufb01ling separately \ufb01ling status); and if you furnished more than one-half\n"
        "the household expenses for your home that also served as the main home of your\n"
        "child, step-child, or grandchild for at least 146 days but not more than 219 days of\n"
        "the taxable year.",
    )
    instr_jchoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "1. Enter the amount from Form 540, line 35.\n"
        "2. Credit percentage \u2013 30%: .30\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $610, whichever is less.",
    )
    instr_dep_parent = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0038",
        "Claim this credit only if all of the following apply:\n\n"
        "You were married/or an RDP at the end of 2025 and you used the married/RDP\n"
        "\ufb01ling separately \ufb01ling status.\n"
        "Your spouse/RDP was not a member of your household during the last six\n"
        "months of the year.\n"
        "You furnished over one-half the household expenses for your dependent\n"
        "mother\u2019s or father\u2019s home, whether or not she or he lived in your home.\n\n"
        "To \ufb01gure the amount of this credit, use the worksheet for the Credit for Joint\n"
        "Custody Head of Household within this line instructions.",
    )
    instr_senior_hoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.\n"
        "Quali\ufb01ed as a head of household in 2023 or 2024 by providing a household for\n"
        "a qualifying individual who died during 2023 or 2024.\n"
        "Did not have AGI over $98,652 for 2025.",
    )
    instr_senior_hoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "1. Enter the amount from Form 540, line 19.\n"
        "2. Credit percentage \u2013 2%: .02\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $1,860, whichever is less.",
    )
    instr_adoption = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "For the year in which an adoption decree or an order of adoption is entered (e.g.,\n"
        "adoption is \ufb01nal), claim a credit for 50% of the cost of adopting a child who was\n"
        "both:\n\n"
        "A citizen or legal resident of the United States.\n"
        "In the custody of a California public agency or a California political\n"
        "subdivision.",
    )
    instr_adoption_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "1. Enter qualifying costs for the child.\n"
        "2. Credit percentage \u2013 50%: .50\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Do not enter more than $2,500.",
    )

    line_45 = field(context, "ca.source_documents.2025_540.page_3.field_3", type="money")
    if line_45 is not None and line_45 > dollars(0):
        return no_value(evidence=[form_text, instr_43_45])

    sp_4b = semantic_value(context, "prison_inmate_labor_credit_used", type="money")
    if sp_4b is not None and sp_4b > dollars(0):
        return value(text("Prison inmate labor"), evidence=[form_text, instr_43_45])

    sp_6b = semantic_value(context, "excess_tax_carryover_credit_line_6_used", type="money")
    if sp_6b is not None and sp_6b > dollars(0):
        name_6 = fact(
            context,
            "excess_tax_carryover_credit_line_6_name",
            type="text",
            label="Schedule P (540), Part III, line 6 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 6.",
        )
        if name_6 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_6, evidence=[form_text, instr_43_45])

    sp_7b = semantic_value(context, "excess_tax_carryover_credit_line_7_used", type="money")
    if sp_7b is not None and sp_7b > dollars(0):
        name_7 = fact(
            context,
            "excess_tax_carryover_credit_line_7_name",
            type="text",
            label="Schedule P (540), Part III, line 7 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 7.",
        )
        if name_7 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_7, evidence=[form_text, instr_43_45])

    sp_8b = semantic_value(context, "excess_tax_carryover_credit_line_8_used", type="money")
    if sp_8b is not None and sp_8b > dollars(0):
        name_8 = fact(
            context,
            "excess_tax_carryover_credit_line_8_name",
            type="text",
            label="Schedule P (540), Part III, line 8 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 8.",
        )
        if name_8 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_8, evidence=[form_text, instr_43_45])

    sp_9b = semantic_value(context, "excess_tax_carryover_credit_line_9_used", type="money")
    if sp_9b is not None and sp_9b > dollars(0):
        name_9 = fact(
            context,
            "excess_tax_carryover_credit_line_9_name",
            type="text",
            label="Schedule P (540), Part III, line 9 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 9.",
        )
        if name_9 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_9, evidence=[form_text, instr_43_45])

    sp_10b = semantic_value(context, "prior_year_alternative_minimum_tax_credit_used", type="money")
    if sp_10b is not None and sp_10b > dollars(0):
        return value(text("Prior year alternative minimum tax"), evidence=[form_text, instr_43_45])

    sp_12b = semantic_value(context, "joint_custody_head_of_household_credit_used", type="money")
    if sp_12b is not None and sp_12b > dollars(0):
        return value(text("Joint custody head of household"), evidence=[form_text, instr_43_45])

    sp_13b = semantic_value(context, "dependent_parent_credit_used", type="money")
    if sp_13b is not None and sp_13b > dollars(0):
        return value(text("Dependent parent"), evidence=[form_text, instr_43_45])

    sp_14b = semantic_value(context, "senior_head_of_household_credit_used", type="money")
    if sp_14b is not None and sp_14b > dollars(0):
        return value(text("Senior head of household"), evidence=[form_text, instr_43_45])

    sp_16b = semantic_value(context, "net_tax_carryover_credit_line_16_used", type="money")
    if sp_16b is not None and sp_16b > dollars(0):
        name_16 = fact(
            context,
            "net_tax_carryover_credit_line_16_name",
            type="text",
            label="Schedule P (540), Part III, line 16 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 16.",
        )
        if name_16 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_16, evidence=[form_text, instr_43_45])

    sp_17b = semantic_value(context, "net_tax_carryover_credit_line_17_used", type="money")
    if sp_17b is not None and sp_17b > dollars(0):
        name_17 = fact(
            context,
            "net_tax_carryover_credit_line_17_name",
            type="text",
            label="Schedule P (540), Part III, line 17 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 17.",
        )
        if name_17 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_17, evidence=[form_text, instr_43_45])

    sp_18b = semantic_value(context, "net_tax_carryover_credit_line_18_used", type="money")
    if sp_18b is not None and sp_18b > dollars(0):
        name_18 = fact(
            context,
            "net_tax_carryover_credit_line_18_name",
            type="text",
            label="Schedule P (540), Part III, line 18 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 18.",
        )
        if name_18 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_18, evidence=[form_text, instr_43_45])

    sp_19b = semantic_value(context, "net_tax_carryover_credit_line_19_used", type="money")
    if sp_19b is not None and sp_19b > dollars(0):
        name_19 = fact(
            context,
            "net_tax_carryover_credit_line_19_name",
            type="text",
            label="Schedule P (540), Part III, line 19 credit name",
            description="Credit name entered on Schedule P (540), Part III, line 19.",
        )
        if name_19 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(name_19, evidence=[form_text, instr_43_45])

    sp_20b = semantic_value(context, "other_state_tax_credit_used", type="money")
    if sp_20b is not None and sp_20b > dollars(0):
        return value(text("Other State Tax"), evidence=[form_text, instr_43_45])

    sp_21b = semantic_value(context, "pass_through_entity_elective_tax_credit_used", type="money")
    if sp_21b is not None and sp_21b > dollars(0):
        return value(text("Pass-Through Entity Elective Tax"), evidence=[form_text, instr_43_45])

    if sp_20b is None:
        sched_s_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
        )
        if sched_s_credit is not None and sched_s_credit > dollars(0):
            return value(text("Other State Tax"), evidence=[form_text, instr_43_45])

    if sp_21b is None:
        pte_credit = semantic_value(
            context,
            "credit_claimed_current_year",
            type="money",
        )
        if pte_credit is not None and pte_credit > dollars(0):
            return value(text("Pass-Through Entity Elective Tax"), evidence=[form_text, instr_43_45])

    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    is_single = single_box == "single"
    is_mfs = mfs_box == "married_filing_separately"
    line_35 = field(context, "ca.source_documents.2025_540.page_2.field_36", type="money")

    lived_apart_all_year = False
    if is_mfs and line_35 is not None and line_35 > dollars(0) and (sp_12b is None or sp_13b is None):
        lived_apart_val = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
        )
        lived_apart_all_year = lived_apart_val is True

    if sp_12b is None and line_35 is not None and line_35 > dollars(0):
        if is_single or (is_mfs and lived_apart_all_year):
            jchoh_custody = fact(
                context,
                "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
                type="boolean",
                label="Did you furnish over half the household expenses for a child, stepchild, or grandchild under a custody decree or written separation agreement?",
                description="Answer Yes if you furnished more than one-half of the household expenses for your home that served as the main home of your child, stepchild, or grandchild under a decree of dissolution/legal separation or written agreement between the parents where proceedings have been initiated (and if the child is married/RDP, you are entitled to claim a dependent exemption credit for the child).",
            )
            if jchoh_custody:
                jchoh_days = fact(
                    context,
                    "joint_custody_hoh_days_in_home",
                    type="whole_number",
                    label="Number of days the qualifying child, stepchild, or grandchild lived in your home in 2025",
                    description="Must be at least 146 days and not more than 219 days to qualify for the Joint Custody Head of Household credit (Code 170).",
                )
                if jchoh_days is not None and jchoh_days >= 146 and jchoh_days <= 219:
                    jchoh_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                    if jchoh_credit > dollars(0):
                        return value(
                            text("Joint custody head of household"),
                            evidence=[form_text, instr_43_45, instr_jchoh, instr_jchoh_ws],
                        )

    if sp_13b is None and is_mfs and line_35 is not None and line_35 > dollars(0):
        spouse_not_in_home_last_6m = lived_apart_all_year
        if not spouse_not_in_home_last_6m:
            not_last_6m_val = fact(
                context,
                "spouse_not_member_of_household_last_six_months",
                type="boolean",
                label="Was your spouse/RDP not a member of your household during the last 6 months of 2025?",
            )
            spouse_not_in_home_last_6m = not_last_6m_val is True
        if spouse_not_in_home_last_6m:
            dep_parent_home = fact(
                context,
                "furnished_over_half_dependent_parent_home",
                type="boolean",
                label="Did you furnish over one-half the household expenses for your dependent mother's or father's home in 2025?",
                description="Applies whether or not your dependent mother or father lived in your home.",
            )
            if dep_parent_home:
                dep_parent_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                if dep_parent_credit > dollars(0):
                    return value(
                        text("Dependent parent"),
                        evidence=[form_text, instr_43_45, instr_dep_parent, instr_jchoh_ws],
                    )

    if sp_14b is None:
        taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
        is_mfj_shoh = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice") == "married_filing_jointly"
        spouse_dob = field(context, "ca.source_documents.2025_540.page_1.field_25", type="date") if is_mfj_shoh else None
        senior_65_ok = (taxpayer_dob is not None and taxpayer_dob <= date("1961-01-01")) or (
            is_mfj_shoh and spouse_dob is not None and spouse_dob <= date("1961-01-01")
        )
        line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")
        line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
        if (
            senior_65_ok
            and line_17 is not None
            and line_17 <= dollars(98652)
            and line_19 is not None
            and line_19 > dollars(0)
        ):
            senior_hoh_eligible = fact(
                context,
                "qualified_hoh_2023_or_2024_deceased_qualifying_person",
                type="boolean",
                label="Did you qualify as Head of Household in 2023 or 2024 for a qualifying individual who died in 2023 or 2024?",
            )
            if senior_hoh_eligible:
                senior_hoh_credit = min(round_dollars(line_19 * 0.02), dollars(1860))
                if senior_hoh_credit > dollars(0):
                    return value(
                        text("Senior head of household"),
                        evidence=[form_text, instr_43_45, instr_senior_hoh, instr_senior_hoh_ws],
                    )

    code_197_on_sched_p = False
    if sp_16b is not None:
        sp_c16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="Schedule P (540), Part III, line 16 credit code")
        if sp_c16 == "197" or sp_c16 is None:
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_17b is not None:
        sp_c17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="Schedule P (540), Part III, line 17 credit code")
        if sp_c17 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_18b is not None:
        sp_c18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="Schedule P (540), Part III, line 18 credit code")
        if sp_c18 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_19b is not None:
        sp_c19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="Schedule P (540), Part III, line 19 credit code")
        if sp_c19 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            description="Answer Yes only if the adoption became final in 2025 and the minor child was both a U.S. citizen or legal resident and in the custody of a California public agency or California political subdivision.",
        )
        if has_adoption:
            adoption_credit = dollars(0)
            cost_1 = fact(
                context,
                "child_adoption_qualifying_costs.child_1",
                type="money",
                label="Qualifying adoption costs for adopted child 1",
                description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses (including prior unsuccessful attempts).",
            )
            if cost_1 is not None and cost_1 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(cost_1 * 0.50), dollars(2500))
            has_second_adoption = fact(
                context,
                "has_second_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Did you have a second qualifying child adoption finalized in 2025?",
            )
            if has_second_adoption:
                cost_2 = fact(
                    context,
                    "child_adoption_qualifying_costs.child_2",
                    type="money",
                    label="Qualifying adoption costs for adopted child 2",
                    description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses for the second adopted child.",
                )
                if cost_2 is not None and cost_2 > dollars(0):
                    adoption_credit = adoption_credit + min(round_dollars(cost_2 * 0.50), dollars(2500))
                has_more_adoptions = fact(
                    context,
                    "has_additional_qualifying_ca_child_adoptions_2025",
                    type="boolean",
                    label="Did you have additional qualifying child adoptions finalized in 2025 beyond the second child?",
                )
                if has_more_adoptions:
                    extra_adoption_credit = fact(
                        context,
                        "child_adoption_additional_children_credit",
                        type="money",
                        label="Total Child Adoption Costs Credit for additional adopted children beyond the second child, from separate Form 540 Child Adoption Costs worksheets",
                        description="Sum of 50% of qualifying adoption costs (capped at $2,500 per minor child) figured on separate worksheets for each qualifying adopted child beyond the second.",
                    )
                    if extra_adoption_credit is not None and extra_adoption_credit > dollars(0):
                        adoption_credit = adoption_credit + extra_adoption_credit
            if adoption_credit > dollars(0):
                return value(
                    text("Child adoption costs"),
                    evidence=[form_text, instr_43_45, instr_adoption, instr_adoption_ws],
                )

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_a", type="text", label="Repealed credit name a"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_b", type="text", label="Repealed credit name b"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_c", type="text", label="Repealed credit name c"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_d", type="text", label="Repealed credit name d"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_e", type="text", label="Repealed credit name e"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_1 = fact(context, "special_credit.amount.credit_1_from_external_form", type="money", label="Special credit.amount.credit 1 from external form")
    code_1 = fact(context, "special_credit.code.credit_1_from_external_form", type="text", label="Special credit.code.credit 1 from external form")
    if amount_1 is not None and amount_1 > dollars(0) and not (
        code_1 is not None and (
            (used_a > dollars(0) and code_1 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_1 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_1 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_1 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_1 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(fact(context, "special_credit.name.credit_1_from_external_form", type="text", label="Special credit.name.credit 1 from external form"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_2 = fact(context, "special_credit.amount.credit_2_from_external_form", type="money", label="Special credit.amount.credit 2 from external form")
    code_2 = fact(context, "special_credit.code.credit_2_from_external_form", type="text", label="Special credit.code.credit 2 from external form")
    if amount_2 is not None and amount_2 > dollars(0) and not (
        code_2 is not None and (
            (used_a > dollars(0) and code_2 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_2 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_2 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_2 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_2 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(fact(context, "special_credit.name.credit_2_from_external_form", type="text", label="Special credit.name.credit 2 from external form"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    return no_value(evidence=[form_text, instr_43_45])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_39",
    type="text",
    mode="calculated",
    provides="special_credit.code.credit_1",
)
def line_43_special_credit_code(context):
    form_text = embedded("code")
    instr_43_45 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "A code identi\ufb01es each credit. To claim only one or two credits, enter the credit\n"
        "name, code, and amount of the credit on line 43 and line 44.\n\n"
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    instr_jchoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\n"
        "RDP, you lived apart from your spouse/RDP for all of 2025 and you used the\n"
        "married/RDP \ufb01ling separately \ufb01ling status); and if you furnished more than one-half\n"
        "the household expenses for your home that also served as the main home of your\n"
        "child, step-child, or grandchild for at least 146 days but not more than 219 days of\n"
        "the taxable year.",
    )
    instr_jchoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "1. Enter the amount from Form 540, line 35.\n"
        "2. Credit percentage \u2013 30%: .30\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $610, whichever is less.",
    )
    instr_dep_parent = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0038",
        "Claim this credit only if all of the following apply:\n\n"
        "You were married/or an RDP at the end of 2025 and you used the married/RDP\n"
        "\ufb01ling separately \ufb01ling status.\n"
        "Your spouse/RDP was not a member of your household during the last six\n"
        "months of the year.\n"
        "You furnished over one-half the household expenses for your dependent\n"
        "mother\u2019s or father\u2019s home, whether or not she or he lived in your home.\n\n"
        "To \ufb01gure the amount of this credit, use the worksheet for the Credit for Joint\n"
        "Custody Head of Household within this line instructions.",
    )
    instr_senior_hoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.\n"
        "Quali\ufb01ed as a head of household in 2023 or 2024 by providing a household for\n"
        "a qualifying individual who died during 2023 or 2024.\n"
        "Did not have AGI over $98,652 for 2025.",
    )
    instr_senior_hoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "1. Enter the amount from Form 540, line 19.\n"
        "2. Credit percentage \u2013 2%: .02\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $1,860, whichever is less.",
    )
    instr_adoption = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "For the year in which an adoption decree or an order of adoption is entered (e.g.,\n"
        "adoption is \ufb01nal), claim a credit for 50% of the cost of adopting a child who was\n"
        "both:\n\n"
        "A citizen or legal resident of the United States.\n"
        "In the custody of a California public agency or a California political\n"
        "subdivision.",
    )
    instr_adoption_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "1. Enter qualifying costs for the child.\n"
        "2. Credit percentage \u2013 50%: .50\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Do not enter more than $2,500.",
    )

    line_45 = field(context, "ca.source_documents.2025_540.page_3.field_3", type="money")
    if line_45 is not None and line_45 > dollars(0):
        return no_value(evidence=[form_text, instr_43_45])

    sp_4b = semantic_value(context, "prison_inmate_labor_credit_used", type="money")
    if sp_4b is not None and sp_4b > dollars(0):
        return value(text("162"), evidence=[form_text, instr_43_45])

    sp_6b = semantic_value(context, "excess_tax_carryover_credit_line_6_used", type="money")
    if sp_6b is not None and sp_6b > dollars(0):
        code_6 = fact(
            context,
            "excess_tax_carryover_credit_line_6_code",
            type="text",
            label="Schedule P (540), Part III, line 6 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 6.",
        )
        if code_6 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_6, evidence=[form_text, instr_43_45])

    sp_7b = semantic_value(context, "excess_tax_carryover_credit_line_7_used", type="money")
    if sp_7b is not None and sp_7b > dollars(0):
        code_7 = fact(
            context,
            "excess_tax_carryover_credit_line_7_code",
            type="text",
            label="Schedule P (540), Part III, line 7 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 7.",
        )
        if code_7 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_7, evidence=[form_text, instr_43_45])

    sp_8b = semantic_value(context, "excess_tax_carryover_credit_line_8_used", type="money")
    if sp_8b is not None and sp_8b > dollars(0):
        code_8 = fact(
            context,
            "excess_tax_carryover_credit_line_8_code",
            type="text",
            label="Schedule P (540), Part III, line 8 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 8.",
        )
        if code_8 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_8, evidence=[form_text, instr_43_45])

    sp_9b = semantic_value(context, "excess_tax_carryover_credit_line_9_used", type="money")
    if sp_9b is not None and sp_9b > dollars(0):
        code_9 = fact(
            context,
            "excess_tax_carryover_credit_line_9_code",
            type="text",
            label="Schedule P (540), Part III, line 9 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 9.",
        )
        if code_9 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_9, evidence=[form_text, instr_43_45])

    sp_10b = semantic_value(context, "prior_year_alternative_minimum_tax_credit_used", type="money")
    if sp_10b is not None and sp_10b > dollars(0):
        return value(text("188"), evidence=[form_text, instr_43_45])

    sp_12b = semantic_value(context, "joint_custody_head_of_household_credit_used", type="money")
    if sp_12b is not None and sp_12b > dollars(0):
        return value(text("170"), evidence=[form_text, instr_43_45])

    sp_13b = semantic_value(context, "dependent_parent_credit_used", type="money")
    if sp_13b is not None and sp_13b > dollars(0):
        return value(text("173"), evidence=[form_text, instr_43_45])

    sp_14b = semantic_value(context, "senior_head_of_household_credit_used", type="money")
    if sp_14b is not None and sp_14b > dollars(0):
        return value(text("163"), evidence=[form_text, instr_43_45])

    sp_16b = semantic_value(context, "net_tax_carryover_credit_line_16_used", type="money")
    if sp_16b is not None and sp_16b > dollars(0):
        code_16 = fact(
            context,
            "net_tax_carryover_credit_line_16_code",
            type="text",
            label="Schedule P (540), Part III, line 16 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 16.",
        )
        if code_16 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_16, evidence=[form_text, instr_43_45])

    sp_17b = semantic_value(context, "net_tax_carryover_credit_line_17_used", type="money")
    if sp_17b is not None and sp_17b > dollars(0):
        code_17 = fact(
            context,
            "net_tax_carryover_credit_line_17_code",
            type="text",
            label="Schedule P (540), Part III, line 17 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 17.",
        )
        if code_17 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_17, evidence=[form_text, instr_43_45])

    sp_18b = semantic_value(context, "net_tax_carryover_credit_line_18_used", type="money")
    if sp_18b is not None and sp_18b > dollars(0):
        code_18 = fact(
            context,
            "net_tax_carryover_credit_line_18_code",
            type="text",
            label="Schedule P (540), Part III, line 18 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 18.",
        )
        if code_18 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_18, evidence=[form_text, instr_43_45])

    sp_19b = semantic_value(context, "net_tax_carryover_credit_line_19_used", type="money")
    if sp_19b is not None and sp_19b > dollars(0):
        code_19 = fact(
            context,
            "net_tax_carryover_credit_line_19_code",
            type="text",
            label="Schedule P (540), Part III, line 19 credit code",
            description="Credit code entered on Schedule P (540), Part III, line 19.",
        )
        if code_19 is None:
            return no_value(evidence=[form_text, instr_43_45])
        return value(code_19, evidence=[form_text, instr_43_45])

    sp_20b = semantic_value(context, "other_state_tax_credit_used", type="money")
    if sp_20b is not None and sp_20b > dollars(0):
        return value(text("187"), evidence=[form_text, instr_43_45])

    sp_21b = semantic_value(context, "pass_through_entity_elective_tax_credit_used", type="money")
    if sp_21b is not None and sp_21b > dollars(0):
        return value(text("242"), evidence=[form_text, instr_43_45])

    if sp_20b is None:
        sched_s_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
        )
        if sched_s_credit is not None and sched_s_credit > dollars(0):
            return value(text("187"), evidence=[form_text, instr_43_45])

    if sp_21b is None:
        pte_credit = semantic_value(
            context,
            "credit_claimed_current_year",
            type="money",
        )
        if pte_credit is not None and pte_credit > dollars(0):
            return value(text("242"), evidence=[form_text, instr_43_45])

    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    is_single = single_box == "single"
    is_mfs = mfs_box == "married_filing_separately"
    line_35 = field(context, "ca.source_documents.2025_540.page_2.field_36", type="money")

    lived_apart_all_year = False
    if is_mfs and line_35 is not None and line_35 > dollars(0) and (sp_12b is None or sp_13b is None):
        lived_apart_val = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
        )
        lived_apart_all_year = lived_apart_val is True

    if sp_12b is None and line_35 is not None and line_35 > dollars(0):
        if is_single or (is_mfs and lived_apart_all_year):
            jchoh_custody = fact(
                context,
                "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
                type="boolean",
                label="Did you furnish over half the household expenses for a child, stepchild, or grandchild under a custody decree or written separation agreement?",
                description="Answer Yes if you furnished more than one-half of the household expenses for your home that served as the main home of your child, stepchild, or grandchild under a decree of dissolution/legal separation or written agreement between the parents where proceedings have been initiated (and if the child is married/RDP, you are entitled to claim a dependent exemption credit for the child).",
            )
            if jchoh_custody:
                jchoh_days = fact(
                    context,
                    "joint_custody_hoh_days_in_home",
                    type="whole_number",
                    label="Number of days the qualifying child, stepchild, or grandchild lived in your home in 2025",
                    description="Must be at least 146 days and not more than 219 days to qualify for the Joint Custody Head of Household credit (Code 170).",
                )
                if jchoh_days is not None and jchoh_days >= 146 and jchoh_days <= 219:
                    jchoh_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                    if jchoh_credit > dollars(0):
                        return value(
                            text("170"),
                            evidence=[form_text, instr_43_45, instr_jchoh, instr_jchoh_ws],
                        )

    if sp_13b is None and is_mfs and line_35 is not None and line_35 > dollars(0):
        spouse_not_in_home_last_6m = lived_apart_all_year
        if not spouse_not_in_home_last_6m:
            not_last_6m_val = fact(
                context,
                "spouse_not_member_of_household_last_six_months",
                type="boolean",
                label="Was your spouse/RDP not a member of your household during the last 6 months of 2025?",
            )
            spouse_not_in_home_last_6m = not_last_6m_val is True
        if spouse_not_in_home_last_6m:
            dep_parent_home = fact(
                context,
                "furnished_over_half_dependent_parent_home",
                type="boolean",
                label="Did you furnish over one-half the household expenses for your dependent mother's or father's home in 2025?",
                description="Applies whether or not your dependent mother or father lived in your home.",
            )
            if dep_parent_home:
                dep_parent_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                if dep_parent_credit > dollars(0):
                    return value(
                        text("173"),
                        evidence=[form_text, instr_43_45, instr_dep_parent, instr_jchoh_ws],
                    )

    if sp_14b is None:
        taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
        is_mfj_shoh = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice") == "married_filing_jointly"
        spouse_dob = field(context, "ca.source_documents.2025_540.page_1.field_25", type="date") if is_mfj_shoh else None
        senior_65_ok = (taxpayer_dob is not None and taxpayer_dob <= date("1961-01-01")) or (
            is_mfj_shoh and spouse_dob is not None and spouse_dob <= date("1961-01-01")
        )
        line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")
        line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
        if (
            senior_65_ok
            and line_17 is not None
            and line_17 <= dollars(98652)
            and line_19 is not None
            and line_19 > dollars(0)
        ):
            senior_hoh_eligible = fact(
                context,
                "qualified_hoh_2023_or_2024_deceased_qualifying_person",
                type="boolean",
                label="Did you qualify as Head of Household in 2023 or 2024 for a qualifying individual who died in 2023 or 2024?",
            )
            if senior_hoh_eligible:
                senior_hoh_credit = min(round_dollars(line_19 * 0.02), dollars(1860))
                if senior_hoh_credit > dollars(0):
                    return value(
                        text("163"),
                        evidence=[form_text, instr_43_45, instr_senior_hoh, instr_senior_hoh_ws],
                    )

    code_197_on_sched_p = False
    if sp_16b is not None:
        sp_c16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="Schedule P (540), Part III, line 16 credit code")
        if sp_c16 == "197" or sp_c16 is None:
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_17b is not None:
        sp_c17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="Schedule P (540), Part III, line 17 credit code")
        if sp_c17 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_18b is not None:
        sp_c18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="Schedule P (540), Part III, line 18 credit code")
        if sp_c18 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_19b is not None:
        sp_c19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="Schedule P (540), Part III, line 19 credit code")
        if sp_c19 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            description="Answer Yes only if the adoption became final in 2025 and the minor child was both a U.S. citizen or legal resident and in the custody of a California public agency or California political subdivision.",
        )
        if has_adoption:
            adoption_credit = dollars(0)
            cost_1 = fact(
                context,
                "child_adoption_qualifying_costs.child_1",
                type="money",
                label="Qualifying adoption costs for adopted child 1",
                description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses (including prior unsuccessful attempts).",
            )
            if cost_1 is not None and cost_1 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(cost_1 * 0.50), dollars(2500))
            has_second_adoption = fact(
                context,
                "has_second_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Did you have a second qualifying child adoption finalized in 2025?",
            )
            if has_second_adoption:
                cost_2 = fact(
                    context,
                    "child_adoption_qualifying_costs.child_2",
                    type="money",
                    label="Qualifying adoption costs for adopted child 2",
                    description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses for the second adopted child.",
                )
                if cost_2 is not None and cost_2 > dollars(0):
                    adoption_credit = adoption_credit + min(round_dollars(cost_2 * 0.50), dollars(2500))
                has_more_adoptions = fact(
                    context,
                    "has_additional_qualifying_ca_child_adoptions_2025",
                    type="boolean",
                    label="Did you have additional qualifying child adoptions finalized in 2025 beyond the second child?",
                )
                if has_more_adoptions:
                    extra_adoption_credit = fact(
                        context,
                        "child_adoption_additional_children_credit",
                        type="money",
                        label="Total Child Adoption Costs Credit for additional adopted children beyond the second child, from separate Form 540 Child Adoption Costs worksheets",
                        description="Sum of 50% of qualifying adoption costs (capped at $2,500 per minor child) figured on separate worksheets for each qualifying adopted child beyond the second.",
                    )
                    if extra_adoption_credit is not None and extra_adoption_credit > dollars(0):
                        adoption_credit = adoption_credit + extra_adoption_credit
            if adoption_credit > dollars(0):
                return value(
                    text("197"),
                    evidence=[form_text, instr_43_45, instr_adoption, instr_adoption_ws],
                )

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_1 = fact(context, "special_credit.amount.credit_1_from_external_form", type="money", label="Special credit.amount.credit 1 from external form")
    code_1 = fact(context, "special_credit.code.credit_1_from_external_form", type="text", label="Special credit.code.credit 1 from external form")
    if amount_1 is not None and amount_1 > dollars(0) and not (
        code_1 is not None and (
            (used_a > dollars(0) and code_1 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_1 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_1 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_1 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_1 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(code_1, evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_2 = fact(context, "special_credit.amount.credit_2_from_external_form", type="money", label="Special credit.amount.credit 2 from external form")
    code_2 = fact(context, "special_credit.code.credit_2_from_external_form", type="text", label="Special credit.code.credit 2 from external form")
    if amount_2 is not None and amount_2 > dollars(0) and not (
        code_2 is not None and (
            (used_a > dollars(0) and code_2 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_2 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_2 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_2 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_2 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(code_2, evidence=[form_text, instr_43_45])
        needed = needed - 1
    return no_value(evidence=[form_text, instr_43_45])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_40",
    type="money",
    mode="calculated",
    provides="special_credit.amount.credit_1",
)
def line_43_special_credit_amount(context):
    form_text = embedded("and amount.")
    instr_43_45 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "A code identi\ufb01es each credit. To claim only one or two credits, enter the credit\n"
        "name, code, and amount of the credit on line 43 and line 44.\n\n"
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    instr_jchoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\n"
        "RDP, you lived apart from your spouse/RDP for all of 2025 and you used the\n"
        "married/RDP \ufb01ling separately \ufb01ling status); and if you furnished more than one-half\n"
        "the household expenses for your home that also served as the main home of your\n"
        "child, step-child, or grandchild for at least 146 days but not more than 219 days of\n"
        "the taxable year.",
    )
    instr_jchoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "1. Enter the amount from Form 540, line 35.\n"
        "2. Credit percentage \u2013 30%: .30\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $610, whichever is less.",
    )
    instr_dep_parent = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0038",
        "Claim this credit only if all of the following apply:\n\n"
        "You were married/or an RDP at the end of 2025 and you used the married/RDP\n"
        "\ufb01ling separately \ufb01ling status.\n"
        "Your spouse/RDP was not a member of your household during the last six\n"
        "months of the year.\n"
        "You furnished over one-half the household expenses for your dependent\n"
        "mother\u2019s or father\u2019s home, whether or not she or he lived in your home.\n\n"
        "To \ufb01gure the amount of this credit, use the worksheet for the Credit for Joint\n"
        "Custody Head of Household within this line instructions.",
    )
    instr_senior_hoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.\n"
        "Quali\ufb01ed as a head of household in 2023 or 2024 by providing a household for\n"
        "a qualifying individual who died during 2023 or 2024.\n"
        "Did not have AGI over $98,652 for 2025.",
    )
    instr_senior_hoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "1. Enter the amount from Form 540, line 19.\n"
        "2. Credit percentage \u2013 2%: .02\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $1,860, whichever is less.",
    )
    instr_adoption = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "For the year in which an adoption decree or an order of adoption is entered (e.g.,\n"
        "adoption is \ufb01nal), claim a credit for 50% of the cost of adopting a child who was\n"
        "both:\n\n"
        "A citizen or legal resident of the United States.\n"
        "In the custody of a California public agency or a California political\n"
        "subdivision.",
    )
    instr_adoption_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "1. Enter qualifying costs for the child.\n"
        "2. Credit percentage \u2013 50%: .50\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Do not enter more than $2,500.",
    )

    line_45 = field(context, "ca.source_documents.2025_540.page_3.field_3", type="money")
    if line_45 is not None and line_45 > dollars(0):
        return no_value(evidence=[form_text, instr_43_45])

    sp_4b = semantic_value(context, "prison_inmate_labor_credit_used", type="money")
    if sp_4b is not None and sp_4b > dollars(0):
        return value(sp_4b, evidence=[form_text, instr_43_45])

    sp_6b = semantic_value(context, "excess_tax_carryover_credit_line_6_used", type="money")
    if sp_6b is not None and sp_6b > dollars(0):
        return value(sp_6b, evidence=[form_text, instr_43_45])

    sp_7b = semantic_value(context, "excess_tax_carryover_credit_line_7_used", type="money")
    if sp_7b is not None and sp_7b > dollars(0):
        return value(sp_7b, evidence=[form_text, instr_43_45])

    sp_8b = semantic_value(context, "excess_tax_carryover_credit_line_8_used", type="money")
    if sp_8b is not None and sp_8b > dollars(0):
        return value(sp_8b, evidence=[form_text, instr_43_45])

    sp_9b = semantic_value(context, "excess_tax_carryover_credit_line_9_used", type="money")
    if sp_9b is not None and sp_9b > dollars(0):
        return value(sp_9b, evidence=[form_text, instr_43_45])

    sp_10b = semantic_value(context, "prior_year_alternative_minimum_tax_credit_used", type="money")
    if sp_10b is not None and sp_10b > dollars(0):
        return value(sp_10b, evidence=[form_text, instr_43_45])

    sp_12b = semantic_value(context, "joint_custody_head_of_household_credit_used", type="money")
    if sp_12b is not None and sp_12b > dollars(0):
        return value(sp_12b, evidence=[form_text, instr_43_45])

    sp_13b = semantic_value(context, "dependent_parent_credit_used", type="money")
    if sp_13b is not None and sp_13b > dollars(0):
        return value(sp_13b, evidence=[form_text, instr_43_45])

    sp_14b = semantic_value(context, "senior_head_of_household_credit_used", type="money")
    if sp_14b is not None and sp_14b > dollars(0):
        return value(sp_14b, evidence=[form_text, instr_43_45])

    sp_16b = semantic_value(context, "net_tax_carryover_credit_line_16_used", type="money")
    if sp_16b is not None and sp_16b > dollars(0):
        return value(sp_16b, evidence=[form_text, instr_43_45])

    sp_17b = semantic_value(context, "net_tax_carryover_credit_line_17_used", type="money")
    if sp_17b is not None and sp_17b > dollars(0):
        return value(sp_17b, evidence=[form_text, instr_43_45])

    sp_18b = semantic_value(context, "net_tax_carryover_credit_line_18_used", type="money")
    if sp_18b is not None and sp_18b > dollars(0):
        return value(sp_18b, evidence=[form_text, instr_43_45])

    sp_19b = semantic_value(context, "net_tax_carryover_credit_line_19_used", type="money")
    if sp_19b is not None and sp_19b > dollars(0):
        return value(sp_19b, evidence=[form_text, instr_43_45])

    sp_20b = semantic_value(context, "other_state_tax_credit_used", type="money")
    if sp_20b is not None and sp_20b > dollars(0):
        return value(sp_20b, evidence=[form_text, instr_43_45])

    sp_21b = semantic_value(context, "pass_through_entity_elective_tax_credit_used", type="money")
    if sp_21b is not None and sp_21b > dollars(0):
        return value(sp_21b, evidence=[form_text, instr_43_45])

    if sp_20b is None:
        sched_s_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
        )
        if sched_s_credit is not None and sched_s_credit > dollars(0):
            return value(sched_s_credit, evidence=[form_text, instr_43_45])

    if sp_21b is None:
        pte_credit = semantic_value(
            context,
            "credit_claimed_current_year",
            type="money",
        )
        if pte_credit is not None and pte_credit > dollars(0):
            return value(pte_credit, evidence=[form_text, instr_43_45])

    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    is_single = single_box == "single"
    is_mfs = mfs_box == "married_filing_separately"
    line_35 = field(context, "ca.source_documents.2025_540.page_2.field_36", type="money")

    lived_apart_all_year = False
    if is_mfs and line_35 is not None and line_35 > dollars(0) and (sp_12b is None or sp_13b is None):
        lived_apart_val = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
        )
        lived_apart_all_year = lived_apart_val is True

    if sp_12b is None and line_35 is not None and line_35 > dollars(0):
        if is_single or (is_mfs and lived_apart_all_year):
            jchoh_custody = fact(
                context,
                "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
                type="boolean",
                label="Did you furnish over half the household expenses for a child, stepchild, or grandchild under a custody decree or written separation agreement?",
                description="Answer Yes if you furnished more than one-half of the household expenses for your home that served as the main home of your child, stepchild, or grandchild under a decree of dissolution/legal separation or written agreement between the parents where proceedings have been initiated (and if the child is married/RDP, you are entitled to claim a dependent exemption credit for the child).",
            )
            if jchoh_custody:
                jchoh_days = fact(
                    context,
                    "joint_custody_hoh_days_in_home",
                    type="whole_number",
                    label="Number of days the qualifying child, stepchild, or grandchild lived in your home in 2025",
                    description="Must be at least 146 days and not more than 219 days to qualify for the Joint Custody Head of Household credit (Code 170).",
                )
                if jchoh_days is not None and jchoh_days >= 146 and jchoh_days <= 219:
                    jchoh_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                    if jchoh_credit > dollars(0):
                        return value(
                            jchoh_credit,
                            evidence=[form_text, instr_43_45, instr_jchoh, instr_jchoh_ws],
                        )

    if sp_13b is None and is_mfs and line_35 is not None and line_35 > dollars(0):
        spouse_not_in_home_last_6m = lived_apart_all_year
        if not spouse_not_in_home_last_6m:
            not_last_6m_val = fact(
                context,
                "spouse_not_member_of_household_last_six_months",
                type="boolean",
                label="Was your spouse/RDP not a member of your household during the last 6 months of 2025?",
            )
            spouse_not_in_home_last_6m = not_last_6m_val is True
        if spouse_not_in_home_last_6m:
            dep_parent_home = fact(
                context,
                "furnished_over_half_dependent_parent_home",
                type="boolean",
                label="Did you furnish over one-half the household expenses for your dependent mother's or father's home in 2025?",
                description="Applies whether or not your dependent mother or father lived in your home.",
            )
            if dep_parent_home:
                dep_parent_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                if dep_parent_credit > dollars(0):
                    return value(
                        dep_parent_credit,
                        evidence=[form_text, instr_43_45, instr_dep_parent, instr_jchoh_ws],
                    )

    if sp_14b is None:
        taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
        is_mfj_shoh = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice") == "married_filing_jointly"
        spouse_dob = field(context, "ca.source_documents.2025_540.page_1.field_25", type="date") if is_mfj_shoh else None
        senior_65_ok = (taxpayer_dob is not None and taxpayer_dob <= date("1961-01-01")) or (
            is_mfj_shoh and spouse_dob is not None and spouse_dob <= date("1961-01-01")
        )
        line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")
        line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
        if (
            senior_65_ok
            and line_17 is not None
            and line_17 <= dollars(98652)
            and line_19 is not None
            and line_19 > dollars(0)
        ):
            senior_hoh_eligible = fact(
                context,
                "qualified_hoh_2023_or_2024_deceased_qualifying_person",
                type="boolean",
                label="Did you qualify as Head of Household in 2023 or 2024 for a qualifying individual who died in 2023 or 2024?",
            )
            if senior_hoh_eligible:
                senior_hoh_credit = min(round_dollars(line_19 * 0.02), dollars(1860))
                if senior_hoh_credit > dollars(0):
                    return value(
                        senior_hoh_credit,
                        evidence=[form_text, instr_43_45, instr_senior_hoh, instr_senior_hoh_ws],
                    )

    code_197_on_sched_p = False
    if sp_16b is not None:
        sp_c16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="Schedule P (540), Part III, line 16 credit code")
        if sp_c16 == "197" or sp_c16 is None:
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_17b is not None:
        sp_c17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="Schedule P (540), Part III, line 17 credit code")
        if sp_c17 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_18b is not None:
        sp_c18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="Schedule P (540), Part III, line 18 credit code")
        if sp_c18 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_19b is not None:
        sp_c19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="Schedule P (540), Part III, line 19 credit code")
        if sp_c19 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            description="Answer Yes only if the adoption became final in 2025 and the minor child was both a U.S. citizen or legal resident and in the custody of a California public agency or California political subdivision.",
        )
        if has_adoption:
            adoption_credit = dollars(0)
            cost_1 = fact(
                context,
                "child_adoption_qualifying_costs.child_1",
                type="money",
                label="Qualifying adoption costs for adopted child 1",
                description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses (including prior unsuccessful attempts).",
            )
            if cost_1 is not None and cost_1 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(cost_1 * 0.50), dollars(2500))
            has_second_adoption = fact(
                context,
                "has_second_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Did you have a second qualifying child adoption finalized in 2025?",
            )
            if has_second_adoption:
                cost_2 = fact(
                    context,
                    "child_adoption_qualifying_costs.child_2",
                    type="money",
                    label="Qualifying adoption costs for adopted child 2",
                    description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses for the second adopted child.",
                )
                if cost_2 is not None and cost_2 > dollars(0):
                    adoption_credit = adoption_credit + min(round_dollars(cost_2 * 0.50), dollars(2500))
                has_more_adoptions = fact(
                    context,
                    "has_additional_qualifying_ca_child_adoptions_2025",
                    type="boolean",
                    label="Did you have additional qualifying child adoptions finalized in 2025 beyond the second child?",
                )
                if has_more_adoptions:
                    extra_adoption_credit = fact(
                        context,
                        "child_adoption_additional_children_credit",
                        type="money",
                        label="Total Child Adoption Costs Credit for additional adopted children beyond the second child, from separate Form 540 Child Adoption Costs worksheets",
                        description="Sum of 50% of qualifying adoption costs (capped at $2,500 per minor child) figured on separate worksheets for each qualifying adopted child beyond the second.",
                    )
                    if extra_adoption_credit is not None and extra_adoption_credit > dollars(0):
                        adoption_credit = adoption_credit + extra_adoption_credit
            if adoption_credit > dollars(0):
                return value(
                    adoption_credit,
                    evidence=[form_text, instr_43_45, instr_adoption, instr_adoption_ws],
                )

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(used_a, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(used_b, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(used_c, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(used_d, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(used_e, evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_1 = fact(context, "special_credit.amount.credit_1_from_external_form", type="money", label="Special credit.amount.credit 1 from external form")
    code_1 = fact(context, "special_credit.code.credit_1_from_external_form", type="text", label="Special credit.code.credit 1 from external form")
    if amount_1 is not None and amount_1 > dollars(0) and not (
        code_1 is not None and (
            (used_a > dollars(0) and code_1 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_1 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_1 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_1 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_1 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(amount_1, evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_2 = fact(context, "special_credit.amount.credit_2_from_external_form", type="money", label="Special credit.amount.credit 2 from external form")
    code_2 = fact(context, "special_credit.code.credit_2_from_external_form", type="text", label="Special credit.code.credit 2 from external form")
    if amount_2 is not None and amount_2 > dollars(0) and not (
        code_2 is not None and (
            (used_a > dollars(0) and code_2 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_2 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_2 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_2 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_2 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(amount_2, evidence=[form_text, instr_43_45])
        needed = needed - 1
    return no_value(evidence=[form_text, instr_43_45])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_41",
    type="text",
    mode="calculated",
    provides="special_credit.name.credit_2",
)
def line_44_special_credit_name(context):
    form_text = embedded("Enter credit name")
    instr_43_45 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "A code identi\ufb01es each credit. To claim only one or two credits, enter the credit\n"
        "name, code, and amount of the credit on line 43 and line 44.\n\n"
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    instr_jchoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\n"
        "RDP, you lived apart from your spouse/RDP for all of 2025 and you used the\n"
        "married/RDP \ufb01ling separately \ufb01ling status); and if you furnished more than one-half\n"
        "the household expenses for your home that also served as the main home of your\n"
        "child, step-child, or grandchild for at least 146 days but not more than 219 days of\n"
        "the taxable year.",
    )
    instr_jchoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "1. Enter the amount from Form 540, line 35.\n"
        "2. Credit percentage \u2013 30%: .30\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $610, whichever is less.",
    )
    instr_dep_parent = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0038",
        "Claim this credit only if all of the following apply:\n\n"
        "You were married/or an RDP at the end of 2025 and you used the married/RDP\n"
        "\ufb01ling separately \ufb01ling status.\n"
        "Your spouse/RDP was not a member of your household during the last six\n"
        "months of the year.\n"
        "You furnished over one-half the household expenses for your dependent\n"
        "mother\u2019s or father\u2019s home, whether or not she or he lived in your home.\n\n"
        "To \ufb01gure the amount of this credit, use the worksheet for the Credit for Joint\n"
        "Custody Head of Household within this line instructions. If you qualify for the Credit\n"
        "for Joint Custody Head of Household and the Credit for Dependent Parent, claim\n"
        "only one. Select the credit that will allow the maximum bene\ufb01t.",
    )
    instr_senior_hoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.\n"
        "Quali\ufb01ed as a head of household in 2023 or 2024 by providing a household for\n"
        "a qualifying individual who died during 2023 or 2024.\n"
        "Did not have AGI over $98,652 for 2025.",
    )
    instr_senior_hoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "1. Enter the amount from Form 540, line 19.\n"
        "2. Credit percentage \u2013 2%: .02\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $1,860, whichever is less.",
    )
    instr_adoption = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "For the year in which an adoption decree or an order of adoption is entered (e.g.,\n"
        "adoption is \ufb01nal), claim a credit for 50% of the cost of adopting a child who was\n"
        "both:\n\n"
        "A citizen or legal resident of the United States.\n"
        "In the custody of a California public agency or a California political\n"
        "subdivision.",
    )
    instr_adoption_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "1. Enter qualifying costs for the child.\n"
        "2. Credit percentage \u2013 50%: .50\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Do not enter more than $2,500.",
    )

    line_45 = field(context, "ca.source_documents.2025_540.page_3.field_3", type="money")
    if line_45 is not None and line_45 > dollars(0):
        return no_value(evidence=[form_text, instr_43_45])

    found = 0

    sp_4b = semantic_value(context, "prison_inmate_labor_credit_used", type="money")
    if sp_4b is not None and sp_4b > dollars(0):
        if found == 1:
            return value(text("Prison inmate labor"), evidence=[form_text, instr_43_45])
        found = 1

    sp_6b = semantic_value(context, "excess_tax_carryover_credit_line_6_used", type="money")
    if sp_6b is not None and sp_6b > dollars(0):
        if found == 1:
            name_6 = fact(
                context,
                "excess_tax_carryover_credit_line_6_name",
                type="text",
                label="Schedule P (540), Part III, line 6 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 6.",
            )
            if name_6 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_6, evidence=[form_text, instr_43_45])
        found = 1

    sp_7b = semantic_value(context, "excess_tax_carryover_credit_line_7_used", type="money")
    if sp_7b is not None and sp_7b > dollars(0):
        if found == 1:
            name_7 = fact(
                context,
                "excess_tax_carryover_credit_line_7_name",
                type="text",
                label="Schedule P (540), Part III, line 7 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 7.",
            )
            if name_7 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_7, evidence=[form_text, instr_43_45])
        found = 1

    sp_8b = semantic_value(context, "excess_tax_carryover_credit_line_8_used", type="money")
    if sp_8b is not None and sp_8b > dollars(0):
        if found == 1:
            name_8 = fact(
                context,
                "excess_tax_carryover_credit_line_8_name",
                type="text",
                label="Schedule P (540), Part III, line 8 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 8.",
            )
            if name_8 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_8, evidence=[form_text, instr_43_45])
        found = 1

    sp_9b = semantic_value(context, "excess_tax_carryover_credit_line_9_used", type="money")
    if sp_9b is not None and sp_9b > dollars(0):
        if found == 1:
            name_9 = fact(
                context,
                "excess_tax_carryover_credit_line_9_name",
                type="text",
                label="Schedule P (540), Part III, line 9 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 9.",
            )
            if name_9 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_9, evidence=[form_text, instr_43_45])
        found = 1

    sp_10b = semantic_value(context, "prior_year_alternative_minimum_tax_credit_used", type="money")
    if sp_10b is not None and sp_10b > dollars(0):
        if found == 1:
            return value(
                text("Prior year alternative minimum tax"),
                evidence=[form_text, instr_43_45],
            )
        found = 1

    sp_12b = semantic_value(context, "joint_custody_head_of_household_credit_used", type="money")
    if sp_12b is not None and sp_12b > dollars(0):
        if found == 1:
            return value(
                text("Joint custody head of household"),
                evidence=[form_text, instr_43_45],
            )
        found = 1

    sp_13b = semantic_value(context, "dependent_parent_credit_used", type="money")
    if sp_13b is not None and sp_13b > dollars(0):
        if found == 1:
            return value(text("Dependent parent"), evidence=[form_text, instr_43_45])
        found = 1

    sp_14b = semantic_value(context, "senior_head_of_household_credit_used", type="money")
    if sp_14b is not None and sp_14b > dollars(0):
        if found == 1:
            return value(text("Senior head of household"), evidence=[form_text, instr_43_45])
        found = 1

    sp_16b = semantic_value(context, "net_tax_carryover_credit_line_16_used", type="money")
    if sp_16b is not None and sp_16b > dollars(0):
        if found == 1:
            name_16 = fact(
                context,
                "net_tax_carryover_credit_line_16_name",
                type="text",
                label="Schedule P (540), Part III, line 16 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 16.",
            )
            if name_16 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_16, evidence=[form_text, instr_43_45])
        found = 1

    sp_17b = semantic_value(context, "net_tax_carryover_credit_line_17_used", type="money")
    if sp_17b is not None and sp_17b > dollars(0):
        if found == 1:
            name_17 = fact(
                context,
                "net_tax_carryover_credit_line_17_name",
                type="text",
                label="Schedule P (540), Part III, line 17 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 17.",
            )
            if name_17 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_17, evidence=[form_text, instr_43_45])
        found = 1

    sp_18b = semantic_value(context, "net_tax_carryover_credit_line_18_used", type="money")
    if sp_18b is not None and sp_18b > dollars(0):
        if found == 1:
            name_18 = fact(
                context,
                "net_tax_carryover_credit_line_18_name",
                type="text",
                label="Schedule P (540), Part III, line 18 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 18.",
            )
            if name_18 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_18, evidence=[form_text, instr_43_45])
        found = 1

    sp_19b = semantic_value(context, "net_tax_carryover_credit_line_19_used", type="money")
    if sp_19b is not None and sp_19b > dollars(0):
        if found == 1:
            name_19 = fact(
                context,
                "net_tax_carryover_credit_line_19_name",
                type="text",
                label="Schedule P (540), Part III, line 19 credit name",
                description="Credit name entered on Schedule P (540), Part III, line 19.",
            )
            if name_19 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(name_19, evidence=[form_text, instr_43_45])
        found = 1

    sp_20b = semantic_value(context, "other_state_tax_credit_used", type="money")
    if sp_20b is not None and sp_20b > dollars(0):
        if found == 1:
            return value(text("Other State Tax"), evidence=[form_text, instr_43_45])
        found = 1

    sp_21b = semantic_value(context, "pass_through_entity_elective_tax_credit_used", type="money")
    if sp_21b is not None and sp_21b > dollars(0):
        if found == 1:
            return value(
                text("Pass-Through Entity Elective Tax"),
                evidence=[form_text, instr_43_45],
            )
        found = 1

    if sp_20b is None:
        sched_s_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
        )
        if sched_s_credit is not None and sched_s_credit > dollars(0):
            if found == 1:
                return value(text("Other State Tax"), evidence=[form_text, instr_43_45])
            found = 1

    if sp_21b is None:
        pte_credit = semantic_value(
            context,
            "credit_claimed_current_year",
            type="money",
        )
        if pte_credit is not None and pte_credit > dollars(0):
            if found == 1:
                return value(
                    text("Pass-Through Entity Elective Tax"),
                    evidence=[form_text, instr_43_45],
                )
            found = 1

    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    is_single = single_box == "single"
    is_mfs = mfs_box == "married_filing_separately"
    line_35 = field(context, "ca.source_documents.2025_540.page_2.field_36", type="money")

    lived_apart_all_year = False
    if is_mfs and line_35 is not None and line_35 > dollars(0) and (sp_12b is None or sp_13b is None):
        lived_apart_val = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
        )
        lived_apart_all_year = lived_apart_val is True

    has_jchoh = sp_12b is not None and sp_12b > dollars(0)
    has_dep_parent = sp_13b is not None and sp_13b > dollars(0)

    if sp_12b is None and not has_dep_parent and line_35 is not None and line_35 > dollars(0):
        if is_single or (is_mfs and lived_apart_all_year):
            jchoh_custody = fact(
                context,
                "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
                type="boolean",
                label="Did you furnish over half the household expenses for a child, stepchild, or grandchild under a custody decree or written separation agreement?",
                description="Answer Yes if you furnished more than one-half of the household expenses for your home that served as the main home of your child, stepchild, or grandchild under a decree of dissolution/legal separation or written agreement between the parents where proceedings have been initiated (and if the child is married/RDP, you are entitled to claim a dependent exemption credit for the child).",
            )
            if jchoh_custody:
                jchoh_days = fact(
                    context,
                    "joint_custody_hoh_days_in_home",
                    type="whole_number",
                    label="Number of days the qualifying child, stepchild, or grandchild lived in your home in 2025",
                    description="Must be at least 146 days and not more than 219 days to qualify for the Joint Custody Head of Household credit (Code 170).",
                )
                if jchoh_days is not None and jchoh_days >= 146 and jchoh_days <= 219:
                    jchoh_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                    if jchoh_credit > dollars(0):
                        has_jchoh = True
                        if found == 1:
                            return value(
                                text("Joint custody head of household"),
                                evidence=[form_text, instr_43_45, instr_jchoh, instr_jchoh_ws],
                            )
                        found = 1

    if sp_13b is None and not has_jchoh and is_mfs and line_35 is not None and line_35 > dollars(0):
        spouse_not_in_home_last_6m = lived_apart_all_year
        if not spouse_not_in_home_last_6m:
            not_last_6m_val = fact(
                context,
                "spouse_not_member_of_household_last_six_months",
                type="boolean",
                label="Was your spouse/RDP not a member of your household during the last 6 months of 2025?",
            )
            spouse_not_in_home_last_6m = not_last_6m_val is True
        if spouse_not_in_home_last_6m:
            dep_parent_home = fact(
                context,
                "furnished_over_half_dependent_parent_home",
                type="boolean",
                label="Did you furnish over one-half the household expenses for your dependent mother's or father's home in 2025?",
                description="Applies whether or not your dependent mother or father lived in your home.",
            )
            if dep_parent_home:
                dep_parent_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                if dep_parent_credit > dollars(0):
                    if found == 1:
                        return value(
                            text("Dependent parent"),
                            evidence=[form_text, instr_43_45, instr_dep_parent, instr_jchoh_ws],
                        )
                    found = 1

    if sp_14b is None:
        taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
        is_mfj_shoh = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice") == "married_filing_jointly"
        spouse_dob = field(context, "ca.source_documents.2025_540.page_1.field_25", type="date") if is_mfj_shoh else None
        senior_65_ok = (taxpayer_dob is not None and taxpayer_dob <= date("1961-01-01")) or (
            is_mfj_shoh and spouse_dob is not None and spouse_dob <= date("1961-01-01")
        )
        line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")
        line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
        if (
            senior_65_ok
            and line_17 is not None
            and line_17 <= dollars(98652)
            and line_19 is not None
            and line_19 > dollars(0)
        ):
            senior_hoh_eligible = fact(
                context,
                "qualified_hoh_2023_or_2024_deceased_qualifying_person",
                type="boolean",
                label="Did you qualify as Head of Household in 2023 or 2024 for a qualifying individual who died in 2023 or 2024?",
            )
            if senior_hoh_eligible:
                senior_hoh_credit = min(round_dollars(line_19 * 0.02), dollars(1860))
                if senior_hoh_credit > dollars(0):
                    if found == 1:
                        return value(
                            text("Senior head of household"),
                            evidence=[form_text, instr_43_45, instr_senior_hoh, instr_senior_hoh_ws],
                        )
                    found = 1

    code_197_on_sched_p = False
    if sp_16b is not None:
        sp_c16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="Schedule P (540), Part III, line 16 credit code")
        if sp_c16 == "197" or sp_c16 is None:
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_17b is not None:
        sp_c17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="Schedule P (540), Part III, line 17 credit code")
        if sp_c17 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_18b is not None:
        sp_c18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="Schedule P (540), Part III, line 18 credit code")
        if sp_c18 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_19b is not None:
        sp_c19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="Schedule P (540), Part III, line 19 credit code")
        if sp_c19 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            description="Answer Yes only if the adoption became final in 2025 and the minor child was both a U.S. citizen or legal resident and in the custody of a California public agency or California political subdivision.",
        )
        if has_adoption:
            adoption_credit = dollars(0)
            cost_1 = fact(
                context,
                "child_adoption_qualifying_costs.child_1",
                type="money",
                label="Qualifying adoption costs for adopted child 1",
                description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses (including prior unsuccessful attempts).",
            )
            if cost_1 is not None and cost_1 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(cost_1 * 0.50), dollars(2500))
            has_second_adoption = fact(
                context,
                "has_second_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Did you have a second qualifying child adoption finalized in 2025?",
            )
            if has_second_adoption:
                cost_2 = fact(
                    context,
                    "child_adoption_qualifying_costs.child_2",
                    type="money",
                    label="Qualifying adoption costs for adopted child 2",
                    description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses for the second adopted child.",
                )
                if cost_2 is not None and cost_2 > dollars(0):
                    adoption_credit = adoption_credit + min(round_dollars(cost_2 * 0.50), dollars(2500))
                has_more_adoptions = fact(
                    context,
                    "has_additional_qualifying_ca_child_adoptions_2025",
                    type="boolean",
                    label="Did you have additional qualifying child adoptions finalized in 2025 beyond the second child?",
                )
                if has_more_adoptions:
                    extra_adoption_credit = fact(
                        context,
                        "child_adoption_additional_children_credit",
                        type="money",
                        label="Total Child Adoption Costs Credit for additional adopted children beyond the second child, from separate Form 540 Child Adoption Costs worksheets",
                        description="Sum of 50% of qualifying adoption costs (capped at $2,500 per minor child) figured on separate worksheets for each qualifying adopted child beyond the second.",
                    )
                    if extra_adoption_credit is not None and extra_adoption_credit > dollars(0):
                        adoption_credit = adoption_credit + extra_adoption_credit
            if adoption_credit > dollars(0):
                if found == 1:
                    return value(
                        text("Child adoption costs"),
                        evidence=[form_text, instr_43_45, instr_adoption, instr_adoption_ws],
                    )
                found = 1

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 2 - found
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_a", type="text", label="Repealed credit name a"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_b", type="text", label="Repealed credit name b"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_c", type="text", label="Repealed credit name c"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_d", type="text", label="Repealed credit name d"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_e", type="text", label="Repealed credit name e"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_1 = fact(context, "special_credit.amount.credit_1_from_external_form", type="money", label="Special credit.amount.credit 1 from external form")
    code_1 = fact(context, "special_credit.code.credit_1_from_external_form", type="text", label="Special credit.code.credit 1 from external form")
    if amount_1 is not None and amount_1 > dollars(0) and not (
        code_1 is not None and (
            (used_a > dollars(0) and code_1 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_1 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_1 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_1 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_1 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(fact(context, "special_credit.name.credit_1_from_external_form", type="text", label="Special credit.name.credit 1 from external form"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_2 = fact(context, "special_credit.amount.credit_2_from_external_form", type="money", label="Special credit.amount.credit 2 from external form")
    code_2 = fact(context, "special_credit.code.credit_2_from_external_form", type="text", label="Special credit.code.credit 2 from external form")
    if amount_2 is not None and amount_2 > dollars(0) and not (
        code_2 is not None and (
            (used_a > dollars(0) and code_2 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_2 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_2 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_2 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_2 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(fact(context, "special_credit.name.credit_2_from_external_form", type="text", label="Special credit.name.credit 2 from external form"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    return no_value(evidence=[form_text, instr_43_45])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_42",
    type="text",
    mode="calculated",
    provides="special_credit.code.credit_2",
)
def line_44_special_credit_code(context):
    form_text = embedded("code")
    instr_43_45 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "A code identi\ufb01es each credit. To claim only one or two credits, enter the credit\n"
        "name, code, and amount of the credit on line 43 and line 44.\n\n"
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    instr_jchoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\n"
        "RDP, you lived apart from your spouse/RDP for all of 2025 and you used the\n"
        "married/RDP \ufb01ling separately \ufb01ling status); and if you furnished more than one-half\n"
        "the household expenses for your home that also served as the main home of your\n"
        "child, step-child, or grandchild for at least 146 days but not more than 219 days of\n"
        "the taxable year.",
    )
    instr_jchoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "1. Enter the amount from Form 540, line 35.\n"
        "2. Credit percentage \u2013 30%: .30\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $610, whichever is less.",
    )
    instr_dep_parent = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0038",
        "Claim this credit only if all of the following apply:\n\n"
        "You were married/or an RDP at the end of 2025 and you used the married/RDP\n"
        "\ufb01ling separately \ufb01ling status.\n"
        "Your spouse/RDP was not a member of your household during the last six\n"
        "months of the year.\n"
        "You furnished over one-half the household expenses for your dependent\n"
        "mother\u2019s or father\u2019s home, whether or not she or he lived in your home.\n\n"
        "To \ufb01gure the amount of this credit, use the worksheet for the Credit for Joint\n"
        "Custody Head of Household within this line instructions. If you qualify for the Credit\n"
        "for Joint Custody Head of Household and the Credit for Dependent Parent, claim\n"
        "only one. Select the credit that will allow the maximum bene\ufb01t.",
    )
    instr_senior_hoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.\n"
        "Quali\ufb01ed as a head of household in 2023 or 2024 by providing a household for\n"
        "a qualifying individual who died during 2023 or 2024.\n"
        "Did not have AGI over $98,652 for 2025.",
    )
    instr_senior_hoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "1. Enter the amount from Form 540, line 19.\n"
        "2. Credit percentage \u2013 2%: .02\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $1,860, whichever is less.",
    )
    instr_adoption = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "For the year in which an adoption decree or an order of adoption is entered (e.g.,\n"
        "adoption is \ufb01nal), claim a credit for 50% of the cost of adopting a child who was\n"
        "both:\n\n"
        "A citizen or legal resident of the United States.\n"
        "In the custody of a California public agency or a California political\n"
        "subdivision.",
    )
    instr_adoption_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "1. Enter qualifying costs for the child.\n"
        "2. Credit percentage \u2013 50%: .50\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Do not enter more than $2,500.",
    )

    line_45 = field(context, "ca.source_documents.2025_540.page_3.field_3", type="money")
    if line_45 is not None and line_45 > dollars(0):
        return no_value(evidence=[form_text, instr_43_45])

    found = 0

    sp_4b = semantic_value(context, "prison_inmate_labor_credit_used", type="money")
    if sp_4b is not None and sp_4b > dollars(0):
        if found == 1:
            return value(text("162"), evidence=[form_text, instr_43_45])
        found = 1

    sp_6b = semantic_value(context, "excess_tax_carryover_credit_line_6_used", type="money")
    if sp_6b is not None and sp_6b > dollars(0):
        if found == 1:
            code_6 = fact(
                context,
                "excess_tax_carryover_credit_line_6_code",
                type="text",
                label="Schedule P (540), Part III, line 6 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 6.",
            )
            if code_6 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_6, evidence=[form_text, instr_43_45])
        found = 1

    sp_7b = semantic_value(context, "excess_tax_carryover_credit_line_7_used", type="money")
    if sp_7b is not None and sp_7b > dollars(0):
        if found == 1:
            code_7 = fact(
                context,
                "excess_tax_carryover_credit_line_7_code",
                type="text",
                label="Schedule P (540), Part III, line 7 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 7.",
            )
            if code_7 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_7, evidence=[form_text, instr_43_45])
        found = 1

    sp_8b = semantic_value(context, "excess_tax_carryover_credit_line_8_used", type="money")
    if sp_8b is not None and sp_8b > dollars(0):
        if found == 1:
            code_8 = fact(
                context,
                "excess_tax_carryover_credit_line_8_code",
                type="text",
                label="Schedule P (540), Part III, line 8 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 8.",
            )
            if code_8 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_8, evidence=[form_text, instr_43_45])
        found = 1

    sp_9b = semantic_value(context, "excess_tax_carryover_credit_line_9_used", type="money")
    if sp_9b is not None and sp_9b > dollars(0):
        if found == 1:
            code_9 = fact(
                context,
                "excess_tax_carryover_credit_line_9_code",
                type="text",
                label="Schedule P (540), Part III, line 9 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 9.",
            )
            if code_9 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_9, evidence=[form_text, instr_43_45])
        found = 1

    sp_10b = semantic_value(context, "prior_year_alternative_minimum_tax_credit_used", type="money")
    if sp_10b is not None and sp_10b > dollars(0):
        if found == 1:
            return value(text("188"), evidence=[form_text, instr_43_45])
        found = 1

    sp_12b = semantic_value(context, "joint_custody_head_of_household_credit_used", type="money")
    if sp_12b is not None and sp_12b > dollars(0):
        if found == 1:
            return value(text("170"), evidence=[form_text, instr_43_45])
        found = 1

    sp_13b = semantic_value(context, "dependent_parent_credit_used", type="money")
    if sp_13b is not None and sp_13b > dollars(0):
        if found == 1:
            return value(text("173"), evidence=[form_text, instr_43_45])
        found = 1

    sp_14b = semantic_value(context, "senior_head_of_household_credit_used", type="money")
    if sp_14b is not None and sp_14b > dollars(0):
        if found == 1:
            return value(text("163"), evidence=[form_text, instr_43_45])
        found = 1

    sp_16b = semantic_value(context, "net_tax_carryover_credit_line_16_used", type="money")
    if sp_16b is not None and sp_16b > dollars(0):
        if found == 1:
            code_16 = fact(
                context,
                "net_tax_carryover_credit_line_16_code",
                type="text",
                label="Schedule P (540), Part III, line 16 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 16.",
            )
            if code_16 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_16, evidence=[form_text, instr_43_45])
        found = 1

    sp_17b = semantic_value(context, "net_tax_carryover_credit_line_17_used", type="money")
    if sp_17b is not None and sp_17b > dollars(0):
        if found == 1:
            code_17 = fact(
                context,
                "net_tax_carryover_credit_line_17_code",
                type="text",
                label="Schedule P (540), Part III, line 17 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 17.",
            )
            if code_17 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_17, evidence=[form_text, instr_43_45])
        found = 1

    sp_18b = semantic_value(context, "net_tax_carryover_credit_line_18_used", type="money")
    if sp_18b is not None and sp_18b > dollars(0):
        if found == 1:
            code_18 = fact(
                context,
                "net_tax_carryover_credit_line_18_code",
                type="text",
                label="Schedule P (540), Part III, line 18 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 18.",
            )
            if code_18 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_18, evidence=[form_text, instr_43_45])
        found = 1

    sp_19b = semantic_value(context, "net_tax_carryover_credit_line_19_used", type="money")
    if sp_19b is not None and sp_19b > dollars(0):
        if found == 1:
            code_19 = fact(
                context,
                "net_tax_carryover_credit_line_19_code",
                type="text",
                label="Schedule P (540), Part III, line 19 credit code",
                description="Credit code entered on Schedule P (540), Part III, line 19.",
            )
            if code_19 is None:
                return no_value(evidence=[form_text, instr_43_45])
            return value(code_19, evidence=[form_text, instr_43_45])
        found = 1

    sp_20b = semantic_value(context, "other_state_tax_credit_used", type="money")
    if sp_20b is not None and sp_20b > dollars(0):
        if found == 1:
            return value(text("187"), evidence=[form_text, instr_43_45])
        found = 1

    sp_21b = semantic_value(context, "pass_through_entity_elective_tax_credit_used", type="money")
    if sp_21b is not None and sp_21b > dollars(0):
        if found == 1:
            return value(text("242"), evidence=[form_text, instr_43_45])
        found = 1

    if sp_20b is None:
        sched_s_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
        )
        if sched_s_credit is not None and sched_s_credit > dollars(0):
            if found == 1:
                return value(text("187"), evidence=[form_text, instr_43_45])
            found = 1

    if sp_21b is None:
        pte_credit = semantic_value(
            context,
            "credit_claimed_current_year",
            type="money",
        )
        if pte_credit is not None and pte_credit > dollars(0):
            if found == 1:
                return value(text("242"), evidence=[form_text, instr_43_45])
            found = 1

    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    is_single = single_box == "single"
    is_mfs = mfs_box == "married_filing_separately"
    line_35 = field(context, "ca.source_documents.2025_540.page_2.field_36", type="money")

    lived_apart_all_year = False
    if is_mfs and line_35 is not None and line_35 > dollars(0) and (sp_12b is None or sp_13b is None):
        lived_apart_val = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
        )
        lived_apart_all_year = lived_apart_val is True

    has_jchoh = sp_12b is not None and sp_12b > dollars(0)
    has_dep_parent = sp_13b is not None and sp_13b > dollars(0)

    if sp_12b is None and not has_dep_parent and line_35 is not None and line_35 > dollars(0):
        if is_single or (is_mfs and lived_apart_all_year):
            jchoh_custody = fact(
                context,
                "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
                type="boolean",
                label="Did you furnish over half the household expenses for a child, stepchild, or grandchild under a custody decree or written separation agreement?",
                description="Answer Yes if you furnished more than one-half of the household expenses for your home that served as the main home of your child, stepchild, or grandchild under a decree of dissolution/legal separation or written agreement between the parents where proceedings have been initiated (and if the child is married/RDP, you are entitled to claim a dependent exemption credit for the child).",
            )
            if jchoh_custody:
                jchoh_days = fact(
                    context,
                    "joint_custody_hoh_days_in_home",
                    type="whole_number",
                    label="Number of days the qualifying child, stepchild, or grandchild lived in your home in 2025",
                    description="Must be at least 146 days and not more than 219 days to qualify for the Joint Custody Head of Household credit (Code 170).",
                )
                if jchoh_days is not None and jchoh_days >= 146 and jchoh_days <= 219:
                    jchoh_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                    if jchoh_credit > dollars(0):
                        has_jchoh = True
                        if found == 1:
                            return value(
                                text("170"),
                                evidence=[form_text, instr_43_45, instr_jchoh, instr_jchoh_ws],
                            )
                        found = 1

    if sp_13b is None and not has_jchoh and is_mfs and line_35 is not None and line_35 > dollars(0):
        spouse_not_in_home_last_6m = lived_apart_all_year
        if not spouse_not_in_home_last_6m:
            not_last_6m_val = fact(
                context,
                "spouse_not_member_of_household_last_six_months",
                type="boolean",
                label="Was your spouse/RDP not a member of your household during the last 6 months of 2025?",
            )
            spouse_not_in_home_last_6m = not_last_6m_val is True
        if spouse_not_in_home_last_6m:
            dep_parent_home = fact(
                context,
                "furnished_over_half_dependent_parent_home",
                type="boolean",
                label="Did you furnish over one-half the household expenses for your dependent mother's or father's home in 2025?",
                description="Applies whether or not your dependent mother or father lived in your home.",
            )
            if dep_parent_home:
                dep_parent_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                if dep_parent_credit > dollars(0):
                    if found == 1:
                        return value(
                            text("173"),
                            evidence=[form_text, instr_43_45, instr_dep_parent, instr_jchoh_ws],
                        )
                    found = 1

    if sp_14b is None:
        taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
        is_mfj_shoh = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice") == "married_filing_jointly"
        spouse_dob = field(context, "ca.source_documents.2025_540.page_1.field_25", type="date") if is_mfj_shoh else None
        senior_65_ok = (taxpayer_dob is not None and taxpayer_dob <= date("1961-01-01")) or (
            is_mfj_shoh and spouse_dob is not None and spouse_dob <= date("1961-01-01")
        )
        line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")
        line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
        if (
            senior_65_ok
            and line_17 is not None
            and line_17 <= dollars(98652)
            and line_19 is not None
            and line_19 > dollars(0)
        ):
            senior_hoh_eligible = fact(
                context,
                "qualified_hoh_2023_or_2024_deceased_qualifying_person",
                type="boolean",
                label="Did you qualify as Head of Household in 2023 or 2024 for a qualifying individual who died in 2023 or 2024?",
            )
            if senior_hoh_eligible:
                senior_hoh_credit = min(round_dollars(line_19 * 0.02), dollars(1860))
                if senior_hoh_credit > dollars(0):
                    if found == 1:
                        return value(
                            text("163"),
                            evidence=[form_text, instr_43_45, instr_senior_hoh, instr_senior_hoh_ws],
                        )
                    found = 1

    code_197_on_sched_p = False
    if sp_16b is not None:
        sp_c16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="Schedule P (540), Part III, line 16 credit code")
        if sp_c16 == "197" or sp_c16 is None:
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_17b is not None:
        sp_c17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="Schedule P (540), Part III, line 17 credit code")
        if sp_c17 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_18b is not None:
        sp_c18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="Schedule P (540), Part III, line 18 credit code")
        if sp_c18 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_19b is not None:
        sp_c19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="Schedule P (540), Part III, line 19 credit code")
        if sp_c19 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            description="Answer Yes only if the adoption became final in 2025 and the minor child was both a U.S. citizen or legal resident and in the custody of a California public agency or California political subdivision.",
        )
        if has_adoption:
            adoption_credit = dollars(0)
            cost_1 = fact(
                context,
                "child_adoption_qualifying_costs.child_1",
                type="money",
                label="Qualifying adoption costs for adopted child 1",
                description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses (including prior unsuccessful attempts).",
            )
            if cost_1 is not None and cost_1 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(cost_1 * 0.50), dollars(2500))
            has_second_adoption = fact(
                context,
                "has_second_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Did you have a second qualifying child adoption finalized in 2025?",
            )
            if has_second_adoption:
                cost_2 = fact(
                    context,
                    "child_adoption_qualifying_costs.child_2",
                    type="money",
                    label="Qualifying adoption costs for adopted child 2",
                    description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses for the second adopted child.",
                )
                if cost_2 is not None and cost_2 > dollars(0):
                    adoption_credit = adoption_credit + min(round_dollars(cost_2 * 0.50), dollars(2500))
                has_more_adoptions = fact(
                    context,
                    "has_additional_qualifying_ca_child_adoptions_2025",
                    type="boolean",
                    label="Did you have additional qualifying child adoptions finalized in 2025 beyond the second child?",
                )
                if has_more_adoptions:
                    extra_adoption_credit = fact(
                        context,
                        "child_adoption_additional_children_credit",
                        type="money",
                        label="Total Child Adoption Costs Credit for additional adopted children beyond the second child, from separate Form 540 Child Adoption Costs worksheets",
                        description="Sum of 50% of qualifying adoption costs (capped at $2,500 per minor child) figured on separate worksheets for each qualifying adopted child beyond the second.",
                    )
                    if extra_adoption_credit is not None and extra_adoption_credit > dollars(0):
                        adoption_credit = adoption_credit + extra_adoption_credit
            if adoption_credit > dollars(0):
                if found == 1:
                    return value(
                        text("197"),
                        evidence=[form_text, instr_43_45, instr_adoption, instr_adoption_ws],
                    )
                found = 1

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 2 - found
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"), evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_1 = fact(context, "special_credit.amount.credit_1_from_external_form", type="money", label="Special credit.amount.credit 1 from external form")
    code_1 = fact(context, "special_credit.code.credit_1_from_external_form", type="text", label="Special credit.code.credit 1 from external form")
    if amount_1 is not None and amount_1 > dollars(0) and not (
        code_1 is not None and (
            (used_a > dollars(0) and code_1 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_1 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_1 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_1 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_1 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(code_1, evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_2 = fact(context, "special_credit.amount.credit_2_from_external_form", type="money", label="Special credit.amount.credit 2 from external form")
    code_2 = fact(context, "special_credit.code.credit_2_from_external_form", type="text", label="Special credit.code.credit 2 from external form")
    if amount_2 is not None and amount_2 > dollars(0) and not (
        code_2 is not None and (
            (used_a > dollars(0) and code_2 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_2 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_2 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_2 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_2 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(code_2, evidence=[form_text, instr_43_45])
        needed = needed - 1
    return no_value(evidence=[form_text, instr_43_45])


@field_rule(
    target="ca.source_documents.2025_540.page_2.field_43",
    type="money",
    mode="calculated",
    provides="special_credit.amount.credit_2",
)
def line_44_special_credit_amount(context):
    form_text = embedded("and amount.")
    instr_43_45 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "A code identi\ufb01es each credit. To claim only one or two credits, enter the credit\n"
        "name, code, and amount of the credit on line 43 and line 44.\n\n"
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    instr_jchoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\n"
        "RDP, you lived apart from your spouse/RDP for all of 2025 and you used the\n"
        "married/RDP \ufb01ling separately \ufb01ling status); and if you furnished more than one-half\n"
        "the household expenses for your home that also served as the main home of your\n"
        "child, step-child, or grandchild for at least 146 days but not more than 219 days of\n"
        "the taxable year.",
    )
    instr_jchoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0037",
        "1. Enter the amount from Form 540, line 35.\n"
        "2. Credit percentage \u2013 30%: .30\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $610, whichever is less.",
    )
    instr_dep_parent = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0038",
        "Claim this credit only if all of the following apply:\n\n"
        "You were married/or an RDP at the end of 2025 and you used the married/RDP\n"
        "\ufb01ling separately \ufb01ling status.\n"
        "Your spouse/RDP was not a member of your household during the last six\n"
        "months of the year.\n"
        "You furnished over one-half the household expenses for your dependent\n"
        "mother\u2019s or father\u2019s home, whether or not she or he lived in your home.\n\n"
        "To \ufb01gure the amount of this credit, use the worksheet for the Credit for Joint\n"
        "Custody Head of Household within this line instructions. If you qualify for the Credit\n"
        "for Joint Custody Head of Household and the Credit for Dependent Parent, claim\n"
        "only one. Select the credit that will allow the maximum bene\ufb01t.",
    )
    instr_senior_hoh = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.\n"
        "Quali\ufb01ed as a head of household in 2023 or 2024 by providing a household for\n"
        "a qualifying individual who died during 2023 or 2024.\n"
        "Did not have AGI over $98,652 for 2025.",
    )
    instr_senior_hoh_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0039",
        "1. Enter the amount from Form 540, line 19.\n"
        "2. Credit percentage \u2013 2%: .02\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Enter the result or $1,860, whichever is less.",
    )
    instr_adoption = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "For the year in which an adoption decree or an order of adoption is entered (e.g.,\n"
        "adoption is \ufb01nal), claim a credit for 50% of the cost of adopting a child who was\n"
        "both:\n\n"
        "A citizen or legal resident of the United States.\n"
        "In the custody of a California public agency or a California political\n"
        "subdivision.",
    )
    instr_adoption_ws = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0040",
        "1. Enter qualifying costs for the child.\n"
        "2. Credit percentage \u2013 50%: .50\n"
        "3. Credit amount. Multiply line 1 by line 2.\n"
        "Do not enter more than $2,500.",
    )

    line_45 = field(context, "ca.source_documents.2025_540.page_3.field_3", type="money")
    if line_45 is not None and line_45 > dollars(0):
        return no_value(evidence=[form_text, instr_43_45])

    found = 0

    sp_4b = semantic_value(context, "prison_inmate_labor_credit_used", type="money")
    if sp_4b is not None and sp_4b > dollars(0):
        if found == 1:
            return value(sp_4b, evidence=[form_text, instr_43_45])
        found = 1

    sp_6b = semantic_value(context, "excess_tax_carryover_credit_line_6_used", type="money")
    if sp_6b is not None and sp_6b > dollars(0):
        if found == 1:
            return value(sp_6b, evidence=[form_text, instr_43_45])
        found = 1

    sp_7b = semantic_value(context, "excess_tax_carryover_credit_line_7_used", type="money")
    if sp_7b is not None and sp_7b > dollars(0):
        if found == 1:
            return value(sp_7b, evidence=[form_text, instr_43_45])
        found = 1

    sp_8b = semantic_value(context, "excess_tax_carryover_credit_line_8_used", type="money")
    if sp_8b is not None and sp_8b > dollars(0):
        if found == 1:
            return value(sp_8b, evidence=[form_text, instr_43_45])
        found = 1

    sp_9b = semantic_value(context, "excess_tax_carryover_credit_line_9_used", type="money")
    if sp_9b is not None and sp_9b > dollars(0):
        if found == 1:
            return value(sp_9b, evidence=[form_text, instr_43_45])
        found = 1

    sp_10b = semantic_value(context, "prior_year_alternative_minimum_tax_credit_used", type="money")
    if sp_10b is not None and sp_10b > dollars(0):
        if found == 1:
            return value(sp_10b, evidence=[form_text, instr_43_45])
        found = 1

    sp_12b = semantic_value(context, "joint_custody_head_of_household_credit_used", type="money")
    if sp_12b is not None and sp_12b > dollars(0):
        if found == 1:
            return value(sp_12b, evidence=[form_text, instr_43_45])
        found = 1

    sp_13b = semantic_value(context, "dependent_parent_credit_used", type="money")
    if sp_13b is not None and sp_13b > dollars(0):
        if found == 1:
            return value(sp_13b, evidence=[form_text, instr_43_45])
        found = 1

    sp_14b = semantic_value(context, "senior_head_of_household_credit_used", type="money")
    if sp_14b is not None and sp_14b > dollars(0):
        if found == 1:
            return value(sp_14b, evidence=[form_text, instr_43_45])
        found = 1

    sp_16b = semantic_value(context, "net_tax_carryover_credit_line_16_used", type="money")
    if sp_16b is not None and sp_16b > dollars(0):
        if found == 1:
            return value(sp_16b, evidence=[form_text, instr_43_45])
        found = 1

    sp_17b = semantic_value(context, "net_tax_carryover_credit_line_17_used", type="money")
    if sp_17b is not None and sp_17b > dollars(0):
        if found == 1:
            return value(sp_17b, evidence=[form_text, instr_43_45])
        found = 1

    sp_18b = semantic_value(context, "net_tax_carryover_credit_line_18_used", type="money")
    if sp_18b is not None and sp_18b > dollars(0):
        if found == 1:
            return value(sp_18b, evidence=[form_text, instr_43_45])
        found = 1

    sp_19b = semantic_value(context, "net_tax_carryover_credit_line_19_used", type="money")
    if sp_19b is not None and sp_19b > dollars(0):
        if found == 1:
            return value(sp_19b, evidence=[form_text, instr_43_45])
        found = 1

    sp_20b = semantic_value(context, "other_state_tax_credit_used", type="money")
    if sp_20b is not None and sp_20b > dollars(0):
        if found == 1:
            return value(sp_20b, evidence=[form_text, instr_43_45])
        found = 1

    sp_21b = semantic_value(context, "pass_through_entity_elective_tax_credit_used", type="money")
    if sp_21b is not None and sp_21b > dollars(0):
        if found == 1:
            return value(sp_21b, evidence=[form_text, instr_43_45])
        found = 1

    if sp_20b is None:
        sched_s_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
        )
        if sched_s_credit is not None and sched_s_credit > dollars(0):
            if found == 1:
                return value(sched_s_credit, evidence=[form_text, instr_43_45])
            found = 1

    if sp_21b is None:
        pte_credit = semantic_value(
            context,
            "credit_claimed_current_year",
            type="money",
        )
        if pte_credit is not None and pte_credit > dollars(0):
            if found == 1:
                return value(pte_credit, evidence=[form_text, instr_43_45])
            found = 1

    single_box = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    mfs_box = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    is_single = single_box == "single"
    is_mfs = mfs_box == "married_filing_separately"
    line_35 = field(context, "ca.source_documents.2025_540.page_2.field_36", type="money")

    lived_apart_all_year = False
    if is_mfs and line_35 is not None and line_35 > dollars(0) and (sp_12b is None or sp_13b is None):
        lived_apart_val = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
        )
        lived_apart_all_year = lived_apart_val is True

    has_jchoh = sp_12b is not None and sp_12b > dollars(0)
    has_dep_parent = sp_13b is not None and sp_13b > dollars(0)

    if sp_12b is None and not has_dep_parent and line_35 is not None and line_35 > dollars(0):
        if is_single or (is_mfs and lived_apart_all_year):
            jchoh_custody = fact(
                context,
                "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
                type="boolean",
                label="Did you furnish over half the household expenses for a child, stepchild, or grandchild under a custody decree or written separation agreement?",
                description="Answer Yes if you furnished more than one-half of the household expenses for your home that served as the main home of your child, stepchild, or grandchild under a decree of dissolution/legal separation or written agreement between the parents where proceedings have been initiated (and if the child is married/RDP, you are entitled to claim a dependent exemption credit for the child).",
            )
            if jchoh_custody:
                jchoh_days = fact(
                    context,
                    "joint_custody_hoh_days_in_home",
                    type="whole_number",
                    label="Number of days the qualifying child, stepchild, or grandchild lived in your home in 2025",
                    description="Must be at least 146 days and not more than 219 days to qualify for the Joint Custody Head of Household credit (Code 170).",
                )
                if jchoh_days is not None and jchoh_days >= 146 and jchoh_days <= 219:
                    jchoh_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                    if jchoh_credit > dollars(0):
                        has_jchoh = True
                        if found == 1:
                            return value(
                                jchoh_credit,
                                evidence=[form_text, instr_43_45, instr_jchoh, instr_jchoh_ws],
                            )
                        found = 1

    if sp_13b is None and not has_jchoh and is_mfs and line_35 is not None and line_35 > dollars(0):
        spouse_not_in_home_last_6m = lived_apart_all_year
        if not spouse_not_in_home_last_6m:
            not_last_6m_val = fact(
                context,
                "spouse_not_member_of_household_last_six_months",
                type="boolean",
                label="Was your spouse/RDP not a member of your household during the last 6 months of 2025?",
            )
            spouse_not_in_home_last_6m = not_last_6m_val is True
        if spouse_not_in_home_last_6m:
            dep_parent_home = fact(
                context,
                "furnished_over_half_dependent_parent_home",
                type="boolean",
                label="Did you furnish over one-half the household expenses for your dependent mother's or father's home in 2025?",
                description="Applies whether or not your dependent mother or father lived in your home.",
            )
            if dep_parent_home:
                dep_parent_credit = min(round_dollars(line_35 * 0.30), dollars(610))
                if dep_parent_credit > dollars(0):
                    if found == 1:
                        return value(
                            dep_parent_credit,
                            evidence=[form_text, instr_43_45, instr_dep_parent, instr_jchoh_ws],
                        )
                    found = 1

    if sp_14b is None:
        taxpayer_dob = field(context, "ca.source_documents.2025_540.page_1.field_24", type="date")
        is_mfj_shoh = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice") == "married_filing_jointly"
        spouse_dob = field(context, "ca.source_documents.2025_540.page_1.field_25", type="date") if is_mfj_shoh else None
        senior_65_ok = (taxpayer_dob is not None and taxpayer_dob <= date("1961-01-01")) or (
            is_mfj_shoh and spouse_dob is not None and spouse_dob <= date("1961-01-01")
        )
        line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")
        line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
        if (
            senior_65_ok
            and line_17 is not None
            and line_17 <= dollars(98652)
            and line_19 is not None
            and line_19 > dollars(0)
        ):
            senior_hoh_eligible = fact(
                context,
                "qualified_hoh_2023_or_2024_deceased_qualifying_person",
                type="boolean",
                label="Did you qualify as Head of Household in 2023 or 2024 for a qualifying individual who died in 2023 or 2024?",
            )
            if senior_hoh_eligible:
                senior_hoh_credit = min(round_dollars(line_19 * 0.02), dollars(1860))
                if senior_hoh_credit > dollars(0):
                    if found == 1:
                        return value(
                            senior_hoh_credit,
                            evidence=[form_text, instr_43_45, instr_senior_hoh, instr_senior_hoh_ws],
                        )
                    found = 1

    code_197_on_sched_p = False
    if sp_16b is not None:
        sp_c16 = fact(context, "net_tax_carryover_credit_line_16_code", type="text", label="Schedule P (540), Part III, line 16 credit code")
        if sp_c16 == "197" or sp_c16 is None:
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_17b is not None:
        sp_c17 = fact(context, "net_tax_carryover_credit_line_17_code", type="text", label="Schedule P (540), Part III, line 17 credit code")
        if sp_c17 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_18b is not None:
        sp_c18 = fact(context, "net_tax_carryover_credit_line_18_code", type="text", label="Schedule P (540), Part III, line 18 credit code")
        if sp_c18 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p and sp_19b is not None:
        sp_c19 = fact(context, "net_tax_carryover_credit_line_19_code", type="text", label="Schedule P (540), Part III, line 19 credit code")
        if sp_c19 == "197":
            code_197_on_sched_p = True
    if not code_197_on_sched_p:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            description="Answer Yes only if the adoption became final in 2025 and the minor child was both a U.S. citizen or legal resident and in the custody of a California public agency or California political subdivision.",
        )
        if has_adoption:
            adoption_credit = dollars(0)
            cost_1 = fact(
                context,
                "child_adoption_qualifying_costs.child_1",
                type="money",
                label="Qualifying adoption costs for adopted child 1",
                description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses (including prior unsuccessful attempts).",
            )
            if cost_1 is not None and cost_1 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(cost_1 * 0.50), dollars(2500))
            has_second_adoption = fact(
                context,
                "has_second_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Did you have a second qualifying child adoption finalized in 2025?",
            )
            if has_second_adoption:
                cost_2 = fact(
                    context,
                    "child_adoption_qualifying_costs.child_2",
                    type="money",
                    label="Qualifying adoption costs for adopted child 2",
                    description="Directly related adoption agency fees, unreimbursed medical expenses, and adoptive family travel expenses for the second adopted child.",
                )
                if cost_2 is not None and cost_2 > dollars(0):
                    adoption_credit = adoption_credit + min(round_dollars(cost_2 * 0.50), dollars(2500))
                has_more_adoptions = fact(
                    context,
                    "has_additional_qualifying_ca_child_adoptions_2025",
                    type="boolean",
                    label="Did you have additional qualifying child adoptions finalized in 2025 beyond the second child?",
                )
                if has_more_adoptions:
                    extra_adoption_credit = fact(
                        context,
                        "child_adoption_additional_children_credit",
                        type="money",
                        label="Total Child Adoption Costs Credit for additional adopted children beyond the second child, from separate Form 540 Child Adoption Costs worksheets",
                        description="Sum of 50% of qualifying adoption costs (capped at $2,500 per minor child) figured on separate worksheets for each qualifying adopted child beyond the second.",
                    )
                    if extra_adoption_credit is not None and extra_adoption_credit > dollars(0):
                        adoption_credit = adoption_credit + extra_adoption_credit
            if adoption_credit > dollars(0):
                if found == 1:
                    return value(
                        adoption_credit,
                        evidence=[form_text, instr_43_45, instr_adoption, instr_adoption_ws],
                    )
                found = 1

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 2 - found
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(used_a, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(used_b, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(used_c, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(used_d, evidence=[form_text, instr_43_45])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(used_e, evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_1 = fact(context, "special_credit.amount.credit_1_from_external_form", type="money", label="Special credit.amount.credit 1 from external form")
    code_1 = fact(context, "special_credit.code.credit_1_from_external_form", type="text", label="Special credit.code.credit 1 from external form")
    if amount_1 is not None and amount_1 > dollars(0) and not (
        code_1 is not None and (
            (used_a > dollars(0) and code_1 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_1 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_1 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_1 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_1 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(amount_1, evidence=[form_text, instr_43_45])
        needed = needed - 1
    amount_2 = fact(context, "special_credit.amount.credit_2_from_external_form", type="money", label="Special credit.amount.credit 2 from external form")
    code_2 = fact(context, "special_credit.code.credit_2_from_external_form", type="text", label="Special credit.code.credit 2 from external form")
    if amount_2 is not None and amount_2 > dollars(0) and not (
        code_2 is not None and (
            (used_a > dollars(0) and code_2 == fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"))
            or (used_b > dollars(0) and code_2 == fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"))
            or (used_c > dollars(0) and code_2 == fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"))
            or (used_d > dollars(0) and code_2 == fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"))
            or (used_e > dollars(0) and code_2 == fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"))
        )
    ):
        if needed == 1:
            return value(amount_2, evidence=[form_text, instr_43_45])
        needed = needed - 1
    return no_value(evidence=[form_text, instr_43_45])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_1",
    type="text",
    mode="copied",
)
def page_3_taxpayer_name(context):
    name = field(context, "ca.source_documents.2025_540.page_2.field_1", type="text")
    form_quote = embedded("Your name:")
    if name is None:
        return no_value(evidence=[form_quote])
    return value(name, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_2",
    type="text",
    mode="copied",
)
def page_3_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540.page_1.field_7", type="text")
    form_quote = embedded("Your SSN or ITIN:")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0016",
        "Enter your social security number(s) or individual taxpayer identi\ufb01cation\n"
        "number(s) at the top of Form 540, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(ssn, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_3",
    type="money",
    mode="calculated",
    provides="credits_from_schedule_p",
)
def line_45_credits_from_schedule_p(context):
    form_quote = embedded(
        "To claim more than two credits, see instructions. Attach Schedule P (540)."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "To claim more than two credits, use Schedule P (540), Part III. Get Schedule P (540)\n"
        "instructions, \u201cHow to Claim Your Credits.\u201d",
    )

    c_4b = semantic_value(
        context, "prison_inmate_labor_credit_used", type="money", blank="zero"
    )
    c_6b = semantic_value(
        context,
        "excess_tax_carryover_credit_line_6_used",
        type="money",
        blank="zero",
    )
    c_7b = semantic_value(
        context,
        "excess_tax_carryover_credit_line_7_used",
        type="money",
        blank="zero",
    )
    c_8b = semantic_value(
        context,
        "excess_tax_carryover_credit_line_8_used",
        type="money",
        blank="zero",
    )
    c_9b = semantic_value(
        context,
        "excess_tax_carryover_credit_line_9_used",
        type="money",
        blank="zero",
    )
    c_10b = semantic_value(
        context,
        "prior_year_alternative_minimum_tax_credit_used",
        type="money",
        blank="zero",
    )
    c_12b = semantic_value(
        context,
        "joint_custody_head_of_household_credit_used",
        type="money",
        blank="zero",
    )
    c_13b = semantic_value(
        context, "dependent_parent_credit_used", type="money", blank="zero"
    )
    c_14b = semantic_value(
        context,
        "senior_head_of_household_credit_used",
        type="money",
        blank="zero",
    )
    c_16b = semantic_value(
        context,
        "net_tax_carryover_credit_line_16_used",
        type="money",
        blank="zero",
    )
    c_17b = semantic_value(
        context,
        "net_tax_carryover_credit_line_17_used",
        type="money",
        blank="zero",
    )
    c_18b = semantic_value(
        context,
        "net_tax_carryover_credit_line_18_used",
        type="money",
        blank="zero",
    )
    c_19b = semantic_value(
        context,
        "net_tax_carryover_credit_line_19_used",
        type="money",
        blank="zero",
    )
    c_20b = semantic_value(
        context, "other_state_tax_credit_used", type="money", blank="zero"
    )
    c_21b = semantic_value(
        context,
        "pass_through_entity_elective_tax_credit_used",
        type="money",
        blank="zero",
    )

    seen_one = False
    seen_two = False
    more_than_two = False
    total = dollars(0)
    for credit_amount in (
        c_4b,
        c_6b,
        c_7b,
        c_8b,
        c_9b,
        c_10b,
        c_12b,
        c_13b,
        c_14b,
        c_16b,
        c_17b,
        c_18b,
        c_19b,
        c_20b,
        c_21b,
    ):
        if credit_amount > dollars(0):
            if seen_two:
                more_than_two = True
            elif seen_one:
                seen_two = True
            else:
                seen_one = True
            total = total + credit_amount

    if more_than_two:
        return value(total, evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_4",
    type="money",
    mode="calculated",
    provides="nonrefundable_renters_credit",
)
def line_46_nonrefundable_renters_credit(context):
    form_quote = embedded("Nonrefundable Renter\u2019s Credit. See instructions")
    q1_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "1. Were you a resident of California for the entire year in 2025?",
    )
    q2_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "2. Is your California adjusted gross income the amount on line 17:\n\n"
        "$53,994 or less if single or married/RDP \ufb01ling separately; or\n"
        "$107,988 or less if married/RDP \ufb01ling jointly, head of household, or\n"
        "qualifying surviving spouse/RDP?",
    )
    q3_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "3. Did you pay rent, for at least half of 2025, on property (including a mobile\n"
        "home that you owned on rented land) in California, which was your principal\n"
        "residence?",
    )
    q4_q5_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "4. Can you be claimed as a dependent by a parent, foster parent, legal\n"
        "guardian, or any other person in 2025?\n\n"
        "NO.\n"
        "Go to question 6.\n\n"
        "YES.\n"
        "Go to question 5.\n\n"
        "5. For more than half the year in 2025, did you live in the home of the person\n"
        "who can claim you as a dependent?",
    )
    q6_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "6. Was the property you rented exempt from property tax in 2025?\n\n"
        "You do not qualify for this credit if, for more than half of the year, you rented\n"
        "property that was exempt from property taxes.",
    )
    q7_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "7. Did you claim the homeowner\u2019s property tax exemption anytime during\n"
        "2025?\n\n"
        "You do not qualify for this credit if you or your spouse/RDP received a\n"
        "homeowner\u2019s property tax exemption at any time during the year. However, if\n"
        "you lived apart from your spouse/RDP for the entire year and your spouse/RDP\n"
        "received a homeowner\u2019s property tax exemption for a separate residence, then\n"
        "you may claim this credit if you are otherwise quali\ufb01ed.",
    )
    q8_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "8. Were you single in 2025?",
    )
    q9_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "9. Did your spouse/RDP claim the homeowner\u2019s property tax exemption\n"
        "anytime during 2025?",
    )
    q10_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "10. Did you and your spouse/RDP maintain separate residences for the entire\n"
        "year in 2025?",
    )
    q11_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0059",
        "Single, enter $60 on Form 540, line 46.\n"
        "Head of household or qualifying surviving spouse/RDP, enter $120 on\n"
        "Form 540, line 46.\n"
        "Married/RDP \ufb01ling separately: if you and your spouse/RDP lived in the\n"
        "same rental property and both qualify for this credit, one spouse/RDP\n"
        "may claim the full amount of the credit ($120), or each spouse/RDP may\n"
        "claim half the amount ($60 each). If you and your spouse/RDP lived apart\n"
        "for the entire year and you qualify for this credit, you may claim half the\n"
        "amount of the credit ($60). Enter your credit amount on Form 540, line\n"
        "46.\n"
        "Married/RDP \ufb01ling jointly, enter $120 on Form 540, line 46. (Exception: If\n"
        "one spouse/RDP claimed the homeowner\u2019s tax exemption and you lived\n"
        "apart from your spouse/RDP for the entire year, enter $60 on Form 540,\n"
        "line 46.)",
    )

    sp_15b = semantic_value(context, "nonrefundable_renters_credit_used", type="money")
    if sp_15b is not None:
        if sp_15b <= dollars(0):
            return no_value(evidence=[form_quote, q11_instr])
        return value(sp_15b, evidence=[form_quote, q11_instr])

    box_1 = field(context, "ca.source_documents.2025_540.page_1.field_36", type="choice")
    box_2 = field(context, "ca.source_documents.2025_540.page_1.field_37", type="choice")
    box_3 = field(context, "ca.source_documents.2025_540.page_1.field_38", type="choice")
    box_4 = field(context, "ca.source_documents.2025_540.page_1.field_40", type="choice")
    box_5 = field(context, "ca.source_documents.2025_540.page_1.field_41", type="choice")
    line_6 = field(context, "ca.source_documents.2025_540.page_1.field_44", type="boolean")
    line_17 = field(context, "ca.source_documents.2025_540.page_2.field_23", type="money")

    is_single = box_1 == "single"
    is_mfj = box_2 == "married_filing_jointly"
    is_mfs = box_3 == "married_filing_separately"
    is_hoh = box_4 == "head_of_household"
    is_qss = box_5 == "qualifying_surviving_spouse"

    if not (is_single or is_mfj or is_mfs or is_hoh or is_qss) or line_17 is None:
        return no_value(evidence=[form_quote, q2_instr, q11_instr])

    if is_single or is_mfs:
        agi_limit = dollars(53994)
    else:
        agi_limit = dollars(107988)

    if line_17 > agi_limit:
        return no_value(evidence=[form_quote, q2_instr, q11_instr])

    ca_resident_all_year = fact(
        context,
        "renters_credit.ca_resident_entire_year",
        type="boolean",
        label="Were you a resident of California for the entire year in 2025?",
        description="Military personnel who are not legal residents of California do not qualify, though a spouse/RDP who was a California resident during 2025 may qualify.",
    )
    if not ca_resident_all_year:
        return no_value(evidence=[form_quote, q1_instr, q2_instr, q11_instr])

    paid_rent_half_year = fact(
        context,
        "renters_credit.paid_rent_at_least_half_year",
        type="boolean",
        label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        description="Includes a mobile home that you owned on rented land in California.",
    )
    if not paid_rent_half_year:
        return no_value(evidence=[form_quote, q2_instr, q3_instr, q11_instr])

    if line_6:
        if is_mfj:
            both_dependents = fact(
                context,
                "both_spouses_can_be_claimed_as_dependents",
                type="boolean",
                label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
            )
            if both_dependents:
                taxpayer_is_dependent = True
            else:
                spouse_is_dependent = fact(
                    context,
                    "spouse_can_be_claimed_as_dependent",
                    type="boolean",
                    label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent on someone else's tax return?",
                )
                taxpayer_is_dependent = not spouse_is_dependent
        else:
            taxpayer_is_dependent = True

        if taxpayer_is_dependent:
            lived_with_claimer = fact(
                context,
                "renters_credit.lived_in_home_of_claiming_person_over_half_year",
                type="boolean",
                label="Did you live for more than half of 2025 in the home of the person who can claim you as a dependent?",
            )
            if lived_with_claimer:
                return no_value(evidence=[form_quote, q2_instr, q4_q5_instr, q11_instr])

    property_exempt = fact(
        context,
        "renters_credit.rented_property_exempt_from_property_tax",
        type="boolean",
        label="Was the property you rented exempt from property tax for more than half of 2025?",
        description="Answer No if you or your landlord paid possessory interest taxes for the property you rented.",
    )
    if property_exempt:
        return no_value(evidence=[form_quote, q2_instr, q6_instr, q11_instr])

    taxpayer_homeowner_exemption = fact(
        context,
        "renters_credit.taxpayer_claimed_homeowner_exemption",
        type="boolean",
        label="Did you claim the homeowner's property tax exemption anytime during 2025?",
    )
    if taxpayer_homeowner_exemption:
        if not is_mfj:
            return no_value(evidence=[form_quote, q2_instr, q7_instr, q11_instr])
        spouse_homeowner_exemption = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
        )
        if spouse_homeowner_exemption:
            return no_value(evidence=[form_quote, q2_instr, q7_instr, q9_instr, q11_instr])
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if not lived_apart:
            return no_value(evidence=[form_quote, q2_instr, q7_instr, q10_instr, q11_instr])
        return value(
            dollars(60),
            evidence=[form_quote, q2_instr, q7_instr, q10_instr, q11_instr],
        )

    if is_single:
        return value(
            dollars(60),
            evidence=[form_quote, q2_instr, q8_instr, q11_instr],
        )

    if is_qss:
        return value(
            dollars(120),
            evidence=[form_quote, q2_instr, q11_instr],
        )

    if is_hoh:
        married_in_2025 = fact(
            context,
            "renters_credit.married_or_rdp_in_2025",
            type="boolean",
            label="Were you married or in a registered domestic partnership (RDP) in 2025?",
        )
        if married_in_2025:
            spouse_homeowner_exemption = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            )
            if spouse_homeowner_exemption:
                lived_apart = fact(
                    context,
                    "lived_apart_from_spouse_all_year",
                    type="boolean",
                    label="Lived apart from spouse/RDP at all times during the year",
                )
                if not lived_apart:
                    return no_value(
                        evidence=[form_quote, q2_instr, q9_instr, q10_instr, q11_instr]
                    )
        return value(
            dollars(120),
            evidence=[form_quote, q2_instr, q11_instr],
        )

    if is_mfj:
        spouse_homeowner_exemption = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
        )
        if spouse_homeowner_exemption:
            lived_apart = fact(
                context,
                "lived_apart_from_spouse_all_year",
                type="boolean",
                label="Lived apart from spouse/RDP at all times during the year",
            )
            if not lived_apart:
                return no_value(
                    evidence=[form_quote, q2_instr, q9_instr, q10_instr, q11_instr]
                )
            return value(
                dollars(60),
                evidence=[form_quote, q2_instr, q9_instr, q10_instr, q11_instr],
            )
        return value(
            dollars(120),
            evidence=[form_quote, q2_instr, q11_instr],
        )

    spouse_homeowner_exemption = fact(
        context,
        "renters_credit.spouse_claimed_homeowner_exemption",
        type="boolean",
        label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
    )
    lived_apart = fact(
        context,
        "lived_apart_from_spouse_all_year",
        type="boolean",
        label="Lived apart from spouse/RDP at all times during the year",
    )
    if spouse_homeowner_exemption:
        if not lived_apart:
            return no_value(
                evidence=[form_quote, q2_instr, q9_instr, q10_instr, q11_instr]
            )
        return value(
            dollars(60),
            evidence=[form_quote, q2_instr, q9_instr, q10_instr, q11_instr],
        )

    if lived_apart:
        return value(
            dollars(60),
            evidence=[form_quote, q2_instr, q11_instr],
        )

    mfs_allocation = choice(
        context,
        "renters_credit.mfs_credit_allocation",
        label="Renter's credit share (married/RDP filing separately)",
        description="If you and your spouse/RDP lived in the same rental property and both qualify, one spouse/RDP may claim $120 or each may claim $60.",
        options={
            "half_60": "Claim half ($60)",
            "full_120": "Claim full credit ($120)",
            "none_0": "Spouse/RDP claims full credit ($0)",
        },
    )
    if mfs_allocation == "full_120":
        return value(
            dollars(120),
            evidence=[form_quote, q2_instr, q11_instr],
        )
    if mfs_allocation == "half_60":
        return value(
            dollars(60),
            evidence=[form_quote, q2_instr, q11_instr],
        )
    return no_value(evidence=[form_quote, q2_instr, q11_instr])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_5",
    type="money",
    mode="calculated",
    provides="total_credits",
)
def line_47_total_credits(context):
    form_quote = embedded("Add line 40 through line 46. These are your total credits")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0036",
        "To claim more than two credits, use Schedule P (540), Part III.",
    )
    line_40 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_37",
        type="money",
        blank="zero",
    )
    line_45 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_3",
        type="money",
    )
    line_46 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_4",
        type="money",
        blank="zero",
    )
    if line_45 is not None:
        total = line_40 + line_45 + line_46
    else:
        line_43 = field(
            context,
            "ca.source_documents.2025_540.page_2.field_40",
            type="money",
            blank="zero",
        )
        line_44 = field(
            context,
            "ca.source_documents.2025_540.page_2.field_43",
            type="money",
            blank="zero",
        )
        total = line_40 + line_43 + line_44 + line_46
    return value(total, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_6",
    type="money",
    mode="calculated",
    provides="tax_less_credits",
)
def line_48_tax_less_credits(context):
    form_quote = embedded(
        "Subtract line 47 from line 35. If less than zero, enter -0-"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0042",
        "Subtract the amount on line 47 from the amount on line 35. Enter the result on line\n"
        "48. If the amount on line 47 is more than the amount on line 35, enter -0-.",
    )
    line_35 = field(
        context,
        "ca.source_documents.2025_540.page_2.field_36",
        type="money",
    )
    line_47 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_5",
        type="money",
        blank="zero",
    )
    if line_35 is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(max(dollars(0), line_35 - line_47), evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_7",
    type="money",
    mode="calculated",
    provides="form540.alternative_minimum_tax",
)
def line_61_alternative_minimum_tax(context):
    form_quote = embedded("Alternative Minimum Tax. Attach Schedule P (540)")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "Get Schedule P (540) for more information.",
    )
    amt_after_comm_solar = semantic_value(
        context,
        "tax_balance_after_commercial_solar_energy_credit_carryover",
        type="money",
    )
    if amt_after_comm_solar is not None:
        return value(amt_after_comm_solar, evidence=[form_quote, instr_quote])
    amt_after_solar = semantic_value(
        context,
        "tax_balance_after_solar_energy_credit_carryover",
        type="money",
    )
    if amt_after_solar is not None:
        return value(amt_after_solar, evidence=[form_quote, instr_quote])
    amt = semantic_value(
        context,
        "alternative_minimum_tax",
        type="money",
    )
    if amt is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(amt, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_8",
    type="money",
    mode="calculated",
    provides="behavioral_health_services_tax",
)
def line_62_behavioral_health_services_tax(context):
    form_text = embedded("62 Behavioral Health Services Tax. See instructions • 62")
    src_intro = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "If your taxable income is more than $1,000,000, compute the Behavioral Health\nServices Tax using whole dollars only:",
    )
    src_less = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "2. Less: $(1,000,000)",
    )
    src_rate = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "4. Tax rate – 1%: .01",
    )
    src_mult = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "5. Behavioral Health Services Tax – Multiply line 3 by line 4. Enter this amount\nhere and on line 62.",
    )
    line_19 = field(context, "ca.source_documents.2025_540.page_2.field_25", type="money")
    p3a = semantic_value(context, "ca.form5870a.part_3.section_a.line_6", type="money", blank="zero")
    p3b = semantic_value(context, "ca.form5870a.part_3.section_b.line_6", type="money", blank="zero")
    extra = dollars(0)
    if p3a is not None:
        extra = extra + p3a
    if p3b is not None:
        extra = extra + p3b
    bhst = dollars(0)
    if line_19 is not None and line_19 > dollars(1000000):
        bhst = round_dollars((line_19 - dollars(1000000)) * 0.01)
    total = bhst + extra
    if total == dollars(0):
        return no_value(evidence=[form_text, src_intro])
    return value(total, evidence=[form_text, src_intro, src_less, src_rate, src_mult])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_9",
    type="money",
    mode="calculated",
    provides="other_taxes_and_credit_recapture",
)
def line_63_other_taxes_and_credit_recapture(context):
    form_text = embedded("63 Other taxes and credit recapture. See instructions • 63")
    src_3805p = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "If required to report additional tax, report it on line 63 and write “FTB 3805P” to the\nleft of the amount.",
    )
    src_recap = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "Include the additional tax for credit recapture, if any, on line 63.",
    )
    src_nqdc = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0043",
        "Include the additional tax, if any, on line 63.",
    )
    total = dollars(0)
    a1 = semantic_value(context, "early_distribution_additional_tax_due", type="money", blank="zero")
    if a1 is not None:
        total = total + a1
    a2 = semantic_value(context, "education_able_distributions_additional_tax_due", type="money", blank="zero")
    if a2 is not None:
        total = total + a2
    a3 = semantic_value(context, "archer_msa_additional_tax_due", type="money", blank="zero")
    if a3 is not None:
        total = total + a3
    a3b = semantic_value(context, "medicare_advantage_msa_additional_tax_due", type="money", blank="zero")
    if a3b is not None:
        total = total + a3b
    a4 = semantic_value(context, "credit_recapture_amount_farmworker_housing", type="money", blank="zero")
    if a4 is not None:
        total = total + a4
    a5 = semantic_value(context, "credit_recapture_amount_environmental_tax", type="money", blank="zero")
    if a5 is not None:
        total = total + a5
    other = fact(
        context,
        "other_taxes_and_credit_recapture_not_on_package_forms",
        type="money",
        label="Other taxes and credit recapture not figured on other forms",
        description="Only amounts not already from FTB 3805P lines 4, 8, 10b or FTB 3540 lines 2a/2b: IRC 409A NQDC additional tax, IRC Section 453A interest, credit recapture from FTB 3531, FTB 3554, or FTB 3835, and Medicare Advantage MSA additional tax from federal Form 8853, line 13b.",
    )
    if other is not None:
        total = total + other
    if total == dollars(0):
        return no_value(evidence=[form_text, src_3805p, src_recap])
    return value(total, evidence=[form_text, src_3805p, src_recap, src_nqdc])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_10",
    type="money",
    mode="calculated",
    provides="total_tax",
)
def line_64_total_tax(context):
    source = embedded("64 Add line 48, line 61, line 62, and line 63. This is your total tax. • 64")
    line_48 = field(context, "ca.source_documents.2025_540.page_3.field_6", type="money")
    line_61 = field(context, "ca.source_documents.2025_540.page_3.field_7", type="money", blank="zero")
    line_62 = field(context, "ca.source_documents.2025_540.page_3.field_8", type="money", blank="zero")
    line_63 = field(context, "ca.source_documents.2025_540.page_3.field_9", type="money", blank="zero")
    if line_48 is None:
        return no_value(evidence=[source])
    return value(line_48 + line_61 + line_62 + line_63, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_11",
    type="money",
    mode="user_entry",
)
def line_71_ca_income_tax_withheld(context):
    withheld = fact(
        context,
        "ca_income_tax_withheld",
        type="money",
        label="California income tax withheld",
        description="Total California income tax withheld from Forms W-2 (box 17), W-2G, and 1099s. Do not include Form 592-B or 593 withholding.",
    )
    source = embedded("71 California income tax withheld. See instructions • 71")
    src_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0044",
        "Enter the total California income tax withheld from the following federal forms and",
    )
    if withheld is None:
        return no_value(evidence=[source, src_instr])
    return value(withheld, evidence=[source, src_instr])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_12",
    type="money",
    mode="calculated",
    provides="estimated_tax_and_other_payments",
)
def line_72_estimated_tax_and_other_payments(context):
    form_text = embedded("72 2025 California estimated tax and other payments. See instructions • 72")
    src_total = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0044",
        "Payment you sent with form FTB 3519, Payment for Automatic Extension for\nIndividuals.",
    )
    src_es = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0044",
        "California estimated tax payments you made using 2025 Form 540-ES,\nelectronic funds withdrawal, Web Pay, or credit card.",
    )
    ext_payment = semantic_value(context, "form3519_payment_amount", type="money", blank="zero")
    if ext_payment is None:
        ext_payment = dollars(0)
    other = fact(
        context,
        "ca_estimated_tax_payments_other",
        type="money",
        label="2025 California estimated tax payments (excluding FTB 3519 extension payment)",
        description="Total of 2025 Form 540-ES, electronic funds withdrawal, Web Pay, or credit card estimated payments; 2024 overpayment applied to 2025 estimated tax; and estimated payments made on your behalf shown on Schedule K-1 (541) or Schedule K-1 (100S).",
    )
    if other is None:
        other = dollars(0)
    total = ext_payment + other
    if total == dollars(0):
        return no_value(evidence=[form_text, src_es, src_total])
    return value(total, evidence=[form_text, src_es, src_total])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_13",
    type="money",
    mode="user_entry",
)
def withholding_form_592b_or_593(context):
    withholding = fact(
        context,
        "withholding_form_592b_or_593",
        type="money",
        label="Withholding (Form 592-B and/or Form 593). See instructions.",
    )
    source = embedded("Withholding (Form 592-B and/or Form 593). See instructions.")
    if withholding is None:
        return no_value(evidence=[source])
    return value(withholding, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_14",
    type="money",
    mode="user_entry",
)
def refundable_motion_picture_credit(context):
    credit = fact(
        context,
        "refundable_motion_picture_credit",
        type="money",
        label="Refundable Program 4.0 California Motion Picture and Television Production Credit. See instructions",
    )
    source = embedded(
        "Refundable Program 4.0 California Motion Picture and Television Production Credit."
    )
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_15",
    type="money",
    mode="copied",
)
def earned_income_tax_credit(context):
    credit = semantic_value(
        context, "california_earned_income_tax_credit", type="money"
    )
    source = embedded("75 Earned Income Tax Credit (EITC). See instructions")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_16",
    type="money",
    mode="copied",
)
def young_child_tax_credit(context):
    credit = semantic_value(context, "young_child_tax_credit", type="money")
    source = embedded("76 Young Child Tax Credit (YCTC). See instructions")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_17",
    type="money",
    mode="copied",
)
def foster_youth_tax_credit(context):
    credit = semantic_value(context, "foster_youth_tax_credit", type="money")
    source = embedded("77 Foster Youth Tax Credit (FYTC). See instructions")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_18",
    type="money",
    mode="calculated",
    provides="total_payments",
)
def line_78_total_payments(context):
    line_71 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_72 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_12",
        type="money",
        blank="zero",
    )
    line_73 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_13",
        type="money",
        blank="zero",
    )
    line_74 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_75 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_76 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_77 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_17",
        type="money",
        blank="zero",
    )
    claim_of_right_credit = fact(
        context,
        "claim_of_right_credit_irc_1341",
        type="money",
        label="California Claim of Right tax credit (IRC 1341)",
        description="Optional California IRC Section 1341 Claim of Right tax credit figured under the Schedule CA (540), Part II, line 16 instructions for amounts repaid that were originally included in prior-year California taxable income.",
    )
    if claim_of_right_credit is None:
        claim_of_right_credit = dollars(0)

    form_quote = embedded(
        "Add line 71 through line 77. These are your total payments."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0044",
        "Claim of Right: If you are claiming the tax credit on your California tax return,\n"
        "include the amount of the credit in the total for this line. Write in \u201cIRC 1341\u201d and the\n"
        "amount of the credit to the left of the amount column.",
    )

    total = (
        line_71
        + line_72
        + line_73
        + line_74
        + line_75
        + line_76
        + line_77
        + claim_of_right_credit
    )
    return value(total, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_19",
    type="money",
    mode="calculated",
    provides="use_tax",
)
def line_91_use_tax(context):
    form_quote = embedded("Use Tax. Do not leave blank. See instructions")
    required_entry_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "You are required to enter a number on this line. If the amount due is zero, you must\n"
        "check the applicable box to indicate that you either owe no use tax, or you paid your\n"
        "use tax obligation directly to the California Department of Tax and Fee\n"
        "Administration.",
    )
    amended_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0086",
        "Use Tax \u2013 Do not amend your return to correct a use tax error reported on your\n"
        "original tax return. Enter the amount from your original return.",
    )
    worksheet_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "Use Tax Worksheet (See Instructions Below)\n\n"
        "Use whole dollars only\n\n"
        "1. Enter purchases from out-of-state sellers made without payment of California\n"
        "sales/use tax. If you choose to estimate the use tax due on individual, non-\n"
        "business items purchased for less than $1,000 each, only enter purchases of\n"
        "items with a purchase price of $1,000 or more plus items purchased for use in\n"
        "a trade or business not registered with the California Department of Tax and\n"
        "Fee Administration.\n"
        "2. Enter the applicable sales and use tax rate.\n\n"
        "3. Multiply Line 1 by the tax rate on Line 2. Enter result here.\n"
        "4. If you choose to estimate the use tax due on individual, non-business items\n"
        "purchased for less than $1,000 each, enter the use tax amount due from the\n"
        "Estimated Use Tax Lookup Table. If all of your purchases are included in Line 1,\n"
        "enter -0-.\n\n"
        "5. Add Lines 3 and 4. This is your total use tax.\n"
        "6. Enter any sales or use tax you paid to another state for purchases included on\n"
        "Line 1. See worksheet instructions below.\n"
        "7. Subtract Line 6 from Line 5. This is the total use tax due. Enter the amount due\n"
        "on Line 91. If the amount is less than zero, enter -0-.",
    )
    credit_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "This is a credit for tax paid to other states on purchases reported on Line 1. You\n"
        "cannot claim a credit for more than the amount of use tax that is imposed on your\n"
        "use of property in this state.",
    )
    table_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "Simply include the use tax\n"
        "liability that corresponds to your California Adjusted Gross Income (found on Line\n"
        "17) and enter it on Line 91.",
    )
    table_over_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "More than $199,999\nMultiply AGI by 0.010% (x 0.0001)",
    )
    mfs_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "If your \ufb01ling status is \u201cmarried/RDP \ufb01ling separately,\u201d you may elect to report\n"
        "one-half of the use tax due or the entire amount on your income tax return.",
    )

    is_amended = field(
        context,
        "ca.source_documents.2025_540.page_1.field_1",
        type="boolean",
    )
    if is_amended:
        original_use_tax = fact(
            context,
            "use_tax.original_return_amount",
            type="money",
            label="Use tax reported on your original 2025 Form 540, line 91",
            description="Enter the use tax amount reported on line 91 of your original 2025 Form 540. Do not amend Form 540 to revise use tax; contact CDTFA for use tax changes.",
        )
        if original_use_tax is None:
            return value(dollars(0), evidence=[form_quote, amended_quote])
        return value(
            round_dollars(original_use_tax),
            evidence=[form_quote, amended_quote],
        )

    has_unpaid_use_tax = fact(
        context,
        "use_tax.has_reportable_unpaid_purchases",
        type="boolean",
        label="Do you owe California use tax on 2025 out-of-state purchases to report on Form 540?",
        description="Answer Yes if you made taxable out-of-state purchases in 2025 for use in California without paying California sales or use tax and have not already paid the use tax directly to CDTFA. Exclude vehicles, vessels, aircraft, and business purchases if registered or required to be registered with CDTFA.",
    )
    if not has_unpaid_use_tax:
        return value(dollars(0), evidence=[form_quote, required_entry_quote])

    use_lookup_table = election(
        context,
        "use_tax.elect_estimated_lookup_table",
        label="Use the Estimated Use Tax Lookup Table for individual non-business items under $1,000?",
        description="Elect Yes if you purchased individual non-business items for less than $1,000 each and choose to estimate the use tax on those items using the Estimated Use Tax Lookup Table based on your California AGI.",
    )

    if use_lookup_table:
        line_17 = field(
            context,
            "ca.source_documents.2025_540.page_2.field_23",
            type="money",
            blank="zero",
        )
        if line_17 <= dollars(199999):
            lookup_agi = line_17 if line_17 >= dollars(0) else dollars(0)
            table_val = lookup(
                context,
                "ca.form540.estimated_use_tax_lookup_table",
                keys=[lookup_agi],
                type="money",
                column="use_tax_liability",
            )
            line_4 = table_val if table_val is not None else dollars(0)
        else:
            line_4 = round_dollars(line_17 * 0.0001)

        has_worksheet_purchases = fact(
            context,
            "use_tax.has_items_1000_or_more_or_business_purchases",
            type="boolean",
            label="Did you also purchase individual items for $1,000 or more each or reportable trade/business items?",
            description="Answer Yes if you owe use tax on individual items with a purchase price of $1,000 or more each, or items purchased for use in a trade or business not registered or required to be registered with CDTFA.",
        )
    else:
        line_4 = dollars(0)
        has_worksheet_purchases = True

    if has_worksheet_purchases:
        line_1_raw = fact(
            context,
            "use_tax.worksheet_purchases_subject_to_tax",
            type="money",
            label="Purchases from out-of-state sellers subject to use tax (Use Tax Worksheet, line 1)",
            description="Total purchase price (including handling charges, excluding other states' sales/use tax; for hand-carried foreign travel goods, only the excess over the $800 per-person exemption) of taxable out-of-state purchases. If using the Estimated Use Tax Lookup Table for non-business items under $1,000, enter only items of $1,000 or more each plus reportable business purchases.",
        )
        line_1 = (
            round_dollars(line_1_raw)
            if line_1_raw is not None and line_1_raw > dollars(0)
            else dollars(0)
        )
        if line_1 > dollars(0):
            line_2 = fact(
                context,
                "use_tax.local_sales_and_use_tax_rate",
                type="rate",
                label="Applicable California sales and use tax rate (Use Tax Worksheet, line 2)",
                description="Sales and use tax rate (as a decimal, e.g., 0.0825 for 8.25%) for the California location where the property was used, stored, consumed, or given away.",
            )
            if line_2 is None:
                line_3 = dollars(0)
            else:
                line_3 = round_dollars(line_1 * line_2)
            other_state_tax_raw = fact(
                context,
                "use_tax.other_state_tax_paid",
                type="money",
                label="Credit for sales or use tax paid to another state (Use Tax Worksheet, line 6)",
                description="Sales or use tax paid to another state for purchases included on Use Tax Worksheet, line 1. For each purchase, you cannot claim a credit for more than the California use tax imposed on that purchase.",
            )
            other_state_tax = (
                round_dollars(other_state_tax_raw)
                if other_state_tax_raw is not None
                and other_state_tax_raw > dollars(0)
                else dollars(0)
            )
            line_6 = min(other_state_tax, line_3)
        else:
            line_3 = dollars(0)
            line_6 = dollars(0)
    else:
        line_3 = dollars(0)
        line_6 = dollars(0)

    line_5 = line_3 + line_4
    line_7 = max(dollars(0), line_5 - line_6)

    mfs_box = field(
        context,
        "ca.source_documents.2025_540.page_1.field_38",
        type="choice",
    )
    if mfs_box == "married_filing_separately" and line_7 > dollars(0):
        report_half = election(
            context,
            "use_tax.elect_mfs_report_one_half",
            label="Elect to report one-half of the use tax due (married/RDP filing separately)?",
            description="If married/RDP filing separately, you may elect to report one-half of the use tax due on your income tax return (with your spouse/RDP reporting the remaining half) or report the entire amount.",
        )
        if report_half:
            return value(
                round_dollars(line_7 * 0.5),
                evidence=[
                    form_quote,
                    required_entry_quote,
                    worksheet_quote,
                    credit_quote,
                    table_quote,
                    table_over_quote,
                    mfs_quote,
                ],
            )

    return value(
        line_7,
        evidence=[
            form_quote,
            required_entry_quote,
            worksheet_quote,
            credit_quote,
            table_quote,
            table_over_quote,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_20",
    type="choice",
    mode="choice",
)
def line_91_zero_use_tax_no_use_tax_owed(context):
    form_prefix = embedded("If line 91 is zero, check if:")
    form_option = embedded("No use tax is owed.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "You are required to enter a number on this line. If the amount due is zero, you must\n"
        "check the applicable box to indicate that you either owe no use tax, or you paid your\n"
        "use tax obligation directly to the California Department of Tax and Fee\n"
        "Administration.",
    )
    line_91 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_19",
        type="money",
    )
    if line_91 is None or line_91 != dollars(0):
        return no_value(evidence=[form_prefix, form_option, instr_quote])
    reason = choice(
        context,
        "zero_use_tax_reason",
        label="Reason line 91 (use tax) is zero",
        description="If line 91 is zero, indicate whether no use tax is owed or you paid your use tax obligation directly to CDTFA.",
        options={
            "no_use_tax_owed": "No use tax is owed.",
            "paid_use_tax_directly_to_cdtfa": "You paid your use tax obligation directly to CDTFA.",
        },
    )
    if reason == "no_use_tax_owed":
        return value(
            "no_use_tax_owed",
            evidence=[form_prefix, form_option, instr_quote],
        )
    return no_value(evidence=[form_prefix, form_option, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_21",
    type="choice",
    mode="choice",
)
def line_91_zero_use_tax_paid_directly_to_cdtfa(context):
    form_prefix = embedded("If line 91 is zero, check if:")
    form_option = embedded("You paid your use tax obligation directly to CDTFA.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0045",
        "You are required to enter a number on this line. If the amount due is zero, you must\n"
        "check the applicable box to indicate that you either owe no use tax, or you paid your\n"
        "use tax obligation directly to the California Department of Tax and Fee\n"
        "Administration.",
    )
    line_91 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_19",
        type="money",
    )
    if line_91 is None or line_91 != dollars(0):
        return no_value(evidence=[form_prefix, form_option, instr_quote])
    reason = choice(
        context,
        "zero_use_tax_reason",
        label="Reason line 91 (use tax) is zero",
        description="If line 91 is zero, indicate whether no use tax is owed or you paid your use tax obligation directly to CDTFA.",
        options={
            "no_use_tax_owed": "No use tax is owed.",
            "paid_use_tax_directly_to_cdtfa": "You paid your use tax obligation directly to CDTFA.",
        },
    )
    if reason == "paid_use_tax_directly_to_cdtfa":
        return value(
            "paid_use_tax_directly_to_cdtfa",
            evidence=[form_prefix, form_option, instr_quote],
        )
    return no_value(evidence=[form_prefix, form_option, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_22",
    type="boolean",
    mode="user_entry",
)
def had_full_year_health_care_coverage(context):
    coverage = fact(
        context,
        "had_full_year_health_care_coverage",
        type="boolean",
        label="If you and your household had full-year health care coverage, check the box. See instructions. Medicare Part A or C coverage is qualifying health care coverage.",
    )
    return value(
        coverage,
        evidence=[
            embedded("If you and your household had full-year health care coverage, check the box."),
            embedded("See instructions. Medicare Part A or C coverage is qualifying health care coverage."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_23",
    type="money",
    mode="copied",
)
def individual_shared_responsibility_penalty(context):
    source = embedded("Individual Shared Responsibility (ISR) Penalty. See instructions")
    source_inst = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0046",
        "Enter your individual shared responsibility penalty from form FTB 3853, Part IV,\nline 1.",
    )
    full_year = field(context, "ca.source_documents.2025_540.page_3.field_22", type="boolean")
    if full_year:
        return no_value(evidence=[source, source_inst])
    penalty = semantic_value(
        context, "individual_shared_responsibility_penalty", type="money"
    )
    if penalty is None:
        return no_value(evidence=[source, source_inst])
    return value(penalty, evidence=[source, source_inst])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_24",
    type="money",
    mode="calculated",
    provides="payments_balance",
)
def payments_balance(context):
    line_78 = field(
        context, "ca.source_documents.2025_540.page_3.field_18", type="money"
    )
    line_91 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_19",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Payments balance. If line 78 is more than line 91, subtract line 91 from line 78"
    )
    if line_78 is None:
        return no_value(evidence=[source])
    if line_78 > line_91:
        return value(line_78 - line_91, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_25",
    type="money",
    mode="calculated",
    provides="use_tax_balance",
)
def use_tax_balance(context):
    line_78 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_18",
        type="money",
        blank="zero",
    )
    line_91 = field(
        context, "ca.source_documents.2025_540.page_3.field_19", type="money"
    )
    source = embedded(
        "Use Tax balance. If line 91 is more than line 78, subtract line 78 from line 91"
    )
    if line_91 is None:
        return no_value(evidence=[source])
    if line_91 > line_78:
        return value(line_91 - line_78, evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_26",
    type="money",
    mode="calculated",
    provides="payments_after_individual_shared_responsibility_penalty",
)
def payments_after_individual_shared_responsibility_penalty(context):
    line_92 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_23",
        type="money",
        blank="zero",
    )
    line_93 = field(
        context, "ca.source_documents.2025_540.page_3.field_24", type="money"
    )
    source = embedded(
        "Payments after Individual Shared Responsibility Penalty. If line 93 is more than line 92,"
    )
    source_sub = embedded("subtract line 92 from line 93.")
    if line_93 is None:
        return no_value(evidence=[source, source_sub])
    if line_93 > line_92:
        return value(line_93 - line_92, evidence=[source, source_sub])
    return no_value(evidence=[source, source_sub])

@field_rule(
    target="ca.source_documents.2025_540.page_3.field_27",
    type="money",
    mode="calculated",
    provides="individual_shared_responsibility_penalty_balance",
)
def individual_shared_responsibility_penalty_balance(context):
    line_92 = field(
        context, "ca.source_documents.2025_540.page_3.field_23", type="money"
    )
    line_93 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_24",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Individual Shared Responsibility Penalty Balance. If line 92 is more than line 93,"
    )
    source_sub = embedded("subtract line 93 from line 92.")
    if line_92 is None:
        return no_value(evidence=[source, source_sub])
    if line_92 > line_93:
        return value(line_92 - line_93, evidence=[source, source_sub])
    return no_value(evidence=[source, source_sub])


@field_rule(
    target="ca.source_documents.2025_540.page_3.field_28",
    type="money",
    mode="calculated",
    provides="overpaid_tax",
)
def overpaid_tax(context):
    line_64 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_95 = field(
        context, "ca.source_documents.2025_540.page_3.field_26", type="money"
    )
    form_quote = embedded(
        "Overpaid tax. If line 95 is more than line 64, subtract line 64 from line 95."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0047",
        "If the amount on line 95 is more than the amount on line 64, your payments and\n"
        "credits are more than your tax. Subtract the amount on line 64 from the amount on\n"
        "line 95. Enter the result on line 97.",
    )
    if line_95 is None:
        return no_value(evidence=[form_quote, instr_quote])
    if line_95 > line_64:
        return value(line_95 - line_64, evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_1",
    type="text",
    mode="copied",
)
def page_4_taxpayer_name(context):
    name = field(context, "ca.source_documents.2025_540.page_2.field_1", type="text")
    form_quote = embedded("Your name:")
    if name is None:
        return no_value(evidence=[form_quote])
    return value(name, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_2",
    type="text",
    mode="copied",
)
def page_4_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540.page_1.field_7", type="text")
    form_quote = embedded("Your SSN or ITIN:")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0016",
        "Enter your social security number(s) or individual taxpayer identi\ufb01cation\n"
        "number(s) at the top of Form 540, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(ssn, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_3",
    type="money",
    mode="calculated",
    provides="overpaid_tax_applied_to_estimated_tax",
)
def overpaid_tax_applied_to_estimated_tax(context):
    is_amended = field(
        context, "ca.source_documents.2025_540.page_1.field_1", type="boolean"
    )
    line_97 = field(
        context, "ca.source_documents.2025_540.page_3.field_28", type="money"
    )
    form_quote = embedded(
        "98 Amount of line 97 you want applied to your 2026 estimated tax"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0047",
        "Apply all or part of the amount on line 97 to your estimated tax for 2026. Enter on\n\n"
        "line 98 the amount of line 97 that you want applied to your 2026 estimated tax.",
    )
    amended_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0086",
        "Amount You Want Applied To Your 2026 Estimated Tax \u2013 Enter zero on amended\n"
        "Form 540, line 98 and get the instructions for Schedule X for the actual amount\n"
        "you want applied to your 2026 estimated tax.",
    )
    if is_amended:
        return value(dollars(0), evidence=[form_quote, amended_quote])
    if line_97 is None or line_97 <= dollars(0):
        return no_value(evidence=[form_quote, instr_quote])
    amount = fact(
        context,
        "elected_overpayment_applied_to_2026_estimated_tax",
        type="money",
        label="Amount of line 97 you want applied to your 2026 estimated tax",
        description="Amount of your overpaid tax on Form 540, line 97 that you elect to apply to your 2026 estimated tax.",
    )
    if amount is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(
        min(max(dollars(0), amount), line_97),
        evidence=[form_quote, instr_quote],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_4.field_4",
    type="money",
    mode="calculated",
    provides="overpaid_tax_available_this_year",
)
def line_99_overpaid_tax_available_this_year(context):
    line_97 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_28",
        type="money",
    )
    line_98 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_3",
        type="money",
        blank="zero",
    )
    form_quote = embedded(
        "Overpaid tax available this year. Subtract line 98 from line 97"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0047",
        "If you entered an amount on line 98, subtract it from the amount on line 97. Enter\n"
        "the result on line 99.",
    )
    if line_97 is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(line_97 - line_98, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_5",
    type="money",
    mode="calculated",
    provides="tax_due",
)
def line_100_tax_due(context):
    line_64 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_10",
        type="money",
    )
    line_95 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_26",
        type="money",
        blank="zero",
    )
    form_quote = embedded(
        "100 Tax due. If line 95 is less than line 64, subtract line 95 from line 64"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0047",
        "If the amount on line 95 is less than the amount on line 64, subtract the amount on\n"
        "line 95 from the amount on line 64. Enter the result on line 100.",
    )
    if line_64 is None:
        return no_value(evidence=[form_quote, instr_quote])
    if line_95 < line_64:
        return value(line_64 - line_95, evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_6",
    type="money",
    mode="calculated",
    provides="contributions.california_seniors_special_fund",
)
def code_400_california_seniors_special_fund(context):
    line_9 = field(
        context,
        "ca.source_documents.2025_540.page_1.field_50",
        type="money",
    )
    form_quote = embedded("California Seniors Special Fund. See instructions.")
    senior_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0023",
        "You may\n"
        "contribute all or part of this credit to the California Seniors Special Fund.",
    )
    fund_instr = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0060",
        "If you and/or your spouse/RDP are 65 years of age or older as of January 1, 2026,\n"
        "and claim the Senior Exemption Credit, you may make a combined total\n"
        "contribution of up to $306 or $153 per spouse/RDP.",
    )
    if line_9 is None or line_9 <= dollars(0):
        return no_value(evidence=[form_quote, senior_instr, fund_instr])
    contribution = fact(
        context,
        "elected_california_seniors_special_fund_contribution",
        type="money",
        label="California Seniors Special Fund voluntary contribution",
        description="Voluntary contribution to the California Seniors Special Fund, up to your Senior Exemption Credit on Form 540, line 9 ($153 per qualifying senior, up to $306).",
    )
    if contribution is None or contribution <= dollars(0):
        return no_value(evidence=[form_quote, senior_instr, fund_instr])
    return value(
        min(contribution, line_9),
        evidence=[form_quote, senior_instr, fund_instr],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_7",
    type="money",
    mode="user_entry",
)
def code_401_alzheimers_disease_and_related_dementia_contribution(context):
    contribution = fact(
        context,
        "contributions.alzheimers_disease_and_related_dementia",
        type="money",
        label="Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution Fund",
    )
    form_quote = embedded(
        "Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution Fund"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0060",
        "Contributions will be used to provide grants to California scientists to study\n"
        "Alzheimer\u2019s disease and related disorders.",
    )
    if contribution is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(contribution, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_8",
    type="money",
    mode="user_entry",
)
def code_403_rare_and_endangered_species_preservation_contribution(context):
    contribution = fact(
        context,
        "contributions.rare_and_endangered_species_preservation",
        type="money",
        label="Rare and Endangered Species Preservation Voluntary Tax Contribution Program",
    )
    form_quote = embedded(
        "Rare and Endangered Species Preservation Voluntary Tax Contribution Program"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0060",
        "Contributions will be used to help protect and conserve California\u2019s many\n"
        "threatened and endangered species and the wild lands that they need to survive,\n"
        "for the enjoyment and bene\ufb01t of you and future generations of Californians.",
    )
    if contribution is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(contribution, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_4.field_9",
    type="money",
    mode="user_entry",
)
def contribution_california_breast_cancer_research(context):
    contribution = fact(
        context,
        "contributions.california_breast_cancer_research",
        type="money",
        label="California Breast Cancer Research Voluntary Tax Contribution Fund.",
    )
    source = embedded(
        "California Breast Cancer Research Voluntary Tax Contribution Fund."
    )
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_10",
    type="money",
    mode="user_entry",
)
def contribution_california_firefighters_memorial(context):
    contribution = fact(
        context,
        "contributions.california_firefighters_memorial",
        type="money",
        label="California Firefighters’ Memorial Voluntary Tax Contribution Fund",
    )
    source = embedded(
        "California Firefighters’ Memorial Voluntary Tax Contribution Fund"
    )
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_11",
    type="money",
    mode="user_entry",
)
def contribution_emergency_food_for_families(context):
    contribution = fact(
        context,
        "contributions.emergency_food_for_families",
        type="money",
        label="Emergency Food for Families Voluntary Tax Contribution Fund",
    )
    source = embedded(
        "Emergency Food for Families Voluntary Tax Contribution Fund"
    )
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_12",
    type="money",
    mode="user_entry",
)
def contribution_california_peace_officer_memorial_foundation(context):
    contribution = fact(
        context,
        "contributions.california_peace_officer_memorial_foundation",
        type="money",
        label="California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund.",
    )
    source = embedded(
        "California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund."
    )
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_13",
    type="money",
    mode="user_entry",
)
def contribution_california_cancer_research(context):
    contribution = fact(
        context,
        "contributions.california_cancer_research",
        type="money",
        label="California Cancer Research Voluntary Tax Contribution Fund",
    )
    source = embedded(
        "California Cancer Research Voluntary Tax Contribution Fund"
    )
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_4.field_14",
    type="money",
    mode="user_entry",
)
def contribution_school_supplies_for_homeless_children(context):
    contribution = fact(
        context,
        "contributions.school_supplies_for_homeless_children",
        type="money",
        label="School Supplies for Homeless Children Voluntary Tax Contribution Fund",
    )
    source = embedded("School Supplies for Homeless Children Voluntary Tax Contribution Fund")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_15",
    type="money",
    mode="user_entry",
)
def contribution_state_parks_protection_fund_parks_pass_purchase(context):
    contribution = fact(
        context,
        "contributions.state_parks_protection_fund_parks_pass_purchase",
        type="money",
        label="State Parks Protection Fund/Parks Pass Purchase",
    )
    source = embedded("State Parks Protection Fund/Parks Pass Purchase")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_16",
    type="money",
    mode="user_entry",
)
def contribution_protect_our_coast_and_oceans(context):
    contribution = fact(
        context,
        "contributions.protect_our_coast_and_oceans",
        type="money",
        label="Protect Our Coast and Oceans Voluntary Tax Contribution Fund.",
    )
    source = embedded("Protect Our Coast and Oceans Voluntary Tax Contribution Fund.")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_17",
    type="money",
    mode="user_entry",
)
def contribution_prevention_of_animal_homelessness_and_cruelty(context):
    contribution = fact(
        context,
        "contributions.prevention_of_animal_homelessness_and_cruelty",
        type="money",
        label="Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund",
    )
    source = embedded("Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_18",
    type="money",
    mode="user_entry",
)
def contribution_california_senior_citizen_advocacy(context):
    contribution = fact(
        context,
        "contributions.california_senior_citizen_advocacy",
        type="money",
        label="California Senior Citizen Advocacy Voluntary Tax Contribution Fund",
    )
    source = embedded("California Senior Citizen Advocacy Voluntary Tax Contribution Fund")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_4.field_19",
    type="money",
    mode="user_entry",
)
def contribution_native_california_wildlife_rehabilitation(context):
    contribution = fact(
        context,
        "contributions.native_california_wildlife_rehabilitation",
        type="money",
        label="Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund.",
    )
    source = embedded("Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund.")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_20",
    type="money",
    mode="user_entry",
)
def contribution_mental_health_crisis_prevention(context):
    contribution = fact(
        context,
        "contributions.mental_health_crisis_prevention",
        type="money",
        label="Mental Health Crisis Prevention Voluntary Tax Contribution Fund.",
    )
    source = embedded("Mental Health Crisis Prevention Voluntary Tax Contribution Fund.")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_21",
    type="money",
    mode="user_entry",
)
def contribution_california_als_research_network(context):
    contribution = fact(
        context,
        "contributions.california_als_research_network",
        type="money",
        label="California ALS Research Network Voluntary Tax Contribution Fund..",
    )
    source = embedded("California ALS Research Network Voluntary Tax Contribution Fund..")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_22",
    type="money",
    mode="user_entry",
)
def contribution_california_pediatric_cancer_research(context):
    contribution = fact(
        context,
        "contributions.california_pediatric_cancer_research",
        type="money",
        label="California Pediatric Cancer Research Voluntary Tax Contribution Fund.",
    )
    source = embedded("California Pediatric Cancer Research Voluntary Tax Contribution Fund.")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_4.field_23",
    type="money",
    mode="user_entry",
)
def contribution_parkinsons_disease_research(context):
    contribution = fact(
        context,
        "contributions.parkinsons_disease_research",
        type="money",
        label="Parkinson's Disease Research Voluntary Tax Contribution Fund.",
    )
    source = embedded("Parkinson's Disease Research Voluntary Tax Contribution Fund.")
    if contribution is None:
        return no_value(evidence=[source])
    return value(contribution, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_4.field_24",
    type="money",
    mode="calculated",
    provides="total_contributions",
)
def line_110_total_contributions(context):
    code_400 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_6",
        type="money",
        blank="zero",
    )
    code_401 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_7",
        type="money",
        blank="zero",
    )
    code_403 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_8",
        type="money",
        blank="zero",
    )
    code_405 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_9",
        type="money",
        blank="zero",
    )
    code_406 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_10",
        type="money",
        blank="zero",
    )
    code_407 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_11",
        type="money",
        blank="zero",
    )
    code_408 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_12",
        type="money",
        blank="zero",
    )
    code_413 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_13",
        type="money",
        blank="zero",
    )
    code_422 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_14",
        type="money",
        blank="zero",
    )
    code_423 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_15",
        type="money",
        blank="zero",
    )
    code_424 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_16",
        type="money",
        blank="zero",
    )
    code_431 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_17",
        type="money",
        blank="zero",
    )
    code_438 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_18",
        type="money",
        blank="zero",
    )
    code_439 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_19",
        type="money",
        blank="zero",
    )
    code_445 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_20",
        type="money",
        blank="zero",
    )
    code_447 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_21",
        type="money",
        blank="zero",
    )
    code_448 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_22",
        type="money",
        blank="zero",
    )
    code_449 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_23",
        type="money",
        blank="zero",
    )

    form_quote = embedded(
        "110 Add amounts in code 400 through code 449. This is your total contribution"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0048",
        "Add amounts in code 400 through code 449. Enter the result on line 110.",
    )

    total = sum(
        [
            code_400,
            code_401,
            code_403,
            code_405,
            code_406,
            code_407,
            code_408,
            code_413,
            code_422,
            code_423,
            code_424,
            code_431,
            code_438,
            code_439,
            code_445,
            code_447,
            code_448,
            code_449,
        ]
    )
    if total == dollars(0):
        return no_value(evidence=[form_quote, instr_quote])
    return value(total, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_1",
    type="text",
    mode="copied",
)
def page_5_taxpayer_name(context):
    name = field(
        context,
        "ca.source_documents.2025_540.page_2.field_1",
        type="text",
    )
    form_quote = embedded("Your name:")
    if name is None:
        return no_value(evidence=[form_quote])
    return value(name, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_2",
    type="text",
    mode="copied",
)
def page_5_taxpayer_ssn_or_itin(context):
    ssn = field(
        context,
        "ca.source_documents.2025_540.page_1.field_7",
        type="text",
    )
    form_quote = embedded("Your SSN or ITIN:")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0016",
        "Enter your social security number(s) or individual taxpayer identi\ufb01cation\n"
        "number(s) at the top of Form 540, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(ssn, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_3",
    type="money",
    mode="calculated",
    provides="amount_you_owe",
)
def line_111_amount_you_owe(context):
    line_94 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_25",
        type="money",
        blank="zero",
    )
    line_96 = field(
        context,
        "ca.source_documents.2025_540.page_3.field_27",
        type="money",
        blank="zero",
    )
    line_99 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_4",
        type="money",
    )
    line_100 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_5",
        type="money",
        blank="zero",
    )
    line_110 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_24",
        type="money",
        blank="zero",
    )

    form_quote = embedded(
        "111 AMOUNT YOU OWE. If you do not have an amount on line 99, add line 94, line 96, line 100, and line 110. See instructions. Do not send cash."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0049",
        "If you do not have an amount on line 99, add the amount on line 94, line 96, line 100,\n"
        "and line 110, if any. Enter the result on line 111.\n\n"
        "If you have an amount on line 99 and the amount on line 110 is more than line 99,\n"
        "subtract line 99 from line 110 and enter the difference on line 111.",
    )

    if line_99 is not None and line_99 > dollars(0):
        if line_110 > line_99:
            return value(line_110 - line_99, evidence=[form_quote, instr_quote])
        return no_value(evidence=[form_quote, instr_quote])

    owed = line_94 + line_96 + line_100 + line_110
    if owed > dollars(0):
        return value(owed, evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_4",
    type="money",
    mode="user_entry",
)
def line_112_interest_and_penalties(context):
    amount = fact(
        context,
        "interest_and_penalties",
        type="money",
        label="Interest, late return penalties, and late payment penalties",
    )
    form_quote = embedded(
        "112 Interest, late return penalties, and late payment penalties"
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0050",
        "Enter on line 112 the amount of interest and penalties.",
    )
    if amount is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(amount, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_5.field_5",
    type="boolean",
    mode="calculated",
    provides="ftb_5805_attached",
)
def line_113_ftb_5805_attached(context):
    form_quote = embedded("FTB 5805 attached")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0050",
        "If you complete one of these forms, attach it to the back of your Form 540. Enter\n"
        "the amount of the penalty on line 113 and check the correct box on line 113.\n"
        "Complete and attach the form if you claim a waiver, use the annualized income\n"
        "installment method, or pay tax according to the schedule for farmers and\n"
        "\ufb01shermen, even if you do not owe a penalty.",
    )
    is_farmer = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Are you a qualifying farmer or fisherman (form FTB 5805F)?",
    )
    if is_farmer:
        return value(boolean(False), evidence=[form_quote, instr_quote])

    penalty_5805 = semantic_value(
        context,
        "ca.form5805.short_method.penalty",
        type="money",
    )
    if penalty_5805 is not None:
        return value(boolean(True), evidence=[form_quote, instr_quote])

    ann_p1 = semantic_value(
        context,
        "ca.form5805.annualized.period_1.smaller_of_annualized_or_regular_installment",
        type="money",
    )
    ann_p2 = semantic_value(
        context,
        "ca.form5805.annualized.period_2.smaller_of_annualized_or_regular_installment",
        type="money",
    )
    ann_p3 = semantic_value(
        context,
        "ca.form5805.annualized.period_3.smaller_of_annualized_or_regular_installment",
        type="money",
    )
    ann_p4 = semantic_value(
        context,
        "ca.form5805.annualized.period_4.smaller_of_annualized_or_regular_installment",
        type="money",
    )
    if (
        ann_p1 is not None
        or ann_p2 is not None
        or ann_p3 is not None
        or ann_p4 is not None
    ):
        return value(boolean(True), evidence=[form_quote, instr_quote])

    waiver_requested = choice(
        context,
        "ca.form5805.penalty_waiver_requested",
        label="Are you requesting a waiver of the penalty on form FTB 5805?",
        options={"yes": "Yes", "no": "No"},
    )
    if waiver_requested == "yes":
        return value(boolean(True), evidence=[form_quote, instr_quote])

    annualized_used = choice(
        context,
        "ca.form5805.annualized_income_installment_method_used",
        label="Did you use the annualized income installment method on form FTB 5805?",
        options={"yes": "Yes", "no": "No"},
    )
    if annualized_used == "yes":
        return value(boolean(True), evidence=[form_quote, instr_quote])

    uneven_withholding = choice(
        context,
        "ca.form5805.withholding_not_equal_installments",
        label="Was your California withholding not withheld in equal installments (form FTB 5805)?",
        options={"yes": "Yes", "no": "No", "na": "N/A"},
    )
    if uneven_withholding == "yes":
        return value(boolean(True), evidence=[form_quote, instr_quote])

    return value(boolean(False), evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_6",
    type="boolean",
    mode="calculated",
    provides="ftb_5805f_attached",
)
def line_113_ftb_5805f_attached(context):
    form_quote = embedded("FTB 5805F attached")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0050",
        "If you complete one of these forms, attach it to the back of your Form 540. Enter\n"
        "the amount of the penalty on line 113 and check the correct box on line 113.\n"
        "Complete and attach the form if you claim a waiver, use the annualized income\n"
        "installment method, or pay tax according to the schedule for farmers and\n"
        "\ufb01shermen, even if you do not owe a penalty.",
    )

    ftb_5805_attached = field(
        context,
        "ca.source_documents.2025_540.page_5.field_5",
        type="boolean",
    )
    if ftb_5805_attached:
        return value(boolean(False), evidence=[form_quote, instr_quote])

    penalty_after_waiver = semantic_value(
        context,
        "penalty_after_waiver",
        type="money",
    )
    underpayment_penalty = semantic_value(
        context,
        "underpayment_penalty",
        type="money",
    )
    underpayment_amount = semantic_value(
        context,
        "underpayment_amount",
        type="money",
    )
    if (
        penalty_after_waiver is not None
        or underpayment_penalty is not None
        or underpayment_amount is not None
    ):
        return value(boolean(True), evidence=[form_quote, instr_quote])

    waiver_5805f = fact(
        context,
        "penalty_waiver_requested",
        type="boolean",
        label="Requesting a penalty waiver on form FTB 5805F",
        description="Check if requesting a waiver of the underpayment of estimated tax penalty on form FTB 5805F, line 16.",
    )
    if waiver_5805f:
        return value(boolean(True), evidence=[form_quote, instr_quote])

    farmers_fishermen = fact(
        context,
        "attaching_ftb_5805f_farmers_and_fishermen",
        type="boolean",
        label="Attaching form FTB 5805F (farmers and fishermen schedule)",
        description="Answer Yes if you qualify as a farmer or fisherman and are completing and attaching form FTB 5805F under the farmers and fishermen schedule even if you do not owe a penalty.",
    )
    if farmers_fishermen:
        return value(boolean(True), evidence=[form_quote, instr_quote])

    return value(boolean(False), evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_7",
    type="money",
    mode="calculated",
    provides="total_amount_due",
)
def line_114_total_amount_due(context):
    line_99 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_4",
        type="money",
        blank="zero",
    )
    line_110 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_24",
        type="money",
        blank="zero",
    )
    line_111 = field(
        context,
        "ca.source_documents.2025_540.page_5.field_3",
        type="money",
    )
    line_112 = field(
        context,
        "ca.source_documents.2025_540.page_5.field_4",
        type="money",
        blank="zero",
    )
    line_113 = field(
        context,
        "ca.source_documents.2025_540.page_5.field_8",
        type="money",
        blank="zero",
    )

    form_quote = embedded(
        "114 Total amount due. See instructions. Enclose, but do not staple, any payment"
    )
    instr_114 = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0050",
        "Is there an amount on line 111?\n\n"
        "Yes\n"
        "Add line 111, line 112, and line 113. Enter the result on line 114. For payment options,\n"
        "see line 111 instructions.\n\n"
        "No\n"
        "Go to line 115.",
    )
    instr_115_more = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "More than line 99, subtract line 99 from the sum of line 110, line 112, and line\n"
        "113 and enter the result on line 114. This is your total amount due.",
    )

    if line_111 is not None and line_111 > dollars(0):
        return value(
            line_111 + line_112 + line_113,
            evidence=[form_quote, instr_114],
        )

    charges = line_110 + line_112 + line_113
    if charges > line_99:
        return value(
            charges - line_99,
            evidence=[form_quote, instr_114, instr_115_more],
        )

    return no_value(evidence=[form_quote, instr_114, instr_115_more])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_8",
    type="money",
    mode="copied",
)
def line_113_underpayment_of_estimated_tax(context):
    form_quote = embedded("113 Underpayment of estimated tax.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0050",
        "Enter\nthe amount of the penalty on line 113 and check the correct box on line 113.",
    )

    penalty_5805 = semantic_value(
        context,
        "ca.form5805.short_method.penalty",
        type="money",
    )
    if penalty_5805 is not None:
        return value(penalty_5805, evidence=[form_quote, instr_quote])

    penalty_5805f_waived = semantic_value(
        context,
        "penalty_after_waiver",
        type="money",
    )
    if penalty_5805f_waived is not None:
        return value(penalty_5805f_waived, evidence=[form_quote, instr_quote])

    penalty_5805f = semantic_value(
        context,
        "underpayment_penalty",
        type="money",
    )
    if penalty_5805f is not None:
        return value(penalty_5805f, evidence=[form_quote, instr_quote])

    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_9",
    type="money",
    mode="calculated",
    provides="refund_or_no_amount_due",
)
def line_115_refund_or_no_amount_due(context):
    line_99 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_4",
        type="money",
    )
    line_110 = field(
        context,
        "ca.source_documents.2025_540.page_4.field_24",
        type="money",
        blank="zero",
    )
    line_112 = field(
        context,
        "ca.source_documents.2025_540.page_5.field_4",
        type="money",
        blank="zero",
    )
    line_113 = field(
        context,
        "ca.source_documents.2025_540.page_5.field_8",
        type="money",
        blank="zero",
    )

    form_quote = embedded(
        "115 REFUND OR NO AMOUNT DUE. Subtract the sum of line 110, line 112, and line 113 from line 99. See instructions."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Did you report amounts on line 110, line 112, or line 113?\n\n"
        "No\n"
        "Enter the amount from line 99 on line 115. This is your refund amount. If it is less\n"
        "than $1, attach a written statement to your Form 540 requesting the refund.\n\n"
        "Yes\n"
        "Combine the amounts from line 110, line 112, and line 113. If the result is:\n\n"
        "Less than line 99, subtract the sum of line 110, line 112, and line 113 from line\n"
        "99 and enter the result on line 115. This is your refund amount.\n"
        "More than line 99, subtract line 99 from the sum of line 110, line 112, and line\n"
        "113 and enter the result on line 114.",
    )

    if line_99 is None:
        return no_value(evidence=[form_quote, instr_quote])

    charges = line_110 + line_112 + line_113
    if charges <= line_99:
        refund = line_99 - charges
        if refund > dollars(0) and refund < dollars(1):
            supporting(
                context,
                "refund_under_one_dollar_request_statement",
                type="text",
                label="Written statement requesting refund of less than $1",
                evidence=[instr_quote],
            )
            require(
                context,
                "refund_under_one_dollar_request_statement",
                evidence=[instr_quote],
            )
        return value(refund, evidence=[form_quote, instr_quote])

    return no_value(evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_5.field_10",
    type="money",
    mode="user_entry",
)
def line_116_direct_deposit_amount(context):
    form_quote = embedded(
        "All or the following amount of my refund (line 115) is authorized for direct deposit into the account shown below. Line 116. Direct deposit amount."
    )
    instr_account = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "To have your refund directly deposited into\nyour bank account, \ufb01ll in the account information on line 116 and line 117. Fill in the\nrouting and account numbers and indicate the account type.",
    )
    instr_amount = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Enter the portion of your refund you want directly deposited into each account.\nEach deposit must be at least $1. When \ufb01ling an original return, the total of line 116\nand line 117 must equal the total amount of your refund on line 115.",
    )
    instr_amended = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "The amount from Schedule X, line 11 is your\nadditional refund amount. This amount will be carried over to your amended Form\n540 and will be entered on line 116 and line 117.",
    )

    routing_1 = field(
        context, "ca.source_documents.2025_540.page_5.field_11", type="text"
    )
    account_1 = field(
        context, "ca.source_documents.2025_540.page_5.field_14", type="text"
    )
    if routing_1 is None or account_1 is None:
        return no_value(evidence=[form_quote, instr_account])

    amount = fact(
        context,
        "direct_deposit.amount.account_1",
        type="money",
        label="Direct deposit amount",
        description="Portion of your refund (line 115, or Schedule X, line 11 for an amended return) to directly deposit into the first account. Leave blank to deposit your full refund into this account.",
    )
    if amount is not None:
        if amount < dollars(1):
            return no_value(evidence=[form_quote, instr_amount])
        return value(amount, evidence=[form_quote, instr_amount])

    is_amended = field(
        context, "ca.source_documents.2025_540.page_1.field_1", type="boolean"
    )
    if is_amended:
        refund = semantic_value(context, "ca.schedulex.refund", type="money")
        refund_evidence = instr_amended
    else:
        refund = field(
            context, "ca.source_documents.2025_540.page_5.field_9", type="money"
        )
        refund_evidence = instr_amount

    if refund is None or refund < dollars(1):
        return no_value(evidence=[form_quote, instr_amount, refund_evidence])
    return value(refund, evidence=[form_quote, instr_amount, refund_evidence])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_11",
    type="text",
    mode="user_entry",
)
def line_116_routing_number(context):
    form_quote = embedded("Line 116. Enter the account\u2019s routing number.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "The routing number must be nine digits. The \ufb01rst two digits must be 01 through 12\nor 21 through 32.",
    )
    routing_number = fact(
        context,
        "direct_deposit.routing_number.account_1",
        type="text",
        label="Routing number",
        description="Nine-digit bank routing number for the first direct deposit account (line 116). First two digits must be 01 through 12 or 21 through 32.",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_quote, instr_quote])
    return value(routing_number, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_12",
    type="choice",
    mode="choice",
)
def line_116_account_type_checking(context):
    form_quote = embedded("Line 116. Account type. Check only one box. Checking.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    refund = field(
        context, "ca.source_documents.2025_540.page_5.field_9", type="money"
    )
    if refund is None or refund < dollars(1):
        return no_value(evidence=[form_quote, instr_quote])
    account_type = choice(
        context,
        "direct_deposit.account_type.account_1",
        label="Account type (line 116)",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value("checking", evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_13",
    type="choice",
    mode="choice",
)
def line_116_account_type_savings(context):
    form_quote = embedded("Line 116. Account type. Savings.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    refund = field(
        context, "ca.source_documents.2025_540.page_5.field_9", type="money"
    )
    if refund is None or refund < dollars(1):
        return no_value(evidence=[form_quote, instr_quote])
    account_type = choice(
        context,
        "direct_deposit.account_type.account_1",
        label="Account type (line 116)",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value("savings", evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_14",
    type="text",
    mode="user_entry",
)
def line_116_account_number(context):
    form_quote = embedded("Line 116. Account number.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "The\naccount number can be up to 17 characters and can include numbers and letters.\nInclude hyphens but omit spaces and special symbols.",
    )
    account_number = fact(
        context,
        "direct_deposit.account_number.account_1",
        type="text",
        label="Account number",
        description="Account number for the first direct deposit account (line 116). Up to 17 characters, including numbers, letters, and hyphens; omit spaces and special symbols.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_quote, instr_quote])
    return value(account_number, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_5.field_15",
    type="money",
    mode="calculated",
    provides="direct_deposit.amount.account_2",
)
def line_117_direct_deposit_amount(context):
    form_quote = embedded(
        "The remaining amount of my refund (line 115) is authorized for direct deposit into the account shown below. Line 117. Secondary Direct deposit amount."
    )
    instr_account = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "To have your refund directly deposited into\nyour bank account, \ufb01ll in the account information on line 116 and line 117. Fill in the\nrouting and account numbers and indicate the account type.",
    )
    instr_amount = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Enter the portion of your refund you want directly deposited into each account.\nEach deposit must be at least $1. When \ufb01ling an original return, the total of line 116\nand line 117 must equal the total amount of your refund on line 115.",
    )
    instr_amended = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "The amount from Schedule X, line 11 is your\nadditional refund amount. This amount will be carried over to your amended Form\n540 and will be entered on line 116 and line 117. The total of the amended Form 540,\nline 116 and line 117 must equal the total amount of your refund on Schedule X, line\n11.",
    )

    routing_2 = field(
        context, "ca.source_documents.2025_540.page_5.field_16", type="text"
    )
    account_2 = field(
        context, "ca.source_documents.2025_540.page_5.field_19", type="text"
    )
    if routing_2 is None or account_2 is None:
        return no_value(evidence=[form_quote, instr_account])

    is_amended = field(
        context, "ca.source_documents.2025_540.page_1.field_1", type="boolean"
    )
    if is_amended:
        refund = semantic_value(context, "ca.schedulex.refund", type="money")
        refund_evidence = instr_amended
    else:
        refund = field(
            context, "ca.source_documents.2025_540.page_5.field_9", type="money"
        )
        refund_evidence = instr_amount

    if refund is None:
        return no_value(evidence=[form_quote, instr_amount, refund_evidence])

    line_116 = field(
        context,
        "ca.source_documents.2025_540.page_5.field_10",
        type="money",
        blank="zero",
    )
    remaining = refund - line_116
    if remaining < dollars(1):
        return no_value(evidence=[form_quote, instr_amount, refund_evidence])
    return value(remaining, evidence=[form_quote, instr_amount, refund_evidence])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_16",
    type="text",
    mode="user_entry",
)
def line_117_routing_number(context):
    form_quote = embedded("Line 117. Routing Number for secondary account.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "The routing number must be nine digits. The \ufb01rst two digits must be 01 through 12\nor 21 through 32.",
    )
    routing_number = fact(
        context,
        "direct_deposit.routing_number.account_2",
        type="text",
        label="Routing number (line 117)",
        description="Nine-digit bank routing number for the second direct deposit account (line 117). First two digits must be 01 through 12 or 21 through 32.",
    )
    if routing_number is None or routing_number == "":
        return no_value(evidence=[form_quote, instr_quote])
    return value(routing_number, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_17",
    type="choice",
    mode="choice",
)
def line_117_account_type_checking(context):
    form_quote = embedded(
        "Line 117. Secondary Account type. Check only one box. Checking."
    )
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    refund = field(
        context, "ca.source_documents.2025_540.page_5.field_9", type="money"
    )
    if refund is None or refund < dollars(1):
        return no_value(evidence=[form_quote, instr_quote])
    account_type = choice(
        context,
        "direct_deposit.account_type.account_2",
        label="Account type (line 117)",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value("checking", evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_18",
    type="choice",
    mode="choice",
)
def line_117_account_type_savings(context):
    form_quote = embedded("Line 117. Secondary Account type.  Savings.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    refund = field(
        context, "ca.source_documents.2025_540.page_5.field_9", type="money"
    )
    if refund is None or refund < dollars(1):
        return no_value(evidence=[form_quote, instr_quote])
    account_type = choice(
        context,
        "direct_deposit.account_type.account_2",
        label="Account type (line 117)",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value("savings", evidence=[form_quote, instr_quote])
    return no_value(evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_19",
    type="text",
    mode="user_entry",
)
def line_117_account_number(context):
    form_quote = embedded("Line 117. Secondary Account number.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0051",
        "The\naccount number can be up to 17 characters and can include numbers and letters.\nInclude hyphens but omit spaces and special symbols.",
    )
    account_number = fact(
        context,
        "direct_deposit.account_number.account_2",
        type="text",
        label="Account number (line 117)",
        description="Account number for the second direct deposit account (line 117). Up to 17 characters, including numbers, letters, and hyphens; omit spaces and special symbols.",
    )
    if account_number is None or account_number == "":
        return no_value(evidence=[form_quote, instr_quote])
    return value(account_number, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_5.field_20",
    type="boolean",
    mode="user_entry",
)
def wants_voter_registration_info(context):
    info = fact(
        context,
        "wants_voter_registration_info",
        type="boolean",
        label="For voter registration information, check the box and go to sos.ca.gov/elections. See instructions",
    )
    return value(
        info,
        evidence=[
            embedded(
                "Voter information. For voter registration information, check the box and go to sos.ca.gov/elections. See instructions."
            ),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0052",
                "For information on voter registration, check the box on Form 540, Side 5, and go to\nthe California Secretary of State website at sos.ca.gov/elections",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_21",
    type="choice",
    mode="choice",
)
def health_care_coverage_information_authorization_yes(context):
    auth = choice(
        context,
        "health_care_coverage_information_authorization",
        label='Do you want information on no-cost or low-cost health care coverage? By checking the "Yes" box, you authorize the Franchise Tax Board to share limited information from your tax return with Covered California. See instructions',
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    source = embedded("Yes")
    if auth == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_22",
    type="choice",
    mode="choice",
)
def health_care_coverage_information_authorization_no(context):
    auth = choice(
        context,
        "health_care_coverage_information_authorization",
        label='Do you want information on no-cost or low-cost health care coverage? By checking the "Yes" box, you authorize the Franchise Tax Board to share limited information from your tax return with Covered California. See instructions',
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    source = embedded("No")
    if auth == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_23",
    type="boolean",
    mode="user_entry",
)
def primary_taxpayer_organ_donor_election(context):
    election_made = fact(
        context,
        "taxpayer.organ_donor_election",
        type="boolean",
        label="Organ Donor Election: Primary taxpayer",
    )
    return value(
        election_made,
        evidence=[
            embedded("Primary"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0054",
                "By checking the applicable box and signing the tax return, you are registering as an\norgan and tissue donor and agree to the recovery of organs and tissues after your\ndeath.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540.page_5.field_24",
    type="boolean",
    mode="user_entry",
)
def spouse_organ_donor_election(context):
    election_made = fact(
        context,
        "spouse.organ_donor_election",
        type="boolean",
        label="Organ Donor Election: Spouse/RDP (if joint tax return)",
    )
    return value(
        election_made,
        evidence=[
            embedded("Spouse/RDP (if"),
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0054",
                "By checking the applicable box and signing the tax return, you are registering as an\norgan and tissue donor and agree to the recovery of organs and tissues after your\ndeath.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540.page_6.field_1",
    type="text",
    mode="copied",
)
def page_6_taxpayer_name(context):
    name = field(
        context,
        "ca.source_documents.2025_540.page_2.field_1",
        type="text",
    )
    form_quote = embedded("Your name:")
    if name is None:
        return no_value(evidence=[form_quote])
    return value(name, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_2",
    type="text",
    mode="copied",
)
def page_6_taxpayer_ssn_or_itin(context):
    ssn = field(
        context,
        "ca.source_documents.2025_540.page_1.field_7",
        type="text",
    )
    form_quote = embedded("Your SSN or ITIN:")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0016",
        "Enter your social security number(s) or individual taxpayer identi\ufb01cation\n"
        "number(s) at the top of Form 540, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[form_quote, instr_quote])
    return value(ssn, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_3",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    sig_date = fact(
        context,
        "taxpayer.signature_date",
        type="date",
        label="Date",
        description="Date the tax return is signed (mm/dd/yyyy).",
    )
    form_quote = embedded("Date")
    if sig_date is None:
        return no_value(evidence=[form_quote])
    return value(sig_date, evidence=[form_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_email_address(context):
    email = fact(
        context,
        "taxpayer.email_address",
        type="text",
        label="Your email address. Enter only one email address.",
    )
    form_quote = embedded("Your email address. Enter only one email address.")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0055",
        "Include your preferred phone number and email address in case the FTB needs to\n"
        "contact you regarding your tax return.",
    )
    if email is None or email == "":
        return no_value(evidence=[form_quote, instr_quote])
    return value(email, evidence=[form_quote, instr_quote])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number(context):
    phone = fact(
        context,
        "taxpayer.phone_number",
        type="text",
        label="Preferred phone number",
    )
    form_quote = embedded("Preferred phone number")
    instr_quote = instruction(
        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0055",
        "Include your preferred phone number and email address in case the FTB needs to\n"
        "contact you regarding your tax return.",
    )
    if phone is None or phone == "":
        return no_value(evidence=[form_quote, instr_quote])
    return value(phone, evidence=[form_quote, instr_quote])

@field_rule(
    target="ca.source_documents.2025_540.page_6.field_6",
    type="text",
    mode="user_entry",
)
def preparer_name(context):
    name = fact(
        context,
        "preparer.name",
        type="text",
        label="Print paid preparer’s name",
    )
    source = embedded("Print paid preparer’s name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_7",
    type="text",
    mode="user_entry",
)
def preparer_phone_number(context):
    phone = fact(
        context,
        "preparer.phone_number",
        type="text",
        label="Paid preparer’s phone number",
    )
    source = embedded("Paid preparer’s phone number")
    if phone is None:
        return no_value(evidence=[source])
    return value(phone, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_8",
    type="text",
    mode="user_entry",
)
def preparer_firm_name(context):
    firm = fact(
        context,
        "preparer.firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
    )
    source = embedded("Firm’s name (or yours, if self-employed)")
    if firm is None:
        return no_value(evidence=[source])
    return value(firm, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_9",
    type="text",
    mode="user_entry",
)
def preparer_ptin(context):
    ptin_num = fact(
        context,
        "preparer.ptin",
        type="text",
        label="PTIN",
    )
    source = embedded("PTIN")
    if ptin_num is None:
        return no_value(evidence=[source])
    return value(ptin_num, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_10",
    type="text",
    mode="user_entry",
)
def preparer_firm_address(context):
    address = fact(
        context,
        "preparer.firm_address",
        type="text",
        label="Firm’s address",
    )
    source = embedded("Firm’s address")
    if address is None:
        return no_value(evidence=[source])
    return value(address, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540.page_6.field_11",
    type="text",
    mode="user_entry",
)
def preparer_firm_fein(context):
    fein = fact(
        context,
        "preparer.firm_fein",
        type="text",
        label="Firm’s FEIN",
    )
    source = embedded("Firm’s FEIN")
    if fein is None:
        return no_value(evidence=[source])
    return value(fein, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_12",
    type="choice",
    mode="choice",
)
def third_party_designee_authorization_yes(context):
    auth = choice(
        context,
        "third_party_designee_authorization",
        label="Do you want to allow another person to discuss this tax return with us? See instructions",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    source = embedded("Yes")
    if auth == "yes":
        return value("yes", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_13",
    type="choice",
    mode="choice",
)
def third_party_designee_authorization_no(context):
    auth = choice(
        context,
        "third_party_designee_authorization",
        label="Do you want to allow another person to discuss this tax return with us? See instructions",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    source = embedded("No")
    if auth == "no":
        return value("no", evidence=[source])
    return no_value(evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_14",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    name = fact(
        context,
        "third_party_designee.name",
        type="text",
        label="Print Third Party Designee’s Name",
    )
    source = embedded("Print Third Party Designee’s Name")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540.page_6.field_15",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    phone = fact(
        context,
        "third_party_designee.phone_number",
        type="text",
        label="Telephone Number",
    )
    source = embedded("Telephone Number")
    if phone is None:
        return no_value(evidence=[source])
    return value(phone, evidence=[source])
