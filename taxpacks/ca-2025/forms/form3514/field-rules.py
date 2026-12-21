@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_1",
    type="text",
    mode="copied",
)
def name_shown_on_return(context):
    ev = embedded("Name(s) as shown on tax return")
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    if name_540 is not None and name_540 != "":
        return value(name_540, evidence=[ev])
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name_540nr is not None and name_540nr != "":
        return value(name_540nr, evidence=[ev])
    name_2ez = semantic_value(context, "side_2_taxpayer_name", type="text")
    if name_2ez is not None and name_2ez != "":
        return value(name_2ez, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_2",
    type="text",
    mode="copied",
)
def your_ssn_or_itin(context):
    ev = embedded("Your SSN or ITIN")
    ssn_2ez = semantic_value(context, "side_2_taxpayer_ssn_or_itin", type="text")
    if ssn_2ez is not None and ssn_2ez != "":
        return value(ssn_2ez, evidence=[ev])
    if (
        semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money") is not None
    ):
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    if ssn is None or ssn == "":
        return no_value(evidence=[ev])
    return value(ssn, evidence=[ev])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_3",
    type="boolean",
    mode="user_entry",
)
def separated_filing_separately_claiming_eitc(context):
    separated = fact(
        context,
        "separated_filing_separately_claiming_caleitc",
        type="boolean",
        label=(
            "If you are separated from your spouse/registered domestic partner (RDP), "
            "filing a separate return, and meet the requirements to claim the California "
            "Earned Income Tax Credit (EITC) (see instructions), check here."
        ),
    )
    return value(
        separated,
        evidence=[
            embedded(
                "If you are separated from your spouse/registered domestic partner (RDP), "
                "filing a separate return, and meet the requirements to claim"
            )
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_4",
    type="choice",
    mode="choice",
)
def irs_previously_disallowed_federal_eic_yes(context):
    disallowed = choice(
        context,
        "irs_previously_disallowed_federal_eic",
        label="Has the IRS previously disallowed your federal Earned Income Credit (EIC)?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded(
        "1 a Has the Internal Revenue Service (IRS) previously disallowed your federal Earned Income Credit (EIC)?"
    )
    step_note = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "Complete line 1, line 2, and line 3 on the form. Then go to Step 2.",
    )
    if disallowed == "yes":
        return value("yes", evidence=[source, embedded("Yes"), step_note])
    return no_value(evidence=[source, step_note])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_5",
    type="choice",
    mode="choice",
)
def irs_previously_disallowed_federal_eic_no(context):
    disallowed = choice(
        context,
        "irs_previously_disallowed_federal_eic",
        label="Has the IRS previously disallowed your federal Earned Income Credit (EIC)?",
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded(
        "1 a Has the Internal Revenue Service (IRS) previously disallowed your federal Earned Income Credit (EIC)?"
    )
    step_note = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "Complete line 1, line 2, and line 3 on the form. Then go to Step 2.",
    )
    if disallowed == "no":
        return value("no", evidence=[source, embedded("No"), step_note])
    return no_value(evidence=[source, step_note])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_6",
    type="choice",
    mode="choice",
)
def ftb_previously_disallowed_california_eitc_yes(context):
    disallowed = choice(
        context,
        "ftb_previously_disallowed_california_eitc",
        label="Has the Franchise Tax Board (FTB) previously disallowed your California EITC?",
        description=(
            "Answer Yes if your California EITC was reduced or disallowed for any reason "
            "other than a math or clerical error and you now want to take the EITC."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded(
        "b Has the Franchise Tax Board (FTB) previously disallowed your California EITC?"
    )
    step_note = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "Complete line 1, line 2, and line 3 on the form. Then go to Step 2.",
    )
    if disallowed == "yes":
        return value("yes", evidence=[source, embedded("Yes"), step_note])
    return no_value(evidence=[source, step_note])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_7",
    type="choice",
    mode="choice",
)
def ftb_previously_disallowed_california_eitc_no(context):
    disallowed = choice(
        context,
        "ftb_previously_disallowed_california_eitc",
        label="Has the Franchise Tax Board (FTB) previously disallowed your California EITC?",
        description=(
            "Answer Yes if your California EITC was reduced or disallowed for any reason "
            "other than a math or clerical error and you now want to take the EITC."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    source = embedded(
        "b Has the Franchise Tax Board (FTB) previously disallowed your California EITC?"
    )
    step_note = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "Complete line 1, line 2, and line 3 on the form. Then go to Step 2.",
    )
    if disallowed == "no":
        return value("no", evidence=[source, embedded("No"), step_note])
    return no_value(evidence=[source, step_note])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_8",
    type="money",
    mode="calculated",
    provides="form3514_federal_adjusted_gross_income",
)
def federal_adjusted_gross_income(context):
    ev_form = embedded(
        "2 Federal adjusted gross income (AGI) (federal Form 1040 or 1040-SR, line 11b)"
    )
    ev_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "Complete line 1, line 2, and line 3 on the form. Then go to Step 2.",
    )
    if (
        semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
    ):
        agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) from Form 540NR, line 13",
        )
    else:
        agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (federal Form 1040 or 1040-SR, line 11b)",
        )
    if agi is None:
        return no_value(evidence=[ev_form, ev_inst])
    return value(agi, evidence=[ev_form, ev_inst])

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_9",
    type="money",
    mode="user_entry",
)
def federal_earned_income_credit(context):
    credit = fact(
        context,
        "federal_earned_income_credit",
        type="money",
        label="3 Federal EIC (federal Form 1040 or 1040-SR, line 27a)",
    )
    return value(
        credit,
        evidence=[
            embedded("3 Federal EIC (federal Form 1040 or 1040-SR, line 27a) • 3")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_10",
    type="money",
    mode="calculated",
    provides="investment_income",
)
def eitc_investment_income(context):
    zero = dollars(0)
    form_line_4 = embedded(
        "4 Investment Income. See instructions for Step 2 – Investment Income"
    )
    step_2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0015",
        "If you are ﬁling Form 540 or Form 540NR, complete Worksheet 1. If you are ﬁling\nForm 540 2EZ, complete Worksheet 2.",
    )

    form540nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form540_2ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )

    if form540nr_agi is not None:
        return_form = "form_540nr"
    elif form540_agi is not None:
        return_form = "form_540"
    elif form540_2ez_income is not None:
        return_form = "form_540_2ez"
    else:
        return_form = choice(
            context,
            "california_return_form_type",
            label="California tax return form",
            description=(
                "California individual income tax return form being filed "
                "(Form 540, Form 540NR, or Form 540 2EZ)."
            ),
            options={
                "form_540": "Form 540",
                "form_540nr": "Form 540NR",
                "form_540_2ez": "Form 540 2EZ",
            },
        )

    if return_form is None:
        return no_value(evidence=[form_line_4, step_2])

    if return_form == "form_540_2ez":
        raw_interest = fact(
            context,
            "total_interest_income",
            type="money",
            label="Taxable interest (Form 540 2EZ, line 10)",
            description="Total interest income from Form 540 2EZ, line 10 (federal Form 1099-INT, box 1).",
        )
        w2_line_1 = zero if raw_interest is None else raw_interest

        raw_1099_int_box_3 = fact(
            context,
            "federal_form_1099_int_box_3",
            type="money",
            label="Interest on U.S. savings bonds and Treasury obligations (federal Form 1099-INT, box 3)",
            description="Amount from federal Form 1099-INT, box 3.",
        )
        int_box_3 = zero if raw_1099_int_box_3 is None else raw_1099_int_box_3

        raw_1099_int_box_8 = fact(
            context,
            "federal_form_1099_int_box_8",
            type="money",
            label="Tax-exempt interest (federal Form 1099-INT, box 8)",
            description="Amount from federal Form 1099-INT, box 8.",
        )
        int_box_8 = zero if raw_1099_int_box_8 is None else raw_1099_int_box_8

        raw_1099_div_box_12 = fact(
            context,
            "federal_form_1099_div_box_12",
            type="money",
            label="Exempt-interest dividends (federal Form 1099-DIV, box 12)",
            description="Amount from federal Form 1099-DIV, box 12.",
        )
        div_box_12 = zero if raw_1099_div_box_12 is None else raw_1099_div_box_12

        w2_line_2 = int_box_3 + int_box_8 + div_box_12

        raw_dividends = fact(
            context,
            "total_dividend_income",
            type="money",
            label="Dividends (Form 540 2EZ, line 11)",
            description="Total dividend income from Form 540 2EZ, line 11 (federal Form 1099-DIV, box 1a).",
        )
        w2_line_3 = zero if raw_dividends is None else raw_dividends

        raw_cap_gains = fact(
            context,
            "capital_gain_distributions",
            type="money",
            label="Capital gain net income (Form 540 2EZ, line 13)",
            description=(
                "Total capital gains distributions from mutual funds from Form 540 2EZ, "
                "line 13 (federal Form 1099-DIV, box 2a)."
            ),
        )
        w2_line_4 = zero if raw_cap_gains is None else raw_cap_gains

        w2_line_5 = w2_line_1 + w2_line_2 + w2_line_3 + w2_line_4
        return value(
            w2_line_5,
            evidence=[
                form_line_4,
                step_2,
                instruction(
                    "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
                    "1. Taxable interest. Enter the amount from Form 540 2EZ, line 10.",
                ),
                instruction(
                    "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
                    "2. Nontaxable interest. Add and enter the amounts from federal Form 1099-INT,\nbox 3 and box 8, and the amount from federal Form 1099-DIV, box 12.",
                ),
                instruction(
                    "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
                    "3. Dividends. Enter the amount from Form 540 2EZ, line 11.",
                ),
                instruction(
                    "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
                    "4. Capital gain net income. Enter the amount from Form 540 2EZ, line 13.",
                ),
                instruction(
                    "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
                    "5. Investment income. Add line 1, line 2, line 3 and line 4. Enter the amount here.",
                ),
                instruction(
                    "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
                    "Enter the amount from line 5 on form FTB 3514, line 4.",
                ),
            ],
        )

    if return_form == "form_540nr":
        raw_fed_2a = fact(
            context,
            "tax_exempt_interest",
            type="money",
            label="Tax-exempt interest (federal Form 1040 or 1040-SR, line 2a)",
            description="Amount from federal Form 1040 or 1040-SR, line 2a.",
        )
        raw_fed_2b = fact(
            context,
            "taxable_interest",
            type="money",
            label="Taxable interest (federal Form 1040 or 1040-SR, line 2b)",
            description="Amount from federal Form 1040 or 1040-SR, line 2b.",
        )
        raw_fed_3b = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Ordinary dividends (federal Form 1040 or 1040-SR, line 3b)",
            description="Amount from federal Form 1040 or 1040-SR, line 3b.",
        )
        raw_fed_7a = fact(
            context,
            "capital_gain_or_loss_federal_amount",
            type="money",
            label="Capital gain or (loss) (federal Form 1040 or 1040-SR, line 7a)",
            description="Amount from federal Form 1040 or 1040-SR, line 7a.",
        )
        raw_fed_8l = fact(
            context,
            "personal_property_rental_income_federal_amount",
            type="money",
            label="Income from rental of personal property (federal Schedule 1 (Form 1040), line 8l)",
            description=(
                "Income from the rental of personal property included on federal "
                "Schedule 1 (Form 1040), line 8l."
            ),
        )
        raw_fed_24b = fact(
            context,
            "personal_property_rental_expenses_federal_amount",
            type="money",
            label="Expenses related to rental of personal property (federal Schedule 1 (Form 1040), line 24b)",
            description=(
                "Expenses related to the rental of personal property included on federal "
                "Schedule 1 (Form 1040), line 24b."
            ),
        )
    else:
        raw_fed_2a = fact(
            context,
            "tax_exempt_interest_federal",
            type="money",
            label="Tax-exempt interest (federal Form 1040 or 1040-SR, line 2a)",
            description="Amount from federal Form 1040 or 1040-SR, line 2a.",
        )
        raw_fed_2b = fact(
            context,
            "taxable_interest",
            type="money",
            label="Taxable interest (federal Form 1040 or 1040-SR, line 2b)",
            description="Amount from federal Form 1040 or 1040-SR, line 2b.",
        )
        raw_fed_3b = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Ordinary dividends (federal Form 1040 or 1040-SR, line 3b)",
            description="Amount from federal Form 1040 or 1040-SR, line 3b.",
        )
        raw_fed_7a = fact(
            context,
            "capital_gain_or_loss_federal",
            type="money",
            label="Capital gain or (loss) (federal Form 1040 or 1040-SR, line 7a)",
            description="Amount from federal Form 1040 or 1040-SR, line 7a.",
        )
        raw_fed_8l = fact(
            context,
            "income_from_rental_of_personal_property_federal",
            type="money",
            label="Income from rental of personal property (federal Schedule 1 (Form 1040), line 8l)",
            description=(
                "Income from the rental of personal property included on federal "
                "Schedule 1 (Form 1040), line 8l."
            ),
        )
        raw_fed_24b = fact(
            context,
            "deductible_expenses_rental_personal_property_federal",
            type="money",
            label="Expenses related to rental of personal property (federal Schedule 1 (Form 1040), line 24b)",
            description=(
                "Expenses related to the rental of personal property included on federal "
                "Schedule 1 (Form 1040), line 24b."
            ),
        )

    fed_2a = zero if raw_fed_2a is None else raw_fed_2a
    fed_2b = zero if raw_fed_2b is None else raw_fed_2b
    w1_line_1 = fed_2a + fed_2b

    raw_fed_8814_1b = fact(
        context,
        "federal_form_8814_line_1b",
        type="money",
        label="Child's tax-exempt interest (federal Form 8814, line 1b)",
        description=(
            "Amount from federal Form 8814, Parents' Election to Report Child's "
            "Interest and Dividends, line 1b."
        ),
    )
    w1_line_2 = zero if raw_fed_8814_1b is None else raw_fed_8814_1b

    w1_line_3 = zero if raw_fed_3b is None else raw_fed_3b

    raw_fed_8814_12 = fact(
        context,
        "federal_form_8814_line_12",
        type="money",
        label="Child's interest and dividends (federal Form 8814, line 12)",
        description=(
            "Amounts from federal Form 8814, Parents' Election to Report Child's "
            "Interest and Dividends, line 12 for child's interest and dividends."
        ),
    )
    w1_line_4 = zero if raw_fed_8814_12 is None else raw_fed_8814_12

    fed_7a = zero if raw_fed_7a is None else raw_fed_7a
    w1_line_5 = max(fed_7a, zero)

    completed_4797_lines_8_and_9 = fact(
        context,
        "completed_federal_form_4797_lines_8_and_9",
        type="boolean",
        label="Completed federal Form 4797, line 8 and line 9",
        description=(
            "Whether you completed federal Form 4797, Sales of Business Property, "
            "line 8 and line 9."
        ),
    )
    if completed_4797_lines_8_and_9:
        raw_fed_4797_9 = fact(
            context,
            "federal_form_4797_line_9",
            type="money",
            label="Gain from federal Form 4797, line 9",
            description="Amount from federal Form 4797, Sales of Business Property, line 9.",
        )
        fed_4797_9 = zero if raw_fed_4797_9 is None else raw_fed_4797_9
        w1_line_6 = max(fed_4797_9, zero)
    else:
        raw_fed_4797_7 = fact(
            context,
            "federal_form_4797_line_7",
            type="money",
            label="Gain or (loss) from federal Form 4797, line 7",
            description="Gain or loss from federal Form 4797, Sales of Business Property, line 7.",
        )
        fed_4797_7 = zero if raw_fed_4797_7 is None else raw_fed_4797_7
        w1_line_6 = max(fed_4797_7, zero)

    w1_line_7 = max(w1_line_5 - w1_line_6, zero)

    raw_passive_income = fact(
        context,
        "federal_schedule_1_line_5_passive_net_income",
        type="money",
        label="Net income from passive activities (federal Schedule 1 (Form 1040), line 5)",
        description=(
            "Total of net income from passive activities included on federal "
            "Schedule 1 (Form 1040), Additional Income and Adjustments to Income, line 5."
        ),
    )
    passive_income = zero if raw_passive_income is None else raw_passive_income
    w1_line_8 = max(passive_income, zero)

    fed_8l = zero if raw_fed_8l is None else raw_fed_8l
    w1_line_9 = max(fed_8l, zero)

    w1_line_10 = zero if raw_fed_24b is None else raw_fed_24b
    w1_line_11 = max(w1_line_9 - w1_line_10, zero)

    w1_line_12 = (
        w1_line_1
        + w1_line_2
        + w1_line_3
        + w1_line_4
        + w1_line_7
        + w1_line_8
        + w1_line_11
    )

    return value(
        w1_line_12,
        evidence=[
            form_line_4,
            step_2,
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "1. Add and enter the amounts from federal Form 1040 or 1040-SR, line 2a and\nline 2b.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "2. Enter the amount from federal Form 8814, Parents’ Election to Report Child’s\nInterest and Dividends, line 1b.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "3. Enter the amount from federal Form 1040 or 1040-SR, line 3b.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "4. Enter any amounts from federal Form 8814, line 12 for child's interest and\ndividends.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "5. Enter the amount from federal Form 1040 or 1040-SR, line 7a. If the result is\nless than zero, enter -0-.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "6. Enter the gain from federal Form 4797, Sales of Business Property, line 7. If\nthe amount on that line is a loss, enter -0-. (But, if you completed federal Form\n4797, line 8 and line 9, enter the amount from line 9 instead).",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "7. Subtract line 6 from line 5. If the result is less than zero, enter -0-.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "8. Enter the total of net income from passive activities included on federal\nSchedule 1 (Form 1040), Additional Income and Adjustments to Income, line 5.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "9. Enter any income from the rental of personal property included on federal\nSchedule 1 (Form 1040), line 8l. If the result is zero or less, enter -0-.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "10. Enter any expenses related to the rental of personal property included on\nfederal Schedule 1 (Form 1040), line 24b.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "11. Subtract line 10 from line 9. If the result is less than zero, enter -0-.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "12. Add the amounts on lines 1, 2, 3, 4, 7, 8, and 11.\nEnter the total.\nThis is your investment income.",
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
                "Enter the amount from line 12 on form FTB 3514, line 4.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_11",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_first_name(context):
    first_name = fact(
        context,
        "qualifying_child_1_first_name",
        type="text",
        label="5 First name.",
    )
    return value(
        first_name,
        evidence=[
            embedded("Child 1"),
            embedded("5 First name."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_12",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_last_name(context):
    last_name = fact(
        context,
        "qualifying_child_1_last_name",
        type="text",
        label="6 Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Child 1"),
            embedded("6 Last name"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_13",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "qualifying_child_1_ssn_or_itin",
        type="text",
        label="7 SSN or ITIN. See instructions.",
    )
    return value(
        ssn_or_itin,
        evidence=[
            embedded("Child 1"),
            embedded("7 SSN or ITIN."),
            embedded("See instructions."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_14",
    type="date",
    mode="user_entry",
)
def qualifying_child_1_date_of_birth(context):
    date_of_birth = fact(
        context,
        "qualifying_child_1_date_of_birth",
        type="date",
        label=(
            "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger "
            "than you (or your spouse/RDP, if filing jointly), skip line 9a and line 9b; "
            "go to line 10."
        ),
    )
    return value(
        date_of_birth,
        evidence=[
            embedded("Child 1"),
            embedded(
                "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),"
            ),
            embedded("skip line 9a and line 9b; go to line 10."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_15",
    type="choice",
    mode="choice",
)
def qualifying_child_1_student_under_24_yes(context):
    child_col = embedded("Child 1")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_question = embedded(
        "9 a Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse/RDP, if filing jointly)?"
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    student_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A student is a child who during any part of 5 calendar months of 2025 was enrolled\nas a full-time student at a school, or took a full-time, on-farm training course given\nby a school or a state, county, or local government agency.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_11",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_12",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9a_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_14",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9a_question])

    answer = choice(
        context,
        "qualifying_child_1_student_under_24",
        label="Child 1 under age 24 at the end of 2025, a student, and younger than you (or spouse/RDP if filing jointly)?",
        description=(
            "Answer Yes if Child 1 was under age 24 at the end of 2025, enrolled as a "
            "full-time student during any part of 5 calendar months of 2025, and younger "
            "than you (or your spouse/RDP, if filing jointly)."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value(
            "yes",
            evidence=[child_col, line_9a_question, line_9a_flow, embedded("Yes"), student_def],
        )
    return no_value(evidence=[child_col, line_9a_question, line_9a_flow, student_def])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_16",
    type="choice",
    mode="choice",
)
def qualifying_child_1_student_under_24_no(context):
    child_col = embedded("Child 1")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_question = embedded(
        "9 a Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse/RDP, if filing jointly)?"
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    student_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A student is a child who during any part of 5 calendar months of 2025 was enrolled\nas a full-time student at a school, or took a full-time, on-farm training course given\nby a school or a state, county, or local government agency.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_11",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_12",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9a_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_14",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9a_question])

    answer = choice(
        context,
        "qualifying_child_1_student_under_24",
        label="Child 1 under age 24 at the end of 2025, a student, and younger than you (or spouse/RDP if filing jointly)?",
        description=(
            "Answer Yes if Child 1 was under age 24 at the end of 2025, enrolled as a "
            "full-time student during any part of 5 calendar months of 2025, and younger "
            "than you (or your spouse/RDP, if filing jointly)."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value(
            "no",
            evidence=[child_col, line_9a_question, line_9a_flow, embedded("No"), student_def],
        )
    return no_value(evidence=[child_col, line_9a_question, line_9a_flow, student_def])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_17",
    type="choice",
    mode="choice",
)
def qualifying_child_1_permanently_disabled_yes(context):
    child_col = embedded("Child 1")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    line_9b_question = embedded(
        "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
    )
    line_9b_not_qualifying = embedded("The child is not a qualifying child.")
    disabled_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A person is permanently and totally disabled if, at any time in 2025, the person\ncould not engage in any substantial gainful activity because of a physical or mental\ncondition and a doctor has determined that this condition (a) has lasted or can be\nexpected to last continuously for at least a year, or (b) can be expected to lead to\ndeath.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_11",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_12",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9b_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_14",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9b_question])

    line_9a_yes = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_15",
        type="choice",
    )
    if line_9a_yes == "yes":
        return no_value(evidence=[child_col, line_9a_flow, line_9b_question])

    answer = choice(
        context,
        "qualifying_child_1_permanently_disabled",
        label="Was Child 1 permanently and totally disabled during any part of 2025?",
        description=(
            "Answer Yes if Child 1 could not engage in any substantial gainful activity "
            "at any time in 2025 due to a physical or mental condition that a doctor "
            "determined has lasted or can be expected to last continuously for at least "
            "a year, or can be expected to lead to death."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value(
            "yes",
            evidence=[
                child_col,
                line_9b_question,
                line_9b_not_qualifying,
                embedded("Yes"),
                disabled_def,
            ],
        )
    return no_value(
        evidence=[child_col, line_9b_question, line_9b_not_qualifying, disabled_def]
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_18",
    type="choice",
    mode="choice",
)
def qualifying_child_1_permanently_disabled_no(context):
    child_col = embedded("Child 1")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    line_9b_question = embedded(
        "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
    )
    line_9b_not_qualifying = embedded("The child is not a qualifying child.")
    disabled_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A person is permanently and totally disabled if, at any time in 2025, the person\ncould not engage in any substantial gainful activity because of a physical or mental\ncondition and a doctor has determined that this condition (a) has lasted or can be\nexpected to last continuously for at least a year, or (b) can be expected to lead to\ndeath.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_11",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_12",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9b_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_14",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9b_question])

    line_9a_yes = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_15",
        type="choice",
    )
    if line_9a_yes == "yes":
        return no_value(evidence=[child_col, line_9a_flow, line_9b_question])

    answer = choice(
        context,
        "qualifying_child_1_permanently_disabled",
        label="Was Child 1 permanently and totally disabled during any part of 2025?",
        description=(
            "Answer Yes if Child 1 could not engage in any substantial gainful activity "
            "at any time in 2025 due to a physical or mental condition that a doctor "
            "determined has lasted or can be expected to last continuously for at least "
            "a year, or can be expected to lead to death."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value(
            "no",
            evidence=[
                child_col,
                line_9b_question,
                line_9b_not_qualifying,
                embedded("No"),
                disabled_def,
            ],
        )
    return no_value(
        evidence=[child_col, line_9b_question, line_9b_not_qualifying, disabled_def]
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_19",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_relationship(context):
    child_col = embedded("Child 1")
    line_10 = embedded("10 Child’s relationship to you. See instructions.")
    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_11",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_12",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(
            evidence=[
                child_col,
                embedded(
                    "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
                ),
                line_10,
            ]
        )

    line_9b_no = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_18",
        type="choice",
    )
    if line_9b_no == "no":
        return no_value(
            evidence=[
                child_col,
                embedded(
                    "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
                ),
                embedded("The child is not a qualifying child."),
                line_10,
            ]
        )

    relationship = fact(
        context,
        "qualifying_child_1_relationship",
        type="text",
        label="Child 1 relationship to you",
        description=(
            "Child 1's relationship to you (for example, son, daughter, stepchild, "
            "foster child, brother, sister, stepbrother, stepsister, half brother, "
            "half sister, grandchild, niece, or nephew)."
        ),
    )
    return value(
        relationship,
        evidence=[
            child_col,
            line_10,
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
                "For additional information, see qualifying child deﬁnition.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_20",
    type="whole_number",
    mode="user_entry",
)
def qualifying_child_1_days_lived_in_california(context):
    days = fact(
        context,
        "qualifying_child_1_days_lived_in_california",
        type="whole_number",
        label=(
            "11 Number of days child lived with you in California during 2025. "
            "Do not enter more than 365 days (or more than 366 days if it is a leap year). See instr."
        ),
    )
    return value(
        days,
        evidence=[
            embedded("Child 1"),
            embedded(
                "11 Number of days child lived with you in California during 2025. "
                "Do not enter more than 365 days (or more than 366 days if it is a leap year). See instr."
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_21",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_first_name(context):
    first_name = fact(
        context,
        "qualifying_child_2_first_name",
        type="text",
        label="5 First name.",
    )
    return value(
        first_name,
        evidence=[
            embedded("Child 2"),
            embedded("5 First name."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_22",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_last_name(context):
    last_name = fact(
        context,
        "qualifying_child_2_last_name",
        type="text",
        label="6 Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Child 2"),
            embedded("6 Last name"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_23",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "qualifying_child_2_ssn_or_itin",
        type="text",
        label="7 SSN or ITIN. See instructions.",
    )
    return value(
        ssn_or_itin,
        evidence=[
            embedded("Child 2"),
            embedded("7 SSN or ITIN."),
            embedded("See instructions."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_24",
    type="date",
    mode="user_entry",
)
def qualifying_child_2_date_of_birth(context):
    date_of_birth = fact(
        context,
        "qualifying_child_2_date_of_birth",
        type="date",
        label=(
            "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger "
            "than you (or your spouse/RDP, if filing jointly), skip line 9a and line 9b; "
            "go to line 10."
        ),
    )
    return value(
        date_of_birth,
        evidence=[
            embedded("Child 2"),
            embedded(
                "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),"
            ),
            embedded("skip line 9a and line 9b; go to line 10."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_25",
    type="choice",
    mode="choice",
)
def qualifying_child_2_student_under_24_yes(context):
    child_col = embedded("Child 2")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_question = embedded(
        "9 a Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse/RDP, if filing jointly)?"
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    student_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A student is a child who during any part of 5 calendar months of 2025 was enrolled\nas a full-time student at a school, or took a full-time, on-farm training course given\nby a school or a state, county, or local government agency.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_21",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_22",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9a_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_24",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9a_question])

    answer = choice(
        context,
        "qualifying_child_2_student_under_24",
        label="Child 2 under age 24 at the end of 2025, a student, and younger than you (or spouse/RDP if filing jointly)?",
        description=(
            "Answer Yes if Child 2 was under age 24 at the end of 2025, enrolled as a "
            "full-time student during any part of 5 calendar months of 2025, and younger "
            "than you (or your spouse/RDP, if filing jointly)."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value(
            "yes",
            evidence=[child_col, line_9a_question, line_9a_flow, embedded("Yes"), student_def],
        )
    return no_value(evidence=[child_col, line_9a_question, line_9a_flow, student_def])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_26",
    type="choice",
    mode="choice",
)
def qualifying_child_2_student_under_24_no(context):
    child_col = embedded("Child 2")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_question = embedded(
        "9 a Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse/RDP, if filing jointly)?"
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    student_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A student is a child who during any part of 5 calendar months of 2025 was enrolled\nas a full-time student at a school, or took a full-time, on-farm training course given\nby a school or a state, county, or local government agency.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_21",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_22",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9a_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_24",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9a_question])

    answer = choice(
        context,
        "qualifying_child_2_student_under_24",
        label="Child 2 under age 24 at the end of 2025, a student, and younger than you (or spouse/RDP if filing jointly)?",
        description=(
            "Answer Yes if Child 2 was under age 24 at the end of 2025, enrolled as a "
            "full-time student during any part of 5 calendar months of 2025, and younger "
            "than you (or your spouse/RDP, if filing jointly)."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value(
            "no",
            evidence=[child_col, line_9a_question, line_9a_flow, embedded("No"), student_def],
        )
    return no_value(evidence=[child_col, line_9a_question, line_9a_flow, student_def])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_27",
    type="choice",
    mode="choice",
)
def qualifying_child_2_permanently_disabled_yes(context):
    child_col = embedded("Child 2")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    line_9b_question = embedded(
        "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
    )
    line_9b_not_qualifying = embedded("The child is not a qualifying child.")
    disabled_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A person is permanently and totally disabled if, at any time in 2025, the person\ncould not engage in any substantial gainful activity because of a physical or mental\ncondition and a doctor has determined that this condition (a) has lasted or can be\nexpected to last continuously for at least a year, or (b) can be expected to lead to\ndeath.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_21",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_22",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9b_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_24",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9b_question])

    line_9a_yes = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_25",
        type="choice",
    )
    if line_9a_yes == "yes":
        return no_value(evidence=[child_col, line_9a_flow, line_9b_question])

    answer = choice(
        context,
        "qualifying_child_2_permanently_disabled",
        label="Was Child 2 permanently and totally disabled during any part of 2025?",
        description=(
            "Answer Yes if Child 2 could not engage in any substantial gainful activity "
            "at any time in 2025 due to a physical or mental condition that a doctor "
            "determined has lasted or can be expected to last continuously for at least "
            "a year, or can be expected to lead to death."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value(
            "yes",
            evidence=[
                child_col,
                line_9b_question,
                line_9b_not_qualifying,
                embedded("Yes"),
                disabled_def,
            ],
        )
    return no_value(
        evidence=[child_col, line_9b_question, line_9b_not_qualifying, disabled_def]
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_28",
    type="choice",
    mode="choice",
)
def qualifying_child_2_permanently_disabled_no(context):
    child_col = embedded("Child 2")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    line_9b_question = embedded(
        "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
    )
    line_9b_not_qualifying = embedded("The child is not a qualifying child.")
    disabled_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A person is permanently and totally disabled if, at any time in 2025, the person\ncould not engage in any substantial gainful activity because of a physical or mental\ncondition and a doctor has determined that this condition (a) has lasted or can be\nexpected to last continuously for at least a year, or (b) can be expected to lead to\ndeath.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_21",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_22",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9b_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_24",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9b_question])

    line_9a_yes = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_25",
        type="choice",
    )
    if line_9a_yes == "yes":
        return no_value(evidence=[child_col, line_9a_flow, line_9b_question])

    answer = choice(
        context,
        "qualifying_child_2_permanently_disabled",
        label="Was Child 2 permanently and totally disabled during any part of 2025?",
        description=(
            "Answer Yes if Child 2 could not engage in any substantial gainful activity "
            "at any time in 2025 due to a physical or mental condition that a doctor "
            "determined has lasted or can be expected to last continuously for at least "
            "a year, or can be expected to lead to death."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value(
            "no",
            evidence=[
                child_col,
                line_9b_question,
                line_9b_not_qualifying,
                embedded("No"),
                disabled_def,
            ],
        )
    return no_value(
        evidence=[child_col, line_9b_question, line_9b_not_qualifying, disabled_def]
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_29",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_relationship(context):
    child_col = embedded("Child 2")
    line_10 = embedded("10 Child’s relationship to you. See instructions.")
    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_21",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_22",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(
            evidence=[
                child_col,
                embedded(
                    "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
                ),
                line_10,
            ]
        )

    line_9b_no = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_28",
        type="choice",
    )
    if line_9b_no == "no":
        return no_value(
            evidence=[
                child_col,
                embedded(
                    "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
                ),
                embedded("The child is not a qualifying child."),
                line_10,
            ]
        )

    relationship = fact(
        context,
        "qualifying_child_2_relationship",
        type="text",
        label="Child 2 relationship to you",
        description=(
            "Child 2's relationship to you (for example, son, daughter, stepchild, "
            "foster child, brother, sister, stepbrother, stepsister, half brother, "
            "half sister, grandchild, niece, or nephew)."
        ),
    )
    return value(
        relationship,
        evidence=[
            child_col,
            line_10,
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
                "For additional information, see qualifying child deﬁnition.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_30",
    type="whole_number",
    mode="user_entry",
)
def qualifying_child_2_days_lived_in_california(context):
    days = fact(
        context,
        "qualifying_child_2_days_lived_in_california",
        type="whole_number",
        label=(
            "11 Number of days child lived with you in California during 2025. "
            "Do not enter more than 365 days (or more than 366 days if it is a leap year). See instr."
        ),
    )
    return value(
        days,
        evidence=[
            embedded("Child 2"),
            embedded(
                "11 Number of days child lived with you in California during 2025. "
                "Do not enter more than 365 days (or more than 366 days if it is a leap year). See instr."
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_31",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_first_name(context):
    first_name = fact(
        context,
        "qualifying_child_3_first_name",
        type="text",
        label="5 First name.",
    )
    return value(
        first_name,
        evidence=[
            embedded("Child 3"),
            embedded("5 First name."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_32",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_last_name(context):
    last_name = fact(
        context,
        "qualifying_child_3_last_name",
        type="text",
        label="6 Last name",
    )
    return value(
        last_name,
        evidence=[
            embedded("Child 3"),
            embedded("6 Last name"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_33",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_ssn_or_itin(context):
    ssn_or_itin = fact(
        context,
        "qualifying_child_3_ssn_or_itin",
        type="text",
        label="7 SSN or ITIN. See instructions.",
    )
    return value(
        ssn_or_itin,
        evidence=[
            embedded("Child 3"),
            embedded("7 SSN or ITIN."),
            embedded("See instructions."),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_34",
    type="date",
    mode="user_entry",
)
def qualifying_child_3_date_of_birth(context):
    date_of_birth = fact(
        context,
        "qualifying_child_3_date_of_birth",
        type="date",
        label=(
            "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger "
            "than you (or your spouse/RDP, if filing jointly), skip line 9a and line 9b; "
            "go to line 10."
        ),
    )
    return value(
        date_of_birth,
        evidence=[
            embedded("Child 3"),
            embedded(
                "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),"
            ),
            embedded("skip line 9a and line 9b; go to line 10."),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_35",
    type="choice",
    mode="choice",
)
def qualifying_child_3_student_under_24_yes(context):
    child_col = embedded("Child 3")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_question = embedded(
        "9 a Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse/RDP, if filing jointly)?"
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    student_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A student is a child who during any part of 5 calendar months of 2025 was enrolled\nas a full-time student at a school, or took a full-time, on-farm training course given\nby a school or a state, county, or local government agency.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_31",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_32",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9a_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_34",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9a_question])

    answer = choice(
        context,
        "qualifying_child_3_student_under_24",
        label="Child 3 under age 24 at the end of 2025, a student, and younger than you (or spouse/RDP if filing jointly)?",
        description=(
            "Answer Yes if Child 3 was under age 24 at the end of 2025, enrolled as a "
            "full-time student during any part of 5 calendar months of 2025, and younger "
            "than you (or your spouse/RDP, if filing jointly)."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value(
            "yes",
            evidence=[child_col, line_9a_question, line_9a_flow, embedded("Yes"), student_def],
        )
    return no_value(evidence=[child_col, line_9a_question, line_9a_flow, student_def])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_36",
    type="choice",
    mode="choice",
)
def qualifying_child_3_student_under_24_no(context):
    child_col = embedded("Child 3")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_question = embedded(
        "9 a Was the child under age 24 at the end of 2025, a student, and younger than you (or your spouse/RDP, if filing jointly)?"
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    student_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A student is a child who during any part of 5 calendar months of 2025 was enrolled\nas a full-time student at a school, or took a full-time, on-farm training course given\nby a school or a state, county, or local government agency.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_31",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_32",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9a_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_34",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9a_question])

    answer = choice(
        context,
        "qualifying_child_3_student_under_24",
        label="Child 3 under age 24 at the end of 2025, a student, and younger than you (or spouse/RDP if filing jointly)?",
        description=(
            "Answer Yes if Child 3 was under age 24 at the end of 2025, enrolled as a "
            "full-time student during any part of 5 calendar months of 2025, and younger "
            "than you (or your spouse/RDP, if filing jointly)."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value(
            "no",
            evidence=[child_col, line_9a_question, line_9a_flow, embedded("No"), student_def],
        )
    return no_value(evidence=[child_col, line_9a_question, line_9a_flow, student_def])


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_37",
    type="choice",
    mode="choice",
)
def qualifying_child_3_permanently_disabled_yes(context):
    child_col = embedded("Child 3")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    line_9b_question = embedded(
        "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
    )
    line_9b_not_qualifying = embedded("The child is not a qualifying child.")
    disabled_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A person is permanently and totally disabled if, at any time in 2025, the person\ncould not engage in any substantial gainful activity because of a physical or mental\ncondition and a doctor has determined that this condition (a) has lasted or can be\nexpected to last continuously for at least a year, or (b) can be expected to lead to\ndeath.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_31",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_32",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9b_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_34",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9b_question])

    line_9a_yes = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_35",
        type="choice",
    )
    if line_9a_yes == "yes":
        return no_value(evidence=[child_col, line_9a_flow, line_9b_question])

    answer = choice(
        context,
        "qualifying_child_3_permanently_disabled",
        label="Was Child 3 permanently and totally disabled during any part of 2025?",
        description=(
            "Answer Yes if Child 3 could not engage in any substantial gainful activity "
            "at any time in 2025 due to a physical or mental condition that a doctor "
            "determined has lasted or can be expected to last continuously for at least "
            "a year, or can be expected to lead to death."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "yes":
        return value(
            "yes",
            evidence=[
                child_col,
                line_9b_question,
                line_9b_not_qualifying,
                embedded("Yes"),
                disabled_def,
            ],
        )
    return no_value(
        evidence=[child_col, line_9b_question, line_9b_not_qualifying, disabled_def]
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_38",
    type="choice",
    mode="choice",
)
def qualifying_child_3_permanently_disabled_no(context):
    child_col = embedded("Child 3")
    part_iii_note = embedded(
        "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
    )
    dob_skip_rule = embedded(
        "8 Date of birth (mm/dd/yyyy). If born after 2006 and the child is younger than you (or your spouse/RDP, if filing jointly),\nskip line 9a and line 9b; go to line 10."
    )
    line_9a_flow = embedded(
        "If yes, go to line 10. If no, go to line 9b. See instructions."
    )
    line_9b_question = embedded(
        "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
    )
    line_9b_not_qualifying = embedded("The child is not a qualifying child.")
    disabled_def = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "A person is permanently and totally disabled if, at any time in 2025, the person\ncould not engage in any substantial gainful activity because of a physical or mental\ncondition and a doctor has determined that this condition (a) has lasted or can be\nexpected to last continuously for at least a year, or (b) can be expected to lead to\ndeath.",
    )

    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_31",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_32",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(evidence=[child_col, part_iii_note, line_9b_question])

    child_dob = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_34",
        type="date",
    )
    if child_dob is not None and child_dob >= date("2007-01-02"):
        form540nr_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        form540_agi = semantic_value(
            context,
            "ca_adjusted_gross_income",
            type="money",
        )
        form540_2ez_income = semantic_value(
            context,
            "total_income",
            type="money",
        )
        if form540nr_agi is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
        elif form540_agi is None and form540_2ez_income is not None:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
        else:
            parent_filing_status = choice(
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
            taxpayer_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
            spouse_dob = None
            if parent_filing_status == "married_filing_jointly":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )

        if taxpayer_dob is None and spouse_dob is None:
            younger_than_parent = True
        else:
            younger_than_taxpayer = taxpayer_dob is not None and child_dob > taxpayer_dob
            younger_than_spouse = spouse_dob is not None and child_dob > spouse_dob
            younger_than_parent = younger_than_taxpayer or younger_than_spouse

        if younger_than_parent:
            return no_value(evidence=[child_col, dob_skip_rule, line_9b_question])

    line_9a_yes = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_35",
        type="choice",
    )
    if line_9a_yes == "yes":
        return no_value(evidence=[child_col, line_9a_flow, line_9b_question])

    answer = choice(
        context,
        "qualifying_child_3_permanently_disabled",
        label="Was Child 3 permanently and totally disabled during any part of 2025?",
        description=(
            "Answer Yes if Child 3 could not engage in any substantial gainful activity "
            "at any time in 2025 due to a physical or mental condition that a doctor "
            "determined has lasted or can be expected to last continuously for at least "
            "a year, or can be expected to lead to death."
        ),
        options={"yes": "Yes", "no": "No"},
    )
    if answer == "no":
        return value(
            "no",
            evidence=[
                child_col,
                line_9b_question,
                line_9b_not_qualifying,
                embedded("No"),
                disabled_def,
            ],
        )
    return no_value(
        evidence=[child_col, line_9b_question, line_9b_not_qualifying, disabled_def]
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_39",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_relationship(context):
    child_col = embedded("Child 3")
    line_10 = embedded("10 Child’s relationship to you. See instructions.")
    first_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_31",
        type="text",
    )
    last_name = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_32",
        type="text",
    )
    if not first_name and not last_name:
        return no_value(
            evidence=[
                child_col,
                embedded(
                    "Qualifying Child Information (Complete line 5 through line 12 for each child under Child 1, Child 2, or Child 3, as applicable.)"
                ),
                line_10,
            ]
        )

    line_9b_no = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_38",
        type="choice",
    )
    if line_9b_no == "no":
        return no_value(
            evidence=[
                child_col,
                embedded(
                    "b Was the child permanently and totally disabled during any part of 2025? If yes, go to line 10. If no, stop here."
                ),
                embedded("The child is not a qualifying child."),
                line_10,
            ]
        )

    relationship = fact(
        context,
        "qualifying_child_3_relationship",
        type="text",
        label="Child 3 relationship to you",
        description=(
            "Child 3's relationship to you (for example, son, daughter, stepchild, "
            "foster child, brother, sister, stepbrother, stepsister, half brother, "
            "half sister, grandchild, niece, or nephew)."
        ),
    )
    return value(
        relationship,
        evidence=[
            child_col,
            line_10,
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
                "For additional information, see qualifying child deﬁnition.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_1.field_40",
    type="whole_number",
    mode="user_entry",
)
def qualifying_child_3_days_lived_in_california(context):
    days = fact(
        context,
        "qualifying_child_3_days_lived_in_california",
        type="whole_number",
        label=(
            "11 Number of days child lived with you in California during 2025. "
            "Do not enter more than 365 days (or more than 366 days if it is a leap year). See instr."
        ),
    )
    return value(
        days,
        evidence=[
            embedded("Child 3"),
            embedded(
                "11 Number of days child lived with you in California during 2025. "
                "Do not enter more than 365 days (or more than 366 days if it is a leap year). See instr."
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_1",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_street_address(context):
    address = fact(
        context,
        "qualifying_child_1_street_address",
        type="text",
        label="12 Child’s physical address during 2025. See instructions. a Street address (number, street, and apt. no./ste. no.)",
    )
    return value(
        address,
        evidence=[
            embedded("Child 1"),
            embedded("12 Child’s physical address during 2025. See instructions."),
            embedded("a Street address (number, street, and apt. no./ste. no.)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_2",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_city(context):
    city = fact(
        context,
        "qualifying_child_1_city",
        type="text",
        label="b City",
    )
    return value(
        city,
        evidence=[
            embedded("Child 1"),
            embedded("b City"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_3",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_state(context):
    state = fact(
        context,
        "qualifying_child_1_state",
        type="text",
        label="c State",
    )
    return value(
        state,
        evidence=[
            embedded("Child 1"),
            embedded("c State"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_4",
    type="text",
    mode="user_entry",
)
def qualifying_child_1_zip_code(context):
    zip_code = fact(
        context,
        "qualifying_child_1_zip_code",
        type="text",
        label="d ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Child 1"),
            embedded("d ZIP code"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_5",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_street_address(context):
    address = fact(
        context,
        "qualifying_child_2_street_address",
        type="text",
        label="a Street address (number, street, and apt. no./ste. no.)",
    )
    return value(
        address,
        evidence=[
            embedded("Child 2"),
            embedded("a Street address (number, street, and apt. no./ste. no.)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_6",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_city(context):
    city = fact(
        context,
        "qualifying_child_2_city",
        type="text",
        label="b City",
    )
    return value(
        city,
        evidence=[
            embedded("Child 2"),
            embedded("b City"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_7",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_state(context):
    state = fact(
        context,
        "qualifying_child_2_state",
        type="text",
        label="c State",
    )
    return value(
        state,
        evidence=[
            embedded("Child 2"),
            embedded("c State"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_8",
    type="text",
    mode="user_entry",
)
def qualifying_child_2_zip_code(context):
    zip_code = fact(
        context,
        "qualifying_child_2_zip_code",
        type="text",
        label="d ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Child 2"),
            embedded("d ZIP code"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_9",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_street_address(context):
    address = fact(
        context,
        "qualifying_child_3_street_address",
        type="text",
        label="a Street address (number, street, and apt. no./ste. no.)",
    )
    return value(
        address,
        evidence=[
            embedded("Child 3"),
            embedded("a Street address (number, street, and apt. no./ste. no.)"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_10",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_city(context):
    city = fact(
        context,
        "qualifying_child_3_city",
        type="text",
        label="b City",
    )
    return value(
        city,
        evidence=[
            embedded("Child 3"),
            embedded("b City"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_11",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_state(context):
    state = fact(
        context,
        "qualifying_child_3_state",
        type="text",
        label="c State",
    )
    return value(
        state,
        evidence=[
            embedded("Child 3"),
            embedded("c State"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_12",
    type="text",
    mode="user_entry",
)
def qualifying_child_3_zip_code(context):
    zip_code = fact(
        context,
        "qualifying_child_3_zip_code",
        type="text",
        label="d ZIP code",
    )
    return value(
        zip_code,
        evidence=[
            embedded("Child 3"),
            embedded("d ZIP code"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_13",
    type="money",
    mode="user_entry",
)
def california_wages_salaries_tips(context):
    wages = fact(
        context,
        "california_wages_salaries_tips",
        type="money",
        label="13 Wages, salaries, tips, and other employee compensation, subject to California withholding. See instructions",
    )
    return value(
        wages,
        evidence=[
            embedded(
                "13 Wages, salaries, tips, and other employee compensation, subject to California withholding. See instructions"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_14",
    type="money",
    mode="user_entry",
)
def in_home_supportive_services_payments(context):
    ihss = fact(
        context,
        "in_home_supportive_services_payments",
        type="money",
        label="14 IHSS payments. See instructions",
    )
    return value(
        ihss,
        evidence=[
            embedded("14 IHSS payments. See instructions")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_15",
    type="money",
    mode="user_entry",
)
def inmate_wages_or_nonqualified_deferred_compensation(context):
    inmate_wages = fact(
        context,
        "inmate_wages_or_nonqualified_deferred_compensation",
        type="money",
        label="15 Prison inmate wages and/or pension or annuity from a nonqualified deferred compensation plan or a nongovernmental IRC Section 457 plan. See instructions",
    )
    return value(
        inmate_wages,
        evidence=[
            embedded(
                "15 Prison inmate wages and/or pension or annuity from a nonqualified deferred compensation plan or a"
            )
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_16",
    type="money",
    mode="calculated",
    provides="california_wages_less_ihss_and_inmate_wages",
)
def california_wages_less_ihss_and_inmate_wages(context):
    line_13 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_15",
        type="money",
        blank="zero",
    )
    result = line_13 - line_14 - line_15
    return value(
        result,
        evidence=[
            embedded("16 Subtract line 14 and line 15 from line 13")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_17",
    type="money",
    mode="user_entry",
)
def nontaxable_combat_pay(context):
    combat_pay = fact(
        context,
        "nontaxable_combat_pay",
        type="money",
        label="17 Nontaxable combat pay. See instructions",
    )
    return value(
        combat_pay,
        evidence=[
            embedded("17 Nontaxable combat pay. See instructions")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_18",
    type="money",
    mode="calculated",
    provides="business_income_or_loss",
)
def business_income_or_loss(context):
    zero = dollars(0)
    form_line_18 = embedded(
        "18 Business income or (loss). Enter amount from Worksheet 3, line 5. See instructions"
    )
    step_5_note = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0020",
        "If you are self-employed and have net earnings from self-employment, go to\nWorksheet 3 to ﬁgure your business income or loss.",
    )
    ws3_line_1_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0021",
        "1. Business income or (loss). Enter the amount from federal Schedule 1 (Form\n1040), line 3.",
    )
    ws3_line_2_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0021",
        "2. Farm income or (loss). Enter the amount from federal Schedule 1 (Form 1040),\nline 6.",
    )
    ws3_line_3_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0021",
        "3. Self-employment earnings from partnerships reported on federal\nSchedule(s) K-1. Enter the net proﬁt (or loss) from federal Schedule K-1 (Form\n1065), box 14, code A.",
    )
    ws3_line_4_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0021",
        "4. Deductible part of self-employment tax. Enter the amount from federal\nSchedule 1 (Form 1040), line 15.",
    )
    ws3_line_5_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0021",
        "5. Total business income or (loss). Add line 1, line 2, line 3, and subtract line 4.\nEnter the amount here and on form FTB 3514, line 18.",
    )

    form540nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form540_2ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )

    if form540nr_agi is not None:
        return_form = "form_540nr"
    elif form540_agi is not None:
        return_form = "form_540"
    elif form540_2ez_income is not None:
        return_form = "form_540_2ez"
    else:
        return_form = choice(
            context,
            "california_return_form_type",
            label="California tax return form",
            description=(
                "California individual income tax return form being filed "
                "(Form 540, Form 540NR, or Form 540 2EZ)."
            ),
            options={
                "form_540": "Form 540",
                "form_540nr": "Form 540NR",
                "form_540_2ez": "Form 540 2EZ",
            },
        )

    if return_form == "form_540nr":
        raw_line_1 = fact(
            context,
            "business_income_or_loss_federal_amount",
            type="money",
            label="Business income or (loss) (federal Schedule 1 (Form 1040), line 3)",
            description="Business income or (loss) from federal Schedule 1 (Form 1040), line 3.",
        )
        raw_line_2 = fact(
            context,
            "farm_income_or_loss_federal_amount",
            type="money",
            label="Farm income or (loss) (federal Schedule 1 (Form 1040), line 6)",
            description="Farm income or (loss) from federal Schedule 1 (Form 1040), line 6.",
        )
        raw_line_4 = fact(
            context,
            "deductible_part_of_self_employment_tax_federal_amount",
            type="money",
            label="Deductible part of self-employment tax (federal Schedule 1 (Form 1040), line 15)",
            description="Deductible part of self-employment tax from federal Schedule 1 (Form 1040), line 15.",
        )
    else:
        raw_line_1 = fact(
            context,
            "business_income_or_loss_federal",
            type="money",
            label="Business income or (loss) (federal Schedule 1 (Form 1040), line 3)",
            description="Business income or (loss) from federal Schedule 1 (Form 1040), line 3.",
        )
        raw_line_2 = fact(
            context,
            "farm_income_or_loss_federal",
            type="money",
            label="Farm income or (loss) (federal Schedule 1 (Form 1040), line 6)",
            description="Farm income or (loss) from federal Schedule 1 (Form 1040), line 6.",
        )
        raw_line_4 = fact(
            context,
            "deductible_part_of_self_employment_tax_federal",
            type="money",
            label="Deductible part of self-employment tax (federal Schedule 1 (Form 1040), line 15)",
            description="Deductible part of self-employment tax from federal Schedule 1 (Form 1040), line 15.",
        )

    raw_line_3 = fact(
        context,
        "federal_schedule_k1_1065_box_14_code_a_self_employment_earnings",
        type="money",
        label="Self-employment earnings from partnerships (federal Schedule K-1 (Form 1065), box 14, code A)",
        description=(
            "Net profit (or loss) from self-employment earnings from partnerships "
            "reported on federal Schedule K-1 (Form 1065), box 14, code A."
        ),
    )

    if (
        raw_line_1 is None
        and raw_line_2 is None
        and raw_line_3 is None
        and raw_line_4 is None
    ):
        return no_value(evidence=[form_line_18, step_5_note])

    line_1 = zero if raw_line_1 is None else raw_line_1
    line_2 = zero if raw_line_2 is None else raw_line_2
    line_3 = zero if raw_line_3 is None else raw_line_3
    line_4 = zero if raw_line_4 is None else raw_line_4
    line_5 = line_1 + line_2 + line_3 - line_4

    return value(
        line_5,
        evidence=[
            form_line_18,
            step_5_note,
            ws3_line_1_src,
            ws3_line_2_src,
            ws3_line_3_src,
            ws3_line_4_src,
            ws3_line_5_src,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_19",
    type="text",
    mode="user_entry",
)
def business_name(context):
    name = fact(
        context,
        "business_name",
        type="text",
        label="Business name",
        description=(
            "Name of your business. If you have multiple businesses, use the "
            "information from the schedule with the largest net profit (loss)."
        ),
    )
    source_form = embedded("a Business name.")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your business information in the spaces provided. If you have multiple\nbusinesses, use the information from the schedule with the largest net proﬁt (loss).",
    )
    if name is None:
        return no_value(evidence=[source_form, source_inst])
    return value(name, evidence=[source_form, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_20",
    type="text",
    mode="user_entry",
)
def business_street_address(context):
    street = fact(
        context,
        "business_street_address",
        type="text",
        label="Business street address",
        description=(
            "Business street address (number, street, and apt. no./ste. no.). "
            "Enter a street address instead of a box number."
        ),
    )
    source_label = embedded("b Business address")
    source_street = embedded("Street address (number, street, and apt. no./ste. no.)")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your business address. Enter a street address instead of a box number.\nInclude the suite or room number, if any.",
    )
    if street is None:
        return no_value(evidence=[source_label, source_street, source_inst])
    return value(street, evidence=[source_label, source_street, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_21",
    type="text",
    mode="user_entry",
)
def business_city(context):
    city = fact(
        context,
        "business_city",
        type="text",
        label="Business city",
        description="City of your business address.",
    )
    source_label = embedded("b Business address")
    source_city = embedded("City")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your business address. Enter a street address instead of a box number.\nInclude the suite or room number, if any.",
    )
    if city is None:
        return no_value(evidence=[source_label, source_city, source_inst])
    return value(city, evidence=[source_label, source_city, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_22",
    type="text",
    mode="user_entry",
)
def business_state(context):
    state = fact(
        context,
        "business_state",
        type="text",
        label="Business state",
        description="Two-letter state abbreviation for your business address.",
    )
    source_label = embedded("b Business address")
    source_state = embedded("State")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your business address. Enter a street address instead of a box number.\nInclude the suite or room number, if any.",
    )
    if state is None:
        return no_value(evidence=[source_label, source_state, source_inst])
    return value(state, evidence=[source_label, source_state, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_23",
    type="text",
    mode="user_entry",
)
def business_zip_code(context):
    zip_code = fact(
        context,
        "business_zip_code",
        type="text",
        label="Business ZIP code",
        description="ZIP code for your business address.",
    )
    source_label = embedded("b Business address")
    source_zip = embedded("ZIP code")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your business address. Enter a street address instead of a box number.\nInclude the suite or room number, if any.",
    )
    if zip_code is None:
        return no_value(evidence=[source_label, source_zip, source_inst])
    return value(zip_code, evidence=[source_label, source_zip, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_24",
    type="text",
    mode="user_entry",
)
def business_license_number(context):
    license_number = fact(
        context,
        "business_license_number",
        type="text",
        label="Business license number",
        description=(
            "Reference number from a county, city, or state allowing you to engage "
            "in a specific business activity. Leave blank if you do not have one."
        ),
    )
    source_form = embedded("c Business license number")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your business license number. A business license number is a reference\nnumber from a county, city, or state that allows you to engage in a speciﬁc business\nactivity within the designated area. If you do not have a business license number,\nleave line c blank.",
    )
    if license_number is None:
        return no_value(evidence=[source_form, source_inst])
    return value(license_number, evidence=[source_form, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_25",
    type="text",
    mode="user_entry",
)
def business_sein(context):
    sein = fact(
        context,
        "business_sein",
        type="text",
        label="SEIN",
        description=(
            "State Employer Identification Number (SEIN) issued by the California "
            "Employment Development Department. Leave blank if you do not have one."
        ),
    )
    source_form = embedded("d SEIN.")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Enter your state employer identiﬁcation number (SEIN) issued by the California\nEmployment Development Department. If you do not have an SEIN, leave line d\nblank.",
    )
    if sein is None:
        return no_value(evidence=[source_form, source_inst])
    return value(sein, evidence=[source_form, source_inst])


@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_26",
    type="text",
    mode="user_entry",
)
def business_code(context):
    code = fact(
        context,
        "business_code",
        type="text",
        label="Business code",
        description=(
            "Six-digit business code from federal Schedule C (Form 1040) or "
            "Schedule F (Form 1040), box B."
        ),
    )
    source_form = embedded("e Business code")
    source_inst = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0022",
        "Use the six-digit code from federal Schedule C (Form 1040) or Schedule F (Form\n1040), box B.",
    )
    if code is None:
        return no_value(evidence=[source_form, source_inst])
    return value(code, evidence=[source_form, source_inst])

@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_27",
    type="money",
    mode="calculated",
    provides="california_earned_income",
)
def california_earned_income(context):
    line_16 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_18",
        type="money",
        blank="zero",
    )
    total = line_16 + line_17 + line_18
    return value(
        total,
        evidence=[
            embedded("19 California earned income. Add line 16, line 17, and line 18")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_2.field_28",
    type="money",
    mode="calculated",
    provides="california_earned_income_tax_credit",
)
def california_earned_income_tax_credit(context):
    zero = dollars(0)
    form_line_20 = embedded(
        "20 California EITC. Enter amount from California Earned Income Tax Credit Worksheet, Part III, line 6."
    )
    spec_sep = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0013",
        "If you meet these requirements, check the box at the top of form FTB 3514.",
    )
    step_1a = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "a. In taxable year 2025, is the amount on federal Form 1040, U.S. Individual\n\nIncome Tax Return, or Form 1040-SR, U.S. Income Tax Return for Seniors, line\n11b (federal AGI) less than $32,901?\nYes Continue.\nNo Stop here, you cannot take the credit.",
    )
    step_1d_note = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "Note: Special rule for separated spouses/RDPs. You can claim the EITC if you\nare married/in an RDP, not ﬁling a joint return for the taxable year, had a\nqualifying child who lived with you for more than half of 2025, and either of\nthe following apply:",
    )
    step_1d_stop = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "If your ﬁling status is married/RDP ﬁling separately or HOH and you do not\nmeet these requirements, stop here, you cannot take the credit.",
    )
    step_1e = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "e. Are you ﬁling federal Form 2555, Foreign Earned Income?\n\nYes Stop here, you cannot take the credit.\nNo Continue.",
    )
    step_1f = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "f. Were you or your spouse/RDP a nonresident alien for any part of 2025?\n\nYes If your ﬁling status is married/RDP ﬁling jointly, continue. Otherwise, stop\nhere; you cannot take the credit.\nNo Continue.",
    )
    step_1g = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "g. If you are ﬁling Form 540NR, did you and your spouse/RDP live in California\n\nfor at least 183 days (or at least 184 days if it is a leap year)?\nYes Continue.\nNo Stop here, you cannot take the credit.",
    )
    ws1_limit = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
        "13. Is the amount on line 12 more than $4,814?\nYes Stop here, you cannot take the credit.",
    )
    ws2_limit = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
        "6. Is the amount on line 5 more than $4,814?\nYes Stop here, you cannot take the credit.",
    )
    step_3_age = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "Is under age 19 at the end of 2025 and younger than you (or your spouse/RDP,\nif ﬁling jointly), or under age 24 at the end of 2025, a student, and younger\nthan you (or your spouse/RDP, if ﬁling jointly), or any age and permanently and\ntotally disabled.",
    )
    step_3_days = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "To\nqualify, the child must have the same principal place of residence in California as\nyou for more than half of 2025, deﬁned as 183 days or more (if a leap year, it is 184\ndays or more).",
    )
    step_3f = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "f. Could you be a qualifying child of another person for 2025? (Answer “No” if\n\nthe other person is not required to ﬁle, and is not ﬁling, a 2025 tax return or is\nﬁling a 2025 tax return only to claim a refund of withheld income tax or\nestimated tax paid. Get federal Pub. 596 for examples.)\nYes Stop here, you cannot take the credit.",
    )
    step_4b = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0019",
        "b. Were you (or your spouse/RDP if ﬁling a joint return) at least age 18 at the end\n\nof 2025? (Answer “Yes” if you, or your spouse/RDP if ﬁling a joint return, were\nborn on or before January 1, 2008.)",
    )
    step_4c = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0019",
        "c. Was your main home, and your spouse’s/RDP's if ﬁling a joint return, in\n\nCalifornia for more than half of 2025?\nYes Continue.\nNo Stop here, you cannot take the credit.",
    )
    step_4e = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0019",
        "e. Could you be a qualifying child of another person for 2025? (Answer “No” if\n\nthe other person is not required to ﬁle, and is not ﬁling, a 2025 tax return or is\nﬁling a 2025 tax return only to claim a refund of withheld income tax or\nestimated tax paid. Get federal Pub. 596 for examples.)\nYes Stop here, you cannot take the credit.",
    )
    step_4f = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0019",
        "f. Can you be claimed as a dependent on someone else’s 2025 tax return?\n\nYes Stop here, you cannot take the credit.\nNo Go to Step 5.",
    )
    step_6_gt_zero = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0023",
        "Complete the California Earned Income Tax Credit Worksheet below only if you\nhave earned income greater than zero on line 19.",
    )
    ws_line_1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0024",
        "1. Enter your California earned income from form FTB 3514, line 19. If the\namount is zero or less, stop here.",
    )
    ws_line_2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0024",
        "2. Look up the amount on line 1 in the EITC Table to ﬁnd the credit. Be sure you\nuse the correct column for the number of qualifying children you have. Enter\nthe credit here. If the amount on line 2 is zero, stop here. You cannot take the\ncredit.",
    )
    ws_line_3_4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0024",
        "3. Enter the amount from federal Form 1040 or 1040-SR, line 11b (federal AGI).\n4. Are the amounts on line 1 and line 3 the same?\nYes Skip line 5; and enter the amount from line 2 on line 6.\nNo Go to line 5.",
    )
    ws_line_5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0024",
        "5. If you have:\nNo qualifying children, is the amount on line 3 less than $4,661?\n1 qualifying child, is the amount on line 3 less than $6,998?\n2 or more qualifying children, is the amount on line 3 less than $9,823?\nYes Leave line 5 blank; enter the amount from line 2 on line 6.\nNo Look up the amount on line 3 in the EITC Table to ﬁnd the credit. Be\nsure you use the correct column for the number of qualifying children\n\nyou have. Enter the credit here.\nCompare the amounts on line 5 and line 2, enter the smaller amount on\nline 6.",
    )
    ws_line_6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0024",
        "6. This is your California earned income tax credit.\nEnter this amount on form FTB 3514, line 20.",
    )

    earned_income = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_27",
        type="money",
    )
    if earned_income is None or earned_income <= zero:
        return no_value(evidence=[form_line_20, step_6_gt_zero, ws_line_1])

    federal_agi = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_8",
        type="money",
    )
    if federal_agi is None or federal_agi >= dollars(32901):
        return no_value(evidence=[form_line_20, step_1a])

    investment_income = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_10",
        type="money",
        blank="zero",
    )
    if investment_income > dollars(4814):
        return no_value(evidence=[form_line_20, ws1_limit, ws2_limit])

    form540nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form540_2ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )

    if form540nr_agi is not None:
        return_form = "form_540nr"
    elif form540_agi is not None:
        return_form = "form_540"
    elif form540_2ez_income is not None:
        return_form = "form_540_2ez"
    else:
        return_form = choice(
            context,
            "california_return_form_type",
            label="California tax return form",
            description=(
                "California individual income tax return form being filed "
                "(Form 540, Form 540NR, or Form 540 2EZ)."
            ),
            options={
                "form_540": "Form 540",
                "form_540nr": "Form 540NR",
                "form_540_2ez": "Form 540 2EZ",
            },
        )

    if return_form == "form_540nr":
        parent_filing_status = choice(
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
    else:
        parent_filing_status = choice(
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

    is_mfj = parent_filing_status == "married_filing_jointly"

    if return_form == "form_540nr":
        taxpayer_dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Your DOB (mm/dd/yyyy)",
        )
        spouse_dob = None
        if is_mfj:
            spouse_dob = fact(
                context,
                "spouse_date_of_birth",
                type="date",
                label="Spouse's/RDP's DOB (mm/dd/yyyy)",
            )
    elif return_form == "form_540_2ez":
        taxpayer_dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Your DOB (mm/dd/yyyy)",
        )
        spouse_dob = None
        if is_mfj:
            spouse_dob = fact(
                context,
                "spouse_date_of_birth",
                type="date",
                label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
            )
    else:
        taxpayer_dob = fact(
            context,
            "taxpayer_date_of_birth",
            type="date",
            label="Your DOB (mm/dd/yyyy)",
        )
        spouse_dob = None
        if is_mfj:
            spouse_dob = fact(
                context,
                "spouse_date_of_birth",
                type="date",
                label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
            )

    c1_first = field(context, "ca.source_documents.2025_3514.page_1.field_11", type="text")
    c1_last = field(context, "ca.source_documents.2025_3514.page_1.field_12", type="text")
    c1_dob = field(context, "ca.source_documents.2025_3514.page_1.field_14", type="date")
    c1_9a_yes = field(context, "ca.source_documents.2025_3514.page_1.field_15", type="choice")
    c1_9b_yes = field(context, "ca.source_documents.2025_3514.page_1.field_17", type="choice")
    c1_9b_no = field(context, "ca.source_documents.2025_3514.page_1.field_18", type="choice")
    c1_days = field(context, "ca.source_documents.2025_3514.page_1.field_20", type="whole_number")

    c2_first = field(context, "ca.source_documents.2025_3514.page_1.field_21", type="text")
    c2_last = field(context, "ca.source_documents.2025_3514.page_1.field_22", type="text")
    c2_dob = field(context, "ca.source_documents.2025_3514.page_1.field_24", type="date")
    c2_9a_yes = field(context, "ca.source_documents.2025_3514.page_1.field_25", type="choice")
    c2_9b_yes = field(context, "ca.source_documents.2025_3514.page_1.field_27", type="choice")
    c2_9b_no = field(context, "ca.source_documents.2025_3514.page_1.field_28", type="choice")
    c2_days = field(context, "ca.source_documents.2025_3514.page_1.field_30", type="whole_number")

    c3_first = field(context, "ca.source_documents.2025_3514.page_1.field_31", type="text")
    c3_last = field(context, "ca.source_documents.2025_3514.page_1.field_32", type="text")
    c3_dob = field(context, "ca.source_documents.2025_3514.page_1.field_34", type="date")
    c3_9a_yes = field(context, "ca.source_documents.2025_3514.page_1.field_35", type="choice")
    c3_9b_yes = field(context, "ca.source_documents.2025_3514.page_1.field_37", type="choice")
    c3_9b_no = field(context, "ca.source_documents.2025_3514.page_1.field_38", type="choice")
    c3_days = field(context, "ca.source_documents.2025_3514.page_1.field_40", type="whole_number")

    child_dob_cutoff = date("2007-01-02")
    qualifying_children = 0
    for child_key in ("child_1", "child_2", "child_3"):
        if child_key == "child_1":
            c_first = c1_first
            c_last = c1_last
            c_dob = c1_dob
            c_9a_yes = c1_9a_yes
            c_9b_yes = c1_9b_yes
            c_9b_no = c1_9b_no
            c_days = c1_days
        elif child_key == "child_2":
            c_first = c2_first
            c_last = c2_last
            c_dob = c2_dob
            c_9a_yes = c2_9a_yes
            c_9b_yes = c2_9b_yes
            c_9b_no = c2_9b_no
            c_days = c2_days
        else:
            c_first = c3_first
            c_last = c3_last
            c_dob = c3_dob
            c_9a_yes = c3_9a_yes
            c_9b_yes = c3_9b_yes
            c_9b_no = c3_9b_no
            c_days = c3_days

        has_name = (c_first is not None and c_first != "") or (
            c_last is not None and c_last != ""
        )
        if has_name and c_days is not None and c_days >= 183:
            under_19_younger = False
            if c_dob is not None and c_dob >= child_dob_cutoff:
                if taxpayer_dob is None and spouse_dob is None:
                    under_19_younger = True
                else:
                    younger_than_taxpayer = (
                        taxpayer_dob is not None and c_dob > taxpayer_dob
                    )
                    younger_than_spouse = (
                        spouse_dob is not None and c_dob > spouse_dob
                    )
                    under_19_younger = younger_than_taxpayer or younger_than_spouse
            student_under_24_ok = False
            if c_9a_yes == "yes":
                if c_dob is None or c_dob >= date("2002-01-02"):
                    if taxpayer_dob is None and spouse_dob is None:
                        student_under_24_ok = True
                    else:
                        student_under_24_ok = (
                            (taxpayer_dob is not None and c_dob is not None and c_dob > taxpayer_dob)
                            or (spouse_dob is not None and c_dob is not None and c_dob > spouse_dob)
                            or c_dob is None
                        )
            if (
                under_19_younger
                or student_under_24_ok
                or (c_9b_yes == "yes" and c_9b_no != "no")
            ):
                qualifying_children = qualifying_children + 1

    if parent_filing_status == "married_filing_separately":
        separated_spouse = field(
            context,
            "ca.source_documents.2025_3514.page_1.field_3",
            type="boolean",
        )
        if qualifying_children < 1 or not separated_spouse:
            return no_value(
                evidence=[form_line_20, step_1d_note, step_1d_stop, spec_sep]
            )

    if return_form == "form_540nr":
        feie_2555 = semantic_value(
            context,
            "schedule_ca_540nr_foreign_earned_income_exclusion_additions",
            type="money",
            blank="zero",
        )
        housing_2555 = semantic_value(
            context,
            "ca_schedule_ca_540nr_housing_deduction_form_2555_subtractions",
            type="money",
            blank="zero",
        )
        if feie_2555 > zero or housing_2555 > zero:
            return no_value(evidence=[form_line_20, step_1e])
    elif return_form == "form_540":
        feie_2555 = semantic_value(
            context,
            "foreign_earned_income_exclusion_additions",
            type="money",
            blank="zero",
        )
        housing_2555 = semantic_value(
            context,
            "housing_deduction_form_2555_subtractions",
            type="money",
            blank="zero",
        )
        if feie_2555 > zero or housing_2555 > zero:
            return no_value(evidence=[form_line_20, step_1e])

    filing_form_2555 = fact(
        context,
        "filing_federal_form_2555",
        type="boolean",
        label="Filing federal Form 2555 (Foreign Earned Income)",
        description="Whether you are filing federal Form 2555, Foreign Earned Income, for 2025.",
    )
    if filing_form_2555:
        return no_value(evidence=[form_line_20, step_1e])

    if not is_mfj:
        nonresident_alien = fact(
            context,
            "nonresident_alien_any_part_of_year",
            type="boolean",
            label="Nonresident alien for any part of 2025",
            description="Whether you (or your spouse/RDP) were a nonresident alien for any part of 2025.",
        )
        if nonresident_alien:
            return no_value(evidence=[form_line_20, step_1f])

    if return_form == "form_540nr":
        taxpayer_days_ca = fact(
            context,
            "taxpayer_days_lived_in_california",
            type="whole_number",
            label="Number of days you lived in California in 2025",
            description="Number of days you lived in California during 2025 (for Form 540NR filers).",
        )
        if taxpayer_days_ca is None or taxpayer_days_ca < 183:
            return no_value(evidence=[form_line_20, step_1g])
        if is_mfj:
            spouse_days_ca = fact(
                context,
                "spouse_days_lived_in_california",
                type="whole_number",
                label="Number of days your spouse/RDP lived in California in 2025",
                description="Number of days your spouse/RDP lived in California during 2025 (for Form 540NR joint filers).",
            )
            if spouse_days_ca is None or spouse_days_ca < 183:
                return no_value(evidence=[form_line_20, step_1g])

    if not is_mfj:
        qualifying_child_of_another = fact(
            context,
            "taxpayer_is_qualifying_child_of_another_person",
            type="boolean",
            label="Could you be a qualifying child of another person for 2025?",
            description=(
                "Whether you could be a qualifying child of another person for 2025 "
                "(answer No if the other person is not required to file and is not "
                "filing a 2025 tax return, or is filing only to claim a refund of "
                "withheld income tax or estimated tax paid)."
            ),
        )
        if qualifying_child_of_another:
            qc_other_src = step_3f
            if qualifying_children == 0:
                qc_other_src = step_4e
            return no_value(evidence=[form_line_20, qc_other_src])

    if qualifying_children == 0:
        cutoff_dob = date("2008-01-01")
        taxpayer_age_ok = taxpayer_dob is not None and taxpayer_dob <= cutoff_dob
        spouse_age_ok = is_mfj and spouse_dob is not None and spouse_dob <= cutoff_dob
        if not (taxpayer_age_ok or spouse_age_ok):
            return no_value(evidence=[form_line_20, step_4b])

        if return_form != "form_540nr":
            main_home_in_ca = fact(
                context,
                "main_home_in_california_more_than_half_year",
                type="boolean",
                label="Main home in California for more than half of 2025",
                description=(
                    "Whether your main home (and your spouse's/RDP's main home, if filing "
                    "a joint return) was in California for more than half of 2025."
                ),
            )
            if not main_home_in_ca:
                return no_value(evidence=[form_line_20, step_4c])
        else:
            main_home_in_ca = fact(
                context,
                "main_home_in_california_more_than_half_year",
                type="boolean",
                label="Main home in California for more than half of 2025",
            )
            if main_home_in_ca is False:
                return no_value(evidence=[form_line_20, step_4c])

        if not is_mfj:
            if return_form == "form_540nr":
                claimed_as_dependent = fact(
                    context,
                    "taxpayer_can_be_claimed_as_dependent",
                    type="boolean",
                    label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
                )
            else:
                claimed_as_dependent = fact(
                    context,
                    "taxpayer_can_be_claimed_as_dependent",
                    type="boolean",
                    label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
                )
            if claimed_as_dependent:
                return no_value(evidence=[form_line_20, step_4f])

    ws_line_2_val = lookup(
        context,
        "ca.form3514.eitc_table",
        keys=[earned_income, qualifying_children],
        type="money",
        column="credit",
    )
    if ws_line_2_val is None or ws_line_2_val <= zero:
        return no_value(
            evidence=[form_line_20, step_3_age, step_3_days, ws_line_1, ws_line_2]
        )

    if earned_income == federal_agi:
        ws_line_6_val = ws_line_2_val
    else:
        if qualifying_children == 0:
            threshold = dollars(4661)
        elif qualifying_children == 1:
            threshold = dollars(6998)
        else:
            threshold = dollars(9823)

        if federal_agi < threshold:
            ws_line_6_val = ws_line_2_val
        else:
            ws_line_5_val = lookup(
                context,
                "ca.form3514.eitc_table",
                keys=[federal_agi, qualifying_children],
                type="money",
                column="credit",
            )
            if ws_line_5_val is None or ws_line_5_val <= zero:
                return no_value(
                    evidence=[
                        form_line_20,
                        step_1a,
                        ws1_limit,
                        ws2_limit,
                        step_3_age,
                        step_3_days,
                        ws_line_1,
                        ws_line_2,
                        ws_line_3_4,
                        ws_line_5,
                        ws_line_6,
                    ]
                )
            ws_line_6_val = min(ws_line_2_val, ws_line_5_val)

    if ws_line_6_val is None or ws_line_6_val <= zero:
        return no_value(
            evidence=[
                form_line_20,
                step_1a,
                ws1_limit,
                ws2_limit,
                step_3_age,
                step_3_days,
                ws_line_1,
                ws_line_2,
                ws_line_3_4,
                ws_line_5,
                ws_line_6,
            ]
        )

    return value(
        ws_line_6_val,
        evidence=[
            form_line_20,
            step_1a,
            ws1_limit,
            ws2_limit,
            step_3_age,
            step_3_days,
            step_6_gt_zero,
            ws_line_1,
            ws_line_2,
            ws_line_3_4,
            ws_line_5,
            ws_line_6,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_1",
    type="text",
    mode="calculated",
    provides="part_year_eitc_ca_exemption_credit_percentage_integer",
)
def part_year_eitc_ca_exemption_credit_percentage_integer(context):
    form_quote = embedded(
        "21 CA exemption credit percentage from Form 540NR, line 38. See instructions"
    )
    credit_allowed = field(context, "ca.source_documents.2025_3514.page_2.field_28", type="money")
    if credit_allowed is None or credit_allowed <= dollars(0):
        return no_value(evidence=[form_quote])
    digit_quote = embedded(
        "Part 6 . Part-Year Resident California Earned Income Tax Credit   Line 21 . California exemption credit percentage from Form 540 N R, line 38 . See instructions. If more than 1, enter 1.0000 . Enter one digit before decimal point."
    )
    step7_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0025",
        "If you \ufb01le Form 540NR, enter your California exemption credit percentage from\nForm 540NR, line 38 on form FTB 3514, line 21. However, if your total taxable\nincome was less than zero and you entered $0 on Form 540NR, line 19, complete\nWorksheet 4 below to compute the correct California exemption credit percentage\nto enter on form FTB 3514, line 21.",
    )
    ws4_intro = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "Complete this worksheet only if you are a part-year resident with negative total\ntaxable income and you entered zero on Form 540NR, line 19.",
    )
    ws4_l1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "1. Enter the amount from Form 540NR, line 17. If a negative amount, enter as\nnegative.",
    )
    ws4_l2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "2. Enter the amount from Form 540NR, line 18.",
    )
    ws4_l3 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "3. Total Taxable Income. Subtract line 2 from line 1. Enter the negative result\nhere.",
    )
    ws4_l4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "4. Enter the amount from Schedule CA (540NR), Part IV, line 1. If a negative\namount, enter as negative.",
    )
    ws4_l5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "5. Enter the amount from Schedule CA (540NR), Part IV, line 4.",
    )
    ws4_l6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "6. California Taxable Income. Subtract line 5 from line 4. If a negative amount,\nenter as negative.",
    )
    ws4_l7 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "7. Subtract line 6 from line 3. If a negative amount, enter as negative.",
    )
    ws4_l8 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "8. Enter the amount from line 3 as a positive amount.",
    )
    ws4_l9 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "9. Divide line 7 by line 8. Enter amount as a decimal.",
    )
    ws4_l10 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "10. California Exemption Credit Percentage. Subtract line 9 from 1.000. If more\nthan 1, enter 1.000. If less than zero, enter 0. Enter the result as a decimal here\nand on form FTB 3514, line 21, line 29, or line 40.",
    )

    pct_int = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.integer",
        type="text",
    )
    if pct_int is not None and pct_int != "":
        return value(pct_int, evidence=[form_quote, digit_quote, step7_src])

    ws4_line_1 = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    ws4_line_2 = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
    )
    form540nr_line_19 = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if ws4_line_1 is None or ws4_line_2 is None:
        return no_value(evidence=[form_quote, step7_src, ws4_intro])

    ws4_line_3 = ws4_line_1 - ws4_line_2
    if ws4_line_3 > dollars(0):
        return no_value(
            evidence=[form_quote, step7_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )
    if form540nr_line_19 is not None and form540nr_line_19 != dollars(0):
        return no_value(
            evidence=[form_quote, step7_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )

    ws4_line_4 = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    ws4_line_5 = semantic_value(
        context,
        "ca_itemized_or_standard_deductions",
        type="money",
        blank="zero",
    )
    if ws4_line_4 is None:
        return no_value(
            evidence=[form_quote, step7_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3, ws4_l4]
        )

    if ws4_line_3 == dollars(0):
        ws4_line_10 = min(1, max(0, ws4_line_4 / ws4_line_1)) if ws4_line_1 > dollars(0) else 1
    else:
        ws4_line_6 = ws4_line_4 - ws4_line_5
        ws4_line_7 = ws4_line_3 - ws4_line_6
        ws4_line_8 = -ws4_line_3
        ws4_line_9 = ws4_line_7 / ws4_line_8
        ws4_line_10 = min(1, max(0, 1 - ws4_line_9))

    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded_scaled = round_dollars(dollars(1) * (ws4_line_10 * ten_thousand))
    scaled_int = whole_number(rounded_scaled / dollars(1))
    integer_part = digit(scaled_int, 1, 5)

    return value(
        integer_part,
        evidence=[
            form_quote,
            digit_quote,
            step7_src,
            ws4_intro,
            ws4_l1,
            ws4_l2,
            ws4_l3,
            ws4_l4,
            ws4_l5,
            ws4_l6,
            ws4_l7,
            ws4_l8,
            ws4_l9,
            ws4_l10,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_2",
    type="text",
    mode="calculated",
    provides="part_year_eitc_ca_exemption_credit_percentage_decimal",
)
def part_year_eitc_ca_exemption_credit_percentage_decimal(context):
    form_quote = embedded(
        "21 CA exemption credit percentage from Form 540NR, line 38. See instructions"
    )
    credit_allowed = field(context, "ca.source_documents.2025_3514.page_2.field_28", type="money")
    if credit_allowed is None or credit_allowed <= dollars(0):
        return no_value(evidence=[form_quote])
    digit_quote = embedded("Line 21 . Enter 4 digits after decimal point.")
    step7_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0025",
        "If you \ufb01le Form 540NR, enter your California exemption credit percentage from\nForm 540NR, line 38 on form FTB 3514, line 21. However, if your total taxable\nincome was less than zero and you entered $0 on Form 540NR, line 19, complete\nWorksheet 4 below to compute the correct California exemption credit percentage\nto enter on form FTB 3514, line 21.",
    )
    ws4_intro = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "Complete this worksheet only if you are a part-year resident with negative total\ntaxable income and you entered zero on Form 540NR, line 19.",
    )
    ws4_l1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "1. Enter the amount from Form 540NR, line 17. If a negative amount, enter as\nnegative.",
    )
    ws4_l2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "2. Enter the amount from Form 540NR, line 18.",
    )
    ws4_l3 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "3. Total Taxable Income. Subtract line 2 from line 1. Enter the negative result\nhere.",
    )
    ws4_l4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "4. Enter the amount from Schedule CA (540NR), Part IV, line 1. If a negative\namount, enter as negative.",
    )
    ws4_l5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "5. Enter the amount from Schedule CA (540NR), Part IV, line 4.",
    )
    ws4_l6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "6. California Taxable Income. Subtract line 5 from line 4. If a negative amount,\nenter as negative.",
    )
    ws4_l7 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "7. Subtract line 6 from line 3. If a negative amount, enter as negative.",
    )
    ws4_l8 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "8. Enter the amount from line 3 as a positive amount.",
    )
    ws4_l9 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "9. Divide line 7 by line 8. Enter amount as a decimal.",
    )
    ws4_l10 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "10. California Exemption Credit Percentage. Subtract line 9 from 1.000. If more\nthan 1, enter 1.000. If less than zero, enter 0. Enter the result as a decimal here\nand on form FTB 3514, line 21, line 29, or line 40.",
    )

    pct_dec = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.decimal",
        type="text",
    )
    if pct_dec is not None and pct_dec != "":
        return value(pct_dec, evidence=[form_quote, digit_quote, step7_src])

    ws4_line_1 = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    ws4_line_2 = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
    )
    form540nr_line_19 = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if ws4_line_1 is None or ws4_line_2 is None:
        return no_value(evidence=[form_quote, step7_src, ws4_intro])

    ws4_line_3 = ws4_line_1 - ws4_line_2
    if ws4_line_3 > dollars(0):
        return no_value(
            evidence=[form_quote, step7_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )
    if form540nr_line_19 is not None and form540nr_line_19 != dollars(0):
        return no_value(
            evidence=[form_quote, step7_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )

    ws4_line_4 = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    ws4_line_5 = semantic_value(
        context,
        "ca_itemized_or_standard_deductions",
        type="money",
        blank="zero",
    )
    if ws4_line_4 is None:
        return no_value(
            evidence=[form_quote, step7_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3, ws4_l4]
        )

    if ws4_line_3 == dollars(0):
        ws4_line_10 = min(1, max(0, ws4_line_4 / ws4_line_1)) if ws4_line_1 > dollars(0) else 1
    else:
        ws4_line_6 = ws4_line_4 - ws4_line_5
        ws4_line_7 = ws4_line_3 - ws4_line_6
        ws4_line_8 = -ws4_line_3
        ws4_line_9 = ws4_line_7 / ws4_line_8
        ws4_line_10 = min(1, max(0, 1 - ws4_line_9))

    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded_scaled = round_dollars(dollars(1) * (ws4_line_10 * ten_thousand))
    scaled_int = whole_number(rounded_scaled / dollars(1))
    decimal_part = (
        digit(scaled_int, 2, 5)
        + digit(scaled_int, 3, 5)
        + digit(scaled_int, 4, 5)
        + digit(scaled_int, 5, 5)
    )

    return value(
        decimal_part,
        evidence=[
            form_quote,
            digit_quote,
            step7_src,
            ws4_intro,
            ws4_l1,
            ws4_l2,
            ws4_l3,
            ws4_l4,
            ws4_l5,
            ws4_l6,
            ws4_l7,
            ws4_l8,
            ws4_l9,
            ws4_l10,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_3",
    type="money",
    mode="calculated",
    provides="part_year_resident_california_earned_income_tax_credit",
)
def part_year_resident_california_earned_income_tax_credit(context):
    form_quote = embedded("22 Part-year resident EITC. Multiply line 20 by line 21.")
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0027",
        "Multiply line 20 by line 21 and enter the result on form FTB 3514, line 22.",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_28",
        type="money",
    )
    line_21_int = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_1",
        type="text",
    )
    line_21_dec = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_2",
        type="text",
    )
    if line_20 is None:
        return no_value(evidence=[form_quote, inst_quote])
    if (line_21_int is None or line_21_int == "") and (
        line_21_dec is None or line_21_dec == ""
    ):
        return no_value(evidence=[form_quote, inst_quote])

    int_part = 0
    if line_21_int is not None and line_21_int != "":
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if line_21_int == d:
                int_part = idx
            idx = idx + 1

    d1_str = "0"
    d1_val = 0
    d2_str = "0"
    d2_val = 0
    d3_str = "0"
    d3_val = 0
    d4_val = 0
    if line_21_dec is not None and line_21_dec != "":
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if line_21_dec >= d:
                d1_str = d
                d1_val = idx
            idx = idx + 1
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if line_21_dec >= d1_str + d:
                d2_str = d
                d2_val = idx
            idx = idx + 1
        prefix2 = d1_str + d2_str
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if line_21_dec >= prefix2 + d:
                d3_str = d
                d3_val = idx
            idx = idx + 1
        prefix3 = prefix2 + d3_str
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if line_21_dec >= prefix3 + d:
                d4_val = idx
            idx = idx + 1
    dec_part = d1_val * 1000 + d2_val * 100 + d3_val * 10 + d4_val
    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    pct = int_part + (dec_part / ten_thousand)
    result = round_dollars(line_20 * pct)
    return value(result, evidence=[form_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_4",
    type="money",
    mode="copied",
)
def young_child_tax_credit_california_earned_income(context):
    form_quote = embedded(
        "23. California earned income. Enter the amount from form FTB 3514, line 19. If the amount entered here"
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "California earned income for purposes of the YCTC is the same as for the California\nEITC. Enter the amount from form FTB 3514, line 19.",
    )
    young_cutoff = date("2020-01-02")
    c1_first = field(context, "ca.source_documents.2025_3514.page_1.field_11", type="text")
    c1_last = field(context, "ca.source_documents.2025_3514.page_1.field_12", type="text")
    c1_dob = field(context, "ca.source_documents.2025_3514.page_1.field_14", type="date")
    c1_days = field(context, "ca.source_documents.2025_3514.page_1.field_20", type="whole_number")
    c1_young = (
        ((c1_first is not None and c1_first != "") or (c1_last is not None and c1_last != ""))
        and c1_dob is not None
        and c1_dob >= young_cutoff
        and c1_days is not None
        and c1_days >= 183
    )
    c2_first = field(context, "ca.source_documents.2025_3514.page_1.field_21", type="text")
    c2_last = field(context, "ca.source_documents.2025_3514.page_1.field_22", type="text")
    c2_dob = field(context, "ca.source_documents.2025_3514.page_1.field_24", type="date")
    c2_days = field(context, "ca.source_documents.2025_3514.page_1.field_30", type="whole_number")
    c2_young = (
        ((c2_first is not None and c2_first != "") or (c2_last is not None and c2_last != ""))
        and c2_dob is not None
        and c2_dob >= young_cutoff
        and c2_days is not None
        and c2_days >= 183
    )
    c3_first = field(context, "ca.source_documents.2025_3514.page_1.field_31", type="text")
    c3_last = field(context, "ca.source_documents.2025_3514.page_1.field_32", type="text")
    c3_dob = field(context, "ca.source_documents.2025_3514.page_1.field_34", type="date")
    c3_days = field(context, "ca.source_documents.2025_3514.page_1.field_40", type="whole_number")
    c3_young = (
        ((c3_first is not None and c3_first != "") or (c3_last is not None and c3_last != ""))
        and c3_dob is not None
        and c3_dob >= young_cutoff
        and c3_days is not None
        and c3_days >= 183
    )
    if not (c1_young or c2_young or c3_young):
        return no_value(evidence=[form_quote, inst_quote])
    line_19 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_27",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[form_quote, inst_quote])
    line_20 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_28",
        type="money",
    )
    if (line_20 is None or line_20 <= dollars(0)) and line_19 > dollars(0):
        return no_value(evidence=[form_quote, inst_quote])
    return value(line_19, evidence=[form_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_5",
    type="money",
    mode="calculated",
    provides="young_child_tax_credit_total_wages_salaries_tips",
)
def young_child_tax_credit_total_wages_salaries_tips(context):
    skip_quote = embedded(
        "is greater than $0, do not complete line 23a or line 23b and continue on to line 24"
    )
    form_quote = embedded(
        "a Total wages, salaries, tips, and other employee compensation. See instructions"
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "Enter the total amount of wages, salaries, tips, and other employee compensation\nby adding up the following amounts, if applicable:\n\nForm FTB 3514, line 13\nForm FTB 3514, line 17\nNontaxable combat pay that is not elected to be treated as earned income for\npurposes of EITC and which was not reported on form FTB 3514, line 17\nWages not subject to California withholding (e.g. out of state wages)",
    )
    zero = dollars(0)
    line_23 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_4",
        type="money",
    )
    if line_23 is None or line_23 > zero:
        return no_value(evidence=[skip_quote, form_quote])

    line_13 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_17 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_17",
        type="money",
        blank="zero",
    )
    non_elected_combat_pay_raw = fact(
        context,
        "nontaxable_combat_pay_not_elected_for_eitc",
        type="money",
        label="Nontaxable combat pay not elected for EITC",
        description=(
            "Nontaxable combat pay that is not elected to be treated as earned income "
            "for purposes of EITC and was not reported on form FTB 3514, line 17."
        ),
    )
    non_ca_wages_raw = fact(
        context,
        "wages_not_subject_to_california_withholding",
        type="money",
        label="Wages not subject to California withholding",
        description=(
            "Wages, salaries, tips, and other employee compensation not subject to "
            "California withholding (for example, out-of-state wages), not already "
            "included on form FTB 3514, line 13."
        ),
    )
    non_elected_combat_pay = (
        zero if non_elected_combat_pay_raw is None else non_elected_combat_pay_raw
    )
    non_ca_wages = zero if non_ca_wages_raw is None else non_ca_wages_raw
    total = line_13 + line_17 + non_elected_combat_pay + non_ca_wages
    return value(total, evidence=[skip_quote, form_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_6",
    type="boolean",
    mode="calculated",
    provides="young_child_tax_credit_net_loss_or_agi_exceeds_threshold",
)
def young_child_tax_credit_net_loss_or_agi_exceeds_threshold(context):
    skip_quote = embedded(
        "is greater than $0, do not complete line 23a or line 23b and continue on to line 24"
    )
    form_quote = embedded(
        "b If your total net loss exceeds $35,640 or your federal AGI exceeds $32,900,"
    )
    loss_heading_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "Line 23b – Total net loss exceeds $35,640 (Form\n\n540/Form 540NR Filers Only) or federal AGI\n\nexceeds $32,900",
    )
    loss_inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "If your total net loss\namount exceeds $35,640, check the box on line 23b and stop here, you do not\nqualify for the credit.",
    )
    agi_inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "If your federal AGI exceeds $32,900, check the box on line 23b and stop here, you\ndo not qualify for the credit.",
    )

    zero = dollars(0)
    line_23 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_4",
        type="money",
    )
    if line_23 is None or line_23 > zero:
        return no_value(evidence=[skip_quote, form_quote])

    federal_agi = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_8",
        type="money",
    )
    if federal_agi is not None and federal_agi > dollars(32900):
        return value(
            boolean(True),
            evidence=[form_quote, loss_heading_quote, agi_inst_quote],
        )

    nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form5402ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )
    if nr_agi is None and form540_agi is None and form5402ez_income is not None:
        return value(
            boolean(False),
            evidence=[form_quote, loss_heading_quote, agi_inst_quote],
        )

    net_loss_exceeds = fact(
        context,
        "yctc_total_net_loss_exceeds_35640",
        type="boolean",
        label="Does your total net loss exceed $35,640?",
        description=(
            "For Form 540 or Form 540NR filers, whether total net loss generated during "
            "2025 (using Form 540 or Form 540NR, line 17 and Schedule CA casualty, theft, "
            "or disaster losses without utilization limitations, excluding prior-year "
            "carryover losses) exceeds $35,640."
        ),
    )
    if net_loss_exceeds:
        return value(
            boolean(True),
            evidence=[form_quote, loss_heading_quote, loss_inst_quote],
        )
    return value(
        boolean(False),
        evidence=[form_quote, loss_heading_quote, loss_inst_quote, agi_inst_quote],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_7",
    type="money",
    mode="calculated",
    provides="available_young_child_tax_credit",
)
def available_young_child_tax_credit(context):
    form_quote = embedded("24 Available Young Child Tax Credit")
    printed_amount_quote = embedded("1,189")
    yctc_qual_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "You have been allowed the California EITC on this form if your California\nearned income is greater than zero or you would otherwise have been allowed\nthe California EITC but you have earned income of zero dollars or less (see\nadditional requirements after these bullet points).\nYou have at least one qualifying child for the California EITC.\nYour qualifying child is younger than six years old as of the last day of the\ntaxable year.",
    )
    yctc_addl_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "Additional requirements must be met if you would otherwise have been\nallowed the California EITC but you have earned income of zero dollars or less:\n\na. You do not have total net losses in excess of $35,640 in the taxable year\n\n(this amount will be indexed annually).\nb. You do not have total wages, salaries, tips, and other employee\n\ncompensation in excess of $35,640 in the taxable year (this amount will\nbe indexed annually).",
    )
    line_23b_agi_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "If your federal AGI exceeds $32,900, check the box on line 23b and stop here, you\ndo not qualify for the credit.",
    )
    ws1_line_13 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0016",
        "13. Is the amount on line 12 more than $4,814?\nYes Stop here, you cannot take the credit.",
    )
    ws2_line_6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0017",
        "6. Is the amount on line 5 more than $4,814?\nYes Stop here, you cannot take the credit.",
    )
    step_1d = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "If your ﬁling status is married/RDP ﬁling separately or HOH and you do not\nmeet these requirements, stop here, you cannot take the credit.",
    )
    step_1e = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "e. Are you ﬁling federal Form 2555, Foreign Earned Income?\n\nYes Stop here, you cannot take the credit.",
    )
    step_1f = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "f. Were you or your spouse/RDP a nonresident alien for any part of 2025?\n\nYes If your ﬁling status is married/RDP ﬁling jointly, continue. Otherwise, stop\nhere; you cannot take the credit.",
    )
    step_1g = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0014",
        "g. If you are ﬁling Form 540NR, did you and your spouse/RDP live in California\n\nfor at least 183 days (or at least 184 days if it is a leap year)?\nYes Continue.\nNo Stop here, you cannot take the credit.",
    )
    step_3_line_11 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "To\nqualify, the child must have the same principal place of residence in California as\nyou for more than half of 2025, deﬁned as 183 days or more",
    )
    step_3f = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0018",
        "f. Could you be a qualifying child of another person for 2025? (Answer “No” if\n\nthe other person is not required to ﬁle, and is not ﬁling, a 2025 tax return or is\nﬁling a 2025 tax return only to claim a refund of withheld income tax or\nestimated tax paid. Get federal Pub. 596 for examples.)\nYes Stop here, you cannot take the credit.",
    )

    zero = dollars(0)
    young_child_dob_cutoff = date("2020-01-02")

    c1_first = field(context, "ca.source_documents.2025_3514.page_1.field_11", type="text")
    c1_last = field(context, "ca.source_documents.2025_3514.page_1.field_12", type="text")
    c1_dob = field(context, "ca.source_documents.2025_3514.page_1.field_14", type="date")
    c1_days = field(context, "ca.source_documents.2025_3514.page_1.field_20", type="whole_number")
    c1_has_name = (c1_first is not None and c1_first != "") or (
        c1_last is not None and c1_last != ""
    )
    c1_young = (
        c1_has_name
        and c1_dob is not None
        and c1_dob >= young_child_dob_cutoff
        and c1_days is not None
        and c1_days >= 183
    )

    c2_first = field(context, "ca.source_documents.2025_3514.page_1.field_21", type="text")
    c2_last = field(context, "ca.source_documents.2025_3514.page_1.field_22", type="text")
    c2_dob = field(context, "ca.source_documents.2025_3514.page_1.field_24", type="date")
    c2_days = field(context, "ca.source_documents.2025_3514.page_1.field_30", type="whole_number")
    c2_has_name = (c2_first is not None and c2_first != "") or (
        c2_last is not None and c2_last != ""
    )
    c2_young = (
        c2_has_name
        and c2_dob is not None
        and c2_dob >= young_child_dob_cutoff
        and c2_days is not None
        and c2_days >= 183
    )

    c3_first = field(context, "ca.source_documents.2025_3514.page_1.field_31", type="text")
    c3_last = field(context, "ca.source_documents.2025_3514.page_1.field_32", type="text")
    c3_dob = field(context, "ca.source_documents.2025_3514.page_1.field_34", type="date")
    c3_days = field(context, "ca.source_documents.2025_3514.page_1.field_40", type="whole_number")
    c3_has_name = (c3_first is not None and c3_first != "") or (
        c3_last is not None and c3_last != ""
    )
    c3_young = (
        c3_has_name
        and c3_dob is not None
        and c3_dob >= young_child_dob_cutoff
        and c3_days is not None
        and c3_days >= 183
    )

    if not (c1_young or c2_young or c3_young):
        return no_value(evidence=[form_quote, yctc_qual_quote, step_3_line_11])

    line_19 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_27",
        type="money",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_28",
        type="money",
    )

    if line_20 is not None and line_20 > zero:
        return value(
            dollars(1189),
            evidence=[
                form_quote,
                printed_amount_quote,
                yctc_qual_quote,
                step_3_line_11,
            ],
        )

    if line_19 is None or line_19 > zero:
        return no_value(evidence=[form_quote, yctc_qual_quote])

    wages_23a = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_5",
        type="money",
        blank="zero",
    )
    if wages_23a > dollars(35640):
        return no_value(evidence=[form_quote, yctc_qual_quote, yctc_addl_quote])

    box_23b = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_6",
        type="boolean",
    )
    if box_23b:
        return no_value(
            evidence=[form_quote, yctc_qual_quote, yctc_addl_quote, line_23b_agi_quote]
        )

    investment_income = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_10",
        type="money",
        blank="zero",
    )
    if investment_income > dollars(4814):
        return no_value(
            evidence=[form_quote, yctc_qual_quote, ws1_line_13, ws2_line_6]
        )

    federal_agi = field(
        context,
        "ca.source_documents.2025_3514.page_1.field_8",
        type="money",
    )
    if federal_agi is None or federal_agi > dollars(32900):
        return no_value(evidence=[form_quote, yctc_qual_quote, line_23b_agi_quote])

    nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form5402ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )
    if nr_agi is not None:
        return_form = "form_540nr"
    elif form540_agi is not None:
        return_form = "form_540"
    elif form5402ez_income is not None:
        return_form = "form_540_2ez"
    else:
        return_form = choice(
            context,
            "california_return_form_type",
            label="California tax return form",
            description="Which California income tax return are you filing?",
            options={
                "form_540": "Form 540",
                "form_540nr": "Form 540NR",
                "form_540_2ez": "Form 540 2EZ",
            },
        )

    if return_form == "form_540nr":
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
    else:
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
        separated_box = field(
            context,
            "ca.source_documents.2025_3514.page_1.field_3",
            type="boolean",
        )
        if not separated_box:
            return no_value(evidence=[form_quote, yctc_qual_quote, step_1d])

    filing_form_2555 = fact(
        context,
        "filing_federal_form_2555",
        type="boolean",
        label="Filing federal Form 2555 (Foreign Earned Income)",
        description="Are you filing federal Form 2555, Foreign Earned Income, for 2025?",
    )
    has_2555_amount = False
    if return_form == "form_540nr":
        feie_540nr = semantic_value(
            context,
            "schedule_ca_540nr_foreign_earned_income_exclusion_additions",
            type="money",
        )
        housing_540nr = semantic_value(
            context,
            "ca_schedule_ca_540nr_housing_deduction_form_2555_subtractions",
            type="money",
        )
        if (feie_540nr is not None and feie_540nr > zero) or (
            housing_540nr is not None and housing_540nr > zero
        ):
            has_2555_amount = True
    elif return_form == "form_540":
        feie_540 = semantic_value(
            context,
            "foreign_earned_income_exclusion_additions",
            type="money",
        )
        housing_540 = semantic_value(
            context,
            "housing_deduction_form_2555_subtractions",
            type="money",
        )
        if (feie_540 is not None and feie_540 > zero) or (
            housing_540 is not None and housing_540 > zero
        ):
            has_2555_amount = True
    if filing_form_2555 or has_2555_amount:
        return no_value(evidence=[form_quote, yctc_qual_quote, step_1e])

    if status != "married_filing_jointly":
        nonresident_alien = fact(
            context,
            "nonresident_alien_any_part_of_year",
            type="boolean",
            label="Nonresident alien for any part of 2025",
            description="Were you or your spouse/RDP a nonresident alien for any part of 2025?",
        )
        if nonresident_alien:
            return no_value(evidence=[form_quote, yctc_qual_quote, step_1f])

    if return_form == "form_540nr":
        taxpayer_days_in_ca = fact(
            context,
            "taxpayer_days_lived_in_california",
            type="whole_number",
            label="Number of days you lived in California in 2025",
            description="Number of days you lived in California during 2025 (Step 1g).",
        )
        if taxpayer_days_in_ca is None or taxpayer_days_in_ca < 183:
            return no_value(evidence=[form_quote, yctc_qual_quote, step_1g])
        if status == "married_filing_jointly":
            spouse_days_in_ca = fact(
                context,
                "spouse_days_lived_in_california",
                type="whole_number",
                label="Number of days your spouse/RDP lived in California in 2025",
                description="Number of days your spouse/RDP lived in California during 2025 (Step 1g).",
            )
            if spouse_days_in_ca is None or spouse_days_in_ca < 183:
                return no_value(evidence=[form_quote, yctc_qual_quote, step_1g])

    if status != "married_filing_jointly":
        qc_of_another = fact(
            context,
            "taxpayer_is_qualifying_child_of_another_person",
            type="boolean",
            label="Could you be a qualifying child of another person for 2025?",
            description=(
                "Answer Yes if you could be a qualifying child of another person for 2025 "
                "(answer No if the other person is not required to file and is not filing a "
                "2025 return, or is filing only to claim a refund of withheld or estimated tax)."
            ),
        )
        if qc_of_another:
            return no_value(evidence=[form_quote, yctc_qual_quote, step_3f])

    return value(
        dollars(1189),
        evidence=[
            form_quote,
            printed_amount_quote,
            yctc_qual_quote,
            yctc_addl_quote,
            line_23b_agi_quote,
            ws1_line_13,
            ws2_line_6,
            step_1d,
            step_1e,
            step_1f,
            step_1g,
            step_3_line_11,
            step_3f,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_8",
    type="money",
    mode="calculated",
    provides="young_child_tax_credit_excess_earned_income",
)
def young_child_tax_credit_excess_earned_income(context):
    form_quote = embedded(
        "25 Excess earned income over threshold. Subtract $27,425 from line 23"
    )
    skip_quote = embedded(
        "• If the amount on line 23 is $27,425 or less, skip line 25 through line 27 and enter $1,189 on line 28."
    )
    complete_quote = embedded(
        "• If the amount on line 23 is greater than $27,425, complete line 25 through line 28."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "Subtract the $27,425 threshold amount from your California earned income\nentered on line 23 and enter the excess amount on line 25.",
    )
    line_24 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_7",
        type="money",
    )
    if line_24 is None:
        return no_value(evidence=[form_quote, skip_quote, inst_quote])

    line_23 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_4",
        type="money",
    )
    threshold = dollars(27425)
    if line_23 is None or line_23 <= threshold:
        return no_value(evidence=[form_quote, skip_quote, inst_quote])

    excess = line_23 - threshold
    return value(
        excess,
        evidence=[form_quote, complete_quote, inst_quote],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_9",
    type="text",
    mode="calculated",
    provides="young_child_tax_credit_excess_income_divided_by_100",
)
def young_child_tax_credit_excess_income_divided_by_100(context):
    form_quote = embedded(
        "26 Divide line 25 by 100. Enter the result as a decimal out to two decimal places, do not round"
    )
    digit_quote = embedded(
        "Line 26 . Divide line 25 by 100 . Enter the result as a decimal out to two decimal places, do not round. Enter digits before decimal point."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "For every $100 over the threshold amount, your credit is reduced by $21.71.",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_8",
        type="money",
    )
    if line_25 is None or line_25 <= dollars(0):
        return no_value(evidence=[form_quote, digit_quote, inst_quote])

    whole_dollars = whole_number(line_25 / dollars(1))
    int_part = whole_dollars // 100
    result = text("")
    for d in (
        digit(int_part, 1, 8),
        digit(int_part, 2, 8),
        digit(int_part, 3, 8),
        digit(int_part, 4, 8),
        digit(int_part, 5, 8),
        digit(int_part, 6, 8),
        digit(int_part, 7, 8),
        digit(int_part, 8, 8),
    ):
        if result != "" or d != "0":
            result = result + d
    if result == "":
        result = text("0")

    return value(result, evidence=[form_quote, digit_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_10",
    type="text",
    mode="calculated",
    provides="young_child_tax_credit_excess_income_divided_by_100_decimal",
)
def young_child_tax_credit_excess_income_divided_by_100_decimal(context):
    form_quote = embedded(
        "26 Divide line 25 by 100. Enter the result as a decimal out to two decimal places, do not round"
    )
    digit_quote = embedded("Line 26 . Enter digits after decimal point.")
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "For every $100 over the threshold amount, your credit is reduced by $21.71.",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_8",
        type="money",
    )
    if line_25 is None or line_25 <= dollars(0):
        return no_value(evidence=[form_quote, digit_quote, inst_quote])

    whole_dollars = whole_number(line_25 / dollars(1))
    dec_part = whole_dollars % 100
    result = digit(dec_part, 1, 2) + digit(dec_part, 2, 2)
    return value(result, evidence=[form_quote, digit_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_11",
    type="text",
    mode="calculated",
    provides="young_child_tax_credit_reduction_amount",
)
def young_child_tax_credit_reduction_amount(context):
    form_quote = embedded(
        "27 Reduction amount. Multiply line 26 by $21.71. Enter the result as a decimal out to two decimal places,\ndo not round"
    )
    digit_quote = embedded(
        "Line 27 . Reduction amount. Multiply line 26 by $21.71 . Enter the result as a decimal out to two decimal places, do not round.  Enter digits before decimal point."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "For every $100 over the threshold amount, your credit is reduced by $21.71.",
    )
    line_26_int = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_9",
        type="text",
    )
    line_26_dec = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_10",
        type="text",
    )
    if (line_26_int is None or line_26_int == "") and (
        line_26_dec is None or line_26_dec == ""
    ):
        return no_value(evidence=[form_quote, digit_quote, inst_quote])

    line_25 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_26_hundredths = whole_number(round_dollars(line_25) / dollars(1))
    rate_cents = whole_number(round_dollars(dollars(21.71) * 100) / dollars(1))
    reduction_cents = (line_26_hundredths * rate_cents) // 100
    int_part = reduction_cents // 100

    result = text("")
    for d in (
        digit(int_part, 1, 8),
        digit(int_part, 2, 8),
        digit(int_part, 3, 8),
        digit(int_part, 4, 8),
        digit(int_part, 5, 8),
        digit(int_part, 6, 8),
        digit(int_part, 7, 8),
        digit(int_part, 8, 8),
    ):
        if result != "" or d != "0":
            result = result + d
    if result == "":
        result = text("0")

    return value(result, evidence=[form_quote, digit_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_12",
    type="text",
    mode="calculated",
    provides="young_child_tax_credit_reduction_amount_decimal",
)
def young_child_tax_credit_reduction_amount_decimal(context):
    form_quote = embedded(
        "27 Reduction amount. Multiply line 26 by $21.71. Enter the result as a decimal out to two decimal places,\ndo not round"
    )
    digit_quote = embedded("Line 27 . Enter digits after decimal point.")
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028",
        "For every $100 over the threshold amount, your credit is reduced by $21.71.",
    )
    line_26_int = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_9",
        type="text",
    )
    line_26_dec = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_10",
        type="text",
    )
    if (line_26_int is None or line_26_int == "") and (
        line_26_dec is None or line_26_dec == ""
    ):
        return no_value(evidence=[form_quote, digit_quote, inst_quote])

    line_25 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_26_hundredths = whole_number(round_dollars(line_25) / dollars(1))
    rate_cents = whole_number(round_dollars(dollars(21.71) * 100) / dollars(1))
    reduction_cents = (line_26_hundredths * rate_cents) // 100
    cents_part = reduction_cents % 100
    result = digit(cents_part, 1, 2) + digit(cents_part, 2, 2)
    return value(result, evidence=[form_quote, digit_quote, inst_quote])

@field_rule(target='ca.source_documents.2025_3514.page_3.field_13', type='money', mode='calculated', provides='young_child_tax_credit')
def young_child_tax_credit(context):
    form_quote = embedded('28 Young Child Tax Credit.')
    no_phaseout_quote = embedded('• If you did not need to complete line 25 through line 27, your credit is the $1,189 from line 24.')
    phaseout_quote = embedded('• If you completed lines 25 through 27, to compute your credit, subtract line 27 from line 24. If your credit\namount is between $0 and $1, enter $1. If your credit amount is over $1, round to the nearest whole dollar.')
    skip_quote = embedded('• If the amount on line 23 is $27,425 or less, skip line 25 through line 27 and enter $1,189 on line 28.')
    complete_quote = embedded('• If the amount on line 23 is greater than $27,425, complete line 25 through line 28.')
    line_26_quote = embedded('26 Divide line 25 by 100. Enter the result as a decimal out to two decimal places, do not round')
    line_27_quote = embedded('27 Reduction amount. Multiply line 26 by $21.71. Enter the result as a decimal out to two decimal places,\ndo not round')
    yctc_qual_quote = instruction('ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028', 'You have been allowed the California EITC on this form if your California\nearned income is greater than zero or you would otherwise have been allowed\nthe California EITC but you have earned income of zero dollars or less (see\nadditional requirements after these bullet points).\nYou have at least one qualifying child for the California EITC.\nYour qualifying child is younger than six years old as of the last day of the\ntaxable year.')
    yctc_addl_quote = instruction('ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028', 'Additional requirements must be met if you would otherwise have been\nallowed the California EITC but you have earned income of zero dollars or less:\n\na. You do not have total net losses in excess of $35,640 in the taxable year\n\n(this amount will be indexed annually).\nb. You do not have total wages, salaries, tips, and other employee\n\ncompensation in excess of $35,640 in the taxable year (this amount will\nbe indexed annually).')
    rate_inst_quote = instruction('ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028', 'For every $100 over the threshold amount, your credit is reduced by $21.71.')
    line_28_inst_quote = instruction('ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0028', 'This is the amount of your allowable YCTC to claim on your tax return. This amount\nshould also be entered on Form 540, line 76; or Form 540 2EZ, line 23b.')
    line_24 = field(context, 'ca.source_documents.2025_3514.page_3.field_7', type='money')
    if line_24 is None:
        return no_value(evidence=[form_quote, yctc_qual_quote, line_28_inst_quote])
    zero = dollars(0)
    young_child_dob_cutoff = date('2020-01-02')
    c1_first = field(context, 'ca.source_documents.2025_3514.page_1.field_11', type='text')
    c1_last = field(context, 'ca.source_documents.2025_3514.page_1.field_12', type='text')
    c1_dob = field(context, 'ca.source_documents.2025_3514.page_1.field_14', type='date')
    c1_has_name = c1_first is not None and c1_first != '' or (c1_last is not None and c1_last != '')
    c1_young = c1_has_name and c1_dob is not None and (c1_dob >= young_child_dob_cutoff)
    c2_first = field(context, 'ca.source_documents.2025_3514.page_1.field_21', type='text')
    c2_last = field(context, 'ca.source_documents.2025_3514.page_1.field_22', type='text')
    c2_dob = field(context, 'ca.source_documents.2025_3514.page_1.field_24', type='date')
    c2_has_name = c2_first is not None and c2_first != '' or (c2_last is not None and c2_last != '')
    c2_young = c2_has_name and c2_dob is not None and (c2_dob >= young_child_dob_cutoff)
    c3_first = field(context, 'ca.source_documents.2025_3514.page_1.field_31', type='text')
    c3_last = field(context, 'ca.source_documents.2025_3514.page_1.field_32', type='text')
    c3_dob = field(context, 'ca.source_documents.2025_3514.page_1.field_34', type='date')
    c3_has_name = c3_first is not None and c3_first != '' or (c3_last is not None and c3_last != '')
    c3_young = c3_has_name and c3_dob is not None and (c3_dob >= young_child_dob_cutoff)
    if not (c1_young or c2_young or c3_young):
        return no_value(evidence=[form_quote, yctc_qual_quote, line_28_inst_quote])
    line_19 = field(context, 'ca.source_documents.2025_3514.page_2.field_27', type='money')
    line_20 = field(context, 'ca.source_documents.2025_3514.page_2.field_28', type='money')
    eitc_allowed = line_20 is not None and line_20 > zero
    if not eitc_allowed:
        if line_19 is None or line_19 > zero:
            return no_value(evidence=[form_quote, yctc_qual_quote, line_28_inst_quote])
        wages_23a = field(context, 'ca.source_documents.2025_3514.page_3.field_5', type='money', blank='zero')
        box_23b = field(context, 'ca.source_documents.2025_3514.page_3.field_6', type='boolean')
        if wages_23a > dollars(35640) or box_23b:
            return no_value(evidence=[form_quote, yctc_qual_quote, yctc_addl_quote, line_28_inst_quote])
    line_23 = field(context, 'ca.source_documents.2025_3514.page_3.field_4', type='money')
    if line_23 is None:
        return no_value(evidence=[form_quote, yctc_qual_quote, line_28_inst_quote])
    threshold = dollars(27425)
    if line_23 <= threshold:
        return value(line_24, evidence=[form_quote, skip_quote, no_phaseout_quote, yctc_qual_quote, yctc_addl_quote, line_28_inst_quote])
    line_27_int = field(context, 'ca.source_documents.2025_3514.page_3.field_11', type='text')
    line_27_dec = field(context, 'ca.source_documents.2025_3514.page_3.field_12', type='text')
    excess = line_23 - threshold
    whole_excess = whole_number(excess / dollars(1))
    reduction = truncate_cents(dollars(21.71) * (whole_excess / 100))
    if line_27_int is None and line_27_dec is None:
        reduction = truncate_cents(dollars(21.71) * (whole_excess / 100))
    raw_credit = line_24 - reduction
    all_evidence = [form_quote, complete_quote, line_26_quote, line_27_quote, phaseout_quote, yctc_qual_quote, yctc_addl_quote, rate_inst_quote, line_28_inst_quote]
    if raw_credit <= zero:
        return value(zero, evidence=[form_quote, complete_quote, line_26_quote, line_27_quote, phaseout_quote, yctc_qual_quote, yctc_addl_quote, rate_inst_quote, line_28_inst_quote])
    if raw_credit < dollars(1):
        return value(dollars(1), evidence=[form_quote, complete_quote, line_26_quote, line_27_quote, phaseout_quote, yctc_qual_quote, yctc_addl_quote, rate_inst_quote, line_28_inst_quote])
    return value(round_dollars(raw_credit), evidence=[form_quote, complete_quote, line_26_quote, line_27_quote, phaseout_quote, yctc_qual_quote, yctc_addl_quote, rate_inst_quote, line_28_inst_quote])

@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_14",
    type="text",
    mode="calculated",
    provides="part_year_yctc_ca_exemption_credit_percentage_integer",
)
def part_year_yctc_ca_exemption_credit_percentage_integer(context):
    form_quote = embedded(
        "29 CA exemption credit percentage from Form 540NR, line 38. See instructions"
    )
    credit_allowed = field(context, "ca.source_documents.2025_3514.page_3.field_13", type="money")
    if credit_allowed is None or credit_allowed <= dollars(0):
        return no_value(evidence=[form_quote])
    digit_quote = embedded(
        "Part 8 . Part-Year Resident Young Child Tax Credit  Line 29 . California exemption credit percentage from Form 540 N R, line 38 . See instructions. If more than 1, enter 1.0000 . Enter one digit before decimal point."
    )
    step9_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0029",
        "If you \ufb01le Form 540NR, enter your California exemption credit percentage from\nForm 540NR, line 38 on form FTB 3514, line 29. However, if you completed\nWorksheet 4, enter the California exemption credit percentage from Worksheet 4,\nline 10 on form FTB 3514, line 29.",
    )
    ws4_intro = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "Complete this worksheet only if you are a part-year resident with negative total\ntaxable income and you entered zero on Form 540NR, line 19.",
    )
    ws4_l1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "1. Enter the amount from Form 540NR, line 17. If a negative amount, enter as\nnegative.",
    )
    ws4_l2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "2. Enter the amount from Form 540NR, line 18.",
    )
    ws4_l3 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "3. Total Taxable Income. Subtract line 2 from line 1. Enter the negative result\nhere.",
    )
    ws4_l4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "4. Enter the amount from Schedule CA (540NR), Part IV, line 1. If a negative\namount, enter as negative.",
    )
    ws4_l5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "5. Enter the amount from Schedule CA (540NR), Part IV, line 4.",
    )
    ws4_l6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "6. California Taxable Income. Subtract line 5 from line 4. If a negative amount,\nenter as negative.",
    )
    ws4_l7 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "7. Subtract line 6 from line 3. If a negative amount, enter as negative.",
    )
    ws4_l8 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "8. Enter the amount from line 3 as a positive amount.",
    )
    ws4_l9 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "9. Divide line 7 by line 8. Enter amount as a decimal.",
    )
    ws4_l10 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "10. California Exemption Credit Percentage. Subtract line 9 from 1.000. If more\nthan 1, enter 1.000. If less than zero, enter 0. Enter the result as a decimal here\nand on form FTB 3514, line 21, line 29, or line 40.",
    )

    pct_int = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.integer",
        type="text",
    )
    if pct_int is not None and pct_int != "":
        return value(pct_int, evidence=[form_quote, digit_quote, step9_src])

    ws4_line_1 = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    ws4_line_2 = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
    )
    form540nr_line_19 = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if ws4_line_1 is None or ws4_line_2 is None:
        return no_value(evidence=[form_quote, step9_src, ws4_intro])

    ws4_line_3 = ws4_line_1 - ws4_line_2
    if ws4_line_3 > dollars(0):
        return no_value(
            evidence=[form_quote, step9_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )
    if form540nr_line_19 is not None and form540nr_line_19 != dollars(0):
        return no_value(
            evidence=[form_quote, step9_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )

    ws4_line_4 = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    ws4_line_5 = semantic_value(
        context,
        "ca_itemized_or_standard_deductions",
        type="money",
        blank="zero",
    )
    if ws4_line_4 is None:
        return no_value(
            evidence=[form_quote, step9_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3, ws4_l4]
        )

    if ws4_line_3 == dollars(0):
        ws4_line_10 = min(1, max(0, ws4_line_4 / ws4_line_1)) if ws4_line_1 > dollars(0) else 1
    else:
        ws4_line_6 = ws4_line_4 - ws4_line_5
        ws4_line_7 = ws4_line_3 - ws4_line_6
        ws4_line_8 = -ws4_line_3
        ws4_line_9 = ws4_line_7 / ws4_line_8
        ws4_line_10 = min(1, max(0, 1 - ws4_line_9))

    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded_scaled = round_dollars(dollars(1) * (ws4_line_10 * ten_thousand))
    scaled_int = whole_number(rounded_scaled / dollars(1))
    integer_part = digit(scaled_int, 1, 5)

    return value(
        integer_part,
        evidence=[
            form_quote,
            digit_quote,
            step9_src,
            ws4_intro,
            ws4_l1,
            ws4_l2,
            ws4_l3,
            ws4_l4,
            ws4_l5,
            ws4_l6,
            ws4_l7,
            ws4_l8,
            ws4_l9,
            ws4_l10,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_15",
    type="text",
    mode="calculated",
    provides="part_year_yctc_ca_exemption_credit_percentage_decimal",
)
def part_year_yctc_ca_exemption_credit_percentage_decimal(context):
    form_quote = embedded(
        "29 CA exemption credit percentage from Form 540NR, line 38. See instructions"
    )
    credit_allowed = field(context, "ca.source_documents.2025_3514.page_3.field_13", type="money")
    if credit_allowed is None or credit_allowed <= dollars(0):
        return no_value(evidence=[form_quote])
    digit_quote = embedded("Line 29 . Enter 4 digits after decimal point.")
    step9_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0029",
        "If you \ufb01le Form 540NR, enter your California exemption credit percentage from\nForm 540NR, line 38 on form FTB 3514, line 29. However, if you completed\nWorksheet 4, enter the California exemption credit percentage from Worksheet 4,\nline 10 on form FTB 3514, line 29.",
    )
    ws4_intro = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "Complete this worksheet only if you are a part-year resident with negative total\ntaxable income and you entered zero on Form 540NR, line 19.",
    )
    ws4_l1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "1. Enter the amount from Form 540NR, line 17. If a negative amount, enter as\nnegative.",
    )
    ws4_l2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "2. Enter the amount from Form 540NR, line 18.",
    )
    ws4_l3 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "3. Total Taxable Income. Subtract line 2 from line 1. Enter the negative result\nhere.",
    )
    ws4_l4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "4. Enter the amount from Schedule CA (540NR), Part IV, line 1. If a negative\namount, enter as negative.",
    )
    ws4_l5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "5. Enter the amount from Schedule CA (540NR), Part IV, line 4.",
    )
    ws4_l6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "6. California Taxable Income. Subtract line 5 from line 4. If a negative amount,\nenter as negative.",
    )
    ws4_l7 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "7. Subtract line 6 from line 3. If a negative amount, enter as negative.",
    )
    ws4_l8 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "8. Enter the amount from line 3 as a positive amount.",
    )
    ws4_l9 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "9. Divide line 7 by line 8. Enter amount as a decimal.",
    )
    ws4_l10 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "10. California Exemption Credit Percentage. Subtract line 9 from 1.000. If more\nthan 1, enter 1.000. If less than zero, enter 0. Enter the result as a decimal here\nand on form FTB 3514, line 21, line 29, or line 40.",
    )

    pct_dec = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.decimal",
        type="text",
    )
    if pct_dec is not None and pct_dec != "":
        return value(pct_dec, evidence=[form_quote, digit_quote, step9_src])

    ws4_line_1 = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    ws4_line_2 = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
    )
    form540nr_line_19 = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if ws4_line_1 is None or ws4_line_2 is None:
        return no_value(evidence=[form_quote, step9_src, ws4_intro])

    ws4_line_3 = ws4_line_1 - ws4_line_2
    if ws4_line_3 > dollars(0):
        return no_value(
            evidence=[form_quote, step9_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )
    if form540nr_line_19 is not None and form540nr_line_19 != dollars(0):
        return no_value(
            evidence=[form_quote, step9_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )

    ws4_line_4 = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    ws4_line_5 = semantic_value(
        context,
        "ca_itemized_or_standard_deductions",
        type="money",
        blank="zero",
    )
    if ws4_line_4 is None:
        return no_value(
            evidence=[form_quote, step9_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3, ws4_l4]
        )

    if ws4_line_3 == dollars(0):
        ws4_line_10 = min(1, max(0, ws4_line_4 / ws4_line_1)) if ws4_line_1 > dollars(0) else 1
    else:
        ws4_line_6 = ws4_line_4 - ws4_line_5
        ws4_line_7 = ws4_line_3 - ws4_line_6
        ws4_line_8 = -ws4_line_3
        ws4_line_9 = ws4_line_7 / ws4_line_8
        ws4_line_10 = min(1, max(0, 1 - ws4_line_9))

    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded_scaled = round_dollars(dollars(1) * (ws4_line_10 * ten_thousand))
    scaled_int = whole_number(rounded_scaled / dollars(1))
    decimal_part = (
        digit(scaled_int, 2, 5)
        + digit(scaled_int, 3, 5)
        + digit(scaled_int, 4, 5)
        + digit(scaled_int, 5, 5)
    )

    return value(
        decimal_part,
        evidence=[
            form_quote,
            digit_quote,
            step9_src,
            ws4_intro,
            ws4_l1,
            ws4_l2,
            ws4_l3,
            ws4_l4,
            ws4_l5,
            ws4_l6,
            ws4_l7,
            ws4_l8,
            ws4_l9,
            ws4_l10,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_16",
    type="money",
    mode="calculated",
    provides="part_year_resident_young_child_tax_credit",
)
def part_year_resident_young_child_tax_credit(context):
    form_quote = embedded(
        "30 Part-year resident YCTC. Multiply line 28 by line 29."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0029",
        "Multiply line 28 by line 29 and enter the result on form FTB 3514, line 30.",
    )
    line_28 = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_13",
        type="money",
    )
    pct_int = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_14",
        type="text",
    )
    pct_dec = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_15",
        type="text",
    )
    if line_28 is None:
        return no_value(evidence=[form_quote, inst_quote])
    if (pct_int is None or pct_int == "") and (pct_dec is None or pct_dec == ""):
        return no_value(evidence=[form_quote, inst_quote])

    ten = 0
    for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
        ten = ten + 1

    int_val = 0
    if pct_int is not None and pct_int != "":
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_int == d:
                int_val = idx
            idx = idx + 1

    d1_str = "0"
    d1_val = 0
    d2_str = "0"
    d2_val = 0
    d3_str = "0"
    d3_val = 0
    d4_val = 0
    if pct_dec is not None and pct_dec != "":
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= d:
                d1_str = d
                d1_val = idx
            idx = idx + 1
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= d1_str + d:
                d2_str = d
                d2_val = idx
            idx = idx + 1
        prefix2 = d1_str + d2_str
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= prefix2 + d:
                d3_str = d
                d3_val = idx
            idx = idx + 1
        prefix3 = prefix2 + d3_str
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= prefix3 + d:
                d4_val = idx
            idx = idx + 1

    dec_int = (((d1_val * ten) + d2_val) * ten + d3_val) * ten + d4_val
    ten_thousand = ten * ten * ten * ten
    scaled_pct = int_val * ten_thousand + dec_int
    result = round_dollars((line_28 * scaled_pct) / ten_thousand)
    return value(result, evidence=[form_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_17",
    type="boolean",
    mode="user_entry",
)
def foster_youth_tax_credit_claimed_by_primary_taxpayer(context):
    claimed = fact(
        context,
        "foster_youth_tax_credit_claimed_by_primary_taxpayer",
        type="boolean",
        label="31 Who is claiming the FYTC? a Primary Taxpayer: My name is the first name listed on this return",
    )
    return value(
        claimed,
        evidence=[
            embedded(
                "31 Who is claiming the FYTC? If both spouses/RDPs qualify, you must each check the box that applies to you. See instructions."
            ),
            embedded("a Primary Taxpayer: My name is the first name listed on this return"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_18",
    type="boolean",
    mode="user_entry",
)
def foster_youth_tax_credit_claimed_by_spouse(context):
    claimed = fact(
        context,
        "foster_youth_tax_credit_claimed_by_spouse",
        type="boolean",
        label="b Spouse/RDP: My name is listed as the spouse/RDP on this joint return",
    )
    return value(
        claimed,
        evidence=[
            embedded("b Spouse/RDP: My name is listed as the spouse/RDP on this joint return"),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_19",
    type="text",
    mode="user_entry",
)
def qualifying_foster_youth_primary_first_name(context):
    first_name = fact(
        context,
        "qualifying_foster_youth_first_name",
        type="text",
        label="Primary taxpayer's first name while in foster care",
        description=(
            "If the first name provided on the tax return is different from the primary "
            "taxpayer's first name while in foster care, enter the first name while in foster care."
        ),
    )
    return value(
        first_name,
        evidence=[
            embedded("32 Qualifying foster youth information. See instructions."),
            embedded("Primary Taxpayer"),
            embedded(
                "a First name . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
                "If the \ufb01rst name and/or last name provided on the tax return is different from the\n\ufb01rst name and/or last name while in foster care, provide the name while in foster\ncare in the applicable spaces provided.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_20",
    type="text",
    mode="user_entry",
)
def qualifying_foster_youth_primary_last_name(context):
    last_name = fact(
        context,
        "qualifying_foster_youth_last_name",
        type="text",
        label="Primary taxpayer's last name while in foster care",
        description=(
            "If the last name provided on the tax return is different from the primary "
            "taxpayer's last name while in foster care, enter the last name while in foster care."
        ),
    )
    return value(
        last_name,
        evidence=[
            embedded("32 Qualifying foster youth information. See instructions."),
            embedded("Primary Taxpayer"),
            embedded(
                "b Last name . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ."
            ),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
                "If the \ufb01rst name and/or last name provided on the tax return is different from the\n\ufb01rst name and/or last name while in foster care, provide the name while in foster\ncare in the applicable spaces provided.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_21",
    type="text",
    mode="user_entry",
)
def qualifying_foster_youth_spouse_first_name(context):
    first_name = fact(
        context,
        "qualifying_foster_youth_spouse_first_name",
        type="text",
        label="Spouse's/RDP's first name while in foster care",
        description=(
            "If the first name provided on the tax return is different from the spouse's/RDP's "
            "first name while in foster care, enter the first name while in foster care."
        ),
    )
    return value(
        first_name,
        evidence=[
            embedded("32 Qualifying foster youth information. See instructions."),
            embedded("Spouse/RDP"),
            embedded("a First name"),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
                "If the \ufb01rst name and/or last name provided on the tax return is different from the\n\ufb01rst name and/or last name while in foster care, provide the name while in foster\ncare in the applicable spaces provided.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_3.field_22",
    type="text",
    mode="user_entry",
)
def qualifying_foster_youth_spouse_last_name(context):
    last_name = fact(
        context,
        "qualifying_foster_youth_spouse_last_name",
        type="text",
        label="Spouse's/RDP's last name while in foster care",
        description=(
            "If the last name provided on the tax return is different from the spouse's/RDP's "
            "last name while in foster care, enter the last name while in foster care."
        ),
    )
    return value(
        last_name,
        evidence=[
            embedded("32 Qualifying foster youth information. See instructions."),
            embedded("Spouse/RDP"),
            embedded("b Last name"),
            instruction(
                "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
                "If the \ufb01rst name and/or last name provided on the tax return is different from the\n\ufb01rst name and/or last name while in foster care, provide the name while in foster\ncare in the applicable spaces provided.",
            ),
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_1",
    type="boolean",
    mode="user_entry",
)
def foster_youth_tax_credit_consent_primary_taxpayer(context):
    consent = fact(
        context,
        "foster_youth_tax_credit_consent_primary_taxpayer",
        type="boolean",
        label="Primary taxpayer consents to CDSS verifying FYTC eligibility with FTB",
        description=(
            "Check to certify you are the primary taxpayer listed on this return and "
            "voluntarily consent and authorize the California Department of Social "
            "Services (CDSS) and any of its affiliated programs to confirm or deny, "
            "and disclose relevant information to FTB regarding, your eligibility for "
            "the Foster Youth Tax Credit (FYTC)."
        ),
    )
    form_hdr = embedded(
        "33 To better assist us in verifying your eligibility, please check the applicable box(es) below. See instructions."
    )
    form_a = embedded(
        "a Primary Taxpayer: By checking the box and signing the tax return to which this"
    )
    inst_33 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "Check the box to indicate your consent and authorization for the California\nDepartment of Social Services (CDSS) to share limited information about you with\nthe California Franchise Tax Board for purposes of verifying your eligibility for the\nFYTC. You may only provide consent for yourself. Consent is optional.",
    )
    note_quote = embedded(
        "Note: Each individual who claims the FYTC and does not check the applicable box above must attach"
    )
    claimed_primary = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_17",
        type="boolean",
    )
    if claimed_primary and not consent:
        supporting(
            context,
            "foster_youth_status_proof_primary_taxpayer",
            type="text",
            label="Primary taxpayer's proof of foster youth status at or after age 13",
            evidence=[note_quote],
        )
        require(
            context,
            "foster_youth_status_proof_primary_taxpayer",
            evidence=[note_quote],
        )
    return value(consent, evidence=[form_hdr, form_a, inst_33])


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_2",
    type="boolean",
    mode="user_entry",
)
def foster_youth_tax_credit_consent_spouse(context):
    consent = fact(
        context,
        "foster_youth_tax_credit_consent_spouse",
        type="boolean",
        label="Spouse/RDP consents to CDSS verifying FYTC eligibility with FTB",
        description=(
            "Check to certify you are the spouse/RDP listed on this joint return and "
            "voluntarily consent and authorize the California Department of Social "
            "Services (CDSS) and any of its affiliated programs to confirm or deny, "
            "and disclose relevant information to FTB regarding, your eligibility for "
            "the Foster Youth Tax Credit (FYTC)."
        ),
    )
    form_hdr = embedded(
        "33 To better assist us in verifying your eligibility, please check the applicable box(es) below. See instructions."
    )
    form_b = embedded(
        "b Spouse/RDP: By checking the box and signing the tax return to which this form is"
    )
    inst_33 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "Check the box to indicate your consent and authorization for the California\nDepartment of Social Services (CDSS) to share limited information about you with\nthe California Franchise Tax Board for purposes of verifying your eligibility for the\nFYTC. You may only provide consent for yourself. Consent is optional.",
    )
    note_quote = embedded(
        "Note: Each individual who claims the FYTC and does not check the applicable box above must attach"
    )
    claimed_spouse = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_18",
        type="boolean",
    )
    if claimed_spouse and not consent:
        supporting(
            context,
            "foster_youth_status_proof_spouse",
            type="text",
            label="Spouse's/RDP's proof of foster youth status at or after age 13",
            evidence=[note_quote],
        )
        require(
            context,
            "foster_youth_status_proof_spouse",
            evidence=[note_quote],
        )
    return value(consent, evidence=[form_hdr, form_b, inst_33])


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_3",
    type="money",
    mode="copied",
)
def foster_youth_tax_credit_california_earned_income(context):
    form_quote = embedded(
        "34 California earned income. Enter the amount from form FTB 3514, line 19"
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "California earned income for purposes of the FYTC is the same as for the California\n\nEITC. Enter the amount from form FTB 3514, line 19.",
    )
    line_35 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_4",
        type="money",
    )
    if line_35 is None:
        return no_value(evidence=[form_quote, inst_quote])
    line_19 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_27",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[form_quote, inst_quote])
    return value(line_19, evidence=[form_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_4",
    type="money",
    mode="calculated",
    provides="available_foster_youth_tax_credit",
)
def available_foster_youth_tax_credit(context):
    form_quote = embedded("35 Available Foster Youth Tax Credit")
    one_claimant_low = embedded(
        "Bullet If either the taxpayer or spouse/RDP is claiming the FYTC, enter $1,189 on line 35 and line 39."
    )
    both_claimants_low = embedded(
        "Bullet If both taxpayer and spouse/RDP are claiming the FYTC, enter $2,378 on line 35 and line 39."
    )
    one_claimant_high = embedded(
        "Bullet If either the taxpayer or spouse/RDP is claiming the FYTC, enter $1,189 on line 35."
    )
    both_claimants_high = embedded(
        "Bullet If both taxpayer and spouse/RDP are claiming the FYTC, enter $2,378 on line 35."
    )
    qual_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "To qualify for the FYTC, you must meet all of the following:\n\nYou have been allowed the California EITC on this form.\nYou are at least 18 years old and younger than 26 years old as of the last day\nof the taxable year.\nYou were in foster care while 13 years of age or older and placed through the\nCalifornia foster care system.",
    )
    caution_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "Caution: If you do not meet all of the requirements for FYTC, you cannot take this\ncredit.",
    )
    line_31_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "Form FTB 3514 asks who is claiming the credit. You must check the box that applies\nto you (either Primary Taxpayer or Spouse/RDP) to claim the credit. You may only\nclaim the credit for yourself. If you and your spouse/RDP both qualify for the credit,\nyou each must check the box that applies to you.",
    )

    line_20 = field(
        context,
        "ca.source_documents.2025_3514.page_2.field_28",
        type="money",
    )
    if line_20 is None or line_20 <= dollars(0):
        return no_value(evidence=[form_quote, qual_quote, caution_quote])

    claimed_primary = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_17",
        type="boolean",
    )
    claimed_spouse = field(
        context,
        "ca.source_documents.2025_3514.page_3.field_18",
        type="boolean",
    )
    if not claimed_primary and not claimed_spouse:
        return no_value(evidence=[form_quote, qual_quote, line_31_quote])

    nr_agi = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    form540_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
    )
    form5402ez_income = semantic_value(
        context,
        "total_income",
        type="money",
    )
    if nr_agi is not None:
        return_form = "form_540nr"
    elif form540_agi is not None:
        return_form = "form_540"
    elif form5402ez_income is not None:
        return_form = "form_540_2ez"
    else:
        return_form = choice(
            context,
            "california_return_form_type",
            label="California tax return form",
            description="Which California income tax return are you filing?",
            options={
                "form_540": "Form 540",
                "form_540nr": "Form 540NR",
                "form_540_2ez": "Form 540 2EZ",
            },
        )

    min_dob = date("2000-01-02")
    max_dob = date("2008-01-01")

    primary_qualifies = False
    if claimed_primary:
        if return_form == "form_540nr":
            primary_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
        elif return_form == "form_540_2ez":
            primary_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
        else:
            primary_dob = fact(
                context,
                "taxpayer_date_of_birth",
                type="date",
                label="Your DOB (mm/dd/yyyy)",
            )
        if primary_dob is not None and min_dob <= primary_dob and primary_dob <= max_dob:
            primary_foster_care = fact(
                context,
                "primary_taxpayer_in_california_foster_care_at_13_or_older",
                type="boolean",
                label="Primary taxpayer was in California foster care at age 13 or older",
                description=(
                    "Confirm whether the primary taxpayer was in foster care while 13 "
                    "years of age or older and placed through the California foster care "
                    "system."
                ),
            )
            if primary_foster_care:
                primary_qualifies = True

    spouse_qualifies = False
    if claimed_spouse:
        if return_form == "form_540nr":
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
        else:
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
            if return_form == "form_540nr":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse's/RDP's DOB (mm/dd/yyyy)",
                )
            elif return_form == "form_540_2ez":
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
            else:
                spouse_dob = fact(
                    context,
                    "spouse_date_of_birth",
                    type="date",
                    label="Spouse’s/RDP’s DOB (mm/dd/yyyy)",
                )
            if spouse_dob is not None and min_dob <= spouse_dob and spouse_dob <= max_dob:
                spouse_foster_care = fact(
                    context,
                    "spouse_in_california_foster_care_at_13_or_older",
                    type="boolean",
                    label="Spouse/RDP was in California foster care at age 13 or older",
                    description=(
                        "Confirm whether the spouse/RDP was in foster care while 13 "
                        "years of age or older and placed through the California foster "
                        "care system."
                    ),
                )
                if spouse_foster_care:
                    spouse_qualifies = True

    if primary_qualifies and spouse_qualifies:
        return value(
            dollars(2378),
            evidence=[
                form_quote,
                both_claimants_low,
                both_claimants_high,
                qual_quote,
                caution_quote,
                line_31_quote,
            ],
        )
    if primary_qualifies or spouse_qualifies:
        return value(
            dollars(1189),
            evidence=[
                form_quote,
                one_claimant_low,
                one_claimant_high,
                qual_quote,
                caution_quote,
                line_31_quote,
            ],
        )
    return no_value(evidence=[form_quote, qual_quote, caution_quote, line_31_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_5",
    type="money",
    mode="calculated",
    provides="foster_youth_tax_credit_excess_earned_income",
)
def foster_youth_tax_credit_excess_earned_income(context):
    form_quote = embedded(
        "36 Excess earned income over threshold. Subtract $27,425 from line 34"
    )
    skip_quote = embedded(
        "• If the amount on line 34 is $27,425 or less, skip line 36 through line 38 and enter on line 35 and line 39\nthe following amount."
    )
    complete_quote = embedded(
        "• If the amount on line 34 is greater than $27,425, complete line 36 through line 38 and enter on line 35\nthe following amount."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "Subtract the $27,425 threshold amount from your California earned income\nentered on line 34 and enter the excess amount on line 36.",
    )
    line_35 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_4",
        type="money",
    )
    if line_35 is None:
        return no_value(evidence=[form_quote, skip_quote, inst_quote])

    line_34 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_3",
        type="money",
    )
    threshold = dollars(27425)
    if line_34 is None or line_34 <= threshold:
        return no_value(evidence=[form_quote, skip_quote, inst_quote])

    excess = line_34 - threshold
    return value(
        excess,
        evidence=[form_quote, complete_quote, inst_quote],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_6",
    type="text",
    mode="calculated",
    provides="foster_youth_tax_credit_excess_income_divided_by_100",
)
def foster_youth_tax_credit_excess_income_divided_by_100(context):
    form_quote = embedded(
        "37 Divide line 36 by 100. Enter the result as a decimal out to two decimal places, do not round"
    )
    digit_quote = embedded(
        "Line 37 . Divide line 36 by 100 . Enter the result as a decimal out to two decimal places, do not round. Enter digits before decimal point."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "For every $100 over the threshold amount, the credit is reduced by $21.71 if either\nthe taxpayer or spouse/RDP is claiming the FYTC, and by $43.42 if both taxpayer\nand spouse/RDP are claiming the FYTC.",
    )
    line_36 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_5",
        type="money",
    )
    if line_36 is None or line_36 <= dollars(0):
        return no_value(evidence=[form_quote, digit_quote, inst_quote])

    whole_dollars = whole_number(line_36 / dollars(1))
    int_part = whole_dollars // 100
    result = text("")
    for d in (
        digit(int_part, 1, 8),
        digit(int_part, 2, 8),
        digit(int_part, 3, 8),
        digit(int_part, 4, 8),
        digit(int_part, 5, 8),
        digit(int_part, 6, 8),
        digit(int_part, 7, 8),
        digit(int_part, 8, 8),
    ):
        if result != "" or d != "0":
            result = result + d
    if result == "":
        result = text("0")

    return value(result, evidence=[form_quote, digit_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_7",
    type="text",
    mode="calculated",
    provides="foster_youth_tax_credit_excess_income_divided_by_100_decimal",
)
def foster_youth_tax_credit_excess_income_divided_by_100_decimal(context):
    form_quote = embedded(
        "37 Divide line 36 by 100. Enter the result as a decimal out to two decimal places, do not round"
    )
    digit_quote = embedded("Line 37 .  Enter digits after decimal point.")
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "For every $100 over the threshold amount, the credit is reduced by $21.71 if either\nthe taxpayer or spouse/RDP is claiming the FYTC, and by $43.42 if both taxpayer\nand spouse/RDP are claiming the FYTC.",
    )
    line_36 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_5",
        type="money",
    )
    if line_36 is None or line_36 <= dollars(0):
        return no_value(evidence=[form_quote, digit_quote, inst_quote])

    whole_dollars = whole_number(line_36 / dollars(1))
    dec_part = whole_dollars % 100
    result = digit(dec_part, 1, 2) + digit(dec_part, 2, 2)
    return value(result, evidence=[form_quote, digit_quote, inst_quote])


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_8",
    type="text",
    mode="calculated",
    provides="foster_youth_tax_credit_reduction_amount",
)
def foster_youth_tax_credit_reduction_amount(context):
    form_quote = embedded("38 Reduction amount")
    digit_quote = embedded(
        "Line 38 . Reduction amount. Enter the result as a decimal out to two decimal places, do not round. Enter digits before decimal point."
    )
    bullet_quote = embedded(
        "• If either the taxpayer or spouse/RDP is claiming the FYTC, multiply line 37 by $21.71.\nEnter the result as a decimal out to two decimal places, do not round.\n• If both taxpayer and spouse/RDP are claiming the FYTC, multiply line 37 by $43.42.\nEnter the result as a decimal out to two decimal places, do not round."
    )
    one_claimant_quote = embedded(
        "Bullet If either the taxpayer or spouse/RDP is claiming the FYTC, enter $1,189 on line 35."
    )
    both_claimants_quote = embedded(
        "Bullet If both taxpayer and spouse/RDP are claiming the FYTC, enter $2,378 on line 35."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "For every $100 over the threshold amount, the credit is reduced by $21.71 if either\nthe taxpayer or spouse/RDP is claiming the FYTC, and by $43.42 if both taxpayer\nand spouse/RDP are claiming the FYTC.",
    )
    line_35 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_4",
        type="money",
    )
    if line_35 is None:
        return no_value(
            evidence=[
                form_quote,
                digit_quote,
                bullet_quote,
                one_claimant_quote,
                both_claimants_quote,
                inst_quote,
            ]
        )

    if line_35 == dollars(2378):
        rate = dollars(43.42)
    elif line_35 == dollars(1189):
        rate = dollars(21.71)
    else:
        return no_value(
            evidence=[
                form_quote,
                digit_quote,
                bullet_quote,
                one_claimant_quote,
                both_claimants_quote,
                inst_quote,
            ]
        )

    line_37_int = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_6",
        type="text",
    )
    line_37_dec = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_7",
        type="text",
    )
    if (line_37_int is None or line_37_int == "") and (
        line_37_dec is None or line_37_dec == ""
    ):
        return no_value(
            evidence=[
                form_quote,
                digit_quote,
                bullet_quote,
                one_claimant_quote,
                both_claimants_quote,
                inst_quote,
            ]
        )

    line_36 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_5",
        type="money",
        blank="zero",
    )
    line_37_hundredths = whole_number(round_dollars(line_36) / dollars(1))
    rate_cents = whole_number(round_dollars(rate * 100) / dollars(1))
    reduction_cents = (line_37_hundredths * rate_cents) // 100
    int_part = reduction_cents // 100

    result = text("")
    for d in (
        digit(int_part, 1, 8),
        digit(int_part, 2, 8),
        digit(int_part, 3, 8),
        digit(int_part, 4, 8),
        digit(int_part, 5, 8),
        digit(int_part, 6, 8),
        digit(int_part, 7, 8),
        digit(int_part, 8, 8),
    ):
        if result != "" or d != "0":
            result = result + d
    if result == "":
        result = text("0")

    return value(
        result,
        evidence=[
            form_quote,
            digit_quote,
            bullet_quote,
            one_claimant_quote,
            both_claimants_quote,
            inst_quote,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_9",
    type="text",
    mode="calculated",
    provides="foster_youth_tax_credit_reduction_amount_decimal",
)
def foster_youth_tax_credit_reduction_amount_decimal(context):
    form_quote = embedded("38 Reduction amount")
    digit_quote = embedded("Line 38 . Enter digits after decimal point.")
    bullet_quote = embedded(
        "• If either the taxpayer or spouse/RDP is claiming the FYTC, multiply line 37 by $21.71.\nEnter the result as a decimal out to two decimal places, do not round.\n• If both taxpayer and spouse/RDP are claiming the FYTC, multiply line 37 by $43.42.\nEnter the result as a decimal out to two decimal places, do not round."
    )
    one_claimant_quote = embedded(
        "Bullet If either the taxpayer or spouse/RDP is claiming the FYTC, enter $1,189 on line 35."
    )
    both_claimants_quote = embedded(
        "Bullet If both taxpayer and spouse/RDP are claiming the FYTC, enter $2,378 on line 35."
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "For every $100 over the threshold amount, the credit is reduced by $21.71 if either\nthe taxpayer or spouse/RDP is claiming the FYTC, and by $43.42 if both taxpayer\nand spouse/RDP are claiming the FYTC.",
    )
    line_35 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_4",
        type="money",
    )
    if line_35 is None:
        return no_value(
            evidence=[
                form_quote,
                digit_quote,
                bullet_quote,
                one_claimant_quote,
                both_claimants_quote,
                inst_quote,
            ]
        )

    if line_35 == dollars(2378):
        rate = dollars(43.42)
    elif line_35 == dollars(1189):
        rate = dollars(21.71)
    else:
        return no_value(
            evidence=[
                form_quote,
                digit_quote,
                bullet_quote,
                one_claimant_quote,
                both_claimants_quote,
                inst_quote,
            ]
        )

    line_37_int = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_6",
        type="text",
    )
    line_37_dec = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_7",
        type="text",
    )
    if (line_37_int is None or line_37_int == "") and (
        line_37_dec is None or line_37_dec == ""
    ):
        return no_value(
            evidence=[
                form_quote,
                digit_quote,
                bullet_quote,
                one_claimant_quote,
                both_claimants_quote,
                inst_quote,
            ]
        )

    line_36 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_5",
        type="money",
        blank="zero",
    )
    line_37_hundredths = whole_number(round_dollars(line_36) / dollars(1))
    rate_cents = whole_number(round_dollars(rate * 100) / dollars(1))
    reduction_cents = (line_37_hundredths * rate_cents) // 100
    cents_part = reduction_cents % 100
    result = digit(cents_part, 1, 2) + digit(cents_part, 2, 2)
    return value(
        result,
        evidence=[
            form_quote,
            digit_quote,
            bullet_quote,
            one_claimant_quote,
            both_claimants_quote,
            inst_quote,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_10",
    type="money",
    mode="calculated",
    provides="foster_youth_tax_credit",
)
def foster_youth_tax_credit(context):
    form_quote = embedded("39 Foster Youth Tax Credit.")
    skip_quote = embedded(
        "• If the amount on line 34 is $27,425 or less, skip line 36 through line 38 and enter on line 35 and line 39\nthe following amount."
    )
    complete_quote = embedded(
        "• If the amount on line 34 is greater than $27,425, complete line 36 through line 38 and enter on line 35\nthe following amount."
    )
    no_phaseout_one_quote = embedded(
        "• If you did not need to complete line 36 through line 38, and either the taxpayer or spouse/RDP is\nclaiming the FYTC, the credit is the $1,189 from line 35."
    )
    no_phaseout_both_quote = embedded(
        "• If you did not need to complete line 36 through line 38, and both taxpayer and spouse/RDP are claiming\nthe FYTC, the credit is the $2,378 from line 35."
    )
    phaseout_quote = embedded(
        "• If you completed line 36 through line 38, to compute your credit, subtract line 38 from line 35. If your credit"
    )
    line_37_quote = embedded(
        "37 Divide line 36 by 100. Enter the result as a decimal out to two decimal places, do not round"
    )
    line_38_quote = embedded(
        "• If either the taxpayer or spouse/RDP is claiming the FYTC, multiply line 37 by $21.71.\nEnter the result as a decimal out to two decimal places, do not round.\n• If both taxpayer and spouse/RDP are claiming the FYTC, multiply line 37 by $43.42.\nEnter the result as a decimal out to two decimal places, do not round."
    )
    rate_inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "For every $100 over the threshold amount, the credit is reduced by $21.71 if either\nthe taxpayer or spouse/RDP is claiming the FYTC, and by $43.42 if both taxpayer\nand spouse/RDP are claiming the FYTC.",
    )
    line_39_inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0030",
        "This is the amount of your allowable FYTC to claim on your tax return. This amount\nshould also be entered on Form 540, line 77; or Form 540 2EZ, line 23c.",
    )

    line_35 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_4",
        type="money",
    )
    if line_35 is None:
        return no_value(
            evidence=[
                form_quote,
                no_phaseout_one_quote,
                no_phaseout_both_quote,
                line_39_inst_quote,
            ]
        )

    if line_35 == dollars(2378):
        rate = dollars(43.42)
    elif line_35 == dollars(1189):
        rate = dollars(21.71)
    else:
        return no_value(
            evidence=[
                form_quote,
                no_phaseout_one_quote,
                no_phaseout_both_quote,
                line_39_inst_quote,
            ]
        )

    line_34 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_3",
        type="money",
    )
    if line_34 is None:
        return no_value(
            evidence=[
                form_quote,
                skip_quote,
                no_phaseout_one_quote,
                no_phaseout_both_quote,
                line_39_inst_quote,
            ]
        )

    threshold = dollars(27425)
    if line_34 <= threshold:
        return value(
            line_35,
            evidence=[
                form_quote,
                skip_quote,
                no_phaseout_one_quote,
                no_phaseout_both_quote,
                line_39_inst_quote,
            ],
        )

    line_38_int = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_8",
        type="text",
    )
    line_38_dec = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_9",
        type="text",
    )
    line_36 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_5",
        type="money",
    )
    excess = line_36 if line_36 is not None else (line_34 - threshold)
    line_37 = whole_number(excess / dollars(1)) / 100
    reduction = truncate_cents(rate * line_37)
    if line_38_int is None and line_38_dec is None:
        reduction = truncate_cents(rate * line_37)

    raw_credit = line_35 - reduction
    zero = dollars(0)
    if raw_credit <= zero:
        return no_value(
            evidence=[
                form_quote,
                complete_quote,
                no_phaseout_one_quote,
                no_phaseout_both_quote,
                line_37_quote,
                line_38_quote,
                phaseout_quote,
                rate_inst_quote,
                line_39_inst_quote,
            ]
        )
    if raw_credit < dollars(1):
        return value(
            dollars(1),
            evidence=[
                form_quote,
                complete_quote,
                no_phaseout_one_quote,
                no_phaseout_both_quote,
                line_37_quote,
                line_38_quote,
                phaseout_quote,
                rate_inst_quote,
                line_39_inst_quote,
            ],
        )
    return value(
        round_dollars(raw_credit),
        evidence=[
            form_quote,
            complete_quote,
            no_phaseout_one_quote,
            no_phaseout_both_quote,
            line_37_quote,
            line_38_quote,
            phaseout_quote,
            rate_inst_quote,
            line_39_inst_quote,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_11",
    type="text",
    mode="calculated",
    provides="part_year_fytc_ca_exemption_credit_percentage_integer",
)
def part_year_fytc_ca_exemption_credit_percentage_integer(context):
    form_quote = embedded(
        "40 CA exemption credit percentage from Form 540NR, line 38. See instructions"
    )
    credit_allowed = field(context, "ca.source_documents.2025_3514.page_4.field_10", type="money")
    if credit_allowed is None or credit_allowed <= dollars(0):
        return no_value(evidence=[form_quote])
    digit_quote = embedded(
        "Part 10 . Part-Year Resident Foster Youth Tax  Credit  Line 40 . California exemption credit percentage from Form 540 N R, line 38 . If more than 1, enter 1.0000 . See instructions. Enter one digit before decimal point."
    )
    step11_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0031",
        "If you \ufb01le Form 540NR, enter your California exemption credit percentage from\nForm 540NR, line 38 on form FTB 3514, line 40. However, if you completed\nWorksheet 4, enter the California exemption credit percentage from Worksheet 4,\nline 10 on form FTB 3514, line 40.",
    )
    ws4_intro = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "Complete this worksheet only if you are a part-year resident with negative total\ntaxable income and you entered zero on Form 540NR, line 19.",
    )
    ws4_l1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "1. Enter the amount from Form 540NR, line 17. If a negative amount, enter as\nnegative.",
    )
    ws4_l2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "2. Enter the amount from Form 540NR, line 18.",
    )
    ws4_l3 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "3. Total Taxable Income. Subtract line 2 from line 1. Enter the negative result\nhere.",
    )
    ws4_l4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "4. Enter the amount from Schedule CA (540NR), Part IV, line 1. If a negative\namount, enter as negative.",
    )
    ws4_l5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "5. Enter the amount from Schedule CA (540NR), Part IV, line 4.",
    )
    ws4_l6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "6. California Taxable Income. Subtract line 5 from line 4. If a negative amount,\nenter as negative.",
    )
    ws4_l7 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "7. Subtract line 6 from line 3. If a negative amount, enter as negative.",
    )
    ws4_l8 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "8. Enter the amount from line 3 as a positive amount.",
    )
    ws4_l9 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "9. Divide line 7 by line 8. Enter amount as a decimal.",
    )
    ws4_l10 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "10. California Exemption Credit Percentage. Subtract line 9 from 1.000. If more\nthan 1, enter 1.000. If less than zero, enter 0. Enter the result as a decimal here\nand on form FTB 3514, line 21, line 29, or line 40.",
    )

    pct_int = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.integer",
        type="text",
    )
    if pct_int is not None and pct_int != "":
        return value(pct_int, evidence=[form_quote, digit_quote, step11_src])

    ws4_line_1 = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    ws4_line_2 = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
    )
    form540nr_line_19 = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if ws4_line_1 is None or ws4_line_2 is None:
        return no_value(evidence=[form_quote, step11_src, ws4_intro])

    ws4_line_3 = ws4_line_1 - ws4_line_2
    if ws4_line_3 > dollars(0):
        return no_value(
            evidence=[form_quote, step11_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )
    if form540nr_line_19 is not None and form540nr_line_19 != dollars(0):
        return no_value(
            evidence=[form_quote, step11_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )

    ws4_line_4 = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    ws4_line_5 = semantic_value(
        context,
        "ca_itemized_or_standard_deductions",
        type="money",
        blank="zero",
    )
    if ws4_line_4 is None:
        return no_value(
            evidence=[form_quote, step11_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3, ws4_l4]
        )

    if ws4_line_3 == dollars(0):
        ws4_line_10 = min(1, max(0, ws4_line_4 / ws4_line_1)) if ws4_line_1 > dollars(0) else 1
    else:
        ws4_line_6 = ws4_line_4 - ws4_line_5
        ws4_line_7 = ws4_line_3 - ws4_line_6
        ws4_line_8 = -ws4_line_3
        ws4_line_9 = ws4_line_7 / ws4_line_8
        ws4_line_10 = min(1, max(0, 1 - ws4_line_9))

    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded_scaled = round_dollars(dollars(1) * (ws4_line_10 * ten_thousand))
    scaled_int = whole_number(rounded_scaled / dollars(1))
    integer_part = digit(scaled_int, 1, 5)

    return value(
        integer_part,
        evidence=[
            form_quote,
            digit_quote,
            step11_src,
            ws4_intro,
            ws4_l1,
            ws4_l2,
            ws4_l3,
            ws4_l4,
            ws4_l5,
            ws4_l6,
            ws4_l7,
            ws4_l8,
            ws4_l9,
            ws4_l10,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_12",
    type="text",
    mode="calculated",
    provides="part_year_fytc_ca_exemption_credit_percentage_decimal",
)
def part_year_fytc_ca_exemption_credit_percentage_decimal(context):
    form_quote = embedded(
        "40 CA exemption credit percentage from Form 540NR, line 38. See instructions"
    )
    credit_allowed = field(context, "ca.source_documents.2025_3514.page_4.field_10", type="money")
    if credit_allowed is None or credit_allowed <= dollars(0):
        return no_value(evidence=[form_quote])
    digit_quote = embedded("Line 40 . Enter 4 digits after decimal point.")
    step11_src = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0031",
        "If you \ufb01le Form 540NR, enter your California exemption credit percentage from\nForm 540NR, line 38 on form FTB 3514, line 40. However, if you completed\nWorksheet 4, enter the California exemption credit percentage from Worksheet 4,\nline 10 on form FTB 3514, line 40.",
    )
    ws4_intro = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "Complete this worksheet only if you are a part-year resident with negative total\ntaxable income and you entered zero on Form 540NR, line 19.",
    )
    ws4_l1 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "1. Enter the amount from Form 540NR, line 17. If a negative amount, enter as\nnegative.",
    )
    ws4_l2 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "2. Enter the amount from Form 540NR, line 18.",
    )
    ws4_l3 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "3. Total Taxable Income. Subtract line 2 from line 1. Enter the negative result\nhere.",
    )
    ws4_l4 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "4. Enter the amount from Schedule CA (540NR), Part IV, line 1. If a negative\namount, enter as negative.",
    )
    ws4_l5 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "5. Enter the amount from Schedule CA (540NR), Part IV, line 4.",
    )
    ws4_l6 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "6. California Taxable Income. Subtract line 5 from line 4. If a negative amount,\nenter as negative.",
    )
    ws4_l7 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "7. Subtract line 6 from line 3. If a negative amount, enter as negative.",
    )
    ws4_l8 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "8. Enter the amount from line 3 as a positive amount.",
    )
    ws4_l9 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "9. Divide line 7 by line 8. Enter amount as a decimal.",
    )
    ws4_l10 = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0026",
        "10. California Exemption Credit Percentage. Subtract line 9 from 1.000. If more\nthan 1, enter 1.000. If less than zero, enter 0. Enter the result as a decimal here\nand on form FTB 3514, line 21, line 29, or line 40.",
    )

    pct_dec = semantic_value(
        context,
        "ca.form540nr.ca_exemption_credit_percentage.decimal",
        type="text",
    )
    if pct_dec is not None and pct_dec != "":
        return value(pct_dec, evidence=[form_quote, digit_quote, step11_src])

    ws4_line_1 = semantic_value(
        context,
        "ca.form540nr.adjusted_gross_income_all_sources",
        type="money",
    )
    ws4_line_2 = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
    )
    form540nr_line_19 = semantic_value(
        context,
        "ca.form540nr.total_taxable_income",
        type="money",
    )
    if ws4_line_1 is None or ws4_line_2 is None:
        return no_value(evidence=[form_quote, step11_src, ws4_intro])

    ws4_line_3 = ws4_line_1 - ws4_line_2
    if ws4_line_3 > dollars(0):
        return no_value(
            evidence=[form_quote, step11_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )
    if form540nr_line_19 is not None and form540nr_line_19 != dollars(0):
        return no_value(
            evidence=[form_quote, step11_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3]
        )

    ws4_line_4 = semantic_value(
        context,
        "adjusted_gross_income_ca_amount",
        type="money",
    )
    ws4_line_5 = semantic_value(
        context,
        "ca_itemized_or_standard_deductions",
        type="money",
        blank="zero",
    )
    if ws4_line_4 is None:
        return no_value(
            evidence=[form_quote, step11_src, ws4_intro, ws4_l1, ws4_l2, ws4_l3, ws4_l4]
        )

    if ws4_line_3 == dollars(0):
        ws4_line_10 = min(1, max(0, ws4_line_4 / ws4_line_1)) if ws4_line_1 > dollars(0) else 1
    else:
        ws4_line_6 = ws4_line_4 - ws4_line_5
        ws4_line_7 = ws4_line_3 - ws4_line_6
        ws4_line_8 = -ws4_line_3
        ws4_line_9 = ws4_line_7 / ws4_line_8
        ws4_line_10 = min(1, max(0, 1 - ws4_line_9))

    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded_scaled = round_dollars(dollars(1) * (ws4_line_10 * ten_thousand))
    scaled_int = whole_number(rounded_scaled / dollars(1))
    decimal_part = (
        digit(scaled_int, 2, 5)
        + digit(scaled_int, 3, 5)
        + digit(scaled_int, 4, 5)
        + digit(scaled_int, 5, 5)
    )

    return value(
        decimal_part,
        evidence=[
            form_quote,
            digit_quote,
            step11_src,
            ws4_intro,
            ws4_l1,
            ws4_l2,
            ws4_l3,
            ws4_l4,
            ws4_l5,
            ws4_l6,
            ws4_l7,
            ws4_l8,
            ws4_l9,
            ws4_l10,
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3514.page_4.field_13",
    type="money",
    mode="calculated",
    provides="part_year_resident_foster_youth_tax_credit",
)
def part_year_resident_foster_youth_tax_credit(context):
    form_quote = embedded(
        "41 Part-year resident FYTC. Multiply line 39 by line 40. This amount should also be entered on"
    )
    inst_quote = instruction(
        "ca.source_documents.2025_california_earned_income_tax_credit_booklet_ftb_ca_gov.section_0031",
        "Multiply line 39 by line 40 and enter the result on form FTB 3514, line 41.",
    )
    line_39 = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_10",
        type="money",
    )
    pct_int = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_11",
        type="text",
    )
    pct_dec = field(
        context,
        "ca.source_documents.2025_3514.page_4.field_12",
        type="text",
    )
    if line_39 is None:
        return no_value(evidence=[form_quote, inst_quote])
    if (pct_int is None or pct_int == "") and (pct_dec is None or pct_dec == ""):
        return no_value(evidence=[form_quote, inst_quote])

    ten = 0
    for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
        ten = ten + 1

    int_val = 0
    if pct_int is not None and pct_int != "":
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_int == d:
                int_val = idx
            idx = idx + 1

    d1_str = "0"
    d1_val = 0
    d2_str = "0"
    d2_val = 0
    d3_str = "0"
    d3_val = 0
    d4_val = 0
    if pct_dec is not None and pct_dec != "":
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= d:
                d1_str = d
                d1_val = idx
            idx = idx + 1
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= d1_str + d:
                d2_str = d
                d2_val = idx
            idx = idx + 1
        prefix2 = d1_str + d2_str
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= prefix2 + d:
                d3_str = d
                d3_val = idx
            idx = idx + 1
        prefix3 = prefix2 + d3_str
        idx = 0
        for d in ("0", "1", "2", "3", "4", "5", "6", "7", "8", "9"):
            if pct_dec >= prefix3 + d:
                d4_val = idx
            idx = idx + 1

    dec_int = (((d1_val * ten) + d2_val) * ten + d3_val) * ten + d4_val
    ten_thousand = ten * ten * ten * ten
    scaled_pct = int_val * ten_thousand + dec_int
    result = round_dollars((line_39 * scaled_pct) / ten_thousand)
    return value(result, evidence=[form_quote, inst_quote])
