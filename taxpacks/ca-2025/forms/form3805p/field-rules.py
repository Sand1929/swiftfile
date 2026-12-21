@field_rule(target="ca.source_documents.2025_3805p.page_1.field_1", type="text", mode="user_entry")
def taxpayer_first_name(context):
    first_name = fact(context, "taxpayer_first_name", type="text", label="Your first name")
    return value(first_name, evidence=[embedded("First name")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_2", type="text", mode="user_entry")
def taxpayer_middle_initial(context):
    initial = fact(context, "taxpayer.middle_initial", type="text", label="Initial")
    return value(initial, evidence=[embedded("Initial.")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_3", type="text", mode="user_entry")
def taxpayer_last_name(context):
    last_name = fact(context, "taxpayer_last_name", type="text", label="Last name")
    return value(last_name, evidence=[embedded("Last name.")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_4", type="text", mode="user_entry")
def taxpayer_tin(context):
    tin = fact(context, "taxpayer_ssn", type="text", label="SSN or ITIN")
    return value(tin, evidence=[embedded("SSN or I T I N")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_5", type="text", mode="user_entry")
def taxpayer_street_address(context):
    address = fact(context, "address.street_address", type="text", label="Address (number and street, PO Box, or PMB no.)")
    return value(address, evidence=[embedded("Address (number and street, PO Box, or PMB no.)")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_6", type="text", mode="user_entry")
def taxpayer_apartment_number(context):
    apt_no = fact(context, "address.apartment_number", type="text", label="Apt. no. /Ste. no.")
    return value(apt_no, evidence=[embedded("Apt. no. /Ste. no.")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_7", type="boolean", mode="user_entry")
def is_amended_form(context):
    amended = fact(context, "is_amended_form", type="boolean", label="Check this box if this is an amended form")
    return value(amended, evidence=[embedded("Check this box if this is an amended form.")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_8", type="text", mode="user_entry")
def taxpayer_city(context):
    city = fact(context, "address.city", type="text", label="City")
    return value(city, evidence=[embedded("City")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_9", type="text", mode="user_entry")
def taxpayer_state(context):
    state = fact(context, "address.state", type="text", label="State")
    return value(state, evidence=[embedded("State")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_10", type="text", mode="user_entry")
def taxpayer_zip_code(context):
    zip_code = fact(context, "address.zip_code", type="text", label="ZIP code")
    return value(zip_code, evidence=[embedded("ZIP code")])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_11", type="money", mode="user_entry")
def early_distributions_included_in_income(context):
    amount = fact(
        context,
        "early_distributions_included_in_income",
        type="money",
        label="Early distributions included in income",
        description="Early distributions included in income from qualified retirement plans (including traditional and Roth IRAs), annuity contracts, or modified endowment contracts.",
    )
    return value(
        amount,
        evidence=[
            embedded("1 Early distributions included in income. For Roth IRA distributions, see instructions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."),
        ],
    )


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_12", type="text", mode="user_entry")
def early_distribution_exception_number(context):
    line_2 = field(context, "ca.source_documents.2025_3805p.page_1.field_13", type="money", blank="zero")
    form_source = embedded("Line 2 . Early distributions included on line 1 that are not subject to additional tax. See instructions. Enter the appropriate exception number from instructions. Enter 2 digits.")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0009",
        "In the box on line 2, enter the applicable exception number (01 – 25) from the following\nlist. If more than one exception applies, enter 99.",
    )
    if line_2 <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    exception_number = fact(
        context,
        "early_distribution_exception_number",
        type="text",
        label="Early distribution exception number",
        description="Two-digit exception number (01-25, or 99 if more than one exception applies) for early distributions not subject to additional tax.",
    )
    return value(exception_number, evidence=[form_source, instr_source])


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_13", type="money", mode="user_entry")
def early_distributions_not_subject_to_tax(context):
    line_1 = field(context, "ca.source_documents.2025_3805p.page_1.field_11", type="money", blank="zero")
    form_source = embedded("2 Early distributions included on line 1 that are not subject to additional tax. See instructions. Enter the appropriate exception")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0009",
        "Enter on line 2 the amount\nnot subject to additional tax.",
    )
    if line_1 <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    amount = fact(
        context,
        "early_distributions_not_subject_to_tax",
        type="money",
        label="Early distributions not subject to additional tax",
        description="Portion of early distributions included on line 1 that qualifies for an exception to the additional tax.",
    )
    return value(amount, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3805p.page_1.field_14",
    type="money",
    mode="calculated",
    provides="early_distributions_subject_to_tax",
)
def early_distributions_subject_to_tax(context):
    line_1 = field(context, "ca.source_documents.2025_3805p.page_1.field_11", type="money")
    line_2 = field(context, "ca.source_documents.2025_3805p.page_1.field_13", type="money", blank="zero")
    form_source = embedded("3 Amount subject to additional tax. Subtract line 2 from line 1*.")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0009",
        "Line 3 – Subtract the amount of distributions not subject to additional tax on line 2 from the amount of early\ndistributions included on line 1. Enter the result on line 3.",
    )
    if line_1 is None:
        return no_value(evidence=[form_source, instr_source])
    result = max(dollars(0), line_1 - line_2)
    return value(result, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3805p.page_1.field_15",
    type="money",
    mode="calculated",
    provides="early_distribution_additional_tax_due",
)
def early_distribution_additional_tax_due(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="1 My California (CA) Residency (Check one) a Myself",
        options={
            "nonresident": "Nonresident",
            "part_year_resident": "Part-year resident",
            "resident": "Resident",
        },
    )
    form_source = embedded("4 Tax due. Multiply line 3 by 2½% (.025). Enter the amount here and include this amount in the total on Form 540, line 63 or")
    simple_note = embedded("*If any part of the amount on line 3 was a distribution from a SIMPLE IRA, you may have to include 6% (.06) of that amount on line 4 instead of 2½% (.025).")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0009",
        "Line 4 – Multiply line 3 by 2½% (.025). However, if any amount on line 3 was a distribution from a SIMPLE IRA\nreceived within 2 years from the date you ﬁrst participated in the plan, you must multiply that amount by 6% (.06)\ninstead of 2½% (.025).",
    )
    if residency == "nonresident":
        return no_value(evidence=[form_source, simple_note, instr_source])
    line_3 = field(context, "ca.source_documents.2025_3805p.page_1.field_14", type="money")
    if line_3 is None:
        return no_value(evidence=[form_source, simple_note, instr_source])
    if line_3 <= dollars(0):
        return value(dollars(0), evidence=[form_source, simple_note, instr_source])
    simple_ira_amount = fact(
        context,
        "simple_ira_distribution_within_two_years",
        type="money",
        label="SIMPLE IRA distribution received within 2 years of first participation",
        description="Portion of line 3 that was a distribution from a SIMPLE IRA received within 2 years from the date you first participated in the plan (Form 1099-R, box 7, code S).",
    )
    if simple_ira_amount is None or simple_ira_amount < dollars(0):
        simple_ira_portion = dollars(0)
    else:
        simple_ira_portion = min(simple_ira_amount, line_3)
    regular_portion = line_3 - simple_ira_portion
    tax_due = round_dollars(simple_ira_portion * 0.06 + regular_portion * 0.025)
    return value(tax_due, evidence=[form_source, simple_note, instr_source])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_16", type="money", mode="user_entry")
def education_able_distributions_included_in_income(context):
    form_source = embedded("5 Distributions included in income from a Coverdell ESA, a QTP, or an ABLE account. See instructions . . . . . . . . . . . . . .")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0010",
        "Line 5 – For distributions included in income from Coverdell ESAs, enter the amount from Schedule CA (540), Part I,\nSection B, line 8z, column A, minus any amount in column B, or plus any amount in column C.",
    )
    amount = fact(
        context,
        "education_able_distributions_included_in_income",
        type="money",
        label="Distributions included in income from a Coverdell ESA, QTP, or ABLE account",
        description="Taxable distributions included in California income from Coverdell education savings accounts (ESAs), qualified tuition programs (QTPs), or ABLE accounts.",
    )
    return value(amount, evidence=[form_source, instr_source])


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_17", type="money", mode="user_entry")
def education_able_distributions_not_subject_to_tax(context):
    line_5 = field(context, "ca.source_documents.2025_3805p.page_1.field_16", type="money", blank="zero")
    form_source = embedded("6 Distributions included on line 5 that are not subject to additional tax. See instructions . . . . . . . . . . . . . . . . . . . . . . .")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0010",
        "Line 6 – Enter on line 6 the total amount that is not subject to additional tax.",
    )
    if line_5 <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    amount = fact(
        context,
        "education_able_distributions_not_subject_to_tax",
        type="money",
        label="Education or ABLE account distributions not subject to additional tax",
        description="Portion of Coverdell ESA, QTP, or ABLE account distributions included on line 5 that qualifies for an exception to the additional tax.",
    )
    return value(amount, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3805p.page_1.field_18",
    type="money",
    mode="calculated",
    provides="education_able_distributions_subject_to_tax",
)
def education_able_distributions_subject_to_tax(context):
    line_5 = field(context, "ca.source_documents.2025_3805p.page_1.field_16", type="money")
    line_6 = field(context, "ca.source_documents.2025_3805p.page_1.field_17", type="money", blank="zero")
    form_source = embedded("7 Amount subject to additional tax. Subtract line 6 from line 5. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .")
    if line_5 is None:
        return no_value(evidence=[form_source])
    result = max(dollars(0), line_5 - line_6)
    return value(result, evidence=[form_source])


@field_rule(
    target="ca.source_documents.2025_3805p.page_1.field_19",
    type="money",
    mode="calculated",
    provides="education_able_distributions_additional_tax_due",
)
def education_able_distributions_additional_tax_due(context):
    line_7 = field(context, "ca.source_documents.2025_3805p.page_1.field_18", type="money")
    form_source = embedded("8 Tax due. Multiply line 7 by 2½% (.025). Enter the amount here and include this amount in the total on Form 540, line 63 or")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0010",
        "Line 8 – If you are not required to ﬁle Form 540 or Form 540NR, see General Information C, When and Where to File.",
    )
    if line_7 is None:
        return no_value(evidence=[form_source, instr_source])
    if line_7 <= dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    tax_due = round_dollars(line_7 * 0.025)
    return value(tax_due, evidence=[form_source, instr_source])


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_20", type="money", mode="user_entry")
def taxable_archer_msa_distribution(context):
    form_source = embedded("9 Taxable Archer MSA distribution from federal Form 8853, line 8. See instructions . . . . . . . . . . . . . . . . . . . . . . . . . .")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0011",
        "Line 9 – If you are required to ﬁle Form 540, and if there is no diﬀerence between federal and state law, then enter the\namount from federal Form 8853, line 8.",
    )
    amount = fact(
        context,
        "taxable_archer_msa_distribution",
        type="money",
        label="Taxable Archer MSA distribution (federal Form 8853, line 8)",
        description="Taxable Archer MSA distribution from federal Form 8853, line 8, or the California-adjusted taxable Archer MSA distribution (including any MSA rollover to an HSA).",
    )
    return value(amount, evidence=[form_source, instr_source])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_21", type="boolean", mode="user_entry")
def archer_msa_exception_applies(context):
    line_9 = field(context, "ca.source_documents.2025_3805p.page_1.field_20", type="money", blank="zero")
    form_source = embedded("10 a If you meet any of the exceptions to the 12.5% tax (see instructions), check here.")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0011",
        "Line 10a – Check this box if you checked the box on federal Form 8853, line 9a.",
    )
    if line_9 <= dollars(0):
        return no_value(evidence=[form_source, instr_source])
    applies = fact(
        context,
        "archer_msa_exception_applies",
        type="boolean",
        label="Exceptions to the 12.5% Archer MSA tax apply",
        description="Check if you meet any of the exceptions to the 12.5% additional tax on Archer MSA distributions (checked the box on federal Form 8853, line 9a).",
    )
    return value(applies, evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3805p.page_1.field_22",
    type="money",
    mode="calculated",
    provides="archer_msa_additional_tax_due",
)
def archer_msa_additional_tax_due(context):
    line_9 = field(context, "ca.source_documents.2025_3805p.page_1.field_20", type="money")
    form_source = embedded("b Otherwise, multiply line 9 by 12.5% (.125). Enter the amount here and include this amount in the total on")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0011",
        "Any distribution amount that is excepted from the additional tax for federal purposes is also excepted from the\nadditional tax for California. Refer to the instructions for federal Form 8853, line 9a.",
    )
    if line_9 is None:
        return no_value(evidence=[form_source, instr_source])
    if line_9 <= dollars(0):
        return value(dollars(0), evidence=[form_source, instr_source])
    line_10a = field(context, "ca.source_documents.2025_3805p.page_1.field_21", type="boolean")
    if line_10a:
        excepted_amount = fact(
            context,
            "archer_msa_distribution_excepted_from_tax",
            type="money",
            label="Portion of taxable Archer MSA distribution qualifying for an exception",
            description="Portion of the taxable Archer MSA distribution on line 9 that qualifies for an exception to the 12.5% additional tax (leave blank if the entire line 9 amount qualifies).",
        )
        if excepted_amount is None:
            excepted_portion = line_9
        else:
            excepted_portion = min(max(excepted_amount, dollars(0)), line_9)
        taxable_portion = max(line_9 - excepted_portion, dollars(0))
        if taxable_portion > dollars(0):
            return value(round_dollars(taxable_portion * 0.125), evidence=[form_source, instr_source])
        return no_value(evidence=[form_source, instr_source])
    return value(round_dollars(line_9 * 0.125), evidence=[form_source, instr_source])


@field_rule(
    target="ca.source_documents.2025_3805p.page_1.field_23",
    type="money",
    mode="user_entry",
    provides="medicare_advantage_msa_additional_tax_due",
)
def medicare_advantage_msa_additional_tax_due(context):
    form_source = embedded("11 Additional tax due from Medicare Advantage MSA distributions. Enter the amount from federal Form 8853, line 13b. Also,")
    instr_source = instruction(
        "ca.source_documents.2025_3805p_instructions.section_0011",
        "Line 11 – Enter the amount from federal Form 8853, line 13b.",
    )
    amount = fact(
        context,
        "medicare_advantage_msa_additional_tax_due",
        type="money",
        label="Additional tax due from Medicare Advantage MSA distributions (federal Form 8853, line 13b)",
        description="Additional tax due from Medicare Advantage MSA distributions from federal Form 8853, line 13b (for Form 540NR filers, 50% of the California-source taxable amount not qualifying for an exception).",
    )
    return value(amount, evidence=[form_source, instr_source])


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_24", type="date", mode="user_entry")
def taxpayer_signature_date(context):
    sig_note = embedded("Complete only if you are filing this form by itself and not with your tax return.")
    date_label = embedded("Date")
    filing_separately = fact(
        context,
        "filing_form3805p_separately",
        type="boolean",
        label="Filing form FTB 3805P by itself (not with Form 540 or Form 540NR)",
        description="Indicates whether you are filing form FTB 3805P by itself rather than attaching it to Form 540 or Form 540NR.",
    )
    if not filing_separately:
        return no_value(evidence=[sig_note, date_label])
    sig_date = fact(
        context,
        "taxpayer.signature_date",
        type="date",
        label="Signature date",
        description="Date you signed form FTB 3805P when filing it by itself.",
    )
    return value(sig_date, evidence=[sig_note, date_label])


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_25", type="text", mode="user_entry")
def preparer_ptin(context):
    sig_note = embedded("Complete only if you are filing this form by itself and not with your tax return.")
    ptin_label = embedded("PTIN")
    filing_separately = fact(
        context,
        "filing_form3805p_separately",
        type="boolean",
        label="Filing form FTB 3805P by itself (not with Form 540 or Form 540NR)",
        description="Indicates whether you are filing form FTB 3805P by itself rather than attaching it to Form 540 or Form 540NR.",
    )
    if not filing_separately:
        return no_value(evidence=[sig_note, ptin_label])
    ptin = fact(
        context,
        "preparer.ptin",
        type="text",
        label="Paid preparer's PTIN",
        description="Paid preparer's Preparer Tax Identification Number (PTIN) when filing form FTB 3805P by itself.",
    )
    return value(ptin, evidence=[sig_note, ptin_label])

@field_rule(target="ca.source_documents.2025_3805p.page_1.field_26", type="text", mode="user_entry")
def preparer_firm_name_and_address(context):
    sig_note = embedded("Complete only if you are filing this form by itself and not with your tax return.")
    firm_label = embedded("Firm’s name (or yours if self-employed) and address")
    filing_separately = fact(
        context,
        "filing_form3805p_separately",
        type="boolean",
        label="Filing form FTB 3805P by itself (not with Form 540 or Form 540NR)",
        description="Indicates whether you are filing form FTB 3805P by itself rather than attaching it to Form 540 or Form 540NR.",
    )
    if not filing_separately:
        return no_value(evidence=[sig_note, firm_label])
    firm_info = fact(
        context,
        "preparer_firm_name_and_address",
        type="text",
        label="Paid preparer firm's name and address",
        description="Paid preparer firm's name (or preparer's name if self-employed) and address when filing form FTB 3805P by itself.",
    )
    return value(firm_info, evidence=[sig_note, firm_label])


@field_rule(target="ca.source_documents.2025_3805p.page_1.field_27", type="text", mode="user_entry")
def preparer_firm_fein(context):
    sig_note = embedded("Complete only if you are filing this form by itself and not with your tax return.")
    fein_label = embedded("Firm's FEIN")
    filing_separately = fact(
        context,
        "filing_form3805p_separately",
        type="boolean",
        label="Filing form FTB 3805P by itself (not with Form 540 or Form 540NR)",
        description="Indicates whether you are filing form FTB 3805P by itself rather than attaching it to Form 540 or Form 540NR.",
    )
    if not filing_separately:
        return no_value(evidence=[sig_note, fein_label])
    fein = fact(
        context,
        "preparer.firm_fein",
        type="text",
        label="Paid preparer firm's FEIN",
        description="Paid preparer firm's 9-digit Federal Employer Identification Number (FEIN) when filing form FTB 3805P by itself.",
    )
    return value(fein, evidence=[sig_note, fein_label])
