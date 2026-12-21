@field_rule(target="ca.source_documents.2025_3803.page_1.field_1", type="text", mode="copied")
def parent_names_as_shown_on_return(context):
    form_label = embedded("Name(s) as shown on return")
    attach_note = embedded("Attach to Parents’ Form 540 or Form 540NR.")
    instr_quote = instruction(
        "ca.source_documents.2025_3803_instructions.section_0007",
        "Enter your name\nas shown on your tax return. If ﬁling a joint return, include your spouse's/RDP's name",
    )
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    taxable_540 = semantic_value(context, "ca_taxable_income", type="money")
    agi_540nr = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    taxable_540nr = semantic_value(context, "ca.form540nr.total_taxable_income", type="money")

    is_540nr = False
    if name_540nr is not None and name_540 is None:
        is_540nr = True
    elif name_540nr is None and name_540 is None:
        if (agi_540nr is not None or taxable_540nr is not None) and agi_540 is None and taxable_540 is None:
            is_540nr = True

    if is_540nr:
        primary_name = name_540nr
        if primary_name is None or primary_name == "":
            first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
            middle = fact(context, "ca.form540nr.taxpayer.middle_initial", type="text", label="Your middle initial")
            last = fact(context, "taxpayer_last_name", type="text", label="Your last name")
            suffix = fact(context, "ca.form540nr.taxpayer.suffix", type="text", label="Your name suffix")
            primary_name = ""
            for part in (first, middle, last, suffix):
                if part is not None and part != "":
                    if primary_name == "":
                        primary_name = part
                    else:
                        primary_name = primary_name + " " + part
        status = choice(
            context,
            "filing_status",
            label="California filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        spouse_name = ""
        if status == "married_filing_jointly":
            spouse_first = fact(
                context,
                "spouse_first_name",
                type="text",
                label="Spouse's/RDP's first name",
            )
            spouse_middle = fact(
                context,
                "ca.form540nr.spouse.middle_initial",
                type="text",
                label="Spouse's/RDP's middle initial",
            )
            spouse_last = fact(
                context,
                "spouse_last_name",
                type="text",
                label="Spouse's/RDP's last name",
            )
            spouse_suffix = fact(
                context,
                "ca.form540nr.spouse.suffix",
                type="text",
                label="Spouse's/RDP's name suffix",
            )
            for part in (spouse_first, spouse_middle, spouse_last, spouse_suffix):
                if part is not None and part != "":
                    if spouse_name == "":
                        spouse_name = part
                    else:
                        spouse_name = spouse_name + " " + part
    else:
        primary_name = name_540
        if primary_name is None or primary_name == "":
            first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
            middle = fact(context, "taxpayer.middle_initial", type="text", label="Your middle initial")
            last = fact(context, "taxpayer_last_name", type="text", label="Your last name")
            suffix = fact(context, "taxpayer.suffix", type="text", label="Your name suffix")
            primary_name = ""
            for part in (first, middle, last, suffix):
                if part is not None and part != "":
                    if primary_name == "":
                        primary_name = part
                    else:
                        primary_name = primary_name + " " + part
        status = choice(
            context,
            "filing_status",
            label="California filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        spouse_name = ""
        if status == "married_filing_jointly":
            spouse_first = fact(
                context,
                "spouse_first_name",
                type="text",
                label="Spouse's/RDP's first name",
            )
            spouse_middle = fact(
                context,
                "spouse.middle_initial",
                type="text",
                label="Spouse's/RDP's middle initial",
            )
            spouse_last = fact(
                context,
                "spouse_last_name",
                type="text",
                label="Spouse's/RDP's last name",
            )
            spouse_suffix = fact(
                context,
                "spouse.suffix",
                type="text",
                label="Spouse's/RDP's name suffix",
            )
            for part in (spouse_first, spouse_middle, spouse_last, spouse_suffix):
                if part is not None and part != "":
                    if spouse_name == "":
                        spouse_name = part
                    else:
                        spouse_name = spouse_name + " " + part

    if spouse_name != "":
        if primary_name != "":
            full_name = primary_name + " and " + spouse_name
        else:
            full_name = spouse_name
    else:
        full_name = primary_name

    if full_name is None or full_name == "":
        return no_value(evidence=[form_label, attach_note, instr_quote])
    return value(full_name, evidence=[form_label, attach_note, instr_quote])


@field_rule(target="ca.source_documents.2025_3803.page_1.field_2", type="text", mode="user_entry")
def parent_ssn_or_itin(context):
    form_label = embedded("Your SSN or ITIN")
    attach_note = embedded("Attach to Parents’ Form 540 or Form 540NR.")
    instr_quote = instruction(
        "ca.source_documents.2025_3803_instructions.section_0007",
        "enter the SSN or ITIN of the\nperson whose name is shown ﬁrst on the return.",
    )
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    if ssn is None or ssn == "":
        return no_value(evidence=[form_label, attach_note, instr_quote])
    return value(ssn, evidence=[form_label, attach_note, instr_quote])


@field_rule(target="ca.source_documents.2025_3803.page_1.field_3", type="text", mode="user_entry")
def child_full_name(context):
    source = embedded("Child’s name (first, initial, and last)")
    name = fact(
        context,
        "child_name",
        type="text",
        label="Child's full name",
        description="Enter your child's first name, middle initial, and last name.",
    )
    if name is None or name == "":
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_3803.page_1.field_4", type="text", mode="user_entry")
def child_ssn_or_itin(context):
    source = embedded("Child’s SSN or ITIN")
    ssn = fact(
        context,
        "child_ssn",
        type="text",
        label="Child's SSN or ITIN",
        description="Enter your child's 9-digit Social Security Number (SSN) or Individual Taxpayer Identification Number (ITIN).",
    )
    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(target="ca.source_documents.2025_3803.page_1.field_5", type="boolean", mode="user_entry")
def multiple_forms_ftb_3803_attached(context):
    source = embedded("If more than one form FTB 3803 is attached, check here")
    attached = fact(
        context,
        "multiple_forms_attached",
        type="boolean",
        label="More than one form FTB 3803 attached",
        description="Check if more than one form FTB 3803 is attached to your tax return.",
    )
    if attached is None:
        return no_value(evidence=[source])
    return value(attached, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_6",
    type="money",
    mode="user_entry",
)
def child_taxable_interest_income_entry(context):
    taxable_interest = fact(
        context,
        "child_taxable_interest_income",
        type="money",
        label="Child's taxable interest income",
        description="All interest income taxable by California and received by your child in 2025, excluding amounts received as a nominee.",
    )
    return value(
        taxable_interest,
        evidence=[
            embedded("a Enter your child’s taxable interest income"),
            instruction(
                "ca.source_documents.2025_3803_instructions.section_0008",
                "Enter all interest income taxable by California and received by your child in 2025.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_7",
    type="money",
    mode="user_entry",
)
def child_tax_exempt_interest_income_entry(context):
    tax_exempt_interest = fact(
        context,
        "child_tax_exempt_interest_income",
        type="money",
        label="Child's tax-exempt interest income",
        description="Total interest income exempt from California tax (such as U.S. savings bonds, California municipal bonds, and exempt-interest dividends). Do not include on line 1a.",
    )
    return value(
        tax_exempt_interest,
        evidence=[
            embedded("b Enter your child’s tax-exempt interest income. Do not include this amount"),
            instruction(
                "ca.source_documents.2025_3803_instructions.section_0008",
                "If your child received any interest income exempt from California tax, such as interest on United States savings bonds\nor California municipal bonds, enter the total tax-exempt interest on line 1b.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_8",
    type="money",
    mode="user_entry",
)
def child_ordinary_dividends_entry(context):
    ordinary_dividends = fact(
        context,
        "child_ordinary_dividends",
        type="money",
        label="Child's ordinary dividends",
        description="Ordinary dividends received by your child in 2025 (federal Form 1099-DIV, box 1a, plus ordinary dividends through a partnership, S corporation, estate, or trust), excluding nominee distributions.",
    )
    return value(
        ordinary_dividends,
        evidence=[
            embedded("Enter your child’s ordinary dividends. If none, enter 0 . If your child received any dividends as a nominee,"),
            instruction(
                "ca.source_documents.2025_3803_instructions.section_0008",
                "Enter ordinary dividends received by your child in 2025.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_9",
    type="money",
    mode="user_entry",
)
def child_capital_gain_distributions_entry(context):
    capital_gain_distributions = fact(
        context,
        "child_capital_gain_distributions",
        type="money",
        label="Child's capital gain distributions",
        description="Capital gain distributions taxable by California and received by your child in 2025 (federal Form 1099-DIV, box 2a), excluding nominee distributions.",
    )
    return value(
        capital_gain_distributions,
        evidence=[
            embedded("Enter your child’s capital gain distributions. If your child received any capital gain distributions as a nominee,"),
            instruction(
                "ca.source_documents.2025_3803_instructions.section_0008",
                "Enter the capital gain distributions taxable by California and received by your child in 2025.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_10",
    type="money",
    mode="calculated",
    provides="child_total_interest_and_dividends",
)
def child_total_interest_and_dividends(context):
    line_1a = field(context, "ca.source_documents.2025_3803.page_1.field_6", type="money")
    line_2 = field(context, "ca.source_documents.2025_3803.page_1.field_8", type="money")
    line_3 = field(context, "ca.source_documents.2025_3803.page_1.field_9", type="money")
    add_source = embedded(
        "Add line 1a, line 2, and line 3. If the total is $2,700 or less, skip line 5 and line 6 and go to line 7."
    )
    limit_source = embedded(
        "If the total is $13,500 or more, do not file this form. Your child must file his or her own return to report the income"
    )
    if (fact(context, "parent_elected_ftb_3803", type="boolean", label="Parent elected FTB 3803") is False
        or fact(context, "child_had_tax_withheld", type="boolean", label="Tax withheld for child")
        or fact(context, "child_made_estimated_tax_payments", type="boolean", label="Child made estimated tax payments")
        or fact(context, "child_prior_year_overpayment_applied", type="boolean", label="Prior overpayment applied for child")
        or fact(context, "child_files_joint_return", type="boolean", label="Child files joint return")
        or fact(context, "child_qualifies_age_or_student", type="boolean", label="Child meets age or student test") is False):
        return no_value(evidence=[add_source, limit_source])
    if line_1a is None and line_2 is None and line_3 is None:
        return no_value(evidence=[add_source])
    total = (
        (line_1a if line_1a is not None else dollars(0))
        + (line_2 if line_2 is not None else dollars(0))
        + (line_3 if line_3 is not None else dollars(0))
    )
    if total >= dollars(13500):
        return no_value(evidence=[add_source, limit_source])
    return value(total, evidence=[add_source, limit_source])

@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_11",
    type="money",
    mode="calculated",
    provides="child_base_amount",
)
def child_base_amount(context):
    line_4 = field(context, "ca.source_documents.2025_3803.page_1.field_10", type="money")
    skip_source = embedded(
        "If the total is $2,700 or less, skip line 5 and line 6 and go to line 7."
    )
    limit_source = embedded(
        "If the total is $13,500 or more, do not file this form. Your child must file his or her own return to report the income"
    )
    base_source = embedded("Base amount. Enter 2,700")
    if line_4 is None or line_4 <= dollars(2700) or line_4 >= dollars(13500):
        return no_value(evidence=[skip_source, limit_source])
    return value(dollars(2700), evidence=[base_source, skip_source, limit_source])


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_12",
    type="money",
    mode="calculated",
    provides="child_income_exceeding_base_amount",
)
def child_income_exceeding_base_amount(context):
    line_4 = field(context, "ca.source_documents.2025_3803.page_1.field_10", type="money")
    line_5 = field(context, "ca.source_documents.2025_3803.page_1.field_11", type="money")
    sub_source = embedded(
        "Subtract line 5 from line 4. See instructions for where to report this amount"
    )
    limit_source = embedded(
        "If the total is $13,500 or more, do not file this form. Your child must file his or her own return to report the income"
    )
    if line_4 is None or line_5 is None or line_4 >= dollars(13500):
        return no_value(evidence=[sub_source, limit_source])
    return value(line_4 - line_5, evidence=[sub_source, limit_source])


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_13",
    type="money",
    mode="calculated",
    provides="child_amount_not_taxed",
)
def child_amount_not_taxed(context):
    line_4 = field(context, "ca.source_documents.2025_3803.page_1.field_10", type="money")
    amount_source = embedded("Amount not taxed. Enter 1,350.")
    limit_source = embedded(
        "If the total is $13,500 or more, do not file this form. Your child must file his or her own return to report the income"
    )
    if line_4 is None or line_4 >= dollars(13500):
        return no_value(evidence=[amount_source, limit_source])
    return value(dollars(1350), evidence=[amount_source, limit_source])


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_14",
    type="money",
    mode="calculated",
    provides="child_investment_income_less_untaxed",
)
def child_investment_income_less_untaxed(context):
    line_4 = field(context, "ca.source_documents.2025_3803.page_1.field_10", type="money")
    line_7 = field(context, "ca.source_documents.2025_3803.page_1.field_13", type="money")
    sub_source = embedded("Subtract line 7 from line 4. If zero or less, enter 0")
    limit_source = embedded(
        "If the total is $13,500 or more, do not file this form. Your child must file his or her own return to report the income"
    )
    if line_4 is None or line_7 is None or line_4 >= dollars(13500):
        return no_value(evidence=[sub_source, limit_source])
    return value(max(line_4 - line_7, dollars(0)), evidence=[sub_source, limit_source])


@field_rule(
    target="ca.source_documents.2025_3803.page_1.field_15",
    type="money",
    mode="calculated",
    provides="tax_on_child_investment_income",
)
def tax_on_child_investment_income(context):
    line_8 = field(context, "ca.source_documents.2025_3803.page_1.field_14", type="money")
    question_source = embedded("Tax. Is the amount on line 8 less than $1,350?")
    no_source = embedded("No. Enter $14.00 here and see the Note below.")
    yes_source = embedded(
        "Yes. Multiply line 8 by 1% (.01). Enter the result here and see the Note below"
    )
    if line_8 is None:
        return no_value(evidence=[question_source])
    if line_8 < dollars(1350):
        return value(
            round_dollars(line_8 * 0.01),
            evidence=[question_source, yes_source],
        )
    return value(dollars(14), evidence=[question_source, no_source])
