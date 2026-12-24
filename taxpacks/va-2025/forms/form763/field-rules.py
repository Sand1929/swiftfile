@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_1",
    type="text",
    mode="user_entry"
)
def primary_taxpayer_first_name(context):
    first_name = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First Name"
    )
    return value(first_name, evidence=[embedded("First Name")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_2",
    type="text",
    mode="user_entry"
)
def primary_taxpayer_middle_initial(context):
    middle_initial = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI"
    )
    return value(middle_initial, evidence=[embedded("MI")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_3",
    type="text",
    mode="user_entry"
)
def primary_taxpayer_last_name(context):
    last_name = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last Name"
    )
    return value(last_name, evidence=[embedded("Last Name")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_4",
    type="text",
    mode="user_entry"
)
def primary_taxpayer_suffix(context):
    suffix = fact(
        context,
        "taxpayer_name_suffix",
        type="text",
        label="Suffix"
    )
    return value(suffix, evidence=[embedded("Suffix")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_5",
    type="text",
    mode="user_entry"
)
def primary_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number"
    )
    return value(ssn, evidence=[embedded("Your Social Security Number")])

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_6",
    type="boolean",
    mode="user_entry"
)
def primary_taxpayer_deceased(context):
    is_deceased = fact(
        context,
        "taxpayer_is_deceased",
        type="boolean",
        label="Taxpayer is deceased"
    )
    return value(is_deceased, evidence=[embedded("Check if\ndeceased")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_7",
    type="text",
    mode="user_entry"
)
def spouse_first_name(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    form_cite = embedded("Spouse's First Name (Filing Status 2 Only)")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0023",
        "If filing a joint return,\nFiling Status 2, enter the complete name of your spouse. If\nyou are married filing separate returns (Filing Status 3 or 4),\nDO NOT enter your spouse’s name in the spouse name box."
    )
    if filing_status in ("2", "married_filing_jointly"):
        first_name = fact(
            context,
            "spouse_first_name",
            type="text",
            label="Spouse's First Name"
        )
        return value(first_name, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_8",
    type="text",
    mode="user_entry"
)
def spouse_middle_initial(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    form_cite = embedded("Spouse's First Name (Filing Status 2 Only)\nMI")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0023",
        "If filing a joint return,\nFiling Status 2, enter the complete name of your spouse. If\nyou are married filing separate returns (Filing Status 3 or 4),\nDO NOT enter your spouse’s name in the spouse name box."
    )
    if filing_status in ("2", "married_filing_jointly"):
        middle_initial = fact(
            context,
            "spouse_middle_initial",
            type="text",
            label="Spouse's Middle Initial"
        )
        return value(middle_initial, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_9",
    type="text",
    mode="user_entry"
)
def spouse_last_name(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    form_cite = embedded("Spouse's First Name (Filing Status 2 Only)\nMI\nLast Name")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0023",
        "If filing a joint return,\nFiling Status 2, enter the complete name of your spouse. If\nyou are married filing separate returns (Filing Status 3 or 4),\nDO NOT enter your spouse’s name in the spouse name box."
    )
    if filing_status in ("2", "married_filing_jointly"):
        last_name = fact(
            context,
            "spouse_last_name",
            type="text",
            label="Spouse's Last Name"
        )
        return value(last_name, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_10",
    type="text",
    mode="user_entry"
)
def spouse_suffix(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    form_cite = embedded("Spouse's First Name (Filing Status 2 Only)\nMI\nLast Name\nSuffix")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0023",
        "If filing a joint return,\nFiling Status 2, enter the complete name of your spouse. If\nyou are married filing separate returns (Filing Status 3 or 4),\nDO NOT enter your spouse’s name in the spouse name box."
    )
    if filing_status in ("2", "married_filing_jointly"):
        suffix = fact(
            context,
            "spouse_name_suffix",
            type="text",
            label="Spouse's Suffix"
        )
        return value(suffix, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_11",
    type="text",
    mode="user_entry"
)
def spouse_ssn(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    form_cite = embedded("Spouse's Social Security Number")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "If claiming Filing Status 3 or Filing Status 4, enter your\nspouse’s name on the line provided in the Filing Status\nsection and your spouse’s Social Security Number in the\nname and address section of the return."
    )
    if filing_status in (
        "2",
        "3",
        "4",
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        ssn = fact(
            context,
            "spouse_ssn",
            type="text",
            label="Spouse's Social Security Number"
        )
        return value(ssn, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_12",
    type="boolean",
    mode="user_entry"
)
def spouse_deceased(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    form_cite = embedded("Spouse's Social Security Number\nCheck if\ndeceased")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0012",
        "Check the “Deceased” box for your spouse."
    )
    if filing_status in (
        "2",
        "3",
        "4",
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        is_deceased = fact(
            context,
            "spouse_is_deceased",
            type="boolean",
            label="Spouse is deceased"
        )
        return value(is_deceased, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_13",
    type="text",
    mode="calculated"
)
def primary_taxpayer_birth_month(context):
    ev = [
        embedded("Your Birth Date"),
        embedded("(mm-dd-yyyy)"),
        instruction(
            "va.source_documents.2025_form_763_instructions.section_0031",
            "Enter your birth date in the name and address section on\nPage 1."
        ),
    ]
    birth_month = fact(
        context,
        "taxpayer_birth_month",
        type="text",
        label="Your Birth Month (MM)"
    )
    if birth_month is not None and birth_month != "":
        return value(birth_month, evidence=ev)
    dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your Birth Date")
    if dob is not None:
        return value(dob.strftime("%m"), evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_14",
    type="text",
    mode="calculated"
)
def primary_taxpayer_birth_day(context):
    ev = [
        embedded("Your Birth Date"),
        embedded("(mm-dd-yyyy)"),
        instruction(
            "va.source_documents.2025_form_763_instructions.section_0031",
            "Enter your birth date in the name and address section on\nPage 1."
        ),
    ]
    birth_day = fact(
        context,
        "taxpayer_birth_day",
        type="text",
        label="Your Birth Day (DD)"
    )
    if birth_day is not None and birth_day != "":
        return value(birth_day, evidence=ev)
    dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your Birth Date")
    if dob is not None:
        return value(dob.strftime("%d"), evidence=ev)
    return no_value(evidence=ev)


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_15",
    type="text",
    mode="calculated"
)
def primary_taxpayer_birth_year(context):
    ev = [
        embedded("Your Birth Date"),
        embedded("(mm-dd-yyyy)"),
        instruction(
            "va.source_documents.2025_form_763_instructions.section_0031",
            "Enter your birth date in the name and address section on\nPage 1."
        ),
    ]
    birth_year = fact(
        context,
        "taxpayer_birth_year",
        type="text",
        label="Your Birth Year (YYYY)"
    )
    if birth_year is not None and birth_year != "":
        return value(birth_year, evidence=ev)
    dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your Birth Date")
    if dob is not None:
        return value(dob.strftime("%Y"), evidence=ev)
    return no_value(evidence=ev)

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_16",
    type="text",
    mode="calculated"
)
def spouse_birth_month(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    label_cite = embedded("Spouse’s Birth Date")
    format_cite = embedded("(mm-dd-yyyy)")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "• For Filing Status 1, enter your birth date.\n• For Filing Status 2, 3, and 4, enter your birth date and your\nspouse’s birth date. Both birth dates are required even if\nonly one qualifies for an age deduction."
    )
    if filing_status in (
        "2",
        "3",
        "4",
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        birth_month = fact(
            context,
            "spouse_birth_month",
            type="text",
            label="Spouse's Birth Month (MM)"
        )
        if birth_month is not None and birth_month != "":
            return value(birth_month, evidence=[label_cite, format_cite, instr_cite])
        sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's Birth Date")
        if sp_dob is not None:
            return value(sp_dob.strftime("%m"), evidence=[label_cite, format_cite, instr_cite])
    return no_value(evidence=[label_cite, format_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_17",
    type="text",
    mode="calculated"
)
def spouse_birth_day(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    label_cite = embedded("Spouse’s Birth Date")
    format_cite = embedded("(mm-dd-yyyy)")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "• For Filing Status 1, enter your birth date.\n• For Filing Status 2, 3, and 4, enter your birth date and your\nspouse’s birth date. Both birth dates are required even if\nonly one qualifies for an age deduction."
    )
    if filing_status in (
        "2",
        "3",
        "4",
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        birth_day = fact(
            context,
            "spouse_birth_day",
            type="text",
            label="Spouse's Birth Day (DD)"
        )
        if birth_day is not None and birth_day != "":
            return value(birth_day, evidence=[label_cite, format_cite, instr_cite])
        sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's Birth Date")
        if sp_dob is not None:
            return value(sp_dob.strftime("%d"), evidence=[label_cite, format_cite, instr_cite])
    return no_value(evidence=[label_cite, format_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_18",
    type="text",
    mode="calculated"
)
def spouse_birth_year(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice"
    )
    label_cite = embedded("Spouse’s Birth Date")
    format_cite = embedded("(mm-dd-yyyy)")
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "• For Filing Status 1, enter your birth date.\n• For Filing Status 2, 3, and 4, enter your birth date and your\nspouse’s birth date. Both birth dates are required even if\nonly one qualifies for an age deduction."
    )
    if filing_status in (
        "2",
        "3",
        "4",
        "married_filing_jointly",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        birth_year = fact(
            context,
            "spouse_birth_year",
            type="text",
            label="Spouse's Birth Year (YYYY)"
        )
        if birth_year is not None and birth_year != "":
            return value(birth_year, evidence=[label_cite, format_cite, instr_cite])
        sp_dob = fact(context, "spouse_date_of_birth", type="date", label="Spouse's Birth Date")
        if sp_dob is not None:
            return value(sp_dob.strftime("%Y"), evidence=[label_cite, format_cite, instr_cite])
    return no_value(evidence=[label_cite, format_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_19",
    type="text",
    mode="user_entry"
)
def present_home_street_address(context):
    street_address = fact(
        context,
        "taxpayer_street_address",
        type="text",
        label="Present Home Address (Number and Street or Rural Route)",
        description="Home street address. Do not enter a P.O. Box unless mail is not delivered to your street address."
    )
    return value(
        street_address,
        evidence=[
            embedded("Present Home Address (Number and Street or Rural Route)"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0023",
                "Enter your home street address. Do not enter a P.O. Box\nunless mail is not delivered to your street address."
            ),
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_20",
    type="text",
    mode="user_entry"
)
def present_home_city(context):
    city = fact(
        context,
        "taxpayer_city",
        type="text",
        label="City, Town, or Post Office"
    )
    return value(
        city,
        evidence=[
            embedded("City, Town, or Post Office"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0023",
                "Enter your complete name (including middle initial) and\nmailing address in the boxes provided."
            ),
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_21",
    type="text",
    mode="user_entry"
)
def taxpayer_address_state(context):
    state = fact(
        context,
        "taxpayer_state",
        type="text",
        label="State"
    )
    return value(state, evidence=[embedded("State")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_22",
    type="text",
    mode="user_entry"
)
def taxpayer_address_zip_code(context):
    zip_code = fact(
        context,
        "taxpayer_zip_code",
        type="text",
        label="ZIP Code"
    )
    return value(zip_code, evidence=[embedded("ZIP Code")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_23",
    type="text",
    mode="user_entry"
)
def taxpayer_state_of_residence(context):
    residence_state = fact(
        context,
        "taxpayer_state_of_residence",
        type="text",
        label="State of Residence"
    )
    return value(residence_state, evidence=[embedded("State of Residence")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_24",
    type="text",
    mode="user_entry"
)
def taxpayer_principal_va_locality_name(context):
    locality_name = fact(
        context,
        "principal_va_locality_name",
        type="text",
        label="Important - Name of Virginia City or County in which principal place of business, employment, or income source is located."
    )
    return value(
        locality_name,
        evidence=[
            embedded(
                "Important - Name of Virginia City or County in which principal place of business, employment, or income source"
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_25",
    type="choice",
    mode="choice"
)
def principal_va_locality_type_city(context):
    selected = choice(
        context,
        "principal_va_locality_type",
        label="Principal Virginia locality type",
        options={
            "city": "City",
            "county": "County"
        }
    )
    if selected == "city":
        return value("city", evidence=[embedded("City OR")])
    return no_value(evidence=[embedded("City OR")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_26",
    type="choice",
    mode="choice"
)
def principal_va_locality_type_county(context):
    selected = choice(
        context,
        "principal_va_locality_type",
        label="Principal Virginia locality type",
        options={
            "city": "City",
            "county": "County"
        }
    )
    if selected == "county":
        return value("county", evidence=[embedded("County")])
    return no_value(evidence=[embedded("County")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_27",
    type="text",
    mode="user_entry"
)
def principal_va_locality_code(context):
    locality_code = fact(
        context,
        "principal_va_locality_code",
        type="text",
        label="Locality Code"
    )
    return value(
        locality_code,
        evidence=[
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0023",
                "Check the appropriate city or county box, and enter,\nin the next box to the right, the 3-digit locality code from the\nback cover of this booklet for the city or county you entered."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_28",
    type="boolean",
    mode="user_entry"
)
def is_amended_return(context):
    amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Amended Return"
    )
    return value(amended, evidence=[embedded("Amended Return")])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_29",
    type="text",
    mode="calculated",
    provides="amended_return_reason_code"
)
def amended_return_reason_code(context):
    is_amended = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_28",
        type="boolean"
    )
    if not is_amended:
        return no_value(
            evidence=[
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0024",
                    "If this is an amended return, enter reason code in box."
                )
            ]
        )
    reason = choice(
        context,
        "va.form763.amended_return_reason_code",
        label="Amended return reason code",
        options={
            "01": "01 - NOL",
            "02": "02 - Partnership Level Federal Adjustment",
            "03": "03 - Federal Return Amended or Adjusted",
            "04": "04 - Virginia Return – Changes to subtractions, deductions, additions, and credits",
            "05": "05 - Pass-Through Entity Elective Tax Payment",
            "30": "30 - Other",
        }
    )
    if reason is not None:
        return value(
            reason,
            evidence=[
                instruction(
                    "va.source_documents.2025_form_763_instructions.section_0009",
                    "enter the appropriate amended return reason\ncode (see below) in the space provided."
                )
            ]
        )
    return no_value(
        evidence=[
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0024",
                "If this is an amended return, enter reason code in box."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_30",
    type="boolean",
    mode="user_entry"
)
def name_or_address_different_from_2024_return(context):
    changed = fact(
        context,
        "taxpayer_name_or_address_changed_from_prior_year",
        type="boolean",
        label="Name(s) or address different than shown on 2024 VA return",
        description="Whether your name, spouse's name, or address is different from what was shown on your 2024 Virginia return."
    )
    return value(
        changed,
        evidence=[
            embedded("Name(s) or Address Different than"),
            embedded("Shown on 2024 VA Return"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0024",
                "Check this box if your name, spouse’s name or address\n\nis different than the one on your 2024 Virginia Return."
            ),
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_31",
    type="boolean",
    mode="user_entry"
)
def overseas_on_due_date(context):
    overseas = fact(
        context,
        "taxpayer_overseas_on_due_date",
        type="boolean",
        label="Overseas on due date",
        description="Whether you were living or traveling outside the United States and Puerto Rico (including military or naval service) on May 1, 2026."
    )
    return value(
        overseas,
        evidence=[
            embedded("Overseas on Due Date"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0024",
                "Check this box if you were living or traveling outside the\nUnited States and Puerto Rico (including serving in the\nmilitary or naval service), on May 1, 2026. You must file\nyour return by July 1, 2026."
            ),
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_32",
    type="boolean",
    mode="user_entry"
)
def dependent_on_anothers_return(context):
    is_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="Dependent on another's return",
        description="Whether you can be claimed as a dependent on someone else's return."
    )
    return value(
        is_dependent,
        evidence=[
            embedded("Dependent on Another’s Return"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0024",
                "Check the box if you can be claimed as a dependent on\n\nsomeone else’s return. If you check this box, see the\ninstruction for Line 11."
            ),
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_33",
    type="boolean",
    mode="user_entry"
)
def qualifying_farmer_fisherman_or_merchant_seaman(context):
    is_qualifying = fact(
        context,
        "qualifying_farmer_fisherman_or_merchant_seaman",
        type="boolean",
        label="Qualifying farmer, fisherman, or merchant seaman",
        description="Whether you are a self-employed farmer, fisherman, or merchant seaman and at least two-thirds of your gross income is from those employments."
    )
    return value(
        is_qualifying,
        evidence=[
            embedded("Qualifying Farmer, Fisherman, or"),
            embedded("Merchant Seaman"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0024",
                "Check this box if you are a self-employed farmer,\n\nfisherman, or merchant seaman and at least two-thirds\nof your gross income is from those employments."
            ),
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_34",
    type="money",
    mode="user_entry"
)
def federal_earned_income_credit_claimed_amount(context):
    eic_amount = fact(
        context,
        "federal_earned_income_credit_amount",
        type="money",
        label="Earned Income Credit claimed on federal return",
        description="Amount of Earned Income Tax Credit claimed on your 2025 federal income tax return."
    )
    return value(
        eic_amount,
        evidence=[
            embedded("EIC Claimed on federal return"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0024",
                "If you claimed an Earned Income Tax Credit on your 2025\n\nfederal return, enter the amount claimed."
            ),
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_35",
    type="choice",
    mode="user_entry",
)
def form_763_filing_status(context):
    status = choice(
        context,
        "filing_status",
        label="Filing Status",
        description="Select your Virginia nonresident filing status.",
        options={
            "single": "1 = Single",
            "married_filing_jointly": "2 = Married, Filing Joint Return - both must have Virginia income",
            "married_spouse_no_income": "3 = Married, Spouse Has No Income From Any Source",
            "married_filing_separately": "4 = Married, Filing Separate Returns",
        },
    )
    form_source = embedded("Filing Status Enter Filing Status Code in box below.")
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "Enter the correct number in the box to identify your filing\nstatus.",
    )
    if status == "single":
        return value(text("1"), evidence=[form_source, instr_source])
    if status == "married_filing_jointly":
        return value(text("2"), evidence=[form_source, instr_source])
    if status == "married_spouse_no_income":
        return value(text("3"), evidence=[form_source, instr_source])
    if status == "married_filing_separately":
        return value(text("4"), evidence=[form_source, instr_source])
    return no_value(evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_36",
    type="boolean",
    mode="user_entry",
)
def federal_head_of_household(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    form_source = embedded("1 = Single. Federal head of household? YES")
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "If you claimed the Head of Household filing status\non your fed\u00aderal return, check the \u201cSingle\u201d filing status box\nand the \u201cHead of Household\u201d box.",
    )
    if filing_status not in ("1", "single"):
        return no_value(evidence=[form_source, instr_source])
    is_hoh = fact(
        context,
        "federal_head_of_household",
        type="boolean",
        label="Federal head of household? (Filing Status 1 only)",
        description="Check if you claimed the Head of Household filing status on your federal return.",
    )
    return value(is_hoh, evidence=[form_source, instr_source])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_37",
    type="text",
    mode="user_entry",
)
def spouse_name_filing_status_3_or_4(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    form_source_1 = embedded(
        "If Filing Status 3 or 4, enter spouse's SSN in the Spouse's Social Security Number"
    )
    form_source_2 = embedded(
        "box at top of form and enter Spouse\u2019s Name___________________________________"
    )
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "If claiming Filing Status 3 or Filing Status 4, enter your\nspouse\u2019s name on the line provided in the Filing Status\nsection and your spouse\u2019s Social Security Number in the\nname and address section of the return.",
    )
    if filing_status not in (
        "3",
        "4",
        "married_spouse_no_income",
        "married_filing_separately",
    ):
        return no_value(evidence=[form_source_1, form_source_2, instr_source])
    spouse_name = fact(
        context,
        "spouse_name_filing_status_3_or_4",
        type="text",
        label="Spouse's name (Filing Status 3 or 4)",
        description="Enter your spouse's name if claiming Filing Status 3 or Filing Status 4.",
    )
    return value(spouse_name, evidence=[form_source_1, form_source_2, instr_source])


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_38",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_spouse_count",
)
def personal_exemptions_spouse_count(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    form_source_1 = embedded("Spouse if")
    form_source_2 = embedded("Filing Status")
    form_source_3 = embedded("2 or 3")
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "When using Filing Status 2 or 3 on Form 763, your spouse\u2019s\nexemption is in\u00adcluded in the \u201cSpouse\u201d column. Do not claim\nyour spouse as a dependent.",
    )
    if filing_status in ("2", "3", "married_filing_jointly", "married_spouse_no_income"):
        return value(
            whole_number(1),
            evidence=[form_source_1, form_source_2, form_source_3, instr_source],
        )
    return no_value(
        evidence=[form_source_1, form_source_2, form_source_3, instr_source]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_39",
    type="whole_number",
    mode="user_entry",
)
def personal_exemptions_dependents_count(context):
    dependents = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Number of dependent exemptions",
        description="Number of dependent exemptions allowed (generally the same as allowed on your federal return).",
    )
    return value(
        dependents,
        evidence=[
            embedded("Dependents"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0026",
                "Generally, you may claim the same number of dependent\nexemptions allowed on your federal re\u00adturn.",
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_40",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_section_1_total",
)
def personal_exemptions_section_1_total(context):
    spouse_count = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_38",
        type="whole_number",
        blank="zero",
    )
    dependents_count = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_39",
        type="whole_number",
        blank="zero",
    )
    total = whole_number(1) + spouse_count + dependents_count
    return value(
        total,
        evidence=[
            embedded("Total Section 1"),
            embedded("1\n+"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0026",
                "The first exemption box has been completed for you.",
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0026",
                "Multiply the sum of the exemptions claimed in the \u201cYou\u201d and\n\u201cDependents\u201d boxes by $930.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_41",
    type="money",
    mode="calculated",
    provides="personal_exemptions_section_1_amount",
)
def personal_exemptions_section_1_amount(context):
    total_section_1 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_40",
        type="whole_number",
    )
    form_source = embedded("X $930 =")
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0026",
        "Multiply the sum of the exemptions claimed in the \u201cYou\u201d and\n\u201cDependents\u201d boxes by $930.",
    )
    if total_section_1 is None:
        return no_value(evidence=[form_source, instr_source])
    return value(
        total_section_1 * dollars(930),
        evidence=[form_source, instr_source],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_42",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_taxpayer_65_or_over_count",
)
def personal_exemptions_taxpayer_65_or_over_count(context):
    birth_month = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_13",
        type="text",
    )
    birth_day = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_14",
        type="text",
    )
    birth_year = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_15",
        type="text",
    )
    form_source = embedded("You 65\nor over")
    age_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0026",
        "For the 2025 taxable year, taxpayers born on or before\nJanuary 1, 1961, may qualify to claim an age deduction based\non their birth date, filing status and income.",
    )
    credit_source_1 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "These credits may not be claimed if you, your spouse,\nor any dependent claims any of the following:",
    )
    credit_source_2 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "\u2022 Exemption for taxpayers who are blind or age 65 and\nover",
    )
    if birth_year is None or birth_year == "":
        return no_value(evidence=[form_source, age_source])
    born_on_or_before_cutoff = birth_year < "1961" or (
        birth_year == "1961"
        and birth_month in ("01", "1")
        and birth_day in ("01", "1")
    )
    if not born_on_or_before_cutoff:
        return no_value(evidence=[form_source, age_source])
    decline_for_credit = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age 65 or over and blind exemptions to claim Credit for Low-Income Individuals or Virginia EIC?",
        description="Elect to forgo the age 65 or over and blind exemptions (and age deduction) in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline_for_credit:
        return no_value(
            evidence=[form_source, age_source, credit_source_1, credit_source_2]
        )
    return value(
        whole_number(1),
        evidence=[form_source, age_source, credit_source_1, credit_source_2],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_43",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_spouse_65_or_over_count",
)
def personal_exemptions_spouse_65_or_over_count(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    form_source_1 = embedded("Spouse 65")
    form_source_2 = embedded("or over")
    status_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "When using Filing Status 2 or 3 on Form 763, your spouse\u2019s\nexemption is in\u00adcluded in the \u201cSpouse\u201d column. Do not claim\nyour spouse as a dependent.",
    )
    age_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0026",
        "For the 2025 taxable year, taxpayers born on or before\nJanuary 1, 1961, may qualify to claim an age deduction based\non their birth date, filing status and income.",
    )
    credit_source_1 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "These credits may not be claimed if you, your spouse,\nor any dependent claims any of the following:",
    )
    credit_source_2 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "\u2022 Exemption for taxpayers who are blind or age 65 and\nover",
    )
    if filing_status not in (
        "2",
        "3",
        "married_filing_jointly",
        "married_spouse_no_income",
    ):
        return no_value(
            evidence=[form_source_1, form_source_2, status_source]
        )
    spouse_birth_month = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_16",
        type="text",
    )
    spouse_birth_day = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_17",
        type="text",
    )
    spouse_birth_year = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_18",
        type="text",
    )
    if spouse_birth_year is None or spouse_birth_year == "":
        return no_value(
            evidence=[form_source_1, form_source_2, status_source, age_source]
        )
    born_on_or_before_cutoff = spouse_birth_year < "1961" or (
        spouse_birth_year == "1961"
        and spouse_birth_month in ("01", "1")
        and spouse_birth_day in ("01", "1")
    )
    if not born_on_or_before_cutoff:
        return no_value(
            evidence=[form_source_1, form_source_2, status_source, age_source]
        )
    decline_for_credit = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age 65 or over and blind exemptions to claim Credit for Low-Income Individuals or Virginia EIC?",
        description="Elect to forgo the age 65 or over and blind exemptions (and age deduction) in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline_for_credit:
        return no_value(
            evidence=[
                form_source_1,
                form_source_2,
                status_source,
                age_source,
                credit_source_1,
                credit_source_2,
            ]
        )
    return value(
        whole_number(1),
        evidence=[
            form_source_1,
            form_source_2,
            status_source,
            age_source,
            credit_source_1,
            credit_source_2,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_44",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_taxpayer_blind_count",
)
def personal_exemptions_taxpayer_blind_count(context):
    form_source = embedded("You\nBlind")
    blind_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0026",
        "To qualify for the additional personal exemption for the blind,\nyou must have been consid\u00adered blind for federal income tax\npurposes.",
    )
    credit_source_1 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "These credits may not be claimed if you, your spouse,\nor any dependent claims any of the following:",
    )
    credit_source_2 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "\u2022 Exemption for taxpayers who are blind or age 65 and\nover",
    )
    is_blind = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Were you considered blind for federal income tax purposes?",
        description="Indicate whether you were considered blind for federal income tax purposes.",
    )
    if not is_blind:
        return no_value(evidence=[form_source, blind_source])
    decline_for_credit = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age 65 or over and blind exemptions to claim Credit for Low-Income Individuals or Virginia EIC?",
        description="Elect to forgo the age 65 or over and blind exemptions (and age deduction) in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline_for_credit:
        return no_value(
            evidence=[
                form_source,
                blind_source,
                credit_source_1,
                credit_source_2,
            ]
        )
    return value(
        whole_number(1),
        evidence=[
            form_source,
            blind_source,
            credit_source_1,
            credit_source_2,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_45",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_spouse_blind_count",
)
def personal_exemptions_spouse_blind_count(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    form_source_1 = embedded("Spouse")
    form_source_2 = embedded("Blind")
    status_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "When using Filing Status 2 or 3 on Form 763, your spouse\u2019s\nexemption is in\u00adcluded in the \u201cSpouse\u201d column. Do not claim\nyour spouse as a dependent.",
    )
    blind_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0026",
        "To qualify for the additional personal exemption for the blind,\nyou must have been consid\u00adered blind for federal income tax\npurposes.",
    )
    credit_source_1 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "These credits may not be claimed if you, your spouse,\nor any dependent claims any of the following:",
    )
    credit_source_2 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "\u2022 Exemption for taxpayers who are blind or age 65 and\nover",
    )
    if filing_status not in (
        "2",
        "3",
        "married_filing_jointly",
        "married_spouse_no_income",
    ):
        return no_value(
            evidence=[form_source_1, form_source_2, status_source]
        )
    spouse_blind = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Was your spouse considered blind for federal income tax purposes?",
        description="Indicate whether your spouse was considered blind for federal income tax purposes.",
    )
    if not spouse_blind:
        return no_value(
            evidence=[form_source_1, form_source_2, status_source, blind_source]
        )
    decline_for_credit = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age 65 or over and blind exemptions to claim Credit for Low-Income Individuals or Virginia EIC?",
        description="Elect to forgo the age 65 or over and blind exemptions (and age deduction) in order to claim the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline_for_credit:
        return no_value(
            evidence=[
                form_source_1,
                form_source_2,
                status_source,
                blind_source,
                credit_source_1,
                credit_source_2,
            ]
        )
    return value(
        whole_number(1),
        evidence=[
            form_source_1,
            form_source_2,
            status_source,
            blind_source,
            credit_source_1,
            credit_source_2,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_46",
    type="whole_number",
    mode="calculated",
    provides="personal_exemptions_section_2_total",
)
def personal_exemptions_section_2_total(context):
    you_65_over = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_42",
        type="whole_number",
        blank="zero",
    )
    spouse_65_over = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_43",
        type="whole_number",
        blank="zero",
    )
    you_blind = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_44",
        type="whole_number",
        blank="zero",
    )
    spouse_blind = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_45",
        type="whole_number",
        blank="zero",
    )
    total = you_65_over + spouse_65_over + you_blind + spouse_blind
    return value(
        total,
        evidence=[
            embedded("Total Section 2"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0026",
                "Multiply the sum of exemptions claimed for \u201c65 or over\u201d and\n\u201cBlind\u201d by $800.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_47",
    type="money",
    mode="calculated",
    provides="personal_exemptions_section_2_amount",
)
def personal_exemptions_section_2_amount(context):
    total_section_2 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_46",
        type="whole_number",
    )
    form_source = embedded("X $800 =")
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0026",
        "Multiply the sum of exemptions claimed for \u201c65 or over\u201d and\n\u201cBlind\u201d by $800.",
    )
    if total_section_2 is None:
        return no_value(evidence=[form_source, instr_source])
    return value(
        total_section_2 * dollars(800),
        evidence=[form_source, instr_source],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_48",
    type="money",
    mode="user_entry",
)
def line_1_federal_adjusted_gross_income(context):
    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income",
        description="Adjusted Gross Income from your federal income tax return (not federal taxable income).",
    )
    return value(
        fagi,
        evidence=[
            embedded(
                "Adjusted Gross Income from federal return - Not federal taxable income......................................................................1"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0028",
                "Enter the total amount of your federal adjusted gross income\nfrom your federal income tax return. Do not enter your\nfederal taxable income.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_49",
    type="money",
    mode="copied",
)
def line_2_additions_from_schedule_763_adj(context):
    additions = semantic_value(context, "total_additions", type="money")
    form_source = embedded(
        "Additions from Schedule 763 ADJ, Line 3.......................................................................................................................2"
    )
    instr_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0029",
        "Complete Schedule 763 ADJ, Lines 1 through 3 and enter\nthe amount from Line 3.",
    )
    if additions is None:
        return no_value(evidence=[form_source, instr_source])
    return value(additions, evidence=[form_source, instr_source])

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_50",
    type="money",
    mode="calculated",
    provides="adjusted_gross_income_plus_additions"
)
def adjusted_gross_income_plus_additions(context):
    line_1 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_48",
        type="money"
    )
    line_2 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_49",
        type="money",
        blank="zero"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0030",
        "Add Lines 1 and 2 and enter the total."
    )
    if line_1 is None:
        return no_value(evidence=[evidence_source])
    return value(line_1 + line_2, evidence=[evidence_source])

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_51",
    type="money",
    mode="calculated",
    provides="nonresident_age_deduction_taxpayer",
)
def nonresident_age_deduction_taxpayer(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    tp_month = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_13",
        type="text",
    )
    tp_day = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_14",
        type="text",
    )
    tp_year = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_15",
        type="text",
    )

    form_source = embedded("Enter Birth Dates above. Enter Your Age Deduction on Line 4a")
    elig_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "For 2025, taxpayers born on or before January 1,1961\nmay qualify to claim an age deduction based on birth date,\nfiling status and income. A taxpayer who qualifies to claim\nan age deduction may NOT also claim a disability income\nsubtraction, Credit for Low-Income Individuals, or Virginia\nEarned Income Credit.",
    )
    benefit_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "For married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if one spouse claimed a\nCredit for Low-Income Individuals or Virginia earned income\ncredit, even if filing separate returns. Claim the deduction or\nsubtraction that gives you the greatest tax benefit.",
    )
    non_income_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "Your age deduction is not income based. You may\nclaim an age deduction of $12,000. If you are married,\neach spouse born on or before January 1, 1939, may\nclaim a $12,000 age deduction.",
    )
    ws_line_1_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If one spouse is eligible to claim an income based age\ndeduction: Enter 1.\n• If both spouses are eligible to claim an income based age\ndeduction, and both spouses are filing Virginia returns, regardless\nof whether filing jointly or separately: Enter 2.",
    )
    ws_afagi_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "Subtract Line 7 from Line 6 and enter the difference. This is your AFAGI.",
    )
    ws_limit_single_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "A. Filing Status 1, Single: Enter $50,000.",
    )
    ws_limit_married_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "B. All Married Taxpayers: Enter $75,000.",
    )
    ws_below_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If Line 8 is less than Line 9, your AFAGI is below the threshold.\nA. Filing Status 1, Single:\nEnter $12,000 here and on your return.\nB. All Married Taxpayers:\nEnter $12,000 for each spouse claiming an income based age\ndeduction here and on your return.",
    )
    ws_line_11_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If Line 8 is greater than Line 9, subtract Line 9 from Line 8 and enter the difference.",
    )
    ws_line_12_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "Multiply Line 1 by $12,000 and enter the result.",
    )
    ws_line_13_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "YOU DO NOT QUALIFY FOR AN AGE DEDUCTION.",
    )
    ws_line_14_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If Line 12 is greater than Line 11, subtract Line 11 from Line 12 and enter the difference.",
    )
    ws_line_15_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "DIVIDE LINE 14 BY 2",
    )
    round_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0027",
        "all amount entries on your return must\nbe rounded to the nearest dollar.",
    )

    if filing_status is None or not tp_year or not tp_month or not tp_day:
        return no_value(evidence=[form_source, elig_source])

    tp_born_on_or_before_1939 = (
        tp_year < "1939"
        or (tp_year == "1939" and tp_month in ("1", "01") and tp_day in ("1", "01"))
    )
    tp_born_on_or_before_1961 = (
        tp_year < "1961"
        or (tp_year == "1961" and tp_month in ("1", "01") and tp_day in ("1", "01"))
    )

    if not tp_born_on_or_before_1961:
        return no_value(evidence=[form_source, elig_source])

    decline_for_credit = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction to claim Credit for Low-Income Individuals or Virginia Earned Income Credit?",
        description="Elect to decline the age deduction if you or your spouse are claiming the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline_for_credit:
        return no_value(evidence=[form_source, elig_source, benefit_source])

    is_single = filing_status in ("1", "single")
    is_mfj = filing_status in ("2", "married_filing_jointly")
    is_status_3 = filing_status in ("3", "married_spouse_no_income")
    is_mfs = filing_status in ("4", "married_filing_separately")

    if not (is_single or is_mfj or is_status_3 or is_mfs):
        return no_value(evidence=[form_source, elig_source])

    if is_single:
        limit_source = ws_limit_single_source
    else:
        limit_source = ws_limit_married_source

    if tp_born_on_or_before_1939:
        tentative_age_deduction = dollars(12000)
        branch = "non_income"
    else:
        line_1_fagi = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_48",
            type="money",
        )
        if line_1_fagi is None:
            return no_value(evidence=[form_source, elig_source, ws_afagi_source])

        sp_month = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_16",
            type="text",
        )
        sp_day = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_17",
            type="text",
        )
        sp_year = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_18",
            type="text",
        )
        sp_income_based = False
        if sp_year and sp_month and sp_day:
            sp_born_on_or_before_1939 = (
                sp_year < "1939"
                or (sp_year == "1939" and sp_month in ("1", "01") and sp_day in ("1", "01"))
            )
            sp_born_on_or_before_1961 = (
                sp_year < "1961"
                or (sp_year == "1961" and sp_month in ("1", "01") and sp_day in ("1", "01"))
            )
            sp_income_based = sp_born_on_or_before_1961 and not sp_born_on_or_before_1939

        if is_single:
            ws_line_1 = whole_number(1)
        elif is_mfj:
            ws_line_1 = whole_number(2) if sp_income_based else whole_number(1)
        elif is_status_3:
            ws_line_1 = whole_number(1)
        else:
            if sp_income_based:
                spouse_files_va = fact(
                    context,
                    "spouse_files_virginia_return",
                    type="boolean",
                    label="Is your spouse filing a Virginia return?",
                )
                ws_line_1 = whole_number(2) if spouse_files_va else whole_number(1)
            else:
                ws_line_1 = whole_number(1)

        conf_add = fact(
            context,
            "additions.conformity_addition",
            type="money",
            label="Conformity addition",
            description="Conformity addition from Schedule 763 ADJ, Line 2a, if applicable.",
        )
        if conf_add is None:
            conf_add = dollars(0)

        conf_sub = fact(
            context,
            "subtractions.conformity_subtraction",
            type="money",
            label="Conformity subtraction",
            description="Conformity subtraction from Schedule 763 ADJ, Line 6a, if applicable.",
        )
        if conf_sub is None:
            conf_sub = dollars(0)

        ss_benefits = fact(
            context,
            "social_security_and_tier_1_railroad_retirement_benefits",
            type="money",
            label="Taxable Social Security and Tier 1 Railroad Retirement benefits",
            description="Social Security Act and equivalent Tier 1 Railroad Retirement Act benefits reported on your federal return.",
        )
        if ss_benefits is None:
            ss_benefits = dollars(0)

        if is_mfs:
            sp_fagi = fact(
                context,
                "spouse_separate_federal_adjusted_gross_income",
                type="money",
                label="Spouse's federal adjusted gross income (separate return)",
            )
            if sp_fagi is None:
                sp_fagi = dollars(0)

            sp_conf_add = fact(
                context,
                "spouse_separate_conformity_addition",
                type="money",
                label="Spouse's conformity addition (separate return)",
            )
            if sp_conf_add is None:
                sp_conf_add = dollars(0)

            sp_conf_sub = fact(
                context,
                "spouse_separate_conformity_subtraction",
                type="money",
                label="Spouse's conformity subtraction (separate return)",
            )
            if sp_conf_sub is None:
                sp_conf_sub = dollars(0)

            sp_ss_benefits = fact(
                context,
                "spouse_separate_taxable_social_security_and_tier_1_railroad_benefits",
                type="money",
                label="Spouse's taxable Social Security and Tier 1 Railroad Retirement benefits (separate return)",
            )
            if sp_ss_benefits is None:
                sp_ss_benefits = dollars(0)

            ws_line_2 = line_1_fagi + sp_fagi
            ws_line_3 = conf_add + sp_conf_add
            ws_line_5 = conf_sub + sp_conf_sub
            ws_line_7 = ss_benefits + sp_ss_benefits
        else:
            ws_line_2 = line_1_fagi
            ws_line_3 = conf_add
            ws_line_5 = conf_sub
            ws_line_7 = ss_benefits

        ws_line_4 = ws_line_2 + ws_line_3
        ws_line_6 = ws_line_4 - ws_line_5
        ws_line_8 = ws_line_6 - ws_line_7

        if is_single:
            ws_line_9 = dollars(50000)
        else:
            ws_line_9 = dollars(75000)

        if ws_line_8 <= ws_line_9:
            tentative_age_deduction = dollars(12000)
            branch = "below"
        else:
            ws_line_11 = ws_line_8 - ws_line_9
            ws_line_12 = ws_line_1 * dollars(12000)
            if ws_line_11 >= ws_line_12:
                return no_value(
                    evidence=[
                        form_source,
                        ws_line_1_source,
                        ws_afagi_source,
                        limit_source,
                        ws_line_11_source,
                        ws_line_12_source,
                        ws_line_13_source,
                    ]
                )
            ws_line_14 = ws_line_12 - ws_line_11
            if ws_line_1 == 2:
                tentative_age_deduction = round_dollars(ws_line_14 / 2)
                branch = "split"
            else:
                tentative_age_deduction = round_dollars(ws_line_14)
                branch = "single_ws"

    if tentative_age_deduction <= dollars(0):
        return no_value(evidence=[form_source, ws_line_13_source, round_source])

    tp_disability_wages = fact(
        context,
        "subtractions.federal_disability_income_wages_taxpayer",
        type="money",
        label="Your disability income reported as wages on your federal return",
    )
    if tp_disability_wages is not None and tp_disability_wages > tentative_age_deduction:
        return no_value(evidence=[form_source, elig_source, benefit_source])

    if branch == "non_income":
        return value(
            tentative_age_deduction,
            evidence=[form_source, non_income_source, benefit_source],
        )
    if branch == "below":
        return value(
            tentative_age_deduction,
            evidence=[
                form_source,
                ws_line_1_source,
                ws_afagi_source,
                limit_source,
                ws_below_source,
                benefit_source,
            ],
        )
    if branch == "split":
        return value(
            tentative_age_deduction,
            evidence=[
                form_source,
                ws_line_1_source,
                ws_afagi_source,
                limit_source,
                ws_line_11_source,
                ws_line_12_source,
                ws_line_14_source,
                ws_line_15_source,
                round_source,
                benefit_source,
            ],
        )
    return value(
        tentative_age_deduction,
        evidence=[
            form_source,
            ws_line_1_source,
            ws_afagi_source,
            limit_source,
            ws_line_11_source,
            ws_line_12_source,
            ws_line_14_source,
            round_source,
            benefit_source,
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_52",
    type="money",
    mode="calculated",
    provides="nonresident_age_deduction_spouse",
)
def nonresident_age_deduction_spouse(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    sp_month = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_16",
        type="text",
    )
    sp_day = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_17",
        type="text",
    )
    sp_year = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_18",
        type="text",
    )

    form_source = embedded("and Your Spouse's Age Deduction on Line 4b")
    mfj_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "Married, Filing Joint Return (Filing Status 2)\nBOTH spouses must have Virginia source income.",
    )
    elig_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "For 2025, taxpayers born on or before January 1,1961\nmay qualify to claim an age deduction based on birth date,\nfiling status and income. A taxpayer who qualifies to claim\nan age deduction may NOT also claim a disability income\nsubtraction, Credit for Low-Income Individuals, or Virginia\nEarned Income Credit.",
    )
    benefit_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "For married taxpayers, each eligible spouse may take either\nan age deduction or a disability income subtraction. Neither\nspouse may claim an age deduction if one spouse claimed a\nCredit for Low-Income Individuals or Virginia earned income\ncredit, even if filing separate returns. Claim the deduction or\nsubtraction that gives you the greatest tax benefit.",
    )
    non_income_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0031",
        "Your age deduction is not income based. You may\nclaim an age deduction of $12,000. If you are married,\neach spouse born on or before January 1, 1939, may\nclaim a $12,000 age deduction.",
    )
    ws_line_1_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If one spouse is eligible to claim an income based age\ndeduction: Enter 1.\n• If both spouses are eligible to claim an income based age\ndeduction, and both spouses are filing Virginia returns, regardless\nof whether filing jointly or separately: Enter 2.",
    )
    ws_afagi_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "Subtract Line 7 from Line 6 and enter the difference. This is your AFAGI.",
    )
    ws_limit_married_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "B. All Married Taxpayers: Enter $75,000.",
    )
    ws_below_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If Line 8 is less than Line 9, your AFAGI is below the threshold.\nA. Filing Status 1, Single:\nEnter $12,000 here and on your return.\nB. All Married Taxpayers:\nEnter $12,000 for each spouse claiming an income based age\ndeduction here and on your return.",
    )
    ws_line_11_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If Line 8 is greater than Line 9, subtract Line 9 from Line 8 and enter the difference.",
    )
    ws_line_12_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "Multiply Line 1 by $12,000 and enter the result.",
    )
    ws_line_13_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "YOU DO NOT QUALIFY FOR AN AGE DEDUCTION.",
    )
    ws_line_14_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "If Line 12 is greater than Line 11, subtract Line 11 from Line 12 and enter the difference.",
    )
    ws_line_15_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0032",
        "DIVIDE LINE 14 BY 2",
    )
    round_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0027",
        "all amount entries on your return must\nbe rounded to the nearest dollar.",
    )

    if filing_status not in ("2", "married_filing_jointly"):
        return no_value(evidence=[form_source, mfj_source])

    if not sp_year or not sp_month or not sp_day:
        return no_value(evidence=[form_source, elig_source])

    sp_born_on_or_before_1939 = (
        sp_year < "1939"
        or (sp_year == "1939" and sp_month in ("1", "01") and sp_day in ("1", "01"))
    )
    sp_born_on_or_before_1961 = (
        sp_year < "1961"
        or (sp_year == "1961" and sp_month in ("1", "01") and sp_day in ("1", "01"))
    )

    if not sp_born_on_or_before_1961:
        return no_value(evidence=[form_source, elig_source])

    decline_for_credit = election(
        context,
        "decline_age_deduction_for_low_income_or_eic",
        label="Decline age deduction to claim Credit for Low-Income Individuals or Virginia Earned Income Credit?",
        description="Elect to decline the age deduction if you or your spouse are claiming the Credit for Low-Income Individuals or Virginia Earned Income Credit.",
    )
    if decline_for_credit:
        return no_value(evidence=[form_source, elig_source, benefit_source])

    if sp_born_on_or_before_1939:
        tentative_age_deduction = dollars(12000)
        branch = "non_income"
    else:
        line_1_fagi = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_48",
            type="money",
        )
        if line_1_fagi is None:
            return no_value(evidence=[form_source, elig_source, ws_afagi_source])

        tp_month = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_13",
            type="text",
        )
        tp_day = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_14",
            type="text",
        )
        tp_year = field(
            context,
            "va.source_documents.2025_form_763.page_1.field_15",
            type="text",
        )
        tp_income_based = False
        if tp_year and tp_month and tp_day:
            tp_born_on_or_before_1939 = (
                tp_year < "1939"
                or (tp_year == "1939" and tp_month in ("1", "01") and tp_day in ("1", "01"))
            )
            tp_born_on_or_before_1961 = (
                tp_year < "1961"
                or (tp_year == "1961" and tp_month in ("1", "01") and tp_day in ("1", "01"))
            )
            tp_income_based = tp_born_on_or_before_1961 and not tp_born_on_or_before_1939

        ws_line_1 = whole_number(2) if tp_income_based else whole_number(1)

        conf_add = fact(
            context,
            "additions.conformity_addition",
            type="money",
            label="Conformity addition",
            description="Conformity addition from Schedule 763 ADJ, Line 2a, if applicable.",
        )
        if conf_add is None:
            conf_add = dollars(0)

        conf_sub = fact(
            context,
            "subtractions.conformity_subtraction",
            type="money",
            label="Conformity subtraction",
            description="Conformity subtraction from Schedule 763 ADJ, Line 6a, if applicable.",
        )
        if conf_sub is None:
            conf_sub = dollars(0)

        ss_benefits = fact(
            context,
            "social_security_and_tier_1_railroad_retirement_benefits",
            type="money",
            label="Taxable Social Security and Tier 1 Railroad Retirement benefits",
            description="Social Security Act and equivalent Tier 1 Railroad Retirement Act benefits reported on your federal return.",
        )
        if ss_benefits is None:
            ss_benefits = dollars(0)

        ws_line_4 = line_1_fagi + conf_add
        ws_line_6 = ws_line_4 - conf_sub
        ws_line_8 = ws_line_6 - ss_benefits
        ws_line_9 = dollars(75000)

        if ws_line_8 <= ws_line_9:
            tentative_age_deduction = dollars(12000)
            branch = "below"
        else:
            ws_line_11 = ws_line_8 - ws_line_9
            ws_line_12 = ws_line_1 * dollars(12000)
            if ws_line_11 >= ws_line_12:
                return no_value(
                    evidence=[
                        form_source,
                        ws_line_1_source,
                        ws_afagi_source,
                        ws_limit_married_source,
                        ws_line_11_source,
                        ws_line_12_source,
                        ws_line_13_source,
                    ]
                )
            ws_line_14 = ws_line_12 - ws_line_11
            if ws_line_1 == 2:
                tentative_age_deduction = round_dollars(ws_line_14 / 2)
                branch = "split"
            else:
                tentative_age_deduction = round_dollars(ws_line_14)
                branch = "single_ws"

    if tentative_age_deduction <= dollars(0):
        return no_value(evidence=[form_source, ws_line_13_source, round_source])

    sp_disability_wages = fact(
        context,
        "subtractions.federal_disability_income_wages_spouse",
        type="money",
        label="Spouse's disability income reported as wages on your federal return",
    )
    if sp_disability_wages is not None and sp_disability_wages > tentative_age_deduction:
        return no_value(evidence=[form_source, elig_source, benefit_source])

    if branch == "non_income":
        return value(
            tentative_age_deduction,
            evidence=[form_source, non_income_source, benefit_source],
        )
    if branch == "below":
        return value(
            tentative_age_deduction,
            evidence=[
                form_source,
                ws_line_1_source,
                ws_afagi_source,
                ws_limit_married_source,
                ws_below_source,
                benefit_source,
            ],
        )
    if branch == "split":
        return value(
            tentative_age_deduction,
            evidence=[
                form_source,
                ws_line_1_source,
                ws_afagi_source,
                ws_limit_married_source,
                ws_line_11_source,
                ws_line_12_source,
                ws_line_14_source,
                ws_line_15_source,
                round_source,
                benefit_source,
            ],
        )
    return value(
        tentative_age_deduction,
        evidence=[
            form_source,
            ws_line_1_source,
            ws_afagi_source,
            ws_limit_married_source,
            ws_line_11_source,
            ws_line_12_source,
            ws_line_14_source,
            round_source,
            benefit_source,
        ],
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_53",
    type="money",
    mode="user_entry"
)
def social_security_and_tier_1_railroad_retirement_benefits(context):
    amount = fact(
        context,
        "social_security_and_tier_1_railroad_retirement_benefits",
        type="money",
        label="5. Social Security Act and equivalent Tier 1 Railroad Retirement Act benefits reported on your federal return."
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Social Security Act and equivalent Tier 1 Railroad Retirement Act benefits reported on your federal return. ...............5"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0033",
                "This is the amount reported as taxable social\nsecurity benefits on your federal return."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_54",
    type="money",
    mode="user_entry"
)
def state_income_tax_refund_reported_federal(context):
    refund = fact(
        context,
        "state_income_tax_refund_reported_federal",
        type="money",
        label="6. State income tax refund or overpayment credit reported as income on your federal return."
    )
    return value(
        refund,
        evidence=[
            embedded(
                "State income tax refund or overpayment credit reported as income on your federal return...........................................6"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0034",
                "Enter the state income tax refund that you reported as\nincome on your federal return."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_55",
    type="money",
    mode="copied"
)
def subtractions_from_schedule_763_adj(context):
    subtractions = semantic_value(
        context,
        "total_subtractions",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0035",
        "Complete Schedule 763 ADJ, Lines 4 through 7, and enter\nthe amount from Line 7."
    )
    if subtractions is None:
        return no_value(
            evidence=[
                embedded(
                    "Subtractions from Schedule 763 ADJ, Line 7.................................................................................................7"
                ),
                evidence_source
            ]
        )
    return value(
        subtractions,
        evidence=[
            embedded(
                "Subtractions from Schedule 763 ADJ, Line 7.................................................................................................7"
            ),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_56",
    type="money",
    mode="calculated",
    provides="subtractions_and_deductions_total"
)
def subtractions_and_deductions_total(context):
    line_4a = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_51",
        type="money",
        blank="zero"
    )
    line_4b = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_52",
        type="money",
        blank="zero"
    )
    line_5 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_53",
        type="money",
        blank="zero"
    )
    line_6 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_54",
        type="money",
        blank="zero"
    )
    line_7 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_55",
        type="money",
        blank="zero"
    )
    total = line_4a + line_4b + line_5 + line_6 + line_7
    return value(
        total,
        evidence=[
            embedded(
                "Add Lines 4a, 4b, 5, 6, and 7........................................................................................................................................8"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0036",
                "Add Lines 4a, 4b, 5, 6, and 7 and enter the total."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_57",
    type="money",
    mode="calculated",
    provides="nonresident_virginia_adjusted_gross_income"
)
def nonresident_virginia_adjusted_gross_income(context):
    line_3 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_50",
        type="money"
    )
    line_8 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_56",
        type="money",
        blank="zero"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0037",
        "Subtract Line 8 from Line 3 and enter the result."
    )
    if line_3 is None:
        return no_value(evidence=[evidence_source])
    return value(
        line_3 - line_8,
        evidence=[
            embedded(
                "Virginia Adjusted Gross Income (VAGI). Subtract Line 8 from Line 3........................................................................9"
            ),
            evidence_source
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_58",
    type="money",
    mode="copied"
)
def itemized_deductions_from_virginia_schedule_a(context):
    itemized = semantic_value(
        context,
        "virginia_itemized_deductions",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0038",
        "If you\nclaimed itemized deductions, enter the amount from Line\n19 of the Virginia Schedule A and enclose this schedule\nwith your return."
    )
    if itemized is None:
        return no_value(
            evidence=[
                embedded("Itemized Deductions from Virginia Schedule A, if applicable. See instructions............................................................10"),
                evidence_source
            ]
        )
    return value(
        itemized,
        evidence=[
            embedded("Itemized Deductions from Virginia Schedule A, if applicable. See instructions............................................................10"),
            evidence_source
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_59",
    type="money",
    mode="calculated",
    provides="nonresident_standard_deduction",
)
def nonresident_standard_deduction(context):
    itemized = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_58",
        type="money",
    )
    form_source = embedded(
        "If you do not claim itemized deductions on Line 10, enter standard deduction. See instructions................................. 11"
    )
    std_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0039",
        "If you claimed the standard deduction on your federal return,\nyou must also claim the standard deduction on your Virginia\nreturn.",
    )
    table_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0039",
        "Enter the applicable standard deduction amount shown below\non Form 763, Line 11.",
    )
    dependent_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0039",
        "If you could be claimed as a dependent on the federal income\ntax return of another taxpayer, your allowable standard\ndeduction may not exceed the amount of your earned income.",
    )
    if itemized is not None:
        return no_value(evidence=[form_source, std_source])

    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    if filing_status in ("1", "single"):
        status_key = "single"
    elif filing_status in ("2", "married_filing_jointly"):
        status_key = "married_filing_jointly"
    elif filing_status in ("3", "married_spouse_no_income"):
        status_key = "married_spouse_no_income"
    elif filing_status in ("4", "married_filing_separately"):
        status_key = "married_filing_separately"
    else:
        return no_value(evidence=[form_source, table_source])

    amount = lookup(
        context,
        "va.form763.standard_deduction",
        keys=[status_key],
        type="money",
        column="standard_deduction",
    )
    if amount is None:
        return no_value(evidence=[form_source, table_source])

    is_dependent = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_32",
        type="boolean",
    )
    if is_dependent:
        earned = fact(
            context,
            "taxpayer_earned_income",
            type="money",
            label="Earned income",
            description="Your earned income for 2025, used to limit your standard deduction if you can be claimed as a dependent on another taxpayer's return.",
        )
        if earned is None:
            return no_value(evidence=[form_source, dependent_source])
        limited = max(dollars(0), min(earned, amount))
        return value(
            limited,
            evidence=[form_source, table_source, dependent_source],
        )

    return value(amount, evidence=[form_source, std_source, table_source])

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_60",
    type="money",
    mode="calculated",
    provides="personal_exemptions_total_amount"
)
def personal_exemptions_total_amount(context):
    sec_1 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_41",
        type="money",
        blank="zero"
    )
    sec_2 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_47",
        type="money",
        blank="zero"
    )
    total = sec_1 + sec_2
    return value(
        total,
        evidence=[
            embedded(
                "Exemption amount. Enter the total amount from the Exemption Sections 1 and 2 above............................................12"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0040",
                "Add the dollar amount from Exemption Section 1 to the dollar\namount from Exemption Section 2."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_61",
    type="money",
    mode="copied"
)
def deductions_from_schedule_763_adj(context):
    deductions = semantic_value(
        context,
        "total_deductions",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0041",
        "If you reported any deductions on Schedule 763 ADJ,\nenter the total amount from Line 9."
    )
    if deductions is None:
        return no_value(
            evidence=[
                embedded("Deductions from Schedule 763 ADJ, Line 9"),
                evidence_source
            ]
        )
    return value(
        deductions,
        evidence=[
            embedded("Deductions from Schedule 763 ADJ, Line 9"),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_62",
    type="money",
    mode="calculated",
    provides="deductions_and_exemptions_total"
)
def deductions_and_exemptions_total(context):
    line_10 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_58",
        type="money",
        blank="zero"
    )
    line_11 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_59",
        type="money",
        blank="zero"
    )
    line_12 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_60",
        type="money",
        blank="zero"
    )
    line_13 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_61",
        type="money",
        blank="zero"
    )
    total = line_10 + line_11 + line_12 + line_13
    return value(
        total,
        evidence=[
            embedded("Add Lines 10, 11, 12, and 13"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0042",
                "Add Lines 10, 11, 12, and 13 and enter the total."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_63",
    type="money",
    mode="calculated",
    provides="virginia_taxable_income_computed_as_resident"
)
def virginia_taxable_income_computed_as_resident(context):
    line_9 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_57",
        type="money"
    )
    line_14 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_62",
        type="money",
        blank="zero"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0043",
        "Subtract Line 14 from Line 9 and enter the result."
    )
    if line_9 is None:
        return no_value(evidence=[evidence_source])
    return value(
        max(dollars(0), line_9 - line_14),
        evidence=[
            embedded("Virginia Taxable Income computed as a resident. Subtract Line 14 from Line 9"),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_64",
    type="rate",
    mode="copied"
)
def nonresident_allocation_percentage_page_1(context):
    percentage = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_54",
        type="rate"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0044",
        "Complete the Nonresident Allocation Percentage Table\non Page 2 of Form 763, Lines 1 through 15 and enter the\npercentage from Line 15 on Line 16 of the Form 763."
    )
    if percentage is None:
        return no_value(
            evidence=[
                embedded("Percentage from Nonresident Allocation Section on Page 2 (Enter to one decimal place only)"),
                evidence_source
            ]
        )
    return value(
        percentage,
        evidence=[
            embedded("Percentage from Nonresident Allocation Section on Page 2 (Enter to one decimal place only)"),
            evidence_source
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_65",
    type="money",
    mode="calculated",
    provides="nonresident_taxable_income"
)
def nonresident_taxable_income(context):
    line_15 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_63",
        type="money"
    )
    line_16 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_64",
        type="rate"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0045",
        "Multiply the amount shown on Line 15 by the percentage\nshown on Line 16 and enter the result."
    )
    if line_15 is None or line_16 is None:
        return no_value(evidence=[evidence_source])
    return value(
        max(dollars(0), round_dollars(line_15 * line_16)),
        evidence=[
            embedded("Nonresident Taxable Income. (Multiply Line 15 by percentage on Line 16)"),
            evidence_source
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_66",
    type="money",
    mode="calculated",
    provides="nonresident_income_tax",
)
def nonresident_income_tax(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    vagi = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_57",
        type="money",
    )
    form_cite = embedded("Income Tax from Tax Table or Tax Rate Schedule")
    threshold_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0037",
        "You are not required to file an individual income tax return if:\n•\nyou are single (Filing Status 1) and Line 9 is less than\n$11,950;\n•\nyou are married, filing a joint return (Filing Status 2) and\nLine 9 is less than $23,900; or\n•\nyou are married and your spouse has no income from any\nsource (Filing Status 3) or you are married filing a separate\nreturn from your spouse (Filing Status 4) and Line 9 is less\nthan $11,950.",
    )
    below_threshold_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0037",
        "complete Lines 10 through 17 and enter “0” as your tax\non Line 18.",
    )
    threshold_zero_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0082",
        "If your Virginia Adjusted Gross Income is less than the filing threshold, do not use the rate schedule or tax table.\nEnter $0 as your tax instead. See the instructions.",
    )
    line_18_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0046",
        "Enter the tax from the Tax Table included in these instructions.\nIf Line 17 exceeds the maximum amount listed in the Tax\nTable, compute the tax using the Tax Rate Schedule.",
    )
    rate_schedule_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0082",
        "If your taxable income is $90,000, your tax is $720 + 5.75% of the amount over $17,000.\nThis equals $720 + (.0575 x $73,000) = $720 + $4,197.50 = $4,917.50 which should be rounded to $4,918.",
    )

    if vagi is not None:
        if filing_status in ("2", "married_filing_jointly"):
            if vagi < dollars(23900):
                return value(
                    dollars(0),
                    evidence=[
                        form_cite,
                        threshold_cite,
                        below_threshold_cite,
                        threshold_zero_cite,
                    ],
                )
        elif filing_status in (
            "1",
            "3",
            "4",
            "single",
            "married_spouse_no_income",
            "married_filing_separately",
        ):
            if vagi < dollars(11950):
                return value(
                    dollars(0),
                    evidence=[
                        form_cite,
                        threshold_cite,
                        below_threshold_cite,
                        threshold_zero_cite,
                    ],
                )

    line_17 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_65",
        type="money",
    )
    if line_17 is None:
        return no_value(evidence=[form_cite, line_18_cite])
    if line_17 <= dollars(0):
        return value(dollars(0), evidence=[form_cite, line_18_cite])

    table_tax = lookup(
        context,
        "va.form763.tax_table",
        keys=[line_17],
        type="money",
        column="tax",
    )
    if table_tax is not None:
        return value(table_tax, evidence=[form_cite, line_18_cite])

    base_tax = lookup(
        context,
        "va.form763.tax_rate_schedule",
        keys=[line_17],
        type="money",
        column="base_tax",
    )
    rate = lookup(
        context,
        "va.form763.tax_rate_schedule",
        keys=[line_17],
        type="rate",
        column="rate",
    )
    excess_over = lookup(
        context,
        "va.form763.tax_rate_schedule",
        keys=[line_17],
        type="money",
        column="excess_over",
    )
    if base_tax is None or rate is None or excess_over is None:
        return no_value(evidence=[form_cite, line_18_cite, rate_schedule_cite])

    tax = round_dollars(base_tax + rate * (line_17 - excess_over))
    return value(tax, evidence=[form_cite, line_18_cite, rate_schedule_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_1.field_67",
    type="money",
    mode="user_entry",
)
def taxpayer_virginia_tax_withheld_line_19a(context):
    withheld = fact(
        context,
        "taxpayer_virginia_tax_withheld",
        type="money",
        label="Your Virginia income tax withheld",
        description="Virginia income tax withheld shown on your Forms W-2, W-2G, 1099, or VK-1.",
    )
    return value(
        withheld,
        evidence=[
            embedded(
                "Your Virginia income tax withheld. Enclose Forms W-2, W-2G, 1099, and VK-1.......................................................19a"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0047",
                "Enter the amount shown as Virginia income tax withheld on\nForms W-2, W\u20112G, 1099, or VK-1. Each form must show\nVirginia as the state where the income tax was withheld.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_1",
    type="money",
    mode="user_entry",
)
def spouse_virginia_tax_withheld_line_19b(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    form_cite = embedded(
        "Spouse's Virginia income tax withheld. Enclose Forms W-2, W-2G, 1099, and VK-1................................................19b"
    )
    status_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0025",
        "Married, Filing Joint Return (Filing Status 2)\nBOTH spouses must have Virginia source income.",
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0048",
        "Enter the amount shown as Virginia income tax withheld on\nForms W-2, W\u20112G, 1099, or VK-1. Each form must show\nVirginia as the state where the income tax was withheld.",
    )
    if filing_status in ("2", "married_filing_jointly"):
        spouse_withheld = fact(
            context,
            "virginia_tax_withheld.spouse",
            type="money",
            label="Spouse's Virginia income tax withheld",
            description="Virginia income tax withheld shown on your spouse's Forms W-2, W-2G, 1099, or VK-1 (Filing Status 2 only).",
        )
        return value(spouse_withheld, evidence=[form_cite, status_cite, instr_cite])
    return no_value(evidence=[form_cite, status_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_2",
    type="money",
    mode="user_entry",
)
def estimated_tax_payments_line_20(context):
    payments = fact(
        context,
        "estimated_tax_payments",
        type="money",
        label="2025 Virginia estimated tax payments",
        description="Total 2025 Virginia estimated income tax payments made.",
    )
    return value(
        payments,
        evidence=[
            embedded(
                "2025 Estimated Tax Payments.....................................................................................................................................20"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0049",
                "Enter the amount of 2025 Virginia estimated income tax\npayments.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_3",
    type="money",
    mode="user_entry",
)
def prior_year_overpayment_credited_line_21(context):
    carryover = fact(
        context,
        "prior_year_overpayment_credited_to_estimated_tax",
        type="money",
        label="2024 overpayment credited to 2025 estimated tax",
        description="Estimated income tax carryover from your 2024 Virginia individual income tax return.",
    )
    return value(
        carryover,
        evidence=[
            embedded(
                "2024 overpayment credited to 2025 estimated tax.......................................................................................................21"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0050",
                "Enter any estimated income tax carryover from your 2024\nindividual income tax return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_4",
    type="money",
    mode="copied",
)
def extension_payment_form_760ip_line_22(context):
    extension_payment = semantic_value(context, "payment_amount", type="money")
    form_cite = embedded(
        "Extension Payment \u2013 submitted using Form 760IP......................................................................................................22"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0051",
        "Enter the total tentative tax payment made with Form 760IP.",
    )
    if extension_payment is None:
        extension_payment = fact(
            context,
            "extension_payments_paid",
            type="money",
            label="Extension Payment - submitted using Form 760IP",
        )
    if extension_payment is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(extension_payment, evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_5",
    type="money",
    mode="copied"
)
def credit_for_low_income_individuals_or_virginia_eic(context):
    credit = semantic_value(
        context,
        "low_income_credit.credit_amount",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0052",
        "Enter the credit\namount from Line 17 of Schedule 763 ADJ on Line 23 of\nForm 763."
    )
    if credit is None:
        return no_value(
            evidence=[
                embedded("Credit for Low-Income Individuals or Virginia Earned Income Credit from Schedule 763 ADJ, Line 17.......................23"),
                evidence_source
            ]
        )
    return value(
        credit,
        evidence=[
            embedded("Credit for Low-Income Individuals or Virginia Earned Income Credit from Schedule 763 ADJ, Line 17.......................23"),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_6",
    type="money",
    mode="copied"
)
def total_credits_from_schedule_osc(context):
    credit = semantic_value(
        context,
        "total_credit",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0053",
        "After you have completed Schedule OSC, enter the credit\namount from Schedule OSC on Line 24."
    )
    if credit is None:
        return no_value(
            evidence=[
                embedded("Total credits from Schedule OSC..................................................................................................................................24"),
                evidence_source
            ]
        )
    return value(
        credit,
        evidence=[
            embedded("Total credits from Schedule OSC..................................................................................................................................24"),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_7",
    type="money",
    mode="copied"
)
def credits_from_schedule_cr(context):
    credit = semantic_value(
        context,
        "total_current_year_credits",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0054",
        "Complete Schedule CR and enclose it with your return to\nclaim the following tax credits."
    )
    if credit is None:
        return no_value(
            evidence=[
                embedded("Credits from Schedule CR, Section 5, Line 1A............................................................................................................ 25"),
                evidence_source
            ]
        )
    return value(
        credit,
        evidence=[
            embedded("Credits from Schedule CR, Section 5, Line 1A............................................................................................................ 25"),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_8",
    type="money",
    mode="calculated",
    provides="form_763_total_payments_and_credits"
)
def total_payments_and_credits(context):
    line_19a = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_67",
        type="money",
        blank="zero"
    )
    line_19b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_1",
        type="money",
        blank="zero"
    )
    line_20 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_2",
        type="money",
        blank="zero"
    )
    line_21 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_3",
        type="money",
        blank="zero"
    )
    line_22 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_4",
        type="money",
        blank="zero"
    )
    line_23 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_5",
        type="money",
        blank="zero"
    )
    line_24 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_6",
        type="money",
        blank="zero"
    )
    line_25 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_7",
        type="money",
        blank="zero"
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
    return value(
        total,
        evidence=[
            embedded("Total payments and credits. Add Lines 19a through 25.........................................................................................26"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0055",
                "Add Lines 19a through 25 and enter the amount."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_9",
    type="money",
    mode="calculated",
    provides="income_tax_you_owe"
)
def income_tax_you_owe(context):
    line_18 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_66",
        type="money"
    )
    line_26 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_8",
        type="money",
        blank="zero"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0056",
        "If Line 18 is larger than Line 26, enter the difference."
    )
    evidence_form = embedded(
        "If Line 18 is larger than Line 26, enter the difference. This is the INCOME TAX YOU OWE........................................27"
    )

    if line_18 is None:
        return no_value(evidence=[evidence_source, evidence_form])

    if line_18 > line_26:
        return value(line_18 - line_26, evidence=[evidence_source, evidence_form])

    return no_value(evidence=[evidence_source, evidence_form])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_10",
    type="money",
    mode="calculated",
    provides="form_763_overpayment_amount",
)
def form_763_overpayment_amount(context):
    line_18 = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_66",
        type="money",
        blank="zero",
    )
    line_26 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_8",
        type="money",
        blank="zero",
    )
    form_cite = embedded(
        "If Line 26 is larger than Line 18, enter the difference. This is the OVERPAYMENT AMOUNT.....................................28"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0057",
        "If Line 26 is larger than Line 18, enter the difference.",
    )
    if line_26 > line_18:
        return value(line_26 - line_18, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_11",
    type="money",
    mode="user_entry",
)
def overpayment_credited_to_next_year_estimated_tax(context):
    line_28 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_10",
        type="money",
    )
    form_cite = embedded(
        "Amount of overpayment on Line 28 to be CREDITED TO 2026 ESTIMATED INCOME TAX..........................................29"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0058",
        "Enter the amount of the net overpayment amount from Line\n28 to be credited to 2026 estimated tax.",
    )
    if line_28 is None or line_28 <= dollars(0):
        return no_value(evidence=[form_cite, instr_cite])
    credit_amount = fact(
        context,
        "overpayment_credited_to_next_year_estimated_tax",
        type="money",
        label="Amount of overpayment to be credited to 2026 estimated income tax",
        description="Amount of the overpayment on Line 28 to be credited to 2026 estimated income tax.",
    )
    if credit_amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    clamped_amount = min(max(credit_amount, dollars(0)), line_28)
    return value(clamped_amount, evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_12",
    type="money",
    mode="copied",
)
def commonwealth_savers_contributions_line_30(context):
    contributions = semantic_value(
        context,
        "total_commonwealth_savers_contributions",
        type="money",
    )
    form_cite = embedded(
        "Commonwealth Savers (formerly Virginia529 and ABLE) Contributions from Schedule VAC, Section I, Line 6..........30"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0059",
        "If you would like to contribute some or all of your refund\nto one or more Commonwealth Savers accounts, enter the\namount from Schedule VAC, Part I, Section B, Line 6.",
    )
    if contributions is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(contributions, evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_13",
    type="money",
    mode="copied",
)
def other_voluntary_contributions_line_31(context):
    contributions = semantic_value(
        context,
        "total_voluntary_contributions",
        type="money",
    )
    form_cite = embedded(
        "Other Voluntary Contributions from Schedule VAC, Section II, Line 14........................................................................31"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0060",
        "If you contributed to one or more other voluntary contribution\norganizations listed in the income tax instructions, enter the\namount from Schedule VAC, Part II, Section D, Line 14.",
    )
    if contributions is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(contributions, evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_14",
    type="money",
    mode="copied"
)
def addition_to_tax_penalty_and_interest(context):
    total = semantic_value(
        context,
        "addition_to_tax_penalty_interest.total_addition_to_tax_penalty_interest",
        type="money"
    )
    evidence_source = instruction(
        "va.source_documents.2025_form_763_instructions.section_0061",
        "Enter the total adjustments from Schedule 763 ADJ, Line 21."
    )
    if total is None:
        return no_value(
            evidence=[
                embedded("32."),
                evidence_source
            ]
        )
    return value(
        total,
        evidence=[
            embedded("32."),
            evidence_source
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_15",
    type="boolean",
    mode="user_entry"
)
def form_760c_or_760f_enclosed(context):
    enclosed = fact(
        context,
        "form_760c_or_760f_enclosed",
        type="boolean",
        label="Enclose 760C or 760F and check here"
    )
    return value(
        enclosed,
        evidence=[
            embedded("or 760F and check here"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0061",
                "Enclose Form 760C or Form 760F (for Farmers, Fishermen\nor Merchant Seamen) even if you computed no addition\nto tax or if you are claiming one of the exceptions that\nvoids the addition to tax."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_16",
    type="money",
    mode="calculated",
    provides="consumer_sales_and_use_tax_due",
)
def consumer_sales_and_use_tax_due(context):
    form_cite = embedded(
        "Sales and Use Tax is due on Internet, mail order, and out-of-state purchases (Consumer\u2019s Use Tax)."
    )
    line_33_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0062",
        "Report any sales tax amount you\nowe on your return.",
    )
    table_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0063",
        "Use this to estimate the amount you owe for unpaid sales tax.",
    )
    table_limit_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0063",
        "$1,000",
    )
    worksheet_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0064",
        "Sales and Use Tax Worksheet\n\nA. General\nMerchandise\n\nB. Food and\n\nPersonal\n\nHygiene\nProducts\n\n5.3%, 6.0%,\n6.3% or 7%*\n\n1.0%\n1. Enter Taxable\nPurchases\n2. Multiply by sales\ntax rate\n3. Add Line 2,\nColumns A and B\n\nEnter the total on Form 763, Line 33.",
    )

    general_purchases = fact(
        context,
        "consumer_use_tax_general_purchases",
        type="money",
        label="Untaxed general merchandise purchases",
        description="Total 2025 purchases of general merchandise shipped or brought into Virginia on which no Virginia sales tax was paid.",
    )
    food_purchases = fact(
        context,
        "consumer_use_tax_food_purchases",
        type="money",
        label="Untaxed food and personal hygiene purchases",
        description="Total 2025 purchases of eligible food items and personal hygiene products shipped or brought into Virginia on which no Virginia sales tax was paid.",
    )

    general = (
        max(dollars(0), general_purchases)
        if general_purchases is not None
        else dollars(0)
    )
    food = (
        max(dollars(0), food_purchases)
        if food_purchases is not None
        else dollars(0)
    )
    total_purchases = general + food

    if total_purchases <= dollars(0):
        return no_value(evidence=[form_cite, line_33_cite])

    general_table_key = None
    general_rate = None
    if general > dollars(0):
        rate_choice = choice(
            context,
            "consumer_use_tax_general_rate",
            label="Virginia general sales and use tax rate for your locality",
            description="Select the general sales and use tax rate for the Virginia city or county where the merchandise was delivered.",
            options={
                "general_5_3_percent": "5.3% (All other Virginia cities and counties)",
                "general_6_percent": "6.0% (Northern Virginia, Hampton Roads, and Central Virginia regions)",
                "general_6_3_percent": "6.3% (Additional local option tax localities)",
                "general_7_percent": "7.0% (Historic Triangle region)",
            },
        )
        if rate_choice == "general_5_3_percent":
            general_table_key = "general_merchandise_5_3"
            general_rate = 0.053
        elif rate_choice == "general_6_percent":
            general_table_key = "general_merchandise_6_0"
            general_rate = 0.06
        elif rate_choice == "general_6_3_percent":
            general_table_key = "general_merchandise_6_3"
            general_rate = 0.063
        elif rate_choice == "general_7_percent":
            general_table_key = "general_merchandise_7_0"
            general_rate = 0.07
        else:
            return no_value(evidence=[form_cite, line_33_cite, worksheet_cite])

    if total_purchases < dollars(1000):
        if general > dollars(0):
            general_tax = lookup(
                context,
                "va.form763.sales_tax_estimation_table",
                keys=[general, general_table_key],
                type="money",
                column="estimated_sales_tax",
            )
            if general_tax is None:
                return no_value(
                    evidence=[form_cite, line_33_cite, table_cite, table_limit_cite]
                )
        else:
            general_tax = dollars(0)

        if food > dollars(0):
            food_tax = lookup(
                context,
                "va.form763.sales_tax_estimation_table",
                keys=[food, "food_personal_hygiene_1_0"],
                type="money",
                column="estimated_sales_tax",
            )
            if food_tax is None:
                return no_value(
                    evidence=[form_cite, line_33_cite, table_cite, table_limit_cite]
                )
        else:
            food_tax = dollars(0)

        total_tax = general_tax + food_tax
        if total_tax <= dollars(0):
            return no_value(
                evidence=[form_cite, line_33_cite, table_cite, table_limit_cite]
            )
        return value(
            total_tax,
            evidence=[form_cite, line_33_cite, table_cite, table_limit_cite],
        )

    general_tax = general * general_rate if general > dollars(0) else dollars(0)
    food_tax = food * 0.01 if food > dollars(0) else dollars(0)
    total_tax = round_dollars(general_tax + food_tax)
    if total_tax <= dollars(0):
        return no_value(
            evidence=[form_cite, line_33_cite, table_limit_cite, worksheet_cite]
        )
    return value(
        total_tax,
        evidence=[form_cite, line_33_cite, table_limit_cite, worksheet_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_17",
    type="boolean",
    mode="calculated",
    provides="no_sales_and_use_tax_due",
)
def no_sales_and_use_tax_due(context):
    sales_and_use_tax = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_16",
        type="money",
        blank="zero",
    )
    form_cite = embedded("Check here if no sales and use tax is due")
    instr_cite_1 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0062",
        "If you do not owe sales tax, check the\ncorresponding box on your form.",
    )
    instr_cite_2 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0064",
        "If you have no sales\nand use tax to report, you must check the box on Form 763,\nLine 33.",
    )
    return value(
        boolean(sales_and_use_tax <= dollars(0)),
        evidence=[form_cite, instr_cite_1, instr_cite_2],
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_18",
    type="money",
    mode="calculated",
    provides="other_taxes_penalties_and_contributions_total",
)
def other_taxes_penalties_and_contributions_total(context):
    line_29 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_30 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_32 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_33 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_16",
        type="money",
        blank="zero",
    )
    total = line_29 + line_30 + line_31 + line_32 + line_33
    return value(
        total,
        evidence=[
            embedded(
                "Add Lines 29 through 33............................................................................................................................................34"
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0065",
                "Add Lines 29 through 33 and enter the amount.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_19",
    type="money",
    mode="calculated",
    provides="nonresident_amount_you_owe",
)
def nonresident_amount_you_owe(context):
    line_27 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_28 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_34 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_18",
        type="money",
        blank="zero",
    )
    form_cite_1 = embedded(
        "If you owe tax on Line 27, add Lines 27 and 34 - OR - If you have an overpayment on Line 28 and"
    )
    form_cite_2 = embedded(
        "Line 34 is larger than Line 28, enter the difference. AMOUNT YOU OWE. Enclose payment or pay at"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0066",
        "IF YOU OWE TAX on Line 27, add Lines 27 and 34.\n\n\u2014 OR \u2014\nIf Line 28 is an OVERPAYMENT and Line 34 is LARGER\nTHAN Line 28, enter the difference. This is the amount you\nowe.",
    )
    if line_27 > dollars(0):
        return value(
            line_27 + line_34,
            evidence=[form_cite_1, form_cite_2, instr_cite],
        )
    if line_34 > line_28:
        return value(
            line_34 - line_28,
            evidence=[form_cite_1, form_cite_2, instr_cite],
        )
    return no_value(evidence=[form_cite_1, form_cite_2, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_20",
    type="boolean",
    mode="user_entry",
)
def paying_by_credit_or_debit_card(context):
    line_35 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_19",
        type="money",
    )
    form_cite = embedded(
        "Check here if paying by credit or debit card - See instructions....."
    )
    instr_cite_1 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0020",
        "fill in the check box on Line 35 of Form 763, indicating this type\nof payment.",
    )
    instr_cite_2 = instruction(
        "va.source_documents.2025_form_763_instructions.section_0067",
        "After you complete the transaction be sure to check the box\non Line 35 indicating that you have arranged for a credit or\ndebit card payment.",
    )
    if line_35 is None or line_35 <= dollars(0):
        return no_value(evidence=[form_cite, instr_cite_1, instr_cite_2])
    paying_by_card = fact(
        context,
        "paying_by_credit_or_debit_card",
        type="boolean",
        label="Paying by credit or debit card",
        description="Check if you have arranged to pay the amount you owe on Line 35 by credit or debit card.",
    )
    return value(paying_by_card, evidence=[form_cite, instr_cite_1, instr_cite_2])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_21",
    type="money",
    mode="calculated",
    provides="nonresident_refund_amount",
)
def nonresident_refund_amount(context):
    line_28 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_10",
        type="money",
    )
    line_34 = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_18",
        type="money",
        blank="zero",
    )
    form_cite = embedded(
        "If Line 28 is larger than Line 34, subtract Line 34 from Line 28. This is the amount to be REFUNDED TO YOU.................36"
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0068",
        "If Line 28 is larger than Line 34, subtract Line 34 from Line\n28 and enter the refund amount.",
    )
    if line_28 is not None and line_28 > line_34:
        return value(line_28 - line_34, evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_22",
    type="text",
    mode="copied",
)
def page_2_taxpayer_name(context):
    first_name = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_1",
        type="text",
    )
    middle_initial = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_2",
        type="text",
    )
    last_name = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_3",
        type="text",
    )
    suffix = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_4",
        type="text",
    )
    form_cite = embedded("Your Name")
    if not first_name and not last_name:
        return no_value(evidence=[form_cite])
    full_name = ""
    if first_name:
        full_name = first_name
    if middle_initial:
        full_name = full_name + " " + middle_initial if full_name else middle_initial
    if last_name:
        full_name = full_name + " " + last_name if full_name else last_name
    if suffix:
        full_name = full_name + " " + suffix if full_name else suffix
    return value(text(full_name), evidence=[form_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_23",
    type="text",
    mode="copied",
)
def page_2_taxpayer_ssn(context):
    ssn = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_5",
        type="text",
    )
    form_cite = embedded("Your SSN")
    if not ssn:
        return no_value(evidence=[form_cite])
    return value(ssn, evidence=[form_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_24",
    type="text",
    mode="user_entry",
)
def direct_deposit_bank_routing_transit_number(context):
    refund_amount = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_21",
        type="money",
    )
    form_cite = embedded("Your Bank Routing Transit Number")
    refund_note_cite = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0069",
        "Bank Routing Number: Enter your bank\u2019s 9-digit routing\ntransit number printed on the bottom of your check. The first\n2 digits of the routing number must be 01 through 12 or 21\nthrough 32. Do not use a deposit slip to verify the number.\nIt may contain internal routing numbers that are not part of\nthe actual routing number.",
    )
    deceased_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0012",
        "\u2022 The refund will be issued as a check. The check may be\ncashed or deposited with the endorsement of the court-\nappointed Personal Representative.\nJoint Filers, both Taxpayers Deceased: Follow the\ninstructions for Single Filers.",
    )
    if refund_amount is None or refund_amount <= dollars(0):
        return no_value(evidence=[form_cite, refund_note_cite, instr_cite])

    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    taxpayer_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_6",
        type="boolean",
    )
    spouse_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_12",
        type="boolean",
    )
    if taxpayer_is_deceased and (
        filing_status not in ("2", "married_filing_jointly")
        or spouse_is_deceased
    ):
        return no_value(
            evidence=[form_cite, refund_note_cite, deceased_cite]
        )

    routing_number = fact(
        context,
        "direct_deposit_routing_number",
        type="text",
        label="Bank routing transit number",
        description="Your bank's 9-digit routing transit number for direct deposit of your refund (domestic U.S. accounts only; leave blank to receive a check).",
    )
    if not routing_number:
        return no_value(evidence=[form_cite, refund_note_cite, instr_cite])
    return value(
        routing_number,
        evidence=[form_cite, refund_note_cite, instr_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_25",
    type="text",
    mode="user_entry",
)
def direct_deposit_bank_account_number(context):
    refund_amount = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_21",
        type="money",
    )
    form_cite = embedded("Your Bank Account Number")
    refund_note_cite = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0069",
        "Bank Account Number: Enter your bank account number\nup to 17 digits. Do not enter hyphens, spaces or special\nsymbols. Do not include the check number.",
    )
    deceased_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0012",
        "\u2022 The refund will be issued as a check. The check may be\ncashed or deposited with the endorsement of the court-\nappointed Personal Representative.\nJoint Filers, both Taxpayers Deceased: Follow the\ninstructions for Single Filers.",
    )
    if refund_amount is None or refund_amount <= dollars(0):
        return no_value(evidence=[form_cite, refund_note_cite, instr_cite])

    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    taxpayer_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_6",
        type="boolean",
    )
    spouse_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_12",
        type="boolean",
    )
    if taxpayer_is_deceased and (
        filing_status not in ("2", "married_filing_jointly")
        or spouse_is_deceased
    ):
        return no_value(
            evidence=[form_cite, refund_note_cite, deceased_cite]
        )

    account_number = fact(
        context,
        "direct_deposit_account_number",
        type="text",
        label="Bank account number",
        description="Your bank account number (up to 17 digits, no hyphens, spaces, or special symbols) for direct deposit of your refund (domestic U.S. accounts only; leave blank to receive a check).",
    )
    if not account_number:
        return no_value(evidence=[form_cite, refund_note_cite, instr_cite])
    return value(
        account_number,
        evidence=[form_cite, refund_note_cite, instr_cite],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_26",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_checking(context):
    refund_amount = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_21",
        type="money",
    )
    form_cite = embedded("Checking")
    refund_note_cite = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0069",
        "Check the box to indicate whether the account number is for\na checking or savings account.",
    )
    deceased_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0012",
        "\u2022 The refund will be issued as a check. The check may be\ncashed or deposited with the endorsement of the court-\nappointed Personal Representative.\nJoint Filers, both Taxpayers Deceased: Follow the\ninstructions for Single Filers.",
    )
    if refund_amount is None or refund_amount <= dollars(0):
        return no_value(evidence=[form_cite, refund_note_cite, instr_cite])

    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    taxpayer_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_6",
        type="boolean",
    )
    spouse_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_12",
        type="boolean",
    )
    if taxpayer_is_deceased and (
        filing_status not in ("2", "married_filing_jointly")
        or spouse_is_deceased
    ):
        return no_value(
            evidence=[form_cite, refund_note_cite, deceased_cite]
        )

    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Direct deposit account type",
        description="Indicate whether the bank account for direct deposit of your refund is a checking or savings account (domestic U.S. accounts only).",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "checking":
        return value("checking", evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_27",
    type="choice",
    mode="choice",
)
def direct_deposit_account_type_savings(context):
    refund_amount = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_21",
        type="money",
    )
    form_cite = embedded("Savings")
    refund_note_cite = embedded(
        "If the Direct Deposit section below is not completed, your refund will be issued by check."
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0069",
        "Check the box to indicate whether the account number is for\na checking or savings account.",
    )
    deceased_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0012",
        "\u2022 The refund will be issued as a check. The check may be\ncashed or deposited with the endorsement of the court-\nappointed Personal Representative.\nJoint Filers, both Taxpayers Deceased: Follow the\ninstructions for Single Filers.",
    )
    if refund_amount is None or refund_amount <= dollars(0):
        return no_value(evidence=[form_cite, refund_note_cite, instr_cite])

    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    taxpayer_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_6",
        type="boolean",
    )
    spouse_is_deceased = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_12",
        type="boolean",
    )
    if taxpayer_is_deceased and (
        filing_status not in ("2", "married_filing_jointly")
        or spouse_is_deceased
    ):
        return no_value(
            evidence=[form_cite, refund_note_cite, deceased_cite]
        )

    account_type = choice(
        context,
        "direct_deposit_account_type",
        label="Direct deposit account type",
        description="Indicate whether the bank account for direct deposit of your refund is a checking or savings account (domestic U.S. accounts only).",
        options={
            "checking": "Checking",
            "savings": "Savings",
        },
    )
    if account_type == "savings":
        return value("savings", evidence=[form_cite, instr_cite])
    return no_value(evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_28",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_wages_salaries_tips_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_wages_salaries_tips_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 1. Wages, salaries, tips, etc. - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("1. Wages, salaries, tips, etc....................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_29",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_wages_salaries_tips_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_wages_salaries_tips_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 1. Wages, salaries, tips, etc. - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("1. Wages, salaries, tips, etc....................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_30",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_interest_income_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_interest_income_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 2. Interest income - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("2. Interest income...................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_31",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_interest_income_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_interest_income_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 2. Interest income - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("2. Interest income...................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_32",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_dividends_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_dividends_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 3. Dividends - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("3. Dividends............................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_33",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_dividends_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_dividends_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 3. Dividends - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("3. Dividends............................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_34",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_alimony_received_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_alimony_received_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 4. Alimony received - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("4. Alimony received.................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_35",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_alimony_received_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_alimony_received_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 4. Alimony received - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("4. Alimony received.................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_36",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_business_income_or_loss_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_business_income_or_loss_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 5. Business income or loss - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("5. Business income or loss......................................................................................"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_37",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_business_income_or_loss_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_business_income_or_loss_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 5. Business income or loss - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("5. Business income or loss......................................................................................"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_38",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_capital_gain_or_loss_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_capital_gain_or_loss_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 6. Capital gain or loss/capital gain distributions - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("6. Capital gain or loss/capital gain distributions......................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_39",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_capital_gain_or_loss_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_capital_gain_or_loss_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 6. Capital gain or loss/capital gain distributions - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("6. Capital gain or loss/capital gain distributions......................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_40",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_other_gains_or_losses_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_other_gains_or_losses_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 7. Other gains or losses - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("7. Other gains or losses..........................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_41",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_other_gains_or_losses_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_other_gains_or_losses_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 7. Other gains or losses - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("7. Other gains or losses..........................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_42",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_taxable_pensions_annuities_ira_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_taxable_pensions_annuities_ira_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 8. Taxable pensions, annuities, and IRA distributions - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("8. Taxable pensions, annuities, and IRA distributions.............................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_43",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_rents_royalties_partnerships_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_rents_royalties_partnerships_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 9. Rents, royalties, partnerships, estates, trusts, S corporations, etc. - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("9. Rents, royalties, partnerships, estates, trusts, S corporations, etc......................"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_44",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_rents_royalties_partnerships_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_rents_royalties_partnerships_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 9. Rents, royalties, partnerships, estates, trusts, S corporations, etc. - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("9. Rents, royalties, partnerships, estates, trusts, S corporations, etc......................"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_45",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_farm_income_or_loss_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_farm_income_or_loss_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 10. Farm income or loss - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("10. Farm income or loss............................................................................................"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_46",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_farm_income_or_loss_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_farm_income_or_loss_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 10. Farm income or loss - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("10. Farm income or loss............................................................................................"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_47",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_other_income_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_other_income_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 11. Other income - A - All Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("11. Other income......................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed, enter in Column A the amount\nreported as income on your federal individual income tax\nreturn."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_48",
    type="money",
    mode="user_entry"
)
def nonresident_allocation_other_income_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_other_income_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 11. Other income - B - Virginia Sources"
    )
    return value(
        amount,
        evidence=[
            embedded("11. Other income......................................................................................................."),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_49",
    type="money",
    mode="copied"
)
def nonresident_allocation_interest_on_obligations_of_other_states_all_sources(context):
    amount = fact(
        context,
        "additions.interest_on_obligations_of_other_states",
        type="money",
        label="Interest on obligations of other states (Schedule 763 ADJ, Line 1)",
        description="Interest on obligations of other states, exempt from federal income tax, but not from state tax, from Schedule 763 ADJ, Line 1."
    )
    form_ev = embedded(
        "12. Interest on obligations of other states from Schedule 763 ADJ, Line 1"
    )
    instr_ev = instruction(
        "va.source_documents.2025_form_763_instructions.section_0070",
        "Enter the amount from Schedule 763 ADJ, Line 1."
    )
    if amount is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(amount, evidence=[form_ev, instr_ev])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_50",
    type="money",
    mode="user_entry",
)
def nonresident_allocation_lump_sum_distributions_all_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_lump_sum_distributions_all_sources",
        type="money",
        label="Nonresident Allocation Percentage - 13. Lump-sum and accumulation distributions included on Sch. 763 ADJ, Line 3 - A - All Sources",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "13. Lump-sum and accumulation distributions included on Sch. 763 ADJ, Line 3....."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "Enter the total lump\u2011sum and accumulation distri\u00adbutions\nincluded on Line 3 of Schedule 763 ADJ.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_51",
    type="money",
    mode="user_entry",
)
def nonresident_allocation_lump_sum_distributions_virginia_sources(context):
    amount = fact(
        context,
        "nonresident_allocation_lump_sum_distributions_virginia_sources",
        type="money",
        label="Nonresident Allocation Percentage - 13. Lump-sum and accumulation distributions included on Sch. 763 ADJ, Line 3 - B - Virginia Sources",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "13. Lump-sum and accumulation distributions included on Sch. 763 ADJ, Line 3....."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "For each type of income listed in Column A, enter in Column\nB the portion of the income that is from Virginia sources.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_52",
    type="money",
    mode="calculated",
    provides="nonresident_allocation_total_all_sources",
)
def nonresident_allocation_total_all_sources(context):
    line_1_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_28",
        type="money",
        blank="zero",
    )
    line_2_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_3_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_32",
        type="money",
        blank="zero",
    )
    line_4_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_34",
        type="money",
        blank="zero",
    )
    line_5_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_36",
        type="money",
        blank="zero",
    )
    line_6_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_38",
        type="money",
        blank="zero",
    )
    line_7_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_40",
        type="money",
        blank="zero",
    )
    line_8_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_42",
        type="money",
        blank="zero",
    )
    line_9_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_43",
        type="money",
        blank="zero",
    )
    line_10_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_45",
        type="money",
        blank="zero",
    )
    line_11_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_47",
        type="money",
        blank="zero",
    )
    line_12_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_49",
        type="money",
        blank="zero",
    )
    line_13_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_50",
        type="money",
        blank="zero",
    )

    total_a = (
        line_1_a
        + line_2_a
        + line_3_a
        + line_4_a
        + line_5_a
        + line_6_a
        + line_7_a
        + line_8_a
        + line_9_a
        + line_10_a
        + line_11_a
        + line_12_a
        + line_13_a
    )
    return value(
        total_a,
        evidence=[
            embedded(
                "14. TOTAL - Add Lines 1 through 13 and enter each column total here...................."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "Total Lines 1 through 13, Column A and Column B.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_53",
    type="money",
    mode="calculated",
    provides="nonresident_allocation_total_virginia_sources",
)
def nonresident_allocation_total_virginia_sources(context):
    line_1_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_2_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_31",
        type="money",
        blank="zero",
    )
    line_3_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_33",
        type="money",
        blank="zero",
    )
    line_4_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_35",
        type="money",
        blank="zero",
    )
    line_5_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_37",
        type="money",
        blank="zero",
    )
    line_6_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_39",
        type="money",
        blank="zero",
    )
    line_7_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_41",
        type="money",
        blank="zero",
    )
    line_9_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_44",
        type="money",
        blank="zero",
    )
    line_10_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_11_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_48",
        type="money",
        blank="zero",
    )
    line_13_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_51",
        type="money",
        blank="zero",
    )

    total_b = (
        line_1_b
        + line_2_b
        + line_3_b
        + line_4_b
        + line_5_b
        + line_6_b
        + line_7_b
        + line_9_b
        + line_10_b
        + line_11_b
        + line_13_b
    )
    return value(
        total_b,
        evidence=[
            embedded(
                "14. TOTAL - Add Lines 1 through 13 and enter each column total here...................."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0070",
                "Total Lines 1 through 13, Column A and Column B.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_54",
    type="rate",
    mode="calculated",
    provides="nonresident_allocation_percentage",
)
def nonresident_allocation_percentage(context):
    line_14_a = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_52",
        type="money",
    )
    line_14_b = field(
        context,
        "va.source_documents.2025_form_763.page_2.field_53",
        type="money",
        blank="zero",
    )
    form_cite = embedded(
        "15. Nonresident allocation percentage - Divide Line 14 B, by Line 14 A. Compute\npercentage to one decimal place (e.g., 5.4%). Enter on Page 1, Line 16."
    )
    instr_cite = instruction(
        "va.source_documents.2025_form_763_instructions.section_0070",
        "Divide Line 14, Column B, by Line 14, Column A, and report\nthe result as a percentage amount to one decimal place,\nshowing no more than 100% or less than 0%. Example:\n0.3163 becomes 31.6%. Enter the percentage here and on\nLine 16, Form 763, Page 1.",
    )

    if line_14_a is None:
        return no_value(evidence=[form_cite, instr_cite])

    if line_14_a <= dollars(0):
        if line_14_b <= dollars(0):
            return value(0.0, evidence=[form_cite, instr_cite])
        return value(1.0, evidence=[form_cite, instr_cite])

    raw_ratio = line_14_b / line_14_a
    clamped = min(1.0, max(0.0, raw_ratio))
    rounded = round_rate(clamped, 3)
    return value(rounded, evidence=[form_cite, instr_cite])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_55",
    type="boolean",
    mode="user_entry",
)
def authorize_tax_dept_to_discuss_return_with_preparer(context):
    authorize = fact(
        context,
        "authorize_tax_dept_to_discuss_return_with_preparer",
        type="boolean",
        label="Authorize Dept. of Taxation to discuss return with preparer",
        description="Check if you authorize the Virginia Department of Taxation to discuss this return with your tax preparer.",
    )
    return value(
        authorize,
        evidence=[
            embedded(
                "I (We) authorize the Dept. of Taxation to discuss this return with my (our) preparer."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0071",
                "Check this box if you\nwould like to give the Department authorization to discuss\nyour return information with your tax preparer.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_56",
    type="boolean",
    mode="user_entry",
)
def agree_to_obtain_form_1099_g_electronically(context):
    agree = fact(
        context,
        "agree_to_obtain_form_1099_g_electronically",
        type="boolean",
        label="Agree to obtain Form 1099-G electronically",
        description="Check if you agree to obtain your Form 1099-G electronically at www.tax.virginia.gov instead of receiving a paper copy by mail.",
    )
    return value(
        agree,
        evidence=[
            embedded(
                "I agree to obtain my Form 1099-G at www.tax.virginia.gov."
            ),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0072",
                "At the bottom of the return above the signature area, a check\nbox is provided for you to indicate that you agree to obtain\nyour statement of refund (Form 1099-G) electronically instead\nof receiving a copy by mail.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_57",
    type="text",
    mode="user_entry",
)
def taxpayer_phone_number(context):
    phone_number = fact(
        context,
        "taxpayer_phone_number",
        type="text",
        label="Your Phone Number",
        description="Your daytime phone number so the Department can contact you if there is a question about your return.",
    )
    return value(
        phone_number,
        evidence=[
            embedded("Your Phone Number"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0074",
                "Include your daytime phone numbers in the spaces provided.\nPhone numbers are requested so the Department can contact\nyou if there is a question about your return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_58",
    type="date",
    mode="user_entry",
)
def taxpayer_signature_date(context):
    signature_date = fact(
        context,
        "taxpayer_signature_date",
        type="date",
        label="Date signed",
        description="Date the return is signed.",
    )
    return value(
        signature_date,
        evidence=[
            embedded("Date"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0073",
                "Be sure to sign and date your return.",
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_59",
    type="text",
    mode="user_entry",
)
def spouse_phone_number(context):
    filing_status = field(
        context,
        "va.source_documents.2025_form_763.page_1.field_35",
        type="choice",
    )
    phone_cite = embedded("Spouse\u2019s Phone Number")
    joint_cite = embedded(
        "Spouse\u2019s Signature (If a joint return, both must sign)"
    )
    sign_instr = instruction(
        "va.source_documents.2025_form_763_instructions.section_0073",
        "If filing jointly, both\nspouses must sign the return.",
    )
    phone_instr = instruction(
        "va.source_documents.2025_form_763_instructions.section_0074",
        "Include your daytime phone numbers in the spaces provided.\nPhone numbers are requested so the Department can contact\nyou if there is a question about your return.",
    )
    if filing_status in ("2", "married_filing_jointly"):
        phone_number = fact(
            context,
            "spouse_phone_number",
            type="text",
            label="Spouse's Phone Number",
            description="Your spouse's daytime phone number (Filing Status 2 joint returns only).",
        )
        return value(
            phone_number,
            evidence=[phone_cite, joint_cite, sign_instr, phone_instr],
        )
    return no_value(evidence=[phone_cite, joint_cite, sign_instr, phone_instr])

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_60",
    type="text",
    mode="user_entry"
)
def preparer_ptin(context):
    ptin = fact(
        context,
        "preparer_ptin",
        type="text",
        label="Preparer’s PTIN"
    )
    return value(
        ptin,
        evidence=[
            embedded("Preparer’s PTIN"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0076",
                "For taxable years beginning on or after January 1, 2019, an\nincome tax return preparer who has the primary responsibility\nfor the overall substantive accuracy of the preparation of a\nreturn or claim for refund is required to include their Preparer\nTax Identification Number (PTIN) on the return."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_61",
    type="text",
    mode="user_entry"
)
def preparer_vendor_code(context):
    code = fact(
        context,
        "vendor_code",
        type="text",
        label="Vendor Code"
    )
    return value(code, evidence=[embedded("Vendor Code")])


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_62",
    type="text",
    mode="user_entry"
)
def preparer_name(context):
    name = fact(
        context,
        "preparer_name",
        type="text",
        label="Preparer’s Name"
    )
    return value(
        name,
        evidence=[
            embedded("Preparer’s Name"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0075",
                "If you paid someone to prepare your return, the preparer\nshould provide contact information in the spaces provided."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_63",
    type="text",
    mode="user_entry"
)
def preparer_firm_name(context):
    firm_name = fact(
        context,
        "preparer_firm_name",
        type="text",
        label="Firm’s Name (or Yours if Self-Employed)"
    )
    return value(
        firm_name,
        evidence=[
            embedded("Firm’s Name (or Yours if Self-Employed)"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0075",
                "If you paid someone to prepare your return, the preparer\nshould provide contact information in the spaces provided."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_64",
    type="text",
    mode="user_entry"
)
def preparer_phone_number(context):
    phone = fact(
        context,
        "preparer_phone_number",
        type="text",
        label="Preparer’s Phone Number"
    )
    return value(
        phone,
        evidence=[
            embedded("Preparer’s Phone Number"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0075",
                "If you paid someone to prepare your return, the preparer\nshould provide contact information in the spaces provided."
            )
        ]
    )

@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_65",
    type="text",
    mode="user_entry"
)
def preparer_filing_election_code(context):
    code = fact(
        context,
        "filing_election_code",
        type="text",
        label="Filing Election Code"
    )
    return value(
        code,
        evidence=[
            embedded("Filing Election Code"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0076",
                "For returns completed by a paid preparer, the tax preparer\nshould use one of the codes below to complete the Filing\nElection Code field."
            )
        ]
    )


@field_rule(
    target="va.source_documents.2025_form_763.page_2.field_66",
    type="text",
    mode="user_entry"
)
def identity_theft_pin(context):
    pin = fact(
        context,
        "id_theft_pin",
        type="text",
        label="ID Theft PIN"
    )
    return value(
        pin,
        evidence=[
            embedded("ID Theft PIN"),
            instruction(
                "va.source_documents.2025_form_763_instructions.section_0077",
                "While most taxpayers do not receive a Virginia PIN,\nif you are issued a Virginia PIN include all alphabetical and\nnumerical characters on your return."
            )
        ]
    )
