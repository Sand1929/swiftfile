@field_rule(target="federal.source_documents.f8582.page_1.field_1", type="text", mode="user_entry")
def taxpayer_name(context):
    val = fact(context, "taxpayer_name", type="text", label="Name")
    return value(val, evidence=[embedded("Name(s) shown on return")])


@field_rule(target="federal.source_documents.f8582.page_1.field_2", type="text", mode="user_entry")
def taxpayer_id(context):
    val = fact(context, "taxpayer_id", type="text", label="Identifying number as shown on page 1 of your tax return")
    return value(val, evidence=[embedded("Identifying number")])

@field_rule(
    target="federal.source_documents.f8582.page_1.field_3",
    type="money",
    mode="calculated",
    provides="rental_real_estate_net_income"
)
def rental_real_estate_net_income(context):
    act1 = field(context, "federal.source_documents.f8582.page_1.field_21", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_1.field_27", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_1.field_33", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_1.field_39", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_1.field_45", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0031",
                "Enter the total of column (a) on Part I, line 1a, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_4",
    type="money",
    mode="calculated",
    provides="rental_real_estate_net_loss"
)
def rental_real_estate_net_loss(context):
    act1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0031",
                "Enter the total of column (b) on Part I, line 1b, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_5",
    type="money",
    mode="calculated",
    provides="rental_real_estate_prior_unallowed_losses"
)
def rental_real_estate_prior_unallowed_losses(context):
    act1 = field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0031",
                "Enter the total of column (c) from your 2025 Part IV on Part I, line 1c, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_6",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_passive_loss"
)
def rental_real_estate_total_passive_loss(context):
    line_1a = field(context, "federal.source_documents.f8582.page_1.field_3", type="money", blank="zero")
    line_1b = field(context, "federal.source_documents.f8582.page_1.field_4", type="money", blank="zero")
    line_1c = field(context, "federal.source_documents.f8582.page_1.field_5", type="money", blank="zero")
    res = line_1a - line_1b - line_1c
    return value(
        res,
        evidence=[
            embedded("d Combine lines 1a, 1b, and 1c")
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_1.field_7",
    type="money",
    mode="calculated",
    provides="other_passive_activities_net_income"
)
def other_passive_activities_net_income(context):
    act1 = field(context, "federal.source_documents.f8582.page_2.field_2", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_2.field_8", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_2.field_14", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_2.field_20", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_2.field_26", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the total of column (a) on Part I, line 2a, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_8",
    type="money",
    mode="calculated",
    provides="other_passive_activities_net_loss"
)
def other_passive_activities_net_loss(context):
    act1 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the total of column (b) on Part I, line 2b, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_9",
    type="money",
    mode="calculated",
    provides="other_passive_activities_prior_unallowed_losses"
)
def other_passive_activities_prior_unallowed_losses(context):
    act1 = field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the total of column (c) from your 2025 Part V on Part I, line 2c, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_10",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_passive_loss"
)
def other_passive_activities_total_passive_loss(context):
    line_2a = field(context, "federal.source_documents.f8582.page_1.field_7", type="money", blank="zero")
    line_2b = field(context, "federal.source_documents.f8582.page_1.field_8", type="money", blank="zero")
    line_2c = field(context, "federal.source_documents.f8582.page_1.field_9", type="money", blank="zero")
    res = line_2a - line_2b - line_2c
    return value(
        res,
        evidence=[
            embedded("d Combine lines 2a, 2b, and 2c")
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_11",
    type="money",
    mode="calculated",
    provides="total_passive_activity_net_income_loss"
)
def total_passive_activity_net_income_loss(context):
    line_1d = field(context, "federal.source_documents.f8582.page_1.field_6", type="money", blank="zero")
    line_2d = field(context, "federal.source_documents.f8582.page_1.field_10", type="money", blank="zero")
    prior_crd = fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deductions (CRD) from rental real estate activities",
    ) or dollars(0)
    res = line_1d + line_2d - abs(prior_crd)
    return value(
        res,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0030",
                "Line 3. If you have prior-year unallowed commercial revitalization deductions (CRD) from rental real estate activities, treat that dollar amount as negative and combine with lines 1d and 2d. Enter the combined amount on line 3 and enter “CRD” and the dollar amount of the CRD (as a negative) on the dotted line."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_1.field_12",
    type="money",
    mode="calculated",
    provides="rental_real_estate_loss_eligible_for_special_allowance"
)
def rental_real_estate_loss_eligible_for_special_allowance(context):
    inst = instruction(
        "federal.source_documents.i8582.section_0033",
        "Line 4. Enter on line 4 the smaller of the loss on Part I, line 1d, or the loss on line 3."
    )
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_1d = field(context, "federal.source_documents.f8582.page_1.field_6", type="money", blank="zero")
    if line_3 >= dollars(0) or line_1d >= dollars(0):
        return no_value(evidence=[inst])
    status = choice(context, "filing_status", label="Filing status", options={
        "head_of_household": "Head of household (HOH)",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately (MFS)",
        "qualifying_surviving_spouse": "Qualifying surviving spouse (QSS)",
        "single": "Single"
    })
    if status == "married_filing_separately":
        lived_apart = fact(
            context,
            "social_security_mfs_lived_apart_entire_year_indicator",
            type="boolean",
            label="If you are married filing separately and lived apart from your spouse the entire year (see inst.), check here"
        )
        if not lived_apart:
            return no_value(evidence=[inst])
    return value(min(-line_1d, -line_3), evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_13",
    type="money",
    mode="calculated",
    provides="special_allowance_magi_limitation_threshold"
)
def special_allowance_magi_limitation_threshold(context):
    inst = instruction(
        "federal.source_documents.i8582.section_0033",
        "Line 5. Married persons filing separate returns who lived apart from their spouses at all times during the year must enter $75,000 on line 5 instead of $150,000."
    )
    caution_inst = instruction(
        "federal.source_documents.i8582.section_0033",
        "Caution: If your filing status is married filing separately and you lived with your spouse at any time during the year, you are not eligible for the special allowances in Part II. Do not complete Part II."
    )
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_1d = field(context, "federal.source_documents.f8582.page_1.field_6", type="money", blank="zero")
    if line_3 >= dollars(0) or line_1d >= dollars(0):
        return no_value(evidence=[inst])
    status = choice(context, "filing_status", label="Filing status", options={
        "head_of_household": "Head of household (HOH)",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately (MFS)",
        "qualifying_surviving_spouse": "Qualifying surviving spouse (QSS)",
        "single": "Single"
    })
    if status == "married_filing_separately":
        lived_apart = fact(
            context,
            "social_security_mfs_lived_apart_entire_year_indicator",
            type="boolean",
            label="If you are married filing separately and lived apart from your spouse the entire year (see inst.), check here"
        )
        if lived_apart:
            return value(dollars(75000), evidence=[inst])
        return no_value(evidence=[caution_inst])
    return value(dollars(150000), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_1.field_14", type="money", mode="user_entry")
def modified_adjusted_gross_income(context):
    magi = fact(
        context,
        "modified_adjusted_gross_income",
        type="money",
        label="6 Enter modified adjusted gross income, but not less than zero. See instructions 6"
    )
    return value(
        magi,
        evidence=[
            embedded("6 Enter modified adjusted gross income, but not less than zero. See instructions 6")
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_15",
    type="money",
    mode="calculated",
    provides="special_allowance_phaseout_base"
)
def special_allowance_phaseout_base(context):
    emb = embedded("7 Subtract line 6 from line 5 7")
    line_5 = field(context, "federal.source_documents.f8582.page_1.field_13", type="money")
    if line_5 is None:
        return no_value(evidence=[emb])
    raw_6 = field(context, "federal.source_documents.f8582.page_1.field_14", type="money", blank="zero")
    line_6 = max(dollars(0), raw_6)
    if line_6 >= line_5:
        return no_value(evidence=[emb])
    return value(line_5 - line_6, evidence=[emb])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_16",
    type="money",
    mode="calculated",
    provides="special_allowance_maximum_allowable"
)
def special_allowance_maximum_allowable(context):
    line_7 = field(context, "federal.source_documents.f8582.page_1.field_15", type="money")
    emb = embedded("8 Multiply line 7 by 50% (0.50). Do not enter more than $25,000. If married filing separately, see instructions 8")
    mfs_inst = instruction(
        "federal.source_documents.i8582.section_0033",
        "Line 8. Don’t enter more than $12,500 on line 8 if you’re married filing a separate return and you and your spouse lived apart at all times during the year."
    )
    if line_7 is None:
        return no_value(evidence=[emb])
    status = choice(context, "filing_status", label="Filing status", options={
        "head_of_household": "Head of household (HOH)",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately (MFS)",
        "qualifying_surviving_spouse": "Qualifying surviving spouse (QSS)",
        "single": "Single"
    })
    calculated_amount = line_7 * 0.50
    if status == "married_filing_separately":
        limit = dollars(12500)
        return value(round_cents(min(calculated_amount, limit)), evidence=[emb, mfs_inst])
    limit = dollars(25000)
    return value(round_cents(min(calculated_amount, limit)), evidence=[emb])

@field_rule(
    target="federal.source_documents.f8582.page_1.field_17",
    type="money",
    mode="calculated",
    provides="special_allowance_rental_real_estate_loss_allowed"
)
def special_allowance_rental_real_estate_loss_allowed(context):
    inst = instruction(
        "federal.source_documents.i8582.section_0033",
        "Line 9. If you do not have prior-year unallowed CRD from rental real estate activities, enter the smaller of line 4 or line 8 on line 9."
    )
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=[inst])
    status = choice(context, "filing_status", label="Filing status", options={
        "head_of_household": "Head of household (HOH)",
        "married_filing_jointly": "Married filing jointly",
        "married_filing_separately": "Married filing separately (MFS)",
        "qualifying_surviving_spouse": "Qualifying surviving spouse (QSS)",
        "single": "Single"
    })
    is_mfs_apart = False
    if status == "married_filing_separately":
        lived_apart = fact(
            context,
            "social_security_mfs_lived_apart_entire_year_indicator",
            type="boolean",
            label="If you are married filing separately and lived apart from your spouse the entire year (see inst.), check here"
        )
        if not lived_apart:
            return no_value(evidence=[inst])
        is_mfs_apart = True
    line_1d = field(context, "federal.source_documents.f8582.page_1.field_6", type="money", blank="zero")
    prior_crd = abs(fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deductions (CRD) from rental real estate activities",
    ) or dollars(0))
    if line_1d >= dollars(0) and prior_crd <= dollars(0):
        return no_value(evidence=[inst])
    line_4 = field(context, "federal.source_documents.f8582.page_1.field_12", type="money")
    line_8 = field(context, "federal.source_documents.f8582.page_1.field_16", type="money")
    if line_1d < dollars(0) and line_4 is not None and line_8 is not None:
        base_allowance = min(line_4, line_8)
    else:
        base_allowance = dollars(0)
    if prior_crd > dollars(0):
        cap = dollars(12500) if is_mfs_apart else dollars(25000)
        a = cap - base_allowance
        b = -line_3
        c = b - base_allowance
        d = min(prior_crd, max(dollars(0), a), max(dollars(0), c))
        return value(base_allowance + d, evidence=[inst])
    return value(base_allowance, evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_18",
    type="money",
    mode="calculated",
    provides="total_passive_activity_income"
)
def total_passive_activity_income(context):
    emb = embedded("10 Add the income, if any, on lines 1a and 2a and enter the total 10")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=[emb])
    line_1a = field(context, "federal.source_documents.f8582.page_1.field_3", type="money", blank="zero")
    line_2a = field(context, "federal.source_documents.f8582.page_1.field_7", type="money", blank="zero")
    inc_1a = max(dollars(0), line_1a)
    inc_2a = max(dollars(0), line_2a)
    return value(inc_1a + inc_2a, evidence=[emb])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_19",
    type="money",
    mode="calculated",
    provides="total_passive_losses_allowed"
)
def total_passive_losses_allowed(context):
    inst = instruction(
        "federal.source_documents.i8582.section_0036",
        "Line 11. Use Parts IV through IX of Form 8582 and the related instructions to figure the unallowed loss to be carried forward and the allowed loss to report on your forms and schedules for 2025."
    )
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=[inst])
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    line_10 = field(context, "federal.source_documents.f8582.page_1.field_18", type="money", blank="zero")
    return value(line_9 + line_10, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_1.field_20", type="text", mode="user_entry")
def rental_real_estate_activity_name_activity_1(context):
    val = fact(context, "rental_real_estate_activity_name.activity_1", type="text", label="Name of activity")
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(target="federal.source_documents.f8582.page_1.field_21", type="money", mode="user_entry")
def rental_real_estate_activity_net_income_activity_1(context):
    val = fact(context, "rental_real_estate_activity_net_income.activity_1", type="money", label="(a) Net income (line 1a)")
    return value(val, evidence=[embedded("(a) Net income")])

@field_rule(target="federal.source_documents.f8582.page_1.field_22", type="money", mode="user_entry")
def rental_real_estate_activity_net_loss_activity_1(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_loss.activity_1",
        type="money",
        label="(b) Net loss (line 1b)"
    )
    return value(val, evidence=[embedded("(b) Net loss")])


@field_rule(target="federal.source_documents.f8582.page_1.field_23", type="money", mode="user_entry")
def rental_real_estate_activity_prior_unallowed_loss_activity_1(context):
    val = fact(
        context,
        "rental_real_estate_activity_prior_unallowed_loss.activity_1",
        type="money",
        label="(c) Unallowed loss (line 1c)"
    )
    return value(val, evidence=[embedded("(c) Unallowed")])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_24",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_overall_gain"
)
def rental_real_estate_activity_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_21", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_25",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_overall_loss"
)
def rental_real_estate_activity_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_21", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_1.field_26", type="text", mode="user_entry")
def rental_real_estate_activity_name_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_activity_name.activity_2",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])

@field_rule(target="federal.source_documents.f8582.page_1.field_27", type="money", mode="user_entry")
def rental_real_estate_activity_net_income_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_income.activity_2",
        type="money",
        label="(a) Net income (line 1a)"
    )
    return value(val, evidence=[embedded("(a) Net income")])


@field_rule(target="federal.source_documents.f8582.page_1.field_28", type="money", mode="user_entry")
def rental_real_estate_activity_net_loss_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_loss.activity_2",
        type="money",
        label="(b) Net loss (line 1b)"
    )
    return value(val, evidence=[embedded("(b) Net loss")])


@field_rule(target="federal.source_documents.f8582.page_1.field_29", type="money", mode="user_entry")
def rental_real_estate_activity_prior_unallowed_loss_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_activity_prior_unallowed_loss.activity_2",
        type="money",
        label="(c) Unallowed loss (line 1c)"
    )
    return value(val, evidence=[embedded("(c) Unallowed")])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_30",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_2_overall_gain"
)
def rental_real_estate_activity_2_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_27", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_31",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_2_overall_loss"
)
def rental_real_estate_activity_2_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_27", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_1.field_32", type="text", mode="user_entry")
def rental_real_estate_activity_name_activity_3(context):
    val = fact(context, "rental_real_estate_activity_name.activity_3", type="text", label="Name of activity")
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(target="federal.source_documents.f8582.page_1.field_33", type="money", mode="user_entry")
def rental_real_estate_activity_net_income_activity_3(context):
    val = fact(context, "rental_real_estate_activity_net_income.activity_3", type="money", label="(a) Net income (line 1a)")
    return value(val, evidence=[embedded("(a) Net income")])


@field_rule(target="federal.source_documents.f8582.page_1.field_34", type="money", mode="user_entry")
def rental_real_estate_activity_net_loss_activity_3(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_loss.activity_3",
        type="money",
        label="(b) Net loss (line 1b)"
    )
    return value(val, evidence=[embedded("(b) Net loss")])


@field_rule(target="federal.source_documents.f8582.page_1.field_35", type="money", mode="user_entry")
def rental_real_estate_activity_prior_unallowed_loss_activity_3(context):
    val = fact(
        context,
        "rental_real_estate_activity_prior_unallowed_loss.activity_3",
        type="money",
        label="(c) Unallowed loss (line 1c)"
    )
    return value(val, evidence=[embedded("(c) Unallowed")])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_36",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_3_overall_gain"
)
def rental_real_estate_activity_3_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_33", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])

@field_rule(
    target="federal.source_documents.f8582.page_1.field_37",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_3_overall_loss"
)
def rental_real_estate_activity_3_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_33", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_1.field_38", type="text", mode="user_entry")
def rental_real_estate_activity_name_activity_4(context):
    val = fact(
        context,
        "rental_real_estate_activity_name.activity_4",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(target="federal.source_documents.f8582.page_1.field_39", type="money", mode="user_entry")
def rental_real_estate_activity_net_income_activity_4(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_income.activity_4",
        type="money",
        label="(a) Net income (line 1a)"
    )
    return value(val, evidence=[embedded("(a) Net income")])


@field_rule(target="federal.source_documents.f8582.page_1.field_40", type="money", mode="user_entry")
def rental_real_estate_activity_net_loss_activity_4(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_loss.activity_4",
        type="money",
        label="(b) Net loss (line 1b)"
    )
    return value(val, evidence=[embedded("(b) Net loss")])


@field_rule(target="federal.source_documents.f8582.page_1.field_41", type="money", mode="user_entry")
def rental_real_estate_activity_prior_unallowed_loss_activity_4(context):
    val = fact(
        context,
        "rental_real_estate_activity_prior_unallowed_loss.activity_4",
        type="money",
        label="(c) Unallowed loss (line 1c)"
    )
    return value(val, evidence=[embedded("(c) Unallowed")])

@field_rule(
    target="federal.source_documents.f8582.page_1.field_42",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_4_overall_gain"
)
def rental_real_estate_activity_4_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_39", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_43",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_4_overall_loss"
)
def rental_real_estate_activity_4_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_39", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_1.field_44", type="text", mode="user_entry")
def rental_real_estate_activity_name_activity_5(context):
    val = fact(
        context,
        "rental_real_estate_activity_name.activity_5",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(target="federal.source_documents.f8582.page_1.field_45", type="money", mode="user_entry")
def rental_real_estate_activity_net_income_activity_5(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_income.activity_5",
        type="money",
        label="(a) Net income (line 1a)"
    )
    return value(val, evidence=[embedded("(a) Net income")])


@field_rule(target="federal.source_documents.f8582.page_1.field_46", type="money", mode="user_entry")
def rental_real_estate_activity_net_loss_activity_5(context):
    val = fact(
        context,
        "rental_real_estate_activity_net_loss.activity_5",
        type="money",
        label="(b) Net loss (line 1b)"
    )
    return value(val, evidence=[embedded("(b) Net loss")])

@field_rule(target="federal.source_documents.f8582.page_1.field_47", type="money", mode="user_entry")
def rental_real_estate_activity_prior_unallowed_loss_activity_5(context):
    val = fact(
        context,
        "rental_real_estate_activity_prior_unallowed_loss.activity_5",
        type="money",
        label="(c) Unallowed loss (line 1c)"
    )
    return value(val, evidence=[embedded("(c) Unallowed")])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_48",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_5_overall_gain"
)
def rental_real_estate_activity_5_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_45", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_49",
    type="money",
    mode="calculated",
    provides="rental_real_estate_activity_5_overall_loss"
)
def rental_real_estate_activity_5_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_1.field_45", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0031",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_1.field_50",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_net_income"
)
def rental_real_estate_total_net_income(context):
    act1 = field(context, "federal.source_documents.f8582.page_1.field_21", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_1.field_27", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_1.field_33", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_1.field_39", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_1.field_45", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0031",
                "Enter the total of column (a) on Part I, line 1a, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_1.field_51",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_net_loss"
)
def rental_real_estate_total_net_loss(context):
    act1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0031",
                "Enter the total of column (b) on Part I, line 1b, of Form 8582."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_1.field_52",
    type="money",
    mode="calculated",
    provides="rental_real_estate_total_prior_unallowed_losses"
)
def rental_real_estate_total_prior_unallowed_losses(context):
    act1 = field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0031",
                "Enter the total of column (c) from your 2025 Part IV on Part I, line 1c, of Form 8582."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_1.field_53", type="money", mode="informational")
def rental_real_estate_total_overall_gain(context):
    return no_value(evidence=[embedded('Total')])


@field_rule(target="federal.source_documents.f8582.page_1.field_54", type="money", mode="informational")
def rental_real_estate_total_overall_loss(context):
    return no_value(evidence=[embedded('Total')])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_1",
    type="text",
    mode="user_entry"
)
def other_passive_activity_name_occurrence_1(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_1",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_2",
    type="money",
    mode="user_entry"
)
def other_passive_activity_net_income_occurrence_1(context):
    val = fact(
        context,
        "other_passive_activity_net_income.activity_1",
        type="money",
        label="(a) Net income (line 2a)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Column (a). Enter the current year net income for each activity."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_2.field_3",
    type="money",
    mode="user_entry"
)
def other_passive_activity_net_loss_occurrence_1(context):
    val = fact(
        context,
        "other_passive_activity_net_loss.activity_1",
        type="money",
        label="(b) Net loss (line 2b)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Column (b). Enter the current year net loss for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_4",
    type="money",
    mode="user_entry"
)
def other_passive_activity_prior_unallowed_loss_occurrence_1(context):
    val = fact(
        context,
        "other_passive_activity_prior_unallowed_loss.activity_1",
        type="money",
        label="(c) Unallowed loss (line 2c)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Column (c). Enter the unallowed losses for the prior years for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_5",
    type="money",
    mode="calculated",
    provides="other_passive_activity_overall_gain"
)
def other_passive_activity_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_2", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Columns (d) and (e). Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_6",
    type="money",
    mode="calculated",
    provides="other_passive_activity_overall_loss"
)
def other_passive_activity_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_2", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Columns (d) and (e). Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_7",
    type="text",
    mode="user_entry"
)
def other_passive_activity_name_activity_2(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_2",
        type="text",
        label="Name of activity"
    )
    return value(
        val,
        evidence=[
            embedded("Name of activity")
        ]
    )

@field_rule(target="federal.source_documents.f8582.page_2.field_8", type="money", mode="user_entry")
def other_passive_activity_net_income_activity_2(context):
    val = fact(
        context,
        "other_passive_activity_net_income.activity_2",
        type="money",
        label="(a) Net income (line 2a)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Column (a). Enter the current year net income for each activity."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_9", type="money", mode="user_entry")
def other_passive_activity_net_loss_activity_2(context):
    val = fact(
        context,
        "other_passive_activity_net_loss.activity_2",
        type="money",
        label="(b) Net loss (line 2b)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Column (b). Enter the current year net loss for each activity."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_10", type="money", mode="user_entry")
def other_passive_activity_prior_unallowed_loss_activity_2(context):
    val = fact(
        context,
        "other_passive_activity_prior_unallowed_loss.activity_2",
        type="money",
        label="(c) Unallowed loss (line 2c)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Column (c). Enter the unallowed losses for the prior years for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_11",
    type="money",
    mode="calculated",
    provides="other_passive_activity_2_overall_gain"
)
def other_passive_activity_2_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_8", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Columns (d) and (e). Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_12",
    type="money",
    mode="calculated",
    provides="other_passive_activity_2_overall_loss"
)
def other_passive_activity_2_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_8", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Columns (d) and (e). Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_2.field_13", type="text", mode="user_entry")
def other_passive_activity_name_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_3",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(target="federal.source_documents.f8582.page_2.field_14", type="money", mode="user_entry")
def other_passive_activity_net_income_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_net_income.activity_3",
        type="money",
        label="(a) Net income (line 2a)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the current year net income for each activity."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_15", type="money", mode="user_entry")
def other_passive_activity_net_loss_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_net_loss.activity_3",
        type="money",
        label="(b) Net loss (line 2b)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the current year net loss for each activity."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_16", type="money", mode="user_entry")
def other_passive_activity_prior_unallowed_loss_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_prior_unallowed_loss.activity_3",
        type="money",
        label="(c) Unallowed loss (line 2c)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the unallowed losses for the prior years for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_17",
    type="money",
    mode="calculated",
    provides="other_passive_activity_3_overall_gain"
)
def other_passive_activity_3_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_14", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])

@field_rule(
    target="federal.source_documents.f8582.page_2.field_18",
    type="money",
    mode="calculated",
    provides="other_passive_activity_3_overall_loss"
)
def other_passive_activity_3_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_14", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_19",
    type="text",
    mode="user_entry"
)
def other_passive_activity_name_activity_4(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_4",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_20",
    type="money",
    mode="user_entry"
)
def other_passive_activity_net_income_activity_4(context):
    val = fact(
        context,
        "other_passive_activity_net_income.activity_4",
        type="money",
        label="(a) Net income (line 2a)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the current year net income for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_21",
    type="money",
    mode="user_entry"
)
def other_passive_activity_net_loss_activity_4(context):
    val = fact(
        context,
        "other_passive_activity_net_loss.activity_4",
        type="money",
        label="(b) Net loss (line 2b)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the current year net loss for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_22",
    type="money",
    mode="user_entry"
)
def other_passive_activity_prior_unallowed_loss_activity_4(context):
    val = fact(
        context,
        "other_passive_activity_prior_unallowed_loss.activity_4",
        type="money",
        label="(c) Unallowed loss (line 2c)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the unallowed losses for the prior years for each activity."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_2.field_23",
    type="money",
    mode="calculated",
    provides="other_passive_activity_4_overall_gain"
)
def other_passive_activity_4_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_20", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_24",
    type="money",
    mode="calculated",
    provides="other_passive_activity_4_overall_loss"
)
def other_passive_activity_4_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_20", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_25",
    type="text",
    mode="user_entry"
)
def other_passive_activity_name_other_passive_activity_5(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_5",
        type="text",
        label="Name of activity"
    )
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_26",
    type="money",
    mode="user_entry"
)
def other_passive_activity_net_income_other_passive_activity_5(context):
    val = fact(
        context,
        "other_passive_activity_net_income.activity_5",
        type="money",
        label="(a) Net income (line 2a)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the current year net income for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_27",
    type="money",
    mode="user_entry"
)
def other_passive_activity_net_loss_other_passive_activity_5(context):
    val = fact(
        context,
        "other_passive_activity_net_loss.activity_5",
        type="money",
        label="(b) Net loss (line 2b)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the current year net loss for each activity."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_2.field_28",
    type="money",
    mode="user_entry"
)
def other_passive_activity_prior_unallowed_loss_other_passive_activity_5(context):
    val = fact(
        context,
        "other_passive_activity_prior_unallowed_loss.activity_5",
        type="money",
        label="(c) Unallowed loss (line 2c)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the unallowed losses for the prior years for each activity."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_29",
    type="money",
    mode="calculated",
    provides="other_passive_activity_5_overall_gain"
)
def other_passive_activity_5_overall_gain(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_26", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Columns (d) and (e). Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net > 0:
        return value(net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_30",
    type="money",
    mode="calculated",
    provides="other_passive_activity_5_overall_loss"
)
def other_passive_activity_5_overall_loss(context):
    col_a = field(context, "federal.source_documents.f8582.page_2.field_26", type="money", blank="zero")
    col_b = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero")
    col_c = field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0032",
        "Columns (d) and (e). Combine income and losses in columns (a) through (c) for each activity, and either enter the overall gain for the activity in column (d) or enter the overall loss for the activity in column (e)."
    )
    net = col_a - col_b - col_c
    if net < 0:
        return value(-net, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_31",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_net_income"
)
def other_passive_activities_total_net_income(context):
    act1 = field(context, "federal.source_documents.f8582.page_2.field_2", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_2.field_8", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_2.field_14", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_2.field_20", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_2.field_26", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the total of column (a) on Part I, line 2a, of Form 8582."
            )
        ]
    )


@field_rule(
    target="federal.source_documents.f8582.page_2.field_32",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_net_loss"
)
def other_passive_activities_total_net_loss(context):
    act1 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the total of column (b) on Part I, line 2b, of Form 8582."
            )
        ]
    )

@field_rule(
    target="federal.source_documents.f8582.page_2.field_33",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_prior_unallowed_losses"
)
def other_passive_activities_total_prior_unallowed_losses(context):
    act1 = field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    act2 = field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    act3 = field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    act4 = field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    act5 = field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    total = act1 + act2 + act3 + act4 + act5
    return value(
        total,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0032",
                "Enter the total of column (c) from your 2025 Part V on Part I, line 2c, of Form 8582."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_34", type="money", mode="informational")
def other_passive_activities_total_overall_gain(context):
    return no_value(evidence=[embedded('Total')])


@field_rule(target="federal.source_documents.f8582.page_2.field_35", type="money", mode="informational")
def other_passive_activities_total_overall_loss(context):
    return no_value(evidence=[embedded('Total')])


@field_rule(target="federal.source_documents.f8582.page_2.field_36", type="text", mode="calculated", provides="special_allowance_activity_1_name")
def special_allowance_activity_name_activity_1(context):
    ev = [embedded("Name of activity")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_38", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    nm = field(context, "federal.source_documents.f8582.page_1.field_20", type="text")
    if nm is None:
        return no_value(evidence=ev)
    return value(nm, evidence=ev)


@field_rule(
    target="federal.source_documents.f8582.page_2.field_37",
    type="text",
    mode="user_entry"
)
def special_allowance_activity_form_or_schedule_activity_1(context):
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.activity_1",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0038",
                "In the second column, enter the form or schedule and line number on which the loss will be reported."
            )
        ]
    )

@field_rule(target="federal.source_documents.f8582.page_2.field_38", type="money", mode="calculated", provides="special_allowance_activity_1_loss")
def special_allowance_activity_1_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (a). Enter the overall loss from column (e) of Part IV for each activity.")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_3 >= dollars(0) or line_9 <= dollars(0):
        return no_value(evidence=[inst])
    part_iv_loss = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
    if part_iv_loss > dollars(0):
        return value(part_iv_loss, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_39",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_ratio"
)
def special_allowance_activity_ratio(context):
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_38", type="money", blank="zero")
    loss_2 = field(context, "federal.source_documents.f8582.page_2.field_44", type="money", blank="zero")
    loss_3 = field(context, "federal.source_documents.f8582.page_2.field_50", type="money", blank="zero")
    loss_4 = field(context, "federal.source_documents.f8582.page_2.field_56", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_62", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0038",
        "Column (b). Divide each of the individual losses shown in column (a) by the total of all the losses in column (a), and enter this ratio for each activity in column (b)."
    )
    total = own_loss + loss_2 + loss_3 + loss_4 + loss_5
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_40", type="money", mode="calculated", provides="special_allowance_activity_special_allowance")
def special_allowance_activity_special_allowance(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (c). Multiply each ratio in column (b) by the amount on Part II, line 9, of Form 8582, if there is no prior-year unallowed CRD from rental real estate activities, and enter the results in column (c).")
    ratio = field(context, "federal.source_documents.f8582.page_2.field_39", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    line_4 = field(context, "federal.source_documents.f8582.page_1.field_12", type="money")
    line_8 = field(context, "federal.source_documents.f8582.page_1.field_16", type="money")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_4 is not None and line_8 is not None:
        alloc_base = min(line_4, line_8)
    else:
        alloc_base = line_9
    return value(round_cents(alloc_base * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_41", type="money", mode="calculated", provides="special_allowance_activity_remaining_loss")
def special_allowance_activity_remaining_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (d). Subtract column (c) from column (a) and enter the results in column (d).")
    col_a = field(context, "federal.source_documents.f8582.page_2.field_38", type="money")
    if col_a is None:
        return no_value(evidence=[inst])
    tot_a = field(context, "federal.source_documents.f8582.page_2.field_66", type="money", blank="zero")
    tot_c = field(context, "federal.source_documents.f8582.page_2.field_68", type="money", blank="zero")
    if tot_c >= tot_a:
        return no_value(evidence=[inst])
    col_c = field(context, "federal.source_documents.f8582.page_2.field_40", type="money", blank="zero")
    return value(max(dollars(0), col_a - col_c), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_42", type="text", mode="calculated", provides="special_allowance_activity_2_name")
def special_allowance_activity_name_activity_2(context):
    ev = [embedded("Name of activity")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_44", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    nm = field(context, "federal.source_documents.f8582.page_1.field_26", type="text")
    if nm is None:
        return no_value(evidence=ev)
    return value(nm, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_43", type="text", mode="user_entry")
def special_allowance_activity_form_or_schedule_activity_2(context):
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.activity_2",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0038",
                "In the second column, enter the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_44", type="money", mode="calculated", provides="special_allowance_activity_2_loss")
def special_allowance_activity_2_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (a). Enter the overall loss from column (e) of Part IV for each activity.")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_3 >= dollars(0) or line_9 <= dollars(0):
        return no_value(evidence=[inst])
    part_iv_loss = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
    if part_iv_loss > dollars(0):
        return value(part_iv_loss, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_45",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_2_ratio"
)
def special_allowance_activity_2_ratio(context):
    loss_1 = field(context, "federal.source_documents.f8582.page_2.field_38", type="money", blank="zero")
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_44", type="money", blank="zero")
    loss_3 = field(context, "federal.source_documents.f8582.page_2.field_50", type="money", blank="zero")
    loss_4 = field(context, "federal.source_documents.f8582.page_2.field_56", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_62", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0038",
        "Column (b). Divide each of the individual losses shown in column (a) by the total of all the losses in column (a), and enter this ratio for each activity in column (b)."
    )
    total = loss_1 + own_loss + loss_3 + loss_4 + loss_5
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_46", type="money", mode="calculated", provides="special_allowance_activity_2_special_allowance")
def special_allowance_activity_2_special_allowance(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (c). Multiply each ratio in column (b) by the amount on Part II, line 9, of Form 8582, if there is no prior-year unallowed CRD from rental real estate activities, and enter the results in column (c).")
    ratio = field(context, "federal.source_documents.f8582.page_2.field_45", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    line_4 = field(context, "federal.source_documents.f8582.page_1.field_12", type="money")
    line_8 = field(context, "federal.source_documents.f8582.page_1.field_16", type="money")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_4 is not None and line_8 is not None:
        alloc_base = min(line_4, line_8)
    else:
        alloc_base = line_9
    return value(round_cents(alloc_base * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_47", type="money", mode="calculated", provides="special_allowance_activity_2_remaining_loss")
def special_allowance_activity_2_remaining_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (d). Subtract column (c) from column (a) and enter the results in column (d).")
    col_a = field(context, "federal.source_documents.f8582.page_2.field_44", type="money")
    if col_a is None:
        return no_value(evidence=[inst])
    tot_a = field(context, "federal.source_documents.f8582.page_2.field_66", type="money", blank="zero")
    tot_c = field(context, "federal.source_documents.f8582.page_2.field_68", type="money", blank="zero")
    if tot_c >= tot_a:
        return no_value(evidence=[inst])
    col_c = field(context, "federal.source_documents.f8582.page_2.field_46", type="money", blank="zero")
    return value(max(dollars(0), col_a - col_c), evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_2.field_48", type="text", mode="calculated", provides="special_allowance_activity_3_name")
def special_allowance_activity_name_activity_3(context):
    ev = [embedded("Name of activity")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_50", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    nm = field(context, "federal.source_documents.f8582.page_1.field_32", type="text")
    if nm is None:
        return no_value(evidence=ev)
    return value(nm, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_49", type="text", mode="user_entry")
def special_allowance_activity_form_or_schedule_activity_3(context):
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.activity_3",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0038",
                "In the second column, enter the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_50", type="money", mode="calculated", provides="special_allowance_activity_3_loss")
def special_allowance_activity_3_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (a). Enter the overall loss from column (e) of Part IV for each activity.")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_3 >= dollars(0) or line_9 <= dollars(0):
        return no_value(evidence=[inst])
    part_iv_loss = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
    if part_iv_loss > dollars(0):
        return value(part_iv_loss, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_51",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_3_ratio"
)
def special_allowance_activity_3_ratio(context):
    loss_1 = field(context, "federal.source_documents.f8582.page_2.field_38", type="money", blank="zero")
    loss_2 = field(context, "federal.source_documents.f8582.page_2.field_44", type="money", blank="zero")
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_50", type="money", blank="zero")
    loss_4 = field(context, "federal.source_documents.f8582.page_2.field_56", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_62", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0038",
        "Column (b). Divide each of the individual losses shown in column (a) by the total of all the losses in column (a), and enter this ratio for each activity in column (b)."
    )
    total = loss_1 + loss_2 + own_loss + loss_4 + loss_5
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_52", type="money", mode="calculated", provides="special_allowance_activity_3_special_allowance")
def special_allowance_activity_3_special_allowance(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (c). Multiply each ratio in column (b) by the amount on Part II, line 9, of Form 8582, if there is no prior-year unallowed CRD from rental real estate activities, and enter the results in column (c).")
    ratio = field(context, "federal.source_documents.f8582.page_2.field_51", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    line_4 = field(context, "federal.source_documents.f8582.page_1.field_12", type="money")
    line_8 = field(context, "federal.source_documents.f8582.page_1.field_16", type="money")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_4 is not None and line_8 is not None:
        alloc_base = min(line_4, line_8)
    else:
        alloc_base = line_9
    return value(round_cents(alloc_base * ratio), evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_2.field_53", type="money", mode="calculated", provides="special_allowance_activity_3_remaining_loss")
def special_allowance_activity_3_remaining_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (d). Subtract column (c) from column (a) and enter the results in column (d).")
    col_a = field(context, "federal.source_documents.f8582.page_2.field_50", type="money")
    if col_a is None:
        return no_value(evidence=[inst])
    tot_a = field(context, "federal.source_documents.f8582.page_2.field_66", type="money", blank="zero")
    tot_c = field(context, "federal.source_documents.f8582.page_2.field_68", type="money", blank="zero")
    if tot_c >= tot_a:
        return no_value(evidence=[inst])
    col_c = field(context, "federal.source_documents.f8582.page_2.field_52", type="money", blank="zero")
    return value(max(dollars(0), col_a - col_c), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_54", type="text", mode="calculated", provides="special_allowance_activity_4_name")
def special_allowance_activity_name_activity_4(context):
    ev = [embedded("Name of activity")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_56", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    nm = field(context, "federal.source_documents.f8582.page_1.field_38", type="text")
    if nm is None:
        return no_value(evidence=ev)
    return value(nm, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_55", type="text", mode="user_entry")
def special_allowance_activity_form_or_schedule_activity_4(context):
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.activity_4",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0038",
                "In the second column, enter the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_56", type="money", mode="calculated", provides="special_allowance_activity_4_loss")
def special_allowance_activity_4_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (a). Enter the overall loss from column (e) of Part IV for each activity.")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_3 >= dollars(0) or line_9 <= dollars(0):
        return no_value(evidence=[inst])
    part_iv_loss = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
    if part_iv_loss > dollars(0):
        return value(part_iv_loss, evidence=[inst])
    return no_value(evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_57",
    type="rate",
    mode="calculated",
    provides="special_allowance_activity_4_ratio"
)
def special_allowance_activity_4_ratio(context):
    loss_1 = field(context, "federal.source_documents.f8582.page_2.field_38", type="money", blank="zero")
    loss_2 = field(context, "federal.source_documents.f8582.page_2.field_44", type="money", blank="zero")
    loss_3 = field(context, "federal.source_documents.f8582.page_2.field_50", type="money", blank="zero")
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_56", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_62", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0038",
        "Divide each of the individual losses shown in column (a) by the total of all the losses in column (a), and enter this ratio for each activity in column (b)."
    )
    total = loss_1 + loss_2 + loss_3 + own_loss + loss_5
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_2.field_58", type="money", mode="calculated", provides="special_allowance_activity_4_special_allowance")
def special_allowance_activity_4_special_allowance(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (c). Multiply each ratio in column (b) by the amount on Part II, line 9, of Form 8582, if there is no prior-year unallowed CRD from rental real estate activities, and enter the results in column (c).")
    ratio = field(context, "federal.source_documents.f8582.page_2.field_57", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    line_4 = field(context, "federal.source_documents.f8582.page_1.field_12", type="money")
    line_8 = field(context, "federal.source_documents.f8582.page_1.field_16", type="money")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_4 is not None and line_8 is not None:
        alloc_base = min(line_4, line_8)
    else:
        alloc_base = line_9
    return value(round_cents(alloc_base * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_59", type="money", mode="calculated", provides="special_allowance_activity_4_remaining_loss")
def special_allowance_activity_4_remaining_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (d). Subtract column (c) from column (a) and enter the results in column (d).")
    col_a = field(context, "federal.source_documents.f8582.page_2.field_56", type="money")
    if col_a is None:
        return no_value(evidence=[inst])
    tot_a = field(context, "federal.source_documents.f8582.page_2.field_66", type="money", blank="zero")
    tot_c = field(context, "federal.source_documents.f8582.page_2.field_68", type="money", blank="zero")
    if tot_c >= tot_a:
        return no_value(evidence=[inst])
    col_c = field(context, "federal.source_documents.f8582.page_2.field_58", type="money", blank="zero")
    return value(max(dollars(0), col_a - col_c), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_60", type="text", mode="calculated", provides="special_allowance_activity_5_name")
def special_allowance_activity_name_activity_5(context):
    ev = [embedded("Name of activity")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_62", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    nm = field(context, "federal.source_documents.f8582.page_1.field_44", type="text")
    if nm is None:
        return no_value(evidence=ev)
    return value(nm, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_61", type="text", mode="user_entry")
def special_allowance_activity_form_or_schedule_activity_5(context):
    val = fact(
        context,
        "special_allowance_activity_form_or_schedule.activity_5",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0038",
                "In the second column, enter the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_62", type="money", mode="calculated", provides="special_allowance_activity_5_loss")
def special_allowance_activity_5_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (a). Enter the overall loss from column (e) of Part IV for each activity.")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_3 >= dollars(0) or line_9 <= dollars(0):
        return no_value(evidence=[inst])
    part_iv_loss = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    if part_iv_loss > dollars(0):
        return value(part_iv_loss, evidence=[inst])
    return no_value(evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_2.field_63", type="rate", mode="calculated", provides="special_allowance_activity_5_ratio")
def special_allowance_activity_5_ratio(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (b). Divide each of the individual losses shown in column (a) by the total of all the losses in column (a), and enter this ratio for each activity in column (b).")
    l1 = field(context, "federal.source_documents.f8582.page_2.field_38", type="money", blank="zero")
    l2 = field(context, "federal.source_documents.f8582.page_2.field_44", type="money", blank="zero")
    l3 = field(context, "federal.source_documents.f8582.page_2.field_50", type="money", blank="zero")
    l4 = field(context, "federal.source_documents.f8582.page_2.field_56", type="money", blank="zero")
    own = field(context, "federal.source_documents.f8582.page_2.field_62", type="money", blank="zero")
    total = l1 + l2 + l3 + l4 + own
    if own <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_64", type="money", mode="calculated", provides="special_allowance_activity_5_special_allowance")
def special_allowance_activity_5_special_allowance(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (c). Multiply each ratio in column (b) by the amount on Part II, line 9, of Form 8582, if there is no prior-year unallowed CRD from rental real estate activities, and enter the results in column (c).")
    ratio = field(context, "federal.source_documents.f8582.page_2.field_63", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    line_4 = field(context, "federal.source_documents.f8582.page_1.field_12", type="money")
    line_8 = field(context, "federal.source_documents.f8582.page_1.field_16", type="money")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_4 is not None and line_8 is not None:
        alloc_base = min(line_4, line_8)
    else:
        alloc_base = line_9
    return value(round_cents(alloc_base * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_65", type="money", mode="calculated", provides="special_allowance_activity_5_remaining_loss")
def special_allowance_activity_5_remaining_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0038", "Column (d). Subtract column (c) from column (a) and enter the results in column (d).")
    col_a = field(context, "federal.source_documents.f8582.page_2.field_62", type="money")
    if col_a is None:
        return no_value(evidence=[inst])
    tot_a = field(context, "federal.source_documents.f8582.page_2.field_66", type="money", blank="zero")
    tot_c = field(context, "federal.source_documents.f8582.page_2.field_68", type="money", blank="zero")
    if tot_c >= tot_a:
        return no_value(evidence=[inst])
    col_c = field(context, "federal.source_documents.f8582.page_2.field_64", type="money", blank="zero")
    return value(max(dollars(0), col_a - col_c), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_66", type="money", mode="calculated", provides="special_allowance_total_loss")
def special_allowance_total_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_38", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_44", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_50", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_56", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_62", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_67", type="rate", mode="informational")
def special_allowance_total_ratio(context):
    return no_value(evidence=[embedded('1.00')])

@field_rule(target="federal.source_documents.f8582.page_2.field_68", type="money", mode="calculated", provides="special_allowance_total_special_allowance")
def special_allowance_total_special_allowance_column_c(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_40", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_46", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_52", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_58", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_64", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_69", type="money", mode="calculated", provides="special_allowance_total_remaining_loss")
def special_allowance_total_remaining_loss_column_d(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_70", type="text", mode="calculated", provides="unallowed_loss_allocation_activity_1_name")
def unallowed_loss_allocation_activity_name_activity_1(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    n1 = field(context, "federal.source_documents.f8582.page_1.field_20", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_1.field_26", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_1.field_32", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_1.field_38", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_1.field_44", type="text")
    n6 = field(context, "federal.source_documents.f8582.page_2.field_1", type="text")
    n7 = field(context, "federal.source_documents.f8582.page_2.field_7", type="text")
    n8 = field(context, "federal.source_documents.f8582.page_2.field_13", type="text")
    n9 = field(context, "federal.source_documents.f8582.page_2.field_19", type="text")
    n10 = field(context, "federal.source_documents.f8582.page_2.field_25", type="text")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n6
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n7
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n8
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n9
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = n10
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_71", type="text", mode="user_entry")
def unallowed_loss_allocation_activity_form_or_schedule_activity_1(context):
    val = fact(
        context,
        "unallowed_loss_allocation_activity_form_or_schedule.activity_1",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0039",
                "On Part VII, enter the name of each activity and the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_72", type="money", mode="calculated", provides="unallowed_loss_allocation_activity_1_loss")
def unallowed_loss_allocation_activity_1_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0039", "Column (a). Enter the amounts, if any, from column (d) of Part VI (from column (e) of Part IV and any prior-year unallowed CRD included in Part I, line 3, if you didn’t have to complete Part VI). Also enter the losses, if any, from column (e) of Part V.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = r1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = r2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = r3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = r4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = r5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = v1
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = v2
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = v3
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = v4
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 1:
            result = v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)

@field_rule(
    target="federal.source_documents.f8582.page_2.field_73",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_ratio"
)
def unallowed_loss_allocation_activity_1_ratio(context):
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_72", type="money", blank="zero")
    loss_2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money", blank="zero")
    loss_3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money", blank="zero")
    loss_4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Column (b). Divide each of the individual losses shown in column (a) by the total of all the losses in column (a) and enter this ratio for each activity in column (b)."
    )
    line_9_ref = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9_ref > dollars(0):
        all_r = (
            field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
        )
    else:
        all_r = (
            field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
        )
    all_v = (
        field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    )
    crd_raw = fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deduction from rental real estate activities",
    )
    crd_pos = abs(crd_raw) if crd_raw is not None and line_9_ref <= dollars(0) else dollars(0)
    total = max(own_loss + loss_2 + loss_3 + loss_4 + loss_5, all_r + all_v + crd_pos)
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_74",
    type="money",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_unallowed_loss"
)
def unallowed_loss_allocation_activity_1_unallowed_loss(context):
    ratio = field(context, "federal.source_documents.f8582.page_2.field_73", type="rate")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Multiply each ratio in column (b) by the amount on line C above, and enter the result in column (c)."
    )
    inst_a = instruction(
        "federal.source_documents.i8582.section_0039",
        "Enter as a positive amount Part I, line 3, of"
    )
    if ratio is None:
        return no_value(evidence=[inst, inst_a])
    line_a = dollars(0)
    if line_3 < dollars(0):
        line_a = -line_3
    line_c = max(dollars(0), line_a - line_9)
    return value(round_cents(line_c * ratio), evidence=[inst, inst_a])


@field_rule(target="federal.source_documents.f8582.page_2.field_75", type="text", mode="calculated", provides="unallowed_loss_allocation_activity_2_name")
def unallowed_loss_allocation_activity_name_activity_2(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    n1 = field(context, "federal.source_documents.f8582.page_1.field_20", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_1.field_26", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_1.field_32", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_1.field_38", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_1.field_44", type="text")
    n6 = field(context, "federal.source_documents.f8582.page_2.field_1", type="text")
    n7 = field(context, "federal.source_documents.f8582.page_2.field_7", type="text")
    n8 = field(context, "federal.source_documents.f8582.page_2.field_13", type="text")
    n9 = field(context, "federal.source_documents.f8582.page_2.field_19", type="text")
    n10 = field(context, "federal.source_documents.f8582.page_2.field_25", type="text")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n6
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n7
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n8
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n9
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = n10
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_76", type="text", mode="user_entry")
def unallowed_loss_allocation_activity_form_or_schedule_activity_2(context):
    val = fact(
        context,
        "unallowed_loss_allocation_activity_form_or_schedule.activity_2",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0039",
                "On Part VII, enter the name of each activity and the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_77", type="money", mode="calculated", provides="unallowed_loss_allocation_activity_2_loss")
def unallowed_loss_allocation_activity_2_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0039", "Column (a). Enter the amounts, if any, from column (d) of Part VI (from column (e) of Part IV and any prior-year unallowed CRD included in Part I, line 3, if you didn’t have to complete Part VI). Also enter the losses, if any, from column (e) of Part V.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = r1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = r2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = r3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = r4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = r5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = v1
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = v2
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = v3
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = v4
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 2:
            result = v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)

@field_rule(
    target="federal.source_documents.f8582.page_2.field_78",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_2_ratio"
)
def unallowed_loss_allocation_activity_2_ratio(context):
    loss_1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money", blank="zero")
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_77", type="money", blank="zero")
    loss_3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money", blank="zero")
    loss_4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Divide each of the individual losses shown in column (a) by the total of all the losses in column (a) and enter this ratio for each activity in column (b)."
    )
    line_9_ref = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9_ref > dollars(0):
        all_r = (
            field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
        )
    else:
        all_r = (
            field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
        )
    all_v = (
        field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    )
    crd_raw = fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deduction from rental real estate activities",
    )
    crd_pos = abs(crd_raw) if crd_raw is not None and line_9_ref <= dollars(0) else dollars(0)
    total = max(loss_1 + own_loss + loss_3 + loss_4 + loss_5, all_r + all_v + crd_pos)
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_79",
    type="money",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_2_unallowed_loss"
)
def unallowed_loss_allocation_activity_2_unallowed_loss(context):
    ratio = field(context, "federal.source_documents.f8582.page_2.field_78", type="rate")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Multiply each ratio in column (b) by the amount on line C above, and enter the result in column (c)."
    )
    inst_a = instruction(
        "federal.source_documents.i8582.section_0039",
        "Enter as a positive amount Part I, line 3, of"
    )
    if ratio is None:
        return no_value(evidence=[inst, inst_a])
    line_a = dollars(0)
    if line_3 < dollars(0):
        line_a = -line_3
    line_c = max(dollars(0), line_a - line_9)
    return value(round_cents(line_c * ratio), evidence=[inst, inst_a])


@field_rule(target="federal.source_documents.f8582.page_2.field_80", type="text", mode="calculated", provides="unallowed_loss_allocation_activity_3_name")
def unallowed_loss_allocation_activity_name_occurrence_3(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    n1 = field(context, "federal.source_documents.f8582.page_1.field_20", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_1.field_26", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_1.field_32", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_1.field_38", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_1.field_44", type="text")
    n6 = field(context, "federal.source_documents.f8582.page_2.field_1", type="text")
    n7 = field(context, "federal.source_documents.f8582.page_2.field_7", type="text")
    n8 = field(context, "federal.source_documents.f8582.page_2.field_13", type="text")
    n9 = field(context, "federal.source_documents.f8582.page_2.field_19", type="text")
    n10 = field(context, "federal.source_documents.f8582.page_2.field_25", type="text")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n6
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n7
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n8
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n9
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = n10
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_81", type="text", mode="user_entry")
def unallowed_loss_allocation_activity_form_or_schedule_occurrence_3(context):
    val = fact(
        context,
        "unallowed_loss_allocation_activity_form_or_schedule.activity_3",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0039",
                "On Part VII, enter the name of each activity and the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_82", type="money", mode="calculated", provides="unallowed_loss_allocation_activity_3_loss")
def unallowed_loss_allocation_activity_3_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0039", "Column (a). Enter the amounts, if any, from column (d) of Part VI (from column (e) of Part IV and any prior-year unallowed CRD included in Part I, line 3, if you didn’t have to complete Part VI). Also enter the losses, if any, from column (e) of Part V.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = r1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = r2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = r3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = r4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = r5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = v1
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = v2
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = v3
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = v4
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 3:
            result = v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)

@field_rule(
    target="federal.source_documents.f8582.page_2.field_83",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_3_ratio"
)
def unallowed_loss_allocation_activity_3_ratio(context):
    loss_1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money", blank="zero")
    loss_2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money", blank="zero")
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_82", type="money", blank="zero")
    loss_4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Divide each of the individual losses shown in column (a) by the total of all the losses in column (a) and enter this ratio for each activity in column (b)."
    )
    line_9_ref = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9_ref > dollars(0):
        all_r = (
            field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
        )
    else:
        all_r = (
            field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
        )
    all_v = (
        field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    )
    crd_raw = fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deduction from rental real estate activities",
    )
    crd_pos = abs(crd_raw) if crd_raw is not None and line_9_ref <= dollars(0) else dollars(0)
    total = max(loss_1 + loss_2 + own_loss + loss_4 + loss_5, all_r + all_v + crd_pos)
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_84",
    type="money",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_3_unallowed_loss"
)
def unallowed_loss_allocation_activity_3_unallowed_loss(context):
    ratio = field(context, "federal.source_documents.f8582.page_2.field_83", type="rate")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Multiply each ratio in column (b) by the amount on line C above, and enter the result in column (c)."
    )
    inst_a = instruction(
        "federal.source_documents.i8582.section_0039",
        "Enter as a positive amount Part I, line 3, of"
    )
    if ratio is None:
        return no_value(evidence=[inst, inst_a])
    line_a = dollars(0)
    if line_3 < dollars(0):
        line_a = -line_3
    line_c = max(dollars(0), line_a - line_9)
    return value(round_cents(line_c * ratio), evidence=[inst, inst_a])


@field_rule(target="federal.source_documents.f8582.page_2.field_85", type="text", mode="calculated", provides="unallowed_loss_allocation_activity_4_name")
def unallowed_loss_allocation_activity_name_occurrence_4(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    n1 = field(context, "federal.source_documents.f8582.page_1.field_20", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_1.field_26", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_1.field_32", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_1.field_38", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_1.field_44", type="text")
    n6 = field(context, "federal.source_documents.f8582.page_2.field_1", type="text")
    n7 = field(context, "federal.source_documents.f8582.page_2.field_7", type="text")
    n8 = field(context, "federal.source_documents.f8582.page_2.field_13", type="text")
    n9 = field(context, "federal.source_documents.f8582.page_2.field_19", type="text")
    n10 = field(context, "federal.source_documents.f8582.page_2.field_25", type="text")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n6
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n7
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n8
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n9
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = n10
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_86", type="text", mode="user_entry")
def unallowed_loss_allocation_activity_form_or_schedule_occurrence_4(context):
    val = fact(
        context,
        "unallowed_loss_allocation_activity_form_or_schedule.activity_4",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0039",
                "On Part VII, enter the name of each activity and the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_87", type="money", mode="calculated", provides="unallowed_loss_allocation_activity_4_loss")
def unallowed_loss_allocation_activity_4_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0039", "Column (a). Enter the amounts, if any, from column (d) of Part VI (from column (e) of Part IV and any prior-year unallowed CRD included in Part I, line 3, if you didn’t have to complete Part VI). Also enter the losses, if any, from column (e) of Part V.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = r1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = r2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = r3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = r4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = r5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = v1
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = v2
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = v3
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = v4
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 4:
            result = v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)

@field_rule(
    target="federal.source_documents.f8582.page_2.field_88",
    type="rate",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_4_ratio"
)
def unallowed_loss_allocation_activity_4_ratio(context):
    loss_1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money", blank="zero")
    loss_2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money", blank="zero")
    loss_3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money", blank="zero")
    own_loss = field(context, "federal.source_documents.f8582.page_2.field_87", type="money", blank="zero")
    loss_5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Divide each of the individual losses shown in column (a) by the total of all the losses in column (a) and enter this ratio for each activity in column (b)."
    )
    line_9_ref = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9_ref > dollars(0):
        all_r = (
            field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
        )
    else:
        all_r = (
            field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
        )
    all_v = (
        field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    )
    crd_raw = fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deduction from rental real estate activities",
    )
    crd_pos = abs(crd_raw) if crd_raw is not None and line_9_ref <= dollars(0) else dollars(0)
    total = max(loss_1 + loss_2 + loss_3 + own_loss + loss_5, all_r + all_v + crd_pos)
    if own_loss <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own_loss / total, evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_89",
    type="money",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_4_unallowed_loss"
)
def unallowed_loss_allocation_activity_4_unallowed_loss(context):
    ratio = field(context, "federal.source_documents.f8582.page_2.field_88", type="rate")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Multiply each ratio in column (b) by the amount on line C above, and enter the result in column (c)."
    )
    inst_a = instruction(
        "federal.source_documents.i8582.section_0039",
        "Enter as a positive amount Part I, line 3, of"
    )
    if ratio is None:
        return no_value(evidence=[inst, inst_a])
    line_a = dollars(0)
    if line_3 < dollars(0):
        line_a = -line_3
    line_c = max(dollars(0), line_a - line_9)
    return value(round_cents(line_c * ratio), evidence=[inst, inst_a])


@field_rule(target="federal.source_documents.f8582.page_2.field_90", type="text", mode="calculated", provides="unallowed_loss_allocation_activity_5_name")
def unallowed_loss_allocation_activity_name_occurrence_5(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    n1 = field(context, "federal.source_documents.f8582.page_1.field_20", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_1.field_26", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_1.field_32", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_1.field_38", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_1.field_44", type="text")
    n6 = field(context, "federal.source_documents.f8582.page_2.field_1", type="text")
    n7 = field(context, "federal.source_documents.f8582.page_2.field_7", type="text")
    n8 = field(context, "federal.source_documents.f8582.page_2.field_13", type="text")
    n9 = field(context, "federal.source_documents.f8582.page_2.field_19", type="text")
    n10 = field(context, "federal.source_documents.f8582.page_2.field_25", type="text")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n6
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n7
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n8
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n9
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = n10
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_91", type="text", mode="user_entry")
def unallowed_loss_allocation_activity_form_or_schedule_occurrence_5(context):
    val = fact(
        context,
        "unallowed_loss_allocation_activity_form_or_schedule.activity_5",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions)"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0039",
                "On Part VII, enter the name of each activity and the form or schedule and line number on which the loss will be reported."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_2.field_92", type="money", mode="calculated", provides="unallowed_loss_allocation_activity_5_loss")
def unallowed_loss_allocation_activity_5_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0039", "Column (a). Enter the amounts, if any, from column (d) of Part VI (from column (e) of Part IV and any prior-year unallowed CRD included in Part I, line 3, if you didn’t have to complete Part VI). Also enter the losses, if any, from column (e) of Part V.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    seen = 0
    result = None
    if r1 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = r1
    if r2 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = r2
    if r3 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = r3
    if r4 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = r4
    if r5 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = r5
    if v1 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = v1
    if v2 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = v2
    if v3 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = v3
    if v4 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = v4
    if v5 > dollars(0):
        seen = seen + 1
        if seen == 5:
            result = v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_93", type="rate", mode="calculated", provides="unallowed_loss_allocation_activity_5_ratio")
def unallowed_loss_allocation_activity_5_ratio(context):
    inst = instruction("federal.source_documents.i8582.section_0039", "Column (b). Divide each of the individual losses shown in column (a) by the total of all the losses in column (a) and enter this ratio for each activity in column (b).")
    l1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money", blank="zero")
    l2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money", blank="zero")
    l3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money", blank="zero")
    l4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money", blank="zero")
    own = field(context, "federal.source_documents.f8582.page_2.field_92", type="money", blank="zero")
    line_9_ref = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9_ref > dollars(0):
        all_r = (
            field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
        )
    else:
        all_r = (
            field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
            + field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
        )
    all_v = (
        field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
        + field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    )
    crd_raw = fact(
        context,
        "prior_year_unallowed_crd_rental_real_estate",
        type="money",
        label="Prior-year unallowed commercial revitalization deduction from rental real estate activities",
    )
    crd_pos = abs(crd_raw) if crd_raw is not None and line_9_ref <= dollars(0) else dollars(0)
    total = max(l1 + l2 + l3 + l4 + own, all_r + all_v + crd_pos)
    if own <= dollars(0) or total <= dollars(0):
        return no_value(evidence=[inst])
    return value(own / total, evidence=[inst])


@field_rule(
    target="federal.source_documents.f8582.page_2.field_94",
    type="money",
    mode="calculated",
    provides="unallowed_loss_allocation_activity_5_unallowed_loss"
)
def unallowed_loss_allocation_activity_5_unallowed_loss(context):
    ratio = field(context, "federal.source_documents.f8582.page_2.field_93", type="rate")
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    inst_a = instruction(
        "federal.source_documents.i8582.section_0039",
        "A. Enter as a positive amount Part I, line 3, of"
    )
    inst_c = instruction(
        "federal.source_documents.i8582.section_0039",
        "C. Subtract line B from line A"
    )
    inst = instruction(
        "federal.source_documents.i8582.section_0039",
        "Multiply each ratio in column (b) by the amount on line C above, and enter the result in column (c)."
    )
    if ratio is None:
        return no_value(evidence=[inst])
    line_a = dollars(0)
    if line_3 < dollars(0):
        line_a = -line_3
    line_c = max(dollars(0), line_a - line_9)
    return value(round_cents(ratio * line_c), evidence=[inst_a, inst_c, inst])


@field_rule(target="federal.source_documents.f8582.page_2.field_95", type="money", mode="calculated", provides="unallowed_loss_allocation_total_loss")
def unallowed_loss_allocation_total_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_96", type="rate", mode="informational")
def unallowed_loss_allocation_total_ratio(context):
    return no_value(evidence=[embedded('1.00')])


@field_rule(target="federal.source_documents.f8582.page_2.field_97", type="money", mode="calculated", provides="unallowed_loss_allocation_total_unallowed_loss")
def unallowed_loss_allocation_total_unallowed_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_74", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_79", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_84", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_89", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_94", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_98", type="text", mode="calculated", provides="allowed_loss_activity_1_name")
def allowed_loss_activity_name_activity_1(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_n1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_n2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_n3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_n4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_n5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_99", type="text", mode="calculated", provides="allowed_loss_activity_1_form_or_schedule")
def allowed_loss_activity_form_or_schedule_activity_1(context):
    ev = [embedded("Form or schedule and line number to be reported on (see instructions)")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_71", type="text")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_76", type="text")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_81", type="text")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_86", type="text")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_91", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_100", type="money", mode="calculated", provides="allowed_loss_activity_1_loss")
def allowed_loss_activity_1_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (a). Enter the net loss plus the prior-year unallowed loss for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    bc1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    bc2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    bc3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    bc4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    bc5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    bc6 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    bc7 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    bc8 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    bc9 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    bc10 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    p7_v1 = None
    p7_v2 = None
    p7_v3 = None
    p7_v4 = None
    p7_v5 = None
    c_idx = 0
    if r1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc1
        elif c_idx == 2: p7_v2 = bc1
        elif c_idx == 3: p7_v3 = bc1
        elif c_idx == 4: p7_v4 = bc1
        elif c_idx == 5: p7_v5 = bc1
    if r2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc2
        elif c_idx == 2: p7_v2 = bc2
        elif c_idx == 3: p7_v3 = bc2
        elif c_idx == 4: p7_v4 = bc2
        elif c_idx == 5: p7_v5 = bc2
    if r3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc3
        elif c_idx == 2: p7_v2 = bc3
        elif c_idx == 3: p7_v3 = bc3
        elif c_idx == 4: p7_v4 = bc3
        elif c_idx == 5: p7_v5 = bc3
    if r4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc4
        elif c_idx == 2: p7_v2 = bc4
        elif c_idx == 3: p7_v3 = bc4
        elif c_idx == 4: p7_v4 = bc4
        elif c_idx == 5: p7_v5 = bc4
    if r5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc5
        elif c_idx == 2: p7_v2 = bc5
        elif c_idx == 3: p7_v3 = bc5
        elif c_idx == 4: p7_v4 = bc5
        elif c_idx == 5: p7_v5 = bc5
    if v1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc6
        elif c_idx == 2: p7_v2 = bc6
        elif c_idx == 3: p7_v3 = bc6
        elif c_idx == 4: p7_v4 = bc6
        elif c_idx == 5: p7_v5 = bc6
    if v2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc7
        elif c_idx == 2: p7_v2 = bc7
        elif c_idx == 3: p7_v3 = bc7
        elif c_idx == 4: p7_v4 = bc7
        elif c_idx == 5: p7_v5 = bc7
    if v3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc8
        elif c_idx == 2: p7_v2 = bc8
        elif c_idx == 3: p7_v3 = bc8
        elif c_idx == 4: p7_v4 = bc8
        elif c_idx == 5: p7_v5 = bc8
    if v4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc9
        elif c_idx == 2: p7_v2 = bc9
        elif c_idx == 3: p7_v3 = bc9
        elif c_idx == 4: p7_v4 = bc9
        elif c_idx == 5: p7_v5 = bc9
    if v5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc10
        elif c_idx == 2: p7_v2 = bc10
        elif c_idx == 3: p7_v3 = bc10
        elif c_idx == 4: p7_v4 = bc10
        elif c_idx == 5: p7_v5 = bc10
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_101", type="money", mode="calculated", provides="allowed_loss_activity_unallowed_loss")
def allowed_loss_activity_1_unallowed_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (b). Enter the unallowed loss from Part VII, column (c), for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_74", type="money")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_79", type="money")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_84", type="money")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_89", type="money")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_94", type="money")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 1:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_102", type="money", mode="calculated", provides="allowed_loss_activity_allowed_loss")
def allowed_loss_activity_1_allowed_loss(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (c). Subtract column (b) from column (a). These are the allowed losses to report on your forms and schedules.")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_100", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    col_b = field(context, "federal.source_documents.f8582.page_2.field_101", type="money", blank="zero")
    return value(col_a - col_b, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_103", type="text", mode="calculated", provides="allowed_loss_activity_2_name")
def allowed_loss_activity_name_activity_2(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_n1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_n2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_n3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_n4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_n5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_104", type="text", mode="calculated", provides="allowed_loss_activity_2_form_or_schedule")
def allowed_loss_activity_form_or_schedule_activity_2(context):
    ev = [embedded("Form or schedule and line number to be reported on (see instructions)")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_71", type="text")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_76", type="text")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_81", type="text")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_86", type="text")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_91", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_105", type="money", mode="calculated", provides="allowed_loss_activity_2_loss")
def allowed_loss_activity_2_loss_column_a(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (a). Enter the net loss plus the prior-year unallowed loss for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    bc1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    bc2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    bc3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    bc4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    bc5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    bc6 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    bc7 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    bc8 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    bc9 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    bc10 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    p7_v1 = None
    p7_v2 = None
    p7_v3 = None
    p7_v4 = None
    p7_v5 = None
    c_idx = 0
    if r1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc1
        elif c_idx == 2: p7_v2 = bc1
        elif c_idx == 3: p7_v3 = bc1
        elif c_idx == 4: p7_v4 = bc1
        elif c_idx == 5: p7_v5 = bc1
    if r2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc2
        elif c_idx == 2: p7_v2 = bc2
        elif c_idx == 3: p7_v3 = bc2
        elif c_idx == 4: p7_v4 = bc2
        elif c_idx == 5: p7_v5 = bc2
    if r3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc3
        elif c_idx == 2: p7_v2 = bc3
        elif c_idx == 3: p7_v3 = bc3
        elif c_idx == 4: p7_v4 = bc3
        elif c_idx == 5: p7_v5 = bc3
    if r4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc4
        elif c_idx == 2: p7_v2 = bc4
        elif c_idx == 3: p7_v3 = bc4
        elif c_idx == 4: p7_v4 = bc4
        elif c_idx == 5: p7_v5 = bc4
    if r5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc5
        elif c_idx == 2: p7_v2 = bc5
        elif c_idx == 3: p7_v3 = bc5
        elif c_idx == 4: p7_v4 = bc5
        elif c_idx == 5: p7_v5 = bc5
    if v1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc6
        elif c_idx == 2: p7_v2 = bc6
        elif c_idx == 3: p7_v3 = bc6
        elif c_idx == 4: p7_v4 = bc6
        elif c_idx == 5: p7_v5 = bc6
    if v2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc7
        elif c_idx == 2: p7_v2 = bc7
        elif c_idx == 3: p7_v3 = bc7
        elif c_idx == 4: p7_v4 = bc7
        elif c_idx == 5: p7_v5 = bc7
    if v3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc8
        elif c_idx == 2: p7_v2 = bc8
        elif c_idx == 3: p7_v3 = bc8
        elif c_idx == 4: p7_v4 = bc8
        elif c_idx == 5: p7_v5 = bc8
    if v4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc9
        elif c_idx == 2: p7_v2 = bc9
        elif c_idx == 3: p7_v3 = bc9
        elif c_idx == 4: p7_v4 = bc9
        elif c_idx == 5: p7_v5 = bc9
    if v5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc10
        elif c_idx == 2: p7_v2 = bc10
        elif c_idx == 3: p7_v3 = bc10
        elif c_idx == 4: p7_v4 = bc10
        elif c_idx == 5: p7_v5 = bc10
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_106", type="money", mode="calculated", provides="allowed_loss_activity_2_unallowed_loss")
def allowed_loss_activity_2_unallowed_loss_column_b(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (b). Enter the unallowed loss from Part VII, column (c), for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_74", type="money")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_79", type="money")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_84", type="money")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_89", type="money")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_94", type="money")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 2:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_107", type="money", mode="calculated", provides="allowed_loss_activity_2_allowed_loss")
def allowed_loss_activity_2_allowed_loss_column_c(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (c). Subtract column (b) from column (a). These are the allowed losses to report on your forms and schedules.")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_105", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    col_b = field(context, "federal.source_documents.f8582.page_2.field_106", type="money", blank="zero")
    return value(col_a - col_b, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_108", type="text", mode="calculated", provides="allowed_loss_activity_3_name")
def allowed_loss_activity_name_activity_3(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_n1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_n2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_n3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_n4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_n5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_109", type="text", mode="calculated", provides="allowed_loss_activity_3_form_or_schedule")
def allowed_loss_activity_form_or_schedule_activity_3(context):
    ev = [embedded("Form or schedule and line number to be reported on (see instructions)")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_71", type="text")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_76", type="text")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_81", type="text")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_86", type="text")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_91", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_110", type="money", mode="calculated", provides="allowed_loss_activity_3_loss")
def allowed_loss_activity_3_loss_column_a(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (a). Enter the net loss plus the prior-year unallowed loss for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    bc1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    bc2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    bc3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    bc4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    bc5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    bc6 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    bc7 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    bc8 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    bc9 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    bc10 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    p7_v1 = None
    p7_v2 = None
    p7_v3 = None
    p7_v4 = None
    p7_v5 = None
    c_idx = 0
    if r1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc1
        elif c_idx == 2: p7_v2 = bc1
        elif c_idx == 3: p7_v3 = bc1
        elif c_idx == 4: p7_v4 = bc1
        elif c_idx == 5: p7_v5 = bc1
    if r2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc2
        elif c_idx == 2: p7_v2 = bc2
        elif c_idx == 3: p7_v3 = bc2
        elif c_idx == 4: p7_v4 = bc2
        elif c_idx == 5: p7_v5 = bc2
    if r3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc3
        elif c_idx == 2: p7_v2 = bc3
        elif c_idx == 3: p7_v3 = bc3
        elif c_idx == 4: p7_v4 = bc3
        elif c_idx == 5: p7_v5 = bc3
    if r4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc4
        elif c_idx == 2: p7_v2 = bc4
        elif c_idx == 3: p7_v3 = bc4
        elif c_idx == 4: p7_v4 = bc4
        elif c_idx == 5: p7_v5 = bc4
    if r5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc5
        elif c_idx == 2: p7_v2 = bc5
        elif c_idx == 3: p7_v3 = bc5
        elif c_idx == 4: p7_v4 = bc5
        elif c_idx == 5: p7_v5 = bc5
    if v1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc6
        elif c_idx == 2: p7_v2 = bc6
        elif c_idx == 3: p7_v3 = bc6
        elif c_idx == 4: p7_v4 = bc6
        elif c_idx == 5: p7_v5 = bc6
    if v2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc7
        elif c_idx == 2: p7_v2 = bc7
        elif c_idx == 3: p7_v3 = bc7
        elif c_idx == 4: p7_v4 = bc7
        elif c_idx == 5: p7_v5 = bc7
    if v3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc8
        elif c_idx == 2: p7_v2 = bc8
        elif c_idx == 3: p7_v3 = bc8
        elif c_idx == 4: p7_v4 = bc8
        elif c_idx == 5: p7_v5 = bc8
    if v4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc9
        elif c_idx == 2: p7_v2 = bc9
        elif c_idx == 3: p7_v3 = bc9
        elif c_idx == 4: p7_v4 = bc9
        elif c_idx == 5: p7_v5 = bc9
    if v5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc10
        elif c_idx == 2: p7_v2 = bc10
        elif c_idx == 3: p7_v3 = bc10
        elif c_idx == 4: p7_v4 = bc10
        elif c_idx == 5: p7_v5 = bc10
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_111", type="money", mode="calculated", provides="allowed_loss_activity_3_unallowed_loss")
def allowed_loss_activity_3_unallowed_loss_column_b(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (b). Enter the unallowed loss from Part VII, column (c), for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_74", type="money")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_79", type="money")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_84", type="money")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_89", type="money")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_94", type="money")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 3:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_112", type="money", mode="calculated", provides="allowed_loss_activity_3_allowed_loss")
def allowed_loss_activity_3_allowed_loss_column_c(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (c). Subtract column (b) from column (a). These are the allowed losses to report on your forms and schedules.")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_110", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    col_b = field(context, "federal.source_documents.f8582.page_2.field_111", type="money", blank="zero")
    return value(col_a - col_b, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_113", type="text", mode="calculated", provides="allowed_loss_activity_4_name")
def allowed_loss_activity_name_activity_4(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_n1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_n2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_n3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_n4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_n5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_114", type="text", mode="calculated", provides="allowed_loss_activity_4_form_or_schedule")
def allowed_loss_activity_form_or_schedule_activity_4(context):
    ev = [embedded("Form or schedule and line number to be reported on (see instructions)")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_71", type="text")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_76", type="text")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_81", type="text")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_86", type="text")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_91", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_115", type="money", mode="calculated", provides="allowed_loss_activity_4_loss")
def allowed_loss_activity_4_loss_column_a(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (a). Enter the net loss plus the prior-year unallowed loss for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    bc1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    bc2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    bc3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    bc4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    bc5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    bc6 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    bc7 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    bc8 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    bc9 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    bc10 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    p7_v1 = None
    p7_v2 = None
    p7_v3 = None
    p7_v4 = None
    p7_v5 = None
    c_idx = 0
    if r1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc1
        elif c_idx == 2: p7_v2 = bc1
        elif c_idx == 3: p7_v3 = bc1
        elif c_idx == 4: p7_v4 = bc1
        elif c_idx == 5: p7_v5 = bc1
    if r2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc2
        elif c_idx == 2: p7_v2 = bc2
        elif c_idx == 3: p7_v3 = bc2
        elif c_idx == 4: p7_v4 = bc2
        elif c_idx == 5: p7_v5 = bc2
    if r3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc3
        elif c_idx == 2: p7_v2 = bc3
        elif c_idx == 3: p7_v3 = bc3
        elif c_idx == 4: p7_v4 = bc3
        elif c_idx == 5: p7_v5 = bc3
    if r4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc4
        elif c_idx == 2: p7_v2 = bc4
        elif c_idx == 3: p7_v3 = bc4
        elif c_idx == 4: p7_v4 = bc4
        elif c_idx == 5: p7_v5 = bc4
    if r5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc5
        elif c_idx == 2: p7_v2 = bc5
        elif c_idx == 3: p7_v3 = bc5
        elif c_idx == 4: p7_v4 = bc5
        elif c_idx == 5: p7_v5 = bc5
    if v1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc6
        elif c_idx == 2: p7_v2 = bc6
        elif c_idx == 3: p7_v3 = bc6
        elif c_idx == 4: p7_v4 = bc6
        elif c_idx == 5: p7_v5 = bc6
    if v2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc7
        elif c_idx == 2: p7_v2 = bc7
        elif c_idx == 3: p7_v3 = bc7
        elif c_idx == 4: p7_v4 = bc7
        elif c_idx == 5: p7_v5 = bc7
    if v3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc8
        elif c_idx == 2: p7_v2 = bc8
        elif c_idx == 3: p7_v3 = bc8
        elif c_idx == 4: p7_v4 = bc8
        elif c_idx == 5: p7_v5 = bc8
    if v4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc9
        elif c_idx == 2: p7_v2 = bc9
        elif c_idx == 3: p7_v3 = bc9
        elif c_idx == 4: p7_v4 = bc9
        elif c_idx == 5: p7_v5 = bc9
    if v5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc10
        elif c_idx == 2: p7_v2 = bc10
        elif c_idx == 3: p7_v3 = bc10
        elif c_idx == 4: p7_v4 = bc10
        elif c_idx == 5: p7_v5 = bc10
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_116", type="money", mode="calculated", provides="allowed_loss_activity_4_unallowed_loss")
def allowed_loss_activity_4_unallowed_loss_column_b(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (b). Enter the unallowed loss from Part VII, column (c), for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_74", type="money")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_79", type="money")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_84", type="money")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_89", type="money")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_94", type="money")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 4:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_117", type="money", mode="calculated", provides="allowed_loss_activity_4_allowed_loss")
def allowed_loss_activity_4_allowed_loss_column_c(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (c). Subtract column (b) from column (a). These are the allowed losses to report on your forms and schedules.")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_115", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    col_b = field(context, "federal.source_documents.f8582.page_2.field_116", type="money", blank="zero")
    return value(col_a - col_b, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_118", type="text", mode="calculated", provides="allowed_loss_activity_5_name")
def allowed_loss_activity_name_occurrence_5(context):
    ev = [embedded("Name of activity")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_n1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_n2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_n3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_n4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_n5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_119", type="text", mode="calculated", provides="allowed_loss_activity_5_form_or_schedule")
def allowed_loss_activity_form_or_schedule_occurrence_5(context):
    ev = [embedded("Form or schedule and line number to be reported on (see instructions)")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_71", type="text")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_76", type="text")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_81", type="text")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_86", type="text")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_91", type="text")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_120", type="money", mode="calculated", provides="allowed_loss_activity_5_loss")
def allowed_loss_activity_5_loss_column_a(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (a). Enter the net loss plus the prior-year unallowed loss for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    line_9 = field(context, "federal.source_documents.f8582.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        r1 = field(context, "federal.source_documents.f8582.page_2.field_41", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_2.field_47", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_2.field_53", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_2.field_59", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_2.field_65", type="money", blank="zero")
    else:
        r1 = field(context, "federal.source_documents.f8582.page_1.field_25", type="money", blank="zero")
        r2 = field(context, "federal.source_documents.f8582.page_1.field_31", type="money", blank="zero")
        r3 = field(context, "federal.source_documents.f8582.page_1.field_37", type="money", blank="zero")
        r4 = field(context, "federal.source_documents.f8582.page_1.field_43", type="money", blank="zero")
        r5 = field(context, "federal.source_documents.f8582.page_1.field_49", type="money", blank="zero")
    v1 = field(context, "federal.source_documents.f8582.page_2.field_6", type="money", blank="zero")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_12", type="money", blank="zero")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_18", type="money", blank="zero")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_24", type="money", blank="zero")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_30", type="money", blank="zero")
    bc1 = field(context, "federal.source_documents.f8582.page_1.field_22", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_23", type="money", blank="zero")
    bc2 = field(context, "federal.source_documents.f8582.page_1.field_28", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_29", type="money", blank="zero")
    bc3 = field(context, "federal.source_documents.f8582.page_1.field_34", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_35", type="money", blank="zero")
    bc4 = field(context, "federal.source_documents.f8582.page_1.field_40", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_41", type="money", blank="zero")
    bc5 = field(context, "federal.source_documents.f8582.page_1.field_46", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_1.field_47", type="money", blank="zero")
    bc6 = field(context, "federal.source_documents.f8582.page_2.field_3", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_4", type="money", blank="zero")
    bc7 = field(context, "federal.source_documents.f8582.page_2.field_9", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_10", type="money", blank="zero")
    bc8 = field(context, "federal.source_documents.f8582.page_2.field_15", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_16", type="money", blank="zero")
    bc9 = field(context, "federal.source_documents.f8582.page_2.field_21", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_22", type="money", blank="zero")
    bc10 = field(context, "federal.source_documents.f8582.page_2.field_27", type="money", blank="zero") + field(context, "federal.source_documents.f8582.page_2.field_28", type="money", blank="zero")
    p7_v1 = None
    p7_v2 = None
    p7_v3 = None
    p7_v4 = None
    p7_v5 = None
    c_idx = 0
    if r1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc1
        elif c_idx == 2: p7_v2 = bc1
        elif c_idx == 3: p7_v3 = bc1
        elif c_idx == 4: p7_v4 = bc1
        elif c_idx == 5: p7_v5 = bc1
    if r2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc2
        elif c_idx == 2: p7_v2 = bc2
        elif c_idx == 3: p7_v3 = bc2
        elif c_idx == 4: p7_v4 = bc2
        elif c_idx == 5: p7_v5 = bc2
    if r3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc3
        elif c_idx == 2: p7_v2 = bc3
        elif c_idx == 3: p7_v3 = bc3
        elif c_idx == 4: p7_v4 = bc3
        elif c_idx == 5: p7_v5 = bc3
    if r4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc4
        elif c_idx == 2: p7_v2 = bc4
        elif c_idx == 3: p7_v3 = bc4
        elif c_idx == 4: p7_v4 = bc4
        elif c_idx == 5: p7_v5 = bc4
    if r5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc5
        elif c_idx == 2: p7_v2 = bc5
        elif c_idx == 3: p7_v3 = bc5
        elif c_idx == 4: p7_v4 = bc5
        elif c_idx == 5: p7_v5 = bc5
    if v1 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc6
        elif c_idx == 2: p7_v2 = bc6
        elif c_idx == 3: p7_v3 = bc6
        elif c_idx == 4: p7_v4 = bc6
        elif c_idx == 5: p7_v5 = bc6
    if v2 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc7
        elif c_idx == 2: p7_v2 = bc7
        elif c_idx == 3: p7_v3 = bc7
        elif c_idx == 4: p7_v4 = bc7
        elif c_idx == 5: p7_v5 = bc7
    if v3 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc8
        elif c_idx == 2: p7_v2 = bc8
        elif c_idx == 3: p7_v3 = bc8
        elif c_idx == 4: p7_v4 = bc8
        elif c_idx == 5: p7_v5 = bc8
    if v4 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc9
        elif c_idx == 2: p7_v2 = bc9
        elif c_idx == 3: p7_v3 = bc9
        elif c_idx == 4: p7_v4 = bc9
        elif c_idx == 5: p7_v5 = bc9
    if v5 > dollars(0):
        c_idx = c_idx + 1
        if c_idx == 1: p7_v1 = bc10
        elif c_idx == 2: p7_v2 = bc10
        elif c_idx == 3: p7_v3 = bc10
        elif c_idx == 4: p7_v4 = bc10
        elif c_idx == 5: p7_v5 = bc10
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_121", type="money", mode="calculated", provides="allowed_loss_activity_5_unallowed_loss")
def allowed_loss_activity_5_unallowed_loss_column_b(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (b). Enter the unallowed loss from Part VII, column (c), for each activity.")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    if line_3 >= dollars(0):
        return no_value(evidence=ev)
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    p7_a1 = field(context, "federal.source_documents.f8582.page_2.field_72", type="money")
    p7_a2 = field(context, "federal.source_documents.f8582.page_2.field_77", type="money")
    p7_a3 = field(context, "federal.source_documents.f8582.page_2.field_82", type="money")
    p7_a4 = field(context, "federal.source_documents.f8582.page_2.field_87", type="money")
    p7_a5 = field(context, "federal.source_documents.f8582.page_2.field_92", type="money")
    p7_n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    p7_n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    p7_n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    p7_n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    p7_n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    p7_v1 = field(context, "federal.source_documents.f8582.page_2.field_74", type="money")
    p7_v2 = field(context, "federal.source_documents.f8582.page_2.field_79", type="money")
    p7_v3 = field(context, "federal.source_documents.f8582.page_2.field_84", type="money")
    p7_v4 = field(context, "federal.source_documents.f8582.page_2.field_89", type="money")
    p7_v5 = field(context, "federal.source_documents.f8582.page_2.field_94", type="money")
    kept = 0
    result = None
    if p7_a1 is not None and p7_a1 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n1 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v1
    if p7_a2 is not None and p7_a2 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n2 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v2
    if p7_a3 is not None and p7_a3 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n3 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v3
    if p7_a4 is not None and p7_a4 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n4 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v4
    if p7_a5 is not None and p7_a5 > dollars(0):
        if not (p9_name is not None and p9_name != "" and p7_n5 == p9_name):
            kept = kept + 1
            if kept == 5:
                result = p7_v5
    if result is None:
        return no_value(evidence=ev)
    return value(result, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_122", type="money", mode="calculated", provides="allowed_loss_activity_5_allowed_loss")
def allowed_loss_activity_5_allowed_loss_column_c(context):
    ev = [instruction("federal.source_documents.i8582.section_0040", "Column (c). Subtract column (b) from column (a). These are the allowed losses to report on your forms and schedules.")]
    col_a = field(context, "federal.source_documents.f8582.page_2.field_120", type="money")
    if col_a is None:
        return no_value(evidence=ev)
    col_b = field(context, "federal.source_documents.f8582.page_2.field_121", type="money", blank="zero")
    return value(col_a - col_b, evidence=ev)

@field_rule(target="federal.source_documents.f8582.page_2.field_123", type="money", mode="calculated", provides="allowed_loss_total_loss")
def allowed_loss_total_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_100", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_105", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_110", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_115", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_120", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_124", type="money", mode="calculated", provides="allowed_loss_total_unallowed_loss")
def allowed_loss_total_unallowed_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_101", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_106", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_111", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_116", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_121", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_2.field_125", type="money", mode="calculated", provides="allowed_loss_total_allowed_loss")
def allowed_loss_total_allowed_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_2.field_102", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_2.field_107", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_2.field_112", type="money")
    v4 = field(context, "federal.source_documents.f8582.page_2.field_117", type="money")
    v5 = field(context, "federal.source_documents.f8582.page_2.field_122", type="money")
    if v1 is None and v2 is None and v3 is None and v4 is None and v5 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3, v4, v5):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(
    target="federal.source_documents.f8582.page_3.field_1",
    type="text",
    mode="user_entry"
)
def multiple_forms_activity_name(context):
    val = fact(context, "multiple_forms_activity_name", type="text", label="Name of activity:")
    return value(val, evidence=[embedded("Name of activity:")])


@field_rule(
    target="federal.source_documents.f8582.page_3.field_2",
    type="text",
    mode="user_entry"
)
def multiple_forms_activity_form_or_schedule_occurrence_1(context):
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.occurrence_1",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions):"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "In Part IX, enter the form or schedule and line number on the dotted line above each line 1a (for example, Schedule D, line 12, to report a long-term capital loss from a partnership)."
            )
        ]
    )

@field_rule(target="federal.source_documents.f8582.page_3.field_3", type="money", mode="user_entry")
def multiple_forms_activity_net_loss_occurrence_1(context):
    val = fact(
        context,
        "multiple_forms_activity_net_loss.occurrence_1",
        type="money",
        label="Net loss plus prior year unallowed loss from form or schedule",
        description="Net loss plus any prior-year unallowed loss from the activity that is reported on this same form or schedule (or same part)."
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "Line 1a, column (a). Enter the net loss plus any prior-year unallowed loss from the activity that’s reported on the same form or, in the case of Form 4797 and Form 8949, the same part."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_3.field_4", type="money", mode="user_entry")
def multiple_forms_activity_net_income_occurrence_1(context):
    val = fact(
        context,
        "multiple_forms_activity_net_income.occurrence_1",
        type="money",
        label="Net income from form or schedule",
        description="Net income from the activity reported on the same form or schedule (or same part) as the loss on line 1a."
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "Line 1b, column (a). Enter any net income from the activity that’s reported on the same form or schedule (or on the same part of the same form or schedule) as the loss on line 1a, column (a)."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_3.field_5", type="money", mode="calculated", provides="multiple_forms_activity_subtotal_loss")
def multiple_forms_activity_subtotal_loss(context):
    ev = [embedded("c Subtract line 1b from line 1a. If zero or less, enter -0-"), instruction("federal.source_documents.i8582.section_0042", "Column (b). Subtract line 1b, column (a), from line 1a, column (a), and enter the result in column (b).")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    if line_3 >= dollars(0) or p9_name is None or p9_name == "":
        return no_value(evidence=ev)
    frm = field(context, "federal.source_documents.f8582.page_3.field_2", type="text")
    raw_1a = field(context, "federal.source_documents.f8582.page_3.field_3", type="money")
    raw_1b = field(context, "federal.source_documents.f8582.page_3.field_4", type="money")
    if (frm is None or frm == "") and raw_1a is None and raw_1b is None:
        return no_value(evidence=ev)
    l1a = raw_1a if raw_1a is not None else dollars(0)
    l1b = raw_1b if raw_1b is not None else dollars(0)
    return value(max(dollars(0), l1a - l1b), evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_3.field_6", type="rate", mode="calculated", provides="multiple_forms_activity_ratio")
def multiple_forms_activity_ratio(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (c). Divide each of the losses entered in column (b) by the total of column (b) and enter the ratio in column (c).")
    own = field(context, "federal.source_documents.f8582.page_3.field_5", type="money")
    if own is None:
        return no_value(evidence=[inst])
    b1 = field(context, "federal.source_documents.f8582.page_3.field_5", type="money", blank="zero")
    b2 = field(context, "federal.source_documents.f8582.page_3.field_12", type="money", blank="zero")
    b3 = field(context, "federal.source_documents.f8582.page_3.field_19", type="money", blank="zero")
    total = b1 + b2 + b3
    if total == dollars(0):
        return no_value(evidence=[inst])
    return value(own / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_3.field_7", type="money", mode="calculated", provides="multiple_forms_activity_unallowed_loss")
def multiple_forms_activity_unallowed_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (d). Multiply the unallowed loss for this activity, found in Part VII, column (c), by each ratio in column (c) of Part IX.")
    zero_inst = instruction("federal.source_documents.i8582.section_0042", "If -0- is entered in column (b) of Part IX, also enter -0- for that form or schedule in column (d).")
    col_b = field(context, "federal.source_documents.f8582.page_3.field_5", type="money")
    if col_b is None:
        return no_value(evidence=[inst])
    if col_b == dollars(0):
        return value(dollars(0), evidence=[zero_inst])
    name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    if name is None or name == "":
        return no_value(evidence=[inst])
    n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    unallowed = None
    if n1 is not None and n1 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_74", type="money", blank="zero")
    elif n2 is not None and n2 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_79", type="money", blank="zero")
    elif n3 is not None and n3 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_84", type="money", blank="zero")
    elif n4 is not None and n4 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_89", type="money", blank="zero")
    elif n5 is not None and n5 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_94", type="money", blank="zero")
    if unallowed is None:
        return no_value(evidence=[inst])
    ratio = field(context, "federal.source_documents.f8582.page_3.field_6", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    return value(round_cents(unallowed * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_3.field_8", type="money", mode="calculated", provides="multiple_forms_activity_allowed_loss")
def multiple_forms_activity_allowed_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (e). Subtract the amount in column (d) from the loss entered on line 1a, column (a).")
    col_d = field(context, "federal.source_documents.f8582.page_3.field_7", type="money")
    if col_d is None:
        return no_value(evidence=[inst])
    line_1a = field(context, "federal.source_documents.f8582.page_3.field_3", type="money", blank="zero")
    return value(line_1a - col_d, evidence=[inst])

@field_rule(
    target="federal.source_documents.f8582.page_3.field_9",
    type="text",
    mode="user_entry"
)
def multiple_forms_activity_form_or_schedule_occurrence_2(context):
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.occurrence_2",
        type="text",
        label="Form or schedule and line number to be reported on (see instructions):"
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "In Part IX, enter the form or schedule and line number on the dotted line above each line 1a (for example, Schedule D, line 12, to report a long-term capital loss from a partnership)."
            )
        ]
    )

@field_rule(target="federal.source_documents.f8582.page_3.field_10", type="money", mode="user_entry")
def multiple_forms_activity_net_loss_occurrence_2(context):
    val = fact(
        context,
        "multiple_forms_activity_net_loss.occurrence_2",
        type="money",
        label="Net loss plus prior year unallowed loss from form or schedule",
        description="Net loss plus any prior-year unallowed loss from the activity that is reported on this same form or schedule (or same part)."
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "Line 1a, column (a). Enter the net loss plus any prior-year unallowed loss from the activity that’s reported on the same form or, in the case of Form 4797 and Form 8949, the same part."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_3.field_11", type="money", mode="user_entry")
def multiple_forms_activity_net_income_occurrence_2(context):
    val = fact(
        context,
        "multiple_forms_activity_net_income.occurrence_2",
        type="money",
        label="Net income from form or schedule",
        description="Net income from the activity reported on the same form or schedule (or same part) as the loss on line 1a."
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "Line 1b, column (a). Enter any net income from the activity that’s reported on the same form or schedule (or on the same part of the same form or schedule) as the loss on line 1a, column (a)."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_3.field_12", type="money", mode="calculated", provides="multiple_forms_activity_2_subtotal_loss")
def multiple_forms_activity_2_subtotal_loss(context):
    ev = [embedded("c Subtract line 1b from line 1a. If zero or less, enter -0-"), instruction("federal.source_documents.i8582.section_0042", "Column (b). Subtract line 1b, column (a), from line 1a, column (a), and enter the result in column (b).")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    if line_3 >= dollars(0) or p9_name is None or p9_name == "":
        return no_value(evidence=ev)
    frm = field(context, "federal.source_documents.f8582.page_3.field_9", type="text")
    raw_1a = field(context, "federal.source_documents.f8582.page_3.field_10", type="money")
    raw_1b = field(context, "federal.source_documents.f8582.page_3.field_11", type="money")
    if (frm is None or frm == "") and raw_1a is None and raw_1b is None:
        return no_value(evidence=ev)
    l1a = raw_1a if raw_1a is not None else dollars(0)
    l1b = raw_1b if raw_1b is not None else dollars(0)
    return value(max(dollars(0), l1a - l1b), evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_3.field_13", type="rate", mode="calculated", provides="multiple_forms_activity_2_ratio")
def multiple_forms_activity_2_ratio(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (c). Divide each of the losses entered in column (b) by the total of column (b) and enter the ratio in column (c).")
    own = field(context, "federal.source_documents.f8582.page_3.field_12", type="money")
    if own is None:
        return no_value(evidence=[inst])
    b1 = field(context, "federal.source_documents.f8582.page_3.field_5", type="money", blank="zero")
    b2 = field(context, "federal.source_documents.f8582.page_3.field_12", type="money", blank="zero")
    b3 = field(context, "federal.source_documents.f8582.page_3.field_19", type="money", blank="zero")
    total = b1 + b2 + b3
    if total == dollars(0):
        return no_value(evidence=[inst])
    return value(own / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_3.field_14", type="money", mode="calculated", provides="multiple_forms_activity_2_unallowed_loss")
def multiple_forms_activity_2_unallowed_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (d). Multiply the unallowed loss for this activity, found in Part VII, column (c), by each ratio in column (c) of Part IX.")
    zero_inst = instruction("federal.source_documents.i8582.section_0042", "If -0- is entered in column (b) of Part IX, also enter -0- for that form or schedule in column (d).")
    col_b = field(context, "federal.source_documents.f8582.page_3.field_12", type="money")
    if col_b is None:
        return no_value(evidence=[inst])
    if col_b == dollars(0):
        return value(dollars(0), evidence=[zero_inst])
    name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    if name is None or name == "":
        return no_value(evidence=[inst])
    n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    unallowed = None
    if n1 is not None and n1 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_74", type="money", blank="zero")
    elif n2 is not None and n2 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_79", type="money", blank="zero")
    elif n3 is not None and n3 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_84", type="money", blank="zero")
    elif n4 is not None and n4 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_89", type="money", blank="zero")
    elif n5 is not None and n5 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_94", type="money", blank="zero")
    if unallowed is None:
        return no_value(evidence=[inst])
    ratio = field(context, "federal.source_documents.f8582.page_3.field_13", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    return value(round_cents(unallowed * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_3.field_15", type="money", mode="calculated", provides="multiple_forms_activity_2_allowed_loss")
def multiple_forms_activity_2_allowed_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (e). Subtract the amount in column (d) from the loss entered on line 1a, column (a).")
    col_d = field(context, "federal.source_documents.f8582.page_3.field_14", type="money")
    if col_d is None:
        return no_value(evidence=[inst])
    line_1a = field(context, "federal.source_documents.f8582.page_3.field_10", type="money", blank="zero")
    return value(line_1a - col_d, evidence=[inst])

@field_rule(
    target="federal.source_documents.f8582.page_3.field_16",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_form_or_schedule_occurrence_3(context):
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.occurrence_3",
        type="text",
        label=(
            "Form or schedule and line number to be reported on (see"
            " instructions):"
        ),
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "In Part IX, enter the form or schedule and line number on the"
                " dotted line above each line 1a (for example, Schedule D, line"
                " 12, to report a long-term capital loss from a partnership).",
            )
        ],
    )

@field_rule(target="federal.source_documents.f8582.page_3.field_17", type="money", mode="user_entry")
def multiple_forms_activity_net_loss_occurrence_3(context):
    val = fact(
        context,
        "multiple_forms_activity_net_loss.occurrence_3",
        type="money",
        label="Net loss plus prior year unallowed loss from form or schedule",
        description="Net loss plus any prior-year unallowed loss from the activity that is reported on this same form or schedule (or same part)."
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "Line 1a, column (a). Enter the net loss plus any prior-year unallowed loss from the activity that’s reported on the same form or, in the case of Form 4797 and Form 8949, the same part."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_3.field_18", type="money", mode="user_entry")
def multiple_forms_activity_net_income_occurrence_3(context):
    val = fact(
        context,
        "multiple_forms_activity_net_income.occurrence_3",
        type="money",
        label="Net income from form or schedule",
        description="Net income from the activity reported on the same form or schedule (or same part) as the loss on line 1a."
    )
    return value(
        val,
        evidence=[
            instruction(
                "federal.source_documents.i8582.section_0042",
                "Line 1b, column (a). Enter any net income from the activity that’s reported on the same form or schedule (or on the same part of the same form or schedule) as the loss on line 1a, column (a)."
            )
        ]
    )


@field_rule(target="federal.source_documents.f8582.page_3.field_19", type="money", mode="calculated", provides="multiple_forms_activity_3_subtotal_loss")
def multiple_forms_activity_3_subtotal_loss(context):
    ev = [embedded("c Subtract line 1b from line 1a. If zero or less, enter -0-"), instruction("federal.source_documents.i8582.section_0042", "Column (b). Subtract line 1b, column (a), from line 1a, column (a), and enter the result in column (b).")]
    line_3 = field(context, "federal.source_documents.f8582.page_1.field_11", type="money", blank="zero")
    p9_name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    if line_3 >= dollars(0) or p9_name is None or p9_name == "":
        return no_value(evidence=ev)
    frm = field(context, "federal.source_documents.f8582.page_3.field_16", type="text")
    raw_1a = field(context, "federal.source_documents.f8582.page_3.field_17", type="money")
    raw_1b = field(context, "federal.source_documents.f8582.page_3.field_18", type="money")
    if (frm is None or frm == "") and raw_1a is None and raw_1b is None:
        return no_value(evidence=ev)
    l1a = raw_1a if raw_1a is not None else dollars(0)
    l1b = raw_1b if raw_1b is not None else dollars(0)
    return value(max(dollars(0), l1a - l1b), evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_3.field_20", type="rate", mode="calculated", provides="multiple_forms_activity_3_ratio")
def multiple_forms_activity_3_ratio(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (c). Divide each of the losses entered in column (b) by the total of column (b) and enter the ratio in column (c).")
    own = field(context, "federal.source_documents.f8582.page_3.field_19", type="money")
    if own is None:
        return no_value(evidence=[inst])
    b1 = field(context, "federal.source_documents.f8582.page_3.field_5", type="money", blank="zero")
    b2 = field(context, "federal.source_documents.f8582.page_3.field_12", type="money", blank="zero")
    b3 = field(context, "federal.source_documents.f8582.page_3.field_19", type="money", blank="zero")
    total = b1 + b2 + b3
    if total == dollars(0):
        return no_value(evidence=[inst])
    return value(own / total, evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_3.field_21", type="money", mode="calculated", provides="multiple_forms_activity_3_unallowed_loss")
def multiple_forms_activity_3_unallowed_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (d). Multiply the unallowed loss for this activity, found in Part VII, column (c), by each ratio in column (c) of Part IX.")
    zero_inst = instruction("federal.source_documents.i8582.section_0042", "If -0- is entered in column (b) of Part IX, also enter -0- for that form or schedule in column (d).")
    col_b = field(context, "federal.source_documents.f8582.page_3.field_19", type="money")
    if col_b is None:
        return no_value(evidence=[inst])
    if col_b == dollars(0):
        return value(dollars(0), evidence=[zero_inst])
    name = field(context, "federal.source_documents.f8582.page_3.field_1", type="text")
    if name is None or name == "":
        return no_value(evidence=[inst])
    n1 = field(context, "federal.source_documents.f8582.page_2.field_70", type="text")
    n2 = field(context, "federal.source_documents.f8582.page_2.field_75", type="text")
    n3 = field(context, "federal.source_documents.f8582.page_2.field_80", type="text")
    n4 = field(context, "federal.source_documents.f8582.page_2.field_85", type="text")
    n5 = field(context, "federal.source_documents.f8582.page_2.field_90", type="text")
    unallowed = None
    if n1 is not None and n1 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_74", type="money", blank="zero")
    elif n2 is not None and n2 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_79", type="money", blank="zero")
    elif n3 is not None and n3 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_84", type="money", blank="zero")
    elif n4 is not None and n4 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_89", type="money", blank="zero")
    elif n5 is not None and n5 == name:
        unallowed = field(context, "federal.source_documents.f8582.page_2.field_94", type="money", blank="zero")
    if unallowed is None:
        return no_value(evidence=[inst])
    ratio = field(context, "federal.source_documents.f8582.page_3.field_20", type="rate")
    if ratio is None:
        return no_value(evidence=[inst])
    return value(round_cents(unallowed * ratio), evidence=[inst])


@field_rule(target="federal.source_documents.f8582.page_3.field_22", type="money", mode="calculated", provides="multiple_forms_activity_3_allowed_loss")
def multiple_forms_activity_3_allowed_loss(context):
    inst = instruction("federal.source_documents.i8582.section_0042", "Column (e). Subtract the amount in column (d) from the loss entered on line 1a, column (a).")
    col_d = field(context, "federal.source_documents.f8582.page_3.field_21", type="money")
    if col_d is None:
        return no_value(evidence=[inst])
    line_1a = field(context, "federal.source_documents.f8582.page_3.field_17", type="money", blank="zero")
    return value(line_1a - col_d, evidence=[inst])

@field_rule(target="federal.source_documents.f8582.page_3.field_23", type="money", mode="calculated", provides="multiple_forms_total_subtotal_loss")
def multiple_forms_total_subtotal_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_3.field_5", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_3.field_12", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_3.field_19", type="money")
    if v1 is None and v2 is None and v3 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_3.field_24", type="rate", mode="informational")
def multiple_forms_total_ratio(context):
    return no_value(evidence=[embedded('1.00')])


@field_rule(target="federal.source_documents.f8582.page_3.field_25", type="money", mode="calculated", provides="multiple_forms_total_unallowed_loss")
def multiple_forms_total_unallowed_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_3.field_7", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_3.field_14", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_3.field_21", type="money")
    if v1 is None and v2 is None and v3 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)


@field_rule(target="federal.source_documents.f8582.page_3.field_26", type="money", mode="calculated", provides="multiple_forms_total_allowed_loss")
def multiple_forms_total_allowed_loss(context):
    ev = [embedded("Total")]
    v1 = field(context, "federal.source_documents.f8582.page_3.field_8", type="money")
    v2 = field(context, "federal.source_documents.f8582.page_3.field_15", type="money")
    v3 = field(context, "federal.source_documents.f8582.page_3.field_22", type="money")
    if v1 is None and v2 is None and v3 is None:
        return no_value(evidence=ev)
    total = dollars(0)
    for x in (v1, v2, v3):
        if x is not None:
            total = total + x
    return value(total, evidence=ev)
