@field_rule(target="federal.source_documents.f1040s8.page_1.field_1", type="text", mode="copied")
def name_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name of person with self-employment income (as shown on Form 1040, 1040-SR, 1040-SS, or 1040-NR)")
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(target="federal.source_documents.f1040s8.page_1.field_2", type="text", mode="copied")
def your_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(target="federal.source_documents.f1040s8.page_1.field_3", type="money", mode="copied")
def adjusted_gross_income_line_1(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    return value(agi, evidence=[embedded("Enter the amount from line 11a of your Form 1040, 1040-SR, or 1040-NR")])

@field_rule(target="federal.source_documents.f1040s8.page_1.field_4", type="money", mode="user_entry")
def excluded_puerto_rico_income(context):
    income = fact(
        context,
        "excluded_puerto_rico_income",
        type="money",
        label="Enter income from Puerto Rico that you excluded",
    )
    return value(income, evidence=[embedded("Enter income from Puerto Rico that you excluded")])


@field_rule(target="federal.source_documents.f1040s8.page_1.field_5", type="money", mode="user_entry")
def foreign_earned_income_and_housing_exclusion(context):
    amount = fact(
        context,
        "foreign_earned_income_and_housing_exclusion",
        type="money",
        label="Enter the amounts from lines 45 and 50 of your Form 2555",
    )
    return value(amount, evidence=[embedded("Enter the amounts from lines 45 and 50 of your Form 2555")])


@field_rule(target="federal.source_documents.f1040s8.page_1.field_6", type="money", mode="user_entry")
def american_samoa_income_exclusion(context):
    amount = fact(
        context,
        "american_samoa_income_exclusion",
        type="money",
        label="Enter the amount from line 15 of your Form 4563",
    )
    return value(amount, evidence=[embedded("Enter the amount from line 15 of your Form 4563")])


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_7",
    type="money",
    mode="calculated",
    provides="total_excluded_income_modifications",
)
def total_excluded_income_modifications(context):
    line_2a = field(context, "federal.source_documents.f1040s8.page_1.field_4", type="money", blank="zero")
    line_2b = field(context, "federal.source_documents.f1040s8.page_1.field_5", type="money", blank="zero")
    line_2c = field(context, "federal.source_documents.f1040s8.page_1.field_6", type="money", blank="zero")
    return value(line_2a + line_2b + line_2c, evidence=[embedded("Add lines 2a through 2c")])


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_8",
    type="money",
    mode="calculated",
    provides="modified_adjusted_gross_income",
)
def modified_adjusted_gross_income(context):
    line_1 = field(context, "federal.source_documents.f1040s8.page_1.field_3", type="money")
    line_2d = field(context, "federal.source_documents.f1040s8.page_1.field_7", type="money", blank="zero")
    if line_1 is None:
        return no_value(evidence=[embedded("Add lines 1 and 2d")])
    return value(line_1 + line_2d, evidence=[embedded("Add lines 1 and 2d")])

@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_9",
    type="whole_number",
    mode="user_entry",
)
def qualifying_children_under_17_count(context):
    count = fact(
        context,
        "qualifying_children_under_17_count",
        type="whole_number",
        label="Number of qualifying children under age 17 with the required social security number",
    )
    # OBBBA TY2025 (P.L. 119-21 §70104): taxpayer (or at least one spouse on MFJ)
    # must have a work-eligible SSN issued by the return due date to claim CTC/ACTC.
    filer_has_ssn = fact(
        context,
        "taxpayer_or_spouse_has_valid_ssn_for_ctc",
        type="boolean",
        label="Do you (or your spouse if filing jointly) have a social security number valid for employment issued before the return due date?",
    )
    if filer_has_ssn is False:
        return value(
            0,
            evidence=[
                embedded("Number of qualifying children under age 17 with the required social security number")
            ],
        )
    return value(
        count,
        evidence=[
            embedded("Number of qualifying children under age 17 with the required social security number")
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_10",
    type="money",
    mode="calculated",
    provides="qualifying_children_credit_initial_amount",
)
def qualifying_children_credit_initial_amount(context):
    line_4 = field(context, "federal.source_documents.f1040s8.page_1.field_9", type="whole_number")
    if line_4 is None:
        return no_value(evidence=[embedded("Multiply line 4 by $2,200")])
    return value(line_4 * dollars(2200), evidence=[embedded("Multiply line 4 by $2,200")])


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_11",
    type="whole_number",
    mode="user_entry",
)
def other_dependents_count(context):
    count = fact(
        context,
        "other_dependents_count",
        type="whole_number",
        label="Number of other dependents, including any qualifying children who are not under age 17 or who do not have the required social security number",
    )
    return value(
        count,
        evidence=[
            embedded("17 or who do not have the required social security number")
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_12",
    type="money",
    mode="calculated",
    provides="other_dependents_credit_initial_amount",
)
def other_dependents_credit_initial_amount(context):
    line_6 = field(context, "federal.source_documents.f1040s8.page_1.field_11", type="whole_number")
    if line_6 is None:
        return no_value(evidence=[embedded("Multiply line 6 by $500")])
    return value(line_6 * dollars(500), evidence=[embedded("Multiply line 6 by $500")])


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_13",
    type="money",
    mode="calculated",
    provides="total_child_and_other_dependents_credit_initial_amount",
)
def total_child_and_other_dependents_credit_initial_amount(context):
    line_5 = field(context, "federal.source_documents.f1040s8.page_1.field_10", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040s8.page_1.field_12", type="money", blank="zero")
    return value(line_5 + line_7, evidence=[embedded("Add lines 5 and 7")])

@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_14",
    type="money",
    mode="calculated",
    provides="child_tax_credit_phaseout_threshold",
)
def child_tax_credit_phaseout_threshold(context):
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
        return no_value(
            evidence=[
                embedded("Enter the amount shown below for your filing status.")
            ]
        )
    if status == "married_filing_jointly":
        return value(
            dollars(400000),
            evidence=[embedded("• Married filing jointly—$400,000")],
        )
    return value(
        dollars(200000),
        evidence=[embedded("• All other filing statuses—$200,000")],
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_15",
    type="money",
    mode="calculated",
    provides="child_tax_credit_phaseout_excess_rounded",
)
def child_tax_credit_phaseout_excess_rounded(context):
    line_3 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_8",
        type="money",
    )
    line_9 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_14",
        type="money",
    )
    if line_3 is None or line_9 is None:
        return no_value(evidence=[embedded("Subtract line 9 from line 3.")])
    diff = line_3 - line_9
    if diff <= dollars(0):
        return value(
            dollars(0),
            evidence=[embedded("• If zero or less, enter -0-.")],
        )
    thousand = dollars(1000)
    remainder = diff % thousand
    if remainder == dollars(0):
        result = diff
    else:
        result = diff + (thousand - remainder)
    return value(
        result,
        evidence=[
            embedded("Subtract line 9 from line 3."),
            embedded("• If more than zero and not a multiple of $1,000, enter the next multiple of $1,000. For"),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_16",
    type="money",
    mode="calculated",
    provides="child_tax_credit_phaseout_reduction_amount",
)
def child_tax_credit_phaseout_reduction_amount(context):
    line_10 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_15",
        type="money",
    )
    if line_10 is None:
        return no_value(
            evidence=[embedded("Multiply line 10 by 5% (0.05)")]
        )
    return value(
        round_cents(line_10 * 0.05),
        evidence=[embedded("Multiply line 10 by 5% (0.05)")],
    )

@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_17",
    type="money",
    mode="calculated",
    provides="child_tax_credit_tentative_amount",
)
def child_tax_credit_tentative_amount(context):
    line_8 = field(context, "federal.source_documents.f1040s8.page_1.field_13", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040s8.page_1.field_16", type="money", blank="zero")
    if line_8 > line_11:
        return value(
            line_8 - line_11,
            evidence=[
                embedded("Is the amount on line 8 more than the amount on line 11?"),
                embedded("Yes. Subtract line 11 from line 8. Enter the result."),
            ],
        )
    return no_value(
        evidence=[
            embedded("No. Stop here. You cannot take the child tax credit, credit for other dependents, or additional child tax credit."),
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_18",
    type="boolean",
    mode="calculated",
    provides="line_8_not_more_than_line_11",
)
def line_8_not_more_than_line_11(context):
    line_8 = field(context, "federal.source_documents.f1040s8.page_1.field_13", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040s8.page_1.field_16", type="money", blank="zero")
    return value(
        boolean(line_8 <= line_11),
        evidence=[
            embedded("Is the amount on line 8 more than the amount on line 11?"),
            embedded("No. Stop here. You cannot take the child tax credit, credit for other dependents, or additional child tax credit."),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_19",
    type="boolean",
    mode="calculated",
    provides="line_8_more_than_line_11",
)
def line_8_more_than_line_11(context):
    line_8 = field(context, "federal.source_documents.f1040s8.page_1.field_13", type="money", blank="zero")
    line_11 = field(context, "federal.source_documents.f1040s8.page_1.field_16", type="money", blank="zero")
    return value(
        boolean(line_8 > line_11),
        evidence=[
            embedded("Is the amount on line 8 more than the amount on line 11?"),
            embedded("Yes. Subtract line 11 from line 8. Enter the result."),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_20",
    type="money",
    mode="calculated",
    provides="credit_limit_worksheet_a_amount",
)
def credit_limit_worksheet_a_amount(context):
    cite_line1 = instruction("federal.source_documents.i1040s8.section_0015", "Enter the amount from line 18 of your Form 1040, 1040–SR, or 1040–NR.")
    cite_line2 = instruction("federal.source_documents.i1040s8.section_0015", "Add the following amounts (if applicable) from:")
    cite_line3 = instruction("federal.source_documents.i1040s8.section_0015", "Subtract line 2 from line 1.")
    cite_cond = instruction("federal.source_documents.i1040s8.section_0015", "Complete Credit Limit Worksheet B only if you meet all the following.")
    cite_line4 = instruction("federal.source_documents.i1040s8.section_0015", "If you are not completing Credit Limit Worksheet B, enter -0-; otherwise, enter the amount")
    cite_line5 = instruction("federal.source_documents.i1040s8.section_0015", "Subtract line 4 from line 3. Enter here and on Schedule 8812, line 13.")
    cite_b15 = instruction("federal.source_documents.i1040s8.section_0016", "Enter this amount on")
    cite_form = embedded("Enter the amount from Credit Limit Worksheet A")

    # Check line 12 first
    line_12 = field(context, "federal.source_documents.f1040s8.page_1.field_17", type="money")
    if line_12 is None:
        return no_value(evidence=[cite_form])

    # Worksheet A line 1
    line_1 = semantic_value(context, "tax_before_credits", type="money")
    if line_1 is None:
        return no_value(evidence=[cite_line1, cite_form])

    # Worksheet A line 2: Schedule 3 lines 1, 2, 3, 4, 5b, 6d, 6f, 6l, 6m
    s3_1 = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    s3_2 = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    s3_3 = semantic_value(context, "nonrefundable_education_credits", type="money", blank="zero")
    s3_4 = semantic_value(context, "saver_credit", type="money", blank="zero")
    s3_5b = semantic_value(context, "energy_efficient_home_improvement_credit", type="money", blank="zero")
    s3_6d = semantic_value(context, "credit_for_elderly_or_disabled", type="money", blank="zero")
    s3_6f = fact(
        context,
        "clean_vehicle_credit",
        type="money",
        label="Clean vehicle credit",
        description="Clean vehicle credit from Form 8936 (Schedule 3, line 6f).",
    )
    if s3_6f is None:
        s3_6f = dollars(0)
    s3_6l = semantic_value(context, "negative_form_8978_adjustment_credit", type="money", blank="zero")
    s3_6m = fact(
        context,
        "previously_owned_clean_vehicles_credit",
        type="money",
        label="Credit for previously owned clean vehicles",
        description="Credit for previously owned clean vehicles from Form 8936 (Schedule 3, line 6m).",
    )
    if s3_6m is None:
        s3_6m = dollars(0)
    line_2 = s3_1 + s3_2 + s3_3 + s3_4 + s3_5b + s3_6d + s3_6f + s3_6l + s3_6m

    # Worksheet A line 3
    line_3 = line_1 - line_2

    # Worksheet B applicability
    adoption = fact(
        context,
        "adoption_credit",
        type="money",
        label="Adoption credit",
        description="Adoption credit from Form 8839 (Schedule 3, line 6c).",
    )
    if adoption is None:
        adoption = dollars(0)
    mortgage = fact(
        context,
        "mortgage_interest_credit",
        type="money",
        label="Mortgage interest credit",
        description="Mortgage interest credit from Form 8396 (Schedule 3, line 6g).",
    )
    if mortgage is None:
        mortgage = dollars(0)
    dc_homebuyer = fact(
        context,
        "district_of_columbia_first_time_homebuyer_credit",
        type="money",
        label="District of Columbia first-time homebuyer credit",
        description="DC first-time homebuyer credit from Form 8859 (Schedule 3, line 6h).",
    )
    if dc_homebuyer is None:
        dc_homebuyer = dollars(0)
    # Tentative Form 5695 Part I credit (line 13), before the tax-liability limitation
    residential_clean = semantic_value(context, "residential_clean_energy_credit_total", type="money", blank="zero")

    claiming_listed_credit = (
        adoption > dollars(0)
        or mortgage > dollars(0)
        or dc_homebuyer > dollars(0)
        or residential_clean > dollars(0)
    )
    sch8812_line_4 = field(context, "federal.source_documents.f1040s8.page_1.field_9", type="whole_number", blank="zero")

    complete_b = False
    if claiming_listed_credit and sch8812_line_4 > 0:
        line_2b = field(context, "federal.source_documents.f1040s8.page_1.field_5", type="money", blank="zero")
        if line_2b <= dollars(0):
            filing_2555 = fact(
                context,
                "filing_form_2555_indicator",
                type="boolean",
                label="Are you filing Form 2555 (foreign earned income)?",
            )
            if not filing_2555:
                complete_b = True

    if not complete_b:
        return value(
            max(line_3, dollars(0)),
            evidence=[cite_line1, cite_line2, cite_line3, cite_cond, cite_line4, cite_line5, cite_form],
        )

    # Credit Limit Worksheet B lines 1-14 computed inline (never read Part II fields to avoid cycle)
    wb_1 = line_12
    wb_2 = sch8812_line_4 * dollars(1700)
    ei_1a = semantic_value(context, "total_earned_income", type="money", blank="zero")
    ei_1b = fact(context, "nontaxable_combat_pay", type="money", label="Nontaxable combat pay (see instructions)") or dollars(0)
    stat_emp = fact(context, "statutory_employee", type="boolean", label="1 Check the box if this income was reported to you on Form W-2 and the “Statutory employee” box on that form was checked")
    ei_2a = dollars(0)
    if stat_emp is True:
        ei_2a = fact(context, "gross_receipts_or_sales", type="money", label="1 Gross receipts or sales") or dollars(0)
    se_nf = semantic_value(context, "net_nonfarm_profit_loss", type="money")
    if se_nf is not None:
        ei_2b = se_nf
    else:
        k1_nf_wb = fact(context, "nonfarm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Nonfarm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A") or dollars(0)
        sc_wb = dollars(0) if stat_emp is True else semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
        ei_2b = sc_wb + k1_nf_wb
    se_fm = semantic_value(context, "net_farm_profit_loss", type="money")
    if se_fm is not None:
        ei_2c = se_fm
    else:
        k1_fm_wb = fact(context, "farm_partnership_se_earnings_k1_box_14_code_a", type="money", label="Farm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A") or dollars(0)
        ei_2c = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero") + k1_fm_wb
    ei_2d = semantic_value(context, "farm_optional_method_net_earnings", type="money")
    if ei_2d is not None and ei_2d > dollars(0) and ei_2c > dollars(0):
        ei_2e = min(ei_2c, ei_2d)
    else:
        ei_2e = ei_2c
    ei_3 = ei_1a + ei_1b + ei_2a + ei_2b + ei_2e
    if ei_3 <= dollars(0):
        wb_3 = dollars(0)
    else:
        waiver_wb = fact(context, "nontaxable_medicaid_waiver_payments", type="money", label="Nontaxable amount of Medicaid waiver payments included on Form 1040, line 1a or 1d (subtracted)") or dollars(0)
        ei_4 = dollars(0)
        if waiver_wb > dollars(0):
            inc_w = election(context, "actc_include_medicaid_waiver_in_earned_income", label="Include nontaxable Medicaid waiver payments in earned income for the additional child tax credit?")
            if inc_w is not True:
                ei_4 = waiver_wb
        ei_5 = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
        wb_3 = max(dollars(0), ei_3 - ei_4 - ei_5)
    wb_4 = max(wb_3 - dollars(2500), dollars(0))
    wb_5 = round_cents(wb_4 * 0.15)
    need_wb_7_11 = False
    if wb_2 >= dollars(5100) and wb_5 < wb_1:
        need_wb_7_11 = True
    elif wb_2 < dollars(5100) and wb_5 < wb_1:
        pr_res_wb = fact(context, "bona_fide_resident_of_puerto_rico", type="boolean", label="Were you a bona fide resident of Puerto Rico in 2025?")
        if pr_res_wb is True:
            need_wb_7_11 = True
    if need_wb_7_11:
        w2_ss = fact(context, "w2_box_4_social_security_tax_withheld", type="money", label="Withheld social security tax (Form W-2, box 4, or PR Form 499R-2/W-2PR, box 21)") or dollars(0)
        w2_med = fact(context, "w2_box_6_medicare_tax_withheld", type="money", label="Withheld Medicare tax (Form W-2, box 6, or PR Form 499R-2/W-2PR, box 23)") or dollars(0)
        f8959_7 = semantic_value(context, "additional_medicare_tax_on_wages", type="money", blank="zero")
        f8959_22 = semantic_value(context, "additional_medicare_tax_withholding_on_wages", type="money", blank="zero")
        f8959_13 = semantic_value(context, "additional_medicare_tax_on_se_income", type="money", blank="zero")
        f8959_17 = semantic_value(context, "additional_medicare_tax_on_rrta_compensation", type="money", blank="zero")
        amt_ws_6 = w2_ss + w2_med + f8959_7 - f8959_22
        amt_ws_7 = round_cents(f8959_13 * 0.5)
        has_rrta = fact(context, "has_tier_1_rrta_taxes", type="boolean", label="Did you have any Tier 1 RRTA taxes (Form W-2 box 14 or Form CT-2)?")
        amt_ws_11 = f8959_17
        amt_ws_15 = dollars(0)
        if has_rrta:
            rrta_t1 = fact(context, "w2_box_14_tier_1_rrta_tax", type="money", label="Tier 1 RRTA tax withheld (Form W-2, box 14)") or dollars(0)
            rrta_med = fact(context, "w2_box_14_rrta_medicare_tax", type="money", label="Tier 1 RRTA Medicare tax withheld (Form W-2, box 14)") or dollars(0)
            rrta_rep_amt = fact(context, "form_8959_line_17_employee_representative_portion", type="money", label="Employee representative portion of Form 8959, line 17") or dollars(0)
            ct2_1 = fact(context, "forms_ct2_line_1_tier_1_tax", type="money", label="Forms CT-2, line 1 (Tier 1 employee representative tax)") or dollars(0)
            ct2_2 = fact(context, "forms_ct2_line_2_medicare_tax", type="money", label="Forms CT-2, line 2 (Tier 1 employee representative Medicare tax)") or dollars(0)
            amt_ws_11 = rrta_t1 + rrta_med + max(dollars(0), f8959_17 - rrta_rep_amt)
            amt_ws_15 = round_cents((ct2_1 + ct2_2 + rrta_rep_amt) * 0.5)
        wb_7 = amt_ws_6 + amt_ws_7 + amt_ws_11 + amt_ws_15
        wb_8 = (
            semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
            + semantic_value(context, "total_additional_social_security_medicare_tax", type="money", blank="zero")
            + (fact(context, "uncollected_social_security_medicare_rrta_tax_w2", type="money", label="Uncollected social security and Medicare or RRTA tax on tips or group-term life insurance from Form W-2, box 12") or dollars(0))
        )
        wb_9 = wb_7 + wb_8
        wb_10 = (
            semantic_value(context, "earned_income_credit", type="money", blank="zero")
            + (fact(context, "excess_social_security_and_tier_1_rrta_tax_withheld", type="money", label="Excess social security and tier 1 RRTA tax withheld") or dollars(0))
        )
        wb_11 = max(dollars(0), wb_9 - wb_10)
    else:
        wb_11 = dollars(0)
    wb_12 = max(wb_5, wb_11)
    wb_13 = min(wb_2, wb_12)
    wb_14 = max(wb_1 - wb_13, dollars(0))

    # Worksheet B line 15: Form 5695 Part I tax-liability-limited credit + adoption + mortgage + DC homebuyer
    limited_residential_clean = min(
        residential_clean,
        max(line_3 - adoption - mortgage - dc_homebuyer - wb_14, dollars(0)),
    )
    line_4 = limited_residential_clean + adoption + mortgage + dc_homebuyer
    return value(
        max(line_3 - line_4, dollars(0)),
        evidence=[cite_line1, cite_line2, cite_line3, cite_cond, cite_line4, cite_b15, cite_line5, cite_form],
    )

@field_rule(
    target="federal.source_documents.f1040s8.page_1.field_21",
    type="money",
    mode="calculated",
    provides="child_tax_credit_and_credit_for_other_dependents",
)
def child_tax_credit_and_credit_for_other_dependents(context):
    line_12 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_17",
        type="money",
    )
    line_13 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_20",
        type="money",
    )
    cite = embedded(
        "Enter the smaller of line 12 or line 13. This is your child tax credit and credit for other dependents"
    )
    if line_12 is None or line_13 is None:
        return no_value(evidence=[cite])
    return value(min(line_12, line_13), evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_1",
    type="text",
    mode="informational",
)
def reserved_for_future_use_line_15(context):
    return None


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_2",
    type="money",
    mode="calculated",
    provides="child_tax_credit_remaining_amount",
)
def child_tax_credit_remaining_amount(context):
    line_12 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_17",
        type="money",
    )
    line_14 = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_21",
        type="money",
    )
    cite = embedded(
        "Subtract line 14 from line 12. If zero, stop here; you cannot take the additional child tax credit"
    )
    if line_12 is None or line_14 is None:
        return no_value(evidence=[cite])
    diff = line_12 - line_14
    if diff <= dollars(0):
        return value(dollars(0), evidence=[cite])
    line_2b = field(context, "federal.source_documents.f1040s8.page_1.field_5", type="money", blank="zero")
    if line_2b > dollars(0):
        return no_value(evidence=[cite])
    filing_2555 = fact(
        context,
        "filing_form_2555_indicator",
        type="boolean",
        label="Are you filing Form 2555 (foreign earned income)?",
    )
    if filing_2555 is True:
        return no_value(evidence=[cite])
    return value(diff, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_3",
    type="whole_number",
    mode="copied",
)
def qualifying_children_under_17_count_line_16b(context):
    cite = embedded(
        "Number of qualifying children under age 17 with the required social security number:"
    )
    line_16a = field(context, "federal.source_documents.f1040s8.page_2.field_2", type="money")
    if line_16a is None or line_16a <= dollars(0):
        return no_value(evidence=[cite])
    count = field(
        context,
        "federal.source_documents.f1040s8.page_1.field_9",
        type="whole_number",
    )
    if count is None:
        return no_value(evidence=[cite])
    return value(
        count,
        evidence=[
            cite,
            embedded(
                "TIP: The number of children you use for this line is the same as the number of children you used for line 4."
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_4",
    type="money",
    mode="calculated",
    provides="qualifying_children_additional_credit_maximum",
)
def qualifying_children_additional_credit_maximum(context):
    cite_stop = embedded(
        "Enter the result. If zero, stop here; you cannot claim the additional child tax credit"
    )
    line_16a = field(context, "federal.source_documents.f1040s8.page_2.field_2", type="money")
    if line_16a is None or line_16a <= dollars(0):
        return no_value(evidence=[cite_stop])
    line_16b_count = field(
        context,
        "federal.source_documents.f1040s8.page_2.field_3",
        type="whole_number",
    )
    if line_16b_count is None:
        return no_value(evidence=[cite_stop])
    return value(
        line_16b_count * dollars(1700),
        evidence=[
            embedded("x $1,700."),
            cite_stop,
        ],
    )

@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_5",
    type="money",
    mode="calculated",
    provides="additional_child_tax_credit_tentative_maximum",
)
def additional_child_tax_credit_tentative_maximum(context):
    line_16a = field(
        context,
        "federal.source_documents.f1040s8.page_2.field_2",
        type="money",
    )
    line_16b = field(
        context,
        "federal.source_documents.f1040s8.page_2.field_4",
        type="money",
    )
    cite = embedded("Enter the smaller of line 16a or line 16b")
    if line_16a is None or line_16a <= dollars(0) or line_16b is None or line_16b <= dollars(0):
        return no_value(evidence=[cite])
    return value(min(line_16a, line_16b), evidence=[cite])

@field_rule(target='federal.source_documents.f1040s8.page_2.field_6', type='money', mode='calculated', provides='earned_income_for_actc')
def earned_income_for_actc(context):
    form_cite = embedded('Earned income (see instructions)')
    chart_optional = instruction('federal.source_documents.i1040s8.section_0017', 'the amount figured using the Earned Income Worksheet next (even if')
    chart_not_eic = instruction('federal.source_documents.i1040s8.section_0017', 'the amount figured using the Earned Income Worksheet next.')
    line_16a = field(context, 'federal.source_documents.f1040s8.page_2.field_2', type='money')
    line_16b = field(context, 'federal.source_documents.f1040s8.page_2.field_4', type='money')
    if line_16a is None or line_16a <= dollars(0) or line_16b is None or line_16b <= dollars(0):
        return no_value(evidence=[form_cite])
    line_18b = field(context, 'federal.source_documents.f1040s8.page_2.field_7', type='money', blank='zero')
    optional_total = semantic_value(context, 'self_employment_income_optional_methods_total', type='money', blank='zero')
    uses_optional = optional_total > dollars(0)
    eic = semantic_value(context, 'earned_income_credit', type='money', blank='zero')
    taking_eic = eic > dollars(0)
    if taking_eic and (not uses_optional):
        line_1z = semantic_value(context, 'total_earned_income', type='money', blank='zero')
        waiver_eic = fact(context, 'nontaxable_medicaid_waiver_payments', type='money', label='Nontaxable amount of Medicaid waiver payments included on Form 1040, line 1a or 1d (subtracted)') or dollars(0)
        if waiver_eic > dollars(0):
            inc_w_eic = election(context, 'eic_include_medicaid_waiver_in_earned_income', label='Include nontaxable Medicaid waiver payments in earned income for the EIC?')
            if inc_w_eic is True:
                waiver_eic = dollars(0)
        church = fact(context, 'church_employee_income', type='money', label='Church employee income from Form W-2') or dollars(0)
        church_filer = church >= dollars(108.28)
        base_wages = line_1z - waiver_eic + line_18b
        if church_filer:
            base_wages = base_wages - church
        clergy_ind = fact(context, 'clergy_filing_schedule_se_indicator', type='boolean', label='Are you a member of the clergy filing Schedule SE?')
        if clergy_ind is True:
            clergy_w2 = fact(context, 'clergy_wages_also_on_schedule_se', type='money', label='Amount of line 1z also reported on Schedule SE, line 2') or dollars(0)
            base_wages = base_wages - clergy_w2
        statutory = fact(context, 'statutory_employee', type='boolean', label='1 Check the box if this income was reported to you on Form W-2 and the “Statutory employee” box on that form was checked')
        stat_amt = dollars(0)
        if statutory is True:
            stat_amt = fact(context, 'gross_receipts_or_sales', type='money', label='1 Gross receipts or sales') or dollars(0)
        se_tax = semantic_value(context, 'self_employment_tax', type='money')
        if se_tax is not None and se_tax > dollars(0):
            se_pre = semantic_value(context, 'net_earnings_from_self_employment_before_adjustments', type='money', blank='zero')
            se_ded = semantic_value(context, 'deductible_part_of_self_employment_tax', type='money', blank='zero')
            se_net = se_pre + (church if church_filer else dollars(0)) - se_ded
        else:
            sc_net = dollars(0) if statutory is True else semantic_value(context, 'net_profit_or_loss', type='money', blank='zero')
            sf_net = semantic_value(context, 'net_farm_profit_or_loss', type='money', blank='zero')
            se_net = sc_net + sf_net
        clergy_sub = dollars(0)
        if clergy_ind is True:
            clergy_sub = fact(context, 'actc_clergy_housing_and_meals_value', type='money', label="Clergy: rental value or nontaxable housing allowance, plus value of meals and lodging furnished for employer's convenience", description='Enter 0 if you were not a member of the clergy.') or dollars(0)
        return value(max(dollars(0), base_wages + stat_amt + se_net - clergy_sub), evidence=[form_cite, instruction('federal.source_documents.i1040s8.section_0017', 'your earned income from Step 5 of the EIC instructions in your tax')])
    branch_cite = chart_not_eic
    if uses_optional:
        branch_cite = chart_optional
    line_1a = semantic_value(context, 'total_earned_income', type='money', blank='zero')
    line_1b = line_18b
    statutory = fact(context, 'statutory_employee', type='boolean', label='1 Check the box if this income was reported to you on Form W-2 and the “Statutory employee” box on that form was checked')
    line_2a = dollars(0)
    if statutory is True:
        receipts = fact(context, 'gross_receipts_or_sales', type='money', label='1 Gross receipts or sales')
        if receipts is not None:
            line_2a = receipts
    se_nonfarm = semantic_value(context, 'net_nonfarm_profit_loss', type='money')
    if se_nonfarm is not None:
        line_2b = se_nonfarm
    else:
        k1_nonfarm = fact(context, 'nonfarm_partnership_se_earnings_k1_box_14_code_a', type='money', label='Nonfarm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A') or dollars(0)
        sc_18a = dollars(0) if statutory is True else semantic_value(context, 'net_profit_or_loss', type='money', blank='zero')
        line_2b = sc_18a + k1_nonfarm
    se_farm = semantic_value(context, 'net_farm_profit_loss', type='money')
    if se_farm is not None:
        line_2c = se_farm
    else:
        k1_farm = fact(context, 'farm_partnership_se_earnings_k1_box_14_code_a', type='money', label='Farm partnership net earnings from self-employment, Schedule K-1 (Form 1065), box 14, code A') or dollars(0)
        line_2c = semantic_value(context, 'net_farm_profit_or_loss', type='money', blank='zero') + k1_farm
    line_2d = semantic_value(context, 'farm_optional_method_net_earnings', type='money')
    if line_2d is not None and line_2d > dollars(0):
        if line_2c > dollars(0):
            line_2e = min(line_2c, line_2d)
        else:
            line_2e = line_2c
    else:
        line_2e = line_2c
    line_3 = line_1a + line_1b + line_2a + line_2b + line_2e
    if line_3 <= dollars(0):
        return value(dollars(0), evidence=[form_cite, branch_cite, instruction('federal.source_documents.i1040s8.section_0018', 'a. Enter the amount from line 1z of Form 1040, 1040-SR, or 1040-NR'), instruction('federal.source_documents.i1040s8.section_0018', 'a. Enter any statutory employee income reported on line 1 of'), instruction('federal.source_documents.i1040s8.section_0018', 'b. Enter any net profit or (loss) from Schedule C, line 31, and Schedule K-1'), instruction('federal.source_documents.i1040s8.section_0018', 'c. Enter any net farm profit or (loss) from Schedule F, line 34, and from farm'), instruction('federal.source_documents.i1040s8.section_0018', 'e. If line 2c is a profit, enter the smaller of line 2c or line 2d. If line 2c is a'), instruction('federal.source_documents.i1040s8.section_0018', '3. Combine lines 1a, 1b, 2a, 2b, and 2e. If zero or less, stop. Do not complete the')])
    waiver = fact(context, 'nontaxable_medicaid_waiver_payments', type='money', label='Nontaxable amount of Medicaid waiver payments included on Form 1040, line 1a or 1d (subtracted)') or dollars(0)
    line_4 = dollars(0)
    if waiver > dollars(0):
        include_waiver = election(context, 'actc_include_medicaid_waiver_in_earned_income', label='Include nontaxable Medicaid waiver payments in earned income for the additional child tax credit?')
        if include_waiver is not True:
            line_4 = waiver
    line_5 = semantic_value(context, 'deductible_part_of_self_employment_tax', type='money', blank='zero')
    line_6 = line_4 + line_5
    line_7 = max(dollars(0), line_3 - line_6)
    return value(line_7, evidence=[form_cite, branch_cite, instruction('federal.source_documents.i1040s8.section_0018', 'a. Enter the amount from line 1z of Form 1040, 1040-SR, or 1040-NR'), instruction('federal.source_documents.i1040s8.section_0018', 'a. Enter any statutory employee income reported on line 1 of'), instruction('federal.source_documents.i1040s8.section_0018', 'b. Enter any net profit or (loss) from Schedule C, line 31, and Schedule K-1'), instruction('federal.source_documents.i1040s8.section_0018', 'c. Enter any net farm profit or (loss) from Schedule F, line 34, and from farm'), instruction('federal.source_documents.i1040s8.section_0018', 'e. If line 2c is a profit, enter the smaller of line 2c or line 2d. If line 2c is a'), instruction('federal.source_documents.i1040s8.section_0018', '3. Combine lines 1a, 1b, 2a, 2b, and 2e. If zero or less, stop. Do not complete the'), instruction('federal.source_documents.i1040s8.section_0018', '4. Enter the Medicaid waiver payment amounts excluded from income on'), instruction('federal.source_documents.i1040s8.section_0018', '5. Enter the amount from Schedule 1 (Form 1040), line 15'), instruction('federal.source_documents.i1040s8.section_0018', '6. Add lines 4 and 5'), instruction('federal.source_documents.i1040s8.section_0018', '7. Subtract line 6 from line 3')])

@field_rule(target='federal.source_documents.f1040s8.page_2.field_7', type='money', mode='user_entry')
def nontaxable_combat_pay_line_18b(context):
    amount = fact(context, 'nontaxable_combat_pay', type='money', label='Nontaxable combat pay (see instructions)', description='Total nontaxable combat pay you (and your spouse if filing jointly) received in 2025, shown in Form W-2, box 12, code Q.')
    return value(amount, evidence=[embedded('b Nontaxable combat pay (see instructions)'), instruction('federal.source_documents.i1040s8.section_0013', 'Enter on line 18b the total amount of nontaxable combat pay that')])

@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_8",
    type="boolean",
    mode="calculated",
    provides="line_18a_not_more_than_2500",
)
def line_18a_not_more_than_2500(context):
    line_18a = field(context, "federal.source_documents.f1040s8.page_2.field_6", type="money")
    cite_no = embedded("No. Leave line 19 blank and enter -0- on line 20.")
    cite_yes = embedded("Yes. Subtract $2,500 from the amount on line 18a. Enter the result")
    if line_18a is None:
        return no_value(evidence=[cite_no, cite_yes])
    return value(boolean(line_18a <= dollars(2500)), evidence=[cite_no, cite_yes])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_9",
    type="boolean",
    mode="calculated",
    provides="line_18a_more_than_2500",
)
def line_18a_more_than_2500(context):
    line_18a = field(context, "federal.source_documents.f1040s8.page_2.field_6", type="money")
    cite_yes = embedded("Yes. Subtract $2,500 from the amount on line 18a. Enter the result")
    if line_18a is None:
        return no_value(evidence=[cite_yes])
    return value(boolean(line_18a > dollars(2500)), evidence=[cite_yes])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_10",
    type="money",
    mode="calculated",
    provides="earned_income_excess_over_threshold",
)
def earned_income_excess_over_threshold(context):
    line_18a = field(context, "federal.source_documents.f1040s8.page_2.field_6", type="money")
    cite_yes = embedded("Yes. Subtract $2,500 from the amount on line 18a. Enter the result")
    cite_no = embedded("No. Leave line 19 blank and enter -0- on line 20.")
    if line_18a is None:
        return no_value(evidence=[cite_yes])
    if line_18a > dollars(2500):
        return value(line_18a - dollars(2500), evidence=[cite_yes])
    return no_value(evidence=[cite_no, cite_yes])

@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_11",
    type="money",
    mode="calculated",
    provides="additional_child_tax_credit_earned_income_percentage",
)
def additional_child_tax_credit_earned_income_percentage(context):
    line_18a = field(context, "federal.source_documents.f1040s8.page_2.field_6", type="money")
    cite = embedded("Multiply the amount on line 19 by 15% (0.15) and enter the result")
    cite_no = embedded("No. Leave line 19 blank and enter -0- on line 20.")
    if line_18a is None:
        return no_value(evidence=[cite])
    line_19 = field(context, "federal.source_documents.f1040s8.page_2.field_10", type="money", blank="zero")
    return value(round_cents(line_19 * 0.15), evidence=[cite, cite_no])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_12",
    type="boolean",
    mode="calculated",
    provides="line_16b_less_than_5100",
)
def line_16b_less_than_5100(context):
    cite_q = embedded("Next. On line 16b, is the amount $5,100 or more?")
    cite_no = embedded("No. If you are a bona fide resident of Puerto Rico, go to line 21.")
    line_16a = field(context, "federal.source_documents.f1040s8.page_2.field_2", type="money")
    line_16b = field(context, "federal.source_documents.f1040s8.page_2.field_4", type="money")
    if line_16a is None or line_16a <= dollars(0) or line_16b is None or line_16b <= dollars(0):
        return no_value(evidence=[cite_q, cite_no])
    return value(boolean(line_16b < dollars(5100)), evidence=[cite_q, cite_no])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_13",
    type="boolean",
    mode="calculated",
    provides="line_16b_5100_or_more",
)
def line_16b_5100_or_more(context):
    cite_q = embedded("Next. On line 16b, is the amount $5,100 or more?")
    cite_yes = embedded("Yes. If line 20 is equal to or more than line 17, skip Part II-B")
    line_16a = field(context, "federal.source_documents.f1040s8.page_2.field_2", type="money")
    line_16b = field(context, "federal.source_documents.f1040s8.page_2.field_4", type="money")
    if line_16a is None or line_16a <= dollars(0) or line_16b is None or line_16b <= dollars(0):
        return no_value(evidence=[cite_q, cite_yes])
    return value(boolean(line_16b >= dollars(5100)), evidence=[cite_q, cite_yes])


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_14",
    type="money",
    mode="calculated",
    provides="withheld_social_security_and_medicare_taxes",
)
def withheld_social_security_and_medicare_taxes(context):
    ev = [
        embedded("Withheld social security, Medicare, and Additional Medicare taxes from Form(s) W-2,"),
        instruction(
            "federal.source_documents.i1040s8.section_0014",
            "If you are completing Part II-B and your employer withheld or you paid Additional Medicare Tax or tier 1 RRTA tax, use the Additional Medicare Tax and RRTA Tax Worksheet, later, to figure the amount to enter on line 21.",
        ),
    ]
    line_17 = field(context, "federal.source_documents.f1040s8.page_2.field_5", type="money")
    line_16b = field(context, "federal.source_documents.f1040s8.page_2.field_4", type="money")
    if line_17 is None or line_17 <= dollars(0) or line_16b is None or line_16b <= dollars(0):
        return no_value(evidence=ev)
    line_20 = field(context, "federal.source_documents.f1040s8.page_2.field_11", type="money", blank="zero")
    if line_16b >= dollars(5100):
        if line_20 >= line_17:
            return no_value(evidence=ev)
    else:
        pr_res = fact(context, "bona_fide_resident_of_puerto_rico", type="boolean", label="Were you a bona fide resident of Puerto Rico in 2025?")
        if pr_res is not True:
            return no_value(evidence=ev)
    w2_ss = fact(context, "w2_box_4_social_security_tax_withheld", type="money", label="Withheld social security tax (Form W-2, box 4, or PR Form 499R-2/W-2PR, box 21)") or dollars(0)
    w2_med = fact(context, "w2_box_6_medicare_tax_withheld", type="money", label="Withheld Medicare tax (Form W-2, box 6, or PR Form 499R-2/W-2PR, box 23)") or dollars(0)
    f8959_7 = semantic_value(context, "additional_medicare_tax_on_wages", type="money", blank="zero")
    f8959_22 = semantic_value(context, "additional_medicare_tax_withholding_on_wages", type="money", blank="zero")
    f8959_13 = semantic_value(context, "additional_medicare_tax_on_se_income", type="money", blank="zero")
    f8959_17 = semantic_value(context, "additional_medicare_tax_on_rrta_compensation", type="money", blank="zero")
    ws_6 = w2_ss + w2_med + f8959_7 - f8959_22
    ws_7 = round_cents(f8959_13 * 0.5)
    has_rrta = fact(context, "has_tier_1_rrta_taxes", type="boolean", label="Did you have any Tier 1 RRTA taxes (Form W-2 box 14 or Form CT-2)?")
    ws_11 = f8959_17
    ws_15 = dollars(0)
    if has_rrta:
        rrta_t1 = fact(context, "w2_box_14_tier_1_rrta_tax", type="money", label="Tier 1 RRTA tax withheld (Form W-2, box 14)") or dollars(0)
        rrta_med = fact(context, "w2_box_14_rrta_medicare_tax", type="money", label="Tier 1 RRTA Medicare tax withheld (Form W-2, box 14)") or dollars(0)
        rrta_rep_amt = fact(context, "form_8959_line_17_employee_representative_portion", type="money", label="Employee representative portion of Form 8959, line 17") or dollars(0)
        ct2_1 = fact(context, "forms_ct2_line_1_tier_1_tax", type="money", label="Forms CT-2, line 1 (Tier 1 employee representative tax)") or dollars(0)
        ct2_2 = fact(context, "forms_ct2_line_2_medicare_tax", type="money", label="Forms CT-2, line 2 (Tier 1 employee representative Medicare tax)") or dollars(0)
        ws_11 = rrta_t1 + rrta_med + max(dollars(0), f8959_17 - rrta_rep_amt)
        ws_15 = round_cents((ct2_1 + ct2_2 + rrta_rep_amt) * 0.5)
    return value(ws_6 + ws_7 + ws_11 + ws_15, evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_15",
    type="money",
    mode="calculated",
    provides="total_social_security_and_medicare_taxes_from_schedules",
)
def total_social_security_and_medicare_taxes_from_schedules(context):
    ev = [
        embedded("Enter the total of the amounts from Schedule 1 (Form 1040), line 15; Schedule 2 (Form"),
        embedded("1040), line 5; Schedule 2 (Form 1040), line 6; and Schedule 2 (Form 1040), line 13 ."),
    ]
    line_21 = field(context, "federal.source_documents.f1040s8.page_2.field_14", type="money")
    if line_21 is None:
        return no_value(evidence=ev)
    sch1_line_15 = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
    sch2_line_7 = semantic_value(context, "total_additional_social_security_medicare_tax", type="money", blank="zero")
    f_line_13 = fact(
        context,
        "uncollected_social_security_medicare_rrta_tax_w2",
        type="money",
        label="Uncollected social security and Medicare or RRTA tax on tips or group-term life insurance from Form W-2, box 12",
    )
    sch2_line_13 = f_line_13 if f_line_13 is not None else dollars(0)
    return value(sch1_line_15 + sch2_line_7 + sch2_line_13, evidence=ev)

@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_16",
    type="money",
    mode="calculated",
    provides="total_social_security_and_medicare_taxes",
)
def total_social_security_and_medicare_taxes_line_23(context):
    ev = [embedded("Add lines 21 and 22")]
    line_21 = field(context, "federal.source_documents.f1040s8.page_2.field_14", type="money")
    if line_21 is None:
        return no_value(evidence=ev)
    line_22 = field(context, "federal.source_documents.f1040s8.page_2.field_15", type="money", blank="zero")
    return value(line_21 + line_22, evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_17",
    type="money",
    mode="calculated",
    provides="earned_income_credit_and_other_payments",
)
def earned_income_credit_and_other_payments_line_24(context):
    ev = [
        embedded("Enter the total of the amounts from Form 1040 or 1040-SR, line 27a,"),
        embedded("and Schedule 3 (Form 1040), line 11."),
    ]
    line_21 = field(context, "federal.source_documents.f1040s8.page_2.field_14", type="money")
    if line_21 is None:
        return no_value(evidence=ev)
    eic = semantic_value(context, "earned_income_credit", type="money", blank="zero")
    f_excess = fact(
        context,
        "excess_social_security_and_tier_1_rrta_tax_withheld",
        type="money",
        label="Excess social security and tier 1 RRTA tax withheld",
        description="Amount from Schedule 3 (Form 1040), line 11.",
    )
    sch3_line_11 = f_excess if f_excess is not None else dollars(0)
    return value(eic + sch3_line_11, evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_18",
    type="money",
    mode="calculated",
    provides="excess_social_security_and_medicare_taxes",
)
def excess_social_security_and_medicare_taxes_line_25(context):
    ev = [embedded("Subtract line 24 from line 23. If zero or less, enter -0-")]
    line_23 = field(context, "federal.source_documents.f1040s8.page_2.field_16", type="money")
    if line_23 is None:
        return no_value(evidence=ev)
    line_24 = field(context, "federal.source_documents.f1040s8.page_2.field_17", type="money", blank="zero")
    return value(max(dollars(0), line_23 - line_24), evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_19",
    type="money",
    mode="calculated",
    provides="additional_child_tax_credit_earned_income_or_excess_taxes",
)
def additional_child_tax_credit_larger_line_26(context):
    ev = [embedded("Enter the larger of line 20 or line 25")]
    line_25 = field(context, "federal.source_documents.f1040s8.page_2.field_18", type="money")
    if line_25 is None:
        return no_value(evidence=ev)
    line_20 = field(context, "federal.source_documents.f1040s8.page_2.field_11", type="money", blank="zero")
    return value(max(line_20, line_25), evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s8.page_2.field_20",
    type="money",
    mode="calculated",
    provides="additional_child_tax_credit",
)
def additional_child_tax_credit_line_27(context):
    cite_27 = embedded(
        "This is your additional child tax credit. Enter this amount on Form 1040, 1040-SR, or 1040-NR, line 28"
    )
    cite_q = embedded("Next. On line 16b, is the amount $5,100 or more?")
    cite_no = embedded("No. If you are a bona fide resident of Puerto Rico, go to line 21.")
    cite_yes = embedded("Yes. If line 20 is equal to or more than line 17, skip Part II-B")
    cite_26 = embedded("Next, enter the smaller of line 17 or line 26 on line 27.")
    line_16a = field(context, "federal.source_documents.f1040s8.page_2.field_2", type="money")
    line_16b = field(context, "federal.source_documents.f1040s8.page_2.field_4", type="money")
    line_17 = field(context, "federal.source_documents.f1040s8.page_2.field_5", type="money")
    if line_16a is None or line_16a <= dollars(0) or line_16b is None or line_16b <= dollars(0) or line_17 is None or line_17 <= dollars(0):
        return no_value(evidence=[cite_27])
    line_20 = field(context, "federal.source_documents.f1040s8.page_2.field_11", type="money", blank="zero")
    if line_16b < dollars(5100):
        pr_resident = fact(
            context,
            "bona_fide_resident_of_puerto_rico",
            type="boolean",
            label="Were you a bona fide resident of Puerto Rico in 2025?",
        )
        if pr_resident is not True:
            return value(min(line_17, line_20), evidence=[cite_q, cite_no, cite_27])
        line_26 = field(context, "federal.source_documents.f1040s8.page_2.field_19", type="money", blank="zero")
        return value(min(line_17, line_26), evidence=[cite_q, cite_no, cite_26, cite_27])
    if line_20 >= line_17:
        return value(line_17, evidence=[cite_q, cite_yes, cite_27])
    line_26 = field(context, "federal.source_documents.f1040s8.page_2.field_19", type="money", blank="zero")
    return value(min(line_17, line_26), evidence=[cite_q, cite_yes, cite_26, cite_27])
