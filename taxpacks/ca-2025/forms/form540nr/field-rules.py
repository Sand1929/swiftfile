@field_rule(target="ca.source_documents.2025_540nr.page_1.field_1", type="boolean", mode="user_entry")
def is_amended_return(context):
    val = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Amended Return Indicator",
        description="Check here if this is an AMENDED return.",
    )
    return value(val, evidence=[embedded("Check here if this is an AMENDED return.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_2", type="text", mode="user_entry")
def fiscal_year_end_month(context):
    val = fact(
        context,
        "fiscal_year_end_month",
        type="text",
        label="Fiscal Year End Month",
        description="Fiscal year filers only: Enter month of year end: month",
    )
    return value(val, evidence=[embedded("Fiscal year filers only: Enter month of year end: month________ year 2026.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_3", type="text", mode="user_entry")
def taxpayer_first_name(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Taxpayer First Name",
        description="Your first name",
    )
    return value(val, evidence=[embedded("Your first name")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_4", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    val = fact(
        context,
        "taxpayer.middle_initial",
        type="text",
        label="Taxpayer Middle Initial",
        description="Initial",
    )
    return value(val, evidence=[embedded("Initial")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_5", type="text", mode="user_entry")
def taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Taxpayer Last Name",
        description="Last name",
    )
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_6", type="text", mode="user_entry")
def taxpayer_suffix(context):
    val = fact(
        context,
        "taxpayer.suffix",
        type="text",
        label="Taxpayer Suffix",
        description="Suffix",
    )
    return value(val, evidence=[embedded("Suffix")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_7", type="text", mode="user_entry")
def taxpayer_ssn_or_itin(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
        description="Your SSN or ITIN",
    )
    return value(val, evidence=[embedded("Your SSN or ITIN")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_8", type="text", mode="user_entry")
def spouse_first_name(context):
    val = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse First Name",
        description="If joint tax return, spouse’s/RDP’s first name",
    )
    return value(val, evidence=[embedded("If joint tax return, spouse’s/RDP’s first name")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_9", type="text", mode="user_entry")
def spouse_middle_initial(context):
    val = fact(
        context,
        "spouse.middle_initial",
        type="text",
        label="Spouse Middle Initial",
        description="Initial",
    )
    return value(val, evidence=[embedded("Initial")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_10", type="text", mode="user_entry")
def spouse_last_name(context):
    val = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse Last Name",
        description="Last name",
    )
    return value(val, evidence=[embedded("Last name")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_11", type="text", mode="user_entry")
def spouse_suffix(context):
    val = fact(
        context,
        "spouse.suffix",
        type="text",
        label="Spouse Suffix",
        description="Suffix",
    )
    return value(val, evidence=[embedded("Suffix")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_12", type="text", mode="user_entry")
def spouse_ssn_or_itin(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse SSN or ITIN",
        description="Spouse’s/RDP’s SSN or ITIN",
    )
    return value(val, evidence=[embedded("Spouse’s/RDP’s SSN or ITIN")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_13", type="text", mode="user_entry")
def additional_information(context):
    val = fact(
        context,
        "additional_information",
        type="text",
        label="Additional Information",
        description="Additional information (see instructions)",
    )
    return value(val, evidence=[embedded("Additional information (see instructions)")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_14", type="text", mode="user_entry")
def pba_code(context):
    val = fact(
        context,
        "pba_code",
        type="text",
        label="Principal Business Activity Code",
        description="PBA code",
    )
    return value(val, evidence=[embedded("PBA code")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_15", type="text", mode="user_entry")
def taxpayer_street_address(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.street_address",
        type="text",
        label="Street Address",
        description="Street address (number and street) or PO box",
    )
    return value(val, evidence=[embedded("Street address (number and street) or PO box")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_16", type="text", mode="user_entry")
def taxpayer_apartment_number(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.apt_ste_no",
        type="text",
        label="Apartment or Suite Number",
        description="Apt. no/ste. no.",
    )
    return value(val, evidence=[embedded("Apt. no/ste. no.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_17", type="text", mode="user_entry")
def taxpayer_pmb_number(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.pmb_no",
        type="text",
        label="PMB or Private Mailbox Number",
        description="PMB/private mailbox",
    )
    return value(val, evidence=[embedded("PMB/private mailbox")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_18", type="text", mode="user_entry")
def taxpayer_city(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.city",
        type="text",
        label="City",
        description="City (If you have a foreign address, see instructions)",
    )
    return value(val, evidence=[embedded("City (If you have a foreign address, see instructions)")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_19", type="text", mode="user_entry")
def taxpayer_state(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.state",
        type="text",
        label="State",
        description="State",
    )
    return value(val, evidence=[embedded("State")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_20", type="text", mode="user_entry")
def taxpayer_zip_code(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.zip_code",
        type="text",
        label="ZIP Code",
        description="ZIP code",
    )
    return value(val, evidence=[embedded("ZIP code")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_21", type="text", mode="user_entry")
def taxpayer_foreign_country_name(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.foreign_country_name",
        type="text",
        label="Foreign Country Name",
        description="Foreign country name",
    )
    return value(val, evidence=[embedded("Foreign country name")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_22", type="text", mode="user_entry")
def taxpayer_foreign_province_or_state(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.foreign_province_or_state",
        type="text",
        label="Foreign Province or State",
        description="Foreign province/state/county",
    )
    return value(val, evidence=[embedded("Foreign province/state/county")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_23", type="text", mode="user_entry")
def taxpayer_foreign_postal_code(context):
    val = fact(
        context,
        "ca.form540nr.taxpayer.foreign_postal_code",
        type="text",
        label="Foreign Postal Code",
        description="Foreign postal code",
    )
    return value(val, evidence=[embedded("Foreign postal code")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_24", type="date", mode="user_entry")
def taxpayer_date_of_birth(context):
    val = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Taxpayer Date of Birth",
        description="Your DOB (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Your DOB (mm/dd/yyyy)")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_25", type="date", mode="user_entry")
def spouse_date_of_birth(context):
    val = fact(
        context,
        "spouse_date_of_birth",
        type="date",
        label="Spouse Date of Birth",
        description="Spouse's/RDP's DOB (mm/dd/yyyy)",
    )
    return value(val, evidence=[embedded("Spouse's/RDP's DOB (mm/dd/yyyy)")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_26", type="text", mode="user_entry")
def taxpayer_prior_name(context):
    val = fact(
        context,
        "taxpayer.prior_name",
        type="text",
        label="Taxpayer Prior Name",
        description="Your prior name (see instructions)",
    )
    return value(val, evidence=[embedded("Your prior name (see instructions)")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_27", type="text", mode="user_entry")
def spouse_prior_name(context):
    val = fact(
        context,
        "spouse.prior_name",
        type="text",
        label="Spouse Prior Name",
        description="Spouse’s/RDP’s prior name (see instructions)",
    )
    return value(val, evidence=[embedded("Spouse’s/RDP’s prior name (see instructions)")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_28", type="boolean", mode="user_entry")
def ca_filing_status_different_from_federal(context):
    val = fact(
        context,
        "is_ca_filing_status_different_from_federal",
        type="boolean",
        label="California Filing Status Different from Federal",
        description="If your California filing status is different from your federal filing status, check the box here",
    )
    return value(val, evidence=[embedded("If your California filing status is different from your federal filing status, check the box here")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_29", type="choice", mode="choice")
def filing_status_single(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            "single": "Single",
        },
        description="Check only one box for line 1 through line 5.",
    )
    if status == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_30", type="choice", mode="choice")
def filing_status_married_filing_jointly(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            "single": "Single",
        },
        description="Check only one box for line 1 through line 5.",
    )
    if status == "married_filing_jointly":
        return value("married_filing_jointly", evidence=[embedded("Married/RDP filing jointly (even if")])
    return no_value(evidence=[embedded("Married/RDP filing jointly (even if")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_31", type="choice", mode="choice")
def filing_status_married_filing_separately(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            "single": "Single",
        },
        description="Check only one box for line 1 through line 5.",
    )
    if status == "married_filing_separately":
        return value("married_filing_separately", evidence=[embedded("Married/RDP filing separately.")])
    return no_value(evidence=[embedded("Married/RDP filing separately.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_32", type="text", mode="user_entry")
def spouse_full_name(context):
    val = fact(
        context,
        "spouse.full_name",
        type="text",
        label="Spouse or RDP Full Name",
        description="Enter spouse’s/RDP’s SSN or ITIN above and full name here.",
    )
    return value(val, evidence=[embedded("Enter spouse’s/RDP’s SSN or ITIN above and full name here.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_33", type="choice", mode="choice")
def filing_status_head_of_household(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            "single": "Single",
        },
        description="Check only one box for line 1 through line 5.",
    )
    if status == "head_of_household":
        return value("head_of_household", evidence=[embedded("Head of household (with qualifying person). See instructions.")])
    return no_value(evidence=[embedded("Head of household (with qualifying person). See instructions.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_34", type="choice", mode="choice")
def filing_status_qualifying_surviving_spouse(context):
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            "single": "Single",
        },
        description="Check only one box for line 1 through line 5.",
    )
    if status == "qualifying_surviving_spouse":
        return value("qualifying_surviving_spouse", evidence=[embedded("Qualifying surviving spouse/RDP. Enter year spouse/RDP died.")])
    return no_value(evidence=[embedded("Qualifying surviving spouse/RDP. Enter year spouse/RDP died.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_35", type="text", mode="user_entry")
def qualifying_surviving_spouse_year_spouse_died(context):
    val = fact(
        context,
        "ca.form540nr.qualifying_surviving_spouse.year_spouse_died",
        type="text",
        label="Year Spouse or RDP Died",
        description="Qualifying surviving spouse/RDP. Enter year spouse/RDP died.",
    )
    return value(val, evidence=[embedded("Qualifying surviving spouse/RDP. Enter year spouse/RDP died.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_36", type="text", mode="user_entry")
def qualifying_person_name(context):
    val = fact(
        context,
        "qualifying_person_name",
        type="text",
        label="Qualifying Person Name",
        description="See instructions.",
    )
    return value(val, evidence=[embedded("See instructions.")])

@field_rule(target="ca.source_documents.2025_540nr.page_1.field_37", type="boolean", mode="user_entry")
def can_be_claimed_as_dependent(context):
    val = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Can Be Claimed as a Dependent",
        description="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
    )
    return value(val, evidence=[embedded("If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_1.field_38",
    type="whole_number",
    mode="calculated",
    provides="ca.form540nr.personal_exemption_count",
)
def personal_exemption_count(context):
    box_1 = field(context, "ca.source_documents.2025_540nr.page_1.field_29", type="choice")
    box_2 = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    box_3 = field(context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice")
    box_4 = field(context, "ca.source_documents.2025_540nr.page_1.field_33", type="choice")
    box_5 = field(context, "ca.source_documents.2025_540nr.page_1.field_34", type="choice")
    line_6 = field(context, "ca.source_documents.2025_540nr.page_1.field_37", type="boolean")

    form_cite = embedded(
        "Exemptions. Line 7. Personal: If you checked box 1, 3, or 4 above, enter 1 in the box. If you checked box 2 or 5, enter 2 in the box. If you checked the box on line 6, see instructions."
    )
    instr_no_line_6 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "Follow the instructions on Form 540NR, line 7.",
    )
    instr_line_6 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "Single or married/RDP \ufb01ling separately, enter -0-.\nHead of household, enter -0-.\nMarried/RDP \ufb01ling jointly and both you and your spouse/RDP can be claimed\nas dependents, enter -0-.\nMarried/RDP \ufb01ling jointly and only one spouse/RDP can be claimed as a\ndependent, enter 1.",
    )
    instr_dependent_rule = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "Do not claim this credit if someone else can claim you as a dependent on their tax\nreturn.",
    )

    if line_6:
        if box_2 == "married_filing_jointly":
            both_dependents = fact(
                context,
                "both_spouses_can_be_claimed_as_dependents",
                type="boolean",
                label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
                description="Indicate whether both you and your spouse/RDP can be claimed as dependents on another person's tax return.",
            )
            if both_dependents is None:
                return no_value(evidence=[form_cite, instr_line_6])
            if both_dependents:
                return value(whole_number(0), evidence=[form_cite, instr_line_6])
            return value(whole_number(1), evidence=[form_cite, instr_line_6])
        if (
            box_1 == "single"
            or box_3 == "married_filing_separately"
            or box_4 == "head_of_household"
            or box_5 == "qualifying_surviving_spouse"
        ):
            return value(
                whole_number(0),
                evidence=[form_cite, instr_line_6, instr_dependent_rule],
            )
        return no_value(evidence=[form_cite, instr_line_6])

    if (
        box_1 == "single"
        or box_3 == "married_filing_separately"
        or box_4 == "head_of_household"
    ):
        return value(whole_number(1), evidence=[form_cite, instr_no_line_6])
    if box_2 == "married_filing_jointly" or box_5 == "qualifying_surviving_spouse":
        return value(whole_number(2), evidence=[form_cite, instr_no_line_6])
    return no_value(evidence=[form_cite, instr_no_line_6])


@field_rule(
    target="ca.source_documents.2025_540nr.page_1.field_39",
    type="money",
    mode="calculated",
    provides="ca.form540nr.personal_exemption_amount",
)
def personal_exemption_amount(context):
    count = field(context, "ca.source_documents.2025_540nr.page_1.field_38", type="whole_number")
    form_cite = embedded(
        "Multiply the number you put in the line 7 box by $153. Enter this number into this field. Whole dollars only."
    )
    if count is None:
        return no_value(evidence=[form_cite])
    return value(count * dollars(153), evidence=[form_cite])


@field_rule(
    target="ca.source_documents.2025_540nr.page_1.field_40",
    type="whole_number",
    mode="calculated",
    provides="ca.form540nr.blind_exemption_count",
)
def blind_exemption_count(context):
    box_2 = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    line_6 = field(context, "ca.source_documents.2025_540nr.page_1.field_37", type="boolean")

    form_cite = embedded(
        "Line 8. Blind: If you (or your spouse or R D P) are visually impaired, enter 1; if both are visually impaired, enter 2. See instructions."
    )
    instr_dependent = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "Do not claim this credit if someone else can claim you as a dependent on their tax\nreturn.",
    )
    instr_definition = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "Visually impaired means not capable of seeing better than\n20/200 while wearing glasses or contact lenses, or if your \ufb01eld of vision is not more\nthan 20 degrees.",
    )

    is_mfj = box_2 == "married_filing_jointly"
    count = 0

    if line_6:
        if not is_mfj:
            return value(whole_number(0), evidence=[form_cite, instr_dependent])
        both_dependents = fact(
            context,
            "both_spouses_can_be_claimed_as_dependents",
            type="boolean",
            label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
            description="Indicate whether both you and your spouse/RDP can be claimed as dependents on another person's tax return.",
        )
        if both_dependents is None:
            return no_value(evidence=[form_cite, instr_dependent])
        if both_dependents:
            return value(whole_number(0), evidence=[form_cite, instr_dependent])
        spouse_is_dependent = fact(
            context,
            "spouse_can_be_claimed_as_dependent",
            type="boolean",
            label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent on someone else's tax return?",
            description="Indicate whether your spouse/RDP is the spouse who can be claimed as a dependent on another person's return.",
        )
        if spouse_is_dependent is None:
            return no_value(evidence=[form_cite, instr_dependent])
        if spouse_is_dependent:
            taxpayer_blind = fact(
                context,
                "taxpayer_is_blind",
                type="boolean",
                label="Are you visually impaired?",
                description="Visually impaired means not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
            )
            if taxpayer_blind:
                count = count + 1
        else:
            spouse_blind = fact(
                context,
                "spouse_is_blind",
                type="boolean",
                label="Is your spouse/RDP visually impaired?",
                description="Visually impaired means not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
            )
            if spouse_blind:
                count = count + 1
    else:
        taxpayer_blind = fact(
            context,
            "taxpayer_is_blind",
            type="boolean",
            label="Are you visually impaired?",
            description="Visually impaired means not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
        )
        if taxpayer_blind:
            count = count + 1
        if is_mfj:
            spouse_blind = fact(
                context,
                "spouse_is_blind",
                type="boolean",
                label="Is your spouse/RDP visually impaired?",
                description="Visually impaired means not capable of seeing better than 20/200 while wearing glasses or contact lenses, or field of vision is not more than 20 degrees.",
            )
            if spouse_blind:
                count = count + 1

    if count == 0:
        return no_value(evidence=[form_cite, instr_definition])

    first_year = fact(
        context,
        "is_first_year_claiming_blind_exemption",
        type="boolean",
        label="Is this the first year you are claiming the blind exemption credit?",
        description="Indicate whether this is the first year you are claiming the California blind exemption credit.",
    )
    if first_year:
        doc_cite = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
            "The \ufb01rst year you claim this exemption credit, attach a doctor\u2019s statement to the\nback of Form 540NR indicating you or your spouse/RDP is visually impaired.",
        )
        supporting(
            context,
            "ca.form540nr.blind_exemption_doctors_statement",
            type="text",
            label="Doctor's statement indicating visual impairment",
            evidence=[doc_cite],
        )
        require(
            context,
            "ca.form540nr.blind_exemption_doctors_statement",
            evidence=[doc_cite],
        )

    return value(whole_number(count), evidence=[form_cite, instr_definition, instr_dependent])


@field_rule(
    target="ca.source_documents.2025_540nr.page_1.field_41",
    type="money",
    mode="calculated",
    provides="ca.form540nr.blind_exemption_amount",
)
def blind_exemption_amount(context):
    count = field(context, "ca.source_documents.2025_540nr.page_1.field_40", type="whole_number")
    form_cite = embedded(
        "Multiply the number you put in the line 8 box by $153. Enter this number into this field."
    )
    if count is None:
        return no_value(evidence=[form_cite])
    return value(count * dollars(153), evidence=[form_cite])

@field_rule(
    target="ca.source_documents.2025_540nr.page_1.field_42",
    type="whole_number",
    mode="calculated",
    provides="ca.form540nr.senior_exemption_count",
)
def senior_exemption_count(context):
    taxpayer_dob = field(context, "ca.source_documents.2025_540nr.page_1.field_24", type="date")
    spouse_dob = field(context, "ca.source_documents.2025_540nr.page_1.field_25", type="date")
    box_2 = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    line_6 = field(context, "ca.source_documents.2025_540nr.page_1.field_37", type="boolean")

    form_cite = embedded(
        "Line 9. Senior: If you (or your spouse or R D P) are 65 or older, enter 1; if both are 65 or older, enter 2. See instructions."
    )
    instr_senior = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "If you were 65 years of age or older by December 31, 2025*, you should claim an\nadditional exemption credit on line 9. If you are married/or an RDP, each\nspouse/RDP 65 years of age or older should claim an additional credit.",
    )
    instr_cutoff = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "*If your 65th birthday is on January 1, 2026, you are considered to be age 65 on\nDecember 31, 2025.",
    )
    instr_dependent = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
        "Do not claim this credit if someone else can claim you as a dependent on their tax\nreturn.",
    )

    senior_cutoff = date("1961-01-01")
    is_mfj = box_2 == "married_filing_jointly"
    count = 0

    if line_6:
        if not is_mfj:
            return value(whole_number(0), evidence=[form_cite, instr_dependent])
        both_dependents = fact(
            context,
            "both_spouses_can_be_claimed_as_dependents",
            type="boolean",
            label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
            description="Indicate whether both you and your spouse/RDP can be claimed as dependents on another person's tax return.",
        )
        if both_dependents is None:
            return no_value(evidence=[form_cite, instr_dependent])
        if both_dependents:
            return value(whole_number(0), evidence=[form_cite, instr_dependent])
        spouse_is_dependent = fact(
            context,
            "spouse_can_be_claimed_as_dependent",
            type="boolean",
            label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent on someone else's tax return?",
            description="Indicate whether your spouse/RDP is the spouse who can be claimed as a dependent on another person's return.",
        )
        if spouse_is_dependent is None:
            return no_value(evidence=[form_cite, instr_dependent])
        if spouse_is_dependent:
            if taxpayer_dob is not None and taxpayer_dob <= senior_cutoff:
                count = count + 1
        else:
            if spouse_dob is not None and spouse_dob <= senior_cutoff:
                count = count + 1
    else:
        if taxpayer_dob is not None and taxpayer_dob <= senior_cutoff:
            count = count + 1
        if is_mfj and spouse_dob is not None and spouse_dob <= senior_cutoff:
            count = count + 1

    if count == 0:
        return no_value(evidence=[form_cite, instr_senior, instr_cutoff])

    return value(
        whole_number(count),
        evidence=[form_cite, instr_senior, instr_cutoff, instr_dependent],
    )


@field_rule(
    target="ca.source_documents.2025_540nr.page_1.field_43",
    type="money",
    mode="calculated",
    provides="ca.form540nr.senior_exemption_amount",
)
def senior_exemption_amount(context):
    count = field(context, "ca.source_documents.2025_540nr.page_1.field_42", type="whole_number")
    form_cite = embedded(
        "Multiply the number you put in the line 9 box by $153. Enter this number into this field."
    )
    if count is None:
        return no_value(evidence=[form_cite])
    return value(count * dollars(153), evidence=[form_cite])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_44', type='text', mode='user_entry')
def dependent_1_first_name(context):
    val = fact(context, 'dependent.first_name.dependent_1', type='text', label='Dependent 1 First Name', description='Dependent 1 First Name')
    return value(val, evidence=[embedded('Dependent 1'), embedded('First Name')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_45', type='text', mode='user_entry')
def dependent_1_last_name(context):
    val = fact(context, 'dependent.last_name.dependent_1', type='text', label='Dependent 1 Last Name', description='Dependent 1 Last Name')
    return value(val, evidence=[embedded('Dependent 1'), embedded('Last Name')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_46', type='text', mode='user_entry')
def dependent_1_ssn(context):
    val = fact(context, 'dependent.ssn.dependent_1', type='text', label='Dependent 1 SSN', description='Dependent 1 SSN')
    return value(val, evidence=[embedded('Dependent 1'), embedded('instructions.')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_47', type='text', mode='user_entry')
def dependent_1_relationship(context):
    val = fact(context, 'dependent.relationship.dependent_1', type='text', label="Dependent 1 Dependent's relationship to you", description="Dependent 1 Dependent's relationship to you")
    return value(val, evidence=[embedded('Dependent 1'), embedded('relationship')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_48', type='text', mode='user_entry')
def dependent_2_first_name(context):
    val = fact(context, 'dependent.first_name.dependent_2', type='text', label='Dependent 2 First Name', description='Dependent 2 First Name')
    return value(val, evidence=[embedded('Dependent 2'), embedded('First Name')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_49', type='text', mode='user_entry')
def dependent_2_last_name(context):
    val = fact(context, 'dependent.last_name.dependent_2', type='text', label='Dependent 2 Last Name', description='Dependent 2 Last Name')
    return value(val, evidence=[embedded('Dependent 2'), embedded('Last Name')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_50', type='text', mode='user_entry')
def dependent_2_ssn(context):
    val = fact(context, 'dependent.ssn.dependent_2', type='text', label='Dependent 2 SSN', description='Dependent 2 SSN')
    return value(val, evidence=[embedded('Dependent 2'), embedded('instructions.')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_51', type='text', mode='user_entry')
def dependent_2_relationship(context):
    val = fact(context, 'dependent.relationship.dependent_2', type='text', label="Dependent 2 Dependent's relationship to you", description="Dependent 2 Dependent's relationship to you")
    return value(val, evidence=[embedded('Dependent 2'), embedded('relationship')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_52', type='text', mode='user_entry')
def dependent_3_first_name(context):
    val = fact(context, 'dependent.first_name.dependent_3', type='text', label='Dependent 3 First Name', description='Dependent 3 First Name')
    return value(val, evidence=[embedded('Dependent 3'), embedded('First Name')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_53', type='text', mode='user_entry')
def dependent_3_last_name(context):
    val = fact(context, 'dependent.last_name.dependent_3', type='text', label='Dependent 3 Last Name', description='Dependent 3 Last Name')
    return value(val, evidence=[embedded('Dependent 3'), embedded('Last Name')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_54', type='text', mode='user_entry')
def dependent_3_ssn(context):
    val = fact(context, 'dependent.ssn.dependent_3', type='text', label='Dependent 3 SSN', description='Dependent 3 SSN')
    return value(val, evidence=[embedded('Dependent 3'), embedded('instructions.')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_55', type='text', mode='user_entry')
def dependent_3_relationship(context):
    val = fact(context, 'dependent.relationship.dependent_3', type='text', label="Dependent 3 Dependent's relationship to you", description="Dependent 3 Dependent's relationship to you")
    return value(val, evidence=[embedded('Dependent 3'), embedded('relationship')])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_56', type='whole_number', mode='calculated', provides='ca.form540nr.dependent_exemption_count')
def total_dependent_exemptions_count(context):
    ev = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024', 'Count the number\nof dependents listed and enter the total in the box on line 10.')
    line_6 = field(context, 'ca.source_documents.2025_540nr.page_1.field_37', type='boolean')
    if line_6:
        return no_value(evidence=[ev])
    dep1_first = field(context, 'ca.source_documents.2025_540nr.page_1.field_44', type='text')
    dep1_last = field(context, 'ca.source_documents.2025_540nr.page_1.field_45', type='text')
    dep1_ssn = field(context, 'ca.source_documents.2025_540nr.page_1.field_46', type='text')
    dep1_rel = field(context, 'ca.source_documents.2025_540nr.page_1.field_47', type='text')
    dep2_first = field(context, 'ca.source_documents.2025_540nr.page_1.field_48', type='text')
    dep2_last = field(context, 'ca.source_documents.2025_540nr.page_1.field_49', type='text')
    dep2_ssn = field(context, 'ca.source_documents.2025_540nr.page_1.field_50', type='text')
    dep2_rel = field(context, 'ca.source_documents.2025_540nr.page_1.field_51', type='text')
    dep3_first = field(context, 'ca.source_documents.2025_540nr.page_1.field_52', type='text')
    dep3_last = field(context, 'ca.source_documents.2025_540nr.page_1.field_53', type='text')
    dep3_ssn = field(context, 'ca.source_documents.2025_540nr.page_1.field_54', type='text')
    dep3_rel = field(context, 'ca.source_documents.2025_540nr.page_1.field_55', type='text')
    dep1 = dep1_first is not None or dep1_last is not None or dep1_ssn is not None or (dep1_rel is not None)
    dep2 = dep2_first is not None or dep2_last is not None or dep2_ssn is not None or (dep2_rel is not None)
    dep3 = dep3_first is not None or dep3_last is not None or dep3_ssn is not None or (dep3_rel is not None)
    count = 0
    if dep1:
        count = count + 1
    if dep2:
        count = count + 1
    if dep3:
        count = count + 1
        extra = fact(context, 'additional_dependents_count', type='whole_number', label='Number of additional dependents listed on an attached statement (beyond the 3 rows on line 10)')
        if extra is not None and extra > 0:
            count = count + extra
    ev = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024', 'Count the number\nof dependents listed and enter the total in the box on line 10.')
    if count == 0:
        return no_value(evidence=[ev])
    return value(whole_number(count), evidence=[ev])

@field_rule(target='ca.source_documents.2025_540nr.page_1.field_57', type='money', mode='calculated', provides='ca.form540nr.dependent_exemption_amount')
def total_dependent_exemptions_amount(context):
    count = field(context, 'ca.source_documents.2025_540nr.page_1.field_56', type='whole_number')
    ev = embedded('X $475 =')
    if count is None:
        return no_value(evidence=[ev])
    return value(count * dollars(475), evidence=[ev])

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_1",
    type="text",
    mode="calculated",
    provides="ca.form540nr.taxpayer.name",
)
def page_2_taxpayer_name(context):
    first = field(context, "ca.source_documents.2025_540nr.page_1.field_3", type="text")
    middle = field(context, "ca.source_documents.2025_540nr.page_1.field_4", type="text")
    last = field(context, "ca.source_documents.2025_540nr.page_1.field_5", type="text")
    suffix = field(context, "ca.source_documents.2025_540nr.page_1.field_6", type="text")
    cite = embedded("Your name:")
    full_name = ""
    if first is not None and first != "":
        full_name = first
    if middle is not None and middle != "":
        if full_name == "":
            full_name = middle
        else:
            full_name = full_name + " " + middle
    if last is not None and last != "":
        if full_name == "":
            full_name = last
        else:
            full_name = full_name + " " + last
    if suffix is not None and suffix != "":
        if full_name == "":
            full_name = suffix
        else:
            full_name = full_name + " " + suffix
    if full_name == "":
        return no_value(evidence=[cite])
    return value(text(full_name), evidence=[cite])


@field_rule(target="ca.source_documents.2025_540nr.page_2.field_2", type="text", mode="copied")
def page_2_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540nr.page_1.field_7", type="text")
    ev_form = embedded("Your SSN or ITIN:")
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0021",
        "Enter your Social Security Number(s) or Individual Taxpayer Identiﬁcation\nNumber(s) at the top of Form 540NR, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(ssn, evidence=[ev_form, ev_inst])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_3",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_exemption_amount",
)
def total_exemption_amount(context):
    line_7 = field(context, "ca.source_documents.2025_540nr.page_1.field_39", type="money", blank="zero")
    line_8 = field(context, "ca.source_documents.2025_540nr.page_1.field_41", type="money", blank="zero")
    line_9 = field(context, "ca.source_documents.2025_540nr.page_1.field_43", type="money", blank="zero")
    line_10 = field(context, "ca.source_documents.2025_540nr.page_1.field_57", type="money", blank="zero")
    total = line_7 + line_8 + line_9 + line_10
    return value(
        total,
        evidence=[
            embedded("Exemption amount: Add line 7 through line 10"),
            instruction(
                "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0024",
                "Add line 7 through line 10 and enter the total dollar amount of all exemptions for\npersonal, blind, senior, and dependent.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540nr.page_2.field_4", type="money", mode="user_entry")
def total_california_wages(context):
    wages = fact(
        context,
        "ca.form540nr.total_ca_wages",
        type="money",
        label="Total California wages",
        description="Total California wages from your federal Form(s) W-2, box 16",
    )
    return value(
        wages,
        evidence=[
            embedded("Total California wages from your federal"),
            embedded("Form(s) W-2, box 16"),
            instruction(
                "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
                "Enter the total amount of your California wages from your federal Form(s) W-2,\nWage and Tax Statement. This amount appears on federal Form W-2, box 16.",
            ),
        ],
    )


@field_rule(target="ca.source_documents.2025_540nr.page_2.field_5", type="money", mode="user_entry")
def federal_adjusted_gross_income(context):
    agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI)",
        description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b",
    )
    return value(
        agi,
        evidence=[
            embedded("Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR,"),
            embedded("or 1040-NR, line 11b"),
            instruction(
                "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
                "Line 13 – Federal Adjusted Gross Income (AGI) from\n\nfederal Form 1040, 1040-SR, or 1040-NR, line 11b",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_6",
    type="money",
    mode="calculated",
    provides="ca.form540nr.ca_adjustments_subtractions",
)
def california_adjustments_subtractions(context):
    ev_form = embedded(
        "California adjustments – subtractions. Enter the amount from Schedule CA (540NR),"
    )
    ev_sub = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Enter the amount from Schedule CA (540NR), Part II, line 27,\ncolumn B on Form 540NR, line 14.",
    )
    ev_neg_b = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "If the amount on Schedule CA (540NR), Part II, line 27, column B is a negative\nnumber, do not transfer it to Form 540NR, line 14 as a negative number. Instead,\ntransfer the number as a positive number to Form 540NR, line 16.",
    )
    ev_neg_c = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "If the amount on Schedule CA (540NR), Part II, line 27, column C is a negative\nnumber, do not transfer it to Form 540NR, line 16 as a negative number. Instead,\ntransfer the number as a positive number to Form 540NR, line 14.",
    )
    col_b = semantic_value(
        context, "nonresident_adjusted_gross_income_subtractions", type="money"
    )
    col_c = semantic_value(
        context, "nonresident_adjusted_gross_income_additions", type="money"
    )
    total = dollars(0)
    has_value = False
    if col_b is not None and col_b > dollars(0):
        total = total + col_b
        has_value = True
    if col_c is not None and col_c < dollars(0):
        total = total + abs(col_c)
        has_value = True
    if not has_value:
        return no_value(evidence=[ev_form, ev_sub, ev_neg_b, ev_neg_c])
    return value(total, evidence=[ev_form, ev_sub, ev_neg_b, ev_neg_c])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_7",
    type="money",
    mode="calculated",
    provides="ca.form540nr.federal_agi_less_ca_subtractions",
)
def federal_agi_less_ca_subtractions(context):
    ev_form = embedded(
        "Subtract line 14 from line 13. If less than zero, enter the result in parentheses."
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Subtract the amount on line 14 from the amount on line 13. Enter the result on line\n15.",
    )
    line_13 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_5", type="money"
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_540nr.page_2.field_6",
        type="money",
        blank="zero",
    )
    if line_13 is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(line_13 - line_14, evidence=[ev_form, ev_inst])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_8",
    type="money",
    mode="calculated",
    provides="ca.form540nr.ca_adjustments_additions",
)
def california_adjustments_additions(context):
    ev_form = embedded(
        "California adjustments – additions. Enter the amount from Schedule CA (540NR), Part II,"
    )
    ev_add = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Enter the\namount from Schedule CA (540NR), Part II, line 27, column C on Form 540NR, line\n16.",
    )
    ev_neg_b = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "If the amount on Schedule CA (540NR), Part II, line 27, column B is a negative\nnumber, do not transfer it to Form 540NR, line 14 as a negative number. Instead,\ntransfer the number as a positive number to Form 540NR, line 16.",
    )
    ev_neg_c = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "If the amount on Schedule CA (540NR), Part II, line 27, column C is a negative\nnumber, do not transfer it to Form 540NR, line 16 as a negative number. Instead,\ntransfer the number as a positive number to Form 540NR, line 14.",
    )
    col_b = semantic_value(
        context, "nonresident_adjusted_gross_income_subtractions", type="money"
    )
    col_c = semantic_value(
        context, "nonresident_adjusted_gross_income_additions", type="money"
    )
    total = dollars(0)
    has_value = False
    if col_c is not None and col_c > dollars(0):
        total = total + col_c
        has_value = True
    if col_b is not None and col_b < dollars(0):
        total = total + abs(col_b)
        has_value = True
    if not has_value:
        return no_value(evidence=[ev_form, ev_add, ev_neg_b, ev_neg_c])
    return value(total, evidence=[ev_form, ev_add, ev_neg_b, ev_neg_c])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_9",
    type="money",
    mode="calculated",
    provides="ca.form540nr.adjusted_gross_income_all_sources",
)
def adjusted_gross_income_all_sources(context):
    ev_form = embedded(
        "Adjusted gross income from all sources. Combine line 15 and line 16."
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Combine line 15 and line 16. This amount should match the amount on Schedule CA\n(540NR), Part II, line 27, column D.",
    )
    line_15 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_7", type="money"
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_540nr.page_2.field_8",
        type="money",
        blank="zero",
    )
    if line_15 is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(line_15 + line_16, evidence=[ev_form, ev_inst])

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_10",
    type="money",
    mode="calculated",
    provides="ca.form540nr.itemized_or_standard_deduction",
)
def itemized_or_standard_deduction(context):
    ev_form = embedded(
        "Enter the larger of: Your California itemized deductions from Schedule CA (540NR),\nPart III, line 30; OR Your California standard deduction. See instructions"
    )
    ev_larger = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Your California income tax\nwill be less if you take the larger of your California:\n\nItemized deductions (total itemized deductions allowed under California law).\nStandard deduction.",
    )
    ev_mfs = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "If married/or an RDP and ﬁling separate tax returns, you and your spouse/RDP must\neither both itemize your deductions (even if the itemized deductions of one\nspouse/RDP are less than the standard deduction) or both take the standard\ndeduction.",
    )
    ev_itemized = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Itemized Deductions – Figure your California itemized deductions by completing\nSchedule CA (540NR), Part III, line 1 through line 30. Enter the result on Form\n540NR, line 18.",
    )
    ev_std_dir = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0025",
        "Standard Deduction – Find your standard deduction on the California Standard\nDeduction Chart for Most People. If you checked the box on Form 540NR, line 6,\nuse the California Standard Deduction Worksheet for Dependents, instead.",
    )
    ev_chart = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0026",
        "California Standard Deduction Chart for Most People\n\nDo not use this chart if your parent, or someone else, can claim you (or your\nspouse/RDP) as a dependent on their tax return.",
    )
    ev_dep_ws_intro = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0027",
        "Use this worksheet only if your parent, or someone else, can claim you (or your\nspouse/RDP) as a dependent on their return. Use whole dollars only.",
    )
    ev_dep_ws_lines = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0027",
        "1. Enter your earned income from line 2 of the “Standard Deduction Worksheet\nfor Dependents\" in the instructions for federal Form 1040 or 1040-SR.\n2. Minimum standard deduction: $1,350.00.\n3. Enter the larger of line 1 or line 2 here.\n4. Enter the amount shown for your ﬁling status:\nSingle or married/RDP ﬁling separately, enter $5,706.\nMarried/RDP ﬁling jointly, head of household, or qualifying surviving\nspouse/RDP, enter $11,412.\n5. Standard deduction. Enter the smaller of line 3 or line 4 here and on Form\n540NR, line 18.",
    )

    fs_1 = field(
        context, "ca.source_documents.2025_540nr.page_1.field_29", type="choice"
    )
    fs_2 = field(
        context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice"
    )
    fs_3 = field(
        context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice"
    )
    fs_4 = field(
        context, "ca.source_documents.2025_540nr.page_1.field_33", type="choice"
    )
    fs_5 = field(
        context, "ca.source_documents.2025_540nr.page_1.field_34", type="choice"
    )

    status_key = None
    if fs_1 == "single":
        status_key = "single"
    elif fs_2 == "married_filing_jointly":
        status_key = "married_filing_jointly"
    elif fs_3 == "married_filing_separately":
        status_key = "married_filing_separately"
    elif fs_4 == "head_of_household":
        status_key = "head_of_household"
    elif fs_5 == "qualifying_surviving_spouse":
        status_key = "qualifying_surviving_spouse"

    if status_key is None:
        return no_value(evidence=[ev_form, ev_std_dir])

    spouse_itemizes = False
    if status_key == "married_filing_separately":
        spouse_itemizes = fact(
            context,
            "spouse_itemizes_deductions",
            type="boolean",
            label="Does your spouse/RDP itemize deductions on a separate return?",
            description="If married or an RDP and filing separate tax returns, you and your spouse/RDP must either both itemize your deductions or both take the standard deduction.",
        )
        if spouse_itemizes:
            itemized_line_29 = semantic_value(
                context,
                "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
                type="money",
            )
            if itemized_line_29 is None:
                return value(dollars(0), evidence=[ev_form, ev_mfs, ev_itemized])
            return value(itemized_line_29, evidence=[ev_form, ev_mfs, ev_itemized])

    chart_std_ded = lookup(
        context,
        "ca.form540nr.standard_deduction_chart",
        keys=[status_key],
        type="money",
        column="standard_deduction",
    )
    if chart_std_ded is None:
        return no_value(evidence=[ev_form, ev_std_dir, ev_chart])

    line_6 = field(
        context, "ca.source_documents.2025_540nr.page_1.field_37", type="boolean"
    )
    if line_6:
        earned_income = fact(
            context,
            "dependent_standard_deduction_earned_income",
            type="money",
            label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2",
            description="Enter your earned income from line 2 of the Standard Deduction Worksheet for Dependents in the instructions for federal Form 1040 or 1040-SR.",
        )
        if earned_income is None:
            wages_fb = fact(
                context,
                "wages_salaries_tips",
                type="money",
                label="Wages, salaries, tips, etc.",
            )
            if wages_fb is not None and wages_fb > dollars(0):
                earned_income = wages_fb + dollars(450)
        ws_line_1 = (
            round_dollars(earned_income) if earned_income is not None else dollars(0)
        )
        ws_line_2 = dollars(1350)
        ws_line_3 = max(ws_line_1, ws_line_2)
        ws_line_4 = chart_std_ded
        standard_deduction = min(ws_line_3, ws_line_4)
        std_ev = ev_dep_ws_lines
        std_ev_extra = ev_dep_ws_intro
    else:
        standard_deduction = chart_std_ded
        std_ev = ev_chart
        std_ev_extra = ev_std_dir

    if status_key == "married_filing_separately":
        spouse_itemizes = fact(
            context,
            "spouse_itemizes_deductions",
            type="boolean",
            label="Does your spouse/RDP itemize deductions on a separate return?",
        )
        itemized_line_30 = semantic_value(context, "allowable_deductions", type="money")
        if spouse_itemizes is True:
            return value(
                itemized_line_30 if itemized_line_30 is not None else dollars(0),
                evidence=[ev_form, ev_mfs, ev_itemized],
            )
        if spouse_itemizes is False:
            return value(
                standard_deduction,
                evidence=[ev_form, ev_mfs, ev_std_dir, std_ev_extra, std_ev],
            )
        if itemized_line_30 is not None:
            return value(
                max(itemized_line_30, standard_deduction),
                evidence=[ev_form, ev_larger, ev_itemized, ev_std_dir, std_ev_extra, std_ev],
            )
        return value(
            standard_deduction,
            evidence=[ev_form, ev_mfs, ev_std_dir, std_ev_extra, std_ev],
        )

    itemized_line_30 = semantic_value(context, "allowable_deductions", type="money")
    if itemized_line_30 is not None:
        return value(
            max(itemized_line_30, standard_deduction),
            evidence=[ev_form, ev_larger, ev_itemized, ev_std_dir, std_ev_extra, std_ev],
        )
    return value(
        standard_deduction,
        evidence=[ev_form, ev_larger, ev_std_dir, std_ev_extra, std_ev],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_11",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_taxable_income",
)
def total_taxable_income(context):
    ev_form = embedded(
        "Subtract line 18 from line 17. This is your total taxable income. If less than zero,\nenter -0-"
    )
    ev_ccf = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0028",
        "Capital Construction Fund (CCF) – If you claim a deduction on your federal Form\n1040 or 1040-SR, line 15 for a contribution made to a CCF set up under the federal\nMerchant Marine Act of 1936, reduce the amount you would otherwise enter on line\n19 by the amount of the deduction.",
    )
    line_17 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_9", type="money"
    )
    line_18 = field(
        context,
        "ca.source_documents.2025_540nr.page_2.field_10",
        type="money",
        blank="zero",
    )
    if line_17 is None:
        return no_value(evidence=[ev_form, ev_ccf])
    ccf_deduction = fact(
        context,
        "capital_construction_fund_deduction",
        type="money",
        label="Capital Construction Fund (CCF) deduction (federal Form 1040 or 1040-SR, line 15)",
        description="Deduction claimed on federal Form 1040 or 1040-SR, line 15 for a contribution made to a Capital Construction Fund (CCF) set up under the federal Merchant Marine Act of 1936.",
    )
    ccf_amount = ccf_deduction if ccf_deduction is not None else dollars(0)
    taxable_income = max(line_17 - line_18 - ccf_amount, dollars(0))
    return value(taxable_income, evidence=[ev_form, ev_ccf])

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_12",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.tax_from_tax_table",
)
def tax_from_tax_table(context):
    ev_form = embedded("Tax Table")
    ev_line31 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "To ﬁgure your tax on the amount on line 19, use one or more of the following\nmethods and check the matching box(es) on line 31, as applicable:",
    )
    ev_table = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Tax Table – If your taxable income on line 19 is $100,000 or less, use the tax",
    )
    ev_3800 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "FTB 3800 – Generally, you use form FTB 3800, Tax Computation for Certain\nChildren with Unearned Income, to ﬁgure the tax on a separate Form 540NR\nfor your child who was age 18 and under or a full-time student under age 24\non January 1, 2026, and who had more than $2,700 of unearned income. Attach\nform FTB 3800 to the child’s Form 540NR.",
    )
    ev_96 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0096",
        "Use only if your taxable income on Form 540NR, line 19 is more than $100,000. If\n$100,000 or less, use the Tax Table.",
    )
    child_tax = semantic_value(context, "child_tax", type="money")
    if child_tax is not None:
        return value(boolean(False), evidence=[ev_form, ev_line31, ev_3800, ev_table, ev_96])
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_19 is None:
        return no_value(evidence=[ev_form, ev_line31, ev_table, ev_96])
    if line_19 <= dollars(100000):
        return value(boolean(True), evidence=[ev_form, ev_line31, ev_table, ev_96])
    return value(boolean(False), evidence=[ev_form, ev_line31, ev_table, ev_96])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_13",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.tax_from_tax_rate_schedule",
)
def tax_from_tax_rate_schedule(context):
    ev_form = embedded("Tax Rate Schedule")
    ev_line31 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "To ﬁgure your tax on the amount on line 19, use one or more of the following\nmethods and check the matching box(es) on line 31, as applicable:",
    )
    ev_sched = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Tax Rate Schedules – If your taxable income on line 19 is over $100,000, use\nthe tax rate schedule for your ﬁling status.",
    )
    ev_3800 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "FTB 3800 – Generally, you use form FTB 3800, Tax Computation for Certain\nChildren with Unearned Income, to ﬁgure the tax on a separate Form 540NR\nfor your child who was age 18 and under or a full-time student under age 24\non January 1, 2026, and who had more than $2,700 of unearned income. Attach\nform FTB 3800 to the child’s Form 540NR.",
    )
    ev_96 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0096",
        "Use only if your taxable income on Form 540NR, line 19 is more than $100,000. If\n$100,000 or less, use the Tax Table.",
    )
    child_tax = semantic_value(context, "child_tax", type="money")
    if child_tax is not None:
        return value(boolean(False), evidence=[ev_form, ev_line31, ev_3800, ev_sched, ev_96])
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_19 is None:
        return no_value(evidence=[ev_form, ev_line31, ev_sched, ev_96])
    if line_19 > dollars(100000):
        return value(boolean(True), evidence=[ev_form, ev_line31, ev_sched, ev_96])
    return value(boolean(False), evidence=[ev_form, ev_line31, ev_sched, ev_96])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_14",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.tax_from_ftb_3800",
)
def tax_from_ftb_3800(context):
    ev_form = embedded("FTB 3800")
    ev_line31 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "To ﬁgure your tax on the amount on line 19, use one or more of the following\nmethods and check the matching box(es) on line 31, as applicable:",
    )
    ev_3800 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "FTB 3800 – Generally, you use form FTB 3800, Tax Computation for Certain\nChildren with Unearned Income, to ﬁgure the tax on a separate Form 540NR\nfor your child who was age 18 and under or a full-time student under age 24\non January 1, 2026, and who had more than $2,700 of unearned income. Attach\nform FTB 3800 to the child’s Form 540NR.",
    )
    child_tax = semantic_value(context, "child_tax", type="money")
    if child_tax is not None:
        return value(boolean(True), evidence=[ev_form, ev_line31, ev_3800])
    return value(boolean(False), evidence=[ev_form, ev_line31, ev_3800])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_15",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.tax_from_ftb_3803",
)
def tax_from_ftb_3803(context):
    ev_form = embedded("FTB 3803")
    ev_line31 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "To ﬁgure your tax on the amount on line 19, use one or more of the following\nmethods and check the matching box(es) on line 31, as applicable:",
    )
    ev_3803 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Add the amount of tax, if any, from each\nform FTB 3803, line 9, to the amount of your tax from the tax table or tax rate\nschedules and enter the result on Form 540NR, line 31.",
    )
    tax_3803 = semantic_value(context, "tax_on_child_investment_income", type="money")
    if tax_3803 is not None and tax_3803 > dollars(0):
        return value(boolean(True), evidence=[ev_form, ev_line31, ev_3803])
    return value(boolean(False), evidence=[ev_form, ev_line31, ev_3803])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_16",
    type="money",
    mode="calculated",
    provides="ca.form540nr.tax",
)
def line_31_tax(context):
    ev_form = embedded("Tax. Check the box if from:")
    ev_line31 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "To ﬁgure your tax on the amount on line 19, use one or more of the following\nmethods and check the matching box(es) on line 31, as applicable:",
    )
    ev_table = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Tax Table – If your taxable income on line 19 is $100,000 or less, use the tax",
    )
    ev_sched = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Tax Rate Schedules – If your taxable income on line 19 is over $100,000, use\nthe tax rate schedule for your ﬁling status.",
    )
    ev_3800 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "FTB 3800 – Generally, you use form FTB 3800, Tax Computation for Certain\nChildren with Unearned Income, to ﬁgure the tax on a separate Form 540NR\nfor your child who was age 18 and under or a full-time student under age 24\non January 1, 2026, and who had more than $2,700 of unearned income. Attach\nform FTB 3800 to the child’s Form 540NR.",
    )
    ev_3803 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Add the amount of tax, if any, from each\nform FTB 3803, line 9, to the amount of your tax from the tax table or tax rate\nschedules and enter the result on Form 540NR, line 31.",
    )
    ev_96 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0096",
        "Use only if your taxable income on Form 540NR, line 19 is more than $100,000. If\n$100,000 or less, use the Tax Table.",
    )
    ev_step2 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0100",
        "They subtract the amount at the beginning of their range from their taxable income.",
    )
    ev_step3 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0100",
        "They multiply the result from Step 2 by the percentage for their range.",
    )
    ev_step4 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0100",
        "They round the amount from Step 3 to two decimals (if necessary) and add it to the\ntax amount for their income range. After rounding the result, they will enter $4,768\non Form 540NR, line 31.",
    )

    tax_3803 = semantic_value(
        context, "tax_on_child_investment_income", type="money", blank="zero"
    )
    if tax_3803 is None:
        tax_3803 = dollars(0)

    child_tax = semantic_value(context, "child_tax", type="money")
    if child_tax is not None:
        return value(child_tax + tax_3803, evidence=[ev_form, ev_line31, ev_3800, ev_3803])

    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")

    box_1 = field(context, "ca.source_documents.2025_540nr.page_1.field_29", type="choice")
    box_2 = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    box_3 = field(context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice")
    box_4 = field(context, "ca.source_documents.2025_540nr.page_1.field_33", type="choice")
    box_5 = field(context, "ca.source_documents.2025_540nr.page_1.field_34", type="choice")

    status_key = None
    if box_1 == "single":
        status_key = "single"
    elif box_2 == "married_filing_jointly":
        status_key = "married_filing_jointly"
    elif box_3 == "married_filing_separately":
        status_key = "married_filing_separately"
    elif box_4 == "head_of_household":
        status_key = "head_of_household"
    elif box_5 == "qualifying_surviving_spouse":
        status_key = "qualifying_surviving_spouse"

    if line_19 is None or status_key is None:
        return no_value(evidence=[ev_form, ev_line31, ev_96])

    if line_19 <= dollars(100000):
        if line_19 < dollars(1):
            table_tax = dollars(0)
            return value(
                table_tax + tax_3803,
                evidence=[ev_form, ev_line31, ev_table, ev_96, ev_3803],
            )
        table_tax = lookup(
            context,
            "ca.form540nr.tax_table",
            keys=[status_key, round_dollars(line_19)],
            type="money",
            column="tax",
        )
        if table_tax is None:
            return no_value(evidence=[ev_form, ev_line31, ev_table, ev_96])
        return value(
            table_tax + tax_3803,
            evidence=[ev_form, ev_line31, ev_table, ev_96, ev_3803],
        )

    base_tax = lookup(
        context,
        "ca.form540nr.tax_rate_schedules",
        keys=[status_key, line_19],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "ca.form540nr.tax_rate_schedules",
        keys=[status_key, line_19],
        type="rate",
        column="rate",
    )
    amount_over = lookup(
        context,
        "ca.form540nr.tax_rate_schedules",
        keys=[status_key, line_19],
        type="money",
        column="amount_over",
    )
    if base_tax is None or rate is None or amount_over is None:
        return no_value(evidence=[ev_form, ev_line31, ev_sched, ev_96])
    excess = line_19 - amount_over
    schedule_tax = round_dollars(base_tax + round_cents(excess * rate))
    return value(
        schedule_tax + tax_3803,
        evidence=[ev_form, ev_line31, ev_sched, ev_96, ev_step2, ev_step3, ev_step4, ev_3803],
    )

@field_rule(target="ca.source_documents.2025_540nr.page_2.field_17", type="money", mode="copied")
def ca_adjusted_gross_income_line_32(context):
    val = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
    ev_line = embedded("CA adjusted gross income from")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Enter on\nForm 540NR, line 32 the amount from Schedule CA (540NR), Part IV, line 1.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_instr])
    return value(val, evidence=[ev_line, ev_instr])


@field_rule(target="ca.source_documents.2025_540nr.page_2.field_18", type="money", mode="copied")
def ca_taxable_income_line_35(context):
    val = semantic_value(context, "california_taxable_income", type="money")
    ev_line = embedded("CA Taxable Income from Schedule CA (540NR), Part IV, line 5. . . . . . . . . . . . . . . . . .")
    if val is None:
        return no_value(evidence=[ev_line])
    return value(val, evidence=[ev_line])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_19",
    type="text",
    mode="calculated",
    provides="ca.form540nr.ca_tax_rate.integer",
)
def ca_tax_rate_integer_part(context):
    ev_line = embedded("CA Tax Rate. Divide line 31 by line 19. . . . . . . . . . . . . . . . . . . . . . .")
    ev_round = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "In this computation, the FTB rounds the tax rate to four digits after the decimal.",
    )
    line_31 = field(context, "ca.source_documents.2025_540nr.page_2.field_16", type="money")
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_31 is None or line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[ev_line, ev_round])
    hundred = dollars(1) / cents(1)
    scale = hundred * hundred
    scaled_money = round_dollars(dollars((line_31 / line_19) * scale))
    scaled_int = scaled_money / dollars(1)
    int_part = 1 if scaled_int >= scale else 0
    return value(text(digit(int_part, 1, 1)), evidence=[ev_line, ev_round])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_20",
    type="text",
    mode="calculated",
    provides="ca.form540nr.ca_tax_rate.decimal",
)
def ca_tax_rate_decimal_part(context):
    ev_line = embedded("CA Tax Rate. Divide line 31 by line 19. . . . . . . . . . . . . . . . . . . . . . .")
    ev_digits = embedded("Line 36. Enter 4 digits after decimal point")
    ev_round = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "In this computation, the FTB rounds the tax rate to four digits after the decimal.",
    )
    line_31 = field(context, "ca.source_documents.2025_540nr.page_2.field_16", type="money")
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_31 is None or line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[ev_line, ev_digits, ev_round])
    hundred = dollars(1) / cents(1)
    scale = hundred * hundred
    scaled_money = round_dollars(dollars((line_31 / line_19) * scale))
    scaled_int = scaled_money / dollars(1)
    int_part = 1 if scaled_int >= scale else 0
    frac = scaled_int - int_part * scale
    result = digit(frac, 1, 4) + digit(frac, 2, 4) + digit(frac, 3, 4) + digit(frac, 4, 4)
    return value(text(result), evidence=[ev_line, ev_digits, ev_round])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_21",
    type="money",
    mode="calculated",
    provides="ca.form540nr.ca_tax_before_exemption_credits",
)
def ca_tax_before_exemption_credits(context):
    ev_line = embedded("CA Tax Before Exemption Credits. Multiply line 35 by line 36")
    ev_rate = embedded("CA Tax Rate. Divide line 31 by line 19. . . . . . . . . . . . . . . . . . . . . . .")
    ev_round = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "In this computation, the FTB rounds the tax rate to four digits after the decimal.",
    )
    line_35 = field(context, "ca.source_documents.2025_540nr.page_2.field_18", type="money")
    line_31 = field(context, "ca.source_documents.2025_540nr.page_2.field_16", type="money")
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_35 is None:
        return no_value(evidence=[ev_line])
    if line_31 is None or line_19 is None or line_19 <= dollars(0):
        return value(dollars(0), evidence=[ev_line, ev_rate])
    hundred = dollars(1) / cents(1)
    scale = hundred * hundred
    scaled_money = round_dollars(dollars((line_31 / line_19) * scale))
    scaled_int = scaled_money / dollars(1)
    result = round_dollars(line_35 * scaled_int / scale)
    return value(result, evidence=[ev_line, ev_rate, ev_round])

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_22",
    type="text",
    mode="calculated",
    provides="ca.form540nr.ca_exemption_credit_percentage.integer",
)
def ca_exemption_credit_percentage_integer_part(context):
    ev_line = embedded("CA Exemption Credit Percentage. Divide line 35 by line 19.")
    ev_cap = embedded("If more than 1, enter 1.0000.")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Divide the California Taxable Income (line 35) by Total Taxable Income (line 19).",
    )
    line_35 = field(context, "ca.source_documents.2025_540nr.page_2.field_18", type="money")
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_35 is None or line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[ev_line, ev_cap, ev_instr])
    ratio = line_35 / line_19
    if ratio > 1:
        ratio = 1
    if ratio < 0:
        ratio = 0
    hundred = dollars(1) / cents(1)
    scale = hundred * hundred
    scaled_int = round_dollars(dollars(ratio * scale)) / dollars(1)
    int_part = 1 if scaled_int >= scale else 0
    return value(text(digit(int_part, 1, 1)), evidence=[ev_line, ev_cap, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_23",
    type="text",
    mode="calculated",
    provides="ca.form540nr.ca_exemption_credit_percentage.decimal",
)
def ca_exemption_credit_percentage_decimal_part(context):
    ev_line = embedded("CA Exemption Credit Percentage. Divide line 35 by line 19.")
    ev_cap = embedded("If more than 1, enter 1.0000.")
    ev_digits = embedded("Line 38. Enter 4 digits after decimal point")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Divide the California Taxable Income (line 35) by Total Taxable Income (line 19).",
    )
    line_35 = field(context, "ca.source_documents.2025_540nr.page_2.field_18", type="money")
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_35 is None or line_19 is None or line_19 <= dollars(0):
        return no_value(evidence=[ev_line, ev_cap, ev_digits, ev_instr])
    ratio = line_35 / line_19
    if ratio > 1:
        ratio = 1
    if ratio < 0:
        ratio = 0
    hundred = dollars(1) / cents(1)
    scale = hundred * hundred
    scaled_int = round_dollars(dollars(ratio * scale)) / dollars(1)
    int_part = 1 if scaled_int >= scale else 0
    frac = scaled_int - int_part * scale
    result = digit(frac, 1, 4) + digit(frac, 2, 4) + digit(frac, 3, 4) + digit(frac, 4, 4)
    return value(text(result), evidence=[ev_line, ev_cap, ev_digits, ev_instr])

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_24",
    type="money",
    mode="calculated",
    provides="ca.form540nr.ca_prorated_exemption_credits",
)
def ca_prorated_exemption_credits(context):
    ev_line = embedded("CA Prorated Exemption Credits. Multiply line 11 by line 38.")
    ev_see = embedded("If the amount on line 13 is more than $252,203, see instructions")
    ev_pct = embedded("If more than 1, enter 1.0000.")
    ev_no = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Multiply line 11 by line 38.",
    )
    ev_limit = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "If your federal AGI on line 13 is more\nthan the amount listed below for your ﬁling status, your credits will be limited.",
    )
    ev_hundred = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0029",
        "Tax Table – If your taxable income on line 19 is $100,000 or less, use the tax",
    )

    line_11 = field(context, "ca.source_documents.2025_540nr.page_2.field_3", type="money")
    int_text = field(context, "ca.source_documents.2025_540nr.page_2.field_22", type="text")
    dec_text = field(context, "ca.source_documents.2025_540nr.page_2.field_23", type="text")
    if line_11 is None or int_text is None or dec_text is None:
        return no_value(evidence=[ev_line, ev_no])

    hundred = dollars(1) / cents(1)
    scale = hundred * hundred
    int_part = 0
    if int_text == digit(1, 1, 1):
        int_part = 1
    frac = 0
    for hi in range(100):
        for lo in range(100):
            candidate = digit(hi, 1, 2) + digit(hi, 2, 2) + digit(lo, 1, 2) + digit(lo, 2, 2)
            if candidate == dec_text:
                frac = hi * hundred + lo
    percentage = int_part + frac / scale

    line_13 = field(context, "ca.source_documents.2025_540nr.page_2.field_5", type="money")

    status_single = field(context, "ca.source_documents.2025_540nr.page_1.field_29", type="choice")
    status_mfj = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    status_mfs = field(context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice")
    status_hoh = field(context, "ca.source_documents.2025_540nr.page_1.field_33", type="choice")
    status_qss = field(context, "ca.source_documents.2025_540nr.page_1.field_34", type="choice")
    status_key = None
    if status_single is not None:
        status_key = "single"
    elif status_mfj is not None:
        status_key = "married_filing_jointly"
    elif status_mfs is not None:
        status_key = "married_filing_separately"
    elif status_hoh is not None:
        status_key = "head_of_household"
    elif status_qss is not None:
        status_key = "qualifying_surviving_spouse"

    threshold = None
    if status_key is not None:
        threshold = lookup(
            context,
            "ca.form540nr.exemption_credit_limitation",
            keys=[status_key],
            type="money",
            column="agi_threshold",
        )

    if line_13 is None or threshold is None or line_13 <= threshold:
        result = round_dollars(line_11 * percentage)
        return value(result, evidence=[ev_line, ev_see, ev_no, ev_limit, ev_pct, ev_hundred])

    ev_ws = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "Use whole dollars only.")
    ev_a = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "a. Enter the amount from Form 540NR, line 13.")
    ev_b = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "b. Enter the amount for your ﬁling status on line b:")
    ev_c = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "c. Subtract line b from line a.")
    ev_d = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
        "d. Divide line c by $2,500 ($1,250 if married/RDP ﬁling separately). If the result is\n\nnot a whole number, round it to the next higher whole number.",
    )
    ev_e = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "e. Multiply line d by $6.")
    ev_f = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
        "f. Add the numbers from the boxes on Form 540NR, line 7, line 8, and line 9 (not\n\nthe dollar amounts).",
    )
    ev_g = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "g. Multiply line e by line f.")
    ev_h = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "h. Add the total dollar amounts from Form 540NR, line 7, line 8, and line 9.")
    ev_i = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "i. Subtract line g from line h. If zero or less, enter -0-.")
    ev_j = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "j. Enter the number from the box on Form 540NR, line 10 (not the dollar amount).")
    ev_k = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "k. Multiply line e by line j.")
    ev_l = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "l. Enter the dollar amount from Form 540NR, line 10.")
    ev_m = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "m. Subtract line k from line l. If zero or less, enter -0-.")
    ev_n = instruction("ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030", "n. Add line i and line m. Enter the result here.")
    ev_o = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
        "o. Multiply the amount on line n by the CA Exemption Credit Percentage on Form\n\n540NR, line 38. Enter the result here and on Form 540NR, line 39.",
    )

    line_a = line_13
    line_b = threshold
    line_c = line_a - line_b
    if status_key == "married_filing_separately":
        divisor = dollars(1250)
    else:
        divisor = dollars(2500)
    line_d = round_up_dollars(dollars(line_c / divisor)) / dollars(1)
    line_e = line_d * dollars(6)

    count_7 = field(context, "ca.source_documents.2025_540nr.page_1.field_38", type="whole_number", blank="zero")
    count_8 = field(context, "ca.source_documents.2025_540nr.page_1.field_40", type="whole_number", blank="zero")
    count_9 = field(context, "ca.source_documents.2025_540nr.page_1.field_42", type="whole_number", blank="zero")
    line_f = count_7 + count_8 + count_9
    line_g = line_e * line_f

    amt_7 = field(context, "ca.source_documents.2025_540nr.page_1.field_39", type="money", blank="zero")
    amt_8 = field(context, "ca.source_documents.2025_540nr.page_1.field_41", type="money", blank="zero")
    amt_9 = field(context, "ca.source_documents.2025_540nr.page_1.field_43", type="money", blank="zero")
    line_h = amt_7 + amt_8 + amt_9
    line_i = max(line_h - line_g, dollars(0))

    line_j = field(context, "ca.source_documents.2025_540nr.page_1.field_56", type="whole_number", blank="zero")
    line_k = line_e * line_j
    line_l = field(context, "ca.source_documents.2025_540nr.page_1.field_57", type="money", blank="zero")
    line_m = max(line_l - line_k, dollars(0))

    line_n = line_i + line_m
    line_o = round_dollars(line_n * percentage)
    return value(
        line_o,
        evidence=[
            ev_line, ev_see, ev_limit, ev_pct, ev_hundred, ev_ws, ev_a, ev_b, ev_c, ev_d, ev_e,
            ev_f, ev_g, ev_h, ev_i, ev_j, ev_k, ev_l, ev_m, ev_n, ev_o,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_25",
    type="money",
    mode="calculated",
    provides="ca.form540nr.ca_regular_tax_before_credits",
)
def ca_regular_tax_before_credits(context):
    ev = embedded("CA Regular Tax Before Credits. Subtract line 39 from line 37. If less than zero, enter -0-.")
    line_37 = field(context, "ca.source_documents.2025_540nr.page_2.field_21", type="money")
    line_39 = field(context, "ca.source_documents.2025_540nr.page_2.field_24", type="money", blank="zero")
    if line_37 is None:
        return no_value(evidence=[ev])
    diff = line_37 - line_39
    if diff < dollars(0):
        return value(dollars(0), evidence=[ev])
    return value(diff, evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_26",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.tax_from_schedule_g1",
)
def line_41_schedule_g1_box(context):
    ev_box = embedded("Schedule G-1")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0031",
        "Attach Schedule G-1\nto your tax return.",
    )
    total_g1 = semantic_value(context, "total_tax_on_lump_sum_distribution", type="money")
    cap_gain = semantic_value(context, "capital_gain_tax_elected", type="money")
    applies = False
    if total_g1 is not None and total_g1 > dollars(0):
        applies = True
    if cap_gain is not None and cap_gain > dollars(0):
        applies = True
    return value(boolean(applies), evidence=[ev_box, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_27",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.tax_from_ftb_5870a",
)
def line_41_ftb_5870a_box(context):
    ev_box = embedded("FTB 5870A")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0031",
        "Attach form FTB 5870A to your tax return.",
    )
    p1 = semantic_value(context, "ca.form5870a.part_1.line_26", type="money")
    p2a = semantic_value(context, "ca.form5870a.part_2.section_a.line_14", type="money")
    p2b = semantic_value(context, "ca.form5870a.part_2.section_b.line_16", type="money")
    applies = False
    if p1 is not None and p1 > dollars(0):
        applies = True
    if p2a is not None and p2a > dollars(0):
        applies = True
    if p2b is not None and p2b > dollars(0):
        applies = True
    return value(boolean(applies), evidence=[ev_box, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_28",
    type="money",
    mode="calculated",
    provides="ca.form540nr.other_taxes",
)
def line_41_other_taxes(context):
    ev_line = embedded("Tax. See instructions.")
    ev_g1 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0031",
        "get California Schedule G-1, Tax on Lump-Sum Distributions, to\nﬁgure your tax by special methods that may result in less tax.",
    )
    ev_5870a = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0031",
        "get form FTB 5870A, Tax on Accumulation Distribution of Trusts,\nto ﬁgure the additional tax.",
    )
    total_g1 = semantic_value(context, "total_tax_on_lump_sum_distribution", type="money")
    if total_g1 is None:
        total_g1 = semantic_value(context, "capital_gain_tax_elected", type="money", blank="zero")
    if total_g1 is None:
        total_g1 = dollars(0)
    p1 = semantic_value(context, "ca.form5870a.part_1.line_26", type="money", blank="zero")
    p2a = semantic_value(context, "ca.form5870a.part_2.section_a.line_14", type="money", blank="zero")
    p2b = semantic_value(context, "ca.form5870a.part_2.section_b.line_16", type="money", blank="zero")
    if p1 is None:
        p1 = dollars(0)
    if p2a is None:
        p2a = dollars(0)
    if p2b is None:
        p2b = dollars(0)
    total = total_g1 + p1 + p2a + p2b
    if total > dollars(0):
        return value(total, evidence=[ev_line, ev_g1, ev_5870a])
    return no_value(evidence=[ev_line, ev_g1, ev_5870a])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_29",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_tax_before_credits",
)
def line_42_total_tax_before_credits(context):
    ev = embedded("Add line 40 and line 41")
    line_40 = field(context, "ca.source_documents.2025_540nr.page_2.field_25", type="money")
    line_41 = field(context, "ca.source_documents.2025_540nr.page_2.field_28", type="money", blank="zero")
    if line_40 is None:
        return no_value(evidence=[ev])
    return value(line_40 + line_41, evidence=[ev])

@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_30",
    type="money",
    mode="calculated",
    provides="ca.form540nr.child_and_dependent_care_credit",
)
def child_and_dependent_care_credit_line_50(context):
    ev_form = embedded(
        "Nonrefundable Child and Dependent Care Expenses Credit. See instructions."
    )
    ev_attach = embedded("Attach form FTB 3506.")
    ev_3506 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Complete\nand attach form FTB 3506, Child and Dependent Care Expenses Credit.",
    )
    ev_sched_p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR)",
    )
    sched_p_credit = semantic_value(
        context,
        "ca.schedulep540nr.child_and_dependent_care_expenses_credit_used",
        type="money",
    )
    if sched_p_credit is not None:
        return value(sched_p_credit, evidence=[ev_form, ev_attach, ev_sched_p])
    ftb_3506_credit = semantic_value(
        context,
        "child_and_dependent_care_credit",
        type="money",
    )
    if ftb_3506_credit is None or not election(context, "claim_child_and_dependent_care_credit", label="Claim California child and dependent care expenses credit"):
        return no_value(evidence=[ev_form, ev_attach, ev_3506])
    return value(ftb_3506_credit, evidence=[ev_form, ev_attach, ev_3506])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_31",
    type="money",
    mode="calculated",
    provides="ca.form540nr.joint_custody_head_of_household_credit",
)
def joint_custody_head_of_household_credit_line_51(context):
    ev_form = embedded("Line 51. Credit for joint custody head of household. See instructions.")
    ev_sched_p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR) and you claim\nany of the credits on line 51 through line 53, do not enter an amount on line 51\nthrough line 53.",
    )
    ev_status = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0037",
        "You may not claim this credit if you used the head of household, married/RDP ﬁling\njointly, or the qualifying surviving spouse/RDP ﬁling status.",
    )
    ev_elig = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0037",
        "Claim the credit if unmarried and not an RDP at the end of 2025 (or if married/or an\nRDP, you lived apart from your spouse/RDP for all of 2025 and you used the\nmarried/RDP ﬁling separately ﬁling status);",
    )
    ev_agi = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0037",
        "If your federal AGI is more than $252,203, subtract line n from the AGI Limitation\nWorksheet within line 39 instructions from line 31 of Form 540NR and enter this\namount on line 1 of the worksheet below to calculate your credit.",
    )
    ev_ws = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0037",
        "Use the worksheet below to ﬁgure this credit using whole dollars only:\n\n1. Subtract line 11 from line 31 on Form 540NR and enter the result here.\n2. Enter the amount from Form 540NR, line 41.\n3. Add line 1 and line 2.\n4. Credit percentage – 30% (.30)\n5. Credit amount. Multiply line 3 by line 4. Enter on this line the result or $610,\nwhichever is less. Enter this amount on Form 540NR, line 51.",
    )

    sched_p_amt = semantic_value(
        context, "ca.schedulep540nr.alternative_minimum_tax", type="money"
    )
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_sched_p])

    box_1 = field(context, "ca.source_documents.2025_540nr.page_1.field_29", type="choice")
    box_3 = field(context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice")
    is_single = box_1 == "single"
    is_mfs = box_3 == "married_filing_separately"
    if not is_single and not is_mfs:
        return no_value(evidence=[ev_form, ev_status])

    if is_mfs:
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Did you live apart from your spouse/RDP for all of 2025?",
        )
        if not lived_apart:
            return no_value(evidence=[ev_form, ev_elig])

    line_31 = field(context, "ca.source_documents.2025_540nr.page_2.field_16", type="money")
    if line_31 is None:
        return no_value(evidence=[ev_form, ev_ws])

    qualifies = fact(
        context,
        "ca.form540nr.qualifies_joint_custody_head_of_household_credit",
        type="boolean",
        label="Qualify for Credit for Joint Custody Head of Household?",
        description=(
            "Did you furnish more than one-half the household expenses for your home that served as the main "
            "home of your child, step-child, or grandchild for at least 146 days but not more than 219 days of "
            "2025 under a decree of dissolution, legal separation, or written agreement where proceedings were "
            "initiated (and if the child is married/RDP, are you entitled to claim a dependent exemption for the child)?"
        ),
    )
    if not qualifies:
        return no_value(evidence=[ev_form, ev_elig])

    line_11 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_3", type="money", blank="zero"
    )
    line_13 = field(context, "ca.source_documents.2025_540nr.page_2.field_5", type="money")
    line_41 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_28", type="money", blank="zero"
    )

    if line_13 is not None and line_13 > dollars(252203):
        ev_lim_b = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "Single or married/RDP ﬁling separately: $252,203",
        )
        ev_lim_c = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "c. Subtract line b from line a.",
        )
        ev_lim_d = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "d. Divide line c by $2,500 ($1,250 if married/RDP ﬁling separately). If the result is\n\nnot a whole number, round it to the next higher whole number.",
        )
        ev_lim_e = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "e. Multiply line d by $6.",
        )
        ev_lim_f = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "f. Add the numbers from the boxes on Form 540NR, line 7, line 8, and line 9 (not\n\nthe dollar amounts).",
        )
        ev_lim_g = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "g. Multiply line e by line f.",
        )
        ev_lim_h = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "h. Add the total dollar amounts from Form 540NR, line 7, line 8, and line 9.",
        )
        ev_lim_i = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "i. Subtract line g from line h. If zero or less, enter -0-.",
        )
        ev_lim_j = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "j. Enter the number from the box on Form 540NR, line 10 (not the dollar amount).",
        )
        ev_lim_k = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "k. Multiply line e by line j.",
        )
        ev_lim_l = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "l. Enter the dollar amount from Form 540NR, line 10.",
        )
        ev_lim_m = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "m. Subtract line k from line l. If zero or less, enter -0-.",
        )
        ev_lim_n = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "n. Add line i and line m. Enter the result here.",
        )
        line_c = line_13 - dollars(252203)
        divisor = dollars(1250) if is_mfs else dollars(2500)
        line_d = round_up_dollars(dollars(line_c / divisor)) / dollars(1)
        line_e = line_d * dollars(6)
        count_7 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_38", type="whole_number", blank="zero"
        )
        count_8 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_40", type="whole_number", blank="zero"
        )
        count_9 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_42", type="whole_number", blank="zero"
        )
        line_g = line_e * (count_7 + count_8 + count_9)
        amt_7 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_39", type="money", blank="zero"
        )
        amt_8 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_41", type="money", blank="zero"
        )
        amt_9 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_43", type="money", blank="zero"
        )
        line_i = max((amt_7 + amt_8 + amt_9) - line_g, dollars(0))
        line_j = field(
            context, "ca.source_documents.2025_540nr.page_1.field_56", type="whole_number", blank="zero"
        )
        line_k = line_e * line_j
        line_l = field(
            context, "ca.source_documents.2025_540nr.page_1.field_57", type="money", blank="zero"
        )
        line_m = max(line_l - line_k, dollars(0))
        line_n = line_i + line_m
        ws_line_1 = line_31 - line_n
        ws_line_3 = ws_line_1 + line_41
        credit = min(max(round_dollars(ws_line_3 * 0.30), dollars(0)), dollars(610))
        return value(
            credit,
            evidence=[
                ev_form, ev_elig, ev_agi, ev_ws, ev_lim_b, ev_lim_c, ev_lim_d, ev_lim_e,
                ev_lim_f, ev_lim_g, ev_lim_h, ev_lim_i, ev_lim_j, ev_lim_k, ev_lim_l,
                ev_lim_m, ev_lim_n,
            ],
        )

    ws_line_1 = line_31 - line_11
    ws_line_3 = ws_line_1 + line_41
    credit = min(max(round_dollars(ws_line_3 * 0.30), dollars(0)), dollars(610))
    return value(credit, evidence=[ev_form, ev_elig, ev_agi, ev_ws])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_32",
    type="money",
    mode="calculated",
    provides="ca.form540nr.dependent_parent_credit",
)
def dependent_parent_credit_line_52(context):
    ev_form = embedded("Credit for dependent parent. See instructions.")
    ev_sched_p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR) and you claim\nany of the credits on line 51 through line 53, do not enter an amount on line 51\nthrough line 53.",
    )
    ev_status = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0038",
        "You may not claim this credit if you used the single, head of household, qualifying\nsurviving spouse/RDP, or married/RDP ﬁling jointly ﬁling status.",
    )
    ev_both = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0038",
        "If you qualify for both the Credit for Joint Custody Head of Household and the\nCredit for Dependent Parent, you are only allowed to claim one or the other, not\nboth. Select the credit that will allow the maximum beneﬁt.",
    )
    ev_ref = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0038",
        "To ﬁgure the amount of this credit, use the worksheet for the Credit for Joint\nCustody Head of Household within line 51 instructions.",
    )
    ev_cap = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0038",
        "On the last line of the worksheet, enter the result or $610, whichever is less. Enter\nthis amount on Form 540NR, line 52.",
    )
    ev_agi = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0037",
        "If your federal AGI is more than $252,203, subtract line n from the AGI Limitation\nWorksheet within line 39 instructions from line 31 of Form 540NR and enter this\namount on line 1 of the worksheet below to calculate your credit.",
    )
    ev_ws = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0037",
        "Use the worksheet below to ﬁgure this credit using whole dollars only:\n\n1. Subtract line 11 from line 31 on Form 540NR and enter the result here.\n2. Enter the amount from Form 540NR, line 41.\n3. Add line 1 and line 2.\n4. Credit percentage – 30% (.30)\n5. Credit amount. Multiply line 3 by line 4. Enter on this line the result or $610,\nwhichever is less. Enter this amount on Form 540NR, line 51.",
    )

    sched_p_amt = semantic_value(
        context, "ca.schedulep540nr.alternative_minimum_tax", type="money"
    )
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_sched_p])

    box_3 = field(context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice")
    if box_3 != "married_filing_separately":
        return no_value(evidence=[ev_form, ev_status])

    line_51 = field(context, "ca.source_documents.2025_540nr.page_2.field_31", type="money")
    if line_51 is not None and line_51 > dollars(0):
        return no_value(evidence=[ev_form, ev_both])

    line_31 = field(context, "ca.source_documents.2025_540nr.page_2.field_16", type="money")
    if line_31 is None:
        return no_value(evidence=[ev_form, ev_ref, ev_ws])

    qualifies = fact(
        context,
        "ca.form540nr.qualifies_dependent_parent_credit",
        type="boolean",
        label="Qualify for Credit for Dependent Parent?",
        description=(
            "Were you married or an RDP at the end of 2025 filing separately, your spouse/RDP was not a "
            "member of your household during the last six months of 2025, and you furnished over one-half "
            "the household expenses for your dependent mother's or father's home?"
        ),
    )
    if not qualifies:
        return no_value(evidence=[ev_form, ev_status])

    line_11 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_3", type="money", blank="zero"
    )
    line_13 = field(context, "ca.source_documents.2025_540nr.page_2.field_5", type="money")
    line_41 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_28", type="money", blank="zero"
    )

    if line_13 is not None and line_13 > dollars(252203):
        ev_lim_b = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "Single or married/RDP ﬁling separately: $252,203",
        )
        ev_lim_c = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "c. Subtract line b from line a.",
        )
        ev_lim_d = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "d. Divide line c by $2,500 ($1,250 if married/RDP ﬁling separately). If the result is\n\nnot a whole number, round it to the next higher whole number.",
        )
        ev_lim_e = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "e. Multiply line d by $6.",
        )
        ev_lim_f = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "f. Add the numbers from the boxes on Form 540NR, line 7, line 8, and line 9 (not\n\nthe dollar amounts).",
        )
        ev_lim_g = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "g. Multiply line e by line f.",
        )
        ev_lim_h = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "h. Add the total dollar amounts from Form 540NR, line 7, line 8, and line 9.",
        )
        ev_lim_i = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "i. Subtract line g from line h. If zero or less, enter -0-.",
        )
        ev_lim_j = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "j. Enter the number from the box on Form 540NR, line 10 (not the dollar amount).",
        )
        ev_lim_k = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "k. Multiply line e by line j.",
        )
        ev_lim_l = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "l. Enter the dollar amount from Form 540NR, line 10.",
        )
        ev_lim_m = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "m. Subtract line k from line l. If zero or less, enter -0-.",
        )
        ev_lim_n = instruction(
            "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0030",
            "n. Add line i and line m. Enter the result here.",
        )
        line_c = line_13 - dollars(252203)
        line_d = round_up_dollars(dollars(line_c / dollars(1250))) / dollars(1)
        line_e = line_d * dollars(6)
        count_7 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_38", type="whole_number", blank="zero"
        )
        count_8 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_40", type="whole_number", blank="zero"
        )
        count_9 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_42", type="whole_number", blank="zero"
        )
        line_g = line_e * (count_7 + count_8 + count_9)
        amt_7 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_39", type="money", blank="zero"
        )
        amt_8 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_41", type="money", blank="zero"
        )
        amt_9 = field(
            context, "ca.source_documents.2025_540nr.page_1.field_43", type="money", blank="zero"
        )
        line_i = max((amt_7 + amt_8 + amt_9) - line_g, dollars(0))
        line_j = field(
            context, "ca.source_documents.2025_540nr.page_1.field_56", type="whole_number", blank="zero"
        )
        line_k = line_e * line_j
        line_l = field(
            context, "ca.source_documents.2025_540nr.page_1.field_57", type="money", blank="zero"
        )
        line_m = max(line_l - line_k, dollars(0))
        line_n = line_i + line_m
        ws_line_1 = line_31 - line_n
        ws_line_3 = ws_line_1 + line_41
        credit = min(max(round_dollars(ws_line_3 * 0.30), dollars(0)), dollars(610))
        return value(
            credit,
            evidence=[
                ev_form, ev_ref, ev_cap, ev_agi, ev_ws, ev_lim_b, ev_lim_c, ev_lim_d,
                ev_lim_e, ev_lim_f, ev_lim_g, ev_lim_h, ev_lim_i, ev_lim_j, ev_lim_k,
                ev_lim_l, ev_lim_m, ev_lim_n,
            ],
        )

    ws_line_1 = line_31 - line_11
    ws_line_3 = ws_line_1 + line_41
    credit = min(max(round_dollars(ws_line_3 * 0.30), dollars(0)), dollars(610))
    return value(credit, evidence=[ev_form, ev_ref, ev_cap, ev_agi, ev_ws])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_33",
    type="money",
    mode="calculated",
    provides="ca.form540nr.senior_head_of_household_credit",
)
def senior_head_of_household_credit_line_53(context):
    ev_form = embedded("Line 53. Credit for senior head of household. See instructions.")
    ev_sched_p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR) and you claim\nany of the credits on line 51 through line 53, do not enter an amount on line 51\nthrough line 53.",
    )
    ev_age = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0039",
        "Were 65 years of age or older on December 31, 2025*.",
    )
    ev_bday = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0039",
        "*If your 65th birthday is on January 1, 2026, you are considered to be age 65 on\nDecember 31, 2025.",
    )
    ev_hoh = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0039",
        "Qualiﬁed as a head of household in 2023 or 2024 by providing a household for\na qualifying individual who died during 2023 or 2024.",
    )
    ev_agi = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0039",
        "Did not have AGI over $98,652 for 2025.",
    )
    ev_ws = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0039",
        "Use this worksheet to ﬁgure this credit using whole dollars only:\n\n1. Enter the amount from Form 540NR, line 19.\n2. Credit percentage – 2%: .02\n3. Credit amount. Multiply line 1 by line 2. Enter on this line the result or $1,860,\nwhichever is less. Enter this amount on Form 540NR, line 53.",
    )

    sched_p_amt = semantic_value(
        context, "ca.schedulep540nr.alternative_minimum_tax", type="money"
    )
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_sched_p])

    box_2 = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    taxpayer_dob = field(
        context, "ca.source_documents.2025_540nr.page_1.field_24", type="date"
    )
    if box_2 == "married_filing_jointly":
        spouse_dob = field(
            context, "ca.source_documents.2025_540nr.page_1.field_25", type="date"
        )
        if (
            taxpayer_dob is not None
            and taxpayer_dob > date("1961-01-01")
            and spouse_dob is not None
            and spouse_dob > date("1961-01-01")
        ):
            return no_value(evidence=[ev_form, ev_age, ev_bday])
    else:
        if taxpayer_dob is not None and taxpayer_dob > date("1961-01-01"):
            return no_value(evidence=[ev_form, ev_age, ev_bday])

    line_17 = field(context, "ca.source_documents.2025_540nr.page_2.field_9", type="money")
    if line_17 is None or line_17 > dollars(98652):
        return no_value(evidence=[ev_form, ev_agi])

    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if line_19 is None:
        return no_value(evidence=[ev_form, ev_ws])

    claim_credit = election(
        context,
        "ca.form540nr.claim_senior_head_of_household_credit",
        label="Claim Credit for Senior Head of Household?",
        description=(
            "Select Yes if you were age 65 or older on December 31, 2025, qualified as a head of household "
            "in 2023 or 2024 by providing a household for a qualifying individual who died during 2023 or 2024, "
            "and want to claim the Credit for Senior Head of Household."
        ),
    )
    if not claim_credit:
        return no_value(evidence=[ev_form, ev_age, ev_hoh, ev_agi])

    credit = min(max(round_dollars(line_19 * 0.02), dollars(0)), dollars(1860))
    return value(credit, evidence=[ev_form, ev_age, ev_bday, ev_hoh, ev_agi, ev_ws])

@field_rule(target="ca.source_documents.2025_540nr.page_2.field_34", type="text", mode="copied")
def credit_percentage_line_54_integer_part(context):
    ev_form = embedded("Credit percentage. Enter the amount from line 38 here.")
    ev_ws_intro = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "If you claimed credits on line 51, line 52, or line 53, complete the following\nworksheet to compute your credit percentage and the allowable prorated credit to\nenter on line 55 using whole dollars only. If you completed Schedule P (540NR),\nsee the instructions for Schedule P (540NR) ﬁlers within line 50 instructions.",
    )
    ev_part1 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "1. Enter the percentage amount from line 38 here and on Form 540NR, line 54. If\nmore than 1, enter 1.0000.",
    )
    ev_sched_p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR) and you claim\nany of the credits on line 51 through line 53, do not enter an amount on line 51\nthrough line 53.",
    )
    sched_p_amt = semantic_value(
        context, "ca.schedulep540nr.alternative_minimum_tax", type="money"
    )
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_ws_intro, ev_sched_p])
    line_51 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_31", type="money", blank="zero"
    )
    line_52 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_32", type="money", blank="zero"
    )
    line_53 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_33", type="money", blank="zero"
    )
    if line_51 <= dollars(0) and line_52 <= dollars(0) and line_53 <= dollars(0):
        return no_value(evidence=[ev_form, ev_ws_intro])
    val = field(context, "ca.source_documents.2025_540nr.page_2.field_22", type="text")
    if val is None:
        return no_value(evidence=[ev_form, ev_ws_intro, ev_part1])
    return value(val, evidence=[ev_form, ev_ws_intro, ev_part1])


@field_rule(target="ca.source_documents.2025_540nr.page_2.field_35", type="text", mode="copied")
def credit_percentage_line_54_decimal_part(context):
    ev_form = embedded("Credit percentage. Enter the amount from line 38 here.")
    ev_cap = embedded("If more than 1, enter 1.0000. See instructions")
    ev_ws_intro = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "If you claimed credits on line 51, line 52, or line 53, complete the following\nworksheet to compute your credit percentage and the allowable prorated credit to\nenter on line 55 using whole dollars only. If you completed Schedule P (540NR),\nsee the instructions for Schedule P (540NR) ﬁlers within line 50 instructions.",
    )
    ev_part1 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "1. Enter the percentage amount from line 38 here and on Form 540NR, line 54. If\nmore than 1, enter 1.0000.",
    )
    ev_sched_p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR) and you claim\nany of the credits on line 51 through line 53, do not enter an amount on line 51\nthrough line 53.",
    )
    sched_p_amt = semantic_value(
        context, "ca.schedulep540nr.alternative_minimum_tax", type="money"
    )
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_cap, ev_ws_intro, ev_sched_p])
    line_51 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_31", type="money", blank="zero"
    )
    line_52 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_32", type="money", blank="zero"
    )
    line_53 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_33", type="money", blank="zero"
    )
    if line_51 <= dollars(0) and line_52 <= dollars(0) and line_53 <= dollars(0):
        return no_value(evidence=[ev_form, ev_cap, ev_ws_intro])
    val = field(context, "ca.source_documents.2025_540nr.page_2.field_23", type="text")
    if val is None:
        return no_value(evidence=[ev_form, ev_cap, ev_ws_intro, ev_part1])
    return value(val, evidence=[ev_form, ev_cap, ev_ws_intro, ev_part1])


@field_rule(
    target="ca.source_documents.2025_540nr.page_2.field_36",
    type="money",
    mode="calculated",
    provides="ca.form540nr.special_credit_amount",
)
def special_credit_amount_line_55(context):
    ev_form = embedded("Credit amount. See instructions")
    ev_line38 = embedded("CA Exemption Credit Percentage. Divide line 35 by line 19.")
    ev_line38_cap = embedded("If more than 1, enter 1.0000.")
    ev_ws_intro = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "If you claimed credits on line 51, line 52, or line 53, complete the following\nworksheet to compute your credit percentage and the allowable prorated credit to\nenter on line 55 using whole dollars only. If you completed Schedule P (540NR),\nsee the instructions for Schedule P (540NR) ﬁlers within line 50 instructions.",
    )
    ev_sched_p_55 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0036",
        "Schedule P (540NR) – If you need to complete Schedule P (540NR) and you claim\nany of the credits on line 51 through line 53, do not enter an amount on line 51\nthrough line 53. Instead, enter the total amount of these credits from Schedule P\n(540NR), Part III, Section B1, line 12 through line 14, on Form 540NR, line 55. Do not\nfollow the instructions for line 55. Write “Schedule P (540NR)” to the left of the\namount entered on line 55.",
    )
    ev_part1 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "1. Enter the percentage amount from line 38 here and on Form 540NR, line 54. If\nmore than 1, enter 1.0000.",
    )
    ev_part2_jchh = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "1. Enter the amount from Form 540NR, line 51.\n2. Credit Percentage from Part I, line 1.\n3. Multiply line 1 by line 2.\n4. Enter the lesser of the amount from line 3 or $610.",
    )
    ev_part2_dp = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "5. Enter the amount from Form 540NR, line 52.\n6. Credit Percentage from Part I, line 1.\n7. Multiply line 5 by line 6.\n8. Enter the lesser of the amount on line 7 or $610.",
    )
    ev_part2_shoh = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "9. Enter the amount from Form 540NR, line 53.\n10. Credit Percentage from Part I, line 1.\n11. Multiply line 9 by line 10.\n12. Enter the lesser of the amount on line 11 or $1,860.",
    )
    ev_part2_total = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0040",
        "13. Add line 4, line 8, and line 12. Enter the result here and on Form 540NR, line\n55.",
    )

    sched_p_amt = semantic_value(
        context, "ca.schedulep540nr.alternative_minimum_tax", type="money"
    )
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    sp_12 = semantic_value(
        context,
        "ca.schedulep540nr.joint_custody_head_of_household_credit_used",
        type="money",
    )
    sp_13 = semantic_value(
        context, "ca.schedulep540nr.dependent_parent_credit_used", type="money"
    )
    sp_14 = semantic_value(
        context, "ca.schedulep540nr.senior_head_of_household_credit_used", type="money"
    )
    if (
        sched_p_amt is not None
        or sched_p_part3 is not None
        or sp_12 is not None
        or sp_13 is not None
        or sp_14 is not None
    ):
        sp_total = (
            (sp_12 if sp_12 is not None else dollars(0))
            + (sp_13 if sp_13 is not None else dollars(0))
            + (sp_14 if sp_14 is not None else dollars(0))
        )
        if sp_total > dollars(0):
            return value(sp_total, evidence=[ev_form, ev_ws_intro, ev_sched_p_55])
        return no_value(evidence=[ev_form, ev_ws_intro, ev_sched_p_55])

    line_51 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_31", type="money", blank="zero"
    )
    line_52 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_32", type="money", blank="zero"
    )
    line_53 = field(
        context, "ca.source_documents.2025_540nr.page_2.field_33", type="money", blank="zero"
    )
    if line_51 <= dollars(0) and line_52 <= dollars(0) and line_53 <= dollars(0):
        return no_value(evidence=[ev_form, ev_ws_intro])

    line_54_int = field(
        context, "ca.source_documents.2025_540nr.page_2.field_34", type="text"
    )
    line_54_dec = field(
        context, "ca.source_documents.2025_540nr.page_2.field_35", type="text"
    )
    line_35 = field(context, "ca.source_documents.2025_540nr.page_2.field_18", type="money")
    line_19 = field(context, "ca.source_documents.2025_540nr.page_2.field_11", type="money")
    if (
        line_54_int is None
        or line_54_dec is None
        or line_35 is None
        or line_19 is None
        or line_19 <= dollars(0)
    ):
        return no_value(
            evidence=[ev_form, ev_ws_intro, ev_line38, ev_line38_cap, ev_part1]
        )

    ratio = line_35 / line_19
    if ratio > 1:
        ratio = 1
    if ratio < 0:
        ratio = 0
    credit_pct = round_rate(ratio, 4)

    ws_line_3 = round_dollars(line_51 * credit_pct)
    ws_line_4 = min(ws_line_3, dollars(610))
    ws_line_7 = round_dollars(line_52 * credit_pct)
    ws_line_8 = min(ws_line_7, dollars(610))
    ws_line_11 = round_dollars(line_53 * credit_pct)
    ws_line_12 = min(ws_line_11, dollars(1860))
    total = ws_line_4 + ws_line_8 + ws_line_12

    return value(
        total,
        evidence=[
            ev_form,
            ev_ws_intro,
            ev_line38,
            ev_line38_cap,
            ev_part1,
            ev_part2_jchh,
            ev_part2_dp,
            ev_part2_shoh,
            ev_part2_total,
        ],
    )


@field_rule(target="ca.source_documents.2025_540nr.page_3.field_1", type="text", mode="copied")
def page_3_taxpayer_name(context):
    name = field(context, "ca.source_documents.2025_540nr.page_2.field_1", type="text")
    cite = embedded("Your name:")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])


@field_rule(target="ca.source_documents.2025_540nr.page_3.field_2", type="text", mode="copied")
def page_3_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540nr.page_1.field_7", type="text")
    ev_form = embedded("Your SSN or ITIN:")
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0021",
        "Enter your Social Security Number(s) or Individual Taxpayer Identiﬁcation\nNumber(s) at the top of Form 540NR, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(ssn, evidence=[ev_form, ev_inst])

@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_3",
    type="text",
    mode="calculated",
    provides="ca.form540nr.special_credit.name.credit_1",
)
def special_credit_1_name_line_58(context):
    ev_form = embedded("58 Enter credit name")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    first_sp = None
    has_second_sp = False
    more_than_two_sp = False

    if sp_4 is not None and sp_4 > dollars(0):
        if first_sp is None:
            first_sp = "line_4"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_6 is not None and sp_6 > dollars(0):
        if first_sp is None:
            first_sp = "line_6"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_7 is not None and sp_7 > dollars(0):
        if first_sp is None:
            first_sp = "line_7"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_8 is not None and sp_8 > dollars(0):
        if first_sp is None:
            first_sp = "line_8"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_9 is not None and sp_9 > dollars(0):
        if first_sp is None:
            first_sp = "line_9"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_10 is not None and sp_10 > dollars(0):
        if first_sp is None:
            first_sp = "line_10"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_16 is not None and sp_16 > dollars(0):
        if first_sp is None:
            first_sp = "line_16"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_17 is not None and sp_17 > dollars(0):
        if first_sp is None:
            first_sp = "line_17"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_18 is not None and sp_18 > dollars(0):
        if first_sp is None:
            first_sp = "line_18"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_19 is not None and sp_19 > dollars(0):
        if first_sp is None:
            first_sp = "line_19"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_20 is not None and sp_20 > dollars(0):
        if first_sp is None:
            first_sp = "line_20"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_21 is not None and sp_21 > dollars(0):
        if first_sp is None:
            first_sp = "line_21"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True

    if more_than_two_sp:
        return no_value(evidence=[ev_form, ev_more_than_two])

    if first_sp is not None:
        if first_sp == "line_4":
            return value(text("Prison inmate labor"), evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_6":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_6",
                type="text",
                label="Schedule P (540NR), Part III, line 6 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 6.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_7":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_7",
                type="text",
                label="Schedule P (540NR), Part III, line 7 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 7.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_8":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_8",
                type="text",
                label="Schedule P (540NR), Part III, line 8 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 8.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_9":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_9",
                type="text",
                label="Schedule P (540NR), Part III, line 9 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 9.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_10":
            return value(text("Prior year alternative minimum tax"), evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_16":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_16",
                type="text",
                label="Schedule P (540NR), Part III, line 16 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 16.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_17":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_17",
                type="text",
                label="Schedule P (540NR), Part III, line 17 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 17.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_18":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_18",
                type="text",
                label="Schedule P (540NR), Part III, line 18 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 18.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_19":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_19",
                type="text",
                label="Schedule P (540NR), Part III, line 19 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 19.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_20":
            return value(text("Other state tax"), evidence=[ev_form, ev_one_or_two])
        return value(text("Pass-through entity elective tax"), evidence=[ev_form, ev_one_or_two])

    sched_p_amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money")
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    ostc = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    if ostc is not None and ostc > dollars(0):
        return value(text("Other state tax"), evidence=[ev_form, ev_one_or_two])

    pte = semantic_value(context, "credit_claimed_current_year", type="money")
    if pte is not None and pte > dollars(0):
        return value(text("Pass-through entity elective tax"), evidence=[ev_form, ev_one_or_two])

    adoption_credit = dollars(0)
    has_adoption = fact(
        context,
        "has_qualifying_ca_child_adoption_2025",
        type="boolean",
        label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
    )
    if has_adoption:
        c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
        if c1 is not None and c1 > dollars(0):
            adoption_credit = adoption_credit + min(round_dollars(c1 * 0.50), dollars(2500))
        has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
        if has_c2:
            c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
            if c2 is not None and c2 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(c2 * 0.50), dollars(2500))
        has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
        if has_more:
            c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
            if c_more is not None and c_more > dollars(0):
                adoption_credit = adoption_credit + c_more
    if adoption_credit > dollars(0):
        return value(text("Child Adoption Costs"), evidence=[ev_form, ev_one_or_two])

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_a", type="text", label="Repealed credit name a"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_b", type="text", label="Repealed credit name b"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_c", type="text", label="Repealed credit name c"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_d", type="text", label="Repealed credit name d"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_e", type="text", label="Repealed credit name e"), evidence=[ev_form, ev_one_or_two])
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
            return value(fact(context, "special_credit.name.credit_1_from_external_form", type="text", label="Special credit.name.credit 1 from external form"), evidence=[ev_form, ev_one_or_two])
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
            return value(fact(context, "special_credit.name.credit_2_from_external_form", type="text", label="Special credit.name.credit 2 from external form"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    return no_value(evidence=[ev_form, ev_one_or_two])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_4",
    type="text",
    mode="calculated",
    provides="ca.form540nr.special_credit.code.credit_1",
)
def special_credit_1_code_line_58(context):
    ev_form = embedded("Line 58. Enter credit code.")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    first_sp = None
    has_second_sp = False
    more_than_two_sp = False

    if sp_4 is not None and sp_4 > dollars(0):
        if first_sp is None:
            first_sp = "line_4"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_6 is not None and sp_6 > dollars(0):
        if first_sp is None:
            first_sp = "line_6"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_7 is not None and sp_7 > dollars(0):
        if first_sp is None:
            first_sp = "line_7"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_8 is not None and sp_8 > dollars(0):
        if first_sp is None:
            first_sp = "line_8"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_9 is not None and sp_9 > dollars(0):
        if first_sp is None:
            first_sp = "line_9"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_10 is not None and sp_10 > dollars(0):
        if first_sp is None:
            first_sp = "line_10"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_16 is not None and sp_16 > dollars(0):
        if first_sp is None:
            first_sp = "line_16"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_17 is not None and sp_17 > dollars(0):
        if first_sp is None:
            first_sp = "line_17"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_18 is not None and sp_18 > dollars(0):
        if first_sp is None:
            first_sp = "line_18"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_19 is not None and sp_19 > dollars(0):
        if first_sp is None:
            first_sp = "line_19"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_20 is not None and sp_20 > dollars(0):
        if first_sp is None:
            first_sp = "line_20"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_21 is not None and sp_21 > dollars(0):
        if first_sp is None:
            first_sp = "line_21"
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True

    if more_than_two_sp:
        return no_value(evidence=[ev_form, ev_more_than_two])

    if first_sp is not None:
        if first_sp == "line_4":
            return value(text("162"), evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_6":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_6",
                type="text",
                label="Schedule P (540NR), Part III, line 6 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 6.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_7":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_7",
                type="text",
                label="Schedule P (540NR), Part III, line 7 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 7.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_8":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_8",
                type="text",
                label="Schedule P (540NR), Part III, line 8 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 8.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_9":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_9",
                type="text",
                label="Schedule P (540NR), Part III, line 9 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 9.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_10":
            return value(text("188"), evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_16":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_16",
                type="text",
                label="Schedule P (540NR), Part III, line 16 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 16.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_17":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_17",
                type="text",
                label="Schedule P (540NR), Part III, line 17 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 17.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_18":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_18",
                type="text",
                label="Schedule P (540NR), Part III, line 18 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 18.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_19":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_19",
                type="text",
                label="Schedule P (540NR), Part III, line 19 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 19.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if first_sp == "line_20":
            return value(text("187"), evidence=[ev_form, ev_one_or_two])
        return value(text("242"), evidence=[ev_form, ev_one_or_two])

    sched_p_amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money")
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    ostc = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    if ostc is not None and ostc > dollars(0):
        return value(text("187"), evidence=[ev_form, ev_one_or_two])

    pte = semantic_value(context, "credit_claimed_current_year", type="money")
    if pte is not None and pte > dollars(0):
        return value(text("242"), evidence=[ev_form, ev_one_or_two])

    adoption_credit = dollars(0)
    has_adoption = fact(
        context,
        "has_qualifying_ca_child_adoption_2025",
        type="boolean",
        label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
    )
    if has_adoption:
        c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
        if c1 is not None and c1 > dollars(0):
            adoption_credit = adoption_credit + min(round_dollars(c1 * 0.50), dollars(2500))
        has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
        if has_c2:
            c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
            if c2 is not None and c2 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(c2 * 0.50), dollars(2500))
        has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
        if has_more:
            c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
            if c_more is not None and c_more > dollars(0):
                adoption_credit = adoption_credit + c_more
    if adoption_credit > dollars(0):
        return value(text("197"), evidence=[ev_form, ev_one_or_two])

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"), evidence=[ev_form, ev_one_or_two])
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
            return value(code_1, evidence=[ev_form, ev_one_or_two])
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
            return value(code_2, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    return no_value(evidence=[ev_form, ev_one_or_two])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_5",
    type="money",
    mode="calculated",
    provides="ca.form540nr.special_credit.amount.credit_1",
)
def special_credit_1_amount_line_58(context):
    ev_form = embedded("Line 58. Enter credit amount.")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    first_sp_amount = None
    has_second_sp = False
    more_than_two_sp = False

    if sp_4 is not None and sp_4 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_4
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_6 is not None and sp_6 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_6
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_7 is not None and sp_7 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_7
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_8 is not None and sp_8 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_8
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_9 is not None and sp_9 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_9
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_10 is not None and sp_10 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_10
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_16 is not None and sp_16 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_16
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_17 is not None and sp_17 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_17
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_18 is not None and sp_18 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_18
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_19 is not None and sp_19 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_19
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_20 is not None and sp_20 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_20
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True
    if sp_21 is not None and sp_21 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_21
        elif not has_second_sp:
            has_second_sp = True
        else:
            more_than_two_sp = True

    if more_than_two_sp:
        return no_value(evidence=[ev_form, ev_more_than_two])

    if first_sp_amount is not None:
        return value(first_sp_amount, evidence=[ev_form, ev_one_or_two])

    sched_p_amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money")
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    ostc = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    if ostc is not None and ostc > dollars(0):
        return value(ostc, evidence=[ev_form, ev_one_or_two])

    pte = semantic_value(context, "credit_claimed_current_year", type="money")
    if pte is not None and pte > dollars(0):
        return value(pte, evidence=[ev_form, ev_one_or_two])

    adoption_credit = dollars(0)
    has_adoption = fact(
        context,
        "has_qualifying_ca_child_adoption_2025",
        type="boolean",
        label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
    )
    if has_adoption:
        c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
        if c1 is not None and c1 > dollars(0):
            adoption_credit = adoption_credit + min(round_dollars(c1 * 0.50), dollars(2500))
        has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
        if has_c2:
            c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
            if c2 is not None and c2 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(c2 * 0.50), dollars(2500))
        has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
        if has_more:
            c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
            if c_more is not None and c_more > dollars(0):
                adoption_credit = adoption_credit + c_more
    if adoption_credit > dollars(0):
        return value(adoption_credit, evidence=[ev_form, ev_one_or_two])

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(used_a, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(used_b, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(used_c, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(used_d, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(used_e, evidence=[ev_form, ev_one_or_two])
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
            return value(amount_1, evidence=[ev_form, ev_one_or_two])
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
            return value(amount_2, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    return no_value(evidence=[ev_form, ev_one_or_two])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_6",
    type="text",
    mode="calculated",
    provides="ca.form540nr.special_credit.name.credit_2",
)
def special_credit_2_name_line_59(context):
    ev_form = embedded("59 Enter credit name")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    first_sp = None
    second_sp = None
    more_than_two_sp = False

    if sp_4 is not None and sp_4 > dollars(0):
        first_sp = "line_4"
    if sp_6 is not None and sp_6 > dollars(0):
        if first_sp is None:
            first_sp = "line_6"
        elif second_sp is None:
            second_sp = "line_6"
        else:
            more_than_two_sp = True
    if sp_7 is not None and sp_7 > dollars(0):
        if first_sp is None:
            first_sp = "line_7"
        elif second_sp is None:
            second_sp = "line_7"
        else:
            more_than_two_sp = True
    if sp_8 is not None and sp_8 > dollars(0):
        if first_sp is None:
            first_sp = "line_8"
        elif second_sp is None:
            second_sp = "line_8"
        else:
            more_than_two_sp = True
    if sp_9 is not None and sp_9 > dollars(0):
        if first_sp is None:
            first_sp = "line_9"
        elif second_sp is None:
            second_sp = "line_9"
        else:
            more_than_two_sp = True
    if sp_10 is not None and sp_10 > dollars(0):
        if first_sp is None:
            first_sp = "line_10"
        elif second_sp is None:
            second_sp = "line_10"
        else:
            more_than_two_sp = True
    if sp_16 is not None and sp_16 > dollars(0):
        if first_sp is None:
            first_sp = "line_16"
        elif second_sp is None:
            second_sp = "line_16"
        else:
            more_than_two_sp = True
    if sp_17 is not None and sp_17 > dollars(0):
        if first_sp is None:
            first_sp = "line_17"
        elif second_sp is None:
            second_sp = "line_17"
        else:
            more_than_two_sp = True
    if sp_18 is not None and sp_18 > dollars(0):
        if first_sp is None:
            first_sp = "line_18"
        elif second_sp is None:
            second_sp = "line_18"
        else:
            more_than_two_sp = True
    if sp_19 is not None and sp_19 > dollars(0):
        if first_sp is None:
            first_sp = "line_19"
        elif second_sp is None:
            second_sp = "line_19"
        else:
            more_than_two_sp = True
    if sp_20 is not None and sp_20 > dollars(0):
        if first_sp is None:
            first_sp = "line_20"
        elif second_sp is None:
            second_sp = "line_20"
        else:
            more_than_two_sp = True
    if sp_21 is not None and sp_21 > dollars(0):
        if first_sp is None:
            first_sp = "line_21"
        elif second_sp is None:
            second_sp = "line_21"
        else:
            more_than_two_sp = True

    if more_than_two_sp:
        return no_value(evidence=[ev_form, ev_more_than_two])

    if second_sp is not None:
        if second_sp == "line_6":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_6",
                type="text",
                label="Schedule P (540NR), Part III, line 6 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 6.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_7":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_7",
                type="text",
                label="Schedule P (540NR), Part III, line 7 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 7.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_8":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_8",
                type="text",
                label="Schedule P (540NR), Part III, line 8 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 8.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_9":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_name_line_9",
                type="text",
                label="Schedule P (540NR), Part III, line 9 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section A2, line 9.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_10":
            return value(text("Prior year alternative minimum tax"), evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_16":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_16",
                type="text",
                label="Schedule P (540NR), Part III, line 16 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 16.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_17":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_17",
                type="text",
                label="Schedule P (540NR), Part III, line 17 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 17.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_18":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_18",
                type="text",
                label="Schedule P (540NR), Part III, line 18 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 18.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_19":
            sp_name = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_name_line_19",
                type="text",
                label="Schedule P (540NR), Part III, line 19 credit name",
                description="Credit name from Schedule P (540NR), Part III, Section B2, line 19.",
            )
            if sp_name is None or sp_name == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_name, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_20":
            return value(text("Other state tax"), evidence=[ev_form, ev_one_or_two])
        return value(text("Pass-through entity elective tax"), evidence=[ev_form, ev_one_or_two])

    if first_sp is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    sched_p_amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money")
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    ostc = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    pte = semantic_value(context, "credit_claimed_current_year", type="money")
    has_ostc = ostc is not None and ostc > dollars(0)
    has_pte = pte is not None and pte > dollars(0)

    if has_ostc and has_pte:
        return value(text("Pass-through entity elective tax"), evidence=[ev_form, ev_one_or_two])

    adoption_credit = dollars(0)
    has_adoption = fact(
        context,
        "has_qualifying_ca_child_adoption_2025",
        type="boolean",
        label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
    )
    if has_adoption:
        c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
        if c1 is not None and c1 > dollars(0):
            adoption_credit = adoption_credit + min(round_dollars(c1 * 0.50), dollars(2500))
        has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
        if has_c2:
            c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
            if c2 is not None and c2 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(c2 * 0.50), dollars(2500))
        has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
        if has_more:
            c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
            if c_more is not None and c_more > dollars(0):
                adoption_credit = adoption_credit + c_more
    has_adopt = adoption_credit > dollars(0)
    if (has_ostc or has_pte) and has_adopt:
        return value(text("Child Adoption Costs"), evidence=[ev_form, ev_one_or_two])

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1 if has_ostc or has_pte or has_adopt else 2
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_a", type="text", label="Repealed credit name a"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_b", type="text", label="Repealed credit name b"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_c", type="text", label="Repealed credit name c"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_d", type="text", label="Repealed credit name d"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_name_e", type="text", label="Repealed credit name e"), evidence=[ev_form, ev_one_or_two])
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
            return value(fact(context, "special_credit.name.credit_1_from_external_form", type="text", label="Special credit.name.credit 1 from external form"), evidence=[ev_form, ev_one_or_two])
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
            return value(fact(context, "special_credit.name.credit_2_from_external_form", type="text", label="Special credit.name.credit 2 from external form"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    return no_value(evidence=[ev_form, ev_one_or_two])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_7",
    type="text",
    mode="calculated",
    provides="ca.form540nr.special_credit.code.credit_2",
)
def special_credit_2_code_line_59(context):
    ev_form = embedded("Line 59. Enter credit code.")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    first_sp = None
    second_sp = None
    more_than_two_sp = False

    if sp_4 is not None and sp_4 > dollars(0):
        first_sp = "line_4"
    if sp_6 is not None and sp_6 > dollars(0):
        if first_sp is None:
            first_sp = "line_6"
        elif second_sp is None:
            second_sp = "line_6"
        else:
            more_than_two_sp = True
    if sp_7 is not None and sp_7 > dollars(0):
        if first_sp is None:
            first_sp = "line_7"
        elif second_sp is None:
            second_sp = "line_7"
        else:
            more_than_two_sp = True
    if sp_8 is not None and sp_8 > dollars(0):
        if first_sp is None:
            first_sp = "line_8"
        elif second_sp is None:
            second_sp = "line_8"
        else:
            more_than_two_sp = True
    if sp_9 is not None and sp_9 > dollars(0):
        if first_sp is None:
            first_sp = "line_9"
        elif second_sp is None:
            second_sp = "line_9"
        else:
            more_than_two_sp = True
    if sp_10 is not None and sp_10 > dollars(0):
        if first_sp is None:
            first_sp = "line_10"
        elif second_sp is None:
            second_sp = "line_10"
        else:
            more_than_two_sp = True
    if sp_16 is not None and sp_16 > dollars(0):
        if first_sp is None:
            first_sp = "line_16"
        elif second_sp is None:
            second_sp = "line_16"
        else:
            more_than_two_sp = True
    if sp_17 is not None and sp_17 > dollars(0):
        if first_sp is None:
            first_sp = "line_17"
        elif second_sp is None:
            second_sp = "line_17"
        else:
            more_than_two_sp = True
    if sp_18 is not None and sp_18 > dollars(0):
        if first_sp is None:
            first_sp = "line_18"
        elif second_sp is None:
            second_sp = "line_18"
        else:
            more_than_two_sp = True
    if sp_19 is not None and sp_19 > dollars(0):
        if first_sp is None:
            first_sp = "line_19"
        elif second_sp is None:
            second_sp = "line_19"
        else:
            more_than_two_sp = True
    if sp_20 is not None and sp_20 > dollars(0):
        if first_sp is None:
            first_sp = "line_20"
        elif second_sp is None:
            second_sp = "line_20"
        else:
            more_than_two_sp = True
    if sp_21 is not None and sp_21 > dollars(0):
        if first_sp is None:
            first_sp = "line_21"
        elif second_sp is None:
            second_sp = "line_21"
        else:
            more_than_two_sp = True

    if more_than_two_sp:
        return no_value(evidence=[ev_form, ev_more_than_two])

    if second_sp is not None:
        if second_sp == "line_6":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_6",
                type="text",
                label="Schedule P (540NR), Part III, line 6 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 6.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_7":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_7",
                type="text",
                label="Schedule P (540NR), Part III, line 7 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 7.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_8":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_8",
                type="text",
                label="Schedule P (540NR), Part III, line 8 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 8.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_9":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_a2_credit_code_line_9",
                type="text",
                label="Schedule P (540NR), Part III, line 9 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section A2, line 9.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_10":
            return value(text("188"), evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_16":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_16",
                type="text",
                label="Schedule P (540NR), Part III, line 16 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 16.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_17":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_17",
                type="text",
                label="Schedule P (540NR), Part III, line 17 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 17.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_18":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_18",
                type="text",
                label="Schedule P (540NR), Part III, line 18 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 18.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_19":
            sp_code = fact(
                context,
                "ca.schedulep540nr.section_b2_credit_code_line_19",
                type="text",
                label="Schedule P (540NR), Part III, line 19 credit code",
                description="Credit code from Schedule P (540NR), Part III, Section B2, line 19.",
            )
            if sp_code is None or sp_code == "":
                return no_value(evidence=[ev_form, ev_one_or_two])
            return value(sp_code, evidence=[ev_form, ev_one_or_two])
        if second_sp == "line_20":
            return value(text("187"), evidence=[ev_form, ev_one_or_two])
        return value(text("242"), evidence=[ev_form, ev_one_or_two])

    if first_sp is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    sched_p_amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money")
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    ostc = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    pte = semantic_value(context, "credit_claimed_current_year", type="money")
    has_ostc = ostc is not None and ostc > dollars(0)
    has_pte = pte is not None and pte > dollars(0)

    if has_ostc and has_pte:
        return value(text("242"), evidence=[ev_form, ev_one_or_two])

    adoption_credit = dollars(0)
    has_adoption = fact(
        context,
        "has_qualifying_ca_child_adoption_2025",
        type="boolean",
        label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
    )
    if has_adoption:
        c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
        if c1 is not None and c1 > dollars(0):
            adoption_credit = adoption_credit + min(round_dollars(c1 * 0.50), dollars(2500))
        has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
        if has_c2:
            c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
            if c2 is not None and c2 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(c2 * 0.50), dollars(2500))
        has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
        if has_more:
            c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
            if c_more is not None and c_more > dollars(0):
                adoption_credit = adoption_credit + c_more
    has_adopt = adoption_credit > dollars(0)
    if (has_ostc or has_pte) and has_adopt:
        return value(text("197"), evidence=[ev_form, ev_one_or_two])

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1 if has_ostc or has_pte or has_adopt else 2
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d"), evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e"), evidence=[ev_form, ev_one_or_two])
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
            return value(code_1, evidence=[ev_form, ev_one_or_two])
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
            return value(code_2, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    return no_value(evidence=[ev_form, ev_one_or_two])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_8",
    type="money",
    mode="calculated",
    provides="ca.form540nr.special_credit.amount.credit_2",
)
def special_credit_2_amount_line_59(context):
    ev_form = embedded("Line 59. Enter credit amount.")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    first_sp_amount = None
    second_sp_amount = None
    more_than_two_sp = False

    if sp_4 is not None and sp_4 > dollars(0):
        first_sp_amount = sp_4
    if sp_6 is not None and sp_6 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_6
        elif second_sp_amount is None:
            second_sp_amount = sp_6
        else:
            more_than_two_sp = True
    if sp_7 is not None and sp_7 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_7
        elif second_sp_amount is None:
            second_sp_amount = sp_7
        else:
            more_than_two_sp = True
    if sp_8 is not None and sp_8 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_8
        elif second_sp_amount is None:
            second_sp_amount = sp_8
        else:
            more_than_two_sp = True
    if sp_9 is not None and sp_9 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_9
        elif second_sp_amount is None:
            second_sp_amount = sp_9
        else:
            more_than_two_sp = True
    if sp_10 is not None and sp_10 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_10
        elif second_sp_amount is None:
            second_sp_amount = sp_10
        else:
            more_than_two_sp = True
    if sp_16 is not None and sp_16 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_16
        elif second_sp_amount is None:
            second_sp_amount = sp_16
        else:
            more_than_two_sp = True
    if sp_17 is not None and sp_17 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_17
        elif second_sp_amount is None:
            second_sp_amount = sp_17
        else:
            more_than_two_sp = True
    if sp_18 is not None and sp_18 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_18
        elif second_sp_amount is None:
            second_sp_amount = sp_18
        else:
            more_than_two_sp = True
    if sp_19 is not None and sp_19 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_19
        elif second_sp_amount is None:
            second_sp_amount = sp_19
        else:
            more_than_two_sp = True
    if sp_20 is not None and sp_20 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_20
        elif second_sp_amount is None:
            second_sp_amount = sp_20
        else:
            more_than_two_sp = True
    if sp_21 is not None and sp_21 > dollars(0):
        if first_sp_amount is None:
            first_sp_amount = sp_21
        elif second_sp_amount is None:
            second_sp_amount = sp_21
        else:
            more_than_two_sp = True

    if more_than_two_sp:
        return no_value(evidence=[ev_form, ev_more_than_two])

    if second_sp_amount is not None:
        return value(second_sp_amount, evidence=[ev_form, ev_one_or_two])

    if first_sp_amount is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    sched_p_amt = semantic_value(context, "ca.schedulep540nr.alternative_minimum_tax", type="money")
    sched_p_part3 = semantic_value(
        context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
    )
    if sched_p_amt is not None or sched_p_part3 is not None:
        return no_value(evidence=[ev_form, ev_one_or_two])

    ostc = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    pte = semantic_value(context, "credit_claimed_current_year", type="money")
    has_ostc = ostc is not None and ostc > dollars(0)
    has_pte = pte is not None and pte > dollars(0)

    if has_ostc and has_pte:
        return value(pte, evidence=[ev_form, ev_one_or_two])

    adoption_credit = dollars(0)
    has_adoption = fact(
        context,
        "has_qualifying_ca_child_adoption_2025",
        type="boolean",
        label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
    )
    if has_adoption:
        c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
        if c1 is not None and c1 > dollars(0):
            adoption_credit = adoption_credit + min(round_dollars(c1 * 0.50), dollars(2500))
        has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
        if has_c2:
            c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
            if c2 is not None and c2 > dollars(0):
                adoption_credit = adoption_credit + min(round_dollars(c2 * 0.50), dollars(2500))
        has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
        if has_more:
            c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
            if c_more is not None and c_more > dollars(0):
                adoption_credit = adoption_credit + c_more
    has_adopt = adoption_credit > dollars(0)
    if (has_ostc or has_pte) and has_adopt:
        return value(adoption_credit, evidence=[ev_form, ev_one_or_two])

    # Fill remaining detail slots from FTB 3540 before manual external entries.
    needed = 1 if has_ostc or has_pte or has_adopt else 2
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    if used_a > dollars(0):
        if needed == 1:
            return value(used_a, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    if used_b > dollars(0):
        if needed == 1:
            return value(used_b, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    if used_c > dollars(0):
        if needed == 1:
            return value(used_c, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    if used_d > dollars(0):
        if needed == 1:
            return value(used_d, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    if used_e > dollars(0):
        if needed == 1:
            return value(used_e, evidence=[ev_form, ev_one_or_two])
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
            return value(amount_1, evidence=[ev_form, ev_one_or_two])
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
            return value(amount_2, evidence=[ev_form, ev_one_or_two])
        needed = needed - 1
    return no_value(evidence=[ev_form, ev_one_or_two])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_9",
    type="money",
    mode="calculated",
    provides="ca.form540nr.credits_from_schedule_p",
)
def credits_from_schedule_p_line_60(context):
    ev_form = embedded("To claim more than two credits, see instructions. Attach Schedule P (540NR)")
    ev_one_or_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim only one or two credits, enter the credit\nname, code, and amount of the credit on line 58 and line 59.",
    )
    ev_more_than_two = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "To claim more than two credits, use Schedule P (540NR), Part III.",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0041",
        "Important: Attach Schedule P (540NR) and any required supporting schedules or\nstatements to your Form 540NR.",
    )

    sp_4 = semantic_value(context, "ca.schedulep540nr.prison_inmate_labor_credit_used", type="money")
    sp_6 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_6", type="money")
    sp_7 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_7", type="money")
    sp_8 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_8", type="money")
    sp_9 = semantic_value(context, "ca.schedulep540nr.section_a2_credit_used_line_9", type="money")
    sp_10 = semantic_value(
        context, "ca.schedulep540nr.credit_for_prior_year_alternative_minimum_tax_used", type="money"
    )
    sp_16 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_16", type="money")
    sp_17 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_17", type="money")
    sp_18 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_18", type="money")
    sp_19 = semantic_value(context, "ca.schedulep540nr.section_b2_credit_used_line_19", type="money")
    sp_20 = semantic_value(context, "ca.schedulep540nr.other_state_tax_credit_used", type="money")
    sp_21 = semantic_value(
        context, "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used", type="money"
    )

    has_first = False
    has_second = False
    more_than_two = False
    total = dollars(0)

    if sp_4 is not None and sp_4 > dollars(0):
        total = total + sp_4
        has_first = True
    if sp_6 is not None and sp_6 > dollars(0):
        total = total + sp_6
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_7 is not None and sp_7 > dollars(0):
        total = total + sp_7
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_8 is not None and sp_8 > dollars(0):
        total = total + sp_8
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_9 is not None and sp_9 > dollars(0):
        total = total + sp_9
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_10 is not None and sp_10 > dollars(0):
        total = total + sp_10
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_16 is not None and sp_16 > dollars(0):
        total = total + sp_16
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_17 is not None and sp_17 > dollars(0):
        total = total + sp_17
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_18 is not None and sp_18 > dollars(0):
        total = total + sp_18
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_19 is not None and sp_19 > dollars(0):
        total = total + sp_19
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_20 is not None and sp_20 > dollars(0):
        total = total + sp_20
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True
    if sp_21 is not None and sp_21 > dollars(0):
        total = total + sp_21
        if not has_first:
            has_first = True
        elif not has_second:
            has_second = True
        else:
            more_than_two = True

    if more_than_two:
        return value(total, evidence=[ev_form, ev_more_than_two, ev_attach])
    return no_value(evidence=[ev_form, ev_one_or_two, ev_more_than_two])

@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_10",
    type="money",
    mode="calculated",
    provides="ca.form540nr.nonrefundable_renters_credit",
)
def nonrefundable_renters_credit_line_61(context):
    ev_form = embedded("Nonrefundable Renter’s Credit. See instructions")
    ev_line_61 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0043",
        "If you paid rent for at least six months in 2025 on your principal residence located\nin California you may qualify to claim the nonrefundable renter’s credit which may\nreduce your tax. Complete the Nonrefundable Renter’s Credit Qualiﬁcation Record.",
    )
    ev_q1 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0061",
        "1. Were you a resident of California for at least six full months of the taxable\nyear in 2025?",
    )
    ev_mil = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0061",
        "Military personnel: If you are not a legal resident of California, you do not\nqualify for this credit. Your spouse/RDP may claim up to a maximum of $60 if\nhe or she was a resident during 2025, and is otherwise qualiﬁed.",
    )
    ev_q2 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0061",
        "2. Is your adjusted gross income from all sources on your Form 540NR, line 17:\n\n$53,994 or less if single or married/RDP ﬁling separately; or",
    )
    ev_enter = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0061",
        "If this credit is the only special credit you are claiming, enter the amount on\nyour Form 540NR, line 61.",
    )
    ev_other_credits = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0061",
        "If you are a Form 540NR ﬁler and are claiming additional special credits in\naddition to this credit, see the Special Credits and Nonrefundable Credits\nsection in Form 540NR instructions.",
    )
    ev_tmt = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0032",
        "In addition, the total amount you may claim for all credits is limited by tentative\nminimum tax (TMT); go to Box A to see if your credits are limited.",
    )

    sched_p_credit = semantic_value(
        context,
        "ca.schedulep540nr.nonrefundable_renters_credit_used",
        type="money",
    )
    if sched_p_credit is not None:
        if sched_p_credit > dollars(0):
            return value(sched_p_credit, evidence=[ev_form, ev_other_credits, ev_tmt])
        return no_value(evidence=[ev_form, ev_other_credits, ev_tmt])

    fs_1 = field(context, "ca.source_documents.2025_540nr.page_1.field_29", type="choice")
    fs_2 = field(context, "ca.source_documents.2025_540nr.page_1.field_30", type="choice")
    fs_3 = field(context, "ca.source_documents.2025_540nr.page_1.field_31", type="choice")
    fs_4 = field(context, "ca.source_documents.2025_540nr.page_1.field_33", type="choice")
    fs_5 = field(context, "ca.source_documents.2025_540nr.page_1.field_34", type="choice")

    status_key = None
    if fs_1 == "single":
        status_key = "single"
    elif fs_2 == "married_filing_jointly":
        status_key = "married_filing_jointly"
    elif fs_3 == "married_filing_separately":
        status_key = "married_filing_separately"
    elif fs_4 == "head_of_household":
        status_key = "head_of_household"
    elif fs_5 == "qualifying_surviving_spouse":
        status_key = "qualifying_surviving_spouse"

    if status_key is None:
        return no_value(evidence=[ev_form, ev_line_61, ev_q2])

    line_17 = field(context, "ca.source_documents.2025_540nr.page_2.field_9", type="money")
    if line_17 is None:
        return no_value(evidence=[ev_form, ev_q2])

    agi_limit_single_mfs = dollars(53994)
    if status_key == "single" or status_key == "married_filing_separately":
        agi_limit = agi_limit_single_mfs
    else:
        agi_limit = agi_limit_single_mfs + agi_limit_single_mfs

    if line_17 > agi_limit:
        return no_value(evidence=[ev_form, ev_q2])

    nonresident_military_mfj = False
    if status_key == "married_filing_jointly":
        nonresident_military_mfj_fact = fact(
            context,
            "ca.form540nr.renters_credit.nonresident_military_with_ca_resident_spouse",
            type="boolean",
            label="One spouse/RDP is nonresident military personnel and the other was a California resident in 2025",
            description=(
                "Is one spouse/RDP military personnel who is not a legal resident of California "
                "while the other spouse/RDP was a California resident during 2025?"
            ),
        )
        if nonresident_military_mfj_fact:
            nonresident_military_mfj = True

    if not nonresident_military_mfj:
        resident_six_months = fact(
            context,
            "ca.form540nr.renters_credit.resident_at_least_six_full_months",
            type="boolean",
            label="California resident for at least six full months in 2025",
            description=(
                "Were you a resident of California for at least six full months of the taxable year "
                "in 2025? (Military personnel who are not legal residents of California do not qualify.)"
            ),
        )
        if not resident_six_months:
            return no_value(evidence=[ev_form, ev_line_61, ev_q1, ev_mil])

    paid_rent = fact(
        context,
        "renters_credit.paid_rent_at_least_half_year",
        type="boolean",
        label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        description=(
            "Did you pay rent for at least half of 2025 on property (including a mobile home you owned "
            "on rented land) in California that was your principal residence?"
        ),
    )
    if not paid_rent:
        return no_value(evidence=[ev_form, ev_line_61, ev_q1])

    line_6 = field(context, "ca.source_documents.2025_540nr.page_1.field_37", type="boolean")
    if line_6:
        lived_in_claiming_home = fact(
            context,
            "renters_credit.lived_in_home_of_claiming_person_over_half_year",
            type="boolean",
            label="Did you live for more than half of 2025 in the home of the person who can claim you as a dependent?",
            description=(
                "For more than half of 2025, did you live in the home of the parent, foster parent, "
                "legal guardian, or other person who can claim you as a dependent?"
            ),
        )
        if lived_in_claiming_home:
            return no_value(evidence=[ev_form, ev_line_61])

    property_exempt = fact(
        context,
        "renters_credit.rented_property_exempt_from_property_tax",
        type="boolean",
        label="Was the property you rented exempt from property tax for more than half of 2025?",
        description=(
            "Was the property you rented exempt from property tax for more than half of 2025 "
            "(without possessory interest taxes paid by you or your landlord)?"
        ),
    )
    if property_exempt:
        return no_value(evidence=[ev_form, ev_line_61])

    taxpayer_exempt = fact(
        context,
        "renters_credit.taxpayer_claimed_homeowner_exemption",
        type="boolean",
        label="Did you claim the homeowner's property tax exemption anytime during 2025?",
        description="Did you claim the homeowner's property tax exemption anytime during 2025?",
    )
    taxpayer_exempt_flag = True if taxpayer_exempt else False
    if taxpayer_exempt_flag and status_key != "married_filing_jointly":
        return no_value(evidence=[ev_form, ev_line_61])

    spouse_exempt_flag = False
    if status_key == "married_filing_jointly" or status_key == "married_filing_separately":
        spouse_exempt = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            description="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
        )
        if spouse_exempt:
            spouse_exempt_flag = True
    elif status_key == "head_of_household":
        was_married_or_rdp = fact(
            context,
            "renters_credit.married_or_rdp_in_2025",
            type="boolean",
            label="Were you married or in a registered domestic partnership (RDP) in 2025?",
            description="Were you married or in a registered domestic partnership (RDP) in 2025?",
        )
        if was_married_or_rdp:
            spouse_exempt = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
                description="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            )
            if spouse_exempt:
                spouse_exempt_flag = True

    if taxpayer_exempt_flag and spouse_exempt_flag:
        return no_value(evidence=[ev_form, ev_line_61])

    one_spouse_exempt = (
        (taxpayer_exempt_flag and not spouse_exempt_flag)
        or (spouse_exempt_flag and not taxpayer_exempt_flag)
    )
    if one_spouse_exempt:
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Did you and your spouse/RDP maintain separate residences for the entire year in 2025?",
        )
        if not lived_apart:
            return no_value(evidence=[ev_form, ev_line_61])

    months = fact(
        context,
        "ca.form540nr.renters_credit_full_months_resident_and_rented",
        type="whole_number",
        label="Full months in 2025 you were a California resident and rented property in California",
        description=(
            "Number of full months in 2025 you (or the California resident spouse/RDP on a joint return "
            "with nonresident military personnel) were a resident of and rented property in California (6 to 12)."
        ),
    )
    if months is None:
        return no_value(evidence=[ev_form, ev_line_61, ev_q1])

    lookup_status = "single" if nonresident_military_mfj else status_key
    if status_key == "married_filing_separately" and not one_spouse_exempt:
        mfs_lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
            description="Did you and your spouse/RDP maintain separate residences for the entire year in 2025?",
        )
        if not mfs_lived_apart:
            mfs_alloc = choice(
                context,
                "renters_credit.mfs_credit_allocation",
                label="Married/RDP filing separately renter's credit allocation (same rental property)",
                options={
                    "half_60": "Half ($60 each)",
                    "full_120": "Full ($120 claimed by one spouse/RDP)",
                    "none_0": "None ($0 — claimed in full by spouse/RDP)",
                },
            )
            if mfs_alloc == "none_0":
                return no_value(evidence=[ev_form, ev_line_61, ev_q1, ev_q2, ev_enter])
            if mfs_alloc == "full_120":
                lookup_status = "married_filing_jointly"
    cell_note = lookup(
        context,
        "ca.form540nr.renters_credit",
        keys=[lookup_status, months],
        type="text",
        column="cell_note",
    )
    credit = lookup(
        context,
        "ca.form540nr.renters_credit",
        keys=[lookup_status, months],
        type="money",
        column="credit_amount",
    )
    if cell_note is not None and cell_note != "":
        return no_value(evidence=[ev_form, ev_line_61, ev_q1, ev_q2, ev_enter])
    if credit is None or credit <= dollars(0):
        return no_value(evidence=[ev_form, ev_line_61, ev_q1, ev_q2, ev_enter])

    if nonresident_military_mfj:
        military_spouse_credit = min(credit, dollars(60))
        return value(
            military_spouse_credit,
            evidence=[ev_form, ev_line_61, ev_q1, ev_mil, ev_q2, ev_enter],
        )

    if status_key == "married_filing_jointly" and one_spouse_exempt:
        half_credit = round_dollars(credit / 2)
        return value(
            half_credit,
            evidence=[ev_form, ev_line_61, ev_q1, ev_q2, ev_enter],
        )

    return value(credit, evidence=[ev_form, ev_line_61, ev_q1, ev_q2, ev_enter])

@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_11",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_credits",
)
def total_credits_line_62(context):
    ev_form = embedded("Add line 50 and line 55 through line 61. These are your total credits.")
    line_50 = field(context, "ca.source_documents.2025_540nr.page_2.field_30", type="money", blank="zero")
    line_55 = field(context, "ca.source_documents.2025_540nr.page_2.field_36", type="money", blank="zero")
    line_58 = field(context, "ca.source_documents.2025_540nr.page_3.field_5", type="money", blank="zero")
    line_59 = field(context, "ca.source_documents.2025_540nr.page_3.field_8", type="money", blank="zero")
    line_60 = field(context, "ca.source_documents.2025_540nr.page_3.field_9", type="money", blank="zero")
    line_61 = field(context, "ca.source_documents.2025_540nr.page_3.field_10", type="money", blank="zero")
    total = line_50 + line_55 + line_58 + line_59 + line_60 + line_61
    return value(total, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_12",
    type="money",
    mode="calculated",
    provides="ca.form540nr.tax_after_credits",
)
def tax_after_credits_line_63(context):
    ev_form = embedded("Subtract line 62 from line 42. If less than zero, enter -0-")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0044",
        "Subtract the amount on line 62 from the amount on line 42. Enter the result on line\n63. If the amount on line 62 is more than the amount on line 42, enter -0-.",
    )
    line_42 = field(context, "ca.source_documents.2025_540nr.page_2.field_29", type="money")
    line_62 = field(context, "ca.source_documents.2025_540nr.page_3.field_11", type="money", blank="zero")
    if line_42 is None:
        return no_value(evidence=[ev_form, ev_instr])
    diff = line_42 - line_62
    if diff < dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_instr])
    return value(diff, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_13",
    type="money",
    mode="calculated",
    provides="ca.form540nr.alternative_minimum_tax",
)
def alternative_minimum_tax_line_71(context):
    ev_form = embedded("Alternative Minimum Tax. Attach Schedule P (540NR).")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "Get Schedule P (540NR) for more information.",
    )
    bal_line_24 = semantic_value(
        context,
        "ca.schedulep540nr.tax_balance_after_commercial_solar_energy_credit_carryover",
        type="money",
    )
    if bal_line_24 is not None:
        return value(bal_line_24, evidence=[ev_form, ev_instr])
    bal_line_23 = semantic_value(
        context,
        "ca.schedulep540nr.tax_balance_after_solar_energy_credit_carryover",
        type="money",
    )
    if bal_line_23 is not None:
        return value(bal_line_23, evidence=[ev_form, ev_instr])
    amt_line_45 = semantic_value(
        context,
        "ca.schedulep540nr.alternative_minimum_tax",
        type="money",
    )
    if amt_line_45 is not None:
        return value(amt_line_45, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_14",
    type="money",
    mode="calculated",
    provides="ca.form540nr.behavioral_health_services_tax",
)
def behavioral_health_services_tax_line_72(context):
    ev_form = embedded("Behavioral Health Services Tax. See instructions")
    ev_ws = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "If your taxable income or nonresident California source taxable income is more than\n$1,000,000, compute the Behavioral Health Services tax using whole dollars only:\n\n1. CA Taxable income from Form 540NR, line 35.\n2. Less: ($1,000,000)\n3. Subtotal\n4. Tax rate – 1%: .01\n5. Behavioral Health Services Tax – Multiply line 3 by line 4. Enter this amount\nhere and on Form 540NR, line 72.",
    )
    line_35 = field(context, "ca.source_documents.2025_540nr.page_2.field_18", type="money")
    if line_35 is not None and line_35 > dollars(1000000):
        worksheet_tax = round_dollars((line_35 - dollars(1000000)) * 0.01)
    else:
        worksheet_tax = dollars(0)
    ftb_5870a_a = semantic_value(
        context,
        "ca.form5870a.part_3.section_a.line_6",
        type="money",
        blank="zero",
    )
    ftb_5870a_b = semantic_value(
        context,
        "ca.form5870a.part_3.section_b.line_6",
        type="money",
        blank="zero",
    )
    if ftb_5870a_a is None:
        ftb_5870a_a = dollars(0)
    if ftb_5870a_b is None:
        ftb_5870a_b = dollars(0)
    total = worksheet_tax + ftb_5870a_a + ftb_5870a_b
    if total > dollars(0):
        return value(total, evidence=[ev_form, ev_ws])
    return no_value(evidence=[ev_form, ev_ws])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_15",
    type="money",
    mode="calculated",
    provides="ca.form540nr.other_taxes_and_credit_recapture",
)
def other_taxes_and_credit_recapture_line_73(context):
    ev_form = embedded("Other taxes and credit recapture. See instructions")
    ev_3805p = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "Get form FTB 3805P, Additional\nTaxes on Qualiﬁed Plans (Including IRAs) and Other Tax-Favored Accounts. If\nrequired to report additional tax, report it on line 73 and write “FTB 3805P” to the\nleft of the amount.",
    )
    ev_nqdc = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "Include the additional\ntax, if any, on line 73. Write “NQDC” on the dotted line to the left of the amount.",
    )
    ev_453a = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "If you owe interest on deferred tax from installment obligations, include the\nadditional tax, if any, in the amount you enter on line 73.",
    )
    ev_3540 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "FTB 3540, Credit Carryover and Recapture Summary",
    )
    ev_recap = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0045",
        "Include the additional tax for credit recapture, if any, on line 73. Write the form\nnumber on the dotted line to the left of the amount on line 73.",
    )
    early_dist = semantic_value(
        context,
        "early_distribution_additional_tax_due",
        type="money",
        blank="zero",
    )
    ed_able = semantic_value(
        context,
        "education_able_distributions_additional_tax_due",
        type="money",
        blank="zero",
    )
    archer_msa = semantic_value(
        context,
        "archer_msa_additional_tax_due",
        type="money",
        blank="zero",
    )
    fwhc_recap = semantic_value(
        context,
        "credit_recapture_amount_farmworker_housing",
        type="money",
        blank="zero",
    )
    medicare_msa = semantic_value(
        context,
        "medicare_advantage_msa_additional_tax_due",
        type="money",
        blank="zero",
    )
    env_recap = semantic_value(
        context,
        "credit_recapture_amount_environmental_tax",
        type="money",
        blank="zero",
    )
    other = fact(
        context,
        "other_taxes_and_credit_recapture_not_on_package_forms",
        type="money",
        label="Other taxes and credit recapture not figured on other forms",
        description=(
            "Additional taxes and credit recapture for Form 540NR line 73 not figured on other forms in this "
            "package, including IRC Section 409A nonqualified deferred compensation (NQDC) additional tax, "
            "IRC Section 453A installment obligation interest, and credit recapture from form FTB 3531, "
            "form FTB 3554, or form FTB 3835."
        ),
    )
    if early_dist is None:
        early_dist = dollars(0)
    if ed_able is None:
        ed_able = dollars(0)
    if archer_msa is None:
        archer_msa = dollars(0)
    if medicare_msa is None:
        medicare_msa = dollars(0)
    if fwhc_recap is None:
        fwhc_recap = dollars(0)
    if env_recap is None:
        env_recap = dollars(0)
    if other is None:
        other = dollars(0)
    total = early_dist + ed_able + archer_msa + medicare_msa + fwhc_recap + env_recap + other
    if total > dollars(0):
        return value(total, evidence=[ev_form, ev_3805p, ev_nqdc, ev_453a, ev_3540, ev_recap])
    return no_value(evidence=[ev_form, ev_3805p, ev_nqdc, ev_453a, ev_3540, ev_recap])

@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_16",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_tax",
)
def total_tax_line_74(context):
    ev = embedded("Add line 63, line 71, line 72, and line 73. This is your total tax.")
    line_63 = field(context, "ca.source_documents.2025_540nr.page_3.field_12", type="money")
    line_71 = field(context, "ca.source_documents.2025_540nr.page_3.field_13", type="money", blank="zero")
    line_72 = field(context, "ca.source_documents.2025_540nr.page_3.field_14", type="money", blank="zero")
    line_73 = field(context, "ca.source_documents.2025_540nr.page_3.field_15", type="money", blank="zero")
    if line_63 is None:
        return no_value(evidence=[ev])
    return value(line_63 + line_71 + line_72 + line_73, evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_17",
    type="money",
    mode="user_entry",
)
def ca_income_tax_withheld_line_81(context):
    val = fact(
        context,
        "ca_income_tax_withheld",
        type="money",
        label="California income tax withheld",
        description="Total California income tax withheld shown on your federal Forms W-2 (box 17), W-2G, and 1099. Do not include Form 592-B or 593 withholding.",
    )
    ev_line = embedded("California income tax withheld. See instructions")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Enter the total California income tax withheld from the following federal forms and\nfrom any other federal Form 1099's that show California income tax withheld:",
    )
    return value(val, evidence=[ev_line, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_18",
    type="money",
    mode="calculated",
    provides="ca.form540nr.ca_estimated_tax_and_other_payments",
)
def ca_estimated_tax_and_other_payments_line_82(context):
    ev_line = embedded("2025 California estimated tax and other payments. See instructions")
    ev_total = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Enter the total of any:",
    )
    ev_3519 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Payment you sent with form FTB 3519, Payment for Automatic Extension for\nIndividuals.",
    )
    ev_est = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "California estimated tax payments you made using 2025 Form 540-ES,\nelectronic funds withdrawal, Web Pay, or credit card.",
    )
    ext_payment = semantic_value(context, "form3519_payment_amount", type="money", blank="zero")
    if ext_payment is None:
        ext_payment = dollars(0)
    other = fact(
        context,
        "ca_estimated_tax_payments_other",
        type="money",
        label="2025 California estimated tax and other payments (excluding FTB 3519 extension payment)",
        description="Total of your 2025 California estimated tax payments actually made (Form 540-ES, electronic/Web Pay/credit card estimated payments, 2024 overpayment applied to 2025 estimated tax, Schedule K-1 (541)/(100S) estimated tax payments, and NCNR tax from Schedule K-1 (568)).",
    )
    if other is None:
        other = dollars(0)
    total = ext_payment + other
    if total > dollars(0):
        return value(total, evidence=[ev_line, ev_total, ev_est, ev_3519])
    return no_value(evidence=[ev_line, ev_total, ev_est, ev_3519])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_19",
    type="money",
    mode="user_entry",
)
def withholding_form_592b_593_line_83(context):
    val = fact(
        context,
        "ca.form540nr.withholding_form_592b_593",
        type="money",
        label="Withholding from Forms 592-B and 593",
        description="Total California tax withheld shown on your Forms 592-B and 593.",
    )
    ev_line = embedded("Withholding (Form 592-B and/or Form 593). See instructions.")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "If you were a nonresident who received California source income or sold California\nreal estate, enter the total California tax withheld from your Forms 592-B and 593.",
    )
    return value(val, evidence=[ev_line, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_20",
    type="money",
    mode="user_entry",
)
def refundable_motion_picture_credit_line_84(context):
    val = fact(
        context,
        "refundable_motion_picture_credit",
        type="money",
        label="Refundable Program 4.0 Motion Picture and Television Production Credit",
        description="Refundable Program 4.0 California Motion Picture and Television Production Credit from form FTB 3541, line 25.",
    )
    ev_line = embedded("Refundable Program 4.0 California Motion Picture and Television Production Credit.")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Enter your Refundable Program 4.0 California Motion Picture and Television\nProduction Credit from form FTB 3541, California Motion Picture and Television\nProduction Credit, line 25.",
    )
    return value(val, evidence=[ev_line, ev_instr])

@field_rule(target="ca.source_documents.2025_540nr.page_3.field_21", type="money", mode="copied")
def earned_income_tax_credit_line_85(context):
    val = semantic_value(
        context,
        "part_year_resident_california_earned_income_tax_credit",
        type="money",
    )
    ev_line = embedded("Earned Income Tax Credit (EITC). See instructions")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Enter your Earned Income Tax Credit from form FTB 3514, California Earned\nIncome Tax Credit, line 22.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_instr])
    return value(val, evidence=[ev_line, ev_instr])


@field_rule(target="ca.source_documents.2025_540nr.page_3.field_22", type="money", mode="copied")
def young_child_tax_credit_line_86(context):
    val = semantic_value(
        context,
        "part_year_resident_young_child_tax_credit",
        type="money",
    )
    ev_line = embedded("Young Child Tax Credit (YCTC). See instructions")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Enter your Young Child Tax Credit from form FTB 3514, line 30.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_instr])
    return value(val, evidence=[ev_line, ev_instr])


@field_rule(target="ca.source_documents.2025_540nr.page_3.field_23", type="money", mode="copied")
def foster_youth_tax_credit_line_87(context):
    val = semantic_value(
        context,
        "part_year_resident_foster_youth_tax_credit",
        type="money",
    )
    ev_line = embedded("Foster Youth Tax Credit (FYTC). See instructions")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Enter your Foster Youth Tax Credit from form FTB 3514, line 41.",
    )
    if val is None:
        return no_value(evidence=[ev_line, ev_instr])
    return value(val, evidence=[ev_line, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_24",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_payments",
)
def total_payments_line_88(context):
    ev_line = embedded("Add line 81 through line 87. These are your total payments. See instructions")
    ev_cor = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0046",
        "Claim of Right: If you are claiming the tax credit on your California tax return,\ninclude the amount of the credit in the total for this line. Write in “IRC 1341” and the\namount of the credit to the left of the amount column.",
    )
    line_81 = field(context, "ca.source_documents.2025_540nr.page_3.field_17", type="money", blank="zero")
    line_82 = field(context, "ca.source_documents.2025_540nr.page_3.field_18", type="money", blank="zero")
    line_83 = field(context, "ca.source_documents.2025_540nr.page_3.field_19", type="money", blank="zero")
    line_84 = field(context, "ca.source_documents.2025_540nr.page_3.field_20", type="money", blank="zero")
    line_85 = field(context, "ca.source_documents.2025_540nr.page_3.field_21", type="money", blank="zero")
    line_86 = field(context, "ca.source_documents.2025_540nr.page_3.field_22", type="money", blank="zero")
    line_87 = field(context, "ca.source_documents.2025_540nr.page_3.field_23", type="money", blank="zero")
    claim_of_right = fact(
        context,
        "claim_of_right_credit_irc_1341",
        type="money",
        label="Claim of right credit (IRC Section 1341)",
        description="IRC Section 1341 Claim of Right tax credit figured under Schedule CA (540NR), Part III, line 16 instructions for amounts repaid that were originally taxed by California.",
    )
    if claim_of_right is None:
        claim_of_right = dollars(0)
    total = line_81 + line_82 + line_83 + line_84 + line_85 + line_86 + line_87 + claim_of_right
    return value(total, evidence=[ev_line, ev_cor])

@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_25",
    type="boolean",
    mode="user_entry",
)
def full_year_health_care_coverage_line_91(context):
    val = fact(
        context,
        "ca.form540nr.full_year_health_care_coverage",
        type="boolean",
        label="Full-year health care coverage",
        description="Check if you, your spouse/RDP (if filing jointly), and anyone you can or do claim as a dependent had minimum essential coverage (including Medicare Part A or C) for all of 2025.",
    )
    ev_form = embedded("If you and your household had full-year health care coverage, check the box.")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0047",
        "Check the box on line 91 if you, your spouse/RDP (if ﬁling a joint return), and anyone\nyou can or do claim as a dependent had minimum essential coverage (also referred\nto as qualifying health care coverage) that covered all of 2025.",
    )
    return value(val, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_26",
    type="money",
    mode="copied",
)
def individual_shared_responsibility_penalty_line_91(context):
    ev_form = embedded("Individual Shared Responsibility (ISR) Penalty. See instructions")
    ev_full_year = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0047",
        "If you check the box on line 91, you do\nnot owe the individual shared responsibility penalty and do not need to ﬁle form\nFTB 3853.",
    )
    ev_penalty = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0047",
        "Enter your individual shared responsibility penalty from form FTB 3853, Part IV,\nline 1.",
    )
    full_year_coverage = field(
        context, "ca.source_documents.2025_540nr.page_3.field_25", type="boolean"
    )
    if full_year_coverage:
        return no_value(evidence=[ev_form, ev_full_year])
    penalty = semantic_value(
        context, "individual_shared_responsibility_penalty", type="money"
    )
    if penalty is None:
        return no_value(evidence=[ev_form, ev_penalty])
    return value(penalty, evidence=[ev_form, ev_penalty])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_27",
    type="money",
    mode="calculated",
    provides="ca.form540nr.payments_after_isr_penalty",
)
def payments_after_isr_penalty_line_92(context):
    ev_form = embedded(
        "Payments after Individual Shared Responsibility Penalty. If line 88 is more than line 91,\nsubtract line 91 from line 88."
    )
    line_88 = field(
        context, "ca.source_documents.2025_540nr.page_3.field_24", type="money", blank="zero"
    )
    line_91 = field(
        context, "ca.source_documents.2025_540nr.page_3.field_26", type="money", blank="zero"
    )
    if line_88 > line_91:
        return value(line_88 - line_91, evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_28",
    type="money",
    mode="calculated",
    provides="ca.form540nr.isr_penalty_balance",
)
def isr_penalty_balance_line_93(context):
    ev_form = embedded(
        "Individual Shared Responsibility Penalty Balance. If line 91 is more than line 88,\nsubtract line 88 from line 91."
    )
    line_88 = field(
        context, "ca.source_documents.2025_540nr.page_3.field_24", type="money", blank="zero"
    )
    line_91 = field(
        context, "ca.source_documents.2025_540nr.page_3.field_26", type="money", blank="zero"
    )
    if line_91 > line_88:
        return value(line_91 - line_88, evidence=[ev_form])
    return no_value(evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_29",
    type="money",
    mode="calculated",
    provides="ca.form540nr.overpaid_tax",
)
def overpaid_tax_line_101(context):
    ev_form = embedded(
        "Overpaid tax. If line 92 is more than line 74, subtract line 74 from line 92."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0048",
        "If the amount on line 92 is more than the amount on line 74, subtract the amount on\nline 74 from the amount on line 92. Enter the result on line 101.",
    )
    line_74 = field(
        context, "ca.source_documents.2025_540nr.page_3.field_16", type="money", blank="zero"
    )
    line_92 = field(
        context, "ca.source_documents.2025_540nr.page_3.field_27", type="money", blank="zero"
    )
    if line_92 > line_74:
        return value(line_92 - line_74, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_30",
    type="money",
    mode="user_entry",
)
def overpaid_tax_applied_to_estimated_tax_line_102(context):
    ev_form = embedded("Line 102. Amount of line 101 you want applied to your 2026 estimated tax.")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0048",
        "Apply all or part of the amount on line 101 to your estimated tax for 2026. Enter on\nline 102 the amount of line 101 you want applied to 2026.",
    )
    ev_amended = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0087",
        "Enter zero on amended\nForm 540NR, line 102 and get the instructions for Schedule X for the actual amount\nyou want applied to your 2026 estimated tax.",
    )
    is_amended = field(context, "ca.source_documents.2025_540nr.page_1.field_1", type="boolean")
    if is_amended:
        return value(dollars(0), evidence=[ev_form, ev_amended])
    val = fact(
        context,
        "ca.form540nr.overpaid_tax_applied_to_estimated_tax",
        type="money",
        label="Amount of line 101 applied to 2026 estimated tax",
        description="Amount of line 101 you want applied to your 2026 estimated tax.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_instr])
    line_101 = field(context, "ca.source_documents.2025_540nr.page_3.field_29", type="money", blank="zero")
    return value(min(max(dollars(0), val), max(dollars(0), line_101)), evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_3.field_31",
    type="money",
    mode="calculated",
    provides="ca.form540nr.overpaid_tax_available_this_year",
)
def overpaid_tax_available_this_year_line_103(context):
    ev_form = embedded("103 Overpaid tax available this year. Subtract line 102 from line 101")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0048",
        "If you entered an amount on line 102, subtract it from the amount on line 101. Enter\nthe result on line 103.",
    )
    line_101 = field(context, "ca.source_documents.2025_540nr.page_3.field_29", type="money")
    line_102 = field(context, "ca.source_documents.2025_540nr.page_3.field_30", type="money", blank="zero")
    if line_101 is None:
        return no_value(evidence=[ev_form, ev_instr])
    available = max(line_101 - line_102, dollars(0))
    return value(available, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_1",
    type="text",
    mode="copied",
)
def page_4_taxpayer_name(context):
    name = field(context, "ca.source_documents.2025_540nr.page_2.field_1", type="text")
    ev_form = embedded("Your name:")
    if name is None:
        return no_value(evidence=[ev_form])
    return value(name, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_2",
    type="text",
    mode="copied",
)
def page_4_taxpayer_ssn_or_itin(context):
    ssn = field(context, "ca.source_documents.2025_540nr.page_1.field_7", type="text")
    ev_form = embedded("Your SSN or ITIN:")
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0021",
        "Enter your Social Security Number(s) or Individual Taxpayer Identiﬁcation\nNumber(s) at the top of Form 540NR, Side 1 through Side 6.",
    )
    if ssn is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(ssn, evidence=[ev_form, ev_inst])


@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_3",
    type="money",
    mode="calculated",
    provides="ca.form540nr.tax_due",
)
def tax_due_line_104(context):
    ev_form = embedded("104 Tax due. If line 92 is less than line 74, subtract line 92 from line 74")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0048",
        "If the amount on line 92 is less than the amount on line 74, subtract the amount on\nline 92 from the amount on line 74. Enter the result on line 104.",
    )
    line_92 = field(context, "ca.source_documents.2025_540nr.page_3.field_27", type="money", blank="zero")
    line_74 = field(context, "ca.source_documents.2025_540nr.page_3.field_16", type="money", blank="zero")
    if line_92 < line_74:
        return value(line_74 - line_92, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])

@field_rule(target='ca.source_documents.2025_540nr.page_4.field_4', type='money', mode='calculated', provides='ca.form540nr.contribution_california_seniors_special_fund')
def contribution_california_seniors_special_fund_code_400(context):
    ev_form = embedded('California Seniors Special Fund. See instructions.')
    ev_elig = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0049', 'If you and/or your spouse/RDP are 65 years of age or older and claim the Senior\nExemption Credit on line 9, you may make a combined total contribution of up to\n$306 or $153 per spouse/RDP.')
    ev_ws = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0049', 'Use the worksheet below to ﬁgure your contribution:\n\n1. If you contribute, enter $153; if you and your spouse/RDP contribute, enter\n$306.\n2. Enter the ratio from Form 540NR, line 38.\n3. Contribution amount. Multiply line 1 by line 2. Enter the result (rounded to the\nnearest whole dollar) here.\n\nYou may contribute any amount up to the amount on line 3. Enter your contribution\non the line for code 400.')
    ev_whole = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0062', 'Make voluntary contributions of $1 or more in whole dollar amounts to the funds\nlisted below.')
    line_9_count = field(context, 'ca.source_documents.2025_540nr.page_1.field_42', type='whole_number')
    line_9_amount = field(context, 'ca.source_documents.2025_540nr.page_1.field_43', type='money')
    if line_9_count is None or line_9_count <= 0:
        return no_value(evidence=[ev_form, ev_elig])
    if line_9_amount is not None and line_9_amount > dollars(0):
        ws_line_1 = min(line_9_amount, dollars(306))
    elif line_9_count >= 2:
        ws_line_1 = dollars(306)
    else:
        ws_line_1 = dollars(153)
    line_38_int = field(context, 'ca.source_documents.2025_540nr.page_2.field_22', type='text')
    line_38_dec = field(context, 'ca.source_documents.2025_540nr.page_2.field_23', type='text')
    line_35 = field(context, 'ca.source_documents.2025_540nr.page_2.field_18', type='money')
    line_19 = field(context, 'ca.source_documents.2025_540nr.page_2.field_11', type='money')
    percentage = None
    if line_38_int is not None and line_38_dec is not None:
        if line_38_int == '1' and line_38_dec == '0000':
            percentage = 1
        elif line_38_int == '0' and line_38_dec == '0000':
            percentage = 0
        else:
            matched_from_ratio = False
            if line_35 is not None and line_19 is not None and (line_19 > dollars(0)):
                ratio = line_35 / line_19
                if ratio > 1:
                    ratio = 1
                if ratio < 0:
                    ratio = 0
                cand = round_rate(ratio, 4)
                hundred = dollars(1) / cents(1)
                scale = hundred * hundred
                scaled_int = round_dollars(dollars(cand * scale)) / dollars(1)
                cand_int_part = 1 if scaled_int >= scale else 0
                cand_frac = scaled_int - cand_int_part * scale
                cand_int_str = digit(cand_int_part, 1, 1)
                cand_dec_str = digit(cand_frac, 1, 4) + digit(cand_frac, 2, 4) + digit(cand_frac, 3, 4) + digit(cand_frac, 4, 4)
                if cand_int_str == line_38_int and cand_dec_str == line_38_dec:
                    percentage = cand
                    matched_from_ratio = True
            if not matched_from_ratio:
                digits = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9')
                ten = 0
                for _d in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                    ten = ten + 1
                scale = ten * ten * ten * ten
                parsed_int = 1 if line_38_int == '1' else 0
                parsed_frac = 0
                v1 = 0
                for c1 in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                    v2 = 0
                    for c2 in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                        v3 = 0
                        for c3 in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                            v4 = 0
                            for c4 in ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']:
                                if c1 + c2 + c3 + c4 == line_38_dec:
                                    parsed_frac = ((v1 * ten + v2) * ten + v3) * ten + v4
                                v4 = v4 + 1
                            v3 = v3 + 1
                        v2 = v2 + 1
                    v1 = v1 + 1
                percentage = parsed_int + parsed_frac / scale
    elif line_35 is not None and line_19 is not None and (line_19 > dollars(0)):
        ratio = line_35 / line_19
        if ratio > 1:
            ratio = 1
        if ratio < 0:
            ratio = 0
        percentage = round_rate(ratio, 4)
    if percentage is None:
        return no_value(evidence=[ev_form, ev_elig, ev_ws])
    max_contribution = round_dollars(ws_line_1 * percentage)
    if max_contribution <= dollars(0):
        return no_value(evidence=[ev_form, ev_elig, ev_ws])
    desired = fact(context, 'elected_california_seniors_special_fund_contribution', type='money', label='California Seniors Special Fund voluntary contribution', description='Desired voluntary contribution (in whole dollars) to the California Seniors Special Fund (Code 400), limited to the Code 400 worksheet maximum.')
    if desired is None or desired <= dollars(0):
        return no_value(evidence=[ev_form, ev_elig, ev_ws])
    rounded_desired = round_dollars(desired)
    if rounded_desired <= dollars(0):
        return no_value(evidence=[ev_form, ev_elig, ev_ws, ev_whole])
    contribution = min(rounded_desired, max_contribution)
    return value(contribution, evidence=[ev_form, ev_elig, ev_ws, ev_whole])

@field_rule(target='ca.source_documents.2025_540nr.page_4.field_5', type='money', mode='user_entry')
def contribution_alzheimers_disease_fund_code_401(context):
    val = fact(context, 'ca.form540nr.contribution_alzheimers_disease_fund', type='money', label="Alzheimer's Disease and Related Dementia Voluntary Tax Contribution Fund (Code 401)", description="Voluntary contribution ($1 or more in whole dollars) to the Alzheimer's Disease and Related Dementia Voluntary Tax Contribution Fund.")
    ev_form = embedded('Alzheimer’s Disease and Related Dementia Voluntary Tax Contribution Fund')
    ev_instr = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0062', 'Contributions will be used to provide grants to California scientists to study\nAlzheimer’s disease and related disorders.')
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(target='ca.source_documents.2025_540nr.page_4.field_6', type='money', mode='user_entry')
def contribution_rare_and_endangered_species_program_code_403(context):
    val = fact(context, 'ca.form540nr.contribution_rare_and_endangered_species_program', type='money', label='Rare and Endangered Species Preservation Voluntary Tax Contribution Program (Code 403)', description='Voluntary contribution ($1 or more in whole dollars) to the Rare and Endangered Species Preservation Voluntary Tax Contribution Program.')
    ev_form = embedded('Rare and Endangered Species Preservation Voluntary Tax Contribution Program')
    ev_instr = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0062', 'Contributions will be used to help protect and conserve California’s many\nthreatened and endangered species and the wild lands that they need to survive,\nfor the enjoyment and beneﬁt of you and future generations of Californians.')
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(target='ca.source_documents.2025_540nr.page_4.field_7', type='money', mode='user_entry')
def contribution_california_breast_cancer_research_fund_code_405(context):
    val = fact(context, 'ca.form540nr.contribution_california_breast_cancer_research_fund', type='money', label='California Breast Cancer Research Voluntary Tax Contribution Fund (Code 405)', description='Voluntary contribution ($1 or more in whole dollars) to the California Breast Cancer Research Voluntary Tax Contribution Fund.')
    ev_form = embedded('California Breast Cancer Research Voluntary Tax Contribution Fund.')
    ev_instr = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0062', 'Contributions will fund research toward preventing and curing breast cancer.')
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(target='ca.source_documents.2025_540nr.page_4.field_8', type='money', mode='user_entry')
def contribution_california_firefighters_memorial_fund_code_406(context):
    val = fact(context, 'ca.form540nr.contribution_california_firefighters_memorial_fund', type='money', label="California Firefighters' Memorial Voluntary Tax Contribution Fund (Code 406)", description="Voluntary contribution ($1 or more in whole dollars) to the California Firefighters' Memorial Voluntary Tax Contribution Fund.")
    ev_form = embedded('California Firefighters’ Memorial Voluntary Tax Contribution Fund')
    ev_instr = instruction('ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0062', 'Contributions will be used for the repair and maintenance of the California\nFireﬁghters’ Memorial on the grounds of the State Capitol, ceremonies to honor the\nmemory of fallen ﬁreﬁghters and to assist surviving loved ones, and for an\ninformational guide detailing survivor beneﬁts to assist the spouses/RDPs and\nchildren of fallen ﬁreﬁghters.')
    return value(val, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_9",
    type="money",
    mode="user_entry",
)
def contribution_emergency_food_for_families_fund_line_407(context):
    val = fact(
        context,
        "ca.form540nr.contribution_emergency_food_for_families_fund",
        type="money",
        label="Emergency Food for Families Voluntary Tax Contribution Fund",
        description="Emergency Food for Families Voluntary Tax Contribution Fund",
    )
    return value(
        val,
        evidence=[
            embedded("Emergency Food for Families Voluntary Tax Contribution Fund"),
            embedded("407"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_10",
    type="money",
    mode="user_entry",
)
def contribution_california_peace_officer_memorial_foundation_fund_line_408(context):
    val = fact(
        context,
        "ca.form540nr.contribution_california_peace_officer_memorial_foundation_fund",
        type="money",
        label="California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund",
        description="California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund.",
    )
    return value(
        val,
        evidence=[
            embedded("California Peace Officer Memorial Foundation Voluntary Tax Contribution Fund."),
            embedded("408"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_11",
    type="money",
    mode="user_entry",
)
def contribution_california_cancer_research_fund_line_413(context):
    val = fact(
        context,
        "ca.form540nr.contribution_california_cancer_research_fund",
        type="money",
        label="California Cancer Research Voluntary Tax Contribution Fund",
        description="California Cancer Research Voluntary Tax Contribution Fund",
    )
    return value(
        val,
        evidence=[
            embedded("California Cancer Research Voluntary Tax Contribution Fund"),
            embedded("413"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_12",
    type="money",
    mode="user_entry",
)
def contribution_school_supplies_for_homeless_children_fund_line_422(context):
    val = fact(
        context,
        "ca.form540nr.contribution_school_supplies_for_homeless_children_fund",
        type="money",
        label="School Supplies for Homeless Children Voluntary Tax Contribution Fund",
        description="School Supplies for Homeless Children Voluntary Tax Contribution Fund",
    )
    return value(
        val,
        evidence=[
            embedded("School Supplies for Homeless Children Voluntary Tax Contribution Fund"),
            embedded("422"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_13",
    type="money",
    mode="user_entry",
)
def contribution_state_parks_protection_fund_line_423(context):
    val = fact(
        context,
        "ca.form540nr.contribution_state_parks_protection_fund",
        type="money",
        label="State Parks Protection Fund/Parks Pass Purchase",
        description="State Parks Protection Fund/Parks Pass Purchase",
    )
    return value(
        val,
        evidence=[
            embedded("State Parks Protection Fund/Parks Pass Purchase"),
            embedded("423"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_14",
    type="money",
    mode="user_entry",
)
def contribution_protect_our_coast_and_oceans_fund_line_424(context):
    val = fact(
        context,
        "ca.form540nr.contribution_protect_our_coast_and_oceans_fund",
        type="money",
        label="Protect Our Coast and Oceans Voluntary Tax Contribution Fund",
        description="Protect Our Coast and Oceans Voluntary Tax Contribution Fund.",
    )
    return value(
        val,
        evidence=[
            embedded("Protect Our Coast and Oceans Voluntary Tax Contribution Fund."),
            embedded("424"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_15",
    type="money",
    mode="user_entry",
)
def contribution_prevention_of_animal_homelessness_and_cruelty_fund_line_431(context):
    val = fact(
        context,
        "ca.form540nr.contribution_prevention_of_animal_homelessness_and_cruelty_fund",
        type="money",
        label="Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund",
        description="Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund",
    )
    return value(
        val,
        evidence=[
            embedded("Prevention of Animal Homelessness and Cruelty Voluntary Tax Contribution Fund"),
            embedded("431"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_16",
    type="money",
    mode="user_entry",
)
def contribution_california_senior_citizen_advocacy_fund_line_438(context):
    val = fact(
        context,
        "ca.form540nr.contribution_california_senior_citizen_advocacy_fund",
        type="money",
        label="California Senior Citizen Advocacy Voluntary Tax Contribution Fund",
        description="California Senior Citizen Advocacy Voluntary Tax Contribution Fund",
    )
    return value(
        val,
        evidence=[
            embedded("California Senior Citizen Advocacy Voluntary Tax Contribution Fund"),
            embedded("438"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_17",
    type="money",
    mode="user_entry",
)
def contribution_native_california_wildlife_rehabilitation_fund_line_439(context):
    val = fact(
        context,
        "ca.form540nr.contribution_native_california_wildlife_rehabilitation_fund",
        type="money",
        label="Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund",
        description="Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund.",
    )
    return value(
        val,
        evidence=[
            embedded("Native California Wildlife Rehabilitation Voluntary Tax Contribution Fund."),
            embedded("439"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_18",
    type="money",
    mode="user_entry",
)
def contribution_mental_health_crisis_prevention_fund_line_445(context):
    val = fact(
        context,
        "ca.form540nr.contribution_mental_health_crisis_prevention_fund",
        type="money",
        label="Mental Health Crisis Prevention Voluntary Tax Contribution Fund",
        description="Mental Health Crisis Prevention Voluntary Tax Contribution Fund.",
    )
    return value(
        val,
        evidence=[
            embedded("Mental Health Crisis Prevention Voluntary Tax Contribution Fund."),
            embedded("445"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_19",
    type="money",
    mode="user_entry",
)
def contribution_california_als_research_network_fund_line_447(context):
    val = fact(
        context,
        "ca.form540nr.contribution_california_als_research_network_fund",
        type="money",
        label="California ALS Research Network Voluntary Tax Contribution Fund",
        description="California ALS Research Network Voluntary Tax Contribution Fund..",
    )
    return value(
        val,
        evidence=[
            embedded("California ALS Research Network Voluntary Tax Contribution Fund.."),
            embedded("447"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_20",
    type="money",
    mode="user_entry",
)
def contribution_california_pediatric_cancer_research_fund_line_448(context):
    val = fact(
        context,
        "ca.form540nr.contribution_california_pediatric_cancer_research_fund",
        type="money",
        label="California Pediatric Cancer Research Voluntary Tax Contribution Fund",
        description="California Pediatric Cancer Research Voluntary Tax Contribution Fund.",
    )
    return value(
        val,
        evidence=[
            embedded("California Pediatric Cancer Research Voluntary Tax Contribution Fund."),
            embedded("448"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_21",
    type="money",
    mode="user_entry",
)
def contribution_parkinsons_disease_research_fund_line_449(context):
    val = fact(
        context,
        "ca.form540nr.contribution_parkinsons_disease_research_fund",
        type="money",
        label="Parkinson's Disease Research Voluntary Tax Contribution Fund",
        description="Parkinson's Disease Research Voluntary Tax Contribution Fund.",
    )
    return value(
        val,
        evidence=[
            embedded("Parkinson's Disease Research Voluntary Tax Contribution Fund."),
            embedded("449"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540nr.page_4.field_22",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_contributions",
)
def total_contributions_line_120(context):
    ev_form = embedded("Add amounts in code 400 through code 449. This is your total contribution")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0049",
        "Add amounts in code 400 through code 449. Enter the result on line 120.",
    )
    c400 = field(context, "ca.source_documents.2025_540nr.page_4.field_4", type="money", blank="zero")
    c401 = field(context, "ca.source_documents.2025_540nr.page_4.field_5", type="money", blank="zero")
    c403 = field(context, "ca.source_documents.2025_540nr.page_4.field_6", type="money", blank="zero")
    c405 = field(context, "ca.source_documents.2025_540nr.page_4.field_7", type="money", blank="zero")
    c406 = field(context, "ca.source_documents.2025_540nr.page_4.field_8", type="money", blank="zero")
    c407 = field(context, "ca.source_documents.2025_540nr.page_4.field_9", type="money", blank="zero")
    c408 = field(context, "ca.source_documents.2025_540nr.page_4.field_10", type="money", blank="zero")
    c413 = field(context, "ca.source_documents.2025_540nr.page_4.field_11", type="money", blank="zero")
    c422 = field(context, "ca.source_documents.2025_540nr.page_4.field_12", type="money", blank="zero")
    c423 = field(context, "ca.source_documents.2025_540nr.page_4.field_13", type="money", blank="zero")
    c424 = field(context, "ca.source_documents.2025_540nr.page_4.field_14", type="money", blank="zero")
    c431 = field(context, "ca.source_documents.2025_540nr.page_4.field_15", type="money", blank="zero")
    c438 = field(context, "ca.source_documents.2025_540nr.page_4.field_16", type="money", blank="zero")
    c439 = field(context, "ca.source_documents.2025_540nr.page_4.field_17", type="money", blank="zero")
    c445 = field(context, "ca.source_documents.2025_540nr.page_4.field_18", type="money", blank="zero")
    c447 = field(context, "ca.source_documents.2025_540nr.page_4.field_19", type="money", blank="zero")
    c448 = field(context, "ca.source_documents.2025_540nr.page_4.field_20", type="money", blank="zero")
    c449 = field(context, "ca.source_documents.2025_540nr.page_4.field_21", type="money", blank="zero")
    total = (
        c400 + c401 + c403 + c405 + c406 + c407 + c408 + c413 + c422
        + c423 + c424 + c431 + c438 + c439 + c445 + c447 + c448 + c449
    )
    return value(total, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_1",
    type="text",
    mode="copied",
)
def page_5_taxpayer_name(context):
    name = field(context, "ca.source_documents.2025_540nr.page_2.field_1", type="text")
    ev_form = embedded("Your name:")
    if name is None:
        return no_value(evidence=[ev_form])
    return value(name, evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_or_itin_page_5(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
        description="Your SSN or ITIN",
    )
    return value(val, evidence=[embedded("Your SSN or ITIN:")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_3",
    type="money",
    mode="calculated",
    provides="ca.form540nr.amount_you_owe",
)
def amount_you_owe_line_121(context):
    ev_form = embedded("121 AMOUNT YOU OWE. Add line 93, line 104, and line 120. See instructions. Do not send cash.")
    ev_diff = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0050",
        "If you have an amount on line 103 and line 120, subtract line 120 from line 103. If line\n120 is more than line 103, enter the difference on line 121.",
    )
    ev_no_120 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0050",
        "If you did not enter an amount on line 120, enter the amount from line 104 on line\n121. This is the amount you owe with your Form 540NR.",
    )
    ev_add_120 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0050",
        "If you entered an amount on line 120, add that amount to the amount on line 104.\nEnter the result on line 121. This is the amount you owe with your Form 540NR.",
    )

    line_74 = field(
        context,
        "ca.source_documents.2025_540nr.page_3.field_16",
        type="money",
    )
    if line_74 is None:
        return no_value(evidence=[ev_form])

    line_103 = field(
        context,
        "ca.source_documents.2025_540nr.page_3.field_31",
        type="money",
    )
    line_120 = field(
        context,
        "ca.source_documents.2025_540nr.page_4.field_22",
        type="money",
        blank="zero",
    )

    if line_103 is not None:
        if line_120 > line_103:
            return value(line_120 - line_103, evidence=[ev_form, ev_diff])
        return no_value(evidence=[ev_form, ev_diff])

    line_93 = field(
        context,
        "ca.source_documents.2025_540nr.page_3.field_28",
        type="money",
        blank="zero",
    )
    line_104 = field(
        context,
        "ca.source_documents.2025_540nr.page_4.field_3",
        type="money",
        blank="zero",
    )

    total = line_93 + line_104 + line_120
    if total > dollars(0):
        if line_120 > dollars(0):
            return value(total, evidence=[ev_form, ev_add_120])
        return value(total, evidence=[ev_form, ev_no_120])
    return no_value(evidence=[ev_form])

@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_4",
    type="money",
    mode="user_entry",
)
def interest_and_penalties_line_122(context):
    val = fact(
        context,
        "interest_and_penalties",
        type="money",
        label="Interest, late return penalties, and late payment penalties",
        description="Interest, late return penalties, and late payment penalties.",
    )
    return value(
        val,
        evidence=[
            embedded("Interest, late return penalties, and late payment penalties."),
            embedded("122"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_5",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.underpayment_penalty_ftb_5805_attached",
)
def underpayment_penalty_ftb_5805_attached_line_123(context):
    ev_form = embedded("FTB 5805 attached")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0053",
        "If you complete one of these forms, enter the amount of the penalty on line 123 and\ncheck the correct box on line 123.",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0053",
        "Complete and attach the form if you claim a\nwaiver, use the annualized income installment method, or pay tax according to the\nschedule for farmers and \ufb01shermen, even if no penalty is owed.",
    )
    f5805f_waiver = semantic_value(context, "penalty_after_waiver", type="money")
    f5805f_penalty = semantic_value(context, "underpayment_penalty", type="money")
    f5805f_underpayment = semantic_value(context, "underpayment_amount", type="money")
    f5805f_completed = (
        (f5805f_waiver is not None)
        or (f5805f_penalty is not None)
        or (f5805f_underpayment is not None)
    )
    f5805_penalty = semantic_value(context, "ca.form5805.short_method.penalty", type="money")
    f5805_annualized = semantic_value(
        context,
        "ca.form5805.annualized.period_1.smaller_of_annualized_or_regular_installment",
        type="money",
    )
    attached = (not f5805f_completed) and (
        (f5805_penalty is not None) or (f5805_annualized is not None)
    )
    return value(boolean(attached), evidence=[ev_form, ev_instr, ev_attach])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_6",
    type="boolean",
    mode="calculated",
    provides="ca.form540nr.underpayment_penalty_ftb_5805f_attached",
)
def underpayment_penalty_ftb_5805f_attached_line_123(context):
    ev_form = embedded("FTB 5805F attached")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0053",
        "If you complete one of these forms, enter the amount of the penalty on line 123 and\ncheck the correct box on line 123.",
    )
    ev_attach = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0053",
        "Complete and attach the form if you claim a\nwaiver, use the annualized income installment method, or pay tax according to the\nschedule for farmers and \ufb01shermen, even if no penalty is owed.",
    )
    f5805f_waiver = semantic_value(context, "penalty_after_waiver", type="money")
    f5805f_penalty = semantic_value(context, "underpayment_penalty", type="money")
    f5805f_underpayment = semantic_value(context, "underpayment_amount", type="money")
    attached = (
        (f5805f_waiver is not None)
        or (f5805f_penalty is not None)
        or (f5805f_underpayment is not None)
    )
    return value(boolean(attached), evidence=[ev_form, ev_instr, ev_attach])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_7",
    type="money",
    mode="calculated",
    provides="ca.form540nr.underpayment_of_estimated_tax",
)
def underpayment_of_estimated_tax_line_123(context):
    ev_form = embedded("Underpayment of estimated tax.")
    ev_instr = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0053",
        "If you complete one of these forms, enter the amount of the penalty on line 123 and\ncheck the correct box on line 123.",
    )
    box_5805f = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_6",
        type="boolean",
    )
    if box_5805f:
        penalty_5805f = semantic_value(context, "penalty_after_waiver", type="money")
        if penalty_5805f is None:
            penalty_5805f = semantic_value(context, "underpayment_penalty", type="money")
        if penalty_5805f is not None:
            return value(penalty_5805f, evidence=[ev_form, ev_instr])
        return no_value(evidence=[ev_form, ev_instr])

    penalty_5805 = semantic_value(context, "ca.form5805.short_method.penalty", type="money")
    if penalty_5805 is not None:
        return value(penalty_5805, evidence=[ev_form, ev_instr])

    penalty_5805f = semantic_value(context, "penalty_after_waiver", type="money")
    if penalty_5805f is None:
        penalty_5805f = semantic_value(context, "underpayment_penalty", type="money")
    if penalty_5805f is not None:
        return value(penalty_5805f, evidence=[ev_form, ev_instr])

    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_8",
    type="money",
    mode="calculated",
    provides="ca.form540nr.total_amount_due",
)
def total_amount_due_line_124(context):
    ev_form = embedded("Total amount due. See instructions. Enclose, but do not staple, any payment")
    ev_124 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0053",
        "Add line 121, line 122, and line 123. Enter the result on line 124.",
    )
    ev_125 = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "More than line 103, subtract line 103 from the sum of line 120, line 122, and line\n123 and enter the result on line 124. This is your total amount due.",
    )
    line_103 = field(
        context,
        "ca.source_documents.2025_540nr.page_3.field_31",
        type="money",
    )
    line_120 = field(
        context,
        "ca.source_documents.2025_540nr.page_4.field_22",
        type="money",
        blank="zero",
    )
    line_121_raw = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_3",
        type="money",
    )
    line_121 = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_3",
        type="money",
        blank="zero",
    )
    line_122 = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_4",
        type="money",
        blank="zero",
    )
    line_123 = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_7",
        type="money",
        blank="zero",
    )

    if line_103 is not None:
        if line_121_raw is not None:
            return value(line_121 + line_122 + line_123, evidence=[ev_form, ev_124])
        charges = line_120 + line_122 + line_123
        if charges > line_103:
            return value(charges - line_103, evidence=[ev_form, ev_124, ev_125])
        return no_value(evidence=[ev_form, ev_124, ev_125])

    total_due = line_121 + line_122 + line_123
    if line_121_raw is not None or total_due > dollars(0):
        return value(total_due, evidence=[ev_form, ev_124])
    return no_value(evidence=[ev_form, ev_124])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_9",
    type="money",
    mode="calculated",
    provides="ca.form540nr.refund_or_no_amount_due",
)
def refund_or_no_amount_due_line_125(context):
    ev_form = embedded("125 REFUND OR NO AMOUNT DUE. Subtract line 120 from line 103. See instructions.")
    ev_no = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Enter the amount from line 103 on line 125. This is your refund amount. If it is less\nthan $1, attach a written statement to your Form 540NR requesting the refund.",
    )
    ev_yes = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Combine the amounts from line 120, line 122, and line 123. If the result is:\n\nLess than line 103, subtract the sum of line 120, line 122, and line 123 from line\n\n103 and enter the result on line 125. This is your refund amount.",
    )
    line_103 = field(
        context,
        "ca.source_documents.2025_540nr.page_3.field_31",
        type="money",
    )
    line_120 = field(
        context,
        "ca.source_documents.2025_540nr.page_4.field_22",
        type="money",
        blank="zero",
    )
    line_122 = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_4",
        type="money",
        blank="zero",
    )
    line_123 = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_7",
        type="money",
        blank="zero",
    )

    if line_103 is None:
        return no_value(evidence=[ev_form, ev_no, ev_yes])

    charges = line_120 + line_122 + line_123
    if charges == dollars(0):
        refund = line_103
        if refund > dollars(0) and refund < dollars(1):
            supporting(
                context,
                "ca.form540nr.small_refund_written_statement",
                type="text",
                label="Written statement requesting refund under $1",
                evidence=[ev_no],
            )
            require(
                context,
                "ca.form540nr.small_refund_written_statement",
                evidence=[ev_no],
            )
        return value(refund, evidence=[ev_form, ev_no])

    if charges <= line_103:
        refund = line_103 - charges
        if refund > dollars(0) and refund < dollars(1):
            supporting(
                context,
                "ca.form540nr.small_refund_written_statement",
                type="text",
                label="Written statement requesting refund under $1",
                evidence=[ev_no],
            )
            require(
                context,
                "ca.form540nr.small_refund_written_statement",
                evidence=[ev_no],
            )
        return value(refund, evidence=[ev_form, ev_yes])

    return no_value(evidence=[ev_form, ev_yes])

@field_rule(target="ca.source_documents.2025_540nr.page_5.field_10", type="money", mode="user_entry")
def direct_deposit_amount_account_1_line_126(context):
    val = fact(
        context,
        "direct_deposit.amount.account_1",
        type="money",
        label="Direct deposit amount (first account)",
        description="Portion of your line 125 refund you want directly deposited into the first account on line 126. Each deposit must be at least $1.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Enter the portion of your refund you want directly deposited into each account.\nEach deposit must be at least $1.",
    )
    return value(val, evidence=[embedded("Direct deposit amount"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_11", type="text", mode="user_entry")
def direct_deposit_routing_number_account_1_line_126(context):
    val = fact(
        context,
        "direct_deposit.routing_number.account_1",
        type="text",
        label="Routing number (first account)",
        description="Nine-digit routing number for the line 126 direct deposit account. The first two digits must be 01 through 12 or 21 through 32.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "The routing number must be nine digits. The ﬁrst two digits must be 01 through 12\nor 21 through 32.",
    )
    return value(val, evidence=[embedded("Routing number"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_12", type="choice", mode="choice")
def direct_deposit_account_type_checking_account_1_line_126(context):
    refund_amt = field(context, "ca.source_documents.2025_540nr.page_5.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    acct = choice(
        context,
        "direct_deposit.account_type.account_1",
        label="Account type (first account)",
        options={"checking": "Checking", "savings": "Savings"},
        description="Type of the line 126 direct deposit account. Check only one box.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if acct == "checking":
        return value("checking", evidence=[embedded("Checking"), ev_inst])
    return no_value(evidence=[embedded("Checking"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_13", type="choice", mode="choice")
def direct_deposit_account_type_savings_account_1_line_126(context):
    refund_amt = field(context, "ca.source_documents.2025_540nr.page_5.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    acct = choice(
        context,
        "direct_deposit.account_type.account_1",
        label="Account type (first account)",
        options={"checking": "Checking", "savings": "Savings"},
        description="Type of the line 126 direct deposit account. Check only one box.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if acct == "savings":
        return value("savings", evidence=[embedded("Savings"), ev_inst])
    return no_value(evidence=[embedded("Savings"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_14", type="text", mode="user_entry")
def direct_deposit_account_number_account_1_line_126(context):
    val = fact(
        context,
        "direct_deposit.account_number.account_1",
        type="text",
        label="Account number (first account)",
        description="Account number for the line 126 direct deposit account (up to 17 characters; include hyphens, omit spaces and special symbols).",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "The account number can be up to 17 characters and can include numbers and letters.\nInclude hyphens, but omit spaces and special symbols.",
    )
    return value(val, evidence=[embedded("Account number"), ev_inst])

@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_15",
    type="money",
    mode="calculated",
    provides="ca.form540nr.direct_deposit.amount.account_2",
)
def direct_deposit_amount_account_2_line_127(context):
    ev_form = embedded(
        "The remaining amount of my refund (line 125) is authorized for direct deposit into the account shown below:"
    )
    ev_orig = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Enter the portion of your refund you want directly deposited into each account.\nEach deposit must be at least $1. When ﬁling an original return, the total of line 126\nand line 127 must equal the total amount of your refund on line 125.",
    )
    ev_amended = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "When ﬁling an amended return, only complete the amended Form 540NR through\nline 125. Next, complete Schedule X. The amount from Schedule X, line 11 is your\nadditional refund amount. This amount will be carried over to your amended Form\n540NR and will be entered on line 126 and line 127. The total of the amended Form\n540NR, line 126 and line 127 must equal the total amount of your refund on\nSchedule X, line 11.",
    )

    is_amended = field(
        context,
        "ca.source_documents.2025_540nr.page_1.field_1",
        type="boolean",
    )
    if is_amended:
        refund_base = semantic_value(context, "ca.schedulex.refund", type="money")
        if refund_base is None:
            return no_value(evidence=[ev_form, ev_amended])
    else:
        refund_base = field(
            context,
            "ca.source_documents.2025_540nr.page_5.field_9",
            type="money",
        )
        if refund_base is None:
            return no_value(evidence=[ev_form, ev_orig])

    routing_2 = fact(
        context,
        "direct_deposit.routing_number.account_2",
        type="text",
        label="Routing number (second account)",
        description="Nine-digit routing number for the line 127 direct deposit account. The first two digits must be 01 through 12 or 21 through 32.",
    )
    account_2 = fact(
        context,
        "direct_deposit.account_number.account_2",
        type="text",
        label="Account number (second account)",
        description="Account number for the line 127 direct deposit account (up to 17 characters; include hyphens, omit spaces and special symbols).",
    )
    if (routing_2 is None or routing_2 == "") and (account_2 is None or account_2 == ""):
        if is_amended:
            return no_value(evidence=[ev_form, ev_orig, ev_amended])
        return no_value(evidence=[ev_form, ev_orig])

    line_126 = field(
        context,
        "ca.source_documents.2025_540nr.page_5.field_10",
        type="money",
        blank="zero",
    )
    remaining = refund_base - line_126
    if remaining < dollars(1):
        if is_amended:
            return no_value(evidence=[ev_form, ev_orig, ev_amended])
        return no_value(evidence=[ev_form, ev_orig])

    if is_amended:
        return value(remaining, evidence=[ev_form, ev_orig, ev_amended])
    return value(remaining, evidence=[ev_form, ev_orig])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_16", type="text", mode="user_entry")
def direct_deposit_routing_number_account_2_line_127(context):
    val = fact(
        context,
        "direct_deposit.routing_number.account_2",
        type="text",
        label="Routing number (second account)",
        description="Nine-digit routing number for the line 127 direct deposit account. The first two digits must be 01 through 12 or 21 through 32.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "The routing number must be nine digits. The ﬁrst two digits must be 01 through 12\nor 21 through 32.",
    )
    return value(val, evidence=[embedded("Routing number"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_17", type="choice", mode="choice")
def direct_deposit_account_type_checking_account_2_line_127(context):
    refund_amt = field(context, "ca.source_documents.2025_540nr.page_5.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    acct = choice(
        context,
        "direct_deposit.account_type.account_2",
        label="Account type (second account)",
        options={"checking": "Checking", "savings": "Savings"},
        description="Type of the line 127 direct deposit account. Check only one box.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if acct == "checking":
        return value("checking", evidence=[embedded("Checking"), ev_inst])
    return no_value(evidence=[embedded("Checking"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_18", type="choice", mode="choice")
def direct_deposit_account_type_savings_account_2_line_127(context):
    refund_amt = field(context, "ca.source_documents.2025_540nr.page_5.field_9", type="money")
    if refund_amt is None or refund_amt <= dollars(0):
        return no_value()
    acct = choice(
        context,
        "direct_deposit.account_type.account_2",
        label="Account type (second account)",
        options={"checking": "Checking", "savings": "Savings"},
        description="Type of the line 127 direct deposit account. Check only one box.",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "Check the appropriate box for the type of account. Do not check more than one box\nfor each line.",
    )
    if acct == "savings":
        return value("savings", evidence=[embedded("Savings"), ev_inst])
    return no_value(evidence=[embedded("Savings"), ev_inst])


@field_rule(target="ca.source_documents.2025_540nr.page_5.field_19", type="text", mode="user_entry")
def direct_deposit_account_number_account_2_line_127(context):
    val = fact(
        context,
        "direct_deposit.account_number.account_2",
        type="text",
        label="Account number (second account)",
        description="Account number for the line 127 direct deposit account (up to 17 characters; include hyphens, omit spaces and special symbols).",
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0054",
        "The account number can be up to 17 characters and can include numbers and letters.\nInclude hyphens, but omit spaces and special symbols.",
    )
    return value(val, evidence=[embedded("Account number"), ev_inst])

@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_20",
    type="boolean",
    mode="user_entry",
)
def voter_registration_information_page_5(context):
    val = fact(
        context,
        "ca.form540nr.voter_registration_information",
        type="boolean",
        label="Request voter registration information",
        description="For voter registration information, check the box and go to sos.ca.gov/elections.",
    )
    ev_form = embedded(
        "For voter registration information, check the box and go to sos.ca.gov/elections. See instructions"
    )
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0055",
        "For information on voter registration, check the box on Form 540NR, Side 5, and go\nto the California Secretary of State website at sos.ca.gov/elections",
    )
    return value(val, evidence=[ev_form, ev_inst])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_21",
    type="choice",
    mode="choice",
)
def share_info_with_covered_california_yes(context):
    answer = choice(
        context,
        "ca.form540nr.share_info_with_covered_california",
        label="Information on no-cost or low-cost health care coverage",
        options={"yes": "Yes", "no": "No"},
        description='Do you want information on no-cost or low-cost health care coverage? By checking the "Yes" box, you authorize the Franchise Tax Board to share limited information from your tax return with Covered California.',
    )
    ev_q1 = embedded(
        'Do you want information on no-cost or low-cost health care coverage? By checking the "Yes" box, you authorize the'
    )
    ev_q2 = embedded(
        "Franchise Tax Board to share limited information from your tax return with Covered California. See instructions . . . ."
    )
    ev_opt = embedded("Yes")
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0056",
        'If you are interested in no-cost or low-cost health care coverage information, check\nthe "Yes" box on Form 540NR, Side 5.',
    )
    if answer == "yes":
        return value("yes", evidence=[ev_q1, ev_q2, ev_opt, ev_inst])
    return no_value(evidence=[ev_q1, ev_q2, ev_opt, ev_inst])


@field_rule(
    target="ca.source_documents.2025_540nr.page_5.field_22",
    type="choice",
    mode="choice",
)
def share_info_with_covered_california_no(context):
    answer = choice(
        context,
        "ca.form540nr.share_info_with_covered_california",
        label="Information on no-cost or low-cost health care coverage",
        options={"yes": "Yes", "no": "No"},
        description='Do you want information on no-cost or low-cost health care coverage? By checking the "Yes" box, you authorize the Franchise Tax Board to share limited information from your tax return with Covered California.',
    )
    ev_q1 = embedded(
        'Do you want information on no-cost or low-cost health care coverage? By checking the "Yes" box, you authorize the'
    )
    ev_q2 = embedded(
        "Franchise Tax Board to share limited information from your tax return with Covered California. See instructions . . . ."
    )
    ev_opt = embedded("No")
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0056",
        'If you are interested in no-cost or low-cost health care coverage information, check\nthe "Yes" box on Form 540NR, Side 5.',
    )
    if answer == "no":
        return value("no", evidence=[ev_q1, ev_q2, ev_opt, ev_inst])
    return no_value(evidence=[ev_q1, ev_q2, ev_opt, ev_inst])


@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_1",
    type="text",
    mode="copied",
)
def page_6_taxpayer_name(context):
    name = field(context, "ca.source_documents.2025_540nr.page_2.field_1", type="text")
    ev_form = embedded("Your name:")
    if name is None:
        return no_value(evidence=[ev_form])
    return value(name, evidence=[ev_form])


@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_or_itin_page_6(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your SSN or ITIN",
        description="Your SSN or ITIN",
    )
    ev_form = embedded("Your SSN or ITIN:")
    ev_inst = instruction(
        "ca.source_documents.2025_540nr_booklet_ftb_ca_gov.section_0021",
        "Enter your Social Security Number(s) or Individual Taxpayer Identiﬁcation\nNumber(s) at the top of Form 540NR, Side 1 through Side 6.",
    )
    return value(val, evidence=[ev_form, ev_inst])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_3",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date_page_6(context):
    val = fact(
        context,
        "taxpayer.signature_date",
        type="date",
        label="Date",
        description="Date",
    )
    return value(val, evidence=[embedded("Date")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_4",
    type="text",
    mode="user_entry",
)
def taxpayer_email_address_page_6(context):
    val = fact(
        context,
        "taxpayer.email_address",
        type="text",
        label="Your email address. Enter only one email address.",
        description="Your email address. Enter only one email address.",
    )
    return value(
        val,
        evidence=[embedded("Your email address. Enter only one email address.")],
    )

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_5",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number_page_6(context):
    val = fact(
        context,
        "taxpayer.phone_number",
        type="text",
        label="Preferred phone number",
        description="Preferred phone number",
    )
    return value(val, evidence=[embedded("Preferred phone number")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_6",
    type="text",
    mode="user_entry",
)
def paid_preparer_name_page_6(context):
    val = fact(
        context,
        "paid_preparer_name",
        type="text",
        label="Print paid preparer’s name",
        description="Print paid preparer’s name",
    )
    return value(val, evidence=[embedded("Print paid preparer’s name")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_7",
    type="text",
    mode="user_entry",
)
def paid_preparer_phone_number_page_6(context):
    val = fact(
        context,
        "ca.form540nr.paid_preparer.phone_number",
        type="text",
        label="Paid preparer’s phone number",
        description="Paid preparer’s phone number",
    )
    return value(val, evidence=[embedded("Paid preparer’s phone number")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_8",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_name_page_6(context):
    val = fact(
        context,
        "ca.form540nr.paid_preparer.firm_name",
        type="text",
        label="Firm’s name (or yours, if self-employed)",
        description="Firm’s name (or yours, if self-employed)",
    )
    return value(val, evidence=[embedded("Firm’s name (or yours, if self-employed)")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_9",
    type="text",
    mode="user_entry",
)
def paid_preparer_ptin_page_6(context):
    val = fact(
        context,
        "paid_preparer_ptin",
        type="text",
        label="PTIN",
        description="PTIN",
    )
    return value(val, evidence=[embedded("PTIN")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_10",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_address_page_6(context):
    val = fact(
        context,
        "ca.form540nr.paid_preparer.firm_address",
        type="text",
        label="Firm’s address",
        description="Firm’s address",
    )
    return value(val, evidence=[embedded("Firm’s address")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_11",
    type="text",
    mode="user_entry",
)
def paid_preparer_firm_fein_page_6(context):
    val = fact(
        context,
        "ca.form540nr.paid_preparer.fein",
        type="text",
        label="Firm’s FEIN",
        description="Firm’s FEIN",
    )
    return value(val, evidence=[embedded("Firm’s FEIN")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_12",
    type="choice",
    mode="choice",
)
def third_party_designee_authorization_yes(context):
    selected = choice(
        context,
        "third_party_designee_authorization",
        label="Third Party Designee Authorization",
        options={
            "no": "No",
            "yes": "Yes",
        },
        description="Do you want to allow another person to discuss this tax return with us? See instructions. Yes",
    )
    if selected == "yes":
        return value("yes", evidence=[embedded("Yes")])
    return no_value(evidence=[embedded("Yes")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_13",
    type="choice",
    mode="choice",
)
def third_party_designee_authorization_no(context):
    selected = choice(
        context,
        "third_party_designee_authorization",
        label="Third Party Designee Authorization",
        options={
            "no": "No",
            "yes": "Yes",
        },
        description="Do you want to allow another person to discuss this tax return with us? See instructions. No",
    )
    if selected == "no":
        return value("no", evidence=[embedded("No")])
    return no_value(evidence=[embedded("No")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_14",
    type="text",
    mode="user_entry",
)
def third_party_designee_name(context):
    val = fact(
        context,
        "third_party_designee.name",
        type="text",
        label="Print Third Party Designee’s Name",
        description="Print Third Party Designee’s Name",
    )
    return value(val, evidence=[embedded("Print Third Party Designee’s Name")])

@field_rule(
    target="ca.source_documents.2025_540nr.page_6.field_15",
    type="text",
    mode="user_entry",
)
def third_party_designee_phone_number(context):
    val = fact(
        context,
        "third_party_designee.phone_number",
        type="text",
        label="Telephone Number",
        description="Telephone Number",
    )
    return value(val, evidence=[embedded("Telephone Number")])
