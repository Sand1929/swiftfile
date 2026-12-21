@field_rule(target="ca.source_documents.2025_5870a.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name(context):
    name = fact(context, "ca.form5870a.taxpayer_name", type="text", label="Name(s) as shown on your tax return")
    return value(name, evidence=[embedded("Name(s) as shown on your tax return")])

@field_rule(target="ca.source_documents.2025_5870a.page_1.field_2", type="text", mode="user_entry")
def taxpayer_tin(context):
    tin = fact(context, "ca.form5870a.taxpayer_tin", type="text", label="SSN or ITIN")
    return value(tin, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ca.source_documents.2025_5870a.page_1.field_3", type="text", mode="user_entry")
def trust_name(context):
    name = fact(context, "ca.form5870a.trust_name", type="text", label="Name of trust")
    return value(name, evidence=[embedded("Name of trust")])

@field_rule(target="ca.source_documents.2025_5870a.page_1.field_4", type="text", mode="user_entry")
def trust_fein(context):
    fein = fact(context, "ca.form5870a.trust_fein", type="text", label="FEIN")
    return value(fein, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_5870a.page_1.field_5", type="text", mode="user_entry")
def trust_address_street(context):
    address = fact(
        context,
        "ca.form5870a.trust_address_street",
        type="text",
        label="Address of trust (number and street, apt., suite, PO box, or PMB no.)",
    )
    return value(address, evidence=[embedded("Address of trust (number and street, apt., suite, PO box, or PMB no.)")])

@field_rule(target="ca.source_documents.2025_5870a.page_1.field_6", type="text", mode="user_entry")
def trust_address_city(context):
    city = fact(context, "ca.form5870a.trust_address_city", type="text", label="City")
    return value(city, evidence=[embedded("City")])


@field_rule(target="ca.source_documents.2025_5870a.page_1.field_7", type="text", mode="user_entry")
def trust_address_state(context):
    state = fact(
        context,
        "ca.form5870a.trust_address_state",
        type="text",
        label="State",
        description="Two-letter State abbreviation for the trust address.",
    )
    return value(state, evidence=[embedded("State")])


@field_rule(target="ca.source_documents.2025_5870a.page_1.field_8", type="text", mode="user_entry")
def trust_address_zip(context):
    zip_code = fact(
        context,
        "ca.form5870a.trust_address_zip",
        type="text",
        label="ZIP code",
        description="ZIP code for the trust address (first 5 digits - last 4 digits).",
    )
    return value(zip_code, evidence=[embedded("ZIP code")])


@field_rule(target="ca.source_documents.2025_5870a.page_1.field_9", type="whole_number", mode="user_entry")
def number_of_trusts(context):
    trust_count = fact(
        context,
        "ca.form5870a.number_of_trusts",
        type="whole_number",
        label="Number of trusts from which you received accumulation distributions",
        description="Enter number of trusts from which you received accumulation distributions in this taxable year.",
    )
    return value(
        trust_count,
        evidence=[embedded("Enter number of trusts from which you received accumulation distributions in this taxable year")],
    )


@field_rule(target="ca.source_documents.2025_5870a.page_1.field_10", type="money", mode="user_entry")
def part_1_line_1_current_distribution(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    amount = fact(
        context,
        "ca.form5870a.part_1.line_1",
        type="money",
        label="Current distribution considered distributed in earlier taxable years (Schedule J (541), line 30, col. (a))",
        description="Amount of current distribution that is considered distributed in earlier taxable years from Schedule J (541), line 30, column (a).",
    )
    return value(
        amount,
        evidence=[
            embedded("1 Amount of current distribution that is considered distributed in earlier taxable years from Schedule J (541),"),
            purpose_part_1,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0005",
                "Line 1 – Enter the amount distributed in the current year that represents the undistributed net income (UNI) of a trust considered to have been distributed in earlier years.",
            ),
        ],
    )

@field_rule(target="ca.source_documents.2025_5870a.page_1.field_11", type="money", mode="user_entry")
def part_1_line_2_taxes_imposed_on_trust(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    taxes_imposed = fact(
        context,
        "ca.form5870a.part_1.line_2",
        type="money",
        label="Taxes imposed on the trust on amounts from line 1 (Schedule J (541), line 30, col. (b))",
        description=(
            "California taxes (not including any alternative minimum tax (AMT)) imposed on the trust "
            "on amounts from line 1, from Schedule J (541), line 30, column (b), excluding taxes under "
            "the Special Rule for Multiple Trusts if applicable."
        ),
    )
    return value(
        taxes_imposed,
        evidence=[
            embedded("2 Taxes imposed on the trust on amounts from line 1 from Schedule J (541), line 30, column (b)"),
            purpose_part_1,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0005",
                "Line 2 – Except as noted below under “Special Rule for Multiple Trusts,” enter on line 2 the California taxes (not including any alternative minimum tax (AMT)) charged for any earlier year on the trust income that are attributable to the net income reported on line 1.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_12",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_3",
)
def part_1_line_3_total_distribution_and_taxes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_1 = field(context, "ca.source_documents.2025_5870a.page_1.field_10", type="money", blank="zero")
    line_2 = field(context, "ca.source_documents.2025_5870a.page_1.field_11", type="money", blank="zero")
    return value(
        line_1 + line_2,
        evidence=[
            embedded("3 Total Add line 1 and line 2"),
            purpose_part_1,
        ],
    )


@field_rule(target="ca.source_documents.2025_5870a.page_1.field_13", type="money", mode="user_entry")
def part_1_line_4_tax_exempt_interest(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    tax_exempt_interest = fact(
        context,
        "ca.form5870a.part_1.line_4",
        type="money",
        label="Tax-exempt interest included on line 3 (Schedule J (541), line 30, col. (c))",
        description="Tax-exempt interest included on line 3 from Schedule J (541), line 30, column (c).",
    )
    return value(
        tax_exempt_interest,
        evidence=[
            embedded("4 Tax-exempt interest included on line 3 from Schedule J (541), line 30, column (c)"),
            purpose_part_1,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_14",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_5",
)
def part_1_line_5_taxable_part(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_3 = field(context, "ca.source_documents.2025_5870a.page_1.field_12", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_1.field_13", type="money", blank="zero")
    return value(
        line_3 - line_4,
        evidence=[
            embedded("5 Taxable part of line 3 Subtract line 4 from line 3"),
            purpose_part_1,
        ],
    )


@field_rule(target="ca.source_documents.2025_5870a.page_1.field_15", type="whole_number", mode="user_entry")
def part_1_line_6_earlier_taxable_years(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    years_count = fact(
        context,
        "ca.form5870a.part_1.line_6",
        type="whole_number",
        label="Number of trust's earlier taxable years in which amounts on line 5 are considered distributed",
        description=(
            "Count the throwback years for which there are entries on Schedule J (541), Part IV, "
            "line 26 through line 29 (there can be more than four throwback years)."
        ),
    )
    return value(
        years_count,
        evidence=[
            embedded("6 Number of trust’s earlier taxable years in which amounts on line 5 are considered distributed"),
            purpose_part_1,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0005",
                "Line 6 – You can determine the number of years which the UNI is deemed to have been distributed by counting the throwback years for which there are entries on Schedule J (541), Part IV, line 26 through line 29.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_16",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_7",
)
def part_1_line_7_average_annual_distribution(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_1 = field(context, "ca.source_documents.2025_5870a.page_1.field_10", type="money")
    line_6 = field(context, "ca.source_documents.2025_5870a.page_1.field_15", type="whole_number")
    line_7_text = embedded("7 Average annual amount considered distributed Divide line 1 by line 6")
    if line_1 is None or line_6 is None or line_6 <= 0:
        return no_value(evidence=[line_7_text, purpose_part_1])
    return value(
        round_dollars(line_1 / line_6),
        evidence=[line_7_text, purpose_part_1],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_17",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_8",
)
def part_1_line_8_twenty_five_percent_average_distribution(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_7 = field(context, "ca.source_documents.2025_5870a.page_1.field_16", type="money")
    line_8_text = embedded("8 Multiply line 7 by 25% ( .25)")
    if line_7 is None:
        return no_value(evidence=[line_8_text, purpose_part_1])
    return value(
        round_dollars(line_7 * 0.25),
        evidence=[line_8_text, purpose_part_1],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_18",
    type="whole_number",
    mode="user_entry",
)
def part_1_line_9_earlier_taxable_years_taken_into_account(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    years_taken_into_account = fact(
        context,
        "ca.form5870a.part_1.line_9",
        type="whole_number",
        label="Number of trust's earlier taxable years to be taken into account",
        description=(
            "From the number of years entered on line 6, subtract any year in which the distribution from "
            "Schedule J (541), Part IV, column (a) is less than the amount on line 8 of form FTB 5870A. "
            "If the distribution for each throwback year is more than line 8, enter the same number as on line 6."
        ),
    )
    return value(
        years_taken_into_account,
        evidence=[
            embedded("9 Number of trust’s earlier taxable years to be taken into account See instructions"),
            purpose_part_1,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0005",
                "Line 9 – From the number of years entered on line 6, subtract any year in which the distribution from Schedule J (541), Part IV, column (a) is less than the amount on line 8 of form FTB 5870A. If the distribution for each throwback year is more than line 8, then enter the same number on line 9 as you entered on line 6.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_19",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_10",
)
def part_1_line_10_average_amount_for_recomputing_tax(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_5 = field(context, "ca.source_documents.2025_5870a.page_1.field_14", type="money")
    line_9 = field(context, "ca.source_documents.2025_5870a.page_1.field_18", type="whole_number")
    line_10_text = embedded(
        "10 Average amount for recomputing tax Divide line 5 by line 9 Enter here and in each column on line 13 below"
    )
    if line_5 is None or line_9 is None or line_9 <= 0:
        return no_value(evidence=[line_10_text, purpose_part_1])
    return value(
        round_dollars(line_5 / line_9),
        evidence=[line_10_text, purpose_part_1],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_20",
    type="money",
    mode="user_entry",
)
def part_1_line_11_taxable_income_2024(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    taxable_income = fact(
        context,
        "ca.form5870a.part_1.line_11.preceding_year_1",
        type="money",
        label="2024 taxable income before this distribution",
        description=(
            "Your 2024 taxable income as originally reported, amended, or as changed by the FTB, "
            "including amounts considered distributed from prior accumulation distributions."
        ),
    )
    line_11_label = embedded(
        "11 Enter your taxable income before this distribution for the five immediately preceding taxable years:"
    )
    year_label = embedded("2024")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the Franchise Tax Board (FTB). Include in the taxable income, amounts considered distributed as a result of prior accumulation distributions whether from the same or another trust, and whether made in an earlier year or the current year.",
    )
    non_negative_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "For taxable years 2020 through 2024, enter the amount of your taxable income, but not less than zero.",
    )
    if taxable_income is None:
        return no_value(evidence=[line_11_label, year_label, purpose_part_1, line_11_instr])
    return value(
        max(taxable_income, dollars(0)),
        evidence=[line_11_label, year_label, purpose_part_1, line_11_instr, non_negative_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_21",
    type="money",
    mode="user_entry",
)
def part_1_line_11_taxable_income_2023(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    taxable_income = fact(
        context,
        "ca.form5870a.part_1.line_11.preceding_year_2",
        type="money",
        label="2023 taxable income before this distribution",
        description=(
            "Your 2023 taxable income as originally reported, amended, or as changed by the FTB, "
            "including amounts considered distributed from prior accumulation distributions."
        ),
    )
    line_11_label = embedded(
        "11 Enter your taxable income before this distribution for the five immediately preceding taxable years:"
    )
    year_label = embedded("2023")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the Franchise Tax Board (FTB). Include in the taxable income, amounts considered distributed as a result of prior accumulation distributions whether from the same or another trust, and whether made in an earlier year or the current year.",
    )
    non_negative_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "For taxable years 2020 through 2024, enter the amount of your taxable income, but not less than zero.",
    )
    if taxable_income is None:
        return no_value(evidence=[line_11_label, year_label, purpose_part_1, line_11_instr])
    return value(
        max(taxable_income, dollars(0)),
        evidence=[line_11_label, year_label, purpose_part_1, line_11_instr, non_negative_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_22",
    type="money",
    mode="user_entry",
)
def part_1_line_11_taxable_income_2022(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    taxable_income = fact(
        context,
        "ca.form5870a.part_1.line_11.preceding_year_3",
        type="money",
        label="2022 taxable income before this distribution",
        description=(
            "Your 2022 taxable income as originally reported, amended, or as changed by the FTB, "
            "including amounts considered distributed from prior accumulation distributions."
        ),
    )
    line_11_label = embedded(
        "11 Enter your taxable income before this distribution for the five immediately preceding taxable years:"
    )
    year_label = embedded("2022")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the Franchise Tax Board (FTB). Include in the taxable income, amounts considered distributed as a result of prior accumulation distributions whether from the same or another trust, and whether made in an earlier year or the current year.",
    )
    non_negative_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "For taxable years 2020 through 2024, enter the amount of your taxable income, but not less than zero.",
    )
    if taxable_income is None:
        return no_value(evidence=[line_11_label, year_label, purpose_part_1, line_11_instr])
    return value(
        max(taxable_income, dollars(0)),
        evidence=[line_11_label, year_label, purpose_part_1, line_11_instr, non_negative_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_23",
    type="money",
    mode="user_entry",
)
def part_1_line_11_taxable_income_2021(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    taxable_income = fact(
        context,
        "ca.form5870a.part_1.line_11.preceding_year_4",
        type="money",
        label="2021 taxable income before this distribution",
        description=(
            "Your 2021 taxable income as originally reported, amended, or as changed by the FTB, "
            "including amounts considered distributed from prior accumulation distributions."
        ),
    )
    line_11_label = embedded(
        "11 Enter your taxable income before this distribution for the five immediately preceding taxable years:"
    )
    year_label = embedded("2021")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the Franchise Tax Board (FTB). Include in the taxable income, amounts considered distributed as a result of prior accumulation distributions whether from the same or another trust, and whether made in an earlier year or the current year.",
    )
    non_negative_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "For taxable years 2020 through 2024, enter the amount of your taxable income, but not less than zero.",
    )
    if taxable_income is None:
        return no_value(evidence=[line_11_label, year_label, purpose_part_1, line_11_instr])
    return value(
        max(taxable_income, dollars(0)),
        evidence=[line_11_label, year_label, purpose_part_1, line_11_instr, non_negative_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_24",
    type="money",
    mode="user_entry",
)
def part_1_line_11_taxable_income_2020(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    taxable_income = fact(
        context,
        "ca.form5870a.part_1.line_11.preceding_year_5",
        type="money",
        label="2020 taxable income before this distribution",
        description=(
            "Your 2020 taxable income as originally reported, amended, or as changed by the FTB, "
            "including amounts considered distributed from prior accumulation distributions."
        ),
    )
    line_11_label = embedded(
        "11 Enter your taxable income before this distribution for the five immediately preceding taxable years:"
    )
    year_label = embedded("2020")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the Franchise Tax Board (FTB). Include in the taxable income, amounts considered distributed as a result of prior accumulation distributions whether from the same or another trust, and whether made in an earlier year or the current year.",
    )
    non_negative_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "For taxable years 2020 through 2024, enter the amount of your taxable income, but not less than zero.",
    )
    if taxable_income is None:
        return no_value(evidence=[line_11_label, year_label, purpose_part_1, line_11_instr])
    return value(
        max(taxable_income, dollars(0)),
        evidence=[line_11_label, year_label, purpose_part_1, line_11_instr, non_negative_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_25",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_1.section_b.year_a",
)
def part_1_section_b_year_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    year_header_text = embedded(
        "Section B. Tax Attributable to the Accumulation Distribution. Column (a). Year. Enter four-digit year"
    )
    elim_text = embedded("eliminating the highest and lowest taxable income years")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024.",
    )
    y2024 = field(context, "ca.source_documents.2025_5870a.page_1.field_20", type="money")
    y2023 = field(context, "ca.source_documents.2025_5870a.page_1.field_21", type="money")
    y2022 = field(context, "ca.source_documents.2025_5870a.page_1.field_22", type="money")
    y2021 = field(context, "ca.source_documents.2025_5870a.page_1.field_23", type="money")
    y2020 = field(context, "ca.source_documents.2025_5870a.page_1.field_24", type="money")
    if y2024 is None or y2023 is None or y2022 is None or y2021 is None or y2020 is None:
        return no_value(evidence=[year_header_text, elim_text, purpose_part_1, line_11_instr])
    high_val = max(y2024, y2023, y2022, y2021, y2020)
    low_val = min(y2024, y2023, y2022, y2021, y2020)
    if y2024 == high_val:
        high_year = "2024"
    elif y2023 == high_val:
        high_year = "2023"
    elif y2022 == high_val:
        high_year = "2022"
    elif y2021 == high_val:
        high_year = "2021"
    else:
        high_year = "2020"
    if high_year != "2024" and y2024 == low_val:
        low_year = "2024"
    elif high_year != "2023" and y2023 == low_val:
        low_year = "2023"
    elif high_year != "2022" and y2022 == low_val:
        low_year = "2022"
    elif high_year != "2021" and y2021 == low_val:
        low_year = "2021"
    else:
        low_year = "2020"
    year_a = None
    year_b = None
    year_c = None
    for yr in ("2024", "2023", "2022", "2021", "2020"):
        if yr != high_year and yr != low_year:
            if year_a is None:
                year_a = yr
            elif year_b is None:
                year_b = yr
            else:
                year_c = yr
    return value(
        text(year_a),
        evidence=[year_header_text, elim_text, purpose_part_1, line_11_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_26",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_1.section_b.year_b",
)
def part_1_section_b_year_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    year_header_text = embedded("Column (b). Year. Enter four-digit year")
    elim_text = embedded("eliminating the highest and lowest taxable income years")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024.",
    )
    y2024 = field(context, "ca.source_documents.2025_5870a.page_1.field_20", type="money")
    y2023 = field(context, "ca.source_documents.2025_5870a.page_1.field_21", type="money")
    y2022 = field(context, "ca.source_documents.2025_5870a.page_1.field_22", type="money")
    y2021 = field(context, "ca.source_documents.2025_5870a.page_1.field_23", type="money")
    y2020 = field(context, "ca.source_documents.2025_5870a.page_1.field_24", type="money")
    if y2024 is None or y2023 is None or y2022 is None or y2021 is None or y2020 is None:
        return no_value(evidence=[year_header_text, elim_text, purpose_part_1, line_11_instr])
    high_val = max(y2024, y2023, y2022, y2021, y2020)
    low_val = min(y2024, y2023, y2022, y2021, y2020)
    if y2024 == high_val:
        high_year = "2024"
    elif y2023 == high_val:
        high_year = "2023"
    elif y2022 == high_val:
        high_year = "2022"
    elif y2021 == high_val:
        high_year = "2021"
    else:
        high_year = "2020"
    if high_year != "2024" and y2024 == low_val:
        low_year = "2024"
    elif high_year != "2023" and y2023 == low_val:
        low_year = "2023"
    elif high_year != "2022" and y2022 == low_val:
        low_year = "2022"
    elif high_year != "2021" and y2021 == low_val:
        low_year = "2021"
    else:
        low_year = "2020"
    year_a = None
    year_b = None
    year_c = None
    for yr in ("2024", "2023", "2022", "2021", "2020"):
        if yr != high_year and yr != low_year:
            if year_a is None:
                year_a = yr
            elif year_b is None:
                year_b = yr
            else:
                year_c = yr
    return value(
        text(year_b),
        evidence=[year_header_text, elim_text, purpose_part_1, line_11_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_27",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_1.section_b.year_c",
)
def part_1_section_b_year_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    year_header_text = embedded("Column (c). Year. Enter four-digit year")
    elim_text = embedded("eliminating the highest and lowest taxable income years")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 11 – Enter your taxable income for years 2020 through 2024.",
    )
    y2024 = field(context, "ca.source_documents.2025_5870a.page_1.field_20", type="money")
    y2023 = field(context, "ca.source_documents.2025_5870a.page_1.field_21", type="money")
    y2022 = field(context, "ca.source_documents.2025_5870a.page_1.field_22", type="money")
    y2021 = field(context, "ca.source_documents.2025_5870a.page_1.field_23", type="money")
    y2020 = field(context, "ca.source_documents.2025_5870a.page_1.field_24", type="money")
    if y2024 is None or y2023 is None or y2022 is None or y2021 is None or y2020 is None:
        return no_value(evidence=[year_header_text, elim_text, purpose_part_1, line_11_instr])
    high_val = max(y2024, y2023, y2022, y2021, y2020)
    low_val = min(y2024, y2023, y2022, y2021, y2020)
    if y2024 == high_val:
        high_year = "2024"
    elif y2023 == high_val:
        high_year = "2023"
    elif y2022 == high_val:
        high_year = "2022"
    elif y2021 == high_val:
        high_year = "2021"
    else:
        high_year = "2020"
    if high_year != "2024" and y2024 == low_val:
        low_year = "2024"
    elif high_year != "2023" and y2023 == low_val:
        low_year = "2023"
    elif high_year != "2022" and y2022 == low_val:
        low_year = "2022"
    elif high_year != "2021" and y2021 == low_val:
        low_year = "2021"
    else:
        low_year = "2020"
    year_a = None
    year_b = None
    year_c = None
    for yr in ("2024", "2023", "2022", "2021", "2020"):
        if yr != high_year and yr != low_year:
            if year_a is None:
                year_a = yr
            elif year_b is None:
                year_b = yr
            else:
                year_c = yr
    return value(
        text(year_c),
        evidence=[year_header_text, elim_text, purpose_part_1, line_11_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_28",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_12.a",
)
def part_1_line_12_taxable_income_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_12_text = embedded(
        "Line twelve. Enter the amounts and the years from line eleven, eliminating the highest and lowest taxable income years. Column (a)"
    )
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_25", type="text")
    y2024 = field(context, "ca.source_documents.2025_5870a.page_1.field_20", type="money")
    y2023 = field(context, "ca.source_documents.2025_5870a.page_1.field_21", type="money")
    y2022 = field(context, "ca.source_documents.2025_5870a.page_1.field_22", type="money")
    y2021 = field(context, "ca.source_documents.2025_5870a.page_1.field_23", type="money")
    y2020 = field(context, "ca.source_documents.2025_5870a.page_1.field_24", type="money")
    if (
        col_year is None
        or y2024 is None
        or y2023 is None
        or y2022 is None
        or y2021 is None
        or y2020 is None
    ):
        return no_value(evidence=[line_12_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.a",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (a) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (a)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    high_val = max(y2024, y2023, y2022, y2021, y2020)
    low_val = min(y2024, y2023, y2022, y2021, y2020)
    if y2024 == high_val:
        high_year = "2024"
    elif y2023 == high_val:
        high_year = "2023"
    elif y2022 == high_val:
        high_year = "2022"
    elif y2021 == high_val:
        high_year = "2021"
    else:
        high_year = "2020"
    if high_year != "2024" and y2024 == low_val:
        low_year = "2024"
    elif high_year != "2023" and y2023 == low_val:
        low_year = "2023"
    elif high_year != "2022" and y2022 == low_val:
        low_year = "2022"
    elif high_year != "2021" and y2021 == low_val:
        low_year = "2021"
    else:
        low_year = "2020"
    amt_a = None
    amt_b = None
    amt_c = None
    for yr in ("2024", "2023", "2022", "2021", "2020"):
        if yr != high_year and yr != low_year:
            if yr == "2024":
                amt = y2024
            elif yr == "2023":
                amt = y2023
            elif yr == "2022":
                amt = y2022
            elif yr == "2021":
                amt = y2021
            else:
                amt = y2020
            if amt_a is None:
                amt_a = amt
            elif amt_b is None:
                amt_b = amt
            else:
                amt_c = amt
    return value(amt_a, evidence=[line_12_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_29",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_12.b",
)
def part_1_line_12_taxable_income_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_12_text = embedded(
        "Line twelve. Enter the amounts and the years from line eleven, eliminating the highest and lowest taxable income years. Column (b)"
    )
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_26", type="text")
    y2024 = field(context, "ca.source_documents.2025_5870a.page_1.field_20", type="money")
    y2023 = field(context, "ca.source_documents.2025_5870a.page_1.field_21", type="money")
    y2022 = field(context, "ca.source_documents.2025_5870a.page_1.field_22", type="money")
    y2021 = field(context, "ca.source_documents.2025_5870a.page_1.field_23", type="money")
    y2020 = field(context, "ca.source_documents.2025_5870a.page_1.field_24", type="money")
    if (
        col_year is None
        or y2024 is None
        or y2023 is None
        or y2022 is None
        or y2021 is None
        or y2020 is None
    ):
        return no_value(evidence=[line_12_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.b",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (b) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (b)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    high_val = max(y2024, y2023, y2022, y2021, y2020)
    low_val = min(y2024, y2023, y2022, y2021, y2020)
    if y2024 == high_val:
        high_year = "2024"
    elif y2023 == high_val:
        high_year = "2023"
    elif y2022 == high_val:
        high_year = "2022"
    elif y2021 == high_val:
        high_year = "2021"
    else:
        high_year = "2020"
    if high_year != "2024" and y2024 == low_val:
        low_year = "2024"
    elif high_year != "2023" and y2023 == low_val:
        low_year = "2023"
    elif high_year != "2022" and y2022 == low_val:
        low_year = "2022"
    elif high_year != "2021" and y2021 == low_val:
        low_year = "2021"
    else:
        low_year = "2020"
    amt_a = None
    amt_b = None
    amt_c = None
    for yr in ("2024", "2023", "2022", "2021", "2020"):
        if yr != high_year and yr != low_year:
            if yr == "2024":
                amt = y2024
            elif yr == "2023":
                amt = y2023
            elif yr == "2022":
                amt = y2022
            elif yr == "2021":
                amt = y2021
            else:
                amt = y2020
            if amt_a is None:
                amt_a = amt
            elif amt_b is None:
                amt_b = amt
            else:
                amt_c = amt
    return value(amt_b, evidence=[line_12_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_30",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_12.c",
)
def part_1_line_12_taxable_income_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_12_text = embedded(
        "Line twelve. Enter the amounts and the years from line eleven, eliminating the highest and lowest taxable income years. Column (c)"
    )
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_27", type="text")
    y2024 = field(context, "ca.source_documents.2025_5870a.page_1.field_20", type="money")
    y2023 = field(context, "ca.source_documents.2025_5870a.page_1.field_21", type="money")
    y2022 = field(context, "ca.source_documents.2025_5870a.page_1.field_22", type="money")
    y2021 = field(context, "ca.source_documents.2025_5870a.page_1.field_23", type="money")
    y2020 = field(context, "ca.source_documents.2025_5870a.page_1.field_24", type="money")
    if (
        col_year is None
        or y2024 is None
        or y2023 is None
        or y2022 is None
        or y2021 is None
        or y2020 is None
    ):
        return no_value(evidence=[line_12_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.c",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (c) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (c)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    high_val = max(y2024, y2023, y2022, y2021, y2020)
    low_val = min(y2024, y2023, y2022, y2021, y2020)
    if y2024 == high_val:
        high_year = "2024"
    elif y2023 == high_val:
        high_year = "2023"
    elif y2022 == high_val:
        high_year = "2022"
    elif y2021 == high_val:
        high_year = "2021"
    else:
        high_year = "2020"
    if high_year != "2024" and y2024 == low_val:
        low_year = "2024"
    elif high_year != "2023" and y2023 == low_val:
        low_year = "2023"
    elif high_year != "2022" and y2022 == low_val:
        low_year = "2022"
    elif high_year != "2021" and y2021 == low_val:
        low_year = "2021"
    else:
        low_year = "2020"
    amt_a = None
    amt_b = None
    amt_c = None
    for yr in ("2024", "2023", "2022", "2021", "2020"):
        if yr != high_year and yr != low_year:
            if yr == "2024":
                amt = y2024
            elif yr == "2023":
                amt = y2023
            elif yr == "2022":
                amt = y2022
            elif yr == "2021":
                amt = y2021
            else:
                amt = y2020
            if amt_a is None:
                amt_a = amt
            elif amt_b is None:
                amt_b = amt
            else:
                amt_c = amt
    return value(amt_c, evidence=[line_12_text, purpose_part_1])

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_31",
    type="money",
    mode="copied",
)
def part_1_line_13_average_amount_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_13_text = embedded(
        "Line thirteen. Enter amount from line ten in each column. Column (a)"
    )
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_25", type="text")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_1.field_19", type="money")
    if col_year is None:
        return no_value(evidence=[line_13_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.a",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (a) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (a)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    if line_10 is None:
        return no_value(evidence=[line_13_text, purpose_part_1])
    return value(line_10, evidence=[line_13_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_32",
    type="money",
    mode="copied",
)
def part_1_line_13_average_amount_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_13_text = embedded(
        "Line thirteen. Enter amount from line ten in each column. Column (b)"
    )
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_26", type="text")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_1.field_19", type="money")
    if col_year is None:
        return no_value(evidence=[line_13_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.b",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (b) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (b)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    if line_10 is None:
        return no_value(evidence=[line_13_text, purpose_part_1])
    return value(line_10, evidence=[line_13_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_33",
    type="money",
    mode="copied",
)
def part_1_line_13_average_amount_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_13_text = embedded(
        "Line thirteen. Enter amount from line ten in each column. Column (c)"
    )
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_27", type="text")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_1.field_19", type="money")
    if col_year is None:
        return no_value(evidence=[line_13_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.c",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (c) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (c)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    if line_10 is None:
        return no_value(evidence=[line_13_text, purpose_part_1])
    return value(line_10, evidence=[line_13_text, purpose_part_1])

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_34",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_14.a",
)
def part_1_line_14_a(context):
    line_12 = field(context, "ca.source_documents.2025_5870a.page_1.field_28", type="money")
    line_13 = field(context, "ca.source_documents.2025_5870a.page_1.field_31", type="money", blank="zero")
    src = embedded("14 Recomputed taxable income Add line 12 and line 13 14")
    if line_12 is None:
        return no_value(evidence=[src])
    return value(line_12 + line_13, evidence=[src, embedded("(a)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_35",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_14.b",
)
def part_1_line_14_b(context):
    line_12 = field(context, "ca.source_documents.2025_5870a.page_1.field_29", type="money")
    line_13 = field(context, "ca.source_documents.2025_5870a.page_1.field_32", type="money", blank="zero")
    src = embedded("14 Recomputed taxable income Add line 12 and line 13 14")
    if line_12 is None:
        return no_value(evidence=[src])
    return value(line_12 + line_13, evidence=[src, embedded("(b)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_36",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_14.c",
)
def part_1_line_14_c(context):
    line_12 = field(context, "ca.source_documents.2025_5870a.page_1.field_30", type="money")
    line_13 = field(context, "ca.source_documents.2025_5870a.page_1.field_33", type="money", blank="zero")
    src = embedded("14 Recomputed taxable income Add line 12 and line 13 14")
    if line_12 is None:
        return no_value(evidence=[src])
    return value(line_12 + line_13, evidence=[src, embedded("(c)")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_37",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_15.a",
)
def part_1_line_15_a(context):
    line_14 = field(context, "ca.source_documents.2025_5870a.page_1.field_34", type="money")
    line_15_label = embedded("15 Tax on amounts on line 14")
    col_label = embedded("(a)")
    line_15_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 15 – Compute the tax (not including any AMT) on the income on line 14 using the tax rates in eﬀect for the earlier year shown in each of the three columns. Use the California tax tables included in the personal income tax booklets for prior years.",
    )
    if line_14 is None:
        return no_value(evidence=[line_15_label, col_label, line_15_instr])
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[line_15_label, col_label, line_15_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_1.line_15_prior_year_booklet_tax.a",
        type="money",
        label="Tax on Part I, line 14, col. (a) from prior-year California personal income tax booklet",
        description=(
            "Tax (not including any AMT) on the recomputed taxable income on Part I, line 14, column (a), "
            "figured using the California tax tables included in the prior-year California personal income "
            "tax booklet for the year shown in column (a)."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_15_label, col_label, line_15_instr])
    return value(prior_year_tax, evidence=[line_15_label, col_label, line_15_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_38",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_15.b",
)
def part_1_line_15_b(context):
    line_14 = field(context, "ca.source_documents.2025_5870a.page_1.field_35", type="money")
    line_15_label = embedded("15 Tax on amounts on line 14")
    col_label = embedded("(b)")
    line_15_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 15 – Compute the tax (not including any AMT) on the income on line 14 using the tax rates in eﬀect for the earlier year shown in each of the three columns. Use the California tax tables included in the personal income tax booklets for prior years.",
    )
    if line_14 is None:
        return no_value(evidence=[line_15_label, col_label, line_15_instr])
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[line_15_label, col_label, line_15_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_1.line_15_prior_year_booklet_tax.b",
        type="money",
        label="Tax on Part I, line 14, col. (b) from prior-year California personal income tax booklet",
        description=(
            "Tax (not including any AMT) on the recomputed taxable income on Part I, line 14, column (b), "
            "figured using the California tax tables included in the prior-year California personal income "
            "tax booklet for the year shown in column (b)."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_15_label, col_label, line_15_instr])
    return value(prior_year_tax, evidence=[line_15_label, col_label, line_15_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_39",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_15.c",
)
def part_1_line_15_c(context):
    line_14 = field(context, "ca.source_documents.2025_5870a.page_1.field_36", type="money")
    line_15_label = embedded("15 Tax on amounts on line 14")
    col_label = embedded("(c)")
    line_15_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 15 – Compute the tax (not including any AMT) on the income on line 14 using the tax rates in eﬀect for the earlier year shown in each of the three columns. Use the California tax tables included in the personal income tax booklets for prior years.",
    )
    if line_14 is None:
        return no_value(evidence=[line_15_label, col_label, line_15_instr])
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[line_15_label, col_label, line_15_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_1.line_15_prior_year_booklet_tax.c",
        type="money",
        label="Tax on Part I, line 14, col. (c) from prior-year California personal income tax booklet",
        description=(
            "Tax (not including any AMT) on the recomputed taxable income on Part I, line 14, column (c), "
            "figured using the California tax tables included in the prior-year California personal income "
            "tax booklet for the year shown in column (c)."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_15_label, col_label, line_15_instr])
    return value(prior_year_tax, evidence=[line_15_label, col_label, line_15_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_40",
    type="money",
    mode="user_entry",
)
def part_1_line_16_tax_before_credits_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_16_text = embedded("16 Tax before credits on line 12 income")
    col_text = embedded("(a)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_25", type="text")
    if col_year is None:
        return no_value(evidence=[line_16_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.a",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (a) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (a)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_1.line_16.a",
        type="money",
        label="Tax before credits on line 12 income — column (a)",
        description=(
            "Your California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits for the earlier year shown in column (a)."
        ),
    )
    line_16_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 16 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the three columns.",
    )
    return value(
        tax_before_credits,
        evidence=[line_16_text, col_text, purpose_part_1, line_16_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_41",
    type="money",
    mode="user_entry",
)
def part_1_line_16_tax_before_credits_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_16_text = embedded("16 Tax before credits on line 12 income")
    col_text = embedded("(b)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_26", type="text")
    if col_year is None:
        return no_value(evidence=[line_16_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.b",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (b) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (b)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_1.line_16.b",
        type="money",
        label="Tax before credits on line 12 income — column (b)",
        description=(
            "Your California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits for the earlier year shown in column (b)."
        ),
    )
    line_16_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 16 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the three columns.",
    )
    return value(
        tax_before_credits,
        evidence=[line_16_text, col_text, purpose_part_1, line_16_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_42",
    type="money",
    mode="user_entry",
)
def part_1_line_16_tax_before_credits_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_16_text = embedded("16 Tax before credits on line 12 income")
    col_text = embedded("(c)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_27", type="text")
    if col_year is None:
        return no_value(evidence=[line_16_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.c",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (c) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (c)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_1.line_16.c",
        type="money",
        label="Tax before credits on line 12 income — column (c)",
        description=(
            "Your California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits for the earlier year shown in column (c)."
        ),
    )
    line_16_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 16 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the three columns.",
    )
    return value(
        tax_before_credits,
        evidence=[line_16_text, col_text, purpose_part_1, line_16_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_43",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_17.a",
)
def part_1_line_17_a(context):
    line_15 = field(context, "ca.source_documents.2025_5870a.page_1.field_37", type="money")
    line_16 = field(context, "ca.source_documents.2025_5870a.page_1.field_40", type="money", blank="zero")
    src = embedded("17 Additional tax before credits Subtract line 16 from line 15")
    if line_15 is None:
        return no_value(evidence=[src])
    return value(line_15 - line_16, evidence=[src, embedded("(a)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_44",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_17.b",
)
def part_1_line_17_b(context):
    line_15 = field(context, "ca.source_documents.2025_5870a.page_1.field_38", type="money")
    line_16 = field(context, "ca.source_documents.2025_5870a.page_1.field_41", type="money", blank="zero")
    src = embedded("17 Additional tax before credits Subtract line 16 from line 15")
    if line_15 is None:
        return no_value(evidence=[src])
    return value(line_15 - line_16, evidence=[src, embedded("(b)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_45",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_17.c",
)
def part_1_line_17_c(context):
    line_15 = field(context, "ca.source_documents.2025_5870a.page_1.field_39", type="money")
    line_16 = field(context, "ca.source_documents.2025_5870a.page_1.field_42", type="money", blank="zero")
    src = embedded("17 Additional tax before credits Subtract line 16 from line 15")
    if line_15 is None:
        return no_value(evidence=[src])
    return value(line_15 - line_16, evidence=[src, embedded("(c)")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_46",
    type="money",
    mode="user_entry",
)
def part_1_line_18_tax_credit_adjustment_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_18_text = embedded("18 Tax credit adjustment Attach schedule")
    col_text = embedded("(a)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_25", type="text")
    if col_year is None:
        return no_value(evidence=[line_18_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.a",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (a) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (a)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_1.line_18.a",
        type="money",
        label="Tax credit adjustment — column (a)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for the earlier year shown in column (a). "
            "Attach a schedule if an adjustment applies."
        ),
    )
    line_18_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 18 – Include on line 18 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 16 is less than the allowable exemption credit, only the excess exemption credit is to be included on line 18.",
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_1.line_18.a.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part I, Section B, column (a)",
            evidence=[line_18_text, col_text],
        )
        require(
            context,
            "ca.form5870a.part_1.line_18.a.schedule",
            evidence=[line_18_text, col_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_18_text, col_text, purpose_part_1, line_18_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_47",
    type="money",
    mode="user_entry",
)
def part_1_line_18_tax_credit_adjustment_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_18_text = embedded("18 Tax credit adjustment Attach schedule")
    col_text = embedded("(b)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_26", type="text")
    if col_year is None:
        return no_value(evidence=[line_18_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.b",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (b) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (b)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_1.line_18.b",
        type="money",
        label="Tax credit adjustment — column (b)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for the earlier year shown in column (b). "
            "Attach a schedule if an adjustment applies."
        ),
    )
    line_18_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 18 – Include on line 18 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 16 is less than the allowable exemption credit, only the excess exemption credit is to be included on line 18.",
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_1.line_18.b.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part I, Section B, column (b)",
            evidence=[line_18_text, col_text],
        )
        require(
            context,
            "ca.form5870a.part_1.line_18.b.schedule",
            evidence=[line_18_text, col_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_18_text, col_text, purpose_part_1, line_18_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_48",
    type="money",
    mode="user_entry",
)
def part_1_line_18_tax_credit_adjustment_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_18_text = embedded("18 Tax credit adjustment Attach schedule")
    col_text = embedded("(c)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_27", type="text")
    if col_year is None:
        return no_value(evidence=[line_18_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.c",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (c) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (c)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_1.line_18.c",
        type="money",
        label="Tax credit adjustment — column (c)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for the earlier year shown in column (c). "
            "Attach a schedule if an adjustment applies."
        ),
    )
    line_18_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 18 – Include on line 18 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 16 is less than the allowable exemption credit, only the excess exemption credit is to be included on line 18.",
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_1.line_18.c.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part I, Section B, column (c)",
            evidence=[line_18_text, col_text],
        )
        require(
            context,
            "ca.form5870a.part_1.line_18.c.schedule",
            evidence=[line_18_text, col_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_18_text, col_text, purpose_part_1, line_18_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_49",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_19.a",
)
def part_1_line_19_additional_tax_after_credits_col_a(context):
    line_17 = field(context, "ca.source_documents.2025_5870a.page_1.field_43", type="money")
    line_18 = field(context, "ca.source_documents.2025_5870a.page_1.field_46", type="money", blank="zero")
    form_label = embedded("19 See instructions")
    col_label = embedded("(a)")
    line_19_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 19 – If the net change results in an increase in allowable credits, subtract line 18 from line 17. If the net change results in a decrease in allowable credits, add line 18 and line 17.",
    )
    if line_17 is None:
        return no_value(evidence=[form_label, col_label, line_19_instr])
    if line_18 == dollars(0):
        return value(line_17, evidence=[form_label, col_label, line_19_instr])
    direction = choice(
        context,
        "ca.form5870a.part_1.line_18.a.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part I, column (a)",
        description=(
            "Did the tax credit adjustment on Part I, line 18, column (a) result in an increase "
            "or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_17 - line_18, evidence=[form_label, col_label, line_19_instr])
    if direction == "decrease":
        return value(line_17 + line_18, evidence=[form_label, col_label, line_19_instr])
    return no_value(evidence=[form_label, col_label, line_19_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_50",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_19.b",
)
def part_1_line_19_additional_tax_after_credits_col_b(context):
    line_17 = field(context, "ca.source_documents.2025_5870a.page_1.field_44", type="money")
    line_18 = field(context, "ca.source_documents.2025_5870a.page_1.field_47", type="money", blank="zero")
    form_label = embedded("19 See instructions")
    col_label = embedded("(b)")
    line_19_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 19 – If the net change results in an increase in allowable credits, subtract line 18 from line 17. If the net change results in a decrease in allowable credits, add line 18 and line 17.",
    )
    if line_17 is None:
        return no_value(evidence=[form_label, col_label, line_19_instr])
    if line_18 == dollars(0):
        return value(line_17, evidence=[form_label, col_label, line_19_instr])
    direction = choice(
        context,
        "ca.form5870a.part_1.line_18.b.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part I, column (b)",
        description=(
            "Did the tax credit adjustment on Part I, line 18, column (b) result in an increase "
            "or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_17 - line_18, evidence=[form_label, col_label, line_19_instr])
    if direction == "decrease":
        return value(line_17 + line_18, evidence=[form_label, col_label, line_19_instr])
    return no_value(evidence=[form_label, col_label, line_19_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_51",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_19.c",
)
def part_1_line_19_additional_tax_after_credits_col_c(context):
    line_17 = field(context, "ca.source_documents.2025_5870a.page_1.field_45", type="money")
    line_18 = field(context, "ca.source_documents.2025_5870a.page_1.field_48", type="money", blank="zero")
    form_label = embedded("19 See instructions")
    col_label = embedded("(c)")
    line_19_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 19 – If the net change results in an increase in allowable credits, subtract line 18 from line 17. If the net change results in a decrease in allowable credits, add line 18 and line 17.",
    )
    if line_17 is None:
        return no_value(evidence=[form_label, col_label, line_19_instr])
    if line_18 == dollars(0):
        return value(line_17, evidence=[form_label, col_label, line_19_instr])
    direction = choice(
        context,
        "ca.form5870a.part_1.line_18.c.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part I, column (c)",
        description=(
            "Did the tax credit adjustment on Part I, line 18, column (c) result in an increase "
            "or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_17 - line_18, evidence=[form_label, col_label, line_19_instr])
    if direction == "decrease":
        return value(line_17 + line_18, evidence=[form_label, col_label, line_19_instr])
    return no_value(evidence=[form_label, col_label, line_19_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_52",
    type="money",
    mode="user_entry",
)
def part_1_line_20_amt_adjustments_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_20_text = embedded("20 Alternative minimum tax adjustments")
    col_text = embedded("(a)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_25", type="text")
    if col_year is None:
        return no_value(evidence=[line_20_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.a",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (a) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (a)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_1.line_20.a",
        type="money",
        label="Alternative minimum tax adjustments — column (a)",
        description=(
            "Alternative minimum tax (AMT) adjustment for the earlier year shown in Part I, Section B, column (a), "
            "recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    line_20_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 20 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541), Alternative Minimum Tax and Credit Limitations, to recompute the (AMT) for each earlier year and show any change to those taxes in the bottom margin of the form. Enter the adjustment on line 20.",
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_1.line_20.a.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part I, Section B, column (a)",
            evidence=[line_20_text, col_text, line_20_instr],
        )
        require(
            context,
            "ca.form5870a.part_1.line_20.a.schedule_p",
            evidence=[line_20_text, col_text, line_20_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_20_text, col_text, purpose_part_1, line_20_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_53",
    type="money",
    mode="user_entry",
)
def part_1_line_20_amt_adjustments_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_20_text = embedded("20 Alternative minimum tax adjustments")
    col_text = embedded("(b)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_26", type="text")
    if col_year is None:
        return no_value(evidence=[line_20_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.b",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (b) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (b)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_1.line_20.b",
        type="money",
        label="Alternative minimum tax adjustments — column (b)",
        description=(
            "Alternative minimum tax (AMT) adjustment for the earlier year shown in Part I, Section B, column (b), "
            "recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    line_20_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 20 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541), Alternative Minimum Tax and Credit Limitations, to recompute the (AMT) for each earlier year and show any change to those taxes in the bottom margin of the form. Enter the adjustment on line 20.",
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_1.line_20.b.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part I, Section B, column (b)",
            evidence=[line_20_text, col_text, line_20_instr],
        )
        require(
            context,
            "ca.form5870a.part_1.line_20.b.schedule_p",
            evidence=[line_20_text, col_text, line_20_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_20_text, col_text, purpose_part_1, line_20_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_54",
    type="money",
    mode="user_entry",
)
def part_1_line_20_amt_adjustments_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_20_text = embedded("20 Alternative minimum tax adjustments")
    col_text = embedded("(c)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_27", type="text")
    if col_year is None:
        return no_value(evidence=[line_20_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.c",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (c) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (c)?"
        ),
    )
    nonresident_header = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Nonresidents or part-year residents in preceding ﬁve years:",
    )
    nonresident_skip = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "resident in the accumulation years listed in Part I, Section B, skip line 12 through line 20.",
    )
    if is_nonresident_or_part_year:
        return no_value(evidence=[nonresident_header, nonresident_skip, purpose_part_1])
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_1.line_20.c",
        type="money",
        label="Alternative minimum tax adjustments — column (c)",
        description=(
            "Alternative minimum tax (AMT) adjustment for the earlier year shown in Part I, Section B, column (c), "
            "recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    line_20_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 20 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541), Alternative Minimum Tax and Credit Limitations, to recompute the (AMT) for each earlier year and show any change to those taxes in the bottom margin of the form. Enter the adjustment on line 20.",
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_1.line_20.c.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part I, Section B, column (c)",
            evidence=[line_20_text, col_text, line_20_instr],
        )
        require(
            context,
            "ca.form5870a.part_1.line_20.c.schedule_p",
            evidence=[line_20_text, col_text, line_20_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_20_text, col_text, purpose_part_1, line_20_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_55",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_21.a",
)
def part_1_line_21_total_additional_tax_col_a(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_21_text = embedded("21 Combine line 19 and line 20")
    col_text = embedded("(a)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_25", type="text")
    if col_year is None:
        return no_value(evidence=[line_21_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.a",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (a) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (a)?"
        ),
    )
    if is_nonresident_or_part_year:
        nonresident_header = instruction(
            "ca.source_documents.2025_5870a_instructions.section_0005",
            "Nonresidents or part-year residents in preceding ﬁve years:",
        )
        nonresident_line_21_instr = instruction(
            "ca.source_documents.2025_5870a_instructions.section_0005",
            "Enter the amount from Form 540NR, line 74 on form FTB 5870A, Part I, Section B, line 21.",
        )
        recomputed_540nr_tax = fact(
            context,
            "ca.form5870a.part_1.line_21.a.prior_year_form_540nr_line_74",
            type="money",
            label="Recomputed prior-year Form 540NR, line 74 total tax — column (a)",
            description=(
                "Total tax from prior-year Form 540NR, line 74, recomputed with form FTB 5870A, Part I, line 10 "
                "included for the earlier taxable year shown in Part I, Section B, column (a)."
            ),
        )
        if recomputed_540nr_tax is None:
            return no_value(
                evidence=[line_21_text, col_text, purpose_part_1, nonresident_header, nonresident_line_21_instr]
            )
        return value(
            recomputed_540nr_tax,
            evidence=[line_21_text, col_text, purpose_part_1, nonresident_header, nonresident_line_21_instr],
        )
    line_19 = field(context, "ca.source_documents.2025_5870a.page_1.field_49", type="money")
    line_20 = field(context, "ca.source_documents.2025_5870a.page_1.field_52", type="money", blank="zero")
    if line_19 is None:
        return no_value(evidence=[line_21_text, col_text, purpose_part_1])
    return value(line_19 + line_20, evidence=[line_21_text, col_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_56",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_21.b",
)
def part_1_line_21_total_additional_tax_col_b(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_21_text = embedded("21 Combine line 19 and line 20")
    col_text = embedded("(b)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_26", type="text")
    if col_year is None:
        return no_value(evidence=[line_21_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.b",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (b) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (b)?"
        ),
    )
    if is_nonresident_or_part_year:
        nonresident_header = instruction(
            "ca.source_documents.2025_5870a_instructions.section_0005",
            "Nonresidents or part-year residents in preceding ﬁve years:",
        )
        nonresident_line_21_instr = instruction(
            "ca.source_documents.2025_5870a_instructions.section_0005",
            "Enter the amount from Form 540NR, line 74 on form FTB 5870A, Part I, Section B, line 21.",
        )
        recomputed_540nr_tax = fact(
            context,
            "ca.form5870a.part_1.line_21.b.prior_year_form_540nr_line_74",
            type="money",
            label="Recomputed prior-year Form 540NR, line 74 total tax — column (b)",
            description=(
                "Total tax from prior-year Form 540NR, line 74, recomputed with form FTB 5870A, Part I, line 10 "
                "included for the earlier taxable year shown in Part I, Section B, column (b)."
            ),
        )
        if recomputed_540nr_tax is None:
            return no_value(
                evidence=[line_21_text, col_text, purpose_part_1, nonresident_header, nonresident_line_21_instr]
            )
        return value(
            recomputed_540nr_tax,
            evidence=[line_21_text, col_text, purpose_part_1, nonresident_header, nonresident_line_21_instr],
        )
    line_19 = field(context, "ca.source_documents.2025_5870a.page_1.field_50", type="money")
    line_20 = field(context, "ca.source_documents.2025_5870a.page_1.field_53", type="money", blank="zero")
    if line_19 is None:
        return no_value(evidence=[line_21_text, col_text, purpose_part_1])
    return value(line_19 + line_20, evidence=[line_21_text, col_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_57",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_21.c",
)
def part_1_line_21_total_additional_tax_col_c(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_21_text = embedded("21 Combine line 19 and line 20")
    col_text = embedded("(c)")
    col_year = field(context, "ca.source_documents.2025_5870a.page_1.field_27", type="text")
    if col_year is None:
        return no_value(evidence=[line_21_text, col_text, purpose_part_1])
    is_nonresident_or_part_year = fact(
        context,
        "ca.form5870a.part_1.section_b.nonresident_or_part_year_resident.c",
        type="boolean",
        label="Nonresident or part-year resident in Part I, Section B, column (c) year",
        description=(
            "Were you a California nonresident or part-year resident during the earlier taxable year "
            "listed in Part I, Section B, column (c)?"
        ),
    )
    if is_nonresident_or_part_year:
        nonresident_header = instruction(
            "ca.source_documents.2025_5870a_instructions.section_0005",
            "Nonresidents or part-year residents in preceding ﬁve years:",
        )
        nonresident_line_21_instr = instruction(
            "ca.source_documents.2025_5870a_instructions.section_0005",
            "Enter the amount from Form 540NR, line 74 on form FTB 5870A, Part I, Section B, line 21.",
        )
        recomputed_540nr_tax = fact(
            context,
            "ca.form5870a.part_1.line_21.c.prior_year_form_540nr_line_74",
            type="money",
            label="Recomputed prior-year Form 540NR, line 74 total tax — column (c)",
            description=(
                "Total tax from prior-year Form 540NR, line 74, recomputed with form FTB 5870A, Part I, line 10 "
                "included for the earlier taxable year shown in Part I, Section B, column (c)."
            ),
        )
        if recomputed_540nr_tax is None:
            return no_value(
                evidence=[line_21_text, col_text, purpose_part_1, nonresident_header, nonresident_line_21_instr]
            )
        return value(
            recomputed_540nr_tax,
            evidence=[line_21_text, col_text, purpose_part_1, nonresident_header, nonresident_line_21_instr],
        )
    line_19 = field(context, "ca.source_documents.2025_5870a.page_1.field_51", type="money")
    line_20 = field(context, "ca.source_documents.2025_5870a.page_1.field_54", type="money", blank="zero")
    if line_19 is None:
        return no_value(evidence=[line_21_text, col_text, purpose_part_1])
    return value(line_19 + line_20, evidence=[line_21_text, col_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_58",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_22",
)
def part_1_line_22_sum_line_21_columns(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_21_a = field(context, "ca.source_documents.2025_5870a.page_1.field_55", type="money", blank="zero")
    line_21_b = field(context, "ca.source_documents.2025_5870a.page_1.field_56", type="money", blank="zero")
    line_21_c = field(context, "ca.source_documents.2025_5870a.page_1.field_57", type="money", blank="zero")
    return value(
        line_21_a + line_21_b + line_21_c,
        evidence=[
            embedded("22 Add column (a), column (b), and column (c) of line 21"),
            purpose_part_1,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_59",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_23",
)
def part_1_line_23_average_additional_tax(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_22 = field(context, "ca.source_documents.2025_5870a.page_1.field_58", type="money")
    line_23_text = embedded("23 Divide the amount on line 22 by 3")
    if line_22 is None:
        return no_value(evidence=[line_23_text, purpose_part_1])
    return value(
        round_dollars(line_22 / 3),
        evidence=[line_23_text, purpose_part_1],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_60",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_24",
)
def part_1_line_24_total_tax_before_trust_taxes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_23 = field(context, "ca.source_documents.2025_5870a.page_1.field_59", type="money")
    line_9 = field(context, "ca.source_documents.2025_5870a.page_1.field_18", type="whole_number")
    line_24_text = embedded(
        "24 Multiply the amount on line 23 by the number of taxable years on line 9"
    )
    if line_23 is None or line_9 is None:
        return no_value(evidence=[line_24_text, purpose_part_1])
    return value(
        round_dollars(line_23 * line_9),
        evidence=[line_24_text, purpose_part_1],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_61",
    type="money",
    mode="copied",
)
def part_1_line_25_taxes_imposed_on_trust(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_2 = field(context, "ca.source_documents.2025_5870a.page_1.field_11", type="money")
    line_25_text = embedded("25 Enter the amount from line 2")
    if line_2 is None:
        return no_value(evidence=[line_25_text, purpose_part_1])
    return value(line_2, evidence=[line_25_text, purpose_part_1])


@field_rule(
    target="ca.source_documents.2025_5870a.page_1.field_62",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_1.line_26",
)
def part_1_line_26_partial_tax_attributable_to_distribution(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_1 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If you were a noncontingent beneﬁciary and you received Schedule J (541), Trust Allocation of an Accumulation Distribution, and the trust ﬁled Form 541, and paid the tax, compute your additional tax under the provisions of IRC Section 667. Complete Part I of form FTB 5870A to determine the amount of the tax due.",
    )
    purpose_part_2_only = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "If IRC Section 667 and R&TC Section 17745(b) both appear to apply to the same distribution, calculate the tax on the distribution using R&TC Section 17745 and Part II only. See R&TC Section 17779.",
    )
    if applicable_section != "part_1":
        return no_value(evidence=[purpose_part_1, purpose_part_2_only])
    line_24 = field(context, "ca.source_documents.2025_5870a.page_1.field_60", type="money")
    line_25 = field(context, "ca.source_documents.2025_5870a.page_1.field_61", type="money", blank="zero")
    line_26_text = embedded(
        "26 Partial tax attributable to the accumulation distribution Subtract line 25 from line 24 If zero or less, enter -0-"
    )
    line_26_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0005",
        "Line 26 – Individuals – Enter the amount from line 26 on Form 540, line 34 or Form 540NR, line 41. Check the box labeled “FTB 5870A.”",
    )
    if line_24 is None:
        return no_value(evidence=[line_26_text, purpose_part_1, line_26_instr])
    return value(
        max(line_24 - line_25, dollars(0)),
        evidence=[line_26_text, purpose_part_1, line_26_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_1",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_1_income_accumulated_five_years_or_more(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    amount = fact(
        context,
        "ca.form5870a.part_2.section_a.line_1",
        type="money",
        label="Income accumulated over five taxable years or more",
        description="Amount of your accumulation distribution accumulated over a period of five taxable years or more.",
    )
    return value(
        amount,
        evidence=[
            embedded("1 Income accumulated over five taxable years or more"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 1 – Enter the amount of your accumulation distribution.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_2",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_2",
)
def part_2_section_a_line_2_current_year_distribution_portion(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_1 = field(context, "ca.source_documents.2025_5870a.page_2.field_1", type="money")
    line_2_text = embedded(
        "2 Divide line 1 by six Enter here and on Schedules CA (540), Part I, Section B, line 8z, column C,"
    )
    line_2_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 2 – Divide the amount on line 1 by the number six and enter that amount here",
    )
    if line_1 is None:
        return no_value(evidence=[line_2_text, section_a_scope, line_2_instr])
    return value(
        round_dollars(line_1 / 6),
        evidence=[line_2_text, section_a_scope, line_2_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_3",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2024_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.a",
        label="California resident or part-year resident in 2024",
        description=(
            "Were you a California resident or part-year resident in 2024? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(a)")
    year_text = embedded("2024")
    yes_text = embedded("• Yes")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value("yes", evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_4",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2024_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.a",
        label="California resident or part-year resident in 2024",
        description=(
            "Were you a California resident or part-year resident in 2024? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(a)")
    year_text = embedded("2024")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value("no", evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_5",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2023_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.b",
        label="California resident or part-year resident in 2023",
        description=(
            "Were you a California resident or part-year resident in 2023? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(b)")
    year_text = embedded("2023")
    yes_text = embedded("• Yes")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value("yes", evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_6",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2023_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.b",
        label="California resident or part-year resident in 2023",
        description=(
            "Were you a California resident or part-year resident in 2023? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(b)")
    year_text = embedded("2023")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value("no", evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_7",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2022_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.c",
        label="California resident or part-year resident in 2022",
        description=(
            "Were you a California resident or part-year resident in 2022? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(c)")
    year_text = embedded("2022")
    yes_text = embedded("• Yes")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value("yes", evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_8",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2022_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.c",
        label="California resident or part-year resident in 2022",
        description=(
            "Were you a California resident or part-year resident in 2022? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(c)")
    year_text = embedded("2022")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value("no", evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_9",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2021_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.d",
        label="California resident or part-year resident in 2021",
        description=(
            "Were you a California resident or part-year resident in 2021? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(d)")
    year_text = embedded("2021")
    yes_text = embedded("• Yes")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value("yes", evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_10",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2021_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.d",
        label="California resident or part-year resident in 2021",
        description=(
            "Were you a California resident or part-year resident in 2021? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(d)")
    year_text = embedded("2021")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value("no", evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_11",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2020_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.e",
        label="California resident or part-year resident in 2020",
        description=(
            "Were you a California resident or part-year resident in 2020? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(e)")
    year_text = embedded("2020")
    yes_text = embedded("• Yes")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value("yes", evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, yes_text, section_a_scope, line_3_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_12",
    type="choice",
    mode="choice",
)
def part_2_section_a_line_3_resident_2020_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    residency = choice(
        context,
        "ca.form5870a.part_2.section_a.line_3.e",
        label="California resident or part-year resident in 2020",
        description=(
            "Were you a California resident or part-year resident in 2020? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_3_text = embedded("3 Were you a resident or part-year resident? Check “Yes” or “No” for each year")
    col_text = embedded("(e)")
    year_text = embedded("2020")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    line_3_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 3 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value("no", evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])
    return no_value(evidence=[line_3_text, col_text, year_text, no_note, no_text, section_a_scope, line_3_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_13",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_4_taxable_income_2024(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    taxable_income = fact(
        context,
        "ca.form5870a.part_2.section_a.line_4.a",
        type="money",
        label="2024 taxable income before this distribution (Part II, Section A)",
        description=(
            "Your 2024 taxable income as originally reported, amended, or as changed by the FTB "
            "(recomputed if the accumulated distribution affected NOL and NOL carryover)."
        ),
    )
    return value(
        taxable_income,
        evidence=[
            embedded("4 Enter your taxable income before this distribution for the five immediately"),
            embedded("preceding years See instructions"),
            embedded("(a)"),
            embedded("2024"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 4 – Enter your taxable income from taxable years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the FTB. You will need to recompute your taxable income if the accumulated distribution aﬀected net operating loss (NOL) and NOL carryover.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_14",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_4_taxable_income_2023(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    taxable_income = fact(
        context,
        "ca.form5870a.part_2.section_a.line_4.b",
        type="money",
        label="2023 taxable income before this distribution (Part II, Section A)",
        description=(
            "Your 2023 taxable income as originally reported, amended, or as changed by the FTB "
            "(recomputed if the accumulated distribution affected NOL and NOL carryover)."
        ),
    )
    return value(
        taxable_income,
        evidence=[
            embedded("4 Enter your taxable income before this distribution for the five immediately"),
            embedded("preceding years See instructions"),
            embedded("(b)"),
            embedded("2023"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 4 – Enter your taxable income from taxable years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the FTB. You will need to recompute your taxable income if the accumulated distribution aﬀected net operating loss (NOL) and NOL carryover.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_15",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_4_taxable_income_2022(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    taxable_income = fact(
        context,
        "ca.form5870a.part_2.section_a.line_4.c",
        type="money",
        label="2022 taxable income before this distribution (Part II, Section A)",
        description=(
            "Your 2022 taxable income as originally reported, amended, or as changed by the FTB "
            "(recomputed if the accumulated distribution affected NOL and NOL carryover)."
        ),
    )
    return value(
        taxable_income,
        evidence=[
            embedded("4 Enter your taxable income before this distribution for the five immediately"),
            embedded("preceding years See instructions"),
            embedded("(c)"),
            embedded("2022"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 4 – Enter your taxable income from taxable years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the FTB. You will need to recompute your taxable income if the accumulated distribution aﬀected net operating loss (NOL) and NOL carryover.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_16",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_4_taxable_income_2021(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    taxable_income = fact(
        context,
        "ca.form5870a.part_2.section_a.line_4.d",
        type="money",
        label="2021 taxable income before this distribution (Part II, Section A)",
        description=(
            "Your 2021 taxable income as originally reported, amended, or as changed by the FTB "
            "(recomputed if the accumulated distribution affected NOL and NOL carryover)."
        ),
    )
    return value(
        taxable_income,
        evidence=[
            embedded("4 Enter your taxable income before this distribution for the five immediately"),
            embedded("preceding years See instructions"),
            embedded("(d)"),
            embedded("2021"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 4 – Enter your taxable income from taxable years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the FTB. You will need to recompute your taxable income if the accumulated distribution aﬀected net operating loss (NOL) and NOL carryover.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_17",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_4_taxable_income_2020(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    taxable_income = fact(
        context,
        "ca.form5870a.part_2.section_a.line_4.e",
        type="money",
        label="2020 taxable income before this distribution (Part II, Section A)",
        description=(
            "Your 2020 taxable income as originally reported, amended, or as changed by the FTB "
            "(recomputed if the accumulated distribution affected NOL and NOL carryover)."
        ),
    )
    return value(
        taxable_income,
        evidence=[
            embedded("4 Enter your taxable income before this distribution for the five immediately"),
            embedded("preceding years See instructions"),
            embedded("(e)"),
            embedded("2020"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 4 – Enter your taxable income from taxable years 2020 through 2024. Use the taxable income as originally reported, amended, or as changed by the FTB. You will need to recompute your taxable income if the accumulated distribution aﬀected net operating loss (NOL) and NOL carryover.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_18",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_5.a",
)
def part_2_section_a_line_5_distribution_amount_2024(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_2.field_2", type="money")
    form_text = embedded(
        "Line five. Enter the amount from line two in column (a) through column (e)  if the distribution is ordinary income. For a capital gain distribution, see instructions. Column (a). 2024"
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 5 – Enter the amount from line 2 in column (a) through column (e) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2 is None:
        return no_value(evidence=[form_text, line_5_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_2, evidence=[form_text, line_5_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.a.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2024 (Part II, Section A, column (a))",
            description=(
                "Did a capital loss exist on your 2024 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, line_5_instr])
        if not had_capital_loss:
            return value(line_2, evidence=[form_text, line_5_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.a.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2024 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section A, line 5, column (a) amount for 2024 after recomputing "
                "your 2024 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, line_5_instr])
        return value(recomputed_amount, evidence=[form_text, line_5_instr])
    return no_value(evidence=[form_text, line_5_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_19",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_5.b",
)
def part_2_section_a_line_5_distribution_amount_2023(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_2.field_2", type="money")
    form_text = embedded(
        "Line five. Enter the amount from line two in column (a) through column (e)  if the distribution is ordinary income. For a capital gain distribution, see instructions. Column (b). 2023"
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 5 – Enter the amount from line 2 in column (a) through column (e) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2 is None:
        return no_value(evidence=[form_text, line_5_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_2, evidence=[form_text, line_5_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.b.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2023 (Part II, Section A, column (b))",
            description=(
                "Did a capital loss exist on your 2023 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, line_5_instr])
        if not had_capital_loss:
            return value(line_2, evidence=[form_text, line_5_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.b.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2023 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section A, line 5, column (b) amount for 2023 after recomputing "
                "your 2023 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, line_5_instr])
        return value(recomputed_amount, evidence=[form_text, line_5_instr])
    return no_value(evidence=[form_text, line_5_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_20",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_5.c",
)
def part_2_section_a_line_5_distribution_amount_2022(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_2.field_2", type="money")
    form_text = embedded(
        "Line five. Enter the amount from line two in column (a) through column (e)  if the distribution is ordinary income. For a capital gain distribution, see instructions. Column (c). 2022"
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 5 – Enter the amount from line 2 in column (a) through column (e) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2 is None:
        return no_value(evidence=[form_text, line_5_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_2, evidence=[form_text, line_5_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.c.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2022 (Part II, Section A, column (c))",
            description=(
                "Did a capital loss exist on your 2022 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, line_5_instr])
        if not had_capital_loss:
            return value(line_2, evidence=[form_text, line_5_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.c.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2022 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section A, line 5, column (c) amount for 2022 after recomputing "
                "your 2022 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, line_5_instr])
        return value(recomputed_amount, evidence=[form_text, line_5_instr])
    return no_value(evidence=[form_text, line_5_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_21",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_5.d",
)
def part_2_section_a_line_5_distribution_amount_2021(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_2.field_2", type="money")
    form_text = embedded(
        "Line five. Enter the amount from line two in column (a) through column (e)  if the distribution is ordinary income. For a capital gain distribution, see instructions. Column (d). 2021"
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 5 – Enter the amount from line 2 in column (a) through column (e) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2 is None:
        return no_value(evidence=[form_text, line_5_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_2, evidence=[form_text, line_5_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.d.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2021 (Part II, Section A, column (d))",
            description=(
                "Did a capital loss exist on your 2021 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, line_5_instr])
        if not had_capital_loss:
            return value(line_2, evidence=[form_text, line_5_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.d.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2021 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section A, line 5, column (d) amount for 2021 after recomputing "
                "your 2021 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, line_5_instr])
        return value(recomputed_amount, evidence=[form_text, line_5_instr])
    return no_value(evidence=[form_text, line_5_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_22",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_5.e",
)
def part_2_section_a_line_5_distribution_amount_2020(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_2.field_2", type="money")
    form_text = embedded(
        "Line five. Enter the amount from line two in column (a) through column (e)  if the distribution is ordinary income. For a capital gain distribution, see instructions. Column (e). 2020"
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 5 – Enter the amount from line 2 in column (a) through column (e) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2 is None:
        return no_value(evidence=[form_text, line_5_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_2, evidence=[form_text, line_5_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.e.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2020 (Part II, Section A, column (e))",
            description=(
                "Did a capital loss exist on your 2020 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, line_5_instr])
        if not had_capital_loss:
            return value(line_2, evidence=[form_text, line_5_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_a.line_5.e.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2020 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section A, line 5, column (e) amount for 2020 after recomputing "
                "your 2020 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, line_5_instr])
        return value(recomputed_amount, evidence=[form_text, line_5_instr])
    return no_value(evidence=[form_text, line_5_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_23",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_6.a",
)
def part_2_section_a_line_6_a(context):
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_13", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_5870a.page_2.field_18", type="money")
    src = embedded("6 Recomputed taxable income Add line 4 and line 5")
    if line_5 is None:
        return no_value(evidence=[src])
    return value(line_4 + line_5, evidence=[src, embedded("(a)"), embedded("2024")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_24",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_6.b",
)
def part_2_section_a_line_6_b(context):
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_14", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_5870a.page_2.field_19", type="money")
    src = embedded("6 Recomputed taxable income Add line 4 and line 5")
    if line_5 is None:
        return no_value(evidence=[src])
    return value(line_4 + line_5, evidence=[src, embedded("(b)"), embedded("2023")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_25",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_6.c",
)
def part_2_section_a_line_6_c(context):
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_15", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_5870a.page_2.field_20", type="money")
    src = embedded("6 Recomputed taxable income Add line 4 and line 5")
    if line_5 is None:
        return no_value(evidence=[src])
    return value(line_4 + line_5, evidence=[src, embedded("(c)"), embedded("2022")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_26",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_6.d",
)
def part_2_section_a_line_6_d(context):
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_16", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_5870a.page_2.field_21", type="money")
    src = embedded("6 Recomputed taxable income Add line 4 and line 5")
    if line_5 is None:
        return no_value(evidence=[src])
    return value(line_4 + line_5, evidence=[src, embedded("(d)"), embedded("2021")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_27",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_6.e",
)
def part_2_section_a_line_6_e(context):
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_17", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_5870a.page_2.field_22", type="money")
    src = embedded("6 Recomputed taxable income Add line 4 and line 5")
    if line_5 is None:
        return no_value(evidence=[src])
    return value(line_4 + line_5, evidence=[src, embedded("(e)"), embedded("2020")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_28",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_7.a",
)
def part_2_section_a_line_7_a(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_7_label = embedded("7 Tax on amounts on line 6")
    col_label = embedded("(a)")
    year_label = embedded("2024")
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 7 – Compute the tax (not including any AMT) or BHST on the income on line 6 using the tax rates in eﬀect for the earlier year shown in each of the ﬁve columns. Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[line_7_label, col_label, year_label, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_a.line_7_prior_year_booklet_tax.a",
        type="money",
        label="2024 tax on Part II, Section A, line 6, col. (a) from 2024 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section A, "
            "line 6, column (a), figured using the 2024 California tax tables included in the 2024 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    return value(prior_year_tax, evidence=[line_7_label, col_label, year_label, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_29",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_7.b",
)
def part_2_section_a_line_7_b(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_7_label = embedded("7 Tax on amounts on line 6")
    col_label = embedded("(b)")
    year_label = embedded("2023")
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 7 – Compute the tax (not including any AMT) or BHST on the income on line 6 using the tax rates in eﬀect for the earlier year shown in each of the ﬁve columns. Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[line_7_label, col_label, year_label, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_a.line_7_prior_year_booklet_tax.b",
        type="money",
        label="2023 tax on Part II, Section A, line 6, col. (b) from 2023 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section A, "
            "line 6, column (b), figured using the 2023 California tax tables included in the 2023 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    return value(prior_year_tax, evidence=[line_7_label, col_label, year_label, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_30",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_7.c",
)
def part_2_section_a_line_7_c(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_7_label = embedded("7 Tax on amounts on line 6")
    col_label = embedded("(c)")
    year_label = embedded("2022")
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 7 – Compute the tax (not including any AMT) or BHST on the income on line 6 using the tax rates in eﬀect for the earlier year shown in each of the ﬁve columns. Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[line_7_label, col_label, year_label, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_a.line_7_prior_year_booklet_tax.c",
        type="money",
        label="2022 tax on Part II, Section A, line 6, col. (c) from 2022 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section A, "
            "line 6, column (c), figured using the 2022 California tax tables included in the 2022 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    return value(prior_year_tax, evidence=[line_7_label, col_label, year_label, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_31",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_7.d",
)
def part_2_section_a_line_7_d(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_7_label = embedded("7 Tax on amounts on line 6")
    col_label = embedded("(d)")
    year_label = embedded("2021")
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 7 – Compute the tax (not including any AMT) or BHST on the income on line 6 using the tax rates in eﬀect for the earlier year shown in each of the ﬁve columns. Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[line_7_label, col_label, year_label, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_a.line_7_prior_year_booklet_tax.d",
        type="money",
        label="2021 tax on Part II, Section A, line 6, col. (d) from 2021 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section A, "
            "line 6, column (d), figured using the 2021 California tax tables included in the 2021 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    return value(prior_year_tax, evidence=[line_7_label, col_label, year_label, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_32",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_7.e",
)
def part_2_section_a_line_7_e(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_7_label = embedded("7 Tax on amounts on line 6")
    col_label = embedded("(e)")
    year_label = embedded("2020")
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 7 – Compute the tax (not including any AMT) or BHST on the income on line 6 using the tax rates in eﬀect for the earlier year shown in each of the ﬁve columns. Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_6 is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[line_7_label, col_label, year_label, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_a.line_7_prior_year_booklet_tax.e",
        type="money",
        label="2020 tax on Part II, Section A, line 6, col. (e) from 2020 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section A, "
            "line 6, column (e), figured using the 2020 California tax tables included in the 2020 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_7_label, col_label, year_label, line_7_instr])
    return value(prior_year_tax, evidence=[line_7_label, col_label, year_label, line_7_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_33",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_8_tax_before_credits_2024(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_2.section_a.line_8.a",
        type="money",
        label="2024 tax before credits on line 4 income (Part II, Section A)",
        description=(
            "Your 2024 California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits."
        ),
    )
    return value(
        tax_before_credits,
        evidence=[
            embedded("8 Tax before credits on line 4 income"),
            embedded("(a)"),
            embedded("2024"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 8 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the ﬁve columns.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_34",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_8_tax_before_credits_2023(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_2.section_a.line_8.b",
        type="money",
        label="2023 tax before credits on line 4 income (Part II, Section A)",
        description=(
            "Your 2023 California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits."
        ),
    )
    return value(
        tax_before_credits,
        evidence=[
            embedded("8 Tax before credits on line 4 income"),
            embedded("(b)"),
            embedded("2023"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 8 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the ﬁve columns.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_35",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_8_tax_before_credits_2022(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_2.section_a.line_8.c",
        type="money",
        label="2022 tax before credits on line 4 income (Part II, Section A)",
        description=(
            "Your 2022 California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits."
        ),
    )
    return value(
        tax_before_credits,
        evidence=[
            embedded("8 Tax before credits on line 4 income"),
            embedded("(c)"),
            embedded("2022"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 8 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the ﬁve columns.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_36",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_8_tax_before_credits_2021(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_2.section_a.line_8.d",
        type="money",
        label="2021 tax before credits on line 4 income (Part II, Section A)",
        description=(
            "Your 2021 California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits."
        ),
    )
    return value(
        tax_before_credits,
        evidence=[
            embedded("8 Tax before credits on line 4 income"),
            embedded("(d)"),
            embedded("2021"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 8 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the ﬁve columns.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_37",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_8_tax_before_credits_2020(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    tax_before_credits = fact(
        context,
        "ca.form5870a.part_2.section_a.line_8.e",
        type="money",
        label="2020 tax before credits on line 4 income (Part II, Section A)",
        description=(
            "Your 2020 California tax (not including any AMT) as originally reported, amended, or as changed "
            "by the FTB before reduction for any credits."
        ),
    )
    return value(
        tax_before_credits,
        evidence=[
            embedded("8 Tax before credits on line 4 income"),
            embedded("(e)"),
            embedded("2020"),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 8 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before reduction for any credits for the particular earlier year shown in each of the ﬁve columns.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_38",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_9.a",
)
def part_2_section_a_line_9_a(context):
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_28", type="money")
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_33", type="money", blank="zero")
    src = embedded("9 Additional tax before credits Subtract line 8 from line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_7 - line_8, evidence=[src, embedded("(a)"), embedded("2024")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_39",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_9.b",
)
def part_2_section_a_line_9_b(context):
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_29", type="money")
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_34", type="money", blank="zero")
    src = embedded("9 Additional tax before credits Subtract line 8 from line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_7 - line_8, evidence=[src, embedded("(b)"), embedded("2023")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_40",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_9.c",
)
def part_2_section_a_line_9_c(context):
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_30", type="money")
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_35", type="money", blank="zero")
    src = embedded("9 Additional tax before credits Subtract line 8 from line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_7 - line_8, evidence=[src, embedded("(c)"), embedded("2022")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_41",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_9.d",
)
def part_2_section_a_line_9_d(context):
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_31", type="money")
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_36", type="money", blank="zero")
    src = embedded("9 Additional tax before credits Subtract line 8 from line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_7 - line_8, evidence=[src, embedded("(d)"), embedded("2021")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_42",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_9.e",
)
def part_2_section_a_line_9_e(context):
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_32", type="money")
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_37", type="money", blank="zero")
    src = embedded("9 Additional tax before credits Subtract line 8 from line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_7 - line_8, evidence=[src, embedded("(e)"), embedded("2020")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_43",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_10_tax_credit_adjustment_2024(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_10_text = embedded("10 Tax credit adjustment Attach schedule")
    col_text = embedded("(a)")
    year_text = embedded("2024")
    line_10_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 10 – Include on line 10 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 8 is less than the allowable exemption credit, only the excess exemption credit is included on line 10.",
    )
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_10.a",
        type="money",
        label="2024 tax credit adjustment (Part II, Section A)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for 2024. "
            "Attach a schedule if an adjustment applies."
        ),
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_10.a.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section A, column (a) (2024)",
            evidence=[line_10_text, col_text, year_text],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_10.a.schedule",
            evidence=[line_10_text, col_text, year_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_10_text, col_text, year_text, purpose_part_2, section_a_scope, line_10_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_44",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_10_tax_credit_adjustment_2023(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_10_text = embedded("10 Tax credit adjustment Attach schedule")
    col_text = embedded("(b)")
    year_text = embedded("2023")
    line_10_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 10 – Include on line 10 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 8 is less than the allowable exemption credit, only the excess exemption credit is included on line 10.",
    )
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_10.b",
        type="money",
        label="2023 tax credit adjustment (Part II, Section A)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for 2023. "
            "Attach a schedule if an adjustment applies."
        ),
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_10.b.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section A, column (b) (2023)",
            evidence=[line_10_text, col_text, year_text],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_10.b.schedule",
            evidence=[line_10_text, col_text, year_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_10_text, col_text, year_text, purpose_part_2, section_a_scope, line_10_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_45",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_10_tax_credit_adjustment_2022(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_10_text = embedded("10 Tax credit adjustment Attach schedule")
    col_text = embedded("(c)")
    year_text = embedded("2022")
    line_10_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 10 – Include on line 10 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 8 is less than the allowable exemption credit, only the excess exemption credit is included on line 10.",
    )
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_10.c",
        type="money",
        label="2022 tax credit adjustment (Part II, Section A)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for 2022. "
            "Attach a schedule if an adjustment applies."
        ),
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_10.c.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section A, column (c) (2022)",
            evidence=[line_10_text, col_text, year_text],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_10.c.schedule",
            evidence=[line_10_text, col_text, year_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_10_text, col_text, year_text, purpose_part_2, section_a_scope, line_10_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_46",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_10_tax_credit_adjustment_2021(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_10_text = embedded("10 Tax credit adjustment Attach schedule")
    col_text = embedded("(d)")
    year_text = embedded("2021")
    line_10_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 10 – Include on line 10 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 8 is less than the allowable exemption credit, only the excess exemption credit is included on line 10.",
    )
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_10.d",
        type="money",
        label="2021 tax credit adjustment (Part II, Section A)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for 2021. "
            "Attach a schedule if an adjustment applies."
        ),
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_10.d.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section A, column (d) (2021)",
            evidence=[line_10_text, col_text, year_text],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_10.d.schedule",
            evidence=[line_10_text, col_text, year_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_10_text, col_text, year_text, purpose_part_2, section_a_scope, line_10_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_47",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_10_tax_credit_adjustment_2020(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_10_text = embedded("10 Tax credit adjustment Attach schedule")
    col_text = embedded("(e)")
    year_text = embedded("2020")
    line_10_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 10 – Include on line 10 only the net change in nonrefundable credits, such as exemption credit, etc. For example, to the extent the tax on line 8 is less than the allowable exemption credit, only the excess exemption credit is included on line 10.",
    )
    credit_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_10.e",
        type="money",
        label="2020 tax credit adjustment (Part II, Section A)",
        description=(
            "Net change in nonrefundable credits (such as exemption credit) for 2020. "
            "Attach a schedule if an adjustment applies."
        ),
    )
    if credit_adjustment is not None and credit_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_10.e.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section A, column (e) (2020)",
            evidence=[line_10_text, col_text, year_text],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_10.e.schedule",
            evidence=[line_10_text, col_text, year_text],
        )
    return value(
        credit_adjustment,
        evidence=[line_10_text, col_text, year_text, purpose_part_2, section_a_scope, line_10_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_48",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_11.a",
)
def part_2_section_a_line_11_additional_tax_after_credits_2024(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_38", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_43", type="money", blank="zero")
    form_label = embedded("11 Subtract line 10 from line 9 See instructions")
    col_label = embedded("(a)")
    year_label = embedded("2024")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 11 – If the net change results in a decrease in allowable credits, add line 9 and line 10.",
    )
    if line_9 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_11_instr])
    if line_10 == dollars(0):
        return value(line_9, evidence=[form_label, col_label, year_label, line_11_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_a.line_10.a.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section A, column (a) (2024)",
        description=(
            "Did the tax credit adjustment on Part II, Section A, line 10, column (a) (2024) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_9 - line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    if direction == "decrease":
        return value(line_9 + line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_11_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_49",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_11.b",
)
def part_2_section_a_line_11_additional_tax_after_credits_2023(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_39", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_44", type="money", blank="zero")
    form_label = embedded("11 Subtract line 10 from line 9 See instructions")
    col_label = embedded("(b)")
    year_label = embedded("2023")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 11 – If the net change results in a decrease in allowable credits, add line 9 and line 10.",
    )
    if line_9 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_11_instr])
    if line_10 == dollars(0):
        return value(line_9, evidence=[form_label, col_label, year_label, line_11_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_a.line_10.b.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section A, column (b) (2023)",
        description=(
            "Did the tax credit adjustment on Part II, Section A, line 10, column (b) (2023) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_9 - line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    if direction == "decrease":
        return value(line_9 + line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_11_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_50",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_11.c",
)
def part_2_section_a_line_11_additional_tax_after_credits_2022(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_40", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_45", type="money", blank="zero")
    form_label = embedded("11 Subtract line 10 from line 9 See instructions")
    col_label = embedded("(c)")
    year_label = embedded("2022")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 11 – If the net change results in a decrease in allowable credits, add line 9 and line 10.",
    )
    if line_9 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_11_instr])
    if line_10 == dollars(0):
        return value(line_9, evidence=[form_label, col_label, year_label, line_11_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_a.line_10.c.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section A, column (c) (2022)",
        description=(
            "Did the tax credit adjustment on Part II, Section A, line 10, column (c) (2022) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_9 - line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    if direction == "decrease":
        return value(line_9 + line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_11_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_51",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_11.d",
)
def part_2_section_a_line_11_additional_tax_after_credits_2021(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_41", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_46", type="money", blank="zero")
    form_label = embedded("11 Subtract line 10 from line 9 See instructions")
    col_label = embedded("(d)")
    year_label = embedded("2021")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 11 – If the net change results in a decrease in allowable credits, add line 9 and line 10.",
    )
    if line_9 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_11_instr])
    if line_10 == dollars(0):
        return value(line_9, evidence=[form_label, col_label, year_label, line_11_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_a.line_10.d.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section A, column (d) (2021)",
        description=(
            "Did the tax credit adjustment on Part II, Section A, line 10, column (d) (2021) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_9 - line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    if direction == "decrease":
        return value(line_9 + line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_11_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_52",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_11.e",
)
def part_2_section_a_line_11_additional_tax_after_credits_2020(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_42", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_47", type="money", blank="zero")
    form_label = embedded("11 Subtract line 10 from line 9 See instructions")
    col_label = embedded("(e)")
    year_label = embedded("2020")
    line_11_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 11 – If the net change results in a decrease in allowable credits, add line 9 and line 10.",
    )
    if line_9 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_11_instr])
    if line_10 == dollars(0):
        return value(line_9, evidence=[form_label, col_label, year_label, line_11_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_a.line_10.e.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section A, column (e) (2020)",
        description=(
            "Did the tax credit adjustment on Part II, Section A, line 10, column (e) (2020) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_9 - line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    if direction == "decrease":
        return value(line_9 + line_10, evidence=[form_label, col_label, year_label, line_11_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_11_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_53",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_12_amt_adjustments_2024(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_12_text = embedded("12 Alternative minimum tax adjustments")
    col_text = embedded("(a)")
    year_text = embedded("2024")
    line_12_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 12 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for each earlier year and show any change in those taxes in the bottom margin of the forms. Enter the adjustments on line 12.",
    )
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_12.a",
        type="money",
        label="2024 alternative minimum tax adjustments (Part II, Section A)",
        description=(
            "Alternative minimum tax (AMT) adjustment for 2024, recomputed on a separate "
            "Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_12.a.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section A, column (a) (2024)",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_12.a.schedule_p",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_12_text, col_text, year_text, purpose_part_2, section_a_scope, line_12_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_54",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_12_amt_adjustments_2023(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_12_text = embedded("12 Alternative minimum tax adjustments")
    col_text = embedded("(b)")
    year_text = embedded("2023")
    line_12_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 12 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for each earlier year and show any change in those taxes in the bottom margin of the forms. Enter the adjustments on line 12.",
    )
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_12.b",
        type="money",
        label="2023 alternative minimum tax adjustments (Part II, Section A)",
        description=(
            "Alternative minimum tax (AMT) adjustment for 2023, recomputed on a separate "
            "Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_12.b.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section A, column (b) (2023)",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_12.b.schedule_p",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_12_text, col_text, year_text, purpose_part_2, section_a_scope, line_12_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_55",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_12_amt_adjustments_2022(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_12_text = embedded("12 Alternative minimum tax adjustments")
    col_text = embedded("(c)")
    year_text = embedded("2022")
    line_12_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 12 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for each earlier year and show any change in those taxes in the bottom margin of the forms. Enter the adjustments on line 12.",
    )
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_12.c",
        type="money",
        label="2022 alternative minimum tax adjustments (Part II, Section A)",
        description=(
            "Alternative minimum tax (AMT) adjustment for 2022, recomputed on a separate "
            "Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_12.c.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section A, column (c) (2022)",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_12.c.schedule_p",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_12_text, col_text, year_text, purpose_part_2, section_a_scope, line_12_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_56",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_12_amt_adjustments_2021(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_12_text = embedded("12 Alternative minimum tax adjustments")
    col_text = embedded("(d)")
    year_text = embedded("2021")
    line_12_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 12 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for each earlier year and show any change in those taxes in the bottom margin of the forms. Enter the adjustments on line 12.",
    )
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_12.d",
        type="money",
        label="2021 alternative minimum tax adjustments (Part II, Section A)",
        description=(
            "Alternative minimum tax (AMT) adjustment for 2021, recomputed on a separate "
            "Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_12.d.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section A, column (d) (2021)",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_12.d.schedule_p",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_12_text, col_text, year_text, purpose_part_2, section_a_scope, line_12_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_57",
    type="money",
    mode="user_entry",
)
def part_2_section_a_line_12_amt_adjustments_2020(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    line_12_text = embedded("12 Alternative minimum tax adjustments")
    col_text = embedded("(e)")
    year_text = embedded("2020")
    line_12_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 12 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for each earlier year and show any change in those taxes in the bottom margin of the forms. Enter the adjustments on line 12.",
    )
    amt_adjustment = fact(
        context,
        "ca.form5870a.part_2.section_a.line_12.e",
        type="money",
        label="2020 alternative minimum tax adjustments (Part II, Section A)",
        description=(
            "Alternative minimum tax (AMT) adjustment for 2020, recomputed on a separate "
            "Schedule P (100, 100W, 540, 540NR, or 541)."
        ),
    )
    if amt_adjustment is not None and amt_adjustment != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_a.line_12.e.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section A, column (e) (2020)",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
        require(
            context,
            "ca.form5870a.part_2.section_a.line_12.e.schedule_p",
            evidence=[line_12_text, col_text, year_text, line_12_instr],
        )
    return value(
        amt_adjustment,
        evidence=[line_12_text, col_text, year_text, purpose_part_2, section_a_scope, line_12_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_58",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_13.a",
)
def part_2_section_a_line_13_a(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_48", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_53", type="money", blank="zero")
    src = embedded("13 Add line 11 and line 12 . . . . . . . . . . . . . . . .")
    if line_11 is None:
        return no_value(evidence=[src])
    return value(line_11 + line_12, evidence=[src, embedded("(a)"), embedded("2024")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_59",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_13.b",
)
def part_2_section_a_line_13_b(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_49", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_54", type="money", blank="zero")
    src = embedded("13 Add line 11 and line 12 . . . . . . . . . . . . . . . .")
    if line_11 is None:
        return no_value(evidence=[src])
    return value(line_11 + line_12, evidence=[src, embedded("(b)"), embedded("2023")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_60",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_13.c",
)
def part_2_section_a_line_13_c(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_50", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_55", type="money", blank="zero")
    src = embedded("13 Add line 11 and line 12 . . . . . . . . . . . . . . . .")
    if line_11 is None:
        return no_value(evidence=[src])
    return value(line_11 + line_12, evidence=[src, embedded("(c)"), embedded("2022")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_61",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_13.d",
)
def part_2_section_a_line_13_d(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_51", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_56", type="money", blank="zero")
    src = embedded("13 Add line 11 and line 12 . . . . . . . . . . . . . . . .")
    if line_11 is None:
        return no_value(evidence=[src])
    return value(line_11 + line_12, evidence=[src, embedded("(d)"), embedded("2021")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_62",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_13.e",
)
def part_2_section_a_line_13_e(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_52", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_57", type="money", blank="zero")
    src = embedded("13 Add line 11 and line 12 . . . . . . . . . . . . . . . .")
    if line_11 is None:
        return no_value(evidence=[src])
    return value(line_11 + line_12, evidence=[src, embedded("(e)"), embedded("2020")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_63",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_a.line_14",
)
def part_2_section_a_line_14_total_additional_tax(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_a_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of ﬁve years or more. If the accumulation period was less than ﬁve years, skip this section and complete Section B.",
    )
    if applicable_section != "part_2_section_a":
        return no_value(evidence=[purpose_part_2, section_a_scope])
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_13_a = field(context, "ca.source_documents.2025_5870a.page_2.field_58", type="money", blank="zero")
    line_13_b = field(context, "ca.source_documents.2025_5870a.page_2.field_59", type="money", blank="zero")
    line_13_c = field(context, "ca.source_documents.2025_5870a.page_2.field_60", type="money", blank="zero")
    line_13_d = field(context, "ca.source_documents.2025_5870a.page_2.field_61", type="money", blank="zero")
    line_13_e = field(context, "ca.source_documents.2025_5870a.page_2.field_62", type="money", blank="zero")
    total = dollars(0)
    if yes_a == "yes":
        total = total + line_13_a
    if yes_b == "yes":
        total = total + line_13_b
    if yes_c == "yes":
        total = total + line_13_c
    if yes_d == "yes":
        total = total + line_13_d
    if yes_e == "yes":
        total = total + line_13_e
    return value(
        total,
        evidence=[
            embedded(
                "14 Add line 13, column (a) through column (e) for all taxable years that you checked “Yes” on line 3 Enter here and on"
            ),
            purpose_part_2,
            section_a_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0007",
                "Line 14 – Add line 13, column (a) through column (e) for all years that you checked “Yes” on line 3. Do not include any amounts for any year that you checked “No.”",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_64",
    type="money",
    mode="user_entry",
)
def part_2_section_b_line_1_income_accumulated_less_than_five_years(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    amount = fact(
        context,
        "ca.form5870a.part_2.section_b.line_1",
        type="money",
        label="Income accumulated less than five taxable years",
        description="Amount of your accumulation distribution accumulated over a period of less than five taxable years.",
    )
    return value(
        amount,
        evidence=[
            embedded("1 Income accumulated less than five taxable years"),
            purpose_part_2,
            section_b_scope,
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0008",
                "Line 1 – Enter the amount of your accumulation distribution.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_65",
    type="whole_number",
    mode="user_entry",
)
def part_2_section_b_line_2a_accumulation_years(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a_text = embedded("a Enter the number of years the trust accumulated the amount on line 1")
    line_2a_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 2a – Do not enter a number more than 4.",
    )
    years = fact(
        context,
        "ca.form5870a.part_2.section_b.line_2a",
        type="whole_number",
        label="Number of years the trust accumulated the amount on line 1",
        description=(
            "Number of years the trust accumulated the amount reported on Part II, Section B, line 1 "
            "(1 through 4; if more than 4, complete Section A instead)."
        ),
    )
    if years is None or years < 1 or years > 4:
        return no_value(evidence=[line_2a_text, purpose_part_2, section_b_scope, line_2a_instr])
    return value(years, evidence=[line_2a_text, purpose_part_2, section_b_scope, line_2a_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_66",
    type="whole_number",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_2b",
)
def part_2_section_b_line_2b_distribution_year(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    return value(
        whole_number(1),
        evidence=[embedded("b Distribution year 2b 1"), purpose_part_2, section_b_scope],
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_67",
    type="whole_number",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_3",
)
def part_2_section_b_line_3_averaging_factor(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    line_2b = field(context, "ca.source_documents.2025_5870a.page_2.field_66", type="whole_number")
    line_3_text = embedded("3 Add line 2a and line 2b")
    if line_2a is None or line_2b is None:
        return no_value(evidence=[line_3_text])
    return value(line_2a + line_2b, evidence=[line_3_text])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_68",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_4",
)
def part_2_section_b_line_4_current_year_distribution_portion(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_2.field_64", type="money")
    line_3 = field(context, "ca.source_documents.2025_5870a.page_2.field_67", type="whole_number")
    line_4_text = embedded(
        "4 Divide line 1 by line 3 Enter here and on Schedule CA (540), Part I, Section B, line 8z, column C,"
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 4 – Enter the amount from line 4 on Schedules CA (540), Part I, Section B, Section B, line 8z, column C or CA (540NR), Part II, Section B, Section B, line 8z, column C. This is the amount to be included in the current year.",
    )
    if line_1 is None or line_3 is None or line_3 <= 0:
        return no_value(evidence=[line_4_text, line_4_instr])
    return value(
        round_dollars(line_1 / line_3),
        evidence=[line_4_text, line_4_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_69",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2024_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(a)")
    year_text = embedded("2024")
    yes_text = embedded("• Yes")
    if line_2a is None or line_2a < 1:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.a",
        label="California resident or part-year resident in 2024 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2024? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value(
            "yes",
            evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_70",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2024_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(a)")
    year_text = embedded("2024")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    if line_2a is None or line_2a < 1:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.a",
        label="California resident or part-year resident in 2024 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2024? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value(
            "no",
            evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_71",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2023_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(b)")
    year_text = embedded("2023")
    yes_text = embedded("• Yes")
    if line_2a is None or line_2a < 2:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.b",
        label="California resident or part-year resident in 2023 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2023? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value(
            "yes",
            evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_72",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2023_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(b)")
    year_text = embedded("2023")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    if line_2a is None or line_2a < 2:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.b",
        label="California resident or part-year resident in 2023 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2023? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value(
            "no",
            evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_73",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2022_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(c)")
    year_text = embedded("2022")
    yes_text = embedded("• Yes")
    if line_2a is None or line_2a < 3:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.c",
        label="California resident or part-year resident in 2022 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2022? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value(
            "yes",
            evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_74",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2022_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(c)")
    year_text = embedded("2022")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    if line_2a is None or line_2a < 3:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.c",
        label="California resident or part-year resident in 2022 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2022? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value(
            "no",
            evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_75",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2021_yes(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(d)")
    year_text = embedded("2021")
    yes_text = embedded("• Yes")
    if line_2a is None or line_2a < 4:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.d",
        label="California resident or part-year resident in 2021 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2021? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "yes":
        return value(
            "yes",
            evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, yes_text, section_b_scope, col_rule_instr, line_5_instr]
    )


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_76",
    type="choice",
    mode="choice",
)
def part_2_section_b_line_5_resident_2021_no(context):
    applicable_section = choice(
        context,
        "ca.form5870a.applicable_section",
        label="Applicable form FTB 5870A section",
        description=(
            "Select which section of form FTB 5870A applies to this trust accumulation distribution: "
            "Part I (noncontingent beneficiary who received Schedule J (541) from a trust that filed Form 541 and paid tax, "
            "and R&TC Section 17745(b) does not apply), Part II Section A (contingent beneficiary without Schedule J (541) "
            "or both IRC Section 667 and R&TC Section 17745(b) appear to apply, with income accumulated 5 taxable years or more), "
            "or Part II Section B (same Part II criteria with income accumulated less than 5 taxable years)."
        ),
        options={
            "part_1": "Part I — IRC Section 667 (noncontingent beneficiary with Schedule J (541))",
            "part_2_section_a": "Part II, Section A — R&TC Section 17745 (accumulated 5 taxable years or more)",
            "part_2_section_b": "Part II, Section B — R&TC Section 17745 (accumulated less than 5 taxable years)",
        },
    )
    purpose_part_2 = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0004",
        "Complete Part II, Section A or Section B, of form FTB 5870A to determine the amount of additional tax due.",
    )
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than ﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    if applicable_section != "part_2_section_b":
        return no_value(evidence=[purpose_part_2, section_b_scope])
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    line_5_text = embedded("5 Were you a resident or part-year resident? Check “Yes” or “No” for each year 5")
    col_text = embedded("(d)")
    year_text = embedded("2021")
    no_note = embedded("(Answer “No” for nonresident years .)")
    no_text = embedded("• No")
    if line_2a is None or line_2a < 4:
        return no_value(
            evidence=[line_5_text, col_text, year_text, section_b_scope, cols_header_instr, col_rule_instr]
        )
    residency = choice(
        context,
        "ca.form5870a.part_2.section_b.line_5.d",
        label="California resident or part-year resident in 2021 (Part II, Section B)",
        description=(
            "Were you a California resident or part-year resident in 2021? Select Yes for a resident or "
            "part-year resident year (including if presumed to remain a resident after leaving and returning "
            "within 12 months of the distribution), or No for a nonresident year."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    line_5_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 5 – Check “Yes” in each column for the years that you were either a California resident or part-year resident. Check “No” for the years that you were a nonresident.",
    )
    if residency == "no":
        return value(
            "no",
            evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr],
        )
    return no_value(
        evidence=[line_5_text, col_text, year_text, no_note, no_text, section_b_scope, col_rule_instr, line_5_instr]
    )

@field_rule(target="ca.source_documents.2025_5870a.page_2.field_77", type="money", mode="user_entry")
def part_2_section_b_line_6_a(context):
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024. Use the taxable income as originally",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    src = embedded("6 Enter your taxable income before this distribution for the number of")
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 1:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_6.a",
        type="money",
        label="Your 2024 taxable income before this distribution (Part II, Section B)",
        description="Taxable income as originally reported, amended, or as changed by the FTB. Recompute if the accumulated distribution affected NOL and NOL carryover.",
    )
    return value(amt, evidence=[src, embedded("(a)"), embedded("2024"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_78", type="money", mode="user_entry")
def part_2_section_b_line_6_b(context):
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024. Use the taxable income as originally",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    src = embedded("6 Enter your taxable income before this distribution for the number of")
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 2:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_6.b",
        type="money",
        label="Your 2023 taxable income before this distribution (Part II, Section B)",
        description="Taxable income as originally reported, amended, or as changed by the FTB. Recompute if the accumulated distribution affected NOL and NOL carryover.",
    )
    return value(amt, evidence=[src, embedded("(b)"), embedded("2023"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_79", type="money", mode="user_entry")
def part_2_section_b_line_6_c(context):
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024. Use the taxable income as originally",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    src = embedded("6 Enter your taxable income before this distribution for the number of")
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 3:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_6.c",
        type="money",
        label="Your 2022 taxable income before this distribution (Part II, Section B)",
        description="Taxable income as originally reported, amended, or as changed by the FTB. Recompute if the accumulated distribution affected NOL and NOL carryover.",
    )
    return value(amt, evidence=[src, embedded("(c)"), embedded("2022"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_80", type="money", mode="user_entry")
def part_2_section_b_line_6_d(context):
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024. Use the taxable income as originally",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    src = embedded("6 Enter your taxable income before this distribution for the number of")
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 4:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_6.d",
        type="money",
        label="Your 2021 taxable income before this distribution (Part II, Section B)",
        description="Taxable income as originally reported, amended, or as changed by the FTB. Recompute if the accumulated distribution affected NOL and NOL carryover.",
    )
    return value(amt, evidence=[src, embedded("(d)"), embedded("2021"), inst, cols])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_81",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_7.a",
)
def part_2_section_b_line_7_distribution_amount_2024(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_68", type="money")
    form_text = embedded(
        "Line seven. Enter the amount from line four in column (a) through column (d). See instructions. Column (a). 2024"
    )
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 7 – Enter the amount from line 4 in column (a) through column (d) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2a is None or line_2a < 1 or line_4 is None:
        return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.a.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2024 (Part II, Section B, column (a))",
            description=(
                "Did a capital loss exist on your 2024 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        if not had_capital_loss:
            return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.a.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2024 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section B, line 7, column (a) amount for 2024 after recomputing "
                "your 2024 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        return value(recomputed_amount, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_82",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_7.b",
)
def part_2_section_b_line_7_distribution_amount_2023(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_68", type="money")
    form_text = embedded(
        "Line seven. Enter the amount from line four in column (a) through column (d). See instructions. Column (b). 2023"
    )
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 7 – Enter the amount from line 4 in column (a) through column (d) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2a is None or line_2a < 2 or line_4 is None:
        return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.b.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2023 (Part II, Section B, column (b))",
            description=(
                "Did a capital loss exist on your 2023 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        if not had_capital_loss:
            return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.b.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2023 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section B, line 7, column (b) amount for 2023 after recomputing "
                "your 2023 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        return value(recomputed_amount, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_83",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_7.c",
)
def part_2_section_b_line_7_distribution_amount_2022(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_68", type="money")
    form_text = embedded(
        "Line seven. Enter the amount from line four in column (a) through column (d). See instructions. Column (c). 2022"
    )
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 7 – Enter the amount from line 4 in column (a) through column (d) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2a is None or line_2a < 3 or line_4 is None:
        return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.c.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2022 (Part II, Section B, column (c))",
            description=(
                "Did a capital loss exist on your 2022 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        if not had_capital_loss:
            return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.c.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2022 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section B, line 7, column (c) amount for 2022 after recomputing "
                "your 2022 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        return value(recomputed_amount, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_84",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_7.d",
)
def part_2_section_b_line_7_distribution_amount_2021(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_2.field_68", type="money")
    form_text = embedded(
        "Line seven. Enter the amount from line four in column (a) through column (d). See instructions. Column (d). 2021"
    )
    cols_header_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a.",
    )
    col_rule_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 7 – Enter the amount from line 4 in column (a) through column (d) if the accumulated distribution is ordinary income. If it is a capital gain distribution and a capital loss existed for the taxable year, the capital loss will need to be recomputed and adjustments to capital loss carryover will need to be made.",
    )
    if line_2a is None or line_2a < 4 or line_4 is None:
        return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    distribution_character = choice(
        context,
        "ca.form5870a.part_2.distribution_character",
        label="Character of accumulated distribution (Part II)",
        description=(
            "Indicate whether the trust accumulation distribution reported in Part II is ordinary income "
            "or a capital gain distribution."
        ),
        options={
            "ordinary_income": "Ordinary income",
            "capital_gain": "Capital gain distribution",
        },
    )
    if distribution_character == "ordinary_income":
        return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    if distribution_character == "capital_gain":
        had_capital_loss = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.d.had_capital_loss",
            type="boolean",
            label="Had a capital loss in 2021 (Part II, Section B, column (d))",
            description=(
                "Did a capital loss exist on your 2021 California tax return "
                "(Schedule D (540), Schedule D (540NR), or Schedule D (541))?"
            ),
        )
        if had_capital_loss is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        if not had_capital_loss:
            return value(line_4, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        recomputed_amount = fact(
            context,
            "ca.form5870a.part_2.section_b.line_7.d.recomputed_capital_gain_amount",
            type="money",
            label="Recomputed 2021 capital gain distribution amount from prior-year California Schedule D",
            description=(
                "Recomputed Part II, Section B, line 7, column (d) amount for 2021 after recomputing "
                "your 2021 capital loss and capital loss carryover on prior-year California Schedule D "
                "(540), Schedule D (540NR), or Schedule D (541)."
            ),
        )
        if recomputed_amount is None:
            return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
        return value(recomputed_amount, evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])
    return no_value(evidence=[form_text, cols_header_instr, col_rule_instr, line_7_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_85",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_8.a",
)
def part_2_section_b_line_8_a(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_77", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_81", type="money")
    src = embedded("8 Recomputed taxable income Add line 6 and line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_6 + line_7, evidence=[src, embedded("(a)"), embedded("2024")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_86",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_8.b",
)
def part_2_section_b_line_8_b(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_78", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_82", type="money")
    src = embedded("8 Recomputed taxable income Add line 6 and line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_6 + line_7, evidence=[src, embedded("(b)"), embedded("2023")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_87",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_8.c",
)
def part_2_section_b_line_8_c(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_79", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_83", type="money")
    src = embedded("8 Recomputed taxable income Add line 6 and line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_6 + line_7, evidence=[src, embedded("(c)"), embedded("2022")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_88",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_8.d",
)
def part_2_section_b_line_8_d(context):
    line_6 = field(context, "ca.source_documents.2025_5870a.page_2.field_80", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5870a.page_2.field_84", type="money")
    src = embedded("8 Recomputed taxable income Add line 6 and line 7")
    if line_7 is None:
        return no_value(evidence=[src])
    return value(line_6 + line_7, evidence=[src, embedded("(d)"), embedded("2021")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_89",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_9.a",
)
def part_2_section_b_line_9_a(context):
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_9_label = embedded("9 Tax on amounts on line 8")
    col_label = embedded("(a)")
    year_label = embedded("2024")
    line_9_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 9 – Compute the tax (not including any AMT) or BHST on the income on line 8 using the tax rates in eﬀect for the earlier year shown in each of the four columns. See Part II, Section A, line 7 instructions.",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_8 is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    if line_8 <= dollars(0):
        return value(dollars(0), evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_b.line_9_prior_year_booklet_tax.a",
        type="money",
        label="2024 tax on Part II, Section B, line 8, col. (a) from 2024 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section B, "
            "line 8, column (a), figured using the 2024 California tax tables included in the 2024 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    return value(prior_year_tax, evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_90",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_9.b",
)
def part_2_section_b_line_9_b(context):
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_9_label = embedded("9 Tax on amounts on line 8")
    col_label = embedded("(b)")
    year_label = embedded("2023")
    line_9_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 9 – Compute the tax (not including any AMT) or BHST on the income on line 8 using the tax rates in eﬀect for the earlier year shown in each of the four columns. See Part II, Section A, line 7 instructions.",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_8 is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    if line_8 <= dollars(0):
        return value(dollars(0), evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_b.line_9_prior_year_booklet_tax.b",
        type="money",
        label="2023 tax on Part II, Section B, line 8, col. (b) from 2023 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section B, "
            "line 8, column (b), figured using the 2023 California tax tables included in the 2023 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    return value(prior_year_tax, evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_91",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_9.c",
)
def part_2_section_b_line_9_c(context):
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_9_label = embedded("9 Tax on amounts on line 8")
    col_label = embedded("(c)")
    year_label = embedded("2022")
    line_9_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 9 – Compute the tax (not including any AMT) or BHST on the income on line 8 using the tax rates in eﬀect for the earlier year shown in each of the four columns. See Part II, Section A, line 7 instructions.",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_8 is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    if line_8 <= dollars(0):
        return value(dollars(0), evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_b.line_9_prior_year_booklet_tax.c",
        type="money",
        label="2022 tax on Part II, Section B, line 8, col. (c) from 2022 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section B, "
            "line 8, column (c), figured using the 2022 California tax tables included in the 2022 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    return value(prior_year_tax, evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_92",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_9.d",
)
def part_2_section_b_line_9_d(context):
    line_8 = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_9_label = embedded("9 Tax on amounts on line 8")
    col_label = embedded("(d)")
    year_label = embedded("2021")
    line_9_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 9 – Compute the tax (not including any AMT) or BHST on the income on line 8 using the tax rates in eﬀect for the earlier year shown in each of the four columns. See Part II, Section A, line 7 instructions.",
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Use the California tax tables included in the personal income tax booklets for prior years. Use Part III to compute the BHST.",
    )
    if line_8 is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    if line_8 <= dollars(0):
        return value(dollars(0), evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    prior_year_tax = fact(
        context,
        "ca.form5870a.part_2.section_b.line_9_prior_year_booklet_tax.d",
        type="money",
        label="2021 tax on Part II, Section B, line 8, col. (d) from 2021 California personal income tax booklet",
        description=(
            "Tax (not including any AMT or BHST) on the recomputed taxable income on Part II, Section B, "
            "line 8, column (d), figured using the 2021 California tax tables included in the 2021 California "
            "personal income tax booklet."
        ),
    )
    if prior_year_tax is None:
        return no_value(evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])
    return value(prior_year_tax, evidence=[line_9_label, col_label, year_label, line_9_instr, line_7_instr])

@field_rule(target="ca.source_documents.2025_5870a.page_2.field_93", type="money", mode="user_entry")
def part_2_section_b_line_10_a(context):
    src = embedded("10 Tax before credits on line 6 income")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 10 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before\nreduction for any credits for the particular earlier year shown in each of the four columns.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 1:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_10.a",
        type="money",
        label="Your 2024 tax before credits (Part II, Section B)",
        description="Your 2024 tax (not including any AMT) as originally reported, amended, or as changed by the FTB, before reduction for any credits.",
    )
    return value(amt, evidence=[src, embedded("(a)"), embedded("2024"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_94", type="money", mode="user_entry")
def part_2_section_b_line_10_b(context):
    src = embedded("10 Tax before credits on line 6 income")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 10 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before\nreduction for any credits for the particular earlier year shown in each of the four columns.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 2:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_10.b",
        type="money",
        label="Your 2023 tax before credits (Part II, Section B)",
        description="Your 2023 tax (not including any AMT) as originally reported, amended, or as changed by the FTB, before reduction for any credits.",
    )
    return value(amt, evidence=[src, embedded("(b)"), embedded("2023"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_95", type="money", mode="user_entry")
def part_2_section_b_line_10_c(context):
    src = embedded("10 Tax before credits on line 6 income")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 10 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before\nreduction for any credits for the particular earlier year shown in each of the four columns.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 3:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_10.c",
        type="money",
        label="Your 2022 tax before credits (Part II, Section B)",
        description="Your 2022 tax (not including any AMT) as originally reported, amended, or as changed by the FTB, before reduction for any credits.",
    )
    return value(amt, evidence=[src, embedded("(c)"), embedded("2022"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_96", type="money", mode="user_entry")
def part_2_section_b_line_10_d(context):
    src = embedded("10 Tax before credits on line 6 income")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 10 – Enter your tax (not including any AMT) as originally reported, amended, or as changed by the FTB before\nreduction for any credits for the particular earlier year shown in each of the four columns.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 4:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_10.d",
        type="money",
        label="Your 2021 tax before credits (Part II, Section B)",
        description="Your 2021 tax (not including any AMT) as originally reported, amended, or as changed by the FTB, before reduction for any credits.",
    )
    return value(amt, evidence=[src, embedded("(d)"), embedded("2021"), inst, cols])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_97",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_11.a",
)
def part_2_section_b_line_11_a(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_89", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_93", type="money", blank="zero")
    src = embedded("11 Additional tax before credits Subtract line 10 from line 9")
    if line_9 is None:
        return no_value(evidence=[src])
    return value(line_9 - line_10, evidence=[src, embedded("(a)"), embedded("2024")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_98",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_11.b",
)
def part_2_section_b_line_11_b(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_90", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_94", type="money", blank="zero")
    src = embedded("11 Additional tax before credits Subtract line 10 from line 9")
    if line_9 is None:
        return no_value(evidence=[src])
    return value(line_9 - line_10, evidence=[src, embedded("(b)"), embedded("2023")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_99",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_11.c",
)
def part_2_section_b_line_11_c(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_91", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_95", type="money", blank="zero")
    src = embedded("11 Additional tax before credits Subtract line 10 from line 9")
    if line_9 is None:
        return no_value(evidence=[src])
    return value(line_9 - line_10, evidence=[src, embedded("(c)"), embedded("2022")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_100",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_11.d",
)
def part_2_section_b_line_11_d(context):
    line_9 = field(context, "ca.source_documents.2025_5870a.page_2.field_92", type="money")
    line_10 = field(context, "ca.source_documents.2025_5870a.page_2.field_96", type="money", blank="zero")
    src = embedded("11 Additional tax before credits Subtract line 10 from line 9")
    if line_9 is None:
        return no_value(evidence=[src])
    return value(line_9 - line_10, evidence=[src, embedded("(d)"), embedded("2021")])

@field_rule(target="ca.source_documents.2025_5870a.page_2.field_101", type="money", mode="user_entry")
def part_2_section_b_line_12_a(context):
    src = embedded("12 Tax credit adjustment Attach schedule")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 12 – Include on line 12 only the net change in nonrefundable credits such as exemption credit, etc.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 1:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_12.a",
        type="money",
        label="Tax credit adjustment for 2024 (Part II, Section B)",
        description="Net change in nonrefundable credits (such as exemption credit) for 2024. Attach a schedule.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_12.a.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section B, column (a) (2024)",
            evidence=[src, embedded("(a)"), embedded("2024")],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_12.a.schedule",
            evidence=[src, embedded("(a)"), embedded("2024")],
        )
    return value(amt, evidence=[src, embedded("(a)"), embedded("2024"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_102", type="money", mode="user_entry")
def part_2_section_b_line_12_b(context):
    src = embedded("12 Tax credit adjustment Attach schedule")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 12 – Include on line 12 only the net change in nonrefundable credits such as exemption credit, etc.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 2:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_12.b",
        type="money",
        label="Tax credit adjustment for 2023 (Part II, Section B)",
        description="Net change in nonrefundable credits (such as exemption credit) for 2023. Attach a schedule.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_12.b.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section B, column (b) (2023)",
            evidence=[src, embedded("(b)"), embedded("2023")],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_12.b.schedule",
            evidence=[src, embedded("(b)"), embedded("2023")],
        )
    return value(amt, evidence=[src, embedded("(b)"), embedded("2023"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_103", type="money", mode="user_entry")
def part_2_section_b_line_12_c(context):
    src = embedded("12 Tax credit adjustment Attach schedule")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 12 – Include on line 12 only the net change in nonrefundable credits such as exemption credit, etc.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 3:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_12.c",
        type="money",
        label="Tax credit adjustment for 2022 (Part II, Section B)",
        description="Net change in nonrefundable credits (such as exemption credit) for 2022. Attach a schedule.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_12.c.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section B, column (c) (2022)",
            evidence=[src, embedded("(c)"), embedded("2022")],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_12.c.schedule",
            evidence=[src, embedded("(c)"), embedded("2022")],
        )
    return value(amt, evidence=[src, embedded("(c)"), embedded("2022"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_104", type="money", mode="user_entry")
def part_2_section_b_line_12_d(context):
    src = embedded("12 Tax credit adjustment Attach schedule")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 12 – Include on line 12 only the net change in nonrefundable credits such as exemption credit, etc.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 4:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_12.d",
        type="money",
        label="Tax credit adjustment for 2021 (Part II, Section B)",
        description="Net change in nonrefundable credits (such as exemption credit) for 2021. Attach a schedule.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_12.d.schedule",
            type="text",
            label="Tax credit adjustment schedule — Part II, Section B, column (d) (2021)",
            evidence=[src, embedded("(d)"), embedded("2021")],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_12.d.schedule",
            evidence=[src, embedded("(d)"), embedded("2021")],
        )
    return value(amt, evidence=[src, embedded("(d)"), embedded("2021"), inst, cols])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_105",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_13.a",
)
def part_2_section_b_line_13_additional_tax_after_credits_2024(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_97", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_101", type="money", blank="zero")
    form_label = embedded("13 Subtract line 12 from line 11 See instructions")
    col_label = embedded("(a)")
    year_label = embedded("2024")
    line_13_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 13 – If the net change results in a decrease in allowable credits, add line 11 and line 12.",
    )
    if line_11 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_13_instr])
    if line_12 == dollars(0):
        return value(line_11, evidence=[form_label, col_label, year_label, line_13_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_b.line_12.a.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section B, column (a) (2024)",
        description=(
            "Did the tax credit adjustment on Part II, Section B, line 12, column (a) (2024) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_11 - line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    if direction == "decrease":
        return value(line_11 + line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_13_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_106",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_13.b",
)
def part_2_section_b_line_13_additional_tax_after_credits_2023(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_98", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_102", type="money", blank="zero")
    form_label = embedded("13 Subtract line 12 from line 11 See instructions")
    col_label = embedded("(b)")
    year_label = embedded("2023")
    line_13_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 13 – If the net change results in a decrease in allowable credits, add line 11 and line 12.",
    )
    if line_11 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_13_instr])
    if line_12 == dollars(0):
        return value(line_11, evidence=[form_label, col_label, year_label, line_13_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_b.line_12.b.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section B, column (b) (2023)",
        description=(
            "Did the tax credit adjustment on Part II, Section B, line 12, column (b) (2023) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_11 - line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    if direction == "decrease":
        return value(line_11 + line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_13_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_107",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_13.c",
)
def part_2_section_b_line_13_additional_tax_after_credits_2022(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_99", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_103", type="money", blank="zero")
    form_label = embedded("13 Subtract line 12 from line 11 See instructions")
    col_label = embedded("(c)")
    year_label = embedded("2022")
    line_13_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 13 – If the net change results in a decrease in allowable credits, add line 11 and line 12.",
    )
    if line_11 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_13_instr])
    if line_12 == dollars(0):
        return value(line_11, evidence=[form_label, col_label, year_label, line_13_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_b.line_12.c.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section B, column (c) (2022)",
        description=(
            "Did the tax credit adjustment on Part II, Section B, line 12, column (c) (2022) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_11 - line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    if direction == "decrease":
        return value(line_11 + line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_13_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_108",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_13.d",
)
def part_2_section_b_line_13_additional_tax_after_credits_2021(context):
    line_11 = field(context, "ca.source_documents.2025_5870a.page_2.field_100", type="money")
    line_12 = field(context, "ca.source_documents.2025_5870a.page_2.field_104", type="money", blank="zero")
    form_label = embedded("13 Subtract line 12 from line 11 See instructions")
    col_label = embedded("(d)")
    year_label = embedded("2021")
    line_13_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 13 – If the net change results in a decrease in allowable credits, add line 11 and line 12.",
    )
    if line_11 is None:
        return no_value(evidence=[form_label, col_label, year_label, line_13_instr])
    if line_12 == dollars(0):
        return value(line_11, evidence=[form_label, col_label, year_label, line_13_instr])
    direction = choice(
        context,
        "ca.form5870a.part_2.section_b.line_12.d.credit_change_direction",
        label="Direction of net change in allowable nonrefundable credits — Part II, Section B, column (d) (2021)",
        description=(
            "Did the tax credit adjustment on Part II, Section B, line 12, column (d) (2021) "
            "result in an increase or a decrease in allowable credits?"
        ),
        options={
            "increase": "Increase in allowable credits",
            "decrease": "Decrease in allowable credits",
        },
    )
    if direction == "increase":
        return value(line_11 - line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    if direction == "decrease":
        return value(line_11 + line_12, evidence=[form_label, col_label, year_label, line_13_instr])
    return no_value(evidence=[form_label, col_label, year_label, line_13_instr])

@field_rule(target="ca.source_documents.2025_5870a.page_2.field_109", type="money", mode="user_entry")
def part_2_section_b_line_14_a(context):
    src = embedded("14 Alternative minimum tax adjustments")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 14 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for\neach earlier year and show any change in those taxes in the bottom margin of the form. Enter the adjustment on line\n14.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 1 – Complete only column (a).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 1:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_14.a",
        type="money",
        label="Alternative minimum tax adjustment for 2024 (Part II, Section B)",
        description="Change in AMT for 2024, recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541) that you attach.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_14.a.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section B, column (a) (2024)",
            evidence=[src, embedded("(a)"), embedded("2024"), inst],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_14.a.schedule_p",
            evidence=[src, embedded("(a)"), embedded("2024"), inst],
        )
    return value(amt, evidence=[src, embedded("(a)"), embedded("2024"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_110", type="money", mode="user_entry")
def part_2_section_b_line_14_b(context):
    src = embedded("14 Alternative minimum tax adjustments")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 14 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for\neach earlier year and show any change in those taxes in the bottom margin of the form. Enter the adjustment on line\n14.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 2 – Complete only column (a) and column (b).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 2:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_14.b",
        type="money",
        label="Alternative minimum tax adjustment for 2023 (Part II, Section B)",
        description="Change in AMT for 2023, recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541) that you attach.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_14.b.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section B, column (b) (2023)",
            evidence=[src, embedded("(b)"), embedded("2023"), inst],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_14.b.schedule_p",
            evidence=[src, embedded("(b)"), embedded("2023"), inst],
        )
    return value(amt, evidence=[src, embedded("(b)"), embedded("2023"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_111", type="money", mode="user_entry")
def part_2_section_b_line_14_c(context):
    src = embedded("14 Alternative minimum tax adjustments")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 14 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for\neach earlier year and show any change in those taxes in the bottom margin of the form. Enter the adjustment on line\n14.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 3 – Complete only column (a) through column (c).",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 3:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_14.c",
        type="money",
        label="Alternative minimum tax adjustment for 2022 (Part II, Section B)",
        description="Change in AMT for 2022, recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541) that you attach.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_14.c.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section B, column (c) (2022)",
            evidence=[src, embedded("(c)"), embedded("2022"), inst],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_14.c.schedule_p",
            evidence=[src, embedded("(c)"), embedded("2022"), inst],
        )
    return value(amt, evidence=[src, embedded("(c)"), embedded("2022"), inst, cols])


@field_rule(target="ca.source_documents.2025_5870a.page_2.field_112", type="money", mode="user_entry")
def part_2_section_b_line_14_d(context):
    src = embedded("14 Alternative minimum tax adjustments")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 14 – Complete and attach a separate Schedule P (100, 100W, 540, 540NR, or 541) to recompute the AMT for\neach earlier year and show any change in those taxes in the bottom margin of the form. Enter the adjustment on line\n14.",
    )
    cols = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "• 4 – Complete all columns.",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 4:
        return no_value(evidence=[src, cols])
    amt = fact(
        context,
        "ca.form5870a.part_2.section_b.line_14.d",
        type="money",
        label="Alternative minimum tax adjustment for 2021 (Part II, Section B)",
        description="Change in AMT for 2021, recomputed on a separate Schedule P (100, 100W, 540, 540NR, or 541) that you attach.",
    )
    if amt is not None and amt != dollars(0):
        supporting(
            context,
            "ca.form5870a.part_2.section_b.line_14.d.schedule_p",
            type="text",
            label="Separate Schedule P (100, 100W, 540, 540NR, or 541) recomputing AMT — Part II, Section B, column (d) (2021)",
            evidence=[src, embedded("(d)"), embedded("2021"), inst],
        )
        require(
            context,
            "ca.form5870a.part_2.section_b.line_14.d.schedule_p",
            evidence=[src, embedded("(d)"), embedded("2021"), inst],
        )
    return value(amt, evidence=[src, embedded("(d)"), embedded("2021"), inst, cols])

@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_113",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_15.a",
)
def part_2_section_b_line_15_a(context):
    line_13 = field(context, "ca.source_documents.2025_5870a.page_2.field_105", type="money")
    line_14 = field(context, "ca.source_documents.2025_5870a.page_2.field_109", type="money", blank="zero")
    src = embedded("15 Add line 13 and line 14")
    if line_13 is None:
        return no_value(evidence=[src, embedded("(a)"), embedded("2024")])
    return value(line_13 + line_14, evidence=[src, embedded("(a)"), embedded("2024")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_114",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_15.b",
)
def part_2_section_b_line_15_b(context):
    line_13 = field(context, "ca.source_documents.2025_5870a.page_2.field_106", type="money")
    line_14 = field(context, "ca.source_documents.2025_5870a.page_2.field_110", type="money", blank="zero")
    src = embedded("15 Add line 13 and line 14")
    if line_13 is None:
        return no_value(evidence=[src, embedded("(b)"), embedded("2023")])
    return value(line_13 + line_14, evidence=[src, embedded("(b)"), embedded("2023")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_115",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_15.c",
)
def part_2_section_b_line_15_c(context):
    line_13 = field(context, "ca.source_documents.2025_5870a.page_2.field_107", type="money")
    line_14 = field(context, "ca.source_documents.2025_5870a.page_2.field_111", type="money", blank="zero")
    src = embedded("15 Add line 13 and line 14")
    if line_13 is None:
        return no_value(evidence=[src, embedded("(c)"), embedded("2022")])
    return value(line_13 + line_14, evidence=[src, embedded("(c)"), embedded("2022")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_116",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_15.d",
)
def part_2_section_b_line_15_d(context):
    line_13 = field(context, "ca.source_documents.2025_5870a.page_2.field_108", type="money")
    line_14 = field(context, "ca.source_documents.2025_5870a.page_2.field_112", type="money", blank="zero")
    src = embedded("15 Add line 13 and line 14")
    if line_13 is None:
        return no_value(evidence=[src, embedded("(d)"), embedded("2021")])
    return value(line_13 + line_14, evidence=[src, embedded("(d)"), embedded("2021")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_2.field_117",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_2.section_b.line_16",
)
def part_2_section_b_line_16_total_additional_tax(context):
    form_line_16 = embedded(
        "16 Add line 15, column (a) through column (d) for all taxable years that you checked “Yes” on line 5 Enter here and on"
    )
    form_transfer = embedded("Form 540, line 34; Form 540NR, line 41; or Form 541, line 21b See instructions")
    section_b_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete this section to compute your additional tax due on a trust distribution accumulated over a period of less than\nﬁve years. If the accumulation period was ﬁve years or more, do not complete this section. Complete Section A.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    line_16_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 16 – Add line 15, column (a) through column (d), for all years that you checked “Yes” on line 5. Do not include\nany amounts for any year that you checked “No.”",
    )
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    if line_2a is None or line_2a < 1:
        return no_value(evidence=[form_line_16, form_transfer, section_b_scope, cols_instr, line_16_instr])
    total = dollars(0)
    if line_2a >= 1:
        yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
        if yes_a == "yes":
            line_15_a = field(context, "ca.source_documents.2025_5870a.page_2.field_113", type="money", blank="zero")
            total = total + line_15_a
    if line_2a >= 2:
        yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
        if yes_b == "yes":
            line_15_b = field(context, "ca.source_documents.2025_5870a.page_2.field_114", type="money", blank="zero")
            total = total + line_15_b
    if line_2a >= 3:
        yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
        if yes_c == "yes":
            line_15_c = field(context, "ca.source_documents.2025_5870a.page_2.field_115", type="money", blank="zero")
            total = total + line_15_c
    if line_2a >= 4:
        yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
        if yes_d == "yes":
            line_15_d = field(context, "ca.source_documents.2025_5870a.page_2.field_116", type="money", blank="zero")
            total = total + line_15_d
    return value(
        total,
        evidence=[form_line_16, form_transfer, section_b_scope, cols_instr, line_16_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_1",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.year_a",
)
def part_3_section_a_year_col_a(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section A, line 3")
    col_text = embedded(
        'Part three. Section A. List the tax year where you selected "Yes" to Part two, Section A, line three. Column (a). Year. Enter four-digit year'
    )
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 4 – Enter your taxable income from taxable years 2020 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_a != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr])
    return value(text("2024"), evidence=[header_text, col_text, bhst_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_2",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.year_b",
)
def part_3_section_a_year_col_b(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section A, line 3")
    col_text = embedded("Column (b). Year. Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 4 – Enter your taxable income from taxable years 2020 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_b != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr])
    return value(text("2023"), evidence=[header_text, col_text, bhst_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_3",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.year_c",
)
def part_3_section_a_year_col_c(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section A, line 3")
    col_text = embedded("Column (c). Year. Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 4 – Enter your taxable income from taxable years 2020 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_c != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr])
    return value(text("2022"), evidence=[header_text, col_text, bhst_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_4",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.year_d",
)
def part_3_section_a_year_col_d(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section A, line 3")
    col_text = embedded("Column (d). Year.  Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 4 – Enter your taxable income from taxable years 2020 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_d != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr])
    return value(text("2021"), evidence=[header_text, col_text, bhst_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_5",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.year_e",
)
def part_3_section_a_year_col_e(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section A, line 3")
    col_text = embedded("Column (e). Year. Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0007",
        "Line 4 – Enter your taxable income from taxable years 2020 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_e != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr])
    return value(text("2020"), evidence=[header_text, col_text, bhst_instr, years_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_6",
    type="money",
    mode="copied",
)
def part_3_section_a_line_1_recomputed_taxable_income_col_a(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section A, line 6")
    col_text = embedded("(a)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section A, line 6.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_a != "yes" or line_6_a is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr])
    return value(line_6_a, evidence=[line_1_text, col_text, bhst_scope, line_1_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_7",
    type="money",
    mode="copied",
)
def part_3_section_a_line_1_recomputed_taxable_income_col_b(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section A, line 6")
    col_text = embedded("(b)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section A, line 6.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_b != "yes" or line_6_b is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr])
    return value(line_6_b, evidence=[line_1_text, col_text, bhst_scope, line_1_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_8",
    type="money",
    mode="copied",
)
def part_3_section_a_line_1_recomputed_taxable_income_col_c(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section A, line 6")
    col_text = embedded("(c)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section A, line 6.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_c != "yes" or line_6_c is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr])
    return value(line_6_c, evidence=[line_1_text, col_text, bhst_scope, line_1_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_9",
    type="money",
    mode="copied",
)
def part_3_section_a_line_1_recomputed_taxable_income_col_d(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section A, line 6")
    col_text = embedded("(d)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section A, line 6.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_d != "yes" or line_6_d is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr])
    return value(line_6_d, evidence=[line_1_text, col_text, bhst_scope, line_1_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_10",
    type="money",
    mode="copied",
)
def part_3_section_a_line_1_recomputed_taxable_income_col_e(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section A, line 6")
    col_text = embedded("(e)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section A, line 6.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_e != "yes" or line_6_e is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr])
    return value(line_6_e, evidence=[line_1_text, col_text, bhst_scope, line_1_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_11",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_2.a",
)
def part_3_section_a_line_2_a(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_6", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less, enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(a)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_12",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_2.b",
)
def part_3_section_a_line_2_b(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_7", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less, enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(b)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_13",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_2.c",
)
def part_3_section_a_line_2_c(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_8", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less, enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(c)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_14",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_2.d",
)
def part_3_section_a_line_2_d(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_9", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less, enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(d)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_15",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_2.e",
)
def part_3_section_a_line_2_e(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_10", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less, enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(e)"), inst])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_16",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_3.a",
)
def part_3_section_a_line_3_a(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_11", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(a)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_17",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_3.b",
)
def part_3_section_a_line_3_b(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_12", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(b)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_18",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_3.c",
)
def part_3_section_a_line_3_c(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_13", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(c)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_19",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_3.d",
)
def part_3_section_a_line_3_d(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_14", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(d)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_20",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_3.e",
)
def part_3_section_a_line_3_e(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_15", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(e)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_21",
    type="money",
    mode="user_entry",
)
def part_3_section_a_line_4_bhst_paid_col_a(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(a)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_a != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_a.line_4.a",
        type="money",
        label="2024 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section A)",
        description=(
            "Your 2024 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_22",
    type="money",
    mode="user_entry",
)
def part_3_section_a_line_4_bhst_paid_col_b(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(b)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_b != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_a.line_4.b",
        type="money",
        label="2023 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section A)",
        description=(
            "Your 2023 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_23",
    type="money",
    mode="user_entry",
)
def part_3_section_a_line_4_bhst_paid_col_c(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(c)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_c != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_a.line_4.c",
        type="money",
        label="2022 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section A)",
        description=(
            "Your 2022 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_24",
    type="money",
    mode="user_entry",
)
def part_3_section_a_line_4_bhst_paid_col_d(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(d)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_d != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_a.line_4.d",
        type="money",
        label="2021 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section A)",
        description=(
            "Your 2021 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_25",
    type="money",
    mode="user_entry",
)
def part_3_section_a_line_4_bhst_paid_col_e(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(e)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies or yes_e != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_a.line_4.e",
        type="money",
        label="2020 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section A)",
        description=(
            "Your 2020 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_26",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_5.a",
)
def part_3_section_a_line_5_a(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_16", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_21", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(a)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_27",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_5.b",
)
def part_3_section_a_line_5_b(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_17", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_22", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(b)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_28",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_5.c",
)
def part_3_section_a_line_5_c(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_18", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_23", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(c)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_29",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_5.d",
)
def part_3_section_a_line_5_d(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_19", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_24", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(d)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_30",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_5.e",
)
def part_3_section_a_line_5_e(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_20", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_25", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(e)")])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_31",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_a.line_6",
)
def part_3_section_a_line_6_total_additional_bhst(context):
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_3", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_5", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_7", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_9", type="choice")
    yes_e = field(context, "ca.source_documents.2025_5870a.page_2.field_11", type="choice")
    line_6_a = field(context, "ca.source_documents.2025_5870a.page_2.field_23", type="money")
    line_6_b = field(context, "ca.source_documents.2025_5870a.page_2.field_24", type="money")
    line_6_c = field(context, "ca.source_documents.2025_5870a.page_2.field_25", type="money")
    line_6_d = field(context, "ca.source_documents.2025_5870a.page_2.field_26", type="money")
    line_6_e = field(context, "ca.source_documents.2025_5870a.page_2.field_27", type="money")
    line_6_text = embedded(
        "Line six. Add line five, columns (a) through (e). Enter here and on Form 540, line sixty two; Form 540 N R, line seventy two; or Form 541, line twenty seven. See instructions"
    )
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Complete this section to compute the\nadditional BHST due on a trust distribution accumulated over a period of ﬁve years or more if the recomputed taxable\nincome in Part II, Section A, line 6 is more than $1,000,000. Complete the entries for all years you checked “Yes” to\nPart II, Section A, line 3. Do not include any amounts for any year that you check “No” to Part II, Section A.",
    )
    line_6_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "Line 6 – Add line 5, column (a) through column (e).",
    )
    threshold = dollars(1000000)
    bhst_applies = (
        (yes_a == "yes" and line_6_a is not None and line_6_a > threshold)
        or (yes_b == "yes" and line_6_b is not None and line_6_b > threshold)
        or (yes_c == "yes" and line_6_c is not None and line_6_c > threshold)
        or (yes_d == "yes" and line_6_d is not None and line_6_d > threshold)
        or (yes_e == "yes" and line_6_e is not None and line_6_e > threshold)
    )
    if not bhst_applies:
        return no_value(evidence=[line_6_text, bhst_scope, line_6_instr])
    line_5_a = field(context, "ca.source_documents.2025_5870a.page_3.field_26", type="money", blank="zero")
    line_5_b = field(context, "ca.source_documents.2025_5870a.page_3.field_27", type="money", blank="zero")
    line_5_c = field(context, "ca.source_documents.2025_5870a.page_3.field_28", type="money", blank="zero")
    line_5_d = field(context, "ca.source_documents.2025_5870a.page_3.field_29", type="money", blank="zero")
    line_5_e = field(context, "ca.source_documents.2025_5870a.page_3.field_30", type="money", blank="zero")
    total = dollars(0)
    if yes_a == "yes":
        total = total + line_5_a
    if yes_b == "yes":
        total = total + line_5_b
    if yes_c == "yes":
        total = total + line_5_c
    if yes_d == "yes":
        total = total + line_5_d
    if yes_e == "yes":
        total = total + line_5_e
    return value(total, evidence=[line_6_text, bhst_scope, line_6_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_32",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.year_a",
)
def part_3_section_b_year_col_a(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section B, line 5")
    col_text = embedded(
        'Section B. List the tax year where you selected "Yes" to Part two, Section B, line five. Column (a). Year. Enter four-digit year'
    )
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 1 or yes_a != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr, cols_instr])
    return value(text("2024"), evidence=[header_text, col_text, bhst_instr, cols_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_33",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.year_b",
)
def part_3_section_b_year_col_b(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section B, line 5")
    col_text = embedded("Column (b). Year. Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 2 or yes_b != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr, cols_instr])
    return value(text("2023"), evidence=[header_text, col_text, bhst_instr, cols_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_34",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.year_c",
)
def part_3_section_b_year_col_c(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section B, line 5")
    col_text = embedded("Column (c). Year. Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 3 or yes_c != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr, cols_instr])
    return value(text("2022"), evidence=[header_text, col_text, bhst_instr, cols_instr, years_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_35",
    type="text",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.year_d",
)
def part_3_section_b_year_col_d(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    header_text = embedded("List the tax year where you selected “Yes” to Part II, Section B, line 5")
    col_text = embedded("Column (d). Year. Enter four-digit year")
    bhst_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    years_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Line 6 – Enter your taxable income from taxable years 2021 through 2024.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 4 or yes_d != "yes":
        return no_value(evidence=[header_text, col_text, bhst_instr, cols_instr])
    return value(text("2021"), evidence=[header_text, col_text, bhst_instr, cols_instr, years_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_36",
    type="money",
    mode="copied",
)
def part_3_section_b_line_1_recomputed_taxable_income_col_a(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section B, line 8")
    col_text = embedded("(a)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section B, line 8.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 1 or yes_a != "yes" or line_8_a is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])
    return value(line_8_a, evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_37",
    type="money",
    mode="copied",
)
def part_3_section_b_line_1_recomputed_taxable_income_col_b(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section B, line 8")
    col_text = embedded("(b)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section B, line 8.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 2 or yes_b != "yes" or line_8_b is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])
    return value(line_8_b, evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_38",
    type="money",
    mode="copied",
)
def part_3_section_b_line_1_recomputed_taxable_income_col_c(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section B, line 8")
    col_text = embedded("(c)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section B, line 8.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 3 or yes_c != "yes" or line_8_c is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])
    return value(line_8_c, evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_39",
    type="money",
    mode="copied",
)
def part_3_section_b_line_1_recomputed_taxable_income_col_d(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_1_text = embedded("1 Enter the recomputed taxable income from Part II, Section B, line 8")
    col_text = embedded("(d)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 1 – Enter the recomputed taxable income from Form FTB 5870A, Part II, Section B, line 8.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 4 or yes_d != "yes" or line_8_d is None:
        return no_value(evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])
    return value(line_8_d, evidence=[line_1_text, col_text, bhst_scope, line_1_instr, cols_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_40",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_2.a",
)
def part_3_section_b_line_2_a(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_36", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(a)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_41",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_2.b",
)
def part_3_section_b_line_2_b(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_37", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(b)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_42",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_2.c",
)
def part_3_section_b_line_2_c(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_38", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(c)"), inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_43",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_2.d",
)
def part_3_section_b_line_2_d(context):
    line_1 = field(context, "ca.source_documents.2025_5870a.page_3.field_39", type="money")
    src = embedded("2 Subtract 1,000,000 from line 1 If zero or less enter -0-")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 2 – Subtract $1,000,000 from line 1. If zero or less, enter $0.",
    )
    if line_1 is None:
        return no_value(evidence=[src, inst])
    return value(max(line_1 - dollars(1000000), dollars(0)), evidence=[src, embedded("(d)"), inst])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_44",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_3.a",
)
def part_3_section_b_line_3_a(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_40", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(a)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_45",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_3.b",
)
def part_3_section_b_line_3_b(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_41", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(b)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_46",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_3.c",
)
def part_3_section_b_line_3_c(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_42", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(c)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_47",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_3.d",
)
def part_3_section_b_line_3_d(context):
    line_2 = field(context, "ca.source_documents.2025_5870a.page_3.field_43", type="money")
    src = embedded("3 Multiply line 2 by 1%")
    col = embedded("(d)")
    inst = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0009",
        "The BHST imposes an additional 1% tax on taxable income over $1,000,000.",
    )
    if line_2 is None:
        return no_value(evidence=[src, col, inst])
    return value(round_dollars(line_2 * 0.01), evidence=[src, col, inst])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_48",
    type="money",
    mode="user_entry",
)
def part_3_section_b_line_4_bhst_paid_col_a(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(a)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 1 or yes_a != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_b.line_4.a",
        type="money",
        label="2024 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section B)",
        description=(
            "Your 2024 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_49",
    type="money",
    mode="user_entry",
)
def part_3_section_b_line_4_bhst_paid_col_b(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(b)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 2 or yes_b != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_b.line_4.b",
        type="money",
        label="2023 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section B)",
        description=(
            "Your 2023 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_50",
    type="money",
    mode="user_entry",
)
def part_3_section_b_line_4_bhst_paid_col_c(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(c)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 3 or yes_c != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_b.line_4.c",
        type="money",
        label="2022 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section B)",
        description=(
            "Your 2022 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_51",
    type="money",
    mode="user_entry",
)
def part_3_section_b_line_4_bhst_paid_col_d(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_4_text = embedded("4 Behavioral Health Services Tax paid on taxable income before distribution")
    col_text = embedded("(d)")
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_4_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 4 – Enter your BHST from the taxable year as originally reported, amended, or as changed by the FTB.",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies or line_2a < 4 or yes_d != "yes":
        return no_value(evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])
    bhst_paid = fact(
        context,
        "ca.form5870a.part_3.section_b.line_4.d",
        type="money",
        label="2021 Behavioral Health Services Tax paid on taxable income before distribution (Part III, Section B)",
        description=(
            "Your 2021 Behavioral Health Services Tax (BHST) paid on taxable income before this distribution, "
            "as originally reported, amended, or as changed by the FTB."
        ),
    )
    return value(bhst_paid, evidence=[line_4_text, col_text, bhst_scope, line_4_instr, cols_instr])

@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_52",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_5.a",
)
def part_3_section_b_line_5_a(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_44", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_48", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(a)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_53",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_5.b",
)
def part_3_section_b_line_5_b(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_45", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_49", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(b)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_54",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_5.c",
)
def part_3_section_b_line_5_c(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_46", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_50", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(c)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_55",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_5.d",
)
def part_3_section_b_line_5_d(context):
    line_3 = field(context, "ca.source_documents.2025_5870a.page_3.field_47", type="money")
    line_4 = field(context, "ca.source_documents.2025_5870a.page_3.field_51", type="money", blank="zero")
    src = embedded("5 Subtract line 4 from line 3")
    if line_3 is None:
        return no_value(evidence=[src])
    return value(line_3 - line_4, evidence=[src, embedded("(d)")])


@field_rule(
    target="ca.source_documents.2025_5870a.page_3.field_56",
    type="money",
    mode="calculated",
    provides="ca.form5870a.part_3.section_b.line_6",
)
def part_3_section_b_line_6_total_additional_bhst(context):
    line_2a = field(context, "ca.source_documents.2025_5870a.page_2.field_65", type="whole_number")
    yes_a = field(context, "ca.source_documents.2025_5870a.page_2.field_69", type="choice")
    yes_b = field(context, "ca.source_documents.2025_5870a.page_2.field_71", type="choice")
    yes_c = field(context, "ca.source_documents.2025_5870a.page_2.field_73", type="choice")
    yes_d = field(context, "ca.source_documents.2025_5870a.page_2.field_75", type="choice")
    line_8_a = field(context, "ca.source_documents.2025_5870a.page_2.field_85", type="money")
    line_8_b = field(context, "ca.source_documents.2025_5870a.page_2.field_86", type="money")
    line_8_c = field(context, "ca.source_documents.2025_5870a.page_2.field_87", type="money")
    line_8_d = field(context, "ca.source_documents.2025_5870a.page_2.field_88", type="money")
    line_6_text = embedded(
        "Line six. Add line five, columns (a) through (d). Enter here and on Form 540, line sixty two; Form 540 N R, line seventy two; or Form 541, line twenty seven. See instructions"
    )
    bhst_scope = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Complete this section to compute the additional BHST due on a trust distribution accumulated over a period of less\nthan ﬁve years if the recomputed taxable income in Part II, Section B, line 8 is more than $1,000,000. Complete the\nentries for all years you checked “Yes” to Part II, Section B, line 5. Do not include any amounts for any year that you\ncheck “No” to Part II, Section B.",
    )
    line_6_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0010",
        "Line 6 – Add line 5, column (a) through column (d).",
    )
    cols_instr = instruction(
        "ca.source_documents.2025_5870a_instructions.section_0008",
        "Complete the entries for all columns corresponding to the number of years entered on line 2a. If the number entered\non line 2a is:\n\n• 1 – Complete only column (a).\n• 2 – Complete only column (a) and column (b).\n• 3 – Complete only column (a) through column (c).\n• 4 – Complete all columns.",
    )
    threshold = dollars(1000000)
    bhst_applies = line_2a is not None and (
        (line_2a >= 1 and yes_a == "yes" and line_8_a is not None and line_8_a > threshold)
        or (line_2a >= 2 and yes_b == "yes" and line_8_b is not None and line_8_b > threshold)
        or (line_2a >= 3 and yes_c == "yes" and line_8_c is not None and line_8_c > threshold)
        or (line_2a >= 4 and yes_d == "yes" and line_8_d is not None and line_8_d > threshold)
    )
    if not bhst_applies:
        return no_value(evidence=[line_6_text, bhst_scope, line_6_instr, cols_instr])
    line_5_a = field(context, "ca.source_documents.2025_5870a.page_3.field_52", type="money", blank="zero")
    line_5_b = field(context, "ca.source_documents.2025_5870a.page_3.field_53", type="money", blank="zero")
    line_5_c = field(context, "ca.source_documents.2025_5870a.page_3.field_54", type="money", blank="zero")
    line_5_d = field(context, "ca.source_documents.2025_5870a.page_3.field_55", type="money", blank="zero")
    total = dollars(0)
    if line_2a >= 1 and yes_a == "yes":
        total = total + line_5_a
    if line_2a >= 2 and yes_b == "yes":
        total = total + line_5_b
    if line_2a >= 3 and yes_c == "yes":
        total = total + line_5_c
    if line_2a >= 4 and yes_d == "yes":
        total = total + line_5_d
    return value(total, evidence=[line_6_text, bhst_scope, line_6_instr, cols_instr])
