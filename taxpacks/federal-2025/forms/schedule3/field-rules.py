@field_rule(target="federal.source_documents.f1040s3.page_1.field_1", type="text", mode="copied")
def schedule3_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on Form 1040, 1040-SR, or 1040-NR")
    return value(name, evidence=[embedded("Name(s) shown on Form 1040, 1040-SR, or 1040-NR")])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_2", type="text", mode="copied")
def schedule3_primary_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(ssn, evidence=[embedded("Your social security number")])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_3", type="money", mode="calculated",
            provides="schedule3_line1_foreign_tax_credit")
def schedule3_line1_foreign_tax_credit_rule(context):
    label_cite = embedded("Foreign tax credit. Attach Form 1116 if required")
    form_1116_credit = semantic_value(context, "foreign_tax_credit", type="money")
    if form_1116_credit is not None and form_1116_credit > dollars(0):
        return value(form_1116_credit, evidence=[label_cite, instruction(
            "federal.source_documents.i1040gi.section_0002",
            "Do you meet all five requirements")])
    exception_cite = instruction("federal.source_documents.i1040gi.section_0002",
                                 "Do you meet all five requirements")
    other_requirements = fact(
        context, "foreign_tax_credit_exception_other_requirements_met", type="boolean",
        label="Do you meet the other Form 1116 exception requirements?",
        description="All foreign source income was interest and dividends reported on Form 1099-INT, 1099-DIV, or Schedule K-3; you held the stock or bonds for the required holding period; you aren't filing Form 4563 or excluding Puerto Rico income; and all foreign taxes were legally owed and paid to recognized countries.")
    if not other_requirements:
        return no_value(evidence=[label_cite, exception_cite])
    total_foreign = record(
        context, "total_foreign_taxes_paid_on_payee_statements", type="money",
        label="Total foreign taxes paid",
        description="Total foreign taxes shown on your Forms 1099-INT, 1099-DIV, or Schedule K-3.")
    if total_foreign is None or total_foreign <= dollars(0):
        return no_value(evidence=[label_cite, exception_cite])
    status = choice(context, "filing_status", label="Filing status", options={
        "single": "Single",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately",
        "head_of_household": "Head of household",
        "qualifying_surviving_spouse": "Qualifying surviving spouse"})
    limit_cite_300 = instruction("federal.source_documents.i1040gi.section_0002",
                                 "wasn't more than $300 (not more than")
    limit_cite_600 = instruction("federal.source_documents.i1040gi.section_0002",
                                 "$600 if married filing jointly).")
    if status == "married_filing_jointly":
        limit = dollars(600)
    else:
        limit = dollars(300)
    if total_foreign > limit:
        return no_value(evidence=[label_cite, limit_cite_300, limit_cite_600])
    line_16 = semantic_value(context, "tax_amount", type="money", blank="zero")
    sched2_line_1a = semantic_value(context, "excess_advance_ptc_repayment", type="money", blank="zero")
    tax_total = line_16 + sched2_line_1a
    result = min(total_foreign, tax_total)
    if result < dollars(0):
        result = dollars(0)
    smaller_cite = instruction("federal.source_documents.i1040gi.section_0002",
                               "Yes. Enter on line 1 the smaller of")
    return value(result, evidence=[label_cite, exception_cite, limit_cite_300, limit_cite_600, smaller_cite])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_4", type="money", mode="copied")
def schedule3_line2_child_dependent_care_credit(context):
    credit = semantic_value(context, "child_and_dependent_care_credit", type="money")
    cite = embedded("Credit for child and dependent care expenses from Form 2441, line 11. Attach Form 2441")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_5", type="money", mode="copied")
def schedule3_line3_education_credits(context):
    credit = semantic_value(context, "nonrefundable_education_credits", type="money")
    cite = embedded("Education credits from Form 8863, line 19")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(target="federal.source_documents.f1040s3.page_1.field_6", type="money", mode="copied")
def schedule3_line4_saver_credit(context):
    credit = semantic_value(context, "saver_credit", type="money")
    cite = embedded("Retirement savings contributions credit. Attach Form 8880")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_7", type="money", mode="copied")
def schedule3_line5a_residential_clean_energy_credit(context):
    credit = semantic_value(context, "residential_clean_energy_credit", type="money")
    cite = embedded("Residential clean energy credit from Form 5695, line 15")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_8", type="money", mode="copied")
def schedule3_line5b_energy_efficient_home_improvement_credit(context):
    credit = semantic_value(context, "energy_efficient_home_improvement_credit", type="money")
    cite = embedded("Energy efficient home improvement credit from Form 5695, line 32")
    if credit is None:
        return no_value(evidence=[cite])
    return value(credit, evidence=[cite])

@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_9",
    type="money",
    mode="user_entry",
)
def schedule3_general_business_credit(context):
    credit = fact(
        context,
        "general_business_credit",
        type="money",
        label="General business credit (from Form 3800)",
        description="General business credit figured on Form 3800 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("General business credit. Attach Form 3800")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_10",
    type="money",
    mode="user_entry",
)
def schedule3_prior_year_minimum_tax_credit(context):
    credit = fact(
        context,
        "prior_year_minimum_tax_credit",
        type="money",
        label="Credit for prior year minimum tax (from Form 8801)",
        description="Credit for prior-year minimum tax figured on Form 8801 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Credit for prior year minimum tax. Attach Form 8801")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_11",
    type="money",
    mode="user_entry",
)
def schedule3_adoption_credit(context):
    credit = fact(
        context,
        "adoption_credit",
        type="money",
        label="Adoption credit (from Form 8839)",
        description="Nonrefundable adoption credit figured on Form 8839 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Adoption credit. Attach Form 8839")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_12",
    type="money",
    mode="copied",
)
def schedule3_credit_for_elderly_or_disabled(context):
    credit = semantic_value(context, "credit_for_elderly_or_disabled", type="money")
    source = embedded("Credit for the elderly or disabled. Attach Schedule R")
    if credit is None:
        return no_value(evidence=[source])
    return value(credit, evidence=[source])


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_13",
    type="text",
    mode="informational",
)
def schedule3_line_6e_reserved(context):
    return no_value(evidence=[embedded("Reserved for future use")])


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_14",
    type="money",
    mode="user_entry",
)
def schedule3_clean_vehicle_credit(context):
    credit = fact(
        context,
        "clean_vehicle_credit",
        type="money",
        label="Clean vehicle credit, personal use part (from Form 8936)",
        description="Personal use part of the new clean vehicle credit from Form 8936, Part III (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Clean vehicle credit. Attach Form 8936")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_15",
    type="money",
    mode="user_entry",
)
def schedule3_mortgage_interest_credit(context):
    credit = fact(
        context,
        "mortgage_interest_credit",
        type="money",
        label="Mortgage interest credit (from Form 8396)",
        description="Mortgage interest credit figured on Form 8396 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Mortgage interest credit. Attach Form 8396")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_16",
    type="money",
    mode="user_entry",
)
def schedule3_dc_first_time_homebuyer_credit(context):
    credit = fact(
        context,
        "district_of_columbia_first_time_homebuyer_credit",
        type="money",
        label="District of Columbia first-time homebuyer credit (from Form 8859)",
        description="DC first-time homebuyer credit carryforward figured on Form 8859 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("District of Columbia first-time homebuyer credit. Attach Form 8859")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_17",
    type="money",
    mode="user_entry",
)
def schedule3_qualified_electric_vehicle_credit(context):
    credit = fact(
        context,
        "qualified_electric_vehicle_credit",
        type="money",
        label="Qualified electric vehicle credit (from Form 8834)",
        description="Qualified electric vehicle credit figured on Form 8834 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Qualified electric vehicle credit. Attach Form 8834")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule3_alternative_fuel_refueling_property_credit(context):
    credit = fact(
        context,
        "alternative_fuel_vehicle_refueling_property_credit",
        type="money",
        label="Alternative fuel vehicle refueling property credit (from Form 8911)",
        description="Credit figured on Form 8911 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Alternative fuel vehicle refueling property credit. Attach Form 8911")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_19",
    type="money",
    mode="user_entry",
)
def schedule3_credit_to_holders_of_tax_credit_bonds(context):
    credit = fact(
        context,
        "credit_to_holders_of_tax_credit_bonds",
        type="money",
        label="Credit to holders of tax credit bonds (from Form 8912)",
        description="Credit figured on Form 8912 (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Credit to holders of tax credit bonds. Attach Form 8912")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_20",
    type="money",
    mode="calculated",
    provides="negative_form_8978_adjustment_credit",
)
def schedule3_negative_form_8978_adjustment(context):
    form_8978_line_14 = fact(
        context,
        "form_8978_line_14_amount",
        type="money",
        label="Amount on Form 8978, line 14 (may be negative)",
        description="Enter the amount from Form 8978, line 14 (external form), including its sign.",
    )
    general = instruction(
        "federal.source_documents.i1040gi.section_0007",
        "If the amount on Form 8978, line 14, is nega-",
    )
    positive_rule = instruction(
        "federal.source_documents.i1040gi.section_0007",
        "If the amount on Form 8978, line 14, is\npositive, see the instructions for Form\n1040 or 1040-SR, line 16.",
    )
    if form_8978_line_14 is None or form_8978_line_14 >= dollars(0):
        return no_value(evidence=[general, positive_rule])
    worksheet_note = instruction(
        "federal.source_documents.i1040gi.section_0009",
        "Note. Complete this worksheet if Form 8978, line 14, is negative.",
    )
    line_1_cite = instruction(
        "federal.source_documents.i1040gi.section_0009",
        "Enter the amount from Form 1040 or 1040-SR, line 18",
    )
    line_2_cite = instruction(
        "federal.source_documents.i1040gi.section_0009",
        "Enter as a positive number the negative amount from Form 8978, line 14",
    )
    line_1 = semantic_value(context, "tax_before_credits", type="money", blank="zero")
    line_2 = abs(form_8978_line_14)
    if line_1 >= line_2:
        cite = instruction(
            "federal.source_documents.i1040gi.section_0009",
            "Enter the amount from line 2 on line 6l",
        )
        return value(line_2, evidence=[worksheet_note, line_1_cite, line_2_cite, cite])
    cite = instruction(
        "federal.source_documents.i1040gi.section_0009",
        "Enter the amount from line 1 on line 6l",
    )
    return value(line_1, evidence=[worksheet_note, line_1_cite, line_2_cite, cite])


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_21",
    type="money",
    mode="user_entry",
)
def schedule3_previously_owned_clean_vehicles_credit(context):
    credit = fact(
        context,
        "previously_owned_clean_vehicles_credit",
        type="money",
        label="Credit for previously owned clean vehicles (from Form 8936)",
        description="Credit from Form 8936, Part IV (external form).",
    )
    return value(
        credit,
        evidence=[embedded("Credit for previously owned clean vehicles. Attach Form 8936")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_22",
    type="text",
    mode="informational",
)
def schedule3_line_6z_description(context):
    return no_value(
        evidence=[
            instruction(
                "federal.source_documents.i1040gi.section_0007",
                "Line 6z. Leave line 6z blank.",
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_23",
    type="money",
    mode="informational",
)
def schedule3_line_6z_amount(context):
    return no_value(
        evidence=[
            instruction(
                "federal.source_documents.i1040gi.section_0007",
                "Line 6z. Leave line 6z blank.",
            )
        ]
    )

@field_rule(target="federal.source_documents.f1040s3.page_1.field_24", type="money", mode="calculated",
            provides="total_other_nonrefundable_credits")
def schedule3_line7_total_other_nonrefundable_credits(context):
    line_6a = field(context, "federal.source_documents.f1040s3.page_1.field_9", type="money", blank="zero")
    line_6b = field(context, "federal.source_documents.f1040s3.page_1.field_10", type="money", blank="zero")
    line_6c = field(context, "federal.source_documents.f1040s3.page_1.field_11", type="money", blank="zero")
    line_6d = field(context, "federal.source_documents.f1040s3.page_1.field_12", type="money", blank="zero")
    line_6f = field(context, "federal.source_documents.f1040s3.page_1.field_14", type="money", blank="zero")
    line_6g = field(context, "federal.source_documents.f1040s3.page_1.field_15", type="money", blank="zero")
    line_6h = field(context, "federal.source_documents.f1040s3.page_1.field_16", type="money", blank="zero")
    line_6i = field(context, "federal.source_documents.f1040s3.page_1.field_17", type="money", blank="zero")
    line_6j = field(context, "federal.source_documents.f1040s3.page_1.field_18", type="money", blank="zero")
    line_6k = field(context, "federal.source_documents.f1040s3.page_1.field_19", type="money", blank="zero")
    line_6l = field(context, "federal.source_documents.f1040s3.page_1.field_20", type="money", blank="zero")
    line_6m = field(context, "federal.source_documents.f1040s3.page_1.field_21", type="money", blank="zero")
    total = sum([line_6a, line_6b, line_6c, line_6d, line_6f, line_6g, line_6h,
                 line_6i, line_6j, line_6k, line_6l, line_6m])
    return value(total, evidence=[
        embedded("Total other nonrefundable credits. Add lines 6a through 6z"),
        instruction("federal.source_documents.i1040gi.section_0007", "Line 6z. Leave line 6z blank."),
        instruction("federal.source_documents.i1040gi.section_0007", "Line 6e has been reserved for\nfuture use."),
    ])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_25", type="money", mode="calculated",
            provides="additional_nonrefundable_credits")
def schedule3_line8_additional_nonrefundable_credits(context):
    line_1 = field(context, "federal.source_documents.f1040s3.page_1.field_3", type="money", blank="zero")
    line_2 = field(context, "federal.source_documents.f1040s3.page_1.field_4", type="money", blank="zero")
    line_3 = field(context, "federal.source_documents.f1040s3.page_1.field_5", type="money", blank="zero")
    line_4 = field(context, "federal.source_documents.f1040s3.page_1.field_6", type="money", blank="zero")
    line_5a = field(context, "federal.source_documents.f1040s3.page_1.field_7", type="money", blank="zero")
    line_5b = field(context, "federal.source_documents.f1040s3.page_1.field_8", type="money", blank="zero")
    line_7 = field(context, "federal.source_documents.f1040s3.page_1.field_24", type="money", blank="zero")
    total = sum([line_1, line_2, line_3, line_4, line_5a, line_5b, line_7])
    return value(total, evidence=[
        embedded("Add lines 1 through 4, 5a, 5b, and 7. Enter here and on Form 1040, 1040-SR, or 1040-NR, line 20")
    ])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_26", type="money", mode="copied")
def schedule3_line9_net_premium_tax_credit(context):
    net_ptc = semantic_value(context, "net_ptc", type="money")
    cite_label = embedded("Net premium tax credit. Attach Form 8962")
    cite_inst = instruction("federal.source_documents.i1040gi.section_0010",
                            "your net premium tax credit will\nbe shown on Form 8962, line 26. Enter\nthat amount, if any, on line 9.")
    if net_ptc is None or net_ptc <= dollars(0):
        return no_value(evidence=[cite_label, cite_inst])
    return value(net_ptc, evidence=[cite_label, cite_inst])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_27", type="money", mode="user_entry")
def schedule3_line10_extension_payment(context):
    amount = fact(
        context, "extension_payment", type="money",
        label="Amount paid with request for extension to file",
        description="Payment made with Form 4868 (or to get an automatic extension) and any amount paid with Form 2350. Don't include any fee charged for making the payment.",
    )
    return value(amount, evidence=[
        embedded("Amount paid with request for extension to file (see instructions)"),
        instruction("federal.source_documents.i1040gi.section_0011",
                    "If you paid a fee when\nmaking your payment, don’t include on\nline 10 the fee you were charged."),
    ])


@field_rule(target="federal.source_documents.f1040s3.page_1.field_28", type="money", mode="user_entry")
def schedule3_line11_excess_social_security_withheld(context):
    amount = fact(
        context, "excess_social_security_and_tier_1_rrta_tax_withheld", type="money",
        label="Excess social security and tier 1 RRTA tax withheld",
        description="If you had more than one employer and total social security/tier 1 RRTA tax withheld exceeded the annual maximum, enter the excess (figured separately for you and your spouse). Don't include excess withheld by a single employer.",
    )
    return value(amount, evidence=[
        embedded("Excess social security and tier 1 RRTA tax withheld"),
        instruction("federal.source_documents.i1040gi.section_0012",
                    "Figure this amount separately for\nyou and your spouse."),
    ])

@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_29",
    type="money",
    mode="user_entry",
)
def schedule3_credit_for_federal_tax_on_fuels(context):
    credit = fact(
        context,
        "credit_for_federal_tax_on_fuels",
        type="money",
        label="Credit for federal tax on fuels. Attach Form 4136",
    )
    return value(
        credit,
        evidence=[
            embedded("Credit for federal tax on fuels. Attach Form 4136")
        ],
    )

@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_30",
    type="money",
    mode="user_entry",
)
def schedule3_form_2439_credit(context):
    credit = fact(
        context,
        "form_2439_credit",
        type="money",
        label="Form 2439",
    )
    return value(
        credit,
        evidence=[embedded("Form 2439")],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_31",
    type="money",
    mode="user_entry",
)
def schedule3_section_1341_credit(context):
    credit = fact(
        context,
        "section_1341_credit",
        type="money",
        label="Section 1341 credit for repayment of amounts included in income from earlier years",
    )
    return value(
        credit,
        evidence=[
            embedded(
                "b Section 1341 credit for repayment of amounts included in income from earlier"
            ),
            instruction(
                "federal.source_documents.i1040gi.section_0014",
                "If you are claiming a credit for repay-\nment of amounts you included in your\nincome in an earlier year because it ap-\npeared you had a right to the income,\nenter the amount on line 13b.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_32",
    type="money",
    mode="user_entry",
)
def schedule3_net_elective_payment_election_amount(context):
    amount = fact(
        context,
        "net_elective_payment_election_amount",
        type="money",
        label="Net elective payment election amount from Form 3800, Part III, line 6, column (j)",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "Net elective payment election amount from Form 3800, Part III, line 6, column (j)"
            ),
            instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Enter any net elective payment election\namount from Form 3800, Part III, line 6,\ncolumn (j).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_33",
    type="money",
    mode="user_entry",
)
def schedule3_deferred_net_965_tax_liability(context):
    amount = fact(
        context,
        "deferred_net_965_tax_liability",
        type="money",
        label="Deferred amount of net 965 tax liability (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("Deferred amount of net 965 tax liability (see instructions)"),
            instruction(
                "federal.source_documents.i1040gi.section_0014",
                "If you elected to pay your net 965 tax li-\nability in installments, report the defer-\nred amount on line 13d.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_34",
    type="text",
    mode="user_entry",
)
def schedule3_other_refundable_credits_description(context):
    desc = fact(
        context,
        "other_refundable_credits_description",
        type="text",
        label="Other refundable credits (see instructions)",
    )
    return value(
        desc,
        evidence=[
            embedded("Other refundable credits (see instructions):"),
            instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Enter “960(c)” and the amount of the\ncredit.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_35",
    type="money",
    mode="user_entry",
)
def schedule3_other_refundable_credits_amount(context):
    amount = fact(
        context,
        "other_refundable_credits",
        type="money",
        label="Other refundable credits (see instructions)",
    )
    return value(
        amount,
        evidence=[
            embedded("Other refundable credits (see instructions):"),
            instruction(
                "federal.source_documents.i1040gi.section_0014",
                "Enter “960(c)” and the amount of the\ncredit.",
            ),
        ],
    )

@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_36",
    type="money",
    mode="calculated",
    provides="total_other_payments_or_refundable_credits",
)
def schedule3_total_other_payments_or_refundable_credits(context):
    line_13a = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_13b = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_13c = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_13d = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_33",
        type="money",
        blank="zero",
    )
    line_13z = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_35",
        type="money",
        blank="zero",
    )
    total = line_13a + line_13b + line_13c + line_13d + line_13z
    return value(
        total,
        evidence=[
            embedded(
                "Total other payments or refundable credits. Add lines 13a through 13z"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s3.page_1.field_37",
    type="money",
    mode="calculated",
    provides="other_payments_and_refundable_credits",
)
def schedule3_other_payments_and_refundable_credits(context):
    line_9 = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f1040s3.page_1.field_36",
        type="money",
        blank="zero",
    )
    total = line_9 + line_10 + line_11 + line_12 + line_14
    return value(
        total,
        evidence=[
            embedded(
                "Add lines 9 through 12 and 14. Enter here and on Form 1040, 1040-SR, or 1040-NR, line 31"
            )
        ],
    )
