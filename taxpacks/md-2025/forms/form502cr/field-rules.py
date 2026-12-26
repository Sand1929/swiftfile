@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_1",
    type="text",
    mode="user_entry",
)
def form502cr_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your Social Security Number",
    )
    if val is None:
        return no_value(evidence=[embedded("Your Social Security Number")])
    return value(val, evidence=[embedded("Your Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_2",
    type="text",
    mode="user_entry",
)
def form502cr_spouse_ssn(context):
    val = fact(
        context,
        "spouse_ssn",
        type="text",
        label="Spouse's Social Security Number",
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(val, evidence=[embedded("Spouse's Social Security Number")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_3",
    type="text",
    mode="user_entry",
)
def form502cr_taxpayer_first_name(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="Your First Name",
    )
    if val is None:
        return no_value(evidence=[embedded("Your First Name")])
    return value(val, evidence=[embedded("Your First Name")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_4",
    type="text",
    mode="user_entry",
)
def form502cr_taxpayer_middle_initial(context):
    val = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_5",
    type="text",
    mode="user_entry",
)
def form502cr_taxpayer_last_name(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Your Last Name",
    )
    if val is None:
        return no_value(evidence=[embedded("Your Last Name")])
    return value(val, evidence=[embedded("Your Last Name")])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_6",
    type="text",
    mode="user_entry",
)
def form502cr_spouse_first_name(context):
    val = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse's First Name",
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(val, evidence=[embedded("Spouse's First Name")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_7",
    type="text",
    mode="user_entry",
)
def form502cr_spouse_middle_initial(context):
    val = fact(
        context,
        "spouse_middle_initial",
        type="text",
        label="MI",
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_8",
    type="text",
    mode="user_entry",
)
def form502cr_spouse_last_name(context):
    val = fact(
        context,
        "spouse_last_name",
        type="text",
        label="Spouse's Last Name",
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(val, evidence=[embedded("Spouse's Last Name")])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_9",
    type="money",
    mode="copied",
)
def form502cr_taxable_net_income(context):
    val = semantic_value(context, "taxable_net_income", type="money")
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Enter your taxable net income from Line 20, Form 502 (or Line 10, Form 504). . . . . . . . . . . . . . 1."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Enter your taxable net income from Line 20, Form 502 (or Line 10, Form 504). . . . . . . . . . . . . . 1."
            )
        ],
    )


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_10",
    type="money",
    mode="user_entry",
)
def form502cr_other_state_taxable_net_income(context):
    val = fact(
        context,
        "other_state_taxable_net_income",
        type="money",
        label="Taxable net income in other state",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Taxable net income in other state. Enter only the net income which is taxable in both the other state and"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Taxable net income in other state. Enter only the net income which is taxable in both the other state and"
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_11",
    type="money",
    mode="calculated",
    provides="part_a_revised_taxable_net_income",
)
def form502cr_revised_taxable_net_income(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_9",
        type="money",
    )
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_10",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "Revised taxable net income (Subtract Line 2 from Line 1.) If less than zero, enter zero.."
    )
    if line_1 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), line_1 - line_2), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_12",
    type="money",
    mode="calculated",
    provides="part_a_tax_on_revised_taxable_net_income",
)
def form502cr_tax_on_revised_taxable_net_income(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_10",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_11",
        type="money",
    )
    ev = embedded(
        "Tax on amount on Line 3. Compute the Maryland tax that would be due on the revised taxable net income by"
    )
    if line_3 is None:
        return no_value(evidence=[ev])
    tax_from_table = fact(
        context,
        "part_a_tax_on_revised_taxable_net_income_from_instructions",
        type="money",
        label="Maryland tax on revised taxable net income from instructions for Forms 502 or 504",
        description="Tax that would be due on the revised taxable net income by using the Maryland Tax Table or Computation Worksheet contained in the instructions for Forms 502 or 504",
    )
    if tax_from_table is not None:
        return value(max(dollars(0), tax_from_table), evidence=[ev])
    if line_2 is None:
        return no_value(evidence=[ev])
    if line_3 <= dollars(0):
        return value(dollars(0), evidence=[ev])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if line_3 <= dollars(1000):
        computed_tax = round_cents(line_3 * 0.02)
    elif line_3 <= dollars(2000):
        computed_tax = dollars(20) + round_cents((line_3 - dollars(1000)) * 0.03)
    elif line_3 <= dollars(3000):
        computed_tax = dollars(50) + round_cents((line_3 - dollars(2000)) * 0.04)
    elif line_3 < dollars(100000):
        computed_tax = dollars(90) + round_cents((line_3 - dollars(3000)) * 0.0475)
    elif status in ("single", "married_filing_separately", "dependent_taxpayer"):
        if line_3 <= dollars(125000):
            computed_tax = dollars(4697.50) + round_cents((line_3 - dollars(100000)) * 0.05)
        elif line_3 <= dollars(150000):
            computed_tax = dollars(5947.50) + round_cents((line_3 - dollars(125000)) * 0.0525)
        elif line_3 <= dollars(250000):
            computed_tax = dollars(7260) + round_cents((line_3 - dollars(150000)) * 0.055)
        elif line_3 <= dollars(500000):
            computed_tax = dollars(12760) + round_cents((line_3 - dollars(250000)) * 0.0575)
        elif line_3 <= dollars(1000000):
            computed_tax = dollars(27135) + round_cents((line_3 - dollars(500000)) * 0.0625)
        else:
            computed_tax = dollars(58385) + round_cents((line_3 - dollars(1000000)) * 0.065)
    else:
        if line_3 <= dollars(150000):
            computed_tax = dollars(90) + round_cents((line_3 - dollars(3000)) * 0.0475)
        elif line_3 <= dollars(175000):
            computed_tax = dollars(7072.50) + round_cents((line_3 - dollars(150000)) * 0.05)
        elif line_3 <= dollars(225000):
            computed_tax = dollars(8322.50) + round_cents((line_3 - dollars(175000)) * 0.0525)
        elif line_3 <= dollars(300000):
            computed_tax = dollars(10947.50) + round_cents((line_3 - dollars(225000)) * 0.055)
        elif line_3 <= dollars(600000):
            computed_tax = dollars(15072.50) + round_cents((line_3 - dollars(300000)) * 0.0575)
        elif line_3 <= dollars(1200000):
            computed_tax = dollars(32322.50) + round_cents((line_3 - dollars(600000)) * 0.0625)
        else:
            computed_tax = dollars(69822.50) + round_cents((line_3 - dollars(1200000)) * 0.065)
    return value(max(dollars(0), computed_tax), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_13",
    type="money",
    mode="copied",
)
def form502cr_taxable_net_capital_gain_income(context):
    val = semantic_value(
        context,
        "net_capital_gain_income_subject_to_additional_tax",
        type="money",
    )
    if val is None:
        val = fact(
            context,
            "part_a_taxable_net_capital_gain_income",
            type="money",
            label="Taxable net capital gain income from Line 20a, Form 502 (or Line 10a, Form 504)",
        )
    ev = embedded(
        "Enter your taxable net capital gain income from Line 20a, Form 502 (or Line 10a, Form 504)."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_14",
    type="money",
    mode="user_entry",
)
def form502cr_other_state_taxable_net_capital_gain_income(context):
    val = fact(
        context,
        "other_state_taxable_net_capital_gain_income",
        type="money",
        label="Taxable net capital gain income in other state",
    )
    ev = embedded(
        "Taxable net capital gain income in other state. Enter only the net capital gain income which is taxable in both"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_15",
    type="money",
    mode="calculated",
    provides="part_a_revised_taxable_net_capital_gain_income",
)
def form502cr_revised_taxable_net_capital_gain_income(context):
    line_5 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_13",
        type="money",
    )
    line_6 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_14",
        type="money",
        blank="zero",
    )
    ev = embedded(
        "Revised taxable net capital gain income (Subtract Line 6 from Line 5.) If less than zero, enter zero"
    )
    if line_5 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), line_5 - line_6), evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_16",
    type="money",
    mode="calculated",
    provides="part_a_tax_on_revised_capital_gain",
)
def form502cr_tax_on_revised_capital_gain(context):
    line_7 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_15",
        type="money",
    )
    ev = embedded(
        "Tax on amount on Line 7. Multiply the amount on Line 7 by .02."
    )
    if line_7 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_7 * 0.02), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_17",
    type="money",
    mode="calculated",
    provides="part_a_maryland_tax",
)
def form502cr_maryland_tax(context):
    line_21 = semantic_value(context, "maryland_tax", type="money")
    line_21b = semantic_value(
        context, "additional_tax_on_net_capital_gain", type="money", blank="zero"
    )
    ev = embedded(
        "Enter the Maryland tax (sum of Lines 21 and 21b, Form 502; or sum of Lines 11 and 13, Form 504)."
    )
    if line_21 is None:
        return no_value(evidence=[ev])
    return value(line_21 + line_21b, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_18",
    type="money",
    mode="calculated",
    provides="tentative_state_tax_credit",
)
def form502cr_tentative_state_tax_credit(context):
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_12",
        type="money",
    )
    line_8 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_16",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_17",
        type="money",
    )
    ev = embedded(
        "Tentative State tax credit (Subtract Lines 4 and 8 from Line 9.) If less than zero, enter zero."
    )
    if line_9 is None or line_4 is None:
        return no_value(evidence=[ev])
    credit = line_9 - line_4 - line_8
    return value(max(dollars(0), credit), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_19",
    type="money",
    mode="copied",
)
def form502cr_local_tax(context):
    val = semantic_value(context, "local_tax", type="money")
    ev = embedded(
        "Enter the Local tax from Line 28, Form 502 (or Line 19, Form 504)."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_20",
    type="rate",
    mode="calculated",
    provides="part_a_local_tax_rate",
)
def form502cr_part_a_local_tax_rate(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_11",
        type="money",
    )
    ev_form = embedded("Local tax rate .0")
    ev_instr = instruction(
        "md.source_documents.2025_form_502cr.section_0003",
        "The local tax rate used on Line 12 to compute the local tax\nis the rate applicable to the revised taxable net income on\nLine 3. See Resident Booklet Instruction 19 for more\ninformation on local tax rates.",
    )
    if line_3 is None:
        return no_value(evidence=[ev_form, ev_instr])
    rate_from_instructions = fact(
        context,
        "part_a_local_tax_rate_from_resident_booklet",
        type="rate",
        label="Local tax rate on revised taxable net income from Maryland Resident Booklet Instruction 19",
        description="Local tax rate from Maryland Resident Booklet Instruction 19 applicable to the revised taxable net income on Part A, Line 3",
    )
    if rate_from_instructions is not None:
        return value(max(0, rate_from_instructions), evidence=[ev_form, ev_instr])
    subdiv = fact(context, "political_subdivision_name", type="text", label="Maryland County / Baltimore City")
    if subdiv is None:
        subdiv = fact(context, "physical_address_county", type="text", label="Maryland County")
    if subdiv is not None and ("Frederick" in subdiv or "frederick" in subdiv):
        status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'dependent_taxpayer': 'Dependent taxpayer'})
        if status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse'):
            f_rate = 0.0225 if line_3 <= dollars(25000) else (0.0275 if line_3 <= dollars(100000) else (0.0296 if line_3 <= dollars(250000) else 0.032))
        else:
            f_rate = 0.0225 if line_3 <= dollars(25000) else (0.0275 if line_3 <= dollars(50000) else (0.0296 if line_3 <= dollars(150000) else 0.032))
        return value(f_rate, evidence=[ev_form, ev_instr])
    if subdiv is not None and ("Anne Arundel" in subdiv or "anne arundel" in subdiv):
        if line_3 <= dollars(0):
            return value(0.027, evidence=[ev_form, ev_instr])
        status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'dependent_taxpayer': 'Dependent taxpayer'})
        if status in ('married_filing_jointly', 'head_of_household', 'qualifying_surviving_spouse'):
            aa_tax = line_3 * 0.027 if line_3 <= dollars(75000) else (dollars(2025) + (line_3 - dollars(75000)) * 0.0294 if line_3 <= dollars(480000) else dollars(13932) + (line_3 - dollars(480000)) * 0.032)
        else:
            aa_tax = line_3 * 0.027 if line_3 <= dollars(50000) else (dollars(1350) + (line_3 - dollars(50000)) * 0.0294 if line_3 <= dollars(400000) else dollars(11640) + (line_3 - dollars(400000)) * 0.032)
        return value(round_rate(aa_tax / line_3, 6), evidence=[ev_form, ev_instr])
    form502_rate = semantic_value(context, "local_tax_rate", type="rate")
    if form502_rate is not None:
        return value(form502_rate, evidence=[ev_form, ev_instr])
    return no_value(evidence=[ev_form, ev_instr])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_21",
    type="money",
    mode="calculated",
    provides="part_a_local_tax_on_revised_taxable_net_income",
)
def form502cr_local_tax_on_revised_taxable_net_income(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_11",
        type="money",
    )
    local_rate = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_20",
        type="rate",
    )
    ev_line = embedded(
        "12. Local tax on amount on Line 3. Compute the Local tax that would be due on the revised taxable net income by"
    )
    ev_mult = embedded("multiplying Line 3 by your Local tax rate .0")
    ev_instr = instruction(
        "md.source_documents.2025_form_502cr.section_0003",
        "The local tax rate used on Line 12 to compute the local tax\nis the rate applicable to the revised taxable net income on\nLine 3.",
    )
    if line_3 is None:
        return no_value(evidence=[ev_line, ev_mult, ev_instr])
    if line_3 == 0:
        return value(dollars(0), evidence=[ev_line, ev_mult, ev_instr])
    if local_rate is None:
        return no_value(evidence=[ev_line, ev_mult, ev_instr])
    return value(
        round_dollars(line_3 * local_rate),
        evidence=[ev_line, ev_mult, ev_instr],
    )


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_22",
    type="money",
    mode="calculated",
    provides="tentative_local_tax_credit",
)
def form502cr_tentative_local_tax_credit(context):
    line_11 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_19",
        type="money",
    )
    line_12 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_21",
        type="money",
    )
    ev = embedded(
        "13. Tentative Local tax credit (Subtract Line 12 from Line 11). If less than zero, enter zero."
    )
    if line_11 is None or line_12 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), line_11 - line_12), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_23",
    type="money",
    mode="calculated",
    provides="tentative_total_tax_credit",
)
def form502cr_tentative_total_tax_credit(context):
    line_10 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_22",
        type="money",
        blank="zero",
    )
    ev = embedded("14. Tentative Total tax credit (Add Line 10 and Line 13.)")
    return value(line_10 + line_13, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_24",
    type="text",
    mode="user_entry",
)
def form502cr_other_state_code(context):
    val = fact(
        context,
        "other_state_code",
        type="text",
        label="State code for other state income tax paid",
        description="2-letter state code shown on tax return(s) filed with the other state",
    )
    ev = embedded(
        "15. Total state and local tax shown on tax return(s) filed with the state of (Enter 2-letter state code, code must be"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_25",
    type="money",
    mode="user_entry",
)
def form502cr_other_state_and_local_tax_liability(context):
    val = fact(
        context,
        "other_state_and_local_tax_liability",
        type="money",
        label="2025 income tax liability to other state and locality",
        description="Amount of 2025 income tax liability to the other state and locality after deducting personal exemptions",
    )
    ev = embedded(
        "Enter the amount of your 2025 income tax liability (after deducting"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_26",
    type="money",
    mode="calculated",
    provides="credit_for_tax_paid_to_other_state",
)
def form502cr_credit_for_tax_paid_to_other_state(context):
    line_14 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_23",
        type="money",
    )
    line_15 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_25",
        type="money",
    )
    ev = embedded(
        "16. Credit for income tax paid to other state and/or locality. Your credit for taxes paid to another state and/or locality"
    )
    if line_14 is None or line_15 is None:
        return no_value(evidence=[ev])
    return value(min(line_14, line_15), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_27",
    type="money",
    mode="calculated",
    provides="state_credit_for_tax_paid_to_other_state",
)
def form502cr_state_credit_for_tax_paid_to_other_state(context):
    line_10 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_18",
        type="money",
    )
    line_16 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_26",
        type="money",
    )
    ev = embedded(
        "State Credit for Income Tax Paid to other state (Lesser of Line 10 or Line 16). Enter on Line 1, Part AA."
    )
    if line_10 is None or line_16 is None:
        return no_value(evidence=[ev])
    return value(min(line_10, line_16), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_1.field_28",
    type="money",
    mode="calculated",
    provides="local_credit_for_tax_paid_to_other_state",
)
def form502cr_local_credit_for_tax_paid_to_other_state(context):
    line_16 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_26",
        type="money",
    )
    line_17 = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_27",
        type="money",
    )
    ev = embedded(
        "18. Local Credit for Income Tax Paid to other state (Subtract Line 17 from Line 16.) Enter on Line 1, Part BB."
    )
    if line_16 is None or line_17 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), line_16 - line_17), evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_1",
    type="text",
    mode="copied",
)
def form502cr_page_2_taxpayer_name(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer(s)",
    )
    ev = embedded("NAME")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_2",
    type="text",
    mode="copied",
)
def form502cr_page_2_taxpayer_ssn(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_1",
        type="text",
    )
    ev = embedded("SSN")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_3",
    type="money",
    mode="user_entry",
)
def form502cr_part_b_federal_adjusted_gross_income(context):
    val = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income",
        description="Federal adjusted gross income from Line 1 of Form 502",
    )
    ev = embedded(
        "Enter your federal adjusted gross income from Line 1 of Form 502."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_4",
    type="money",
    mode="user_entry",
)
def form502cr_part_b_federal_child_and_dependent_care_credit(context):
    val = fact(
        context,
        "federal_child_and_dependent_care_credit",
        type="money",
        label="Federal Child and Dependent Care Credit",
        description="Federal Child and Dependent Care Credit from federal Form 2441",
    )
    ev = embedded(
        "Enter your federal Child and Dependent Care Credit from federal Form 2441."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_5",
    type="rate",
    mode="calculated",
    provides="child_and_dependent_care_credit_rate",
)
def form502cr_child_and_dependent_care_credit_rate(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_3",
        type="money",
    )
    ev = embedded(
        "Enter the decimal amount from the chart in the instructions that applies to the amount on Line 1."
    )
    inst_4 = instruction(
        "md.source_documents.2025_form_502cr.section_0004",
        "determine the decimal amount to be entered on Line 3 of Part B.",
    )
    inst_chart = instruction(
        "md.source_documents.2025_form_502cr.section_0009",
        "CREDIT FOR CHILD AND DEPENDENT CARE EXPENSES CHART",
    )
    if line_1 is None:
        return no_value(evidence=[ev, inst_4, inst_chart])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status is None:
        return no_value(evidence=[ev, inst_4, inst_chart])
    if status == "married_filing_jointly":
        taxpayer_type = "married"
    else:
        taxpayer_type = "individual"
    fagi = max(dollars(0), line_1)
    rate = lookup(
        context,
        "md.form502cr.child_and_dependent_care_chart",
        keys=[taxpayer_type, fagi],
        type="rate",
        column="decimal_amount",
    )
    if rate is None:
        return no_value(evidence=[ev, inst_4, inst_chart])
    return value(rate, evidence=[ev, inst_4, inst_chart])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_6",
    type="money",
    mode="calculated",
    provides="child_and_dependent_care_credit",
)
def form502cr_child_and_dependent_care_credit(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_4",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_5",
        type="rate",
    )
    ev = embedded(
        "Multiply Line 2 by Line 3. Enter here and on Part AA, Line 2"
    )
    if line_2 is None or line_3 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_2 * line_3), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_7",
    type="text",
    mode="user_entry",
)
def form502cr_quality_teacher_facility_name_taxpayer_a(context):
    val = fact(
        context,
        "quality_teacher_school_system_or_facility_name.taxpayer_a",
        type="text",
        label="Maryland public school system or qualifying facility where employed and teach (Taxpayer A)",
    )
    ev_1 = embedded(
        "Enter the name of the Maryland public school system or a State or local correctional"
    )
    ev_2 = embedded("TAXPAYER A")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_8",
    type="text",
    mode="user_entry",
)
def form502cr_quality_teacher_facility_name_taxpayer_b(context):
    val = fact(
        context,
        "quality_teacher_school_system_or_facility_name.taxpayer_b",
        type="text",
        label="Maryland public school system or qualifying facility where employed and teach (Taxpayer B)",
    )
    ev_1 = embedded(
        "Enter the name of the Maryland public school system or a State or local correctional"
    )
    ev_2 = embedded("TAXPAYER B")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_9",
    type="text",
    mode="user_entry",
)
def form502cr_quality_teacher_tuition_institution_name(context):
    val = fact(
        context,
        "quality_teacher_tuition_institution_name",
        type="text",
        label="Enter amount of tuition paid to: Name of Institution(s)",
    )
    ev_1 = embedded("Enter amount of tuition paid to:")
    ev_2 = embedded("Name of Institution(s)")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_10",
    type="money",
    mode="user_entry",
)
def form502cr_quality_teacher_tuition_paid_taxpayer_a(context):
    val = fact(
        context,
        "quality_teacher_tuition_paid.taxpayer_a",
        type="money",
        label="Amount of tuition paid (Taxpayer A)",
    )
    ev_1 = embedded("Enter amount of tuition paid to:")
    ev_2 = embedded("TAXPAYER A")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_11",
    type="money",
    mode="user_entry",
)
def form502cr_quality_teacher_tuition_paid_taxpayer_b(context):
    val = fact(
        context,
        "quality_teacher_tuition_paid.taxpayer_b",
        type="money",
        label="Amount of tuition paid (Taxpayer B)",
    )
    ev_1 = embedded("Enter amount of tuition paid to:")
    ev_2 = embedded("TAXPAYER B")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_12",
    type="money",
    mode="user_entry",
)
def form502cr_quality_teacher_tuition_reimbursement_taxpayer_a(context):
    val = fact(
        context,
        "quality_teacher_tuition_reimbursement.taxpayer_a",
        type="money",
        label="Amount of tuition reimbursement (Taxpayer A)",
    )
    ev_1 = embedded("Enter amount of tuition reimbursement.")
    ev_2 = embedded("TAXPAYER A")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_13",
    type="money",
    mode="user_entry",
)
def form502cr_quality_teacher_tuition_reimbursement_taxpayer_b(context):
    val = fact(
        context,
        "quality_teacher_tuition_reimbursement.taxpayer_b",
        type="money",
        label="Amount of tuition reimbursement (Taxpayer B)",
    )
    ev_1 = embedded("Enter amount of tuition reimbursement.")
    ev_2 = embedded("TAXPAYER B")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_14",
    type="money",
    mode="calculated",
    provides="quality_teacher_net_tuition_taxpayer_a",
)
def form502cr_quality_teacher_net_tuition_taxpayer_a(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_10",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_12",
        type="money",
        blank="zero",
    )
    ev_line = embedded("Subtract Line 3 from Line 2.")
    ev_taxpayer = embedded("TAXPAYER A")
    if line_2 is None:
        return no_value(evidence=[ev_line, ev_taxpayer])
    return value(max(dollars(0), line_2 - line_3), evidence=[ev_line, ev_taxpayer])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_15",
    type="money",
    mode="calculated",
    provides="quality_teacher_net_tuition_taxpayer_b",
)
def form502cr_quality_teacher_net_tuition_taxpayer_b(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_11",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_13",
        type="money",
        blank="zero",
    )
    ev_line = embedded("Subtract Line 3 from Line 2.")
    ev_taxpayer = embedded("TAXPAYER B")
    if line_2 is None:
        return no_value(evidence=[ev_line, ev_taxpayer])
    return value(max(dollars(0), line_2 - line_3), evidence=[ev_line, ev_taxpayer])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_16",
    type="money",
    mode="calculated",
    provides="quality_teacher_incentive_credit_taxpayer_a",
)
def form502cr_quality_teacher_incentive_credit_taxpayer_a(context):
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_14",
        type="money",
    )
    ev_form = embedded("Enter the lesser of Line 4 or Line 5 here.")
    ev_taxpayer = embedded("TAXPAYER A")
    inst_5 = instruction(
        "md.source_documents.2025_form_502cr.section_0006",
        "The maximum amount of credit allowed is $1,500 for\n\neach qualifying individual.",
    )
    inst_6 = instruction(
        "md.source_documents.2025_form_502cr.section_0006",
        "The credit is limited to the amount paid less any reim-\n\nbursement up to the maximum amount allowed for each\nqualifying individual. Enter the lesser of Line 4 or Line 5.",
    )
    if line_4 is None:
        return no_value(evidence=[ev_form, ev_taxpayer, inst_5, inst_6])
    return value(
        min(line_4, dollars(1500)),
        evidence=[ev_form, ev_taxpayer, inst_5, inst_6],
    )


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_17",
    type="money",
    mode="calculated",
    provides="quality_teacher_incentive_credit_taxpayer_b",
)
def form502cr_quality_teacher_incentive_credit_taxpayer_b(context):
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_15",
        type="money",
    )
    ev_form = embedded("Enter the lesser of Line 4 or Line 5 here.")
    ev_taxpayer = embedded("TAXPAYER B")
    inst_5 = instruction(
        "md.source_documents.2025_form_502cr.section_0006",
        "The maximum amount of credit allowed is $1,500 for\n\neach qualifying individual.",
    )
    inst_6 = instruction(
        "md.source_documents.2025_form_502cr.section_0006",
        "The credit is limited to the amount paid less any reim-\n\nbursement up to the maximum amount allowed for each\nqualifying individual. Enter the lesser of Line 4 or Line 5.",
    )
    if line_4 is None:
        return no_value(evidence=[ev_form, ev_taxpayer, inst_5, inst_6])
    return value(
        min(line_4, dollars(1500)),
        evidence=[ev_form, ev_taxpayer, inst_5, inst_6],
    )


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_18",
    type="money",
    mode="calculated",
    provides="total_quality_teacher_incentive_credit",
)
def form502cr_total_quality_teacher_incentive_credit(context):
    line_6a = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_16",
        type="money",
    )
    line_6b = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_17",
        type="money",
    )
    ev_1 = embedded(
        "Total (Add amounts from Line 6, for Taxpayers A and B). Enter here and"
    )
    ev_2 = embedded("on Part AA, Line 3).")
    inst_7 = instruction(
        "md.source_documents.2025_form_502cr.section_0006",
        "Enter the total of Line 6, for Taxpayers A and B. Also en-\n\nter this amount on Part AA, Line 3.",
    )
    if line_6a is None and line_6b is None:
        return no_value(evidence=[ev_1, ev_2, inst_7])
    val_a = dollars(0) if line_6a is None else line_6a
    val_b = dollars(0) if line_6b is None else line_6b
    return value(val_a + val_b, evidence=[ev_1, ev_2, inst_7])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_19",
    type="money",
    mode="calculated",
    provides="aquaculture_oyster_floats_credit",
)
def form502cr_aquaculture_oyster_floats_credit(context):
    ev_form = embedded(
        "Enter the amount paid to purchase an aquaculture oyster float(s). Enter here and on Part AA, Line 4. This credit"
    )
    ev_inst_limit = instruction(
        "md.source_documents.2025_form_502cr.section_0007",
        "The credit amount is limited to the lesser of the individual’s\nstate tax liability for that year or the maximum allowable credit of\n$500. In the case of a joint return, each spouse must calculate their\nown state tax liability for limitation purposes.",
    )
    ev_inst_joint = instruction(
        "md.source_documents.2025_form_502cr.section_0007",
        "In\nthe case of a joint return, each spouse is entitled to claim the credit,\nprovided each spouse purchases or contributes to the purchase of\na float.",
    )
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status is None:
        return no_value(evidence=[ev_form, ev_inst_limit, ev_inst_joint])
    if status == "married_filing_jointly":
        taxpayer_paid = record(
            context,
            "aquaculture_oyster_floats_amount_paid_taxpayer",
            type="money",
            label="Amount you paid to purchase new aquaculture oyster float(s)",
            description="Amount paid from your purchase receipts for new buoyant aquaculture oyster float(s) designed to grow oysters at or under an individual homeowner's pier",
        )
        spouse_paid = record(
            context,
            "aquaculture_oyster_floats_amount_paid_spouse",
            type="money",
            label="Amount your spouse paid to purchase new aquaculture oyster float(s)",
            description="Amount paid by your spouse from purchase receipts for new buoyant aquaculture oyster float(s) designed to grow oysters at or under an individual homeowner's pier",
        )
        if taxpayer_paid is None and spouse_paid is None:
            return no_value(evidence=[ev_form, ev_inst_limit, ev_inst_joint])
        if taxpayer_paid is not None and taxpayer_paid > dollars(0):
            taxpayer_state_tax = fact(
                context,
                "aquaculture_oyster_floats_taxpayer_state_tax_liability",
                type="money",
                label="Your individual Maryland state tax liability for aquaculture oyster floats credit",
                description="Your individual Maryland state tax liability for the year calculated under Maryland Form 502, 504, 505, or 515 instructions",
            )
            if taxpayer_state_tax is None:
                return no_value(
                    evidence=[ev_form, ev_inst_limit, ev_inst_joint]
                )
            taxpayer_credit = max(
                dollars(0),
                min(taxpayer_paid, taxpayer_state_tax, dollars(500)),
            )
        else:
            taxpayer_credit = dollars(0)
        if spouse_paid is not None and spouse_paid > dollars(0):
            spouse_state_tax = fact(
                context,
                "aquaculture_oyster_floats_spouse_state_tax_liability",
                type="money",
                label="Your spouse's individual Maryland state tax liability for aquaculture oyster floats credit",
                description="Your spouse's individual Maryland state tax liability for the year calculated under Maryland Form 502, 504, 505, or 515 instructions",
            )
            if spouse_state_tax is None:
                return no_value(
                    evidence=[ev_form, ev_inst_limit, ev_inst_joint]
                )
            spouse_credit = max(
                dollars(0),
                min(spouse_paid, spouse_state_tax, dollars(500)),
            )
        else:
            spouse_credit = dollars(0)
        return value(
            taxpayer_credit + spouse_credit,
            evidence=[ev_form, ev_inst_limit, ev_inst_joint],
        )
    taxpayer_paid = record(
        context,
        "aquaculture_oyster_floats_amount_paid_taxpayer",
        type="money",
        label="Amount you paid to purchase new aquaculture oyster float(s)",
        description="Amount paid from your purchase receipts for new buoyant aquaculture oyster float(s) designed to grow oysters at or under an individual homeowner's pier",
    )
    if taxpayer_paid is None:
        return no_value(evidence=[ev_form, ev_inst_limit])
    if taxpayer_paid <= dollars(0):
        return value(dollars(0), evidence=[ev_form, ev_inst_limit])
    md_tax = semantic_value(context, "maryland_tax", type="money")
    add_cap_gain_tax = semantic_value(
        context, "additional_tax_on_net_capital_gain", type="money", blank="zero"
    )
    nr_total_md_tax = semantic_value(context, "total_maryland_tax", type="money")
    nr_md_tax = semantic_value(context, "maryland_nonresident_tax", type="money")
    if md_tax is not None:
        state_tax = md_tax + add_cap_gain_tax
    elif nr_total_md_tax is not None:
        state_tax = nr_total_md_tax
    elif nr_md_tax is not None:
        state_tax = nr_md_tax
    else:
        state_tax = fact(
            context,
            "aquaculture_oyster_floats_taxpayer_state_tax_liability",
            type="money",
            label="Your individual Maryland state tax liability for aquaculture oyster floats credit",
            description="Your individual Maryland state tax liability for the year calculated under Maryland Form 502, 504, 505, or 515 instructions",
        )
    if state_tax is None:
        return no_value(evidence=[ev_form, ev_inst_limit])
    credit = max(dollars(0), min(taxpayer_paid, state_tax, dollars(500)))
    return value(credit, evidence=[ev_form, ev_inst_limit])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_20",
    type="choice",
    mode="choice",
)
def form502cr_ltc_question_1_yes(context):
    ans = choice(
        context,
        "ltc_insured_had_insurance_prior_to_july_2000",
        label="Did the insured individual have long-term care insurance prior to July 1, 2000?",
        options={"yes": "Yes", "no": "No"},
    )
    ev_q = embedded(
        "Question 1 - Did the insured individual have long-term care insurance prior to July 1, 2000?. . . . . . . . . . . . ."
    )
    ev_opt = embedded("Yes")
    if ans == "yes":
        return value("yes", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_21",
    type="choice",
    mode="choice",
)
def form502cr_ltc_question_1_no(context):
    ans = choice(
        context,
        "ltc_insured_had_insurance_prior_to_july_2000",
        label="Did the insured individual have long-term care insurance prior to July 1, 2000?",
        options={"yes": "Yes", "no": "No"},
    )
    ev_q = embedded(
        "Question 1 - Did the insured individual have long-term care insurance prior to July 1, 2000?. . . . . . . . . . . . ."
    )
    ev_opt = embedded("No")
    if ans == "no":
        return value("no", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_22",
    type="choice",
    mode="choice",
)
def form502cr_ltc_question_2_yes(context):
    ans = choice(
        context,
        "ltc_credit_claimed_by_other_taxpayer",
        label="Is the credit being claimed for the insured individual in this year by any other taxpayer?",
        options={"yes": "Yes", "no": "No"},
    )
    ev_q = embedded(
        "Question 2 - Is the credit being claimed for the insured individual in this year by any other taxpayer?. . . . . . . . . ."
    )
    ev_opt = embedded("Yes")
    if ans == "yes":
        return value("yes", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_23",
    type="choice",
    mode="choice",
)
def form502cr_ltc_question_2_no(context):
    ans = choice(
        context,
        "ltc_credit_claimed_by_other_taxpayer",
        label="Is the credit being claimed for the insured individual in this year by any other taxpayer?",
        options={"yes": "Yes", "no": "No"},
    )
    ev_q = embedded(
        "Question 2 - Is the credit being claimed for the insured individual in this year by any other taxpayer?. . . . . . . . . ."
    )
    ev_opt = embedded("No")
    if ans == "no":
        return value("no", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_24",
    type="choice",
    mode="choice",
)
def form502cr_ltc_credit_claimed_in_prior_tax_year_yes(context):
    selected = choice(
        context,
        "ltc_credit_claimed_in_prior_tax_year",
        label="Has credit been claimed by anyone for the insured individual in any other tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_q = embedded(
        "Question 3 - Has credit been claimed by anyone for the insured individual in any other tax year?. . . . . . . . . . ."
    )
    ev_opt = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_25",
    type="choice",
    mode="choice",
)
def form502cr_ltc_credit_claimed_in_prior_tax_year_no(context):
    selected = choice(
        context,
        "ltc_credit_claimed_in_prior_tax_year",
        label="Has credit been claimed by anyone for the insured individual in any other tax year?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_q = embedded(
        "Question 3 - Has credit been claimed by anyone for the insured individual in any other tax year?. . . . . . . . . . ."
    )
    ev_opt = embedded("No")
    if selected == "no":
        return value("no", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_26",
    type="choice",
    mode="choice",
)
def form502cr_ltc_insured_nonresident_yes(context):
    selected = choice(
        context,
        "ltc_insured_nonresident",
        label="Is the insured individual for whom the credit is being claimed a nonresident of Maryland?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_q = embedded(
        "Question 4 - Is the insured individual for whom the credit is being claimed a nonresident of Maryland?. . . . . . . . ."
    )
    ev_opt = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_27",
    type="choice",
    mode="choice",
)
def form502cr_ltc_insured_nonresident_no(context):
    selected = choice(
        context,
        "ltc_insured_nonresident",
        label="Is the insured individual for whom the credit is being claimed a nonresident of Maryland?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    ev_q = embedded(
        "Question 4 - Is the insured individual for whom the credit is being claimed a nonresident of Maryland?. . . . . . . . ."
    )
    ev_opt = embedded("No")
    if selected == "no":
        return value("no", evidence=[ev_q, ev_opt])
    return no_value(evidence=[ev_q, ev_opt])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_28",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_name_insured_1(context):
    val = fact(
        context,
        "ltc_insured_name.insured_1",
        type="text",
        label="Name of qualifying insured individual (Line 1)",
    )
    ev_col = embedded("COLUMN A\nNAME OF QUALIFYING\nINSURED INDIVIDUAL")
    ev_line = embedded("1.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_29",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_name_insured_2(context):
    val = fact(
        context,
        "ltc_insured_name.insured_2",
        type="text",
        label="Name of qualifying insured individual (Line 2)",
    )
    ev_col = embedded("COLUMN A\nNAME OF QUALIFYING\nINSURED INDIVIDUAL")
    ev_line = embedded("2.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_30",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_name_insured_3(context):
    val = fact(
        context,
        "ltc_insured_name.insured_3",
        type="text",
        label="Name of qualifying insured individual (Line 3)",
    )
    ev_col = embedded("COLUMN A\nNAME OF QUALIFYING\nINSURED INDIVIDUAL")
    ev_line = embedded("3.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_31",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_name_insured_4(context):
    val = fact(
        context,
        "ltc_insured_name.insured_4",
        type="text",
        label="Name of qualifying insured individual (Line 4)",
    )
    ev_col = embedded("COLUMN A\nNAME OF QUALIFYING\nINSURED INDIVIDUAL")
    ev_line = embedded("4.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_32",
    type="whole_number",
    mode="user_entry",
)
def form502cr_ltc_insured_age_insured_4(context):
    val = fact(
        context,
        "ltc_insured_age.insured_4",
        type="whole_number",
        label="Age of qualifying insured individual (Line 4)",
    )
    ev_col = embedded("AGE")
    ev_line = embedded("4.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_33",
    type="whole_number",
    mode="user_entry",
)
def form502cr_ltc_insured_age_insured_3(context):
    val = fact(
        context,
        "ltc_insured_age.insured_3",
        type="whole_number",
        label="Age of qualifying insured individual (Line 3)",
    )
    ev_col = embedded("AGE")
    ev_line = embedded("3.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_34",
    type="whole_number",
    mode="user_entry",
)
def form502cr_ltc_insured_age_insured_1(context):
    val = fact(
        context,
        "ltc_insured_age.insured_1",
        type="whole_number",
        label="Age of qualifying insured individual (Line 1)",
    )
    ev_col = embedded("AGE")
    ev_line = embedded("1.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_35",
    type="whole_number",
    mode="user_entry",
)
def form502cr_ltc_insured_age_insured_2(context):
    val = fact(
        context,
        "ltc_insured_age.insured_2",
        type="whole_number",
        label="Age of qualifying insured individual (Line 2)",
    )
    ev_col = embedded("AGE")
    ev_line = embedded("2.")
    if val is None:
        return no_value(evidence=[ev_col, ev_line])
    return value(val, evidence=[ev_col, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_36",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_ssn_insured_2(context):
    val = fact(
        context,
        "ltc_insured_ssn.insured_2",
        type="text",
        label="Social Security number of qualifying insured individual (Line 2)",
    )
    ev_col1 = embedded("COLUMN B\nSOCIAL SECURITY")
    ev_col2 = embedded("NO. OF INSURED")
    ev_line = embedded("2.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_37",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_ssn_insured_1(context):
    val = fact(
        context,
        "ltc_insured_ssn.insured_1",
        type="text",
        label="Social Security number of qualifying insured individual (Line 1)",
    )
    ev_col1 = embedded("COLUMN B\nSOCIAL SECURITY")
    ev_col2 = embedded("NO. OF INSURED")
    ev_line = embedded("1.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_38",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_ssn_insured_3(context):
    val = fact(
        context,
        "ltc_insured_ssn.insured_3",
        type="text",
        label="Social Security number of qualifying insured individual (Line 3)",
    )
    ev_col1 = embedded("COLUMN B\nSOCIAL SECURITY")
    ev_col2 = embedded("NO. OF INSURED")
    ev_line = embedded("3.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_39",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_ssn_insured_4(context):
    val = fact(
        context,
        "ltc_insured_ssn.insured_4",
        type="text",
        label="Social Security number of qualifying insured individual (Line 4)",
    )
    ev_col1 = embedded("COLUMN B\nSOCIAL SECURITY")
    ev_col2 = embedded("NO. OF INSURED")
    ev_line = embedded("4.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_40",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_relationship_insured_1(context):
    val = fact(
        context,
        "ltc_insured_relationship.insured_1",
        type="text",
        label="Relationship of qualifying insured individual to taxpayer (Line 1)",
    )
    ev_col1 = embedded("COLUMN C\nRELATIONSHIP TO")
    ev_col2 = embedded("TAXPAYER")
    ev_line = embedded("1.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_41",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_relationship_insured_2(context):
    val = fact(
        context,
        "ltc_insured_relationship.insured_2",
        type="text",
        label="Relationship of qualifying insured individual to taxpayer (Line 2)",
    )
    ev_col1 = embedded("COLUMN C\nRELATIONSHIP TO")
    ev_col2 = embedded("TAXPAYER")
    ev_line = embedded("2.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_42",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_relationship_insured_3(context):
    val = fact(
        context,
        "ltc_insured_relationship.insured_3",
        type="text",
        label="Relationship of qualifying insured individual to taxpayer (Line 3)",
    )
    ev_col1 = embedded("COLUMN C\nRELATIONSHIP TO")
    ev_col2 = embedded("TAXPAYER")
    ev_line = embedded("3.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_43",
    type="text",
    mode="user_entry",
)
def form502cr_ltc_insured_relationship_insured_4(context):
    val = fact(
        context,
        "ltc_insured_relationship.insured_4",
        type="text",
        label="Relationship of qualifying insured individual to taxpayer (Line 4)",
    )
    ev_col1 = embedded("COLUMN C\nRELATIONSHIP TO")
    ev_col2 = embedded("TAXPAYER")
    ev_line = embedded("4.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_line])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_44",
    type="money",
    mode="user_entry",
)
def form502cr_ltc_insured_premium_paid_insured_2(context):
    val = fact(
        context,
        "ltc_insured_premium_paid.insured_2",
        type="money",
        label="COLUMN D AMOUNT OF PREMIUM PAID",
        description="Amount of premium paid for second qualifying insured individual",
    )
    ev_col1 = embedded("COLUMN D")
    ev_col2 = embedded("AMOUNT OF")
    ev_col3 = embedded("PREMIUM PAID")
    ev_line = embedded("2.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_col3, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_col3, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_45",
    type="money",
    mode="user_entry",
)
def form502cr_ltc_insured_premium_paid_insured_1(context):
    val = fact(
        context,
        "ltc_insured_premium_paid.insured_1",
        type="money",
        label="COLUMN D AMOUNT OF PREMIUM PAID",
        description="Amount of premium paid for first qualifying insured individual",
    )
    ev_col1 = embedded("COLUMN D")
    ev_col2 = embedded("AMOUNT OF")
    ev_col3 = embedded("PREMIUM PAID")
    ev_line = embedded("1.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_col3, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_col3, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_46",
    type="money",
    mode="user_entry",
)
def form502cr_ltc_insured_premium_paid_insured_3(context):
    val = fact(
        context,
        "ltc_insured_premium_paid.insured_3",
        type="money",
        label="COLUMN D AMOUNT OF PREMIUM PAID",
        description="Amount of premium paid for third qualifying insured individual",
    )
    ev_col1 = embedded("COLUMN D")
    ev_col2 = embedded("AMOUNT OF")
    ev_col3 = embedded("PREMIUM PAID")
    ev_line = embedded("3.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_col3, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_col3, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_47",
    type="money",
    mode="user_entry",
)
def form502cr_ltc_insured_premium_paid_insured_4(context):
    val = fact(
        context,
        "ltc_insured_premium_paid.insured_4",
        type="money",
        label="COLUMN D AMOUNT OF PREMIUM PAID",
        description="Amount of premium paid for fourth qualifying insured individual",
    )
    ev_col1 = embedded("COLUMN D")
    ev_col2 = embedded("AMOUNT OF")
    ev_col3 = embedded("PREMIUM PAID")
    ev_line = embedded("4.")
    if val is None:
        return no_value(evidence=[ev_col1, ev_col2, ev_col3, ev_line])
    return value(val, evidence=[ev_col1, ev_col2, ev_col3, ev_line])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_48",
    type="money",
    mode="calculated",
    provides="total_long_term_care_insurance_credit",
)
def form502cr_total_long_term_care_insurance_credit(context):
    ev_disq = embedded("5.\tTotal. Add the amounts in Column E. Enter here and on Part AA, Line 5. . . . . . . . . . . . . . . . . . . . 5.\t00")
    q1_yes = field(context, "md.source_documents.2025_form_502cr.page_2.field_20", type="choice")
    q2_yes = field(context, "md.source_documents.2025_form_502cr.page_2.field_22", type="choice")
    q3_yes = field(context, "md.source_documents.2025_form_502cr.page_2.field_24", type="choice")
    q4_yes = field(context, "md.source_documents.2025_form_502cr.page_2.field_26", type="choice")
    if q1_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or q4_yes == "yes":
        return value(dollars(0), evidence=[ev_disq])
    prem_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_45",
        type="money",
    )
    age_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_34",
        type="whole_number",
    )
    prem_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_44",
        type="money",
    )
    age_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_35",
        type="whole_number",
    )
    prem_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_46",
        type="money",
    )
    age_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_33",
        type="whole_number",
    )
    prem_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_47",
        type="money",
    )
    age_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_32",
        type="whole_number",
    )
    ev_add = embedded(
        "Add the amounts in Column E and enter the total on Line 5 (total) and on Part AA, Line 5."
    )
    ev_480 = embedded("• $480 for those insured who are 40 or less, as of 12/31/25")
    ev_500 = embedded("• $500 for those insured who are over age 40, as of 12/31/25")
    inst_line5 = instruction(
        "md.source_documents.2025_form_502cr.section_0011",
        "Add the amounts in Column E and enter the total on Line 5.\nAlso enter this amount on Part AA, Line 5.",
    )
    if prem_1 is None and prem_2 is None and prem_3 is None and prem_4 is None:
        return no_value(evidence=[ev_add, ev_480, ev_500, inst_line5])

    credit_1 = dollars(0)
    if prem_1 is not None:
        if age_1 is not None and age_1 > 40:
            credit_1 = min(prem_1, dollars(500))
        else:
            credit_1 = min(prem_1, dollars(480))

    credit_2 = dollars(0)
    if prem_2 is not None:
        if age_2 is not None and age_2 > 40:
            credit_2 = min(prem_2, dollars(500))
        else:
            credit_2 = min(prem_2, dollars(480))

    credit_3 = dollars(0)
    if prem_3 is not None:
        if age_3 is not None and age_3 > 40:
            credit_3 = min(prem_3, dollars(500))
        else:
            credit_3 = min(prem_3, dollars(480))

    credit_4 = dollars(0)
    if prem_4 is not None:
        if age_4 is not None and age_4 > 40:
            credit_4 = min(prem_4, dollars(500))
        else:
            credit_4 = min(prem_4, dollars(480))

    total = credit_1 + credit_2 + credit_3 + credit_4
    return value(total, evidence=[ev_add, ev_480, ev_500, inst_line5])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_49",
    type="money",
    mode="calculated",
    provides="ltc_insured_credit_amount_row_3",
)
def form502cr_ltc_insured_credit_amount_row_3(context):
    prem = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_46",
        type="money",
    )
    age = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_33",
        type="whole_number",
    )
    ev_480 = embedded("• $480 for those insured who are 40 or less, as of 12/31/25")
    ev_500 = embedded("• $500 for those insured who are over age 40, as of 12/31/25")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0011",
        "Enter in Column E the amount of premiums paid for each\nqualifying insured individual up to the maximum for that\nage group.",
    )
    if prem is None:
        return no_value(evidence=[ev_480, ev_500, inst])
    if age is not None and age > 40:
        return value(min(prem, dollars(500)), evidence=[ev_480, ev_500, inst])
    return value(min(prem, dollars(480)), evidence=[ev_480, ev_500, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_50",
    type="money",
    mode="calculated",
    provides="ltc_insured_credit_amount_row_2",
)
def form502cr_ltc_insured_credit_amount_row_2(context):
    prem = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_44",
        type="money",
    )
    age = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_35",
        type="whole_number",
    )
    ev_480 = embedded("• $480 for those insured who are 40 or less, as of 12/31/25")
    ev_500 = embedded("• $500 for those insured who are over age 40, as of 12/31/25")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0011",
        "Enter in Column E the amount of premiums paid for each\nqualifying insured individual up to the maximum for that\nage group.",
    )
    if prem is None:
        return no_value(evidence=[ev_480, ev_500, inst])
    if age is not None and age > 40:
        return value(min(prem, dollars(500)), evidence=[ev_480, ev_500, inst])
    return value(min(prem, dollars(480)), evidence=[ev_480, ev_500, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_51",
    type="money",
    mode="calculated",
    provides="ltc_insured_credit_amount_row_1",
)
def form502cr_ltc_insured_credit_amount_row_1(context):
    prem = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_45",
        type="money",
    )
    age = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_34",
        type="whole_number",
    )
    ev_480 = embedded("• $480 for those insured who are 40 or less, as of 12/31/25")
    ev_500 = embedded("• $500 for those insured who are over age 40, as of 12/31/25")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0011",
        "Enter in Column E the amount of premiums paid for each\nqualifying insured individual up to the maximum for that\nage group.",
    )
    if prem is None:
        return no_value(evidence=[ev_480, ev_500, inst])
    if age is not None and age > 40:
        return value(min(prem, dollars(500)), evidence=[ev_480, ev_500, inst])
    return value(min(prem, dollars(480)), evidence=[ev_480, ev_500, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_52",
    type="money",
    mode="calculated",
    provides="ltc_insured_credit_amount_row_4",
)
def form502cr_ltc_insured_credit_amount_row_4(context):
    prem = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_47",
        type="money",
    )
    age = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_32",
        type="whole_number",
    )
    ev_480 = embedded("• $480 for those insured who are 40 or less, as of 12/31/25")
    ev_500 = embedded("• $500 for those insured who are over age 40, as of 12/31/25")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0011",
        "Enter in Column E the amount of premiums paid for each\nqualifying insured individual up to the maximum for that\nage group.",
    )
    if prem is None:
        return no_value(evidence=[ev_480, ev_500, inst])
    if age is not None and age > 40:
        return value(min(prem, dollars(500)), evidence=[ev_480, ev_500, inst])
    return value(min(prem, dollars(480)), evidence=[ev_480, ev_500, inst])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_53",
    type="money",
    mode="user_entry",
)
def form502cr_easement_conveyance_amount_taxpayer_a(context):
    val = fact(
        context,
        "easement_conveyance_amount_and_carryover.taxpayer_a",
        type="money",
        label="Current-year conveyance amount and prior-year carryover (Taxpayer A)",
    )
    ev_1 = embedded("1.")
    ev_2 = embedded(
        "Enter the portion of the total current-year conveyance amount, and any"
    )
    ev_3 = embedded(
        "carryover from prior year(s), attributable to each taxpayer."
    )
    ev_4 = embedded("TAXPAYER A")
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4])
    return value(val, evidence=[ev_1, ev_2, ev_3, ev_4])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_54",
    type="money",
    mode="user_entry",
)
def form502cr_easement_conveyance_amount_taxpayer_b(context):
    val = fact(
        context,
        "easement_conveyance_amount_and_carryover.taxpayer_b",
        type="money",
        label="Current-year conveyance amount and prior-year carryover (Taxpayer B)",
    )
    ev_1 = embedded("1.")
    ev_2 = embedded(
        "Enter the portion of the total current-year conveyance amount, and any"
    )
    ev_3 = embedded(
        "carryover from prior year(s), attributable to each taxpayer."
    )
    ev_4 = embedded("TAXPAYER B")
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4])
    return value(val, evidence=[ev_1, ev_2, ev_3, ev_4])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_55",
    type="money",
    mode="user_entry",
)
def form502cr_easement_payment_received_taxpayer_a(context):
    val = fact(
        context,
        "easement_payment_received.taxpayer_a",
        type="money",
        label="Payment received for easement during 2025 (Taxpayer A)",
    )
    ev_1 = embedded("2.")
    ev_2 = embedded(
        "Enter the amount of any payment received for the easement by each"
    )
    ev_3 = embedded("taxpayer during 2025.")
    ev_4 = embedded("TAXPAYER A")
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4])
    return value(val, evidence=[ev_1, ev_2, ev_3, ev_4])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_56",
    type="money",
    mode="user_entry",
)
def form502cr_easement_payment_received_taxpayer_b(context):
    val = fact(
        context,
        "easement_payment_received.taxpayer_b",
        type="money",
        label="Payment received for easement during 2025 (Taxpayer B)",
    )
    ev_1 = embedded("2.")
    ev_2 = embedded(
        "Enter the amount of any payment received for the easement by each"
    )
    ev_3 = embedded("taxpayer during 2025.")
    ev_4 = embedded("TAXPAYER B")
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, ev_4])
    return value(val, evidence=[ev_1, ev_2, ev_3, ev_4])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_57",
    type="money",
    mode="calculated",
    provides="easement_net_conveyance_amount_taxpayer_a",
)
def form502cr_easement_net_conveyance_amount_taxpayer_a(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_53",
        type="money",
    )
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_55",
        type="money",
        blank="zero",
    )
    ev_line = embedded("Subtract Line 2 from Line 1.")
    ev_taxpayer = embedded("TAXPAYER A")
    if line_1 is None:
        return no_value(evidence=[ev_line, ev_taxpayer])
    return value(max(dollars(0), line_1 - line_2), evidence=[ev_line, ev_taxpayer])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_58",
    type="money",
    mode="calculated",
    provides="easement_net_conveyance_amount_taxpayer_b",
)
def form502cr_easement_net_conveyance_amount_taxpayer_b(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_54",
        type="money",
    )
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_56",
        type="money",
        blank="zero",
    )
    ev_line = embedded("Subtract Line 2 from Line 1.")
    ev_taxpayer = embedded("TAXPAYER B")
    if line_1 is None:
        return no_value(evidence=[ev_line, ev_taxpayer])
    return value(max(dollars(0), line_1 - line_2), evidence=[ev_line, ev_taxpayer])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_59",
    type="money",
    mode="calculated",
    provides="easement_credit_limit_taxpayer_a",
)
def form502cr_easement_credit_limit_taxpayer_a(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_57",
        type="money",
    )
    ev_line1 = embedded(
        "Enter the amount from Line 21, 21a, and 21b of Form 502; Line 32e of Form 505; Line 33 and 33a"
    )
    ev_line2 = embedded(
        "of Form 515; Line 14 of Form 504 or $5,000, whichever is less. See instructions. ..4."
    )
    ev_taxpayer = embedded("TAXPAYER A")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0012",
        "maximum allowable credit of $5,000,",
    )
    if line_3 is None:
        return no_value(evidence=[ev_line1, ev_line2, ev_taxpayer, inst])

    maryland_tax = semantic_value(context, "maryland_tax", type="money")
    total_maryland_tax = semantic_value(context, "total_maryland_tax", type="money")
    additional_tax = semantic_value(
        context, "additional_tax_on_net_capital_gain", type="money", blank="zero"
    )
    recapture_tax = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recapture of Student Loan Debt Relief Tax Credit",
    )

    if maryland_tax is not None:
        tax = maryland_tax + additional_tax
        if recapture_tax is not None:
            tax = tax + recapture_tax
    elif total_maryland_tax is not None:
        tax = total_maryland_tax
    else:
        return no_value(evidence=[ev_line1, ev_line2, ev_taxpayer, inst])

    limit = min(max(dollars(0), tax), dollars(5000))
    return value(limit, evidence=[ev_line1, ev_line2, ev_taxpayer, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_60",
    type="money",
    mode="calculated",
    provides="easement_credit_limit_taxpayer_b",
)
def form502cr_easement_credit_limit_taxpayer_b(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_58",
        type="money",
    )
    ev_line1 = embedded(
        "Enter the amount from Line 21, 21a, and 21b of Form 502; Line 32e of Form 505; Line 33 and 33a"
    )
    ev_line2 = embedded(
        "of Form 515; Line 14 of Form 504 or $5,000, whichever is less. See instructions. ..4."
    )
    ev_taxpayer = embedded("TAXPAYER B")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0012",
        "maximum allowable credit of $5,000,",
    )
    if line_3 is None:
        return no_value(evidence=[ev_line1, ev_line2, ev_taxpayer, inst])

    maryland_tax = semantic_value(context, "maryland_tax", type="money")
    total_maryland_tax = semantic_value(context, "total_maryland_tax", type="money")
    additional_tax = semantic_value(
        context, "additional_tax_on_net_capital_gain", type="money", blank="zero"
    )
    recapture_tax = fact(
        context,
        "recapture_student_loan_debt_relief_tax_credit",
        type="money",
        label="Recapture of Student Loan Debt Relief Tax Credit",
    )

    if maryland_tax is not None:
        tax = maryland_tax + additional_tax
        if recapture_tax is not None:
            tax = tax + recapture_tax
    elif total_maryland_tax is not None:
        tax = total_maryland_tax
    else:
        return no_value(evidence=[ev_line1, ev_line2, ev_taxpayer, inst])

    limit = min(max(dollars(0), tax), dollars(5000))
    return value(limit, evidence=[ev_line1, ev_line2, ev_taxpayer, inst])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_61",
    type="money",
    mode="calculated",
    provides="easement_credit_taxpayer_a",
)
def form502cr_easement_credit_taxpayer_a(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_57",
        type="money",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_59",
        type="money",
    )
    ev_1 = embedded(
        "Enter the lesser of Line 3 or 4 here. (If you itemize deductions,"
    )
    ev_2 = embedded(
        "see Instruction 14.). . . . . . . . . . . . . . . . . . . . 5."
    )
    ev_3 = embedded("TAXPAYER A")
    if line_3 is None or line_4 is None:
        return no_value(evidence=[ev_1, ev_2, ev_3])
    return value(min(line_3, line_4), evidence=[ev_1, ev_2, ev_3])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_62",
    type="money",
    mode="calculated",
    provides="easement_credit_taxpayer_b",
)
def form502cr_easement_credit_taxpayer_b(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_58",
        type="money",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_60",
        type="money",
    )
    ev_1 = embedded(
        "Enter the lesser of Line 3 or 4 here. (If you itemize deductions,"
    )
    ev_2 = embedded(
        "see Instruction 14.). . . . . . . . . . . . . . . . . . . . 5."
    )
    ev_3 = embedded("TAXPAYER B")
    if line_3 is None or line_4 is None:
        return no_value(evidence=[ev_1, ev_2, ev_3])
    return value(min(line_3, line_4), evidence=[ev_1, ev_2, ev_3])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_63",
    type="money",
    mode="calculated",
    provides="total_easement_credit",
)
def form502cr_total_easement_credit(context):
    line_5a = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_61",
        type="money",
    )
    line_5b = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_62",
        type="money",
    )
    ev_1 = embedded(
        "Total (Add amounts from Line 5 for Taxpayers A and B). Enter here and on Part AA, Line 6. . . . . . . ."
    )
    ev_2 = embedded("6.")
    if line_5a is None and line_5b is None:
        return no_value(evidence=[ev_1, ev_2])
    val_a = dollars(0) if line_5a is None else line_5a
    val_b = dollars(0) if line_5b is None else line_5b
    return value(val_a + val_b, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_2.field_64",
    type="money",
    mode="calculated",
    provides="easement_excess_credit_carryover",
)
def form502cr_easement_excess_credit_carryover(context):
    line_3a = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_57",
        type="money",
        blank="zero",
    )
    line_3b = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_58",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_63",
        type="money",
    )
    ev = embedded(
        "Excess credit carryover. Subtract Line 6 from the sum of Lines 3A and 3B. . . . . . . . . . . . . . . . 7."
    )
    if line_6 is None:
        return no_value(evidence=[ev])
    return value(max(dollars(0), (line_3a + line_3b) - line_6), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_1",
    type="text",
    mode="copied",
)
def form502cr_page_3_name(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Taxpayer name",
    )
    ev = embedded("NAME")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_2",
    type="text",
    mode="copied",
)
def form502cr_page_3_taxpayer_ssn(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_1",
        type="text",
    )
    ev = embedded("SSN")
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_3",
    type="whole_number",
    mode="user_entry",
)
def form502cr_venison_donation_deer_count(context):
    val = fact(
        context,
        "venison_donation_deer_count",
        type="whole_number",
        label="Number of antlerless deer donated",
    )
    ev = embedded("Number of antlerless deer donated")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0013",
        "Individuals who hunt and harvest antlerless deer and then\ndonate the processed meat to an organization exempt from\ntaxation under § 501(c)(3) of the Internal Revenue Code may\nclaim a credit against their State personal income tax.",
    )
    if val is None:
        return no_value(evidence=[ev, inst])
    return value(val, evidence=[ev, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_4",
    type="money",
    mode="calculated",
    provides="venison_donation_credit",
)
def form502cr_venison_donation_credit(context):
    deer_count = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_3",
        type="whole_number",
    )
    ev_form = embedded(
        "1.Enter the amount up to $75 per donated deer of qualified expenses to butcher and process an antlerless deer for\nhuman consumption. Enter here and on Part AA, Line 7. This credit is limited. See Instructions."
    )
    ev_inst = instruction(
        "md.source_documents.2025_form_502cr.section_0013",
        "The\ncredit amount is $75 per donated deer. The maximum credit\namount is $300 unless the individual harvested the deer in ac-\ncordance with a Deer Management Permit. No portion of the\ncredit can be carried forward or exceed the amount incurred to\nbutcher and process the donated deer.",
    )
    if deer_count is None:
        return no_value(evidence=[ev_form, ev_inst])
    if deer_count <= 0:
        return value(dollars(0), evidence=[ev_form, ev_inst])
    expenses = record(
        context,
        "venison_donation_qualified_expenses",
        type="money",
        label="Qualified expenses incurred to butcher and process donated antlerless deer",
        description="Amount incurred from your receipts/records to butcher and process donated antlerless deer for human consumption",
    )
    if expenses is None:
        return no_value(evidence=[ev_form, ev_inst])
    base_credit = min(max(dollars(0), expenses), deer_count * dollars(75))
    if base_credit > dollars(300):
        has_permit = fact(
            context,
            "venison_donation_deer_management_permit",
            type="boolean",
            label="Harvested deer in accordance with a Deer Management Permit?",
            description="Whether the donated antlerless deer were harvested in accordance with a Deer Management Permit",
        )
        if has_permit is None:
            return no_value(evidence=[ev_form, ev_inst])
        if not has_permit:
            return value(dollars(300), evidence=[ev_form, ev_inst])
    return value(base_credit, evidence=[ev_form, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_5",
    type="money",
    mode="user_entry",
)
def form502cr_excess_citc_carryover(context):
    val = fact(
        context,
        "excess_citc_carryover",
        type="money",
        label="Excess CITC Carryover from 2024",
        description="Amount of excess Community Investment Tax Credit (CITC) carryover from 2024",
    )
    ev = embedded("1. Enter the amount of Excess CITC Carryover from 2024.")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0014",
        "Line 1 Enter the amount of excess CITC carryover from 2024.",
    )
    if val is None:
        return no_value(evidence=[ev, inst])
    return value(val, evidence=[ev, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_6",
    type="money",
    mode="user_entry",
)
def form502cr_citc_approved_contributions(context):
    val = fact(
        context,
        "citc_approved_contributions",
        type="money",
        label="Amount of approved contributions",
        description="Amount of approved contributions for the Community Investment Tax Credit",
    )
    ev = embedded("2. Amount of approved contributions.")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0014",
        "Line 2 Enter the amount of approved contributions on Line 2.",
    )
    if val is None:
        return no_value(evidence=[ev, inst])
    return value(val, evidence=[ev, inst])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_7",
    type="money",
    mode="calculated",
    provides="citc_fifty_percent_contributions",
)
def form502cr_citc_fifty_percent_contributions(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_6",
        type="money",
    )
    ev = embedded("3. Enter 50% of Line 2..")
    if line_2 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_2 * 0.5), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_8",
    type="money",
    mode="calculated",
    provides="citc_limited_credit",
)
def form502cr_citc_limited_credit(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_7",
        type="money",
    )
    ev = embedded("4. Enter the amount from Line 3 or $250,000, whichever is less.")
    if line_3 is None:
        return no_value(evidence=[ev])
    return value(min(line_3, dollars(250000)), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_9",
    type="money",
    mode="calculated",
    provides="community_investment_tax_credit",
)
def form502cr_community_investment_tax_credit(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_5",
        type="money",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_8",
        type="money",
    )
    ev = embedded("5. Add Line 1 and Line 4. Enter the result here and on Part AA, Line 8")
    if line_1 is None and line_4 is None:
        return no_value(evidence=[ev])
    val_1 = dollars(0) if line_1 is None else line_1
    val_4 = dollars(0) if line_4 is None else line_4
    return value(val_1 + val_4, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_10",
    type="money",
    mode="user_entry",
)
def form502cr_excess_endow_maryland_credit_carryover(context):
    val = fact(
        context,
        "excess_endow_maryland_credit_carryover",
        type="money",
        label="Enter the amount of Excess Endow Maryland Tax Credit Carryover from 2024",
    )
    ev = embedded(
        "1. Enter the amount of Excess Endow Maryland Tax Credit Carryover from 2024"
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_11",
    type="money",
    mode="user_entry",
)
def form502cr_endow_maryland_approved_donation(context):
    val = fact(
        context,
        "endow_maryland_approved_donation",
        type="money",
        label="Amount of approved donation to a qualified permanent endowment fund.",
    )
    ev = embedded(
        "2. Amount of approved donation to a qualified permanent endowment fund."
    )
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_12",
    type="money",
    mode="calculated",
    provides="endow_maryland_twenty_five_percent_donation",
)
def form502cr_endow_maryland_twenty_five_percent_donation(context):
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_11",
        type="money",
    )
    ev = embedded("3. Enter 25% of Line 2")
    if line_2 is None:
        return no_value(evidence=[ev])
    return value(round_dollars(line_2 * 0.25), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_13",
    type="money",
    mode="calculated",
    provides="endow_maryland_limited_credit",
)
def form502cr_endow_maryland_limited_credit(context):
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_12",
        type="money",
    )
    ev = embedded("4. Enter the amount from Line 3 or $50,000, whichever is less.")
    if line_3 is None:
        return no_value(evidence=[ev])
    return value(min(line_3, dollars(50000)), evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_14",
    type="money",
    mode="calculated",
    provides="endow_maryland_tax_credit",
)
def form502cr_endow_maryland_tax_credit(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_10",
        type="money",
    )
    line_4 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_13",
        type="money",
    )
    ev = embedded(
        "5. Add Line 1 and Line 4. Enter the result here and on Part AA, Line 9"
    )
    if line_1 is None and line_4 is None:
        return no_value(evidence=[ev])
    val_1 = dollars(0) if line_1 is None else line_1
    val_4 = dollars(0) if line_4 is None else line_4
    return value(val_1 + val_4, evidence=[ev])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_15",
    type="money",
    mode="user_entry",
)
def form502cr_physician_preceptorship_credit(context):
    val = fact(
        context,
        "physician_preceptorship_credit",
        type="money",
        label="Physician Preceptorship Tax Credit: Enter amount certified by Maryland Department of Health (See Instructions for specific requirements.)",
    )
    ev_1 = embedded(
        "Physician Preceptorship Tax Credit: Enter amount certified by Maryland Department of Health"
    )
    ev_2 = embedded("(See Instructions for specific requirements.)")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_16",
    type="money",
    mode="user_entry",
)
def form502cr_nurse_practitioner_preceptorship_credit(context):
    val = fact(
        context,
        "nurse_practitioner_preceptorship_credit",
        type="money",
        label="Nurse Practitioner Preceptorship Tax Credit: Enter amount certified by Maryland Department of Health (See Instructions for specific requirements.)",
    )
    ev_1 = embedded(
        "Nurse Practitioner Preceptorship Tax Credit: Enter amount certified by Maryland Department of Health"
    )
    ev_2 = embedded("(See Instructions for specific requirements.)")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_17",
    type="money",
    mode="user_entry",
)
def form502cr_physician_assistant_preceptorship_credit(context):
    val = fact(
        context,
        "physician_assistant_preceptorship_credit",
        type="money",
        label="Physician Assistant Preceptorship Tax Credit: Enter amount certified by Maryland Department of Health (See Instructions for specific requirements).",
    )
    ev_1 = embedded(
        "Physician Assistant Preceptorship Tax Credit: Enter amount certified by Maryland Department of Health"
    )
    ev_2 = embedded("(See Instructions for specific requirements).")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_18",
    type="money",
    mode="calculated",
    provides="total_preceptorship_tax_credit",
)
def form502cr_total_preceptorship_tax_credit(context):
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_15",
        type="money",
    )
    line_2 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_16",
        type="money",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_17",
        type="money",
    )
    ev = embedded("Add Line 1, 2, and 3. Enter the result here and on Part AA, Line 10")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0016",
        "Line 4 Add Line 1, 2, and 3. Enter the result on Line 4 and on",
    )
    if line_1 is None and line_2 is None and line_3 is None:
        return no_value(evidence=[ev, inst])
    val_1 = dollars(0) if line_1 is None else line_1
    val_2 = dollars(0) if line_2 is None else line_2
    val_3 = dollars(0) if line_3 is None else line_3
    return value(val_1 + val_2 + val_3, evidence=[ev, inst])

@field_rule(target='md.source_documents.2025_form_502cr.page_3.field_19', type='money', mode='user_entry')
def form502cr_independent_living_tax_credit(context):
    val = fact(context, 'independent_living_tax_credit', type='money', label='Credit (Certified by the Maryland Department of Housing and Community Development)', description='Independent Living Tax Credit certified by the Maryland Department of Housing and Community Development')
    ev_1 = embedded('Credit (Certified by the Maryland Department of Housing and Community Development)')
    ev_2 = embedded('Enter here and on Part AA, Line 11.')
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(target='md.source_documents.2025_form_502cr.page_3.field_20', type='money', mode='user_entry')
def form502cr_hbcu_endowments_tax_credit(context):
    val = fact(context, 'hbcu_endowments_tax_credit', type='money', label='Credit (Certified by the Office of The Comptroller)', description='Endowments of Maryland Historically Black Colleges and Universities Tax Credit certified by the Office of The Comptroller')
    ev = embedded('1. Credit (Certified by the Office of The Comptroller). Enter here and on Part AA Line 12..')
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_502cr.page_3.field_21', type='money', mode='calculated', provides='senior_tax_credit')
def form502cr_senior_tax_credit(context):
    ev_line = embedded('1. Enter the credit claimed here and on Part AA, Line 13 (See Instructions).')
    inst_1 = instruction('md.source_documents.2025_form_502cr.section_0017', "A resident individual who is at least age 65 may claim a nonre-\nfundable credit against the State income tax if the taxpayer's\nfederal adjusted gross income does not exceed $100,000.")
    inst_2 = instruction('md.source_documents.2025_form_502cr.section_0017', 'The\namount of the tax credit is equal to $1,000. For married filing\njointly, qualifying surviving spouse, and head of household\nwhose federal adjusted gross income does not exceed $150,000,\nthe credit amount is $1,750 (reduced to $1,000 if only one\nspouse filing jointly is at least age 65).')
    evidence = [ev_line, inst_1, inst_2]
    nr_agi = semantic_value(context, 'adjusted_gross_income_maryland', type='money')
    if nr_agi is not None:
        return no_value(evidence=evidence)
    fagi = field(context, 'md.source_documents.2025_form_502cr.page_2.field_3', type='money')
    if fagi is None:
        fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return.')
    if fagi is None:
        return no_value(evidence=evidence)
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status is None:
        return no_value(evidence=evidence)
    if status in ('married_filing_jointly', 'qualifying_surviving_spouse', 'head_of_household'):
        if fagi > dollars(150000):
            return no_value(evidence=evidence)
        taxpayer_65 = fact(context, 'exemption_age_65_or_over_taxpayer', type='boolean', label='Taxpayer is 65 or over')
        if taxpayer_65 is None:
            tp_dob = fact(context, 'taxpayer_date_of_birth', type='date', label='Taxpayer date of birth')
            taxpayer_65 = tp_dob is not None and tp_dob <= date("1961-01-01")
        if status == 'married_filing_jointly':
            spouse_65 = fact(context, 'exemption_age_65_or_over_spouse', type='boolean', label='Spouse is 65 or over')
            if spouse_65 is None:
                sp_dob = fact(context, 'spouse_date_of_birth', type='date', label='Spouse date of birth')
                spouse_65 = sp_dob is not None and sp_dob <= date("1961-01-01")
            if taxpayer_65 and spouse_65:
                return value(dollars(1750), evidence=evidence)
            if taxpayer_65 or spouse_65:
                return value(dollars(1000), evidence=evidence)
            return no_value(evidence=evidence)
        if taxpayer_65:
            return value(dollars(1750), evidence=evidence)
        return no_value(evidence=evidence)
    if fagi > dollars(100000):
        return no_value(evidence=evidence)
    taxpayer_65 = fact(context, 'exemption_age_65_or_over_taxpayer', type='boolean', label='Taxpayer is 65 or over')
    if taxpayer_65 is None:
        tp_dob = fact(context, 'taxpayer_date_of_birth', type='date', label='Taxpayer date of birth')
        taxpayer_65 = tp_dob is not None and tp_dob <= date("1961-01-01")
    if taxpayer_65:
        return value(dollars(1000), evidence=evidence)
    return no_value(evidence=evidence)

@field_rule(target='md.source_documents.2025_form_502cr.page_3.field_22', type='money', mode='copied')
def form502cr_part_aa_line_1(context):
    val = field(context, 'md.source_documents.2025_form_502cr.page_1.field_27', type='money')
    ev = embedded('1. Enter the amount from Part A, Line 17 (If more than one state, see Instructions.)')
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_502cr.page_3.field_23', type='money', mode='copied')
def form502cr_part_aa_line_2(context):
    val = field(context, 'md.source_documents.2025_form_502cr.page_2.field_6', type='money')
    ev = embedded('2. Enter the amount from Part B, Line 4')
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_24",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_3(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_18",
        type="money",
    )
    ev_1 = embedded("3.\tEnter the amount from Part C, Line 7 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 3.\t00")
    ev_2 = embedded("Enter the amount from Part C, Line 7")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0006",
        "Enter the total of Line 6, for Taxpayers A and B. Also en-\n\nter this amount on Part AA, Line 3.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, inst])
    return value(val, evidence=[ev_1, ev_2, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_25",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_4(context):
    ev_1 = embedded("4.\tEnter the amount from Part D, Line 1 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 4.\t00")
    ev_2 = embedded("Enter the amount from Part D, Line 1")
    val = field(context, "md.source_documents.2025_form_502cr.page_2.field_19", type="money")
    if val is None:
        val = fact(
            context,
            "part_aa_aquaculture_oyster_floats_credit",
            type="money",
            label="Enter the amount from Part D, Line 1",
        )
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_26",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_5(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_48",
        type="money",
    )
    ev_1 = embedded("5.\tEnter the amount from Part E, Line 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 5.\t00")
    ev_2 = embedded("Enter the amount from Part E, Line 5")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0011",
        "Add the amounts in Column E and enter the total on Line 5.\nAlso enter this amount on Part AA, Line 5.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, inst])
    return value(val, evidence=[ev_1, ev_2, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_27",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_6(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_2.field_63",
        type="money",
    )
    ev_1 = embedded("6.\tEnter the amount from Part F, Line 6 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 6.\t00")
    ev_2 = embedded("Enter the amount from Part F, Line 6")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_28",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_7(context):
    ev_1 = embedded("7.\tEnter the amount from Part G, Line 1. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 7.\t00")
    ev_2 = embedded("Enter the amount from Part G, Line 1.")
    val = field(context, "md.source_documents.2025_form_502cr.page_3.field_4", type="money")
    if val is None:
        val = fact(
            context,
            "part_aa_venison_donation_credit",
            type="money",
            label="Enter the amount from Part G, Line 1.",
        )
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_29",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_8(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_9",
        type="money",
    )
    ev_1 = embedded(
        "8.\tEnter the amount from Part H, Line 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 8.\t00"
    )
    ev_2 = embedded("Enter the amount from Part H, Line 5")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_30",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_9(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_14",
        type="money",
    )
    ev_1 = embedded(
        "9.\tEnter the amount from Part I, Line 5 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9.\t00"
    )
    ev_2 = embedded("Enter the amount from Part I, Line 5")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_31",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_10(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_18",
        type="money",
    )
    ev_1 = embedded(
        "10.\tEnter the amount from Part J, Line 4 . . . . . . . . . . . . . . . . . . . . . . . 10.\t00"
    )
    ev_2 = embedded("Enter the amount from Part J, Line 4")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_32",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_11(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_19",
        type="money",
    )
    ev_1 = embedded(
        "11.\tEnter the amount from Part K, Line 1 . . . . . . . . . . . . . . . . . . . . . . 11.\t00"
    )
    ev_2 = embedded("Enter the amount from Part K, Line 1")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_3.field_33",
    type="money",
    mode="copied",
)
def form502cr_part_aa_line_12(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_3.field_20",
        type="money",
    )
    ev_1 = embedded(
        "12.\tEnter the amount from Part L, Line 1. . . . . . . . . . . . . . . . . . . . . . . 12.\t00"
    )
    ev_2 = embedded("Enter the amount from Part L, Line 1.")
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(target='md.source_documents.2025_form_502cr.page_3.field_34', type='money', mode='copied')
def form502cr_part_aa_line_13(context):
    val = field(context, 'md.source_documents.2025_form_502cr.page_3.field_21', type='money')
    ev_1 = embedded('13.\tEnter the amount from Part M, Line 1 . . . . . . . . . . . . . . . . . . . . . . 13.\t00')
    ev_2 = embedded('Enter the amount from Part M, Line 1')
    if val is None:
        return no_value(evidence=[ev_1, ev_2])
    return value(val, evidence=[ev_1, ev_2])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_1', type='money', mode='calculated', provides='part_aa_total_credits')
def form502cr_part_aa_total_credits(context):
    l1 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_22', type='money')
    l2 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_23', type='money')
    l3 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_24', type='money')
    l4 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_25', type='money')
    l5 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_26', type='money')
    l6 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_27', type='money')
    l7 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_28', type='money')
    l8 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_29', type='money')
    l9 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_30', type='money')
    l10 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_31', type='money')
    l11 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_32', type='money')
    l12 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_33', type='money')
    l13 = field(context, 'md.source_documents.2025_form_502cr.page_3.field_34', type='money')
    ev_1 = embedded('14. Total (Add Lines 1 through 13.) Enter this amount on Line 24 of Form 502; Line 15 of Form 504;')
    ev_2 = embedded('Line 34 of Form 505 or Line 35 of Form 515. . . . . . . . . . . . . . . . . . . . . . . . . . 14.')
    inst = instruction('md.source_documents.2025_form_502cr.section_0018', 'This part is to summarize Parts A through M. If the total from\nPart AA, Line 14 exceeds the state tax, the excess will not be\nrefunded.')
    evidence = [ev_1, ev_2, inst]
    if l1 is None and l2 is None and (l3 is None) and (l4 is None) and (l5 is None) and (l6 is None) and (l7 is None) and (l8 is None) and (l9 is None) and (l10 is None) and (l11 is None) and (l12 is None) and (l13 is None):
        return no_value(evidence=[ev_1, ev_2, inst])
    v1 = dollars(0) if l1 is None else l1
    v2 = dollars(0) if l2 is None else l2
    v3 = dollars(0) if l3 is None else l3
    v4 = dollars(0) if l4 is None else l4
    v5 = dollars(0) if l5 is None else l5
    v6 = dollars(0) if l6 is None else l6
    v7 = dollars(0) if l7 is None else l7
    v8 = dollars(0) if l8 is None else l8
    v9 = dollars(0) if l9 is None else l9
    v10 = dollars(0) if l10 is None else l10
    v11 = dollars(0) if l11 is None else l11
    v12 = dollars(0) if l12 is None else l12
    v13 = dollars(0) if l13 is None else l13
    total = v1 + v2 + v3 + v4 + v5 + v6 + v7 + v8 + v9 + v10 + v11 + v12 + v13
    return value(total, evidence=[ev_1, ev_2, inst])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_2', type='text', mode='copied')
def form502cr_page_4_name(context):
    val = fact(context, 'taxpayer_name', type='text', label='Taxpayer name')
    ev = embedded('NAME')
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_3', type='text', mode='copied')
def form502cr_page_4_ssn(context):
    val = fact(context, 'taxpayer_ssn', type='text', label='Social Security Number')
    ev = embedded('SSN')
    if val is None:
        return no_value(evidence=[ev])
    return value(val, evidence=[ev])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_4",
    type="money",
    mode="copied",
)
def form502cr_part_bb_line_1(context):
    val = field(
        context,
        "md.source_documents.2025_form_502cr.page_1.field_28",
        type="money",
    )
    ev_1 = embedded("PART BB – LOCAL INCOME TAX CREDIT SUMMARY")
    ev_2 = embedded(
        "Enter the amount from Part A, Line 18 (If more than one state, see Instructions.). . . . . . . . . . . . . 1."
    )
    ev_inst = instruction(
        "md.source_documents.2025_form_502cr.section_0019",
        "This part is to summarize the total local tax credit available\nfrom Part A.",
    )
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_inst])
    return value(val, evidence=[ev_1, ev_2, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_5",
    type="money",
    mode="calculated",
    provides="student_loan_debt_relief_tax_credit",
)
def form502cr_student_loan_debt_relief_tax_credit(context):
    certified_amount = fact(
        context,
        "mhec_certified_student_loan_debt_relief_credit",
        type="money",
        label="Student Loan Debt Relief Tax Credit certified by the Maryland Higher Education Commission",
        description="Amount of the Student Loan Debt Relief Tax Credit certified by the Maryland Higher Education Commission on your tax credit certificate",
    )
    ev_form = embedded(
        "Student Loan Debt Relief Tax Credit (See Instructions.). Enter the amount and attach certification. . . . . ."
    )
    ev_inst_limit = instruction(
        "md.source_documents.2025_form_502cr.section_0021",
        "The\namount of any tax credit approved by the Maryland\nHigher Education Commission may not exceed $5,000.",
    )
    ev_inst_specific = instruction(
        "md.source_documents.2025_form_502cr.section_0022",
        "SPECIFIC INSTRUCTIONS\nEnter the amount of the certified tax credit by the\nMaryland Higher Education Commission on Line 1.",
    )
    if certified_amount is None:
        return no_value(evidence=[ev_form, ev_inst_limit, ev_inst_specific])
    credit = min(max(dollars(0), certified_amount), dollars(5000))
    return value(credit, evidence=[ev_form, ev_inst_limit, ev_inst_specific])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_6",
    type="money",
    mode="copied",
)
def form502cr_part_cc_line_2(context):
    val = semantic_value(
        context,
        "total_credit_amount_less_recaptures",
        type="money",
    )
    ev_form = embedded(
        "Maryland Historic Revitalization Tax Credit (See Instructions for Form 502S). Attach certification(s).. . . . ."
    )
    ev_inst = instruction(
        "md.source_documents.2025_form_502cr.section_0022",
        "LINE 2 MARYLAND HISTORIC REVITALIZATION TAX\nCREDIT\nSee Form 502S Instructions.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(val, evidence=[ev_form, ev_inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_7",
    type="money",
    mode="user_entry",
)
def form502cr_part_cc_line_4(context):
    val = fact(
        context,
        "irc_section_1341_repayment_credit",
        type="money",
        label="IRC Section 1341 Repayment Credit",
        description="Amount of IRC Section 1341 Repayment Credit per Maryland Administrative Release 40",
    )
    ev_form = embedded(
        "IRC Section 1341 Repayment Credit. (See Instructions and Administrative Release 40.) Attach documentation ."
    )
    ev_inst = instruction(
        "md.source_documents.2025_form_502cr.section_0022",
        "If you repaid an amount this year reported as income on\na prior year federal return that was greater than $3,000,\nyou may be eligible for an IRC Section 1341 Repayment\ncredit. Attach documentation. For additional informa-\ntion, see Administrative Release 40.",
    )
    if val is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(val, evidence=[ev_form, ev_inst])

@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_8",
    type="money",
    mode="user_entry",
)
def form502cr_catalytic_revitalization_completed_projects_credit(context):
    val = fact(
        context,
        "catalytic_revitalization_completed_projects_credit",
        type="money",
        label="Completed Projects",
        description="Catalytic Revitalization Projects and Historic Revitalization Tax Credit - Completed Projects",
    )
    ev_header = embedded(
        "5.\nCatalytic Revitalization Projects and Historic Revitalization Tax Credit"
    )
    ev_line = embedded("5a. Completed Projects")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0022",
        "On Line 5a, for 5 consecutive taxable years beginning\nwith the taxable year in which the Catalytic Revitaliza-\ntion Project is completed, enter the amount equal to\n20% of the final credit certificate issued by DHCD upon\ncompletion of the project.",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_line, inst])
    return value(val, evidence=[ev_header, ev_line, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_9",
    type="money",
    mode="user_entry",
)
def form502cr_catalytic_revitalization_phased_projects_credit(context):
    val = fact(
        context,
        "catalytic_revitalization_phased_projects_credit",
        type="money",
        label="Phased Projects",
        description="Catalytic Revitalization Projects and Historic Revitalization Tax Credit - Phased Projects",
    )
    ev_header = embedded(
        "5.\nCatalytic Revitalization Projects and Historic Revitalization Tax Credit"
    )
    ev_line = embedded("5b. Phased Projects")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0022",
        "On Line 5b, enter the amount equal to 100% of the final\ncredit certificate issued by DHCD for the completion of\na phase of the phased Catalytic Revitalization Project.",
    )
    if val is None:
        return no_value(evidence=[ev_header, ev_line, inst])
    return value(val, evidence=[ev_header, ev_line, inst])


@field_rule(
    target="md.source_documents.2025_form_502cr.page_4.field_10",
    type="money",
    mode="calculated",
    provides="total_catalytic_and_historic_revitalization_credit",
)
def form502cr_total_catalytic_and_historic_revitalization_credit(context):
    line_5a = field(
        context,
        "md.source_documents.2025_form_502cr.page_4.field_8",
        type="money",
    )
    line_5b = field(
        context,
        "md.source_documents.2025_form_502cr.page_4.field_9",
        type="money",
    )
    ev_1 = embedded(
        "Total Credit Claimed for Completed and Phased Projects (add Lines 5a. and 5b. Enter the result on Line 5.). . . ."
    )
    ev_2 = embedded("5.")
    inst = instruction(
        "md.source_documents.2025_form_502cr.section_0022",
        "On Line 5, enter the total amount (add Lines 5a. and\n5b.) of all Catalytic Revitalization Projects and Historic\nRevitalization Tax Credits claimed for the current tax-\nable year.",
    )
    if line_5a is None and line_5b is None:
        return no_value(evidence=[ev_1, ev_2, inst])
    val_a = dollars(0) if line_5a is None else line_5a
    val_b = dollars(0) if line_5b is None else line_5b
    return value(val_a + val_b, evidence=[ev_1, ev_2, inst])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_11', type='money', mode='calculated', provides='refundable_child_and_dependent_care_credit')
def form502cr_refundable_child_and_dependent_care_credit(context):
    ev_line = embedded('7. Refundable credit for Child and Dependent Care Expenses. (See Instructions.).')
    ev_num = embedded('7.')
    inst_ws1 = instruction('md.source_documents.2025_form_502cr.section_0005', '1. Enter your Federal Adjusted Gross Income\n(FAGI) from Line 1 of Form 502. If you are\nfiling an Individual return and your FAGI is\ngreater than $60,900* STOP, you are not\neligible for this refundable tax credit.\nIf you are filing a Joint return and your\nFAGI is greater than $91,400* STOP, you\nare not eligible for this refundable tax\ncredit.. . . . . . . . . . . . . . 1.')
    inst_ws2 = instruction('md.source_documents.2025_form_502cr.section_0005', '2. Enter your Child and Dependent Care\nExpenses tax credit from Part B, Line 4 of\nForm 502CR . . . . . . . . . . . . 2.')
    inst_ws3 = instruction('md.source_documents.2025_form_502cr.section_0005', '3. Enter Maryland tax (sum of Lines 21, 21a,\nand 21b of Form 502). . . . . . . . . 3.')
    inst_ws4 = instruction('md.source_documents.2025_form_502cr.section_0005', 'Subtract Line 3 from Line 2. If this amount\nis zero (0) or less than zero (0), enter\nzero (0). This is your Refundable Child\nand Dependent Care Expenses Tax Credit.\nEnter this amount in Part CC, Line 7 of Form\n502CR.')
    inst_elig = instruction('md.source_documents.2025_form_502cr.section_0022', 'This credit is applicable to residents only. If your Mary-\nland credit for child and dependent care expenses ex-\nceeds your Maryland Tax, you may qualify for this cred-\nit. See Form 502 Instructions.')
    evidence = [ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig]
    line_2 = field(context, 'md.source_documents.2025_form_502cr.page_2.field_6', type='money')
    if line_2 is None or line_2 <= 0:
        return no_value(evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])
    fagi = field(context, 'md.source_documents.2025_form_502cr.page_2.field_3', type='money')
    if fagi is None:
        fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return.')
    if fagi is None:
        return no_value(evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])
    status = choice(context, 'filing_status', label='Filing status', options={'single': 'Single', 'married_filing_jointly': 'Married filing jointly', 'married_filing_separately': 'Married filing separately', 'head_of_household': 'Head of household', 'qualifying_surviving_spouse': 'Qualifying surviving spouse', 'dependent_taxpayer': 'Dependent taxpayer'})
    if status is None:
        return no_value(evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])
    if status == 'married_filing_jointly':
        if fagi > dollars(91400):
            return no_value(evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])
    elif fagi > dollars(60900):
        return no_value(evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])
    maryland_tax = semantic_value(context, 'maryland_tax', type='money')
    if maryland_tax is None:
        return no_value(evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])
    additional_tax = semantic_value(context, 'additional_tax_on_net_capital_gain', type='money', blank='zero')
    recapture_tax = fact(context, 'recapture_student_loan_debt_relief_tax_credit', type='money', label='Recapture of Student Loan Debt Relief Tax Credit')
    recapture_val = dollars(0) if recapture_tax is None else recapture_tax
    line_3 = maryland_tax + additional_tax + recapture_val
    return value(max(dollars(0), line_2 - line_3), evidence=[ev_line, ev_num, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_elig])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_12', type='money', mode='calculated', provides='refundable_maryland_child_tax_credit')
def form502cr_refundable_maryland_child_tax_credit(context):
    ev_line = embedded('Refundable Maryland Child Tax Credit (See worksheet 21C Instructions)')
    # Md. Tax-General § 10-751(b): the credit is limited to residents, even
    # when a nonresident needs this form for a different credit.
    if fact(context, "is_nonresident", type="boolean", label="Are you a nonresident of Maryland (or part-year resident with Maryland-source income while a nonresident)?"):
        return no_value(evidence=[ev_line])
    ev_num = embedded('8.')
    inst_elig = instruction('md.source_documents.2025_form_502cr.section_0023', '• YOUR federal adjusted gross income is 24,000 or\nless; and')
    inst_ws1 = instruction('md.source_documents.2025_form_502cr.section_0023', 'If Line 1 is $15,000 or less, then\ngo to Line 2. If Line 1 is between\n$15,001 and $24,000, then go\nto Line 3. If Line 1 is $24,001 or\ngreater, then STOP. YOU ARE NOT\nELIGIBLE TO CLAIM THIS CREDIT.')
    inst_ws2 = instruction('md.source_documents.2025_form_502cr.section_0023', 'multiply $500 by the number of\nqualified children included on Form\n502B _____ X $500.')
    inst_ws3 = instruction('md.source_documents.2025_form_502cr.section_0023', 'subtract $15,000\nfrom Line 1. . . . . . . . . . 3.')
    inst_ws4 = instruction('md.source_documents.2025_form_502cr.section_0023', 'Divide Line 3 by 1000. Round up to\nthe next whole number (e.g., 1.1\nrounds to 2). . . . . . . . . . 4.')
    inst_ws5 = instruction('md.source_documents.2025_form_502cr.section_0023', 'Multiply Line 4 by 50. . . . . . 5.')
    inst_ws6 = instruction('md.source_documents.2025_form_502cr.section_0023', 'Subtract Line 5 from $500. This is\nthe value of your reduced credit. . 6.')
    inst_ws7 = instruction('md.source_documents.2025_form_502cr.section_0023', 'Multiply Line 6 by the number of\nqualified children included on Form\n502B _____. This is your total\nchild tax credit. Enter the amount\nhere and on Part CC Line 8 of Form\n502CR. Do not enter less than $0.. 7.')
    evidence = [ev_line, ev_num, inst_elig, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_ws5, inst_ws6, inst_ws7]
    fagi = field(context, 'md.source_documents.2025_form_502cr.page_2.field_3', type='money')
    if fagi is None:
        fagi = fact(context, 'federal_adjusted_gross_income', type='money', label='Adjusted gross income from your federal return.')
    if fagi is None:
        return no_value(evidence=[ev_line, ev_num, inst_elig, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_ws5, inst_ws6, inst_ws7])
    num_children = fact(context, 'child_tax_credit_qualifying_children_count', type='whole_number', label='Number of qualified children included on Form 502B', description='Number of qualified children: dependent under age 6, or over age 5 and under age 17 with a disability')
    if num_children is None or num_children <= 0:
        return no_value(evidence=[ev_line, ev_num, inst_elig, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_ws5, inst_ws6, inst_ws7])
    if fagi > dollars(24000):
        return no_value(evidence=[ev_line, ev_num, inst_elig, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_ws5, inst_ws6, inst_ws7])
    if fagi <= dollars(15000):
        credit = dollars(500) * num_children
        return value(max(dollars(0), credit), evidence=[ev_line, ev_num, inst_elig, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_ws5, inst_ws6, inst_ws7])
    line_3 = fagi - dollars(15000)
    line_4 = round_up_dollars(line_3 / 1000)
    line_5 = line_4 * 50
    line_6 = max(dollars(0), dollars(500) - line_5)
    credit = line_6 * num_children
    return value(max(dollars(0), credit), evidence=[ev_line, ev_num, inst_elig, inst_ws1, inst_ws2, inst_ws3, inst_ws4, inst_ws5, inst_ws6, inst_ws7])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_13', type='money', mode='user_entry')
def form502cr_pte_tax_paid_credit(context):
    val = fact(context, 'pte_tax_paid_credit', type='money', label="PTE Tax paid on members' distributive or pro rata shares of income.")
    ev_1 = embedded('9.')
    ev_2 = embedded("PTE Tax paid on members' distributive or pro rata shares of income.")
    inst = instruction('md.source_documents.2025_form_502cr.section_0024', 'If you are a member of a PTE (pass-through entity) or\na beneficiary of a business trust which elected to pay\nthe tax imposed with respect to members’ distributive\nor pro rata shares, you may be entitled to a credit for\nyour share of that tax paid. Enter the amount on this\nline and attach Maryland Schedule K-1 (Form\n510/511) issued to you.')
    if val is None:
        return no_value(evidence=[ev_1, ev_2, inst])
    return value(val, evidence=[ev_1, ev_2, inst])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_14', type='money', mode='calculated', provides='part_cc_total_refundable_credits')
def form502cr_part_cc_total_refundable_credits(context):
    l1 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_5', type='money')
    l2 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_6', type='money')
    l4 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_7', type='money')
    l5 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_10', type='money')
    l7 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_11', type='money')
    l8 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_12', type='money')
    l9 = field(context, 'md.source_documents.2025_form_502cr.page_4.field_13', type='money')
    ev_1 = embedded('10. Total. (Add Lines 1 through 9.) Enter this amount on Line 45 of Form 502, Line 48 of Form 505')
    ev_2 = embedded('or Line 52 of Form 515.')
    ev_3 = embedded('10.')
    inst = instruction('md.source_documents.2025_form_502cr.section_0024', 'Line 10\nADD LINES 1 THROUGH 9. ENTER THE TOTAL\nON THE APPROPRIATE LINE OF THE INCOME\nTAX FORM BEING FILED.')
    evidence = [ev_1, ev_2, ev_3, inst]
    if l1 is None and l2 is None and (l4 is None) and (l5 is None) and (l7 is None) and (l8 is None) and (l9 is None):
        return no_value(evidence=[ev_1, ev_2, ev_3, inst])
    v1 = dollars(0) if l1 is None else l1
    v2 = dollars(0) if l2 is None else l2
    v4 = dollars(0) if l4 is None else l4
    v5 = dollars(0) if l5 is None else l5
    v7 = dollars(0) if l7 is None else l7
    v8 = dollars(0) if l8 is None else l8
    v9 = dollars(0) if l9 is None else l9
    total = v1 + v2 + v4 + v5 + v7 + v8 + v9
    return value(total, evidence=[ev_1, ev_2, ev_3, inst])

@field_rule(target='md.source_documents.2025_form_502cr.page_4.field_15', type='money', mode='user_entry')
def form502cr_recapture_student_loan_debt_relief_tax_credit(context):
    val = fact(context, 'recapture_student_loan_debt_relief_tax_credit', type='money', label='Recapture of Student Loan Debt Relief Tax Credit for 2022 (See Instructions). Enter this amount on Line 21a of Form 502, Line 32c of Form 505, or Line 33a of Form 515')
    ev_1 = embedded('1.')
    ev_2 = embedded('Recapture of Student Loan Debt Relief Tax Credit for 2022 (See Instructions). Enter this amount on Line 21a of')
    ev_3 = embedded('Form 502, Line 32c of Form 505, or Line 33a of Form 515')
    inst = instruction('md.source_documents.2025_form_502cr.section_0025', 'Enter the amount of the credit to be\nrecaptured on Part DD, Line 1.')
    if val is None:
        return no_value(evidence=[ev_1, ev_2, ev_3, inst])
    return value(val, evidence=[ev_1, ev_2, ev_3, inst])
