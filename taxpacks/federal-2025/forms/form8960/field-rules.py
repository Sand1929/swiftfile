@field_rule(
    target="federal.source_documents.f8960.page_1.field_1",
    type="text",
    mode="user_entry"
)
def name_shown_on_return(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on your tax return"
    )
    return value(val, evidence=[embedded("Name(s) shown on your tax return")])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_2",
    type="text",
    mode="user_entry"
)
def ssn_or_ein(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number or EIN"
    )
    return value(val, evidence=[embedded("Your social security number or EIN")])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_3",
    type="boolean",
    mode="user_entry"
)
def section_6013_g_election_checkbox(context):
    val = fact(
        context,
        "section_6013_g_election",
        type="boolean",
        label="Section 6013(g) election (see instructions)"
    )
    return value(val, evidence=[embedded("Section 6013(g) election (see instructions)")])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_4",
    type="boolean",
    mode="user_entry"
)
def section_6013_h_election_checkbox(context):
    val = fact(
        context,
        "section_6013_h_election",
        type="boolean",
        label="Section 6013(h) election (see instructions)"
    )
    return value(val, evidence=[embedded("Section 6013(h) election (see instructions)")])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_5",
    type="boolean",
    mode="user_entry"
)
def reg_1_1411_10_g_election_checkbox(context):
    val = fact(
        context,
        "regulations_section_1_1411_10_g_election",
        type="boolean",
        label="Regulations section 1.1411-10(g) election (see instructions)"
    )
    return value(val, evidence=[embedded("Regulations section 1.1411-10(g) election (see instructions)")])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_6",
    type="money",
    mode="copied"
)
def niit_line_1_taxable_interest(context):
    # Form 8960 Line 1 instructions: enter Form 1040, line 2b (Schedule B line 4 if attached, else taxable_interest).
    amount = semantic_value(context, "taxable_interest_amount", type="money")
    if amount is None:
        amount = fact(
            context,
            "taxable_interest",
            type="money",
            label="Taxable interest",
            description="Total taxable interest income from Form 1040, line 2b when Schedule B is not attached.",
        )
    if amount is None:
        amount = dollars(0)
    source = instruction("federal.source_documents.i8960.section_0024", "Enter the amount of taxable interest received.")
    return value(amount, evidence=[embedded("Taxable interest (see instructions)"), source])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_7",
    type="money",
    mode="copied"
)
def niit_line_2_ordinary_dividends(context):
    # Form 8960 Line 2 instructions: enter Form 1040, line 3b (Schedule B line 6 if attached, else ordinary_dividends).
    amount = semantic_value(context, "total_ordinary_dividends_amount", type="money")
    if amount is None:
        amount = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Ordinary dividends",
            description="Total ordinary dividends from Form 1040, line 3b when Schedule B is not attached.",
        )
    if amount is None:
        amount = dollars(0)
    source = instruction("federal.source_documents.i8960.section_0025", "Enter the amount of ordinary dividends received.")
    return value(amount, evidence=[embedded("Ordinary dividends (see instructions)"), source])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_8",
    type="money",
    mode="user_entry"
)
def niit_line_3_annuities(context):
    amount = fact(
        context,
        "annuities_amount",
        type="money",
        label="Annuities (see instructions)",
        description="Gross income from annuities subject to NIIT, such as the Form 1099-R box 2a taxable amount when code D is shown in box 7; exclude annuities from qualified plans, 403(b), IRAs, Roth IRAs, and 457(b) plans."
    )
    return value(amount, evidence=[
        embedded("Annuities (see instructions)"),
        instruction("federal.source_documents.i8960.section_0026", "Enter the gross income from all annuities, except annuities\npaid from the following."),
    ])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_9",
    type="money",
    mode="calculated",
    provides="rental_real_estate_royalties_partnerships_s_corporations_trusts_amount"
)
def niit_line_4a_rental_business_income(context):
    schedule_c = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
    schedule_e = semantic_value(context, "total_supplemental_income_or_loss", type="money", blank="zero")
    schedule_f = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
    total = schedule_c + schedule_e + schedule_f
    return value(total, evidence=[
        embedded("businesses, etc. (see instructions)"),
        instruction("federal.source_documents.i8960.section_0027", "Enter the following amount from your properly completed\nreturn."),
        instruction("federal.source_documents.i8960.section_0027", "Schedule 1 (Form 1040), line 3."),
        instruction("federal.source_documents.i8960.section_0027", "Schedule 1 (Form 1040), line 5."),
        instruction("federal.source_documents.i8960.section_0027", "Schedule 1 (Form 1040), line 6."),
        instruction("federal.source_documents.i8960.section_0002", "Line 4a of Form 8960 includes total\nincome reported on Schedules C, E, and F (Form 1040)\nthat is potentially subject to NIIT."),
    ])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_10",
    type="money",
    mode="user_entry"
)
def niit_line_4b_non_section_1411_adjustment(context):
    amount = fact(
        context,
        "adjustment_non_section_1411_trade_business_amount",
        type="money",
        label="Adjustment for non-section 1411 trade or business income or loss",
        description="Net adjustment to line 4a for income or loss excluded from net investment income (for example, nonpassive trade or business income, or income subject to self-employment tax). Enter net gains as a negative amount and net losses as a positive amount."
    )
    return value(amount, evidence=[
        embedded("section 1411 trade or business (see instructions)"),
        instruction("federal.source_documents.i8960.section_0028", "Use line 4b to adjust the amounts included on line 4a, for\ngains and losses that are excluded from the calculation of\nNII."),
    ])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_11",
    type="money",
    mode="calculated",
    provides="rental_and_business_income_combined_amount"
)
def niit_line_4c_combined(context):
    line_4a = field(context, "federal.source_documents.f8960.page_1.field_9", type="money", blank="zero")
    line_4b = field(context, "federal.source_documents.f8960.page_1.field_10", type="money", blank="zero")
    return value(line_4a + line_4b, evidence=[embedded("c Combine lines 4a and 4b")])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_12",
    type="money",
    mode="calculated",
    provides="net_gain_loss_disposition_property_amount"
)
def niit_line_5a_net_gain_loss_disposition(context):
    capital = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
    ordinary = fact(
        context,
        "other_gains_or_losses",
        type="money",
        label="Other gains or (losses)",
        description="Other gains or (losses) reported on Schedule 1 (Form 1040), line 4, from Form 4797 or Form 4684. Enter a loss as a negative amount."
    )
    if ordinary is None:
        ordinary = dollars(0)
    total = capital + ordinary
    return value(total, evidence=[
        embedded("Net gain or loss from disposition of property (see instructions)"),
        instruction("federal.source_documents.i8960.section_0030", "Calculate and enter the amount of net gain or loss from\nthe disposition of property by combining the following\namounts from your properly completed return."),
        instruction("federal.source_documents.i8960.section_0030", "Form 1040 or 1040-SR, line 7a, and Schedule 1 (Form\n1040), line 4."),
        instruction("federal.source_documents.i8960.section_0032", "Beginning net gains and losses"),
    ])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_13",
    type="money",
    mode="user_entry"
)
def niit_line_5b_property_not_subject_to_niit(context):
    amount = fact(
        context,
        "adjustment_property_not_subject_to_net_investment_income_tax_amount",
        type="money",
        label="Gains or losses on line 5a excluded from net investment income",
        description="Net gain or loss included on line 5a that is excluded from NII (for example, property held in a non-section 1411 trade or business, NUA in employer securities, capital loss carryforward adjustments). Enter excluded gains as a negative number and excluded losses as a positive number."
    )
    return value(amount, evidence=[
        embedded("investment income tax (see instructions)"),
        instruction("federal.source_documents.i8960.section_0031", "Use line 5b to adjust the amounts included on line 5a for\ngains and losses that are excluded from the calculation of\nNII."),
    ])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_14",
    type="money",
    mode="user_entry"
)
def niit_line_5c_partnership_s_corp_adjustment(context):
    amount = fact(
        context,
        "adjustment_partnership_interest_s_corporation_stock_amount",
        type="money",
        label="Adjustment from disposition of partnership interest or S corporation stock",
        description="Amount from line 3(d) of the Lines 5a-5d Net Gains and Losses Worksheet: the adjustment to gain or loss on dispositions of partnership interests or S corporation stock under Proposed Regulations section 1.1411-7."
    )
    return value(amount, evidence=[
        embedded("c Adjustment from disposition of partnership interest or S corporation stock (see"),
        instruction("federal.source_documents.i8960.section_0034", "Enter the amount from the worksheet for lines 5a–5d,\nline 3d."),
    ])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_15",
    type="money",
    mode="calculated",
    provides="net_gain_loss_disposition_property_combined_amount"
)
def niit_line_5d_combined(context):
    line_5a = field(context, "federal.source_documents.f8960.page_1.field_12", type="money", blank="zero")
    line_5b = field(context, "federal.source_documents.f8960.page_1.field_13", type="money", blank="zero")
    line_5c = field(context, "federal.source_documents.f8960.page_1.field_14", type="money", blank="zero")
    return value(line_5a + line_5b + line_5c, evidence=[
        embedded("d Combine lines 5a through 5c"),
        instruction("federal.source_documents.i8960.section_0032", "Add lines 1, 2(j), and 3(d)"),
    ])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_16",
    type="money",
    mode="user_entry"
)
def adjustments_investment_income_cfc_pfic(context):
    val = fact(
        context,
        "adjustments_investment_income_cfc_pfic_amount",
        type="money",
        label="Adjustments to investment income for certain CFCs and PFICs (see instructions)"
    )
    return value(
        val,
        evidence=[
            embedded("6 Adjustments to investment income for certain CFCs and PFICs (see instructions)")
        ]
    )


@field_rule(
    target="federal.source_documents.f8960.page_1.field_17",
    type="money",
    mode="user_entry"
)
def other_modifications_investment_income(context):
    val = fact(
        context,
        "other_modifications_investment_income_amount",
        type="money",
        label="Other modifications to investment income (see instructions)"
    )
    return value(
        val,
        evidence=[
            embedded("7 Other modifications to investment income (see instructions)")
        ]
    )


@field_rule(
    target="federal.source_documents.f8960.page_1.field_18",
    type="money",
    mode="calculated",
    provides="total_investment_income_amount"
)
def total_investment_income_amount(context):
    line_1 = field(context, "federal.source_documents.f8960.page_1.field_6", type="money", blank="zero")
    line_2 = field(context, "federal.source_documents.f8960.page_1.field_7", type="money", blank="zero")
    line_3 = field(context, "federal.source_documents.f8960.page_1.field_8", type="money", blank="zero")
    line_4c = field(context, "federal.source_documents.f8960.page_1.field_11", type="money", blank="zero")
    line_5d = field(context, "federal.source_documents.f8960.page_1.field_15", type="money", blank="zero")
    line_6 = field(context, "federal.source_documents.f8960.page_1.field_16", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f8960.page_1.field_17", type="money", blank="zero")
    return value(
        line_1 + line_2 + line_3 + line_4c + line_5d + line_6 + line_7,
        evidence=[
            embedded("8 Total investment income. Combine lines 1, 2, 3, 4c, 5d, 6, and 7")
        ]
    )

@field_rule(
    target="federal.source_documents.f8960.page_1.field_19",
    type="money",
    mode="calculated",
    provides="investment_interest_expenses_amount",
)
def investment_interest_expenses(context):
    ev = [embedded("9a Investment interest expenses (see instructions)")]
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    if agi is not None:
        itemized = semantic_value(context, "total_itemized_deductions", type="money")
        line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
        if itemized is not None and line_12e is not None and itemized == line_12e:
            inv_int = fact(
                context,
                "investment_interest",
                type="money",
                label="Investment interest. Attach Form 4952 if required",
            )
            return value(inv_int if inv_int is not None else dollars(0), evidence=ev)
        return value(dollars(0), evidence=ev)
    val = fact(
        context,
        "estate_trust_investment_interest_form_4952_line_8",
        type="money",
        label="Investment interest expenses from Form 4952, line 8 (estates and trusts)",
    )
    if val is None:
        return no_value(evidence=ev)
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f8960.page_1.field_20",
    type="money",
    mode="user_entry",
)
def state_local_and_foreign_income_tax(context):
    entity = choice(
        context,
        "niit_entity_type",
        label="Filer entity type",
        options={"individual": "Individual", "estate_or_trust": "Estate or trust"},
    )
    if entity != "estate_or_trust":
        line_12e = semantic_value(context, "standard_deduction_or_itemized_deductions", type="money")
        itemized = semantic_value(context, "total_itemized_deductions", type="money")
        if line_12e is not None and (itemized is None or itemized != line_12e):
            return value(
                dollars(0),
                evidence=[embedded("b State, local, and foreign income tax (see instructions)")],
            )
    val = fact(
        context,
        "state_local_foreign_income_tax_amount",
        type="money",
        label="State, local, and foreign income tax (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("b State, local, and foreign income tax (see instructions)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8960.page_1.field_21",
    type="money",
    mode="user_entry",
)
def miscellaneous_investment_expenses(context):
    val = fact(
        context,
        "miscellaneous_investment_expenses_amount",
        type="money",
        label="Miscellaneous investment expenses (see instructions)",
    )
    return value(
        val,
        evidence=[
            embedded("c Miscellaneous investment expenses (see instructions)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8960.page_1.field_22",
    type="money",
    mode="calculated",
    provides="total_investment_expenses_amount",
)
def total_investment_expenses(context):
    line_9a = field(
        context,
        "federal.source_documents.f8960.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_9b = field(
        context,
        "federal.source_documents.f8960.page_1.field_20",
        type="money",
        blank="zero",
    )
    line_9c = field(
        context,
        "federal.source_documents.f8960.page_1.field_21",
        type="money",
        blank="zero",
    )
    return value(
        line_9a + line_9b + line_9c,
        evidence=[embedded("d Add lines 9a, 9b, and 9c")],
    )


@field_rule(
    target="federal.source_documents.f8960.page_1.field_23",
    type="money",
    mode="user_entry",
)
def additional_modifications_deductions(context):
    val = fact(
        context,
        "additional_modifications_deductions_amount",
        type="money",
        label="Additional modifications (see instructions)",
    )
    return value(
        val,
        evidence=[embedded("10 Additional modifications (see instructions)")],
    )

@field_rule(target='federal.source_documents.f8960.page_1.field_24', type='money', mode='calculated', provides='total_deductions_and_modifications_amount')
def total_deductions_and_modifications(context):
    line_9d = field(context, 'federal.source_documents.f8960.page_1.field_22', type='money', blank='zero')
    line_10 = field(context, 'federal.source_documents.f8960.page_1.field_23', type='money', blank='zero')
    return value(line_9d + line_10, evidence=[embedded('11 Total deductions and modifications. Add lines 9d and 10')])

@field_rule(target='federal.source_documents.f8960.page_1.field_25', type='money', mode='calculated', provides='net_investment_income_amount')
def net_investment_income(context):
    line_8 = field(context, 'federal.source_documents.f8960.page_1.field_18', type='money', blank='zero')
    line_11 = field(context, 'federal.source_documents.f8960.page_1.field_24', type='money', blank='zero')
    result = line_8 - line_11
    evidence = [embedded('12 Net investment income. Subtract Part II, line 11, from Part I, line 8. Individuals, complete lines 13–17.'), embedded('Estates and trusts, complete lines 18a–21. If zero or less, enter -0-')]
    if result <= dollars(0):
        return value(dollars(0), evidence=[embedded('12 Net investment income. Subtract Part II, line 11, from Part I, line 8. Individuals, complete lines 13–17.'), embedded('Estates and trusts, complete lines 18a–21. If zero or less, enter -0-')])
    return value(result, evidence=[embedded('12 Net investment income. Subtract Part II, line 11, from Part I, line 8. Individuals, complete lines 13–17.'), embedded('Estates and trusts, complete lines 18a–21. If zero or less, enter -0-')])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_26",
    type="money",
    mode="calculated",
    provides="modified_adjusted_gross_income_amount",
)
def niit_line_13_modified_adjusted_gross_income(context):
    form_text = embedded("Modified adjusted gross income (see instructions)")
    ws_line_1 = instruction("federal.source_documents.i8960.section_0051", "Enter your adjusted gross income")
    ws_line_2c = instruction("federal.source_documents.i8960.section_0051", "Combine lines 2(a) and 2(b)")
    ws_line_3 = instruction("federal.source_documents.i8960.section_0051", "Adjustments for certain CFCs and certain PFICs")
    ws_line_4 = instruction("federal.source_documents.i8960.section_0051", "Enter the sum of line 1, line 2(c), and line 3. (Enter this amount on Form 8960,")
    sec_911 = instruction(
        "federal.source_documents.i8960.section_0048",
        "you must increase\nyour AGI by the excess of the amount excluded from\nincome under section 911(a)(1) over the amount of any\ndeductions (taken into account in computing AGI) or\nexclusions disallowed under section 911(d)(6)",
    )

    # Worksheet line 1: AGI from Form 1040/1040-SR
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    if agi is None:
        return no_value(evidence=[form_text, ws_line_1])

    # Worksheet line 2(a): foreign earned income exclusion (Form 2555, line 42)
    feie = fact(
        context,
        "form_2555_line_42_foreign_earned_income_exclusion",
        type="money",
        label="Foreign earned income exclusion (Form 2555, line 42)",
        description="Amount from line 42 of your Form 2555. Enter 0 if you don't file Form 2555.",
    )
    if feie is None:
        feie = dollars(0)

    # Worksheet line 2(b): deductions on Form 2555 line 44 allocable to the exclusion (shown in parentheses)
    feie_deductions = fact(
        context,
        "form_2555_line_44_deductions_allocable_to_exclusion",
        type="money",
        label="Deductions on Form 2555, line 44, allocable to your foreign earned income exclusion",
        description="Enter as a positive amount from your Form 2555, line 44. Enter 0 if none.",
    )
    if feie_deductions is None:
        feie_deductions = dollars(0)

    # Worksheet line 2(c)
    line_2c = max(dollars(0), feie - feie_deductions)

    # Worksheet line 3: CFC/PFIC adjustments (including Schedule K-1 box 14 code H)
    cfc_pfic = fact(
        context,
        "niit_magi_cfc_pfic_adjustments_amount",
        type="money",
        label="MAGI adjustments for certain CFCs and PFICs",
        description="Net increase (positive) or decrease (negative) to AGI under Regulations section 1.1411-10(e)(1) for CFCs and PFICs, including any Schedule K-1 (Form 1041) box 14, code H MAGI adjustment. Enter 0 if none.",
    )
    if cfc_pfic is None:
        cfc_pfic = dollars(0)

    # Worksheet line 4
    magi = agi + line_2c + cfc_pfic
    return value(magi, evidence=[form_text, ws_line_1, ws_line_2c, sec_911, ws_line_3, ws_line_4])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_27",
    type="money",
    mode="calculated",
    provides="threshold_based_on_filing_status_amount",
)
def niit_line_14_threshold_based_on_filing_status(context):
    form_text = embedded("14 Threshold based on filing status (see instructions)")
    basis = instruction(
        "federal.source_documents.i8960.section_0049",
        "The threshold amount is based on your filing status.",
    )
    nra_rule = instruction(
        "federal.source_documents.i8960.section_0052",
        "Note that if you made a\nsection 6013(g) or 6013(h) election to file jointly with your\nNRA spouse, but don’t also elect to apply the joint return\nelection for NIIT purposes, then, for NIIT purposes, you’ll\nfile as married filing separately and need to use the\napplicable threshold amount.",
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
        },
    )
    if status is None:
        return no_value(evidence=[form_text, basis])

    key = None
    if status == "married_filing_jointly":
        key = "Married filing jointly"
        nra_spouse = fact(
            context,
            "treat_nonresident_alien_spouse_as_us_resident_indicator",
            type="boolean",
            label="Are you treating a nonresident alien or dual-status alien spouse as a U.S. resident for the entire tax year?",
        )
        election_g = field(context, "federal.source_documents.f8960.page_1.field_3", type="boolean")
        election_h = field(context, "federal.source_documents.f8960.page_1.field_4", type="boolean")
        niit_joint_elected = (election_g == True) or (election_h == True)
        if nra_spouse == True and not niit_joint_elected:
            key = "Married filing separately"
    elif status == "qualifying_surviving_spouse":
        key = "Qualifying surviving spouse"
    elif status == "married_filing_separately":
        key = "Married filing separately"
    elif status == "single" or status == "head_of_household":
        key = "Single or Head of household"

    if key is None:
        return no_value(evidence=[form_text, basis])

    threshold = lookup(
        context,
        "federal.form8960.threshold_by_filing_status",
        keys=[key],
        type="money",
        column="threshold_amount",
    )
    if threshold is None:
        return no_value(evidence=[form_text, basis])
    return value(threshold, evidence=[form_text, basis, nra_rule])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_28",
    type="money",
    mode="calculated",
    provides="modified_agi_excess_over_threshold_amount",
)
def niit_line_15_magi_excess_over_threshold(context):
    src = embedded("15 Subtract line 14 from line 13. If zero or less, enter -0-")
    line_13 = field(context, "federal.source_documents.f8960.page_1.field_26", type="money")
    line_14 = field(context, "federal.source_documents.f8960.page_1.field_27", type="money")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[src])
    result = line_13 - line_14
    if result <= dollars(0):
        return value(dollars(0), evidence=[src])
    return value(result, evidence=[src])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_29",
    type="money",
    mode="calculated",
    provides="smaller_of_net_investment_income_or_modified_agi_excess_amount",
)
def niit_line_16_smaller_of_nii_or_excess(context):
    src = embedded("Enter the smaller of line 12 or line 15")
    line_12 = field(context, "federal.source_documents.f8960.page_1.field_25", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f8960.page_1.field_28", type="money")
    if line_15 is None:
        return no_value(evidence=[src])
    return value(min(line_12, line_15), evidence=[src])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_30",
    type="money",
    mode="calculated",
    provides="net_investment_income_tax_individuals_amount",
)
def niit_line_17_tax_for_individuals(context):
    src = embedded("Net investment income tax for individuals. Multiply line 16 by 3.8% (0.038). Enter here and")
    dest = instruction(
        "federal.source_documents.i8960.section_0053",
        "Form 1040 or 1040-SR filers: Include this amount on\nSchedule 2 (Form 1040), line 12.",
    )
    line_16 = field(context, "federal.source_documents.f8960.page_1.field_29", type="money")
    if line_16 is None:
        return no_value(evidence=[src, dest])
    return value(round_cents(line_16 * 0.038), evidence=[src, dest])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_31",
    type="money",
    mode="copied",
)
def niit_line_18a_net_investment_income_copy(context):
    src = embedded("Net investment income (line 12 above)")
    entity = choice(
        context,
        "niit_entity_type",
        label="Entity type for Net Investment Income Tax",
        options={"individual": "Individual", "estate_or_trust": "Estate or trust"},
    )
    if entity != "estate_or_trust" and (
        entity == "individual"
        or semantic_value(context, "adjusted_gross_income", type="money") is not None
    ):
        return no_value(evidence=[src])
    amount = field(context, "federal.source_documents.f8960.page_1.field_25", type="money")
    if amount is None:
        return no_value(evidence=[src])
    return value(amount, evidence=[src])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_32",
    type="money",
    mode="user_entry",
)
def niit_line_18b_distribution_and_charitable_deductions(context):
    ev = [
        embedded("Deductions for distributions of net investment income and charitable"),
        instruction(
            "federal.source_documents.i8960.section_0055",
            "Report the amount of NII\ndistributed to beneficiaries of the estate or trust and the\namount of NII allocated to distributions to charity under\nsection 642(c).",
        ),
    ]
    entity = choice(
        context,
        "niit_entity_type",
        label="Entity type for Net Investment Income Tax",
        options={"individual": "Individual", "estate_or_trust": "Estate or trust"},
    )
    if entity != "estate_or_trust" and (
        entity == "individual"
        or semantic_value(context, "adjusted_gross_income", type="money") is not None
    ):
        return no_value(evidence=ev)
    amount = fact(
        context,
        "deductions_for_distributions_charitable_deductions_amount",
        type="money",
        label="Deductions for distributions of net investment income and charitable deductions (see instructions)",
        description="Estates and trusts: NII included in distributions to beneficiaries deductible under section 651 or 661, plus NII allocated to charitable distributions under section 642(c) (or section 170 for the S portion of an ESBT).",
    )
    return value(amount, evidence=ev)


@field_rule(
    target="federal.source_documents.f8960.page_1.field_33",
    type="money",
    mode="calculated",
    provides="undistributed_net_investment_income_amount",
)
def niit_line_18c_undistributed_net_investment_income(context):
    src = embedded("Undistributed net investment income. Subtract line 18b from line 18a (see")
    src2 = embedded("instructions). If zero or less, enter -0-")
    inst = instruction(
        "federal.source_documents.i8960.section_0056",
        "Don’t enter a negative number. If negative, enter zero.",
    )
    line_18a = field(context, "federal.source_documents.f8960.page_1.field_31", type="money")
    line_18b = field(context, "federal.source_documents.f8960.page_1.field_32", type="money", blank="zero")
    if line_18a is None:
        return no_value(evidence=[src, src2, inst])
    result = line_18a - line_18b
    if result <= dollars(0):
        return value(dollars(0), evidence=[src, src2, inst])
    return value(result, evidence=[src, src2, inst])

@field_rule(
    target="federal.source_documents.f8960.page_1.field_34",
    type="money",
    mode="user_entry",
)
def niit_line_19a_estates_trusts_agi(context):
    ev = [
        embedded("Adjusted gross income (see instructions)"),
        instruction(
            "federal.source_documents.i8960.section_0057",
            "If the estate or trust doesn’t own an interest in a CFC or\nPFIC, enter its AGI for regular income tax purposes.",
        ),
    ]
    entity = choice(
        context,
        "niit_entity_type",
        label="Entity type for Net Investment Income Tax",
        options={"individual": "Individual", "estate_or_trust": "Estate or trust"},
    )
    if entity != "estate_or_trust" and (
        entity == "individual"
        or semantic_value(context, "adjusted_gross_income", type="money") is not None
    ):
        return no_value(evidence=ev)
    amount = fact(
        context,
        "estates_trusts_adjusted_gross_income_amount",
        type="money",
        label="Estate or trust adjusted gross income (see instructions)",
        description="Estates and trusts only: AGI for regular income tax purposes (section 67(e)). Adjust for CFC/PFIC interests, and for an ESBT add the S portion's net income or loss.",
    )
    return value(amount, evidence=ev)


@field_rule(
    target="federal.source_documents.f8960.page_1.field_35",
    type="money",
    mode="calculated",
    provides="highest_tax_bracket_estates_trusts_threshold_amount",
)
def niit_line_19b_highest_bracket_threshold(context):
    form_text = embedded("Highest tax bracket for estates and trusts for the year (see instructions)")
    threshold_src = instruction(
        "federal.source_documents.i8960.section_0009",
        "The threshold amount for the 2025 tax year is $15,650",
    )
    qft_src = instruction(
        "federal.source_documents.i8960.section_0009",
        "Multiply the number of beneficiary contracts that\nhave NII in excess of the threshold amount by the\nthreshold amount for the year and enter that amount on\nline 19b.",
    )
    line_19a = field(context, "federal.source_documents.f8960.page_1.field_34", type="money")
    if line_19a is None:
        return no_value(evidence=[form_text, threshold_src])
    threshold = dollars(15650)
    is_qft = fact(
        context,
        "qualified_funeral_trust_indicator",
        type="boolean",
        label="Is this a qualified funeral trust (Form 1041-QFT)?",
    )
    if is_qft == True:
        count = fact(
            context,
            "qft_beneficiary_contracts_over_threshold_count",
            type="whole_number",
            label="Number of QFT beneficiary contracts with net investment income over the threshold",
        )
        if count is None:
            return no_value(evidence=[form_text, threshold_src, qft_src])
        return value(threshold * count, evidence=[form_text, threshold_src, qft_src])
    return value(threshold, evidence=[form_text, threshold_src])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_36",
    type="money",
    mode="calculated",
    provides="estates_trusts_agi_excess_over_threshold_amount",
)
def niit_line_19c_agi_excess(context):
    src = embedded("Subtract line 19b from line 19a. If zero or less, enter -0-")
    line_19a = field(context, "federal.source_documents.f8960.page_1.field_34", type="money")
    line_19b = field(context, "federal.source_documents.f8960.page_1.field_35", type="money")
    if line_19a is None or line_19b is None:
        return no_value(evidence=[src])
    result = line_19a - line_19b
    if result <= dollars(0):
        return value(dollars(0), evidence=[src])
    return value(result, evidence=[src])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_37",
    type="money",
    mode="calculated",
    provides="estates_trusts_smaller_of_undistributed_nii_or_excess_agi_amount",
)
def niit_line_20_smaller_of_18c_or_19c(context):
    src = embedded("Enter the smaller of line 18c or line 19c")
    line_18c = field(context, "federal.source_documents.f8960.page_1.field_33", type="money")
    line_19c = field(context, "federal.source_documents.f8960.page_1.field_36", type="money")
    if line_18c is None or line_19c is None:
        return no_value(evidence=[src])
    return value(min(line_18c, line_19c), evidence=[src])


@field_rule(
    target="federal.source_documents.f8960.page_1.field_38",
    type="money",
    mode="calculated",
    provides="net_investment_income_tax_estates_trusts_amount",
)
def niit_line_21_tax_estates_trusts(context):
    src = embedded("Net investment income tax for estates and trusts. Multiply line 20 by 3.8% (0.038). Enter here and")
    dest = instruction(
        "federal.source_documents.i8960.section_0059",
        "Form 1041 filers: Include this amount on Form 1041,\nSchedule G, line 5, and see the instructions there.",
    )
    line_20 = field(context, "federal.source_documents.f8960.page_1.field_37", type="money")
    if line_20 is None:
        return no_value(evidence=[src, dest])
    return value(round_cents(line_20 * 0.038), evidence=[src, dest])
