@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_as_shown_on_return(context):
    source = embedded("Name(s) as shown on tax return")
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    if name_540 is not None and name_540 != "":
        return value(name_540, evidence=[source])
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name_540nr is not None and name_540nr != "":
        return value(name_540nr, evidence=[source])
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on tax return",
        description="Name(s) as shown on your tax return.",
    )
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_identification_number(context):
    source = embedded("SSN, ITIN, FEIN, or CA corporation no.")
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    exemptions_540nr = semantic_value(
        context, "ca.form540nr.total_exemption_amount", type="money"
    )
    if (name_540nr is not None and name_540nr != "") or exemptions_540nr is not None:
        tin_540nr = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
            description="Your SSN or ITIN as shown on Form 540NR.",
        )
        if tin_540nr is None:
            return no_value(evidence=[source])
        return value(tin_540nr, evidence=[source])
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    exemptions_540 = semantic_value(context, "exemptions.total_amount", type="money")
    if (name_540 is not None and name_540 != "") or exemptions_540 is not None:
        tin_540 = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
            description="Your SSN or ITIN as shown on Form 540.",
        )
        if tin_540 is None:
            return no_value(evidence=[source])
        return value(tin_540, evidence=[source])
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="SSN, ITIN, FEIN, or CA corporation no.",
        description="Your SSN, ITIN, FEIN, or California corporation number as shown on your tax return.",
    )
    if tin is None:
        return no_value(evidence=[source])
    return value(tin, evidence=[source])

@field_rule(target='ca.source_documents.2025_3801.page_1.field_3', type='money', mode='calculated', provides='rental_real_estate_active_participation_net_income')
def line_1a_rental_active_participation_net_income(context):
    total = field(context, 'ca.source_documents.2025_3801.page_3.field_31', type='money')
    ev = [embedded('Activities with net income from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')]
    if total is None:
        return no_value(evidence=[embedded('Activities with net income from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')])
    return value(total, evidence=[embedded('Activities with net income from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')])

@field_rule(target='ca.source_documents.2025_3801.page_1.field_4', type='money', mode='calculated', provides='rental_real_estate_active_participation_net_loss')
def line_1b_rental_active_participation_net_loss(context):
    total = field(context, 'ca.source_documents.2025_3801.page_3.field_32', type='money')
    ev = [embedded('Activities with net loss from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')]
    if total is None:
        return no_value(evidence=[embedded('Activities with net loss from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')])
    return value(total, evidence=[embedded('Activities with net loss from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')])

@field_rule(target='ca.source_documents.2025_3801.page_1.field_5', type='money', mode='calculated', provides='rental_real_estate_active_participation_prior_year_unallowed_losses')
def line_1c_rental_active_participation_prior_year_unallowed(context):
    total = field(context, 'ca.source_documents.2025_3801.page_3.field_33', type='money')
    ev = [embedded('Prior year unallowed losses from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')]
    if total is None:
        return no_value(evidence=[embedded('Prior year unallowed losses from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')])
    return value(total, evidence=[embedded('Prior year unallowed losses from Part IV'), instruction('ca.source_documents.2025_3801_instructions.section_0020', 'Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.')])

@field_rule(target='ca.source_documents.2025_3801.page_1.field_6', type='money', mode='calculated', provides='rental_real_estate_active_participation_combined_net_income_or_loss')
def line_1d_rental_active_participation_combined(context):
    line_1a = field(context, 'ca.source_documents.2025_3801.page_1.field_3', type='money', blank='zero')
    line_1b = field(context, 'ca.source_documents.2025_3801.page_1.field_4', type='money', blank='zero')
    line_1c = field(context, 'ca.source_documents.2025_3801.page_1.field_5', type='money', blank='zero')
    ev = [embedded('Combine line 1a, line 1b, and line 1c')]
    return value(line_1a - line_1b - line_1c, evidence=[embedded('Combine line 1a, line 1b, and line 1c')])

@field_rule(target="ca.source_documents.2025_3801.page_1.field_7", type="money", mode="calculated", provides="other_passive_activities_net_income")
def line_2a_other_passive_net_income(context):
    total = field(context, "ca.source_documents.2025_3801.page_3.field_64", type="money")
    if total is None:
        return no_value(evidence=[embedded("Activities with net income from Part V"), instruction("ca.source_documents.2025_3801_instructions.section_0020", "Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.")])
    return value(total, evidence=[embedded("Activities with net income from Part V"), instruction("ca.source_documents.2025_3801_instructions.section_0020", "Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.")])


@field_rule(target="ca.source_documents.2025_3801.page_1.field_8", type="money", mode="calculated", provides="other_passive_activities_net_loss")
def line_2b_other_passive_net_loss(context):
    total = field(context, "ca.source_documents.2025_3801.page_3.field_65", type="money")
    if total is None:
        return no_value(evidence=[embedded("Activities with net loss from Part V"), instruction("ca.source_documents.2025_3801_instructions.section_0020", "Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.")])
    return value(total, evidence=[embedded("Activities with net loss from Part V"), instruction("ca.source_documents.2025_3801_instructions.section_0020", "Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.")])


@field_rule(target="ca.source_documents.2025_3801.page_1.field_9", type="money", mode="calculated", provides="other_passive_activities_prior_year_unallowed_losses")
def line_2c_other_passive_prior_year_unallowed(context):
    total = field(context, "ca.source_documents.2025_3801.page_3.field_66", type="money")
    if total is None:
        return no_value(evidence=[embedded("Prior year unallowed losses from Part V"), instruction("ca.source_documents.2025_3801_instructions.section_0020", "Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.")])
    return value(total, evidence=[embedded("Prior year unallowed losses from Part V"), instruction("ca.source_documents.2025_3801_instructions.section_0020", "Enter the amounts from form FTB 3801, Side 3, Part IV and Part V.")])


@field_rule(target="ca.source_documents.2025_3801.page_1.field_10", type="money", mode="calculated", provides="other_passive_activities_combined_net_income_or_loss")
def line_2d_other_passive_combined(context):
    line_2a = field(context, "ca.source_documents.2025_3801.page_1.field_7", type="money", blank="zero")
    line_2b = field(context, "ca.source_documents.2025_3801.page_1.field_8", type="money", blank="zero")
    line_2c = field(context, "ca.source_documents.2025_3801.page_1.field_9", type="money", blank="zero")
    return value(line_2a - line_2b - line_2c, evidence=[embedded("Combine line 2a, line 2b, and line 2c")])


@field_rule(target="ca.source_documents.2025_3801.page_1.field_11", type="money", mode="calculated", provides="passive_activities_total_net_income_or_loss")
def line_3_passive_total_combined(context):
    line_1d = field(context, "ca.source_documents.2025_3801.page_1.field_6", type="money", blank="zero")
    line_2d = field(context, "ca.source_documents.2025_3801.page_1.field_10", type="money", blank="zero")
    return value(line_1d + line_2d, evidence=[embedded("3 Combine line 1d and line 2d. If the result is net income or zero, see the instructions for line 3. If line 3 and")])

@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_12",
    type="money",
    mode="calculated",
    provides="rental_real_estate_smaller_loss",
)
def line_4_rental_real_estate_smaller_loss(context):
    line_1d = field(context, "ca.source_documents.2025_3801.page_1.field_6", type="money")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    ev_line_3 = embedded(
        "line 1d are losses, go to line 4. Otherwise, enter -0- on line 9 and go to line 10."
    )
    ev_line_4 = embedded("4 Enter the smaller of losses from line 1d or line 3")
    ev_positive = instruction(
        "ca.source_documents.2025_3801_instructions.section_0021",
        "Enter all numbers in Part II as positive amounts.",
    )
    if line_1d is None or line_3 is None:
        return no_value(evidence=[ev_line_3, ev_line_4])
    if line_1d >= dollars(0) or line_3 >= dollars(0):
        return no_value(evidence=[ev_line_3, ev_line_4])
    return value(
        min(abs(line_1d), abs(line_3)),
        evidence=[ev_line_3, ev_line_4, ev_positive],
    )


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_13",
    type="money",
    mode="calculated",
    provides="rental_real_estate_agi_phaseout_maximum_limit",
)
def line_5_rental_real_estate_agi_phaseout_limit(context):
    line_4 = field(context, "ca.source_documents.2025_3801.page_1.field_12", type="money")
    ev_form = embedded(
        "5 Enter $150,000. If married/RDP filing a separate tax return, see instructions"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3801_instructions.section_0021",
        "If you are married/RDPs ﬁling separate tax returns who lived apart at all times during the year, enter $75,000 on line 5\ninstead of $150,000. If you are married/RDPs ﬁling separate tax returns who lived together at any time during the\nyear, you are not eligible for this special allowance. You must enter -0- on line 9 and go to line 10.",
    )
    if line_4 is None:
        return no_value(evidence=[ev_form, ev_instr])
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    exemptions_540nr = semantic_value(
        context, "ca.form540nr.total_exemption_amount", type="money"
    )
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    exemptions_540 = semantic_value(context, "exemptions.total_amount", type="money")
    is_540nr = (
        ((name_540nr is not None and name_540nr != "") or exemptions_540nr is not None)
        and (name_540 is None or name_540 == "")
        and exemptions_540 is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Your California filing status on Form 540NR.",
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
            description="Your California filing status.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if status is None:
        return no_value(evidence=[ev_form, ev_instr])
    if status == "married_filing_separately":
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
            description="If married/RDP filing a separate tax return, did you and your spouse/RDP live apart at all times during the year?",
        )
        if lived_apart is None or not lived_apart:
            return no_value(evidence=[ev_form, ev_instr])
        return value(dollars(75000), evidence=[ev_form, ev_instr])
    return value(dollars(150000), evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_14",
    type="money",
    mode="user_entry",
)
def line_6_federal_modified_adjusted_gross_income(context):
    line_5 = field(context, "ca.source_documents.2025_3801.page_1.field_13", type="money")
    ev_form = embedded(
        "6 Enter federal modified adjusted gross income, but not less than zero."
    )
    ev_military = instruction(
        "ca.source_documents.2025_3801_instructions.section_0021",
        "If you are a military servicemember domiciled outside of California, subtract your military pay from your modiﬁed\nfederal adjusted gross income.",
    )
    ev_magi = instruction(
        "ca.source_documents.2025_3801_instructions.section_0021",
        "Enter your modiﬁed federal adjusted gross income from federal Form 8582, line 6. For RDPs, enter your federal\nmodiﬁed adjusted gross income from your reﬁgured federal Form 8582, line 6.",
    )
    if line_5 is None:
        return no_value(evidence=[ev_form, ev_magi])
    magi = fact(
        context,
        "federal_modified_adjusted_gross_income",
        type="money",
        label="Federal modified adjusted gross income (federal Form 8582, line 6)",
        description="Your federal modified adjusted gross income from federal Form 8582, line 6 (or refigured federal Form 8582, line 6 for RDPs; or Form 100S, line 20 without passive income or loss for S corporations).",
    )
    if magi is None:
        return no_value(evidence=[ev_form, ev_magi])
    is_military_outside_ca = fact(
        context,
        "military_personnel_domiciled_outside_california",
        type="boolean",
        label="Military personnel domiciled outside California",
        description="Are you a military servicemember domiciled outside of California?",
    )
    if is_military_outside_ca:
        military_pay = fact(
            context,
            "military_pay_included_in_federal_agi",
            type="money",
            label="Military pay included in federal AGI",
            description="Your military pay included in federal modified adjusted gross income.",
        )
        if military_pay is None:
            return no_value(evidence=[ev_form, ev_military, ev_magi])
        magi = magi - military_pay
        return value(max(dollars(0), magi), evidence=[ev_form, ev_military, ev_magi])
    return value(max(dollars(0), magi), evidence=[ev_form, ev_magi])


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_15",
    type="money",
    mode="calculated",
    provides="rental_real_estate_agi_phaseout_difference",
)
def line_7_rental_real_estate_agi_phaseout_difference(context):
    line_5 = field(context, "ca.source_documents.2025_3801.page_1.field_13", type="money")
    line_6 = field(context, "ca.source_documents.2025_3801.page_1.field_14", type="money")
    ev_skip = embedded(
        "If line 6 is greater than or equal to line 5, skip line 7 and line 8, enter -0-"
    )
    ev_line_7 = embedded("7 Subtract line 6 from line 5")
    if line_5 is None or line_6 is None:
        return no_value(evidence=[ev_skip, ev_line_7])
    if line_6 >= line_5:
        return no_value(evidence=[ev_skip, ev_line_7])
    return value(line_5 - line_6, evidence=[ev_line_7])


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_16",
    type="money",
    mode="calculated",
    provides="rental_real_estate_agi_phaseout_allowable_portion",
)
def line_8_rental_real_estate_agi_phaseout_allowable_portion(context):
    line_5 = field(context, "ca.source_documents.2025_3801.page_1.field_13", type="money")
    line_7 = field(context, "ca.source_documents.2025_3801.page_1.field_15", type="money")
    ev_line_8 = embedded("8 Multiply line 7 by 50% (.50). Do not enter more than $25,000")
    ev_line_5 = instruction(
        "ca.source_documents.2025_3801_instructions.section_0021",
        "If you are married/RDPs ﬁling separate tax returns who lived apart at all times during the year, enter $75,000 on line 5\ninstead of $150,000.",
    )
    if line_7 is None:
        return no_value(evidence=[ev_line_8, ev_line_5])
    max_allowance = dollars(25000)
    if line_5 is not None and line_5 == dollars(75000):
        max_allowance = dollars(25000) * 0.50
    return value(min(round_dollars(line_7 * 0.50), max_allowance), evidence=[ev_line_8, ev_line_5])

@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_17",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance",
)
def line_9_rental_real_estate_special_allowance(context):
    ev_line_3 = embedded(
        "3 Combine line 1d and line 2d. If the result is net income or zero, see the instructions for line 3. If line 3 and\nline 1d are losses, go to line 4. Otherwise, enter -0- on line 9 and go to line 10."
    )
    ev_line_3_instr = instruction(
        "ca.source_documents.2025_3801_instructions.section_0020",
        "If line 3 shows income, all of your losses are allowed, including any prior year unallowed losses entered on line 1c or\nline 2c.",
    )
    ev_line_6 = embedded(
        "If line 6 is greater than or equal to line 5, skip line 7 and line 8, enter -0-\non line 9, and then go to line 10."
    )
    ev_line_9 = embedded("9 Enter the smaller of line 4 or line 8")
    ev_mfs = instruction(
        "ca.source_documents.2025_3801_instructions.section_0021",
        "If you are married/RDPs ﬁling separate tax returns who lived together at any time during the\nyear, you are not eligible for this special allowance. You must enter -0- on line 9 and go to line 10.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    if line_3 is None or line_3 >= dollars(0):
        return no_value(evidence=[ev_line_3, ev_line_3_instr, ev_line_9])
    line_1d = field(context, "ca.source_documents.2025_3801.page_1.field_6", type="money")
    if line_1d is None or line_1d >= dollars(0):
        return value(dollars(0), evidence=[ev_line_3, ev_line_9])
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    exemptions_540nr = semantic_value(
        context, "ca.form540nr.total_exemption_amount", type="money"
    )
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    exemptions_540 = semantic_value(context, "exemptions.total_amount", type="money")
    is_540nr = (
        ((name_540nr is not None and name_540nr != "") or exemptions_540nr is not None)
        and (name_540 is None or name_540 == "")
        and exemptions_540 is None
    )
    if is_540nr:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Your California filing status on Form 540NR.",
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
            description="Your California filing status.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if status is None:
        return no_value(evidence=[ev_line_9, ev_mfs])
    if status == "married_filing_separately":
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during 2025",
            description="If married/RDP filing a separate tax return, did you and your spouse/RDP live apart at all times during the year?",
        )
        if lived_apart is None:
            return no_value(evidence=[ev_line_9, ev_mfs])
        if not lived_apart:
            return value(dollars(0), evidence=[ev_mfs, ev_line_9])
    line_5 = field(context, "ca.source_documents.2025_3801.page_1.field_13", type="money")
    line_6 = field(context, "ca.source_documents.2025_3801.page_1.field_14", type="money")
    if line_5 is not None and line_6 is not None and line_6 >= line_5:
        return value(dollars(0), evidence=[ev_line_6, ev_line_9])
    line_4 = field(context, "ca.source_documents.2025_3801.page_1.field_12", type="money")
    line_8 = field(context, "ca.source_documents.2025_3801.page_1.field_16", type="money")
    if line_4 is None or line_8 is None:
        return no_value(evidence=[ev_line_9])
    return value(min(line_4, line_8), evidence=[ev_line_9])


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_18",
    type="money",
    mode="calculated",
    provides="passive_activities_total_income",
)
def line_10_passive_activities_total_income(context):
    ev_line_3 = embedded(
        "3 Combine line 1d and line 2d. If the result is net income or zero, see the instructions for line 3. If line 3 and\nline 1d are losses, go to line 4. Otherwise, enter -0- on line 9 and go to line 10."
    )
    ev_line_3_instr = instruction(
        "ca.source_documents.2025_3801_instructions.section_0020",
        "If line 3 shows income, all of your losses are allowed, including any prior year unallowed losses entered on line 1c or\nline 2c.",
    )
    ev_line_10 = embedded(
        "10 Add the income, if any, from line 1a and line 2a and enter the total"
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    if line_3 is None or line_3 >= dollars(0):
        return no_value(evidence=[ev_line_3, ev_line_3_instr, ev_line_10])
    line_1a = field(
        context, "ca.source_documents.2025_3801.page_1.field_3", type="money", blank="zero"
    )
    line_2a = field(
        context, "ca.source_documents.2025_3801.page_1.field_7", type="money", blank="zero"
    )
    return value(line_1a + line_2a, evidence=[ev_line_10])


@field_rule(
    target="ca.source_documents.2025_3801.page_1.field_19",
    type="money",
    mode="calculated",
    provides="passive_activities_total_losses_allowed",
)
def line_11_passive_activities_total_losses_allowed(context):
    ev_line_3 = embedded(
        "3 Combine line 1d and line 2d. If the result is net income or zero, see the instructions for line 3. If line 3 and\nline 1d are losses, go to line 4. Otherwise, enter -0- on line 9 and go to line 10."
    )
    ev_line_3_instr = instruction(
        "ca.source_documents.2025_3801_instructions.section_0020",
        "If line 3 shows income, all of your losses are allowed, including any prior year unallowed losses entered on line 1c or\nline 2c.",
    )
    ev_line_11 = embedded(
        "11 Total losses allowed from all passive activities for 2025. Add line 9 and line 10"
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    if line_3 is None or line_3 >= dollars(0):
        return no_value(evidence=[ev_line_3, ev_line_3_instr, ev_line_11])
    line_10 = field(context, "ca.source_documents.2025_3801.page_1.field_18", type="money")
    if line_10 is None:
        return no_value(evidence=[ev_line_11])
    line_9 = field(
        context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero"
    )
    return value(line_9 + line_10, evidence=[ev_line_11])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_1",
    type="text",
    mode="user_entry",
)
def passive_activity_worksheet_row_1_description(context):
    ev_form = embedded(
        "California Passive Activity Worksheet. Row 1. Column (a). Passive Activity. Enter a description of the activity."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3801_instructions.section_0018",
        "Use the California Passive Activity Worksheet on form FTB 3801, Side 2, to determine the current year California\nnet income or net loss from each passive activity before application of the PAL rules. Enter information for each\npassive activity on the schedule separately.",
    )
    description = fact(
        context,
        "passive_activity_description.activity_1",
        type="text",
        label="Passive activity 1 description",
        description="Description of the first passive activity on the California Passive Activity Worksheet.",
    )
    if description is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(description, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_2",
    type="text",
    mode="user_entry",
)
def passive_activity_worksheet_row_1_federal_schedule(context):
    ev_form = embedded(
        "Row 1. Column (b). Federal Schedule. Enter the name of the federal form or schedule on which you reported the activity."
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3801_instructions.section_0018",
        "Use the California Passive Activity Worksheet on form FTB 3801, Side 2, to determine the current year California\nnet income or net loss from each passive activity before application of the PAL rules. Enter information for each\npassive activity on the schedule separately.",
    )
    schedule_name = fact(
        context,
        "passive_activity_federal_schedule.activity_1",
        type="text",
        label="Passive activity 1 federal schedule",
        description="Name of the federal form or schedule on which you reported the first passive activity.",
    )
    if schedule_name is None:
        return no_value(evidence=[ev_form, ev_instr])
    return value(schedule_name, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_3",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_activity_1(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_1",
        type="text",
        label="California Schedule: Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    if val is None:
        return no_value(evidence=[embedded("California Schedule")])
    return value(val, evidence=[embedded("California Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_4",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_activity_1(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_1",
        type="money",
        label="Federal Amount: Enter your current year federal net income (loss) before application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_5",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_activity_1(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_1",
        type="money",
        label="California Adjustment: Enter any adjustment resulting from differences in federal and California law",
    )
    if val is None:
        return no_value(evidence=[embedded("California Adjustment")])
    return value(val, evidence=[embedded("California Adjustment")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_6",
    type="money",
    mode="calculated",
    provides="passive_activity_1_california_amount",
)
def passive_activity_1_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_4", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_5", type="money")
    source = embedded("Combine column (d)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_4", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_5", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_7",
    type="text",
    mode="user_entry",
)
def passive_activity_description_activity_2(context):
    val = fact(
        context,
        "passive_activity_description.activity_2",
        type="text",
        label="Passive Activity: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive Activity")])
    return value(val, evidence=[embedded("Passive Activity")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_8",
    type="text",
    mode="user_entry",
)
def passive_activity_federal_schedule_activity_2(context):
    val = fact(
        context,
        "passive_activity_federal_schedule.activity_2",
        type="text",
        label="Federal Schedule: Enter the name of the federal form or schedule on which you reported the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Schedule")])
    return value(val, evidence=[embedded("Federal Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_9",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_activity_2(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_2",
        type="text",
        label="California Schedule: Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    if val is None:
        return no_value(evidence=[embedded("California Schedule")])
    return value(val, evidence=[embedded("California Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_10",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_activity_2(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_2",
        type="money",
        label="Federal Amount: Enter your current year federal net income (loss) before application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_11",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_activity_2(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_2",
        type="money",
        label="California Adjustment: Enter any adjustment resulting from differences in federal and California law",
    )
    if val is None:
        return no_value(evidence=[embedded("California Adjustment")])
    return value(val, evidence=[embedded("California Adjustment")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_12",
    type="money",
    mode="calculated",
    provides="passive_activity_2_california_amount",
)
def passive_activity_2_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_10", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_11", type="money")
    source = embedded("Combine column (d)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_10", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_11", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_13",
    type="text",
    mode="user_entry",
)
def passive_activity_description_row_3(context):
    val = fact(
        context,
        "passive_activity_description.activity_3",
        type="text",
        label="Passive Activity (Row 3): Enter a description of the activity",
    )
    source = embedded("Passive Activity")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_14",
    type="text",
    mode="user_entry",
)
def passive_activity_federal_schedule_row_3(context):
    val = fact(
        context,
        "passive_activity_federal_schedule.activity_3",
        type="text",
        label="Federal Schedule (Row 3): Enter the name of the federal form or schedule on which you reported the activity",
    )
    source = embedded("Federal Schedule")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_15",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_row_3(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_3",
        type="text",
        label="California Schedule (Row 3): Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    source = embedded("California Schedule")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_16",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_row_3(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_3",
        type="money",
        label="Federal Amount (Row 3): Enter your current year federal net income (loss) before application of the PAL rules",
    )
    header_ev = embedded("Federal Amount")
    instr_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0018",
        "The amount to enter in column (d) of the schedule is on the federal form",
    )
    if val is None:
        return no_value(evidence=[header_ev, instr_ev])
    return value(val, evidence=[header_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_17",
    type="money",
    mode="calculated",
    provides="passive_activity_3_california_amount",
)
def passive_activity_3_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_16", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_18", type="money")
    source = embedded("Combine column (d) and column (e)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_16", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_18", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_18",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_row_3(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_3",
        type="money",
        label="California Adjustment (Row 3): Enter any adjustment resulting from differences in federal and California law",
    )
    source = embedded("California Adjustment")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_19",
    type="text",
    mode="user_entry",
)
def passive_activity_description_occurrence_4(context):
    val = fact(
        context,
        "passive_activity_description.activity_4",
        type="text",
        label="Passive Activity (Row 4): Enter a description of the activity",
    )
    source = embedded("Passive Activity")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_20",
    type="text",
    mode="user_entry",
)
def passive_activity_federal_schedule_occurrence_4(context):
    val = fact(
        context,
        "passive_activity_federal_schedule.activity_4",
        type="text",
        label="Federal Schedule (Row 4): Enter the name of the federal form or schedule on which you reported the activity",
    )
    source = embedded("Federal Schedule")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_21",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_occurrence_4(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_4",
        type="text",
        label="California Schedule (Row 4): Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    source = embedded("California Schedule")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_22",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_occurrence_4(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_4",
        type="money",
        label="Federal Amount (Row 4): Enter your current year federal net income (loss) before application of the PAL rules",
    )
    header_ev = embedded("Federal Amount")
    instr_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0018",
        "The amount to enter in column (d) of the schedule is on the federal form",
    )
    if val is None:
        return no_value(evidence=[header_ev, instr_ev])
    return value(val, evidence=[header_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_23",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_occurrence_4(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_4",
        type="money",
        label="California Passive Activity Worksheet - (e) California Adjustment: Enter any adjustment resulting from differences in federal and California law",
    )
    if val is None:
        return no_value(evidence=[embedded("California Adjustment")])
    return value(val, evidence=[embedded("California Adjustment")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_24",
    type="money",
    mode="calculated",
    provides="passive_activity_4_california_amount",
)
def passive_activity_4_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_22", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_23", type="money")
    source = embedded("Combine column (d)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_22", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_23", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_25",
    type="text",
    mode="user_entry",
)
def passive_activity_description_activity_5(context):
    val = fact(
        context,
        "passive_activity_description.activity_5",
        type="text",
        label="California Passive Activity Worksheet - (a) Passive Activity: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive Activity")])
    return value(val, evidence=[embedded("Passive Activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_26",
    type="text",
    mode="user_entry",
)
def passive_activity_federal_schedule_activity_5(context):
    val = fact(
        context,
        "passive_activity_federal_schedule.activity_5",
        type="text",
        label="California Passive Activity Worksheet - (b) Federal Schedule: Enter the name of the federal form or schedule on which you reported the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Schedule")])
    return value(val, evidence=[embedded("Federal Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_27",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_activity_5(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_5",
        type="text",
        label="California Passive Activity Worksheet - (c) California Schedule: Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    if val is None:
        return no_value(evidence=[embedded("California Schedule")])
    return value(val, evidence=[embedded("California Schedule")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_28",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_activity_5(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_5",
        type="money",
        label="California Passive Activity Worksheet - (d) Federal Amount: Enter your current year federal net income (loss) before application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_29",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_activity_5(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_5",
        type="money",
        label="California Passive Activity Worksheet - (e) California Adjustment: Enter any adjustment resulting from differences in federal and California law",
    )
    if val is None:
        return no_value(evidence=[embedded("California Adjustment")])
    return value(val, evidence=[embedded("California Adjustment")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_30",
    type="money",
    mode="calculated",
    provides="passive_activity_5_california_amount",
)
def passive_activity_5_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_28", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_29", type="money")
    source = embedded("Combine column (d)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_28", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_29", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_31",
    type="text",
    mode="user_entry",
)
def passive_activity_description_occurrence_6(context):
    val = fact(
        context,
        "passive_activity_description.activity_6",
        type="text",
        label="California Passive Activity Worksheet - (a) Passive Activity: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive Activity")])
    return value(val, evidence=[embedded("Passive Activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_32",
    type="text",
    mode="user_entry",
)
def passive_activity_federal_schedule_occurrence_6(context):
    val = fact(
        context,
        "passive_activity_federal_schedule.activity_6",
        type="text",
        label="California Passive Activity Worksheet - (b) Federal Schedule: Enter the name of the federal form or schedule on which you reported the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Schedule")])
    return value(val, evidence=[embedded("Federal Schedule")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_33",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_occurrence_6(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_6",
        type="text",
        label="California Passive Activity Worksheet - (c) California Schedule: Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    if val is None:
        return no_value(evidence=[embedded("California Schedule")])
    return value(val, evidence=[embedded("California Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_34",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_occurrence_6(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_6",
        type="money",
        label="California Passive Activity Worksheet - (d) Federal Amount: Enter your current year federal net income (loss) before application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_35",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_occurrence_6(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_6",
        type="money",
        label="California Passive Activity Worksheet - (e) California Adjustment: Enter any adjustment resulting from differences in federal and California law",
    )
    if val is None:
        return no_value(evidence=[embedded("California Adjustment")])
    return value(val, evidence=[embedded("California Adjustment")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_36",
    type="money",
    mode="calculated",
    provides="passive_activity_6_california_amount",
)
def passive_activity_6_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_34", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_35", type="money")
    source = embedded("Combine column (d)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_34", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_35", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_37",
    type="text",
    mode="user_entry",
)
def passive_activity_description_occurrence_7(context):
    val = fact(
        context,
        "passive_activity_description.activity_7",
        type="text",
        label="California Passive Activity Worksheet - (a) Passive Activity: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive Activity")])
    return value(val, evidence=[embedded("Passive Activity")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_38",
    type="text",
    mode="user_entry",
)
def passive_activity_federal_schedule_occurrence_7(context):
    val = fact(
        context,
        "passive_activity_federal_schedule.activity_7",
        type="text",
        label="California Passive Activity Worksheet - (b) Federal Schedule: Enter the name of the federal form or schedule on which you reported the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Schedule")])
    return value(val, evidence=[embedded("Federal Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_39",
    type="text",
    mode="user_entry",
)
def passive_activity_california_schedule_occurrence_7(context):
    val = fact(
        context,
        "passive_activity_california_schedule.activity_7",
        type="text",
        label="California Passive Activity Worksheet - (c) California Schedule: Enter the name of the California form or schedule, if any, used to calculate the California adjustment",
    )
    if val is None:
        return no_value(evidence=[embedded("California Schedule")])
    return value(val, evidence=[embedded("California Schedule")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_40",
    type="money",
    mode="user_entry",
)
def passive_activity_federal_amount_occurrence_7(context):
    val = fact(
        context,
        "passive_activity_federal_amount.activity_7",
        type="money",
        label="California Passive Activity Worksheet - (d) Federal Amount: Enter your current year federal net income (loss) before application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_41",
    type="money",
    mode="user_entry",
)
def passive_activity_california_adjustment_occurrence_7(context):
    val = fact(
        context,
        "passive_activity_california_adjustment.activity_7",
        type="money",
        label="California Passive Activity Worksheet - (e) California Adjustment: Enter any adjustment resulting from differences in federal and California law",
    )
    if val is None:
        return no_value(evidence=[embedded("California Adjustment")])
    return value(val, evidence=[embedded("California Adjustment")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_42",
    type="money",
    mode="calculated",
    provides="passive_activity_7_california_amount",
)
def passive_activity_7_california_amount(context):
    col_d = field(context, "ca.source_documents.2025_3801.page_2.field_40", type="money")
    col_e = field(context, "ca.source_documents.2025_3801.page_2.field_41", type="money")
    source = embedded("Combine column (d)")
    if col_d is None and col_e is None:
        return no_value(evidence=[source])
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_40", type="money", blank="zero")
    val_e = field(context, "ca.source_documents.2025_3801.page_2.field_41", type="money", blank="zero")
    return value(val_d + val_e, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_43",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_1(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_1",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_44",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_1(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_1",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_45",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_1(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_1",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_46",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_1(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_1",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_47",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_2(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_2",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_48",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_2(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_2",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_49",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_2(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_2",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_50",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_2(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_2",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_51",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_3(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_3",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_52",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_3(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_3",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_53",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_3(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_3",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_54",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_3(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_3",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_55",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_4(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_4",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_56",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_4(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_4",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_57",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_4(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_4",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_58",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_4(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_4",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_59",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_5(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_5",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_60",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_5(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_5",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_61",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_5(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_5",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_62",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_5(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_5",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_63",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_6(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_6",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_64",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_6(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_6",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_65",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_6(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_6",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_66",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_6(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_6",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_67",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_description_occurrence_7(context):
    val = fact(
        context,
        "schedule_c_activity_description.occurrence_7",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule C Activities")])
    return value(val, evidence=[embedded("Schedule C Activities")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_68",
    type="text",
    mode="user_entry",
)
def schedule_c_activity_passive_or_nonpassive_occurrence_7(context):
    val = fact(
        context,
        "schedule_c_activity_passive_or_nonpassive.occurrence_7",
        type="text",
        label="California Adjustment Worksheets - Schedule C Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_69",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_california_amount_occurrence_7(context):
    val = fact(
        context,
        "schedule_c_activity_california_amount.occurrence_7",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_70",
    type="money",
    mode="user_entry",
)
def schedule_c_activity_federal_amount_occurrence_7(context):
    val = fact(
        context,
        "schedule_c_activity_federal_amount.occurrence_7",
        type="money",
        label="California Adjustment Worksheets - Schedule C Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_71",
    type="money",
    mode="calculated",
    provides="schedule_c_activities_total_california_amount",
)
def schedule_c_activities_total_california_amount(context):
    f45 = field(context, "ca.source_documents.2025_3801.page_2.field_45", type="money")
    f49 = field(context, "ca.source_documents.2025_3801.page_2.field_49", type="money")
    f53 = field(context, "ca.source_documents.2025_3801.page_2.field_53", type="money")
    f57 = field(context, "ca.source_documents.2025_3801.page_2.field_57", type="money")
    f61 = field(context, "ca.source_documents.2025_3801.page_2.field_61", type="money")
    f65 = field(context, "ca.source_documents.2025_3801.page_2.field_65", type="money")
    f69 = field(context, "ca.source_documents.2025_3801.page_2.field_69", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Add the column (c) amounts and enter the results on the Total line for column (c).",
    )
    if (
        f45 is None
        and f49 is None
        and f53 is None
        and f57 is None
        and f61 is None
        and f65 is None
        and f69 is None
    ):
        return no_value(evidence=[source])
    v45 = field(context, "ca.source_documents.2025_3801.page_2.field_45", type="money", blank="zero")
    v49 = field(context, "ca.source_documents.2025_3801.page_2.field_49", type="money", blank="zero")
    v53 = field(context, "ca.source_documents.2025_3801.page_2.field_53", type="money", blank="zero")
    v57 = field(context, "ca.source_documents.2025_3801.page_2.field_57", type="money", blank="zero")
    v61 = field(context, "ca.source_documents.2025_3801.page_2.field_61", type="money", blank="zero")
    v65 = field(context, "ca.source_documents.2025_3801.page_2.field_65", type="money", blank="zero")
    v69 = field(context, "ca.source_documents.2025_3801.page_2.field_69", type="money", blank="zero")
    return value(v45 + v49 + v53 + v57 + v61 + v65 + v69, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_72",
    type="money",
    mode="calculated",
    provides="schedule_c_activities_total_federal_amount",
)
def schedule_c_activities_total_federal_amount(context):
    f46 = field(context, "ca.source_documents.2025_3801.page_2.field_46", type="money")
    f50 = field(context, "ca.source_documents.2025_3801.page_2.field_50", type="money")
    f54 = field(context, "ca.source_documents.2025_3801.page_2.field_54", type="money")
    f58 = field(context, "ca.source_documents.2025_3801.page_2.field_58", type="money")
    f62 = field(context, "ca.source_documents.2025_3801.page_2.field_62", type="money")
    f66 = field(context, "ca.source_documents.2025_3801.page_2.field_66", type="money")
    f70 = field(context, "ca.source_documents.2025_3801.page_2.field_70", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Add the column (d) amounts and enter the results on the Total line for column (d).",
    )
    if (
        f46 is None
        and f50 is None
        and f54 is None
        and f58 is None
        and f62 is None
        and f66 is None
        and f70 is None
    ):
        return no_value(evidence=[source])
    v46 = field(context, "ca.source_documents.2025_3801.page_2.field_46", type="money", blank="zero")
    v50 = field(context, "ca.source_documents.2025_3801.page_2.field_50", type="money", blank="zero")
    v54 = field(context, "ca.source_documents.2025_3801.page_2.field_54", type="money", blank="zero")
    v58 = field(context, "ca.source_documents.2025_3801.page_2.field_58", type="money", blank="zero")
    v62 = field(context, "ca.source_documents.2025_3801.page_2.field_62", type="money", blank="zero")
    v66 = field(context, "ca.source_documents.2025_3801.page_2.field_66", type="money", blank="zero")
    v70 = field(context, "ca.source_documents.2025_3801.page_2.field_70", type="money", blank="zero")
    return value(v46 + v50 + v54 + v58 + v62 + v66 + v70, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_73",
    type="money",
    mode="calculated",
    provides="schedule_c_activities_california_adjustment",
)
def schedule_c_activities_california_adjustment(context):
    total_c = field(context, "ca.source_documents.2025_3801.page_2.field_71", type="money")
    total_d = field(context, "ca.source_documents.2025_3801.page_2.field_72", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Subtract the Total amount of column (d) from the Total amount of column (c) and enter the difference on the Total\nline for column (e).",
    )
    if total_c is None and total_d is None:
        return no_value(evidence=[source])
    val_c = field(context, "ca.source_documents.2025_3801.page_2.field_71", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_72", type="money", blank="zero")
    return value(val_c - val_d, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_74",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_1(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_1",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_75",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_1(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_1",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_76",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_1(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_1",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_77",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_1(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_1",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_78",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_2(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_2",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_79",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_2(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_2",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_80",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_2(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_2",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_81",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_2(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_2",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_82",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_3(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_3",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_83",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_3(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_3",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_84",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_3(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_3",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_85",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_3(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_3",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_86",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_4(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_4",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_87",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_4(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_4",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_88",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_4(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_4",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_89",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_4(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_4",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_90",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_5(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_5",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_91",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_5(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_5",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_92",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_5(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_5",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_93",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_5(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_5",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_94",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_6(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_6",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_95",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_6(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_6",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_96",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_6(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_6",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_97",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_6(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_6",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_98",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_description_occurrence_7(context):
    val = fact(
        context,
        "schedule_e_activity_description.occurrence_7",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule E Activities")])
    return value(val, evidence=[embedded("Schedule E Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_99",
    type="text",
    mode="user_entry",
)
def schedule_e_activity_passive_or_nonpassive_occurrence_7(context):
    val = fact(
        context,
        "schedule_e_activity_passive_or_nonpassive.occurrence_7",
        type="text",
        label="California Adjustment Worksheets - Schedule E Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_100",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_california_amount_occurrence_7(context):
    val = fact(
        context,
        "schedule_e_activity_california_amount.occurrence_7",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_101",
    type="money",
    mode="user_entry",
)
def schedule_e_activity_federal_amount_occurrence_7(context):
    val = fact(
        context,
        "schedule_e_activity_federal_amount.occurrence_7",
        type="money",
        label="California Adjustment Worksheets - Schedule E Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_102",
    type="money",
    mode="calculated",
    provides="schedule_e_activities_total_california_amount",
)
def schedule_e_activities_total_california_amount(context):
    f76 = field(context, "ca.source_documents.2025_3801.page_2.field_76", type="money")
    f80 = field(context, "ca.source_documents.2025_3801.page_2.field_80", type="money")
    f84 = field(context, "ca.source_documents.2025_3801.page_2.field_84", type="money")
    f88 = field(context, "ca.source_documents.2025_3801.page_2.field_88", type="money")
    f92 = field(context, "ca.source_documents.2025_3801.page_2.field_92", type="money")
    f96 = field(context, "ca.source_documents.2025_3801.page_2.field_96", type="money")
    f100 = field(context, "ca.source_documents.2025_3801.page_2.field_100", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Add the column (c) amounts and enter the results on the Total line for column (c).",
    )
    if (
        f76 is None
        and f80 is None
        and f84 is None
        and f88 is None
        and f92 is None
        and f96 is None
        and f100 is None
    ):
        return no_value(evidence=[source])
    v76 = field(context, "ca.source_documents.2025_3801.page_2.field_76", type="money", blank="zero")
    v80 = field(context, "ca.source_documents.2025_3801.page_2.field_80", type="money", blank="zero")
    v84 = field(context, "ca.source_documents.2025_3801.page_2.field_84", type="money", blank="zero")
    v88 = field(context, "ca.source_documents.2025_3801.page_2.field_88", type="money", blank="zero")
    v92 = field(context, "ca.source_documents.2025_3801.page_2.field_92", type="money", blank="zero")
    v96 = field(context, "ca.source_documents.2025_3801.page_2.field_96", type="money", blank="zero")
    v100 = field(context, "ca.source_documents.2025_3801.page_2.field_100", type="money", blank="zero")
    return value(v76 + v80 + v84 + v88 + v92 + v96 + v100, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_103",
    type="money",
    mode="calculated",
    provides="schedule_e_activities_total_federal_amount",
)
def schedule_e_activities_total_federal_amount(context):
    f77 = field(context, "ca.source_documents.2025_3801.page_2.field_77", type="money")
    f81 = field(context, "ca.source_documents.2025_3801.page_2.field_81", type="money")
    f85 = field(context, "ca.source_documents.2025_3801.page_2.field_85", type="money")
    f89 = field(context, "ca.source_documents.2025_3801.page_2.field_89", type="money")
    f93 = field(context, "ca.source_documents.2025_3801.page_2.field_93", type="money")
    f97 = field(context, "ca.source_documents.2025_3801.page_2.field_97", type="money")
    f101 = field(context, "ca.source_documents.2025_3801.page_2.field_101", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Add the column (d) amounts and enter the results on the Total line for column (d).",
    )
    if (
        f77 is None
        and f81 is None
        and f85 is None
        and f89 is None
        and f93 is None
        and f97 is None
        and f101 is None
    ):
        return no_value(evidence=[source])
    v77 = field(context, "ca.source_documents.2025_3801.page_2.field_77", type="money", blank="zero")
    v81 = field(context, "ca.source_documents.2025_3801.page_2.field_81", type="money", blank="zero")
    v85 = field(context, "ca.source_documents.2025_3801.page_2.field_85", type="money", blank="zero")
    v89 = field(context, "ca.source_documents.2025_3801.page_2.field_89", type="money", blank="zero")
    v93 = field(context, "ca.source_documents.2025_3801.page_2.field_93", type="money", blank="zero")
    v97 = field(context, "ca.source_documents.2025_3801.page_2.field_97", type="money", blank="zero")
    v101 = field(context, "ca.source_documents.2025_3801.page_2.field_101", type="money", blank="zero")
    return value(v77 + v81 + v85 + v89 + v93 + v97 + v101, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_104",
    type="money",
    mode="calculated",
    provides="schedule_e_activities_california_adjustment",
)
def schedule_e_activities_california_adjustment(context):
    total_c = field(context, "ca.source_documents.2025_3801.page_2.field_102", type="money")
    total_d = field(context, "ca.source_documents.2025_3801.page_2.field_103", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Subtract the Total amount of column (d) from the Total amount of column (c) and enter the difference on the Total\nline for column (e).",
    )
    if total_c is None and total_d is None:
        return no_value(evidence=[source])
    val_c = field(context, "ca.source_documents.2025_3801.page_2.field_102", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_103", type="money", blank="zero")
    return value(val_c - val_d, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_105",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_1(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_1",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_106",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_1(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_1",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_107",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_1(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_1",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_108",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_1(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_1",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_109",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_2(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_2",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_110",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_2(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_2",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_111",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_2(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_2",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_112",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_2(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_2",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_113",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_3(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_3",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_114",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_3(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_3",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_115",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_3(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_3",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_116",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_3(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_3",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_117",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_4(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_4",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_118",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_4(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_4",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_119",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_4(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_4",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_120",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_4(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_4",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_121",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_5(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_5",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_122",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_5(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_5",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_123",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_5(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_5",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_124",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_5(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_5",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_125",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_6(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_6",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_126",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_6(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_6",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_127",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_6(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_6",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_128",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_6(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_6",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_129",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_description_occurrence_7(context):
    val = fact(
        context,
        "schedule_f_activity_description.occurrence_7",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (a) Activities: Enter a description of the activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Schedule F Activities")])
    return value(val, evidence=[embedded("Schedule F Activities")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_130",
    type="text",
    mode="user_entry",
)
def schedule_f_activity_passive_or_nonpassive_occurrence_7(context):
    val = fact(
        context,
        "schedule_f_activity_passive_or_nonpassive.occurrence_7",
        type="text",
        label="California Adjustment Worksheets - Schedule F Activities - (b) Passive or Nonpassive: Enter the character of the activity as passive or nonpassive for California purposes",
    )
    if val is None:
        return no_value(evidence=[embedded("Passive or Nonpassive")])
    return value(val, evidence=[embedded("Passive or Nonpassive")])

@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_131",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_california_amount_occurrence_7(context):
    val = fact(
        context,
        "schedule_f_activity_california_amount.occurrence_7",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (c) California Amount: Enter the California net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("California Amount")])
    return value(val, evidence=[embedded("California Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_132",
    type="money",
    mode="user_entry",
)
def schedule_f_activity_federal_amount_occurrence_7(context):
    val = fact(
        context,
        "schedule_f_activity_federal_amount.occurrence_7",
        type="money",
        label="California Adjustment Worksheets - Schedule F Activities - (d) Federal Amount: Enter the federal net income (loss) from the activity after application of the PAL rules",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal Amount")])
    return value(val, evidence=[embedded("Federal Amount")])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_133",
    type="money",
    mode="calculated",
    provides="schedule_f_activities_total_california_amount",
)
def schedule_f_activities_total_california_amount(context):
    f107 = field(context, "ca.source_documents.2025_3801.page_2.field_107", type="money")
    f111 = field(context, "ca.source_documents.2025_3801.page_2.field_111", type="money")
    f115 = field(context, "ca.source_documents.2025_3801.page_2.field_115", type="money")
    f119 = field(context, "ca.source_documents.2025_3801.page_2.field_119", type="money")
    f123 = field(context, "ca.source_documents.2025_3801.page_2.field_123", type="money")
    f127 = field(context, "ca.source_documents.2025_3801.page_2.field_127", type="money")
    f131 = field(context, "ca.source_documents.2025_3801.page_2.field_131", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Add the column (c) amounts and enter the results on the Total line for column (c).",
    )
    if (
        f107 is None
        and f111 is None
        and f115 is None
        and f119 is None
        and f123 is None
        and f127 is None
        and f131 is None
    ):
        return no_value(evidence=[source])
    v107 = field(context, "ca.source_documents.2025_3801.page_2.field_107", type="money", blank="zero")
    v111 = field(context, "ca.source_documents.2025_3801.page_2.field_111", type="money", blank="zero")
    v115 = field(context, "ca.source_documents.2025_3801.page_2.field_115", type="money", blank="zero")
    v119 = field(context, "ca.source_documents.2025_3801.page_2.field_119", type="money", blank="zero")
    v123 = field(context, "ca.source_documents.2025_3801.page_2.field_123", type="money", blank="zero")
    v127 = field(context, "ca.source_documents.2025_3801.page_2.field_127", type="money", blank="zero")
    v131 = field(context, "ca.source_documents.2025_3801.page_2.field_131", type="money", blank="zero")
    return value(v107 + v111 + v115 + v119 + v123 + v127 + v131, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_134",
    type="money",
    mode="calculated",
    provides="schedule_f_activities_total_federal_amount",
)
def schedule_f_activities_total_federal_amount(context):
    f108 = field(context, "ca.source_documents.2025_3801.page_2.field_108", type="money")
    f112 = field(context, "ca.source_documents.2025_3801.page_2.field_112", type="money")
    f116 = field(context, "ca.source_documents.2025_3801.page_2.field_116", type="money")
    f120 = field(context, "ca.source_documents.2025_3801.page_2.field_120", type="money")
    f124 = field(context, "ca.source_documents.2025_3801.page_2.field_124", type="money")
    f128 = field(context, "ca.source_documents.2025_3801.page_2.field_128", type="money")
    f132 = field(context, "ca.source_documents.2025_3801.page_2.field_132", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Add the column (d) amounts and enter the results on the Total line for column (d).",
    )
    if (
        f108 is None
        and f112 is None
        and f116 is None
        and f120 is None
        and f124 is None
        and f128 is None
        and f132 is None
    ):
        return no_value(evidence=[source])
    v108 = field(context, "ca.source_documents.2025_3801.page_2.field_108", type="money", blank="zero")
    v112 = field(context, "ca.source_documents.2025_3801.page_2.field_112", type="money", blank="zero")
    v116 = field(context, "ca.source_documents.2025_3801.page_2.field_116", type="money", blank="zero")
    v120 = field(context, "ca.source_documents.2025_3801.page_2.field_120", type="money", blank="zero")
    v124 = field(context, "ca.source_documents.2025_3801.page_2.field_124", type="money", blank="zero")
    v128 = field(context, "ca.source_documents.2025_3801.page_2.field_128", type="money", blank="zero")
    v132 = field(context, "ca.source_documents.2025_3801.page_2.field_132", type="money", blank="zero")
    return value(v108 + v112 + v116 + v120 + v124 + v128 + v132, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_2.field_135",
    type="money",
    mode="calculated",
    provides="schedule_f_activities_california_adjustment",
)
def schedule_f_activities_california_adjustment(context):
    total_c = field(context, "ca.source_documents.2025_3801.page_2.field_133", type="money")
    total_d = field(context, "ca.source_documents.2025_3801.page_2.field_134", type="money")
    source = instruction(
        "ca.source_documents.2025_3801_instructions.section_0025",
        "Subtract the Total amount of column (d) from the Total amount of column (c) and enter the difference on the Total\nline for column (e).",
    )
    if total_c is None and total_d is None:
        return no_value(evidence=[source])
    val_c = field(context, "ca.source_documents.2025_3801.page_2.field_133", type="money", blank="zero")
    val_d = field(context, "ca.source_documents.2025_3801.page_2.field_134", type="money", blank="zero")
    return value(val_c - val_d, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_1",
    type="text",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_name_activity_1(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_name.activity_1",
        type="text",
        label="Part IV - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_2",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_income_activity_1(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_income.activity_1",
        type="money",
        label="Part IV - Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_3",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_loss_activity_1(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_loss.activity_1",
        type="money",
        label="Part IV - Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_4",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_prior_year_unallowed_loss_activity_1(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_1",
        type="money",
        label="Part IV - Prior year (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_5",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_1_overall_gain",
)
def rental_real_estate_active_participation_activity_1_overall_gain(context):
    f1 = field(context, "ca.source_documents.2025_3801.page_3.field_1", type="text")
    f2 = field(context, "ca.source_documents.2025_3801.page_3.field_2", type="money")
    f3 = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money")
    f4 = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money")
    source = embedded("Overall gain or loss")
    if f1 is None and f2 is None and f3 is None and f4 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_2", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_6",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_1_overall_loss",
)
def rental_real_estate_active_participation_activity_1_overall_loss(context):
    f1 = field(context, "ca.source_documents.2025_3801.page_3.field_1", type="text")
    f2 = field(context, "ca.source_documents.2025_3801.page_3.field_2", type="money")
    f3 = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money")
    f4 = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money")
    source = embedded("Overall gain or loss")
    if f1 is None and f2 is None and f3 is None and f4 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_2", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_7",
    type="text",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_name_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_name.activity_2",
        type="text",
        label="Part IV - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_8",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_income_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_income.activity_2",
        type="money",
        label="Part IV - Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_9",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_loss_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_loss.activity_2",
        type="money",
        label="Part IV - Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_10",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_prior_year_unallowed_loss_activity_2(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_2",
        type="money",
        label="Part IV - Prior year (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_11",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_2_overall_gain",
)
def rental_real_estate_active_participation_activity_2_overall_gain(context):
    f7 = field(context, "ca.source_documents.2025_3801.page_3.field_7", type="text")
    f8 = field(context, "ca.source_documents.2025_3801.page_3.field_8", type="money")
    f9 = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money")
    f10 = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money")
    source = embedded("Overall gain or loss")
    if f7 is None and f8 is None and f9 is None and f10 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_8", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_12",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_2_overall_loss",
)
def rental_real_estate_active_participation_activity_2_overall_loss(context):
    f7 = field(context, "ca.source_documents.2025_3801.page_3.field_7", type="text")
    f8 = field(context, "ca.source_documents.2025_3801.page_3.field_8", type="money")
    f9 = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money")
    f10 = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money")
    source = embedded("Overall gain or loss")
    if f7 is None and f8 is None and f9 is None and f10 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_8", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_13",
    type="text",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_name_occurrence_3(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_name.activity_3",
        type="text",
        label="Part IV - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_14",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_income_occurrence_3(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_income.activity_3",
        type="money",
        label="Part IV - Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_15",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_loss_occurrence_3(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_loss.activity_3",
        type="money",
        label="Part IV - Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_16",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_prior_year_unallowed_loss_occurrence_3(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_3",
        type="money",
        label="Part IV - Prior year (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_17",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_3_overall_gain",
)
def rental_real_estate_active_participation_activity_3_overall_gain(context):
    f13 = field(context, "ca.source_documents.2025_3801.page_3.field_13", type="text")
    f14 = field(context, "ca.source_documents.2025_3801.page_3.field_14", type="money")
    f15 = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money")
    f16 = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money")
    source = embedded("Overall gain or loss")
    if f13 is None and f14 is None and f15 is None and f16 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_14", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_18",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_3_overall_loss",
)
def rental_real_estate_active_participation_activity_3_overall_loss(context):
    f13 = field(context, "ca.source_documents.2025_3801.page_3.field_13", type="text")
    f14 = field(context, "ca.source_documents.2025_3801.page_3.field_14", type="money")
    f15 = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money")
    f16 = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money")
    source = embedded("Overall gain or loss")
    if f13 is None and f14 is None and f15 is None and f16 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_14", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_19",
    type="text",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_name_occurrence_4(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_name.activity_4",
        type="text",
        label="Part IV - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_20",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_income_occurrence_4(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_income.activity_4",
        type="money",
        label="Part IV - Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_21",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_loss_occurrence_4(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_loss.activity_4",
        type="money",
        label="Part IV - Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_22",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_prior_year_unallowed_loss_occurrence_4(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_4",
        type="money",
        label="Part IV - Prior year (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_23",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_4_overall_gain",
)
def rental_real_estate_active_participation_activity_4_overall_gain(context):
    f19 = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
    f20 = field(context, "ca.source_documents.2025_3801.page_3.field_20", type="money")
    f21 = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money")
    f22 = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money")
    source = embedded("Overall gain or loss")
    if f19 is None and f20 is None and f21 is None and f22 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_20", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_24",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_4_overall_loss",
)
def rental_real_estate_active_participation_activity_4_overall_loss(context):
    f19 = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
    f20 = field(context, "ca.source_documents.2025_3801.page_3.field_20", type="money")
    f21 = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money")
    f22 = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money")
    source = embedded("Overall gain or loss")
    if f19 is None and f20 is None and f21 is None and f22 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_20", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_25",
    type="text",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_name_occurrence_5(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_name.activity_5",
        type="text",
        label="Part IV - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_26",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_5_overall_loss",
)
def rental_real_estate_active_participation_activity_5_overall_loss(context):
    f25 = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
    f27 = field(context, "ca.source_documents.2025_3801.page_3.field_27", type="money")
    f28 = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money")
    f29 = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money")
    source = embedded("Overall gain or loss")
    if f25 is None and f27 is None and f28 is None and f29 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_27", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_27",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_income_occurrence_5(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_income.activity_5",
        type="money",
        label="Part IV - Current year (a) Net income (line 1a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_28",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_current_year_net_loss_occurrence_5(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_current_year_net_loss.activity_5",
        type="money",
        label="Part IV - Current year (b) Net loss (line 1b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_29",
    type="money",
    mode="user_entry",
)
def rental_real_estate_active_participation_activity_prior_year_unallowed_loss_occurrence_5(context):
    val = fact(
        context,
        "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_5",
        type="money",
        label="Part IV - Prior year (c) Unallowed loss (line 1c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_30",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_activity_5_overall_gain",
)
def rental_real_estate_active_participation_activity_5_overall_gain(context):
    f25 = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
    f27 = field(context, "ca.source_documents.2025_3801.page_3.field_27", type="money")
    f28 = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money")
    f29 = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money")
    source = embedded("Overall gain or loss")
    if f25 is None and f27 is None and f28 is None and f29 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_27", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_31",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_total_net_income",
)
def rental_real_estate_active_participation_total_net_income(context):
    f2 = field(context, "ca.source_documents.2025_3801.page_3.field_2", type="money")
    f8 = field(context, "ca.source_documents.2025_3801.page_3.field_8", type="money")
    f14 = field(context, "ca.source_documents.2025_3801.page_3.field_14", type="money")
    f20 = field(context, "ca.source_documents.2025_3801.page_3.field_20", type="money")
    f27 = field(context, "ca.source_documents.2025_3801.page_3.field_27", type="money")
    total_ev = embedded("Total. Enter on Part I, line 1a,")
    col_ev = embedded("Net income")
    if f2 is None and f8 is None and f14 is None and f20 is None and f27 is None:
        return no_value(evidence=[total_ev, col_ev])
    v2 = field(context, "ca.source_documents.2025_3801.page_3.field_2", type="money", blank="zero")
    v8 = field(context, "ca.source_documents.2025_3801.page_3.field_8", type="money", blank="zero")
    v14 = field(context, "ca.source_documents.2025_3801.page_3.field_14", type="money", blank="zero")
    v20 = field(context, "ca.source_documents.2025_3801.page_3.field_20", type="money", blank="zero")
    v27 = field(context, "ca.source_documents.2025_3801.page_3.field_27", type="money", blank="zero")
    return value(v2 + v8 + v14 + v20 + v27, evidence=[total_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_32",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_total_net_loss",
)
def rental_real_estate_active_participation_total_net_loss(context):
    f3 = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money")
    f9 = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money")
    f15 = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money")
    f21 = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money")
    f28 = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money")
    total_ev = embedded("Total. Enter on Part I, line 1a,")
    col_ev = embedded("Net loss")
    if f3 is None and f9 is None and f15 is None and f21 is None and f28 is None:
        return no_value(evidence=[total_ev, col_ev])
    v3 = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
    v9 = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
    v15 = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
    v21 = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
    v28 = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
    return value(v3 + v9 + v15 + v21 + v28, evidence=[total_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_33",
    type="money",
    mode="calculated",
    provides="rental_real_estate_active_participation_total_prior_year_unallowed_loss",
)
def rental_real_estate_active_participation_total_prior_year_unallowed_loss(context):
    f4 = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money")
    f10 = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money")
    f16 = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money")
    f22 = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money")
    f29 = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money")
    total_ev = embedded("Total. Enter on Part I, line 1a,")
    col_ev = embedded("Unallowed loss")
    if f4 is None and f10 is None and f16 is None and f22 is None and f29 is None:
        return no_value(evidence=[total_ev, col_ev])
    v4 = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
    v10 = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
    v16 = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
    v22 = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
    v29 = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
    return value(v4 + v10 + v16 + v22 + v29, evidence=[total_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_34",
    type="text",
    mode="user_entry",
)
def other_passive_activity_name_activity_1(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_1",
        type="text",
        label="Part V - Name of activity",
    )
    source = embedded("Name of activity")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_35",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_activity_1(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.activity_1",
        type="money",
        label="Part V - Current year (a) Net income (line 2a)",
    )
    source = embedded("Net income")
    if val is None:
        return no_value(evidence=[source])
    return value(val, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_36",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_activity_1(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.activity_1",
        type="money",
        label="Part V - Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_37",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_activity_1(context):
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.activity_1",
        type="money",
        label="Part V - Prior year (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_38",
    type="money",
    mode="calculated",
    provides="other_passive_activity_1_overall_gain",
)
def other_passive_activity_1_overall_gain(context):
    f34 = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
    f35 = field(context, "ca.source_documents.2025_3801.page_3.field_35", type="money")
    f36 = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money")
    f37 = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money")
    source = embedded("Overall gain or loss")
    if f34 is None and f35 is None and f36 is None and f37 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_35", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_39",
    type="money",
    mode="calculated",
    provides="other_passive_activity_1_overall_loss",
)
def other_passive_activity_1_overall_loss(context):
    f34 = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
    f35 = field(context, "ca.source_documents.2025_3801.page_3.field_35", type="money")
    f36 = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money")
    f37 = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money")
    source = embedded("Overall gain or loss")
    if f34 is None and f35 is None and f36 is None and f37 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_35", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_40",
    type="text",
    mode="user_entry",
)
def other_passive_activity_name_occurrence_2(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_2",
        type="text",
        label="Part V - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_41",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_occurrence_2(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.activity_2",
        type="money",
        label="Part V - Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_42",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_occurrence_2(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.activity_2",
        type="money",
        label="Part V - Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_43",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_occurrence_2(context):
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.activity_2",
        type="money",
        label="Part V - Prior year (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_44",
    type="money",
    mode="calculated",
    provides="other_passive_activity_2_overall_gain",
)
def other_passive_activity_2_overall_gain(context):
    f40 = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
    f41 = field(context, "ca.source_documents.2025_3801.page_3.field_41", type="money")
    f42 = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money")
    f43 = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money")
    source = embedded("Overall gain or loss")
    if f40 is None and f41 is None and f42 is None and f43 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_41", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_45",
    type="money",
    mode="calculated",
    provides="other_passive_activity_2_overall_loss",
)
def other_passive_activity_2_overall_loss(context):
    f40 = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
    f41 = field(context, "ca.source_documents.2025_3801.page_3.field_41", type="money")
    f42 = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money")
    f43 = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money")
    source = embedded("Overall gain or loss")
    if f40 is None and f41 is None and f42 is None and f43 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_41", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_46",
    type="text",
    mode="user_entry",
)
def other_passive_activity_name_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_3",
        type="text",
        label="Part V - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_47",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.activity_3",
        type="money",
        label="Part V - Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_48",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.activity_3",
        type="money",
        label="Part V - Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_49",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_occurrence_3(context):
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.activity_3",
        type="money",
        label="Part V - Prior year (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_50",
    type="money",
    mode="calculated",
    provides="other_passive_activity_3_overall_gain",
)
def other_passive_activity_3_overall_gain(context):
    f46 = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
    f47 = field(context, "ca.source_documents.2025_3801.page_3.field_47", type="money")
    f48 = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money")
    f49 = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money")
    source = embedded("Overall gain or loss")
    if f46 is None and f47 is None and f48 is None and f49 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_47", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_51",
    type="money",
    mode="calculated",
    provides="other_passive_activity_3_overall_loss",
)
def other_passive_activity_3_overall_loss(context):
    f46 = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
    f47 = field(context, "ca.source_documents.2025_3801.page_3.field_47", type="money")
    f48 = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money")
    f49 = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money")
    source = embedded("Overall gain or loss")
    if f46 is None and f47 is None and f48 is None and f49 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_47", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_52",
    type="text",
    mode="user_entry",
)
def other_passive_activity_name_occurrence_4(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_4",
        type="text",
        label="Part V - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_53",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_occurrence_4(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.activity_4",
        type="money",
        label="Part V - Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_54",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_occurrence_4(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.activity_4",
        type="money",
        label="Part V - Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_55",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_occurrence_4(context):
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.activity_4",
        type="money",
        label="Part V - Prior year (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_56",
    type="money",
    mode="calculated",
    provides="other_passive_activity_4_overall_gain",
)
def other_passive_activity_4_overall_gain(context):
    f52 = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
    f53 = field(context, "ca.source_documents.2025_3801.page_3.field_53", type="money")
    f54 = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money")
    f55 = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money")
    source = embedded("Overall gain or loss")
    if f52 is None and f53 is None and f54 is None and f55 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_53", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_57",
    type="money",
    mode="calculated",
    provides="other_passive_activity_4_overall_loss",
)
def other_passive_activity_4_overall_loss(context):
    f52 = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
    f53 = field(context, "ca.source_documents.2025_3801.page_3.field_53", type="money")
    f54 = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money")
    f55 = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money")
    source = embedded("Overall gain or loss")
    if f52 is None and f53 is None and f54 is None and f55 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_53", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_58",
    type="text",
    mode="user_entry",
)
def other_passive_activity_name_occurrence_5(context):
    val = fact(
        context,
        "other_passive_activity_name.activity_5",
        type="text",
        label="Part V - Name of activity",
    )
    if val is None:
        return no_value(evidence=[embedded("Name of activity")])
    return value(val, evidence=[embedded("Name of activity")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_59",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_income_occurrence_5(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_income.activity_5",
        type="money",
        label="Part V - Current year (a) Net income (line 2a)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net income")])
    return value(val, evidence=[embedded("Net income")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_60",
    type="money",
    mode="user_entry",
)
def other_passive_activity_current_year_net_loss_occurrence_5(context):
    val = fact(
        context,
        "other_passive_activity_current_year_net_loss.activity_5",
        type="money",
        label="Part V - Current year (b) Net loss (line 2b)",
    )
    if val is None:
        return no_value(evidence=[embedded("Net loss")])
    return value(val, evidence=[embedded("Net loss")])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_61",
    type="money",
    mode="user_entry",
)
def other_passive_activity_prior_year_unallowed_loss_occurrence_5(context):
    val = fact(
        context,
        "other_passive_activity_prior_year_unallowed_loss.activity_5",
        type="money",
        label="Part V - Prior year (c) Unallowed loss (line 2c)",
    )
    if val is None:
        return no_value(evidence=[embedded("Unallowed loss")])
    return value(val, evidence=[embedded("Unallowed loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_62",
    type="money",
    mode="calculated",
    provides="other_passive_activity_5_overall_gain",
)
def other_passive_activity_5_overall_gain(context):
    f58 = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
    f59 = field(context, "ca.source_documents.2025_3801.page_3.field_59", type="money")
    f60 = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money")
    f61 = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money")
    source = embedded("Overall gain or loss")
    if f58 is None and f59 is None and f60 is None and f61 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_59", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
    net = a - b - c
    if net > dollars(0):
        return value(net, evidence=[source, embedded("Gain")])
    return no_value(evidence=[source, embedded("Gain")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_63",
    type="money",
    mode="calculated",
    provides="other_passive_activity_5_overall_loss",
)
def other_passive_activity_5_overall_loss(context):
    f58 = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
    f59 = field(context, "ca.source_documents.2025_3801.page_3.field_59", type="money")
    f60 = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money")
    f61 = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money")
    source = embedded("Overall gain or loss")
    if f58 is None and f59 is None and f60 is None and f61 is None:
        return no_value(evidence=[source])
    a = field(context, "ca.source_documents.2025_3801.page_3.field_59", type="money", blank="zero")
    b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
    c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
    net = a - b - c
    if net < dollars(0):
        return value(abs(net), evidence=[source, embedded("Loss")])
    return no_value(evidence=[source, embedded("Loss")])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_64",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_net_income",
)
def other_passive_activities_total_net_income(context):
    f35 = field(context, "ca.source_documents.2025_3801.page_3.field_35", type="money")
    f41 = field(context, "ca.source_documents.2025_3801.page_3.field_41", type="money")
    f47 = field(context, "ca.source_documents.2025_3801.page_3.field_47", type="money")
    f53 = field(context, "ca.source_documents.2025_3801.page_3.field_53", type="money")
    f59 = field(context, "ca.source_documents.2025_3801.page_3.field_59", type="money")
    source = embedded("Total. Enter on Part I, line 2a,")
    if (
        f35 is None
        and f41 is None
        and f47 is None
        and f53 is None
        and f59 is None
    ):
        return no_value(evidence=[source])
    v35 = field(context, "ca.source_documents.2025_3801.page_3.field_35", type="money", blank="zero")
    v41 = field(context, "ca.source_documents.2025_3801.page_3.field_41", type="money", blank="zero")
    v47 = field(context, "ca.source_documents.2025_3801.page_3.field_47", type="money", blank="zero")
    v53 = field(context, "ca.source_documents.2025_3801.page_3.field_53", type="money", blank="zero")
    v59 = field(context, "ca.source_documents.2025_3801.page_3.field_59", type="money", blank="zero")
    return value(v35 + v41 + v47 + v53 + v59, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_65",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_net_loss",
)
def other_passive_activities_total_net_loss(context):
    f36 = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money")
    f42 = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money")
    f48 = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money")
    f54 = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money")
    f60 = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money")
    source = embedded("Total. Enter on Part I, line 2a,")
    if (
        f36 is None
        and f42 is None
        and f48 is None
        and f54 is None
        and f60 is None
    ):
        return no_value(evidence=[source])
    v36 = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
    v42 = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
    v48 = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
    v54 = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
    v60 = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
    return value(v36 + v42 + v48 + v54 + v60, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_66",
    type="money",
    mode="calculated",
    provides="other_passive_activities_total_prior_year_unallowed_loss",
)
def other_passive_activities_total_prior_year_unallowed_loss(context):
    f37 = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money")
    f43 = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money")
    f49 = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money")
    f55 = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money")
    f61 = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money")
    total_ev = embedded("Total. Enter on Part I, line 2a,")
    col_ev = embedded("Unallowed loss")
    if (
        f37 is None
        and f43 is None
        and f49 is None
        and f55 is None
        and f61 is None
    ):
        return no_value(evidence=[total_ev, col_ev])
    v37 = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
    v43 = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
    v49 = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
    v55 = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
    v61 = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
    return value(v37 + v43 + v49 + v55 + v61, evidence=[total_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_67",
    type="text",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_1_name",
)
def rental_real_estate_special_allowance_activity_1_name(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
    activity_name = field(context, "ca.source_documents.2025_3801.page_3.field_1", type="text")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Name of activity")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
        or activity_name is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_68",
    type="text",
    mode="user_entry",
)
def rental_real_estate_special_allowance_activity_1_form_or_schedule(context):
    part_vi_loss = field(context, "ca.source_documents.2025_3801.page_3.field_69", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    if part_vi_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "rental_real_estate_special_allowance_activity_form_or_schedule.occurrence_1",
        type="text",
        label="Part VI - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_69",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_1_loss",
)
def rental_real_estate_special_allowance_activity_1_loss(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Loss")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(overall_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_70",
    type="rate",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_1_ratio",
)
def rental_real_estate_special_allowance_activity_1_ratio(context):
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_69", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Ratio")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_71",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_1_special_allowance",
)
def rental_real_estate_special_allowance_activity_1_special_allowance(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_70", type="rate")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Special allowance")
    if line_9 is None or line_9 <= dollars(0) or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(round_dollars(line_9 * ratio), evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_72",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_1_remaining_loss",
)
def rental_real_estate_special_allowance_activity_1_remaining_loss(context):
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_69", type="money")
    col_c = field(context, "ca.source_documents.2025_3801.page_3.field_71", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    sub_ev = embedded("Subtract column (c)")
    from_ev = embedded("from column (a)")
    if col_a is None or col_c is None:
        return no_value(evidence=[part_ev, sub_ev, from_ev])
    return value(col_a - col_c, evidence=[part_ev, sub_ev, from_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_73",
    type="text",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_2_name",
)
def rental_real_estate_special_allowance_activity_2_name(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
    activity_name = field(context, "ca.source_documents.2025_3801.page_3.field_7", type="text")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Name of activity")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
        or activity_name is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_74",
    type="text",
    mode="user_entry",
)
def rental_real_estate_special_allowance_activity_2_form_or_schedule(context):
    part_vi_loss = field(context, "ca.source_documents.2025_3801.page_3.field_75", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    if part_vi_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "rental_real_estate_special_allowance_activity_form_or_schedule.occurrence_2",
        type="text",
        label="Part VI - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_75",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_2_loss",
)
def rental_real_estate_special_allowance_activity_2_loss(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Loss")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(overall_loss, evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_76",
    type="rate",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_2_ratio",
)
def rental_real_estate_special_allowance_activity_2_ratio(context):
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_75", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Ratio")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_77",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_2_special_allowance",
)
def rental_real_estate_special_allowance_activity_2_special_allowance(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_76", type="rate")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Special allowance")
    if line_9 is None or line_9 <= dollars(0) or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(round_dollars(line_9 * ratio), evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_78",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_2_remaining_loss",
)
def rental_real_estate_special_allowance_activity_2_remaining_loss(context):
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_75", type="money")
    col_c = field(context, "ca.source_documents.2025_3801.page_3.field_77", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    sub_ev = embedded("Subtract column (c)")
    from_ev = embedded("from column (a)")
    if col_a is None or col_c is None:
        return no_value(evidence=[part_ev, sub_ev, from_ev])
    return value(col_a - col_c, evidence=[part_ev, sub_ev, from_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_79",
    type="text",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_3_name",
)
def rental_real_estate_special_allowance_activity_3_name(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
    activity_name = field(context, "ca.source_documents.2025_3801.page_3.field_13", type="text")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Name of activity")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
        or activity_name is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_80",
    type="text",
    mode="user_entry",
)
def rental_real_estate_special_allowance_activity_3_form_or_schedule(context):
    part_vi_loss = field(context, "ca.source_documents.2025_3801.page_3.field_81", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    if part_vi_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "rental_real_estate_special_allowance_activity_form_or_schedule.occurrence_3",
        type="text",
        label="Part VI - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_81",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_3_loss",
)
def rental_real_estate_special_allowance_activity_3_loss(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Loss")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(overall_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_82",
    type="rate",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_3_ratio",
)
def rental_real_estate_special_allowance_activity_3_ratio(context):
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_81", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Ratio")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_83",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_3_special_allowance",
)
def rental_real_estate_special_allowance_activity_3_special_allowance(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_82", type="rate")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Special allowance")
    if line_9 is None or line_9 <= dollars(0) or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(round_dollars(line_9 * ratio), evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_84",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_3_remaining_loss",
)
def rental_real_estate_special_allowance_activity_3_remaining_loss(context):
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_81", type="money")
    col_c = field(context, "ca.source_documents.2025_3801.page_3.field_83", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    sub_ev = embedded("Subtract column (c)")
    from_ev = embedded("from column (a)")
    if col_a is None or col_c is None:
        return no_value(evidence=[part_ev, sub_ev, from_ev])
    return value(col_a - col_c, evidence=[part_ev, sub_ev, from_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_85",
    type="text",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_4_name",
)
def rental_real_estate_special_allowance_activity_4_name(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
    activity_name = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Name of activity")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
        or activity_name is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_name, evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_86",
    type="text",
    mode="user_entry",
)
def rental_real_estate_special_allowance_activity_4_form_or_schedule(context):
    part_vi_loss = field(context, "ca.source_documents.2025_3801.page_3.field_87", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    if part_vi_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "rental_real_estate_special_allowance_activity_form_or_schedule.occurrence_4",
        type="text",
        label="Part VI - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_87",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_4_loss",
)
def rental_real_estate_special_allowance_activity_4_loss(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Loss")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(overall_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_88",
    type="rate",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_4_ratio",
)
def rental_real_estate_special_allowance_activity_4_ratio(context):
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_87", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Ratio")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_89",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_4_special_allowance",
)
def rental_real_estate_special_allowance_activity_4_special_allowance(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_88", type="rate")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Special allowance")
    if line_9 is None or line_9 <= dollars(0) or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(round_dollars(line_9 * ratio), evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_90",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_4_remaining_loss",
)
def rental_real_estate_special_allowance_activity_4_remaining_loss(context):
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_87", type="money")
    col_c = field(context, "ca.source_documents.2025_3801.page_3.field_89", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    sub_ev = embedded("Subtract column (c)")
    from_ev = embedded("from column (a)")
    if col_a is None or col_c is None:
        return no_value(evidence=[part_ev, sub_ev, from_ev])
    return value(col_a - col_c, evidence=[part_ev, sub_ev, from_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_91",
    type="text",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_5_name",
)
def rental_real_estate_special_allowance_activity_5_name(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    activity_name = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Name of activity")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
        or activity_name is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_92",
    type="text",
    mode="user_entry",
)
def rental_real_estate_special_allowance_activity_5_form_or_schedule(context):
    part_vi_loss = field(context, "ca.source_documents.2025_3801.page_3.field_93", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    if part_vi_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "rental_real_estate_special_allowance_activity_form_or_schedule.occurrence_5",
        type="text",
        label="Part VI - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_93",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_5_loss",
)
def rental_real_estate_special_allowance_activity_5_loss(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    overall_loss = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    part_ev = embedded("Part six. Use this part if an amount is shown on Part two, line 9.")
    col_ev = embedded("Loss")
    if (
        line_9 is None
        or line_9 <= dollars(0)
        or overall_loss is None
        or overall_loss <= dollars(0)
    ):
        return no_value(evidence=[part_ev, col_ev])
    return value(overall_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_94",
    type="rate",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_5_ratio",
)
def rental_real_estate_special_allowance_activity_5_ratio(context):
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_93", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Ratio")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_95",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_5_special_allowance",
)
def rental_real_estate_special_allowance_activity_5_special_allowance(context):
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_94", type="rate")
    part_ev = embedded("Part VI Use this part if an amount is shown on Part II, line 9.")
    col_ev = embedded("Special allowance")
    if line_9 is None or line_9 <= dollars(0) or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(round_dollars(line_9 * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_96",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_activity_5_remaining_loss",
)
def rental_real_estate_special_allowance_activity_5_remaining_loss(context):
    loss = field(context, "ca.source_documents.2025_3801.page_3.field_93", type="money")
    allowance = field(context, "ca.source_documents.2025_3801.page_3.field_95", type="money")
    source = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    if loss is None or allowance is None:
        return no_value(evidence=[source, source_from])
    remaining = loss - allowance
    if remaining < dollars(0):
        remaining = dollars(0)
    return value(remaining, evidence=[source, source_from])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_97",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_total_loss",
)
def rental_real_estate_special_allowance_total_loss(context):
    f69 = field(context, "ca.source_documents.2025_3801.page_3.field_69", type="money")
    f75 = field(context, "ca.source_documents.2025_3801.page_3.field_75", type="money")
    f81 = field(context, "ca.source_documents.2025_3801.page_3.field_81", type="money")
    f87 = field(context, "ca.source_documents.2025_3801.page_3.field_87", type="money")
    f93 = field(context, "ca.source_documents.2025_3801.page_3.field_93", type="money")
    source = embedded("Total . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ▶")
    loss_text = embedded("Loss")
    if (
        f69 is None
        and f75 is None
        and f81 is None
        and f87 is None
        and f93 is None
    ):
        return no_value(evidence=[source, loss_text])
    v69 = field(context, "ca.source_documents.2025_3801.page_3.field_69", type="money", blank="zero")
    v75 = field(context, "ca.source_documents.2025_3801.page_3.field_75", type="money", blank="zero")
    v81 = field(context, "ca.source_documents.2025_3801.page_3.field_81", type="money", blank="zero")
    v87 = field(context, "ca.source_documents.2025_3801.page_3.field_87", type="money", blank="zero")
    v93 = field(context, "ca.source_documents.2025_3801.page_3.field_93", type="money", blank="zero")
    return value(v69 + v75 + v81 + v87 + v93, evidence=[source, loss_text])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_98",
    type="rate",
    mode="calculated",
    provides="rental_real_estate_special_allowance_total_ratio",
)
def rental_real_estate_special_allowance_total_ratio(context):
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    source = embedded("1.00")
    if total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[source])
    return value(1.0, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_99",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_total_special_allowance",
)
def rental_real_estate_special_allowance_total_special_allowance(context):
    f71 = field(context, "ca.source_documents.2025_3801.page_3.field_71", type="money")
    f77 = field(context, "ca.source_documents.2025_3801.page_3.field_77", type="money")
    f83 = field(context, "ca.source_documents.2025_3801.page_3.field_83", type="money")
    f89 = field(context, "ca.source_documents.2025_3801.page_3.field_89", type="money")
    f95 = field(context, "ca.source_documents.2025_3801.page_3.field_95", type="money")
    source = embedded("Total . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ▶")
    allowance_text = embedded("Special allowance")
    if (
        f71 is None
        and f77 is None
        and f83 is None
        and f89 is None
        and f95 is None
    ):
        return no_value(evidence=[source, allowance_text])
    v71 = field(context, "ca.source_documents.2025_3801.page_3.field_71", type="money", blank="zero")
    v77 = field(context, "ca.source_documents.2025_3801.page_3.field_77", type="money", blank="zero")
    v83 = field(context, "ca.source_documents.2025_3801.page_3.field_83", type="money", blank="zero")
    v89 = field(context, "ca.source_documents.2025_3801.page_3.field_89", type="money", blank="zero")
    v95 = field(context, "ca.source_documents.2025_3801.page_3.field_95", type="money", blank="zero")
    return value(v71 + v77 + v83 + v89 + v95, evidence=[source, allowance_text])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_100",
    type="money",
    mode="calculated",
    provides="rental_real_estate_special_allowance_total_remaining_loss",
)
def rental_real_estate_special_allowance_total_remaining_loss(context):
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_97", type="money")
    total_allowance = field(context, "ca.source_documents.2025_3801.page_3.field_99", type="money")
    source = embedded("Subtract column (c)")
    source_from = embedded("from column (a)")
    if total_loss is None or total_allowance is None:
        return no_value(evidence=[source, source_from])
    remaining = total_loss - total_allowance
    if remaining < dollars(0):
        remaining = dollars(0)
    return value(remaining, evidence=[source, source_from])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_101",
    type="text",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_1_name",
)
def unallowed_losses_allocation_activity_1_name(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Name of activity")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    selected_name = None
    if l1 is not None and l1 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_1", type="text")
    elif l2 is not None and l2 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_7", type="text")
    elif l3 is not None and l3 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_13", type="text")
    elif l4 is not None and l4 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
    elif l5 is not None and l5 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
    elif l6 is not None and l6 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
    elif l7 is not None and l7 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
    elif l8 is not None and l8 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
    elif l9 is not None and l9 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
    elif l10 is not None and l10 > dollars(0):
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_102",
    type="text",
    mode="user_entry",
)
def unallowed_losses_allocation_activity_1_form_or_schedule(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    row_loss = field(context, "ca.source_documents.2025_3801.page_3.field_103", type="money")
    if row_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
        from_part_vi = False
        part_vi_form = None
        if l1 is not None and l1 > dollars(0):
            from_part_vi = True
            part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_68", type="text")
        elif l2 is not None and l2 > dollars(0):
            from_part_vi = True
            part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_74", type="text")
        elif l3 is not None and l3 > dollars(0):
            from_part_vi = True
            part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_80", type="text")
        elif l4 is not None and l4 > dollars(0):
            from_part_vi = True
            part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_86", type="text")
        elif l5 is not None and l5 > dollars(0):
            from_part_vi = True
            part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_92", type="text")
        if from_part_vi:
            if part_vi_form is None:
                return no_value(evidence=[part_ev, col_ev, col_ev_2])
            return value(part_vi_form, evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "unallowed_losses_allocation_activity_form_or_schedule.occurrence_1",
        type="text",
        label="Part VII - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_103",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_1_loss",
)
def unallowed_losses_allocation_activity_1_loss(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    selected_loss = None
    if l1 is not None and l1 > dollars(0):
        selected_loss = l1
    elif l2 is not None and l2 > dollars(0):
        selected_loss = l2
    elif l3 is not None and l3 > dollars(0):
        selected_loss = l3
    elif l4 is not None and l4 > dollars(0):
        selected_loss = l4
    elif l5 is not None and l5 > dollars(0):
        selected_loss = l5
    elif l6 is not None and l6 > dollars(0):
        selected_loss = l6
    elif l7 is not None and l7 > dollars(0):
        selected_loss = l7
    elif l8 is not None and l8 > dollars(0):
        selected_loss = l8
    elif l9 is not None and l9 > dollars(0):
        selected_loss = l9
    elif l10 is not None and l10 > dollars(0):
        selected_loss = l10
    if selected_loss is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_104",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_1_ratio",
)
def unallowed_losses_allocation_activity_1_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Ratio")
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_103", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_105",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_1_unallowed_loss",
)
def unallowed_losses_allocation_activity_1_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Unallowed loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_104", type="rate")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9 or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    total_unallowed = abs(line_3) - line_9
    return value(round_dollars(total_unallowed * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_106",
    type="text",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_2_name",
)
def unallowed_losses_allocation_activity_2_name(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Name of activity")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    selected_name = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if not found_second and l2 is not None and l2 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_7", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l3 is not None and l3 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_13", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l4 is not None and l4 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l5 is not None and l5 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l6 is not None and l6 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l7 is not None and l7 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l8 is not None and l8 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l9 is not None and l9 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
            found_second = True
        else:
            found_first = True
    if not found_second and l10 is not None and l10 > dollars(0):
        if found_first:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
            found_second = True
        else:
            found_first = True
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_107",
    type="text",
    mode="user_entry",
)
def unallowed_losses_allocation_activity_2_form_or_schedule(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    row_loss = field(context, "ca.source_documents.2025_3801.page_3.field_108", type="money")
    if row_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
        found_first = False
        from_part_vi = False
        part_vi_form = None
        if l1 is not None and l1 > dollars(0):
            found_first = True
        if not from_part_vi and l2 is not None and l2 > dollars(0):
            if found_first:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_74", type="text")
            else:
                found_first = True
        if not from_part_vi and l3 is not None and l3 > dollars(0):
            if found_first:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_80", type="text")
            else:
                found_first = True
        if not from_part_vi and l4 is not None and l4 > dollars(0):
            if found_first:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_86", type="text")
            else:
                found_first = True
        if not from_part_vi and l5 is not None and l5 > dollars(0):
            if found_first:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_92", type="text")
            else:
                found_first = True
        if from_part_vi:
            if part_vi_form is None:
                return no_value(evidence=[part_ev, col_ev, col_ev_2])
            return value(part_vi_form, evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "unallowed_losses_allocation_activity_form_or_schedule.occurrence_2",
        type="text",
        label="Part VII - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_108",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_2_loss",
)
def unallowed_losses_allocation_activity_2_loss(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    selected_loss = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if not found_second and l2 is not None and l2 > dollars(0):
        if found_first:
            selected_loss = l2
            found_second = True
        else:
            found_first = True
    if not found_second and l3 is not None and l3 > dollars(0):
        if found_first:
            selected_loss = l3
            found_second = True
        else:
            found_first = True
    if not found_second and l4 is not None and l4 > dollars(0):
        if found_first:
            selected_loss = l4
            found_second = True
        else:
            found_first = True
    if not found_second and l5 is not None and l5 > dollars(0):
        if found_first:
            selected_loss = l5
            found_second = True
        else:
            found_first = True
    if not found_second and l6 is not None and l6 > dollars(0):
        if found_first:
            selected_loss = l6
            found_second = True
        else:
            found_first = True
    if not found_second and l7 is not None and l7 > dollars(0):
        if found_first:
            selected_loss = l7
            found_second = True
        else:
            found_first = True
    if not found_second and l8 is not None and l8 > dollars(0):
        if found_first:
            selected_loss = l8
            found_second = True
        else:
            found_first = True
    if not found_second and l9 is not None and l9 > dollars(0):
        if found_first:
            selected_loss = l9
            found_second = True
        else:
            found_first = True
    if not found_second and l10 is not None and l10 > dollars(0):
        if found_first:
            selected_loss = l10
            found_second = True
        else:
            found_first = True
    if selected_loss is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_109",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_2_ratio",
)
def unallowed_losses_allocation_activity_2_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Ratio")
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_108", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_110",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_2_unallowed_loss",
)
def unallowed_losses_allocation_activity_2_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Unallowed loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_109", type="rate")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9 or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    total_unallowed = abs(line_3) - line_9
    return value(round_dollars(total_unallowed * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_111",
    type="text",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_3_name",
)
def unallowed_losses_allocation_activity_3_name(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Name of activity")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    selected_name = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l3 is not None and l3 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_13", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l4 is not None and l4 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l5 is not None and l5 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l6 is not None and l6 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l7 is not None and l7 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l8 is not None and l8 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l9 is not None and l9 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l10 is not None and l10 > dollars(0):
        if found_second:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_112",
    type="text",
    mode="user_entry",
)
def unallowed_losses_allocation_activity_3_form_or_schedule(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    row_loss = field(context, "ca.source_documents.2025_3801.page_3.field_113", type="money")
    if row_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
        found_first = False
        found_second = False
        from_part_vi = False
        part_vi_form = None
        if l1 is not None and l1 > dollars(0):
            found_first = True
        if l2 is not None and l2 > dollars(0):
            if found_first:
                found_second = True
            else:
                found_first = True
        if not from_part_vi and l3 is not None and l3 > dollars(0):
            if found_second:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_80", type="text")
            elif found_first:
                found_second = True
            else:
                found_first = True
        if not from_part_vi and l4 is not None and l4 > dollars(0):
            if found_second:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_86", type="text")
            elif found_first:
                found_second = True
            else:
                found_first = True
        if not from_part_vi and l5 is not None and l5 > dollars(0):
            if found_second:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_92", type="text")
            elif found_first:
                found_second = True
            else:
                found_first = True
        if from_part_vi:
            if part_vi_form is None:
                return no_value(evidence=[part_ev, col_ev, col_ev_2])
            return value(part_vi_form, evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "unallowed_losses_allocation_activity_form_or_schedule.occurrence_3",
        type="text",
        label="Part VII - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_113",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_3_loss",
)
def unallowed_losses_allocation_activity_3_loss(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    selected_loss = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l3 is not None and l3 > dollars(0):
        if found_second:
            selected_loss = l3
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l4 is not None and l4 > dollars(0):
        if found_second:
            selected_loss = l4
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l5 is not None and l5 > dollars(0):
        if found_second:
            selected_loss = l5
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l6 is not None and l6 > dollars(0):
        if found_second:
            selected_loss = l6
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l7 is not None and l7 > dollars(0):
        if found_second:
            selected_loss = l7
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l8 is not None and l8 > dollars(0):
        if found_second:
            selected_loss = l8
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l9 is not None and l9 > dollars(0):
        if found_second:
            selected_loss = l9
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_third and l10 is not None and l10 > dollars(0):
        if found_second:
            selected_loss = l10
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_loss is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_114",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_3_ratio",
)
def unallowed_losses_allocation_activity_3_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Ratio")
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_113", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_115",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_3_unallowed_loss",
)
def unallowed_losses_allocation_activity_3_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Unallowed loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_114", type="rate")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9 or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    total_unallowed = abs(line_3) - line_9
    return value(round_dollars(total_unallowed * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_116",
    type="text",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_4_name",
)
def unallowed_losses_allocation_activity_4_name(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Name of activity")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    found_fourth = False
    selected_name = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if l3 is not None and l3 > dollars(0):
        if found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l4 is not None and l4 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_19", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l5 is not None and l5 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l6 is not None and l6 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l7 is not None and l7 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l8 is not None and l8 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l9 is not None and l9 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l10 is not None and l10 > dollars(0):
        if found_third:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_117",
    type="text",
    mode="user_entry",
)
def unallowed_losses_allocation_activity_4_form_or_schedule(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    row_loss = field(context, "ca.source_documents.2025_3801.page_3.field_118", type="money")
    if row_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
        found_first = False
        found_second = False
        found_third = False
        from_part_vi = False
        part_vi_form = None
        if l1 is not None and l1 > dollars(0):
            found_first = True
        if l2 is not None and l2 > dollars(0):
            if found_first:
                found_second = True
            else:
                found_first = True
        if l3 is not None and l3 > dollars(0):
            if found_second:
                found_third = True
            elif found_first:
                found_second = True
            else:
                found_first = True
        if not from_part_vi and l4 is not None and l4 > dollars(0):
            if found_third:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_86", type="text")
            elif found_second:
                found_third = True
            elif found_first:
                found_second = True
            else:
                found_first = True
        if not from_part_vi and l5 is not None and l5 > dollars(0):
            if found_third:
                from_part_vi = True
                part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_92", type="text")
            elif found_second:
                found_third = True
            elif found_first:
                found_second = True
            else:
                found_first = True
        if from_part_vi:
            if part_vi_form is None:
                return no_value(evidence=[part_ev, col_ev, col_ev_2])
            return value(part_vi_form, evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "unallowed_losses_allocation_activity_form_or_schedule.occurrence_4",
        type="text",
        label="Part VII - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_118",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_4_loss",
)
def unallowed_losses_allocation_activity_4_loss(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    found_fourth = False
    selected_loss = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if l3 is not None and l3 > dollars(0):
        if found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l4 is not None and l4 > dollars(0):
        if found_third:
            selected_loss = l4
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l5 is not None and l5 > dollars(0):
        if found_third:
            selected_loss = l5
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l6 is not None and l6 > dollars(0):
        if found_third:
            selected_loss = l6
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l7 is not None and l7 > dollars(0):
        if found_third:
            selected_loss = l7
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l8 is not None and l8 > dollars(0):
        if found_third:
            selected_loss = l8
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l9 is not None and l9 > dollars(0):
        if found_third:
            selected_loss = l9
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fourth and l10 is not None and l10 > dollars(0):
        if found_third:
            selected_loss = l10
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_loss is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_119",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_4_ratio",
)
def unallowed_losses_allocation_activity_4_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Ratio")
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_118", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_120",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_4_unallowed_loss",
)
def unallowed_losses_allocation_activity_4_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Unallowed loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_119", type="rate")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9 or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    total_unallowed = abs(line_3) - line_9
    return value(round_dollars(total_unallowed * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_121",
    type="text",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_5_name",
)
def unallowed_losses_allocation_activity_5_name(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Name of activity")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    found_fourth = False
    found_fifth = False
    selected_name = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if l3 is not None and l3 > dollars(0):
        if found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if l4 is not None and l4 > dollars(0):
        if found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l5 is not None and l5 > dollars(0):
        if found_fourth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_25", type="text")
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l6 is not None and l6 > dollars(0):
        if found_fourth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l7 is not None and l7 > dollars(0):
        if found_fourth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l8 is not None and l8 > dollars(0):
        if found_fourth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l9 is not None and l9 > dollars(0):
        if found_fourth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l10 is not None and l10 > dollars(0):
        if found_fourth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_122",
    type="text",
    mode="user_entry",
)
def unallowed_losses_allocation_activity_5_form_or_schedule(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    row_loss = field(context, "ca.source_documents.2025_3801.page_3.field_123", type="money")
    if row_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
        if (
            l1 is not None
            and l1 > dollars(0)
            and l2 is not None
            and l2 > dollars(0)
            and l3 is not None
            and l3 > dollars(0)
            and l4 is not None
            and l4 > dollars(0)
            and l5 is not None
            and l5 > dollars(0)
        ):
            part_vi_form = field(context, "ca.source_documents.2025_3801.page_3.field_92", type="text")
            if part_vi_form is None:
                return no_value(evidence=[part_ev, col_ev, col_ev_2])
            return value(part_vi_form, evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "unallowed_losses_allocation_activity_form_or_schedule.occurrence_5",
        type="text",
        label="Part VII - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_123",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_5_loss",
)
def unallowed_losses_allocation_activity_5_loss(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    found_fourth = False
    found_fifth = False
    selected_loss = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if l3 is not None and l3 > dollars(0):
        if found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if l4 is not None and l4 > dollars(0):
        if found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l5 is not None and l5 > dollars(0):
        if found_fourth:
            selected_loss = l5
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l6 is not None and l6 > dollars(0):
        if found_fourth:
            selected_loss = l6
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l7 is not None and l7 > dollars(0):
        if found_fourth:
            selected_loss = l7
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l8 is not None and l8 > dollars(0):
        if found_fourth:
            selected_loss = l8
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l9 is not None and l9 > dollars(0):
        if found_fourth:
            selected_loss = l9
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_fifth and l10 is not None and l10 > dollars(0):
        if found_fourth:
            selected_loss = l10
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_loss is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_124",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_5_ratio",
)
def unallowed_losses_allocation_activity_5_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Ratio")
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_123", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_125",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_5_unallowed_loss",
)
def unallowed_losses_allocation_activity_5_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Unallowed loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_124", type="rate")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9 or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    total_unallowed = abs(line_3) - line_9
    return value(round_dollars(total_unallowed * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_126",
    type="text",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_6_name",
)
def unallowed_losses_allocation_activity_6_name(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Name of activity")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    found_fourth = False
    found_fifth = False
    found_sixth = False
    selected_name = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if l3 is not None and l3 > dollars(0):
        if found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if l4 is not None and l4 > dollars(0):
        if found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if l5 is not None and l5 > dollars(0):
        if found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l6 is not None and l6 > dollars(0):
        if found_fifth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_34", type="text")
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l7 is not None and l7 > dollars(0):
        if found_fifth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_40", type="text")
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l8 is not None and l8 > dollars(0):
        if found_fifth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_46", type="text")
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l9 is not None and l9 > dollars(0):
        if found_fifth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_52", type="text")
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l10 is not None and l10 > dollars(0):
        if found_fifth:
            selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_58", type="text")
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_name, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_127",
    type="text",
    mode="user_entry",
)
def unallowed_losses_allocation_activity_6_form_or_schedule(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    row_loss = field(context, "ca.source_documents.2025_3801.page_3.field_128", type="money")
    if row_loss is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    val = fact(
        context,
        "unallowed_losses_allocation_activity_form_or_schedule.occurrence_6",
        type="text",
        label="Part VII - Form or schedule to be reported on",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, col_ev_2])
    return value(val, evidence=[part_ev, col_ev, col_ev_2])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_128",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_6_loss",
)
def unallowed_losses_allocation_activity_6_loss(context):
    part_ev = embedded("Part seven. Allocation of Unallowed Losses")
    col_ev = embedded("Loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    found_first = False
    found_second = False
    found_third = False
    found_fourth = False
    found_fifth = False
    found_sixth = False
    selected_loss = None
    if l1 is not None and l1 > dollars(0):
        found_first = True
    if l2 is not None and l2 > dollars(0):
        if found_first:
            found_second = True
        else:
            found_first = True
    if l3 is not None and l3 > dollars(0):
        if found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if l4 is not None and l4 > dollars(0):
        if found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if l5 is not None and l5 > dollars(0):
        if found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l6 is not None and l6 > dollars(0):
        if found_fifth:
            selected_loss = l6
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l7 is not None and l7 > dollars(0):
        if found_fifth:
            selected_loss = l7
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l8 is not None and l8 > dollars(0):
        if found_fifth:
            selected_loss = l8
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l9 is not None and l9 > dollars(0):
        if found_fifth:
            selected_loss = l9
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if not found_sixth and l10 is not None and l10 > dollars(0):
        if found_fifth:
            selected_loss = l10
            found_sixth = True
        elif found_fourth:
            found_fifth = True
        elif found_third:
            found_fourth = True
        elif found_second:
            found_third = True
        elif found_first:
            found_second = True
        else:
            found_first = True
    if selected_loss is None:
        return no_value(evidence=[part_ev, col_ev])
    return value(selected_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_129",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_6_ratio",
)
def unallowed_losses_allocation_activity_6_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Ratio")
    activity_loss = field(context, "ca.source_documents.2025_3801.page_3.field_128", type="money")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if activity_loss is None or total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, col_ev])
    return value(activity_loss / total_loss, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_130",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_activity_6_unallowed_loss",
)
def unallowed_losses_allocation_activity_6_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Unallowed loss")
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    ratio = field(context, "ca.source_documents.2025_3801.page_3.field_129", type="rate")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9 or ratio is None:
        return no_value(evidence=[part_ev, col_ev])
    total_unallowed = abs(line_3) - line_9
    return value(round_dollars(total_unallowed * ratio), evidence=[part_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_131",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_total_loss",
)
def unallowed_losses_allocation_total_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Row 7. Total. Column (a). Loss.")
    f103 = field(context, "ca.source_documents.2025_3801.page_3.field_103", type="money")
    f108 = field(context, "ca.source_documents.2025_3801.page_3.field_108", type="money")
    f113 = field(context, "ca.source_documents.2025_3801.page_3.field_113", type="money")
    f118 = field(context, "ca.source_documents.2025_3801.page_3.field_118", type="money")
    f123 = field(context, "ca.source_documents.2025_3801.page_3.field_123", type="money")
    f128 = field(context, "ca.source_documents.2025_3801.page_3.field_128", type="money")
    if (
        f103 is None
        and f108 is None
        and f113 is None
        and f118 is None
        and f123 is None
        and f128 is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    v103 = field(context, "ca.source_documents.2025_3801.page_3.field_103", type="money", blank="zero")
    v108 = field(context, "ca.source_documents.2025_3801.page_3.field_108", type="money", blank="zero")
    v113 = field(context, "ca.source_documents.2025_3801.page_3.field_113", type="money", blank="zero")
    v118 = field(context, "ca.source_documents.2025_3801.page_3.field_118", type="money", blank="zero")
    v123 = field(context, "ca.source_documents.2025_3801.page_3.field_123", type="money", blank="zero")
    v128 = field(context, "ca.source_documents.2025_3801.page_3.field_128", type="money", blank="zero")
    return value(v103 + v108 + v113 + v118 + v123 + v128, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_132",
    type="rate",
    mode="calculated",
    provides="unallowed_losses_allocation_total_ratio",
)
def unallowed_losses_allocation_total_ratio(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    ratio_ev = embedded("1.00")
    total_loss = field(context, "ca.source_documents.2025_3801.page_3.field_131", type="money")
    if total_loss is None or total_loss <= dollars(0):
        return no_value(evidence=[part_ev, ratio_ev])
    return value(1.0, evidence=[part_ev, ratio_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_133",
    type="money",
    mode="calculated",
    provides="unallowed_losses_allocation_total_unallowed_loss",
)
def unallowed_losses_allocation_total_unallowed_loss(context):
    part_ev = embedded("Part VII Allocation of Unallowed Losses")
    col_ev = embedded("Row 7. Total. Column (c). Unallowed loss.")
    f105 = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money")
    f110 = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money")
    f115 = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money")
    f120 = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money")
    f125 = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money")
    f130 = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money")
    if (
        f105 is None
        and f110 is None
        and f115 is None
        and f120 is None
        and f125 is None
        and f130 is None
    ):
        return no_value(evidence=[part_ev, col_ev])
    v105 = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money", blank="zero")
    v110 = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money", blank="zero")
    v115 = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money", blank="zero")
    v120 = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money", blank="zero")
    v125 = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money", blank="zero")
    v130 = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money", blank="zero")
    return value(v105 + v110 + v115 + v120 + v125 + v130, evidence=[part_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_134",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_1_name",
)
def allowed_losses_activity_1_name(context):
    part_ev = embedded("Part eight. Allowed Losses. Row 1. Name of activity.")
    col_ev = embedded("Name of activity")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_1_part_vii_row",
        label="Part VIII, Row 1 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 1 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_101", type="text")
    elif row_choice == "row_2":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_106", type="text")
    elif row_choice == "row_3":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_111", type="text")
    elif row_choice == "row_4":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_116", type="text")
    elif row_choice == "row_5":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_121", type="text")
    elif row_choice == "row_6":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_126", type="text")
    else:
        selected_name = None
    if selected_name is None:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    return value(selected_name, evidence=[part_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_135",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_1_form_or_schedule",
)
def allowed_losses_activity_1_form_or_schedule(context):
    row_ev = embedded("Row 1. Form or schedule to be reported on.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_1_part_vii_row",
        label="Part VIII, Row 1 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 1 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    if row_choice == "row_1":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_102", type="text")
    elif row_choice == "row_2":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_107", type="text")
    elif row_choice == "row_3":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_112", type="text")
    elif row_choice == "row_4":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_117", type="text")
    elif row_choice == "row_5":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_122", type="text")
    elif row_choice == "row_6":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_127", type="text")
    else:
        selected_form = None
    if selected_form is None:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    return value(selected_form, evidence=[row_ev, col_ev, col_ev_2, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_136",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_1_loss",
)
def allowed_losses_activity_1_loss(context):
    row_ev = embedded("Row 1. Column (a). Loss.")
    col_ev = embedded("Loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_1_part_vii_row",
        label="Part VIII, Row 1 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 1 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    current_row = "none"
    selected_slot = None
    if l1 is not None and l1 > dollars(0):
        current_row = "row_1"
        if current_row == row_choice:
            selected_slot = "s1"
    if selected_slot is None and l2 is not None and l2 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        if current_row == row_choice:
            selected_slot = "s2"
    if selected_slot is None and l3 is not None and l3 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        if current_row == row_choice:
            selected_slot = "s3"
    if selected_slot is None and l4 is not None and l4 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        if current_row == row_choice:
            selected_slot = "s4"
    if selected_slot is None and l5 is not None and l5 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        if current_row == row_choice:
            selected_slot = "s5"
    if selected_slot is None and l6 is not None and l6 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s6"
    if selected_slot is None and l7 is not None and l7 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s7"
    if selected_slot is None and l8 is not None and l8 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s8"
    if selected_slot is None and l9 is not None and l9 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s9"
    if selected_slot is None and l10 is not None and l10 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s10"
    if selected_slot == "s1":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s2":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s3":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s4":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s5":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s6":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s7":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s8":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s9":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s10":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    return no_value(evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_137",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_1_unallowed_loss",
)
def allowed_losses_activity_1_unallowed_loss(context):
    row_ev = embedded("Row 1. Column (b). Unallowed loss.")
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_1_part_vii_row",
        label="Part VIII, Row 1 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 1 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money")
    elif row_choice == "row_2":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money")
    elif row_choice == "row_3":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money")
    elif row_choice == "row_4":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money")
    elif row_choice == "row_5":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money")
    elif row_choice == "row_6":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money")
    else:
        selected_unallowed = None
    if selected_unallowed is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_unallowed, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_138",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_1_allowed_loss",
)
def allowed_losses_activity_1_allowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 1. Column (c). Allowed loss.")
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_136", type="money")
    col_b = field(context, "ca.source_documents.2025_3801.page_3.field_137", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    return value(max(col_a - col_b, dollars(0)), evidence=[part_ev, row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_139",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_2_name",
)
def allowed_losses_activity_2_name(context):
    row_ev = embedded("Row 2. Name of activity.")
    col_ev = embedded("Name of activity")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_2_part_vii_row",
        label="Part VIII, Row 2 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 2 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_101", type="text")
    elif row_choice == "row_2":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_106", type="text")
    elif row_choice == "row_3":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_111", type="text")
    elif row_choice == "row_4":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_116", type="text")
    elif row_choice == "row_5":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_121", type="text")
    elif row_choice == "row_6":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_126", type="text")
    else:
        selected_name = None
    if selected_name is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_name, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_140",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_2_form_or_schedule",
)
def allowed_losses_activity_2_form_or_schedule(context):
    row_ev = embedded("Row 2. Form or schedule to be reported on.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_2_part_vii_row",
        label="Part VIII, Row 2 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 2 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    if row_choice == "row_1":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_102", type="text")
    elif row_choice == "row_2":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_107", type="text")
    elif row_choice == "row_3":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_112", type="text")
    elif row_choice == "row_4":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_117", type="text")
    elif row_choice == "row_5":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_122", type="text")
    elif row_choice == "row_6":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_127", type="text")
    else:
        selected_form = None
    if selected_form is None:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    return value(selected_form, evidence=[row_ev, col_ev, col_ev_2, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_141",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_2_loss",
)
def allowed_losses_activity_2_loss(context):
    row_ev = embedded("Row 2. Column (a). Loss.")
    col_ev = embedded("Loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_2_part_vii_row",
        label="Part VIII, Row 2 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 2 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    current_row = "none"
    selected_slot = None
    if l1 is not None and l1 > dollars(0):
        current_row = "row_1"
        if current_row == row_choice:
            selected_slot = "s1"
    if selected_slot is None and l2 is not None and l2 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        if current_row == row_choice:
            selected_slot = "s2"
    if selected_slot is None and l3 is not None and l3 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        if current_row == row_choice:
            selected_slot = "s3"
    if selected_slot is None and l4 is not None and l4 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        if current_row == row_choice:
            selected_slot = "s4"
    if selected_slot is None and l5 is not None and l5 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        if current_row == row_choice:
            selected_slot = "s5"
    if selected_slot is None and l6 is not None and l6 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s6"
    if selected_slot is None and l7 is not None and l7 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s7"
    if selected_slot is None and l8 is not None and l8 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s8"
    if selected_slot is None and l9 is not None and l9 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s9"
    if selected_slot is None and l10 is not None and l10 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s10"
    if selected_slot == "s1":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s2":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s3":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s4":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s5":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s6":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s7":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s8":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s9":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s10":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    return no_value(evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_142",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_2_unallowed_loss",
)
def allowed_losses_activity_2_unallowed_loss(context):
    row_ev = embedded("Row 2. Column (b). Unallowed loss.")
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_2_part_vii_row",
        label="Part VIII, Row 2 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 2 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money")
    elif row_choice == "row_2":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money")
    elif row_choice == "row_3":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money")
    elif row_choice == "row_4":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money")
    elif row_choice == "row_5":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money")
    elif row_choice == "row_6":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money")
    else:
        selected_unallowed = None
    if selected_unallowed is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_unallowed, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_143",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_2_allowed_loss",
)
def allowed_losses_activity_2_allowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 2. Column (c). Allowed loss.")
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_141", type="money")
    col_b = field(context, "ca.source_documents.2025_3801.page_3.field_142", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    return value(max(col_a - col_b, dollars(0)), evidence=[part_ev, row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_144",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_3_name",
)
def allowed_losses_activity_3_name(context):
    row_ev = embedded("Row 3. Name of activity.")
    col_ev = embedded("Name of activity")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_3_part_vii_row",
        label="Part VIII, Row 3 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 3 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_101", type="text")
    elif row_choice == "row_2":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_106", type="text")
    elif row_choice == "row_3":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_111", type="text")
    elif row_choice == "row_4":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_116", type="text")
    elif row_choice == "row_5":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_121", type="text")
    elif row_choice == "row_6":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_126", type="text")
    else:
        selected_name = None
    if selected_name is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_name, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_145",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_4_name",
)
def allowed_losses_activity_4_name(context):
    row_ev = embedded("Row 4. Name of activity.")
    col_ev = embedded("Name of activity")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_4_part_vii_row",
        label="Part VIII, Row 4 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 4 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_101", type="text")
    elif row_choice == "row_2":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_106", type="text")
    elif row_choice == "row_3":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_111", type="text")
    elif row_choice == "row_4":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_116", type="text")
    elif row_choice == "row_5":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_121", type="text")
    elif row_choice == "row_6":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_126", type="text")
    else:
        selected_name = None
    if selected_name is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_name, evidence=[row_ev, col_ev, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_146",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_3_form_or_schedule",
)
def allowed_losses_activity_3_form_or_schedule(context):
    row_ev = embedded("Row 3. Form or schedule to be reported on.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_3_part_vii_row",
        label="Part VIII, Row 3 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 3 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    if row_choice == "row_1":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_102", type="text")
    elif row_choice == "row_2":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_107", type="text")
    elif row_choice == "row_3":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_112", type="text")
    elif row_choice == "row_4":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_117", type="text")
    elif row_choice == "row_5":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_122", type="text")
    elif row_choice == "row_6":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_127", type="text")
    else:
        selected_form = None
    if selected_form is None:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    return value(selected_form, evidence=[row_ev, col_ev, col_ev_2, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_147",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_3_loss",
)
def allowed_losses_activity_3_loss(context):
    row_ev = embedded("Row 3. Column (a). Loss.")
    col_ev = embedded("Loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_3_part_vii_row",
        label="Part VIII, Row 3 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 3 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    current_row = "none"
    selected_slot = None
    if l1 is not None and l1 > dollars(0):
        current_row = "row_1"
        if current_row == row_choice:
            selected_slot = "s1"
    if selected_slot is None and l2 is not None and l2 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        if current_row == row_choice:
            selected_slot = "s2"
    if selected_slot is None and l3 is not None and l3 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        if current_row == row_choice:
            selected_slot = "s3"
    if selected_slot is None and l4 is not None and l4 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        if current_row == row_choice:
            selected_slot = "s4"
    if selected_slot is None and l5 is not None and l5 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        if current_row == row_choice:
            selected_slot = "s5"
    if selected_slot is None and l6 is not None and l6 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s6"
    if selected_slot is None and l7 is not None and l7 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s7"
    if selected_slot is None and l8 is not None and l8 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s8"
    if selected_slot is None and l9 is not None and l9 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s9"
    if selected_slot is None and l10 is not None and l10 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s10"
    if selected_slot == "s1":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s2":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s3":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s4":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s5":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s6":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s7":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s8":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s9":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s10":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    return no_value(evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_148",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_3_unallowed_loss",
)
def allowed_losses_activity_3_unallowed_loss(context):
    row_ev = embedded("Row 3. Column (b). Unallowed loss.")
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_3_part_vii_row",
        label="Part VIII, Row 3 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 3 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money")
    elif row_choice == "row_2":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money")
    elif row_choice == "row_3":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money")
    elif row_choice == "row_4":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money")
    elif row_choice == "row_5":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money")
    elif row_choice == "row_6":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money")
    else:
        selected_unallowed = None
    if selected_unallowed is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_unallowed, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_149",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_3_allowed_loss",
)
def allowed_losses_activity_3_allowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 3. Column (c). Allowed loss.")
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_147", type="money")
    col_b = field(context, "ca.source_documents.2025_3801.page_3.field_148", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    return value(max(col_a - col_b, dollars(0)), evidence=[part_ev, row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_150",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_4_form_or_schedule",
)
def allowed_losses_activity_4_form_or_schedule(context):
    row_ev = embedded("Row 4. Form or schedule to be reported on.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_4_part_vii_row",
        label="Part VIII, Row 4 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 4 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    if row_choice == "row_1":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_102", type="text")
    elif row_choice == "row_2":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_107", type="text")
    elif row_choice == "row_3":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_112", type="text")
    elif row_choice == "row_4":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_117", type="text")
    elif row_choice == "row_5":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_122", type="text")
    elif row_choice == "row_6":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_127", type="text")
    else:
        selected_form = None
    if selected_form is None:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    return value(selected_form, evidence=[row_ev, col_ev, col_ev_2, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_151",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_4_loss",
)
def allowed_losses_activity_4_loss(context):
    row_ev = embedded("Row 4. Column (a). Loss.")
    col_ev = embedded("Loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_4_part_vii_row",
        label="Part VIII, Row 4 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 4 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    current_row = "none"
    selected_slot = None
    if l1 is not None and l1 > dollars(0):
        current_row = "row_1"
        if current_row == row_choice:
            selected_slot = "s1"
    if selected_slot is None and l2 is not None and l2 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        if current_row == row_choice:
            selected_slot = "s2"
    if selected_slot is None and l3 is not None and l3 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        if current_row == row_choice:
            selected_slot = "s3"
    if selected_slot is None and l4 is not None and l4 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        if current_row == row_choice:
            selected_slot = "s4"
    if selected_slot is None and l5 is not None and l5 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        if current_row == row_choice:
            selected_slot = "s5"
    if selected_slot is None and l6 is not None and l6 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s6"
    if selected_slot is None and l7 is not None and l7 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s7"
    if selected_slot is None and l8 is not None and l8 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s8"
    if selected_slot is None and l9 is not None and l9 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s9"
    if selected_slot is None and l10 is not None and l10 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s10"
    if selected_slot == "s1":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s2":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s3":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s4":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s5":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s6":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s7":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s8":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s9":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s10":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    return no_value(evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_152",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_4_unallowed_loss",
)
def allowed_losses_activity_4_unallowed_loss(context):
    row_ev = embedded("Row 4. Column (b). Unallowed loss.")
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_4_part_vii_row",
        label="Part VIII, Row 4 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 4 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money")
    elif row_choice == "row_2":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money")
    elif row_choice == "row_3":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money")
    elif row_choice == "row_4":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money")
    elif row_choice == "row_5":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money")
    elif row_choice == "row_6":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money")
    else:
        selected_unallowed = None
    if selected_unallowed is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_unallowed, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_153",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_4_allowed_loss",
)
def allowed_losses_activity_4_allowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 4. Column (c). Allowed loss.")
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_151", type="money")
    col_b = field(context, "ca.source_documents.2025_3801.page_3.field_152", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    return value(max(col_a - col_b, dollars(0)), evidence=[part_ev, row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_154",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_5_name",
)
def allowed_losses_activity_5_name(context):
    row_ev = embedded("Row 5. Name of activity.")
    col_ev = embedded("Name of activity")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_5_part_vii_row",
        label="Part VIII, Row 5 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 5 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_101", type="text")
    elif row_choice == "row_2":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_106", type="text")
    elif row_choice == "row_3":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_111", type="text")
    elif row_choice == "row_4":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_116", type="text")
    elif row_choice == "row_5":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_121", type="text")
    elif row_choice == "row_6":
        selected_name = field(context, "ca.source_documents.2025_3801.page_3.field_126", type="text")
    else:
        selected_name = None
    if selected_name is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_name, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_155",
    type="text",
    mode="calculated",
    provides="allowed_losses_activity_5_form_or_schedule",
)
def allowed_losses_activity_5_form_or_schedule(context):
    row_ev = embedded("Row 5. Form or schedule to be reported on.")
    col_ev = embedded("Form or schedule")
    col_ev_2 = embedded("to be reported on")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_5_part_vii_row",
        label="Part VIII, Row 5 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 5 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    if row_choice == "row_1":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_102", type="text")
    elif row_choice == "row_2":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_107", type="text")
    elif row_choice == "row_3":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_112", type="text")
    elif row_choice == "row_4":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_117", type="text")
    elif row_choice == "row_5":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_122", type="text")
    elif row_choice == "row_6":
        selected_form = field(context, "ca.source_documents.2025_3801.page_3.field_127", type="text")
    else:
        selected_form = None
    if selected_form is None:
        return no_value(evidence=[row_ev, col_ev, col_ev_2, inst_ev])
    return value(selected_form, evidence=[row_ev, col_ev, col_ev_2, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_156",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_5_loss",
)
def allowed_losses_activity_5_loss(context):
    row_ev = embedded("Row 5. Column (a). Loss.")
    col_ev = embedded("Loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_5_part_vii_row",
        label="Part VIII, Row 5 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 5 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if line_9 > dollars(0):
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_72", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_78", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_84", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_90", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_96", type="money")
    else:
        l1 = field(context, "ca.source_documents.2025_3801.page_3.field_6", type="money")
        l2 = field(context, "ca.source_documents.2025_3801.page_3.field_12", type="money")
        l3 = field(context, "ca.source_documents.2025_3801.page_3.field_18", type="money")
        l4 = field(context, "ca.source_documents.2025_3801.page_3.field_24", type="money")
        l5 = field(context, "ca.source_documents.2025_3801.page_3.field_26", type="money")
    l6 = field(context, "ca.source_documents.2025_3801.page_3.field_39", type="money")
    l7 = field(context, "ca.source_documents.2025_3801.page_3.field_45", type="money")
    l8 = field(context, "ca.source_documents.2025_3801.page_3.field_51", type="money")
    l9 = field(context, "ca.source_documents.2025_3801.page_3.field_57", type="money")
    l10 = field(context, "ca.source_documents.2025_3801.page_3.field_63", type="money")
    current_row = "none"
    selected_slot = None
    if l1 is not None and l1 > dollars(0):
        current_row = "row_1"
        if current_row == row_choice:
            selected_slot = "s1"
    if selected_slot is None and l2 is not None and l2 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        if current_row == row_choice:
            selected_slot = "s2"
    if selected_slot is None and l3 is not None and l3 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        if current_row == row_choice:
            selected_slot = "s3"
    if selected_slot is None and l4 is not None and l4 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        if current_row == row_choice:
            selected_slot = "s4"
    if selected_slot is None and l5 is not None and l5 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        if current_row == row_choice:
            selected_slot = "s5"
    if selected_slot is None and l6 is not None and l6 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s6"
    if selected_slot is None and l7 is not None and l7 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s7"
    if selected_slot is None and l8 is not None and l8 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s8"
    if selected_slot is None and l9 is not None and l9 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s9"
    if selected_slot is None and l10 is not None and l10 > dollars(0):
        if current_row == "none":
            current_row = "row_1"
        elif current_row == "row_1":
            current_row = "row_2"
        elif current_row == "row_2":
            current_row = "row_3"
        elif current_row == "row_3":
            current_row = "row_4"
        elif current_row == "row_4":
            current_row = "row_5"
        elif current_row == "row_5":
            current_row = "row_6"
        else:
            current_row = "overflow"
        if current_row == row_choice:
            selected_slot = "s10"
    if selected_slot == "s1":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_3", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_4", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s2":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_9", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_10", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s3":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_15", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_16", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s4":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_21", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_22", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s5":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_28", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_29", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s6":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_36", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_37", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s7":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_42", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_43", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s8":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_48", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_49", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s9":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_54", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_55", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    if selected_slot == "s10":
        col_b = field(context, "ca.source_documents.2025_3801.page_3.field_60", type="money", blank="zero")
        col_c = field(context, "ca.source_documents.2025_3801.page_3.field_61", type="money", blank="zero")
        return value(col_b + col_c, evidence=[row_ev, col_ev, inst_ev])
    return no_value(evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_157",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_5_unallowed_loss",
)
def allowed_losses_activity_5_unallowed_loss(context):
    row_ev = embedded("Row 5. Column (b). Unallowed loss.")
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    row_choice = choice(
        context,
        "allowed_losses_activity_5_part_vii_row",
        label="Part VIII, Row 5 — Part VII activity row",
        description="Select the Part VII row for the activity reported on Part VIII, Row 5 (or None if this row is unused).",
        options={
            "none": "None (unused row)",
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if row_choice is None or row_choice == "none":
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if row_choice == "row_1":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_105", type="money")
    elif row_choice == "row_2":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_110", type="money")
    elif row_choice == "row_3":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_115", type="money")
    elif row_choice == "row_4":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_120", type="money")
    elif row_choice == "row_5":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_125", type="money")
    elif row_choice == "row_6":
        selected_unallowed = field(context, "ca.source_documents.2025_3801.page_3.field_130", type="money")
    else:
        selected_unallowed = None
    if selected_unallowed is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(selected_unallowed, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_158",
    type="money",
    mode="calculated",
    provides="allowed_losses_activity_5_allowed_loss",
)
def allowed_losses_activity_5_allowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 5. Column (c). Allowed loss.")
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    col_a = field(context, "ca.source_documents.2025_3801.page_3.field_156", type="money")
    col_b = field(context, "ca.source_documents.2025_3801.page_3.field_157", type="money")
    if col_a is None or col_b is None:
        return no_value(evidence=[part_ev, row_ev, col_ev, inst_ev])
    return value(max(col_a - col_b, dollars(0)), evidence=[part_ev, row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_159",
    type="money",
    mode="calculated",
    provides="allowed_losses_total_loss",
)
def allowed_losses_total_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 6. Total. Column (a). Loss.")
    col_ev = embedded("Loss")
    f136 = field(context, "ca.source_documents.2025_3801.page_3.field_136", type="money")
    f141 = field(context, "ca.source_documents.2025_3801.page_3.field_141", type="money")
    f147 = field(context, "ca.source_documents.2025_3801.page_3.field_147", type="money")
    f151 = field(context, "ca.source_documents.2025_3801.page_3.field_151", type="money")
    f156 = field(context, "ca.source_documents.2025_3801.page_3.field_156", type="money")
    if (
        f136 is None
        and f141 is None
        and f147 is None
        and f151 is None
        and f156 is None
    ):
        return no_value(evidence=[part_ev, row_ev, col_ev])
    v136 = field(context, "ca.source_documents.2025_3801.page_3.field_136", type="money", blank="zero")
    v141 = field(context, "ca.source_documents.2025_3801.page_3.field_141", type="money", blank="zero")
    v147 = field(context, "ca.source_documents.2025_3801.page_3.field_147", type="money", blank="zero")
    v151 = field(context, "ca.source_documents.2025_3801.page_3.field_151", type="money", blank="zero")
    v156 = field(context, "ca.source_documents.2025_3801.page_3.field_156", type="money", blank="zero")
    return value(v136 + v141 + v147 + v151 + v156, evidence=[part_ev, row_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_160",
    type="money",
    mode="calculated",
    provides="allowed_losses_total_unallowed_loss",
)
def allowed_losses_total_unallowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 6. Total. Column (b). Unallowed loss.")
    col_ev = embedded("Unallowed loss")
    f137 = field(context, "ca.source_documents.2025_3801.page_3.field_137", type="money")
    f142 = field(context, "ca.source_documents.2025_3801.page_3.field_142", type="money")
    f148 = field(context, "ca.source_documents.2025_3801.page_3.field_148", type="money")
    f152 = field(context, "ca.source_documents.2025_3801.page_3.field_152", type="money")
    f157 = field(context, "ca.source_documents.2025_3801.page_3.field_157", type="money")
    if (
        f137 is None
        and f142 is None
        and f148 is None
        and f152 is None
        and f157 is None
    ):
        return no_value(evidence=[part_ev, row_ev, col_ev])
    v137 = field(context, "ca.source_documents.2025_3801.page_3.field_137", type="money", blank="zero")
    v142 = field(context, "ca.source_documents.2025_3801.page_3.field_142", type="money", blank="zero")
    v148 = field(context, "ca.source_documents.2025_3801.page_3.field_148", type="money", blank="zero")
    v152 = field(context, "ca.source_documents.2025_3801.page_3.field_152", type="money", blank="zero")
    v157 = field(context, "ca.source_documents.2025_3801.page_3.field_157", type="money", blank="zero")
    return value(v137 + v142 + v148 + v152 + v157, evidence=[part_ev, row_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_3.field_161",
    type="money",
    mode="calculated",
    provides="allowed_losses_total_allowed_loss",
)
def allowed_losses_total_allowed_loss(context):
    part_ev = embedded("Part VIII Allowed Losses")
    row_ev = embedded("Row 6. Total. Column (c). Allowed loss.")
    col_ev = embedded("Allowed loss")
    f138 = field(context, "ca.source_documents.2025_3801.page_3.field_138", type="money")
    f143 = field(context, "ca.source_documents.2025_3801.page_3.field_143", type="money")
    f149 = field(context, "ca.source_documents.2025_3801.page_3.field_149", type="money")
    f153 = field(context, "ca.source_documents.2025_3801.page_3.field_153", type="money")
    f158 = field(context, "ca.source_documents.2025_3801.page_3.field_158", type="money")
    if (
        f138 is None
        and f143 is None
        and f149 is None
        and f153 is None
        and f158 is None
    ):
        return no_value(evidence=[part_ev, row_ev, col_ev])
    v138 = field(context, "ca.source_documents.2025_3801.page_3.field_138", type="money", blank="zero")
    v143 = field(context, "ca.source_documents.2025_3801.page_3.field_143", type="money", blank="zero")
    v149 = field(context, "ca.source_documents.2025_3801.page_3.field_149", type="money", blank="zero")
    v153 = field(context, "ca.source_documents.2025_3801.page_3.field_153", type="money", blank="zero")
    v158 = field(context, "ca.source_documents.2025_3801.page_3.field_158", type="money", blank="zero")
    return value(v138 + v143 + v149 + v153 + v158, evidence=[part_ev, row_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_1",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_1_form_or_schedule(context):
    part_ev = embedded(
        "Part nine. Name of activity. Form or schedule to be reported on: Form or schedule 1. Enter form or schedule number."
    )
    col_ev = embedded("Form or schedule")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.form_or_schedule_1",
        type="text",
        label="Part IX - Form or schedule to be reported on (Form or schedule 1)",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    return value(val, evidence=[part_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_2",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_1_net_loss_plus_prior_year_unallowed_loss(context):
    row_ev = embedded(
        "Line 1 a. Net loss plus prior year unallowed loss from form or schedule. Column (a)."
    )
    col_ev = embedded("1a Net loss plus prior year unallowed")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_net_loss_plus_prior_year_unallowed_loss.form_or_schedule_1",
        type="money",
        label="Part IX - 1a Net loss plus prior year unallowed loss from form or schedule (Form or schedule 1)",
    )
    if val is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(val, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_3",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_1_net_income(context):
    row_ev = embedded("Line 1 b. Net income from form or schedule. Column (a).")
    col_ev = embedded("b Net income from")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_net_income.form_or_schedule_1",
        type="money",
        label="Part IX - 1b Net income from form or schedule (Form or schedule 1)",
    )
    if val is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(val, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_4",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_1_net_loss",
)
def multiple_forms_activity_1_net_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (b)."
    )
    sub_ev = embedded("c Subtract line 1b")
    zero_ev = embedded("from line 1a. If zero")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, sub_ev, zero_ev, inst_ev])
    f2 = field(context, "ca.source_documents.2025_3801.page_4.field_2", type="money")
    f3 = field(context, "ca.source_documents.2025_3801.page_4.field_3", type="money")
    if f2 is None and f3 is None:
        return no_value(evidence=[row_ev, sub_ev, zero_ev, inst_ev])
    val_1a = field(context, "ca.source_documents.2025_3801.page_4.field_2", type="money", blank="zero")
    val_1b = field(context, "ca.source_documents.2025_3801.page_4.field_3", type="money", blank="zero")
    return value(max(val_1a - val_1b, dollars(0)), evidence=[row_ev, sub_ev, zero_ev, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_5",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_1_ratio",
)
def multiple_forms_activity_1_ratio(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (c). Ratio."
    )
    col_ev = embedded("Ratio")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_4", type="money")
    total_net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_22", type="money")
    if (
        net_loss is None
        or net_loss <= dollars(0)
        or total_net_loss is None
        or total_net_loss <= dollars(0)
    ):
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(net_loss / total_net_loss, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_6",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_1_unallowed_loss",
)
def multiple_forms_activity_1_unallowed_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (d). Unallowed loss."
    )
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    ratio = field(context, "ca.source_documents.2025_3801.page_4.field_5", type="rate")
    if ratio is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    part_vii_row = choice(
        context,
        "multiple_forms_activity_part_vii_row",
        label="Part IX — Part VII activity row",
        description="Select which Part VII row (1–6) holds the activity that is reported on more than one form or schedule.",
        options={
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if part_vii_row is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if part_vii_row == "row_1":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_105", type="money", blank="zero"
        )
    elif part_vii_row == "row_2":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_110", type="money", blank="zero"
        )
    elif part_vii_row == "row_3":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_115", type="money", blank="zero"
        )
    elif part_vii_row == "row_4":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_120", type="money", blank="zero"
        )
    elif part_vii_row == "row_5":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_125", type="money", blank="zero"
        )
    elif part_vii_row == "row_6":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_130", type="money", blank="zero"
        )
    else:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(round_dollars(activity_unallowed * ratio), evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_7",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_1_allowed_loss",
)
def multiple_forms_activity_1_allowed_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (e). Allowed loss."
    )
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    line_1a = field(context, "ca.source_documents.2025_3801.page_4.field_2", type="money")
    if line_1a is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    line_1c = field(context, "ca.source_documents.2025_3801.page_4.field_4", type="money")
    col_d = field(context, "ca.source_documents.2025_3801.page_4.field_6", type="money")
    if line_1c is not None and line_1c > dollars(0) and col_d is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    unallowed = col_d if col_d is not None else dollars(0)
    return value(max(line_1a - unallowed, dollars(0)), evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_8",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_2_form_or_schedule(context):
    part_ev = embedded(
        "Form or schedule to be reported on: Form or schedule 2. Enter form or schedule number."
    )
    col_ev = embedded("Form or schedule")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.form_or_schedule_2",
        type="text",
        label="Part IX - Form or schedule to be reported on (Form or schedule 2)",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    return value(val, evidence=[part_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_9",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_2_net_loss_plus_prior_year_unallowed_loss(context):
    row_ev = embedded(
        "Line 1 a. Net loss plus prior year unallowed loss from form or schedule. Column (a)."
    )
    col_ev = embedded("1a Net loss plus prior year unallowed")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_net_loss_plus_prior_year_unallowed_loss.form_or_schedule_2",
        type="money",
        label="Part IX - 1a Net loss plus prior year unallowed loss from form or schedule (Form or schedule 2)",
    )
    if val is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(val, evidence=[row_ev, col_ev, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_10",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_2_net_income(context):
    row_ev = embedded("Line 1 b. Net income from form or schedule. Column (a).")
    col_ev = embedded("b Net income from")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_net_income.form_or_schedule_2",
        type="money",
        label="Part IX - 1b Net income from form or schedule (Form or schedule 2)",
    )
    if val is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(val, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_11",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_2_net_loss",
)
def multiple_forms_activity_2_net_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (b)."
    )
    sub_ev = embedded("c Subtract line 1b")
    zero_ev = embedded("from line 1a. If zero")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, sub_ev, zero_ev, inst_ev])
    f9 = field(context, "ca.source_documents.2025_3801.page_4.field_9", type="money")
    f10 = field(context, "ca.source_documents.2025_3801.page_4.field_10", type="money")
    if f9 is None and f10 is None:
        return no_value(evidence=[row_ev, sub_ev, zero_ev, inst_ev])
    val_1a = field(context, "ca.source_documents.2025_3801.page_4.field_9", type="money", blank="zero")
    val_1b = field(context, "ca.source_documents.2025_3801.page_4.field_10", type="money", blank="zero")
    return value(max(val_1a - val_1b, dollars(0)), evidence=[row_ev, sub_ev, zero_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_12",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_2_ratio",
)
def multiple_forms_activity_2_ratio(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (c). Ratio."
    )
    col_ev = embedded("Ratio")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_11", type="money")
    total_net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_22", type="money")
    if (
        net_loss is None
        or net_loss <= dollars(0)
        or total_net_loss is None
        or total_net_loss <= dollars(0)
    ):
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(net_loss / total_net_loss, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_13",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_2_unallowed_loss",
)
def multiple_forms_activity_2_unallowed_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (d). Unallowed loss."
    )
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    ratio = field(context, "ca.source_documents.2025_3801.page_4.field_12", type="rate")
    if ratio is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    part_vii_row = choice(
        context,
        "multiple_forms_activity_part_vii_row",
        label="Part IX — Part VII activity row",
        description="Select which Part VII row (1–6) holds the activity that is reported on more than one form or schedule.",
        options={
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if part_vii_row is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if part_vii_row == "row_1":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_105", type="money", blank="zero"
        )
    elif part_vii_row == "row_2":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_110", type="money", blank="zero"
        )
    elif part_vii_row == "row_3":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_115", type="money", blank="zero"
        )
    elif part_vii_row == "row_4":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_120", type="money", blank="zero"
        )
    elif part_vii_row == "row_5":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_125", type="money", blank="zero"
        )
    elif part_vii_row == "row_6":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_130", type="money", blank="zero"
        )
    else:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(round_dollars(activity_unallowed * ratio), evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_14",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_2_allowed_loss",
)
def multiple_forms_activity_2_allowed_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (e). Allowed loss."
    )
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    line_1a = field(context, "ca.source_documents.2025_3801.page_4.field_9", type="money")
    if line_1a is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    line_1c = field(context, "ca.source_documents.2025_3801.page_4.field_11", type="money")
    col_d = field(context, "ca.source_documents.2025_3801.page_4.field_13", type="money")
    if line_1c is not None and line_1c > dollars(0) and col_d is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    unallowed = col_d if col_d is not None else dollars(0)
    return value(max(line_1a - unallowed, dollars(0)), evidence=[row_ev, col_ev, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_15",
    type="text",
    mode="user_entry",
)
def multiple_forms_activity_3_form_or_schedule(context):
    part_ev = embedded(
        "Form or schedule to be reported on: Form or schedule 3. Enter form or schedule number."
    )
    col_ev = embedded("Form or schedule")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_form_or_schedule.form_or_schedule_3",
        type="text",
        label="Part IX - Form or schedule to be reported on (Form or schedule 3)",
    )
    if val is None:
        return no_value(evidence=[part_ev, col_ev, inst_ev])
    return value(val, evidence=[part_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_16",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_3_net_loss_plus_prior_year_unallowed_loss(context):
    row_ev = embedded(
        "Line 1 a. Net loss plus prior year unallowed loss from form or schedule. Column (a)."
    )
    col_ev = embedded("1a Net loss plus prior year unallowed")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_net_loss_plus_prior_year_unallowed_loss.form_or_schedule_3",
        type="money",
        label="Part IX - 1a Net loss plus prior year unallowed loss from form or schedule (Form or schedule 3)",
    )
    if val is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(val, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_17",
    type="money",
    mode="user_entry",
)
def multiple_forms_activity_3_net_income(context):
    row_ev = embedded("Line 1 b. Net income from form or schedule. Column (a).")
    col_ev = embedded("b Net income from")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    val = fact(
        context,
        "multiple_forms_activity_net_income.form_or_schedule_3",
        type="money",
        label="Part IX - 1b Net income from form or schedule (Form or schedule 3)",
    )
    if val is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(val, evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_18",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_3_net_loss",
)
def multiple_forms_activity_3_net_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (b)."
    )
    sub_ev = embedded("c Subtract line 1b")
    zero_ev = embedded("from line 1a. If zero")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, sub_ev, zero_ev, inst_ev])
    f16 = field(context, "ca.source_documents.2025_3801.page_4.field_16", type="money")
    f17 = field(context, "ca.source_documents.2025_3801.page_4.field_17", type="money")
    if f16 is None and f17 is None:
        return no_value(evidence=[row_ev, sub_ev, zero_ev, inst_ev])
    val_1a = field(context, "ca.source_documents.2025_3801.page_4.field_16", type="money", blank="zero")
    val_1b = field(context, "ca.source_documents.2025_3801.page_4.field_17", type="money", blank="zero")
    return value(max(val_1a - val_1b, dollars(0)), evidence=[row_ev, sub_ev, zero_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_19",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_3_ratio",
)
def multiple_forms_activity_3_ratio(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (c). Ratio."
    )
    col_ev = embedded("Ratio")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_18", type="money")
    total_net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_22", type="money")
    if (
        net_loss is None
        or net_loss <= dollars(0)
        or total_net_loss is None
        or total_net_loss <= dollars(0)
    ):
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(net_loss / total_net_loss, evidence=[row_ev, col_ev, inst_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_20",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_3_unallowed_loss",
)
def multiple_forms_activity_3_unallowed_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (d). Unallowed loss."
    )
    col_ev = embedded("Unallowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    ratio = field(context, "ca.source_documents.2025_3801.page_4.field_19", type="rate")
    if ratio is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    part_vii_row = choice(
        context,
        "multiple_forms_activity_part_vii_row",
        label="Part IX — Part VII activity row",
        description="Select which Part VII row (1–6) holds the activity that is reported on more than one form or schedule.",
        options={
            "row_1": "Part VII, Row 1",
            "row_2": "Part VII, Row 2",
            "row_3": "Part VII, Row 3",
            "row_4": "Part VII, Row 4",
            "row_5": "Part VII, Row 5",
            "row_6": "Part VII, Row 6",
        },
    )
    if part_vii_row is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    if part_vii_row == "row_1":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_105", type="money", blank="zero"
        )
    elif part_vii_row == "row_2":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_110", type="money", blank="zero"
        )
    elif part_vii_row == "row_3":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_115", type="money", blank="zero"
        )
    elif part_vii_row == "row_4":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_120", type="money", blank="zero"
        )
    elif part_vii_row == "row_5":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_125", type="money", blank="zero"
        )
    elif part_vii_row == "row_6":
        activity_unallowed = field(
            context, "ca.source_documents.2025_3801.page_3.field_130", type="money", blank="zero"
        )
    else:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    return value(round_dollars(activity_unallowed * ratio), evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_21",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_3_allowed_loss",
)
def multiple_forms_activity_3_allowed_loss(context):
    row_ev = embedded(
        "Line 1 c. Subtract line 1 b from line 1 a. If zero or less, enter zero. Column (e). Allowed loss."
    )
    col_ev = embedded("Allowed loss")
    inst_ev = instruction(
        "ca.source_documents.2025_3801_instructions.section_0024",
        "Get federal Form 8582, follow the instructions and use Part VIII and Part IX to identify the amount of allowed losses\nfrom each activity.",
    )
    line_3 = field(context, "ca.source_documents.2025_3801.page_1.field_11", type="money")
    line_9 = field(context, "ca.source_documents.2025_3801.page_1.field_17", type="money", blank="zero")
    if line_3 is None or line_3 >= dollars(0) or abs(line_3) <= line_9:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    line_1a = field(context, "ca.source_documents.2025_3801.page_4.field_16", type="money")
    if line_1a is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    line_1c = field(context, "ca.source_documents.2025_3801.page_4.field_18", type="money")
    col_d = field(context, "ca.source_documents.2025_3801.page_4.field_20", type="money")
    if line_1c is not None and line_1c > dollars(0) and col_d is None:
        return no_value(evidence=[row_ev, col_ev, inst_ev])
    unallowed = col_d if col_d is not None else dollars(0)
    return value(max(line_1a - unallowed, dollars(0)), evidence=[row_ev, col_ev, inst_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_22",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_total_net_loss",
)
def multiple_forms_activity_total_net_loss(context):
    row_ev = embedded("Total. Column (b). Forms or schedules 1 through 3.")
    col_ev = embedded("(b)")
    f4 = field(context, "ca.source_documents.2025_3801.page_4.field_4", type="money")
    f11 = field(context, "ca.source_documents.2025_3801.page_4.field_11", type="money")
    f18 = field(context, "ca.source_documents.2025_3801.page_4.field_18", type="money")
    if f4 is None and f11 is None and f18 is None:
        return no_value(evidence=[row_ev, col_ev])
    v4 = field(context, "ca.source_documents.2025_3801.page_4.field_4", type="money", blank="zero")
    v11 = field(context, "ca.source_documents.2025_3801.page_4.field_11", type="money", blank="zero")
    v18 = field(context, "ca.source_documents.2025_3801.page_4.field_18", type="money", blank="zero")
    return value(v4 + v11 + v18, evidence=[row_ev, col_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_23",
    type="rate",
    mode="calculated",
    provides="multiple_forms_activity_total_ratio",
)
def multiple_forms_activity_total_ratio(context):
    row_ev = embedded("Total. Column (c). Ratio, forms or schedules 1 through 3. 1.00.")
    ratio_ev = embedded("1.00")
    total_net_loss = field(context, "ca.source_documents.2025_3801.page_4.field_22", type="money")
    if total_net_loss is None or total_net_loss <= dollars(0):
        return no_value(evidence=[row_ev, ratio_ev])
    return value(1.0, evidence=[row_ev, ratio_ev])


@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_24",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_total_unallowed_loss",
)
def multiple_forms_activity_total_unallowed_loss(context):
    row_ev = embedded("Total. Column (d). Unallowed loss. Forms or schedules 1 through 3.")
    col_ev = embedded("Unallowed loss")
    f6 = field(context, "ca.source_documents.2025_3801.page_4.field_6", type="money")
    f13 = field(context, "ca.source_documents.2025_3801.page_4.field_13", type="money")
    f20 = field(context, "ca.source_documents.2025_3801.page_4.field_20", type="money")
    if f6 is None and f13 is None and f20 is None:
        return no_value(evidence=[row_ev, col_ev])
    v6 = field(context, "ca.source_documents.2025_3801.page_4.field_6", type="money", blank="zero")
    v13 = field(context, "ca.source_documents.2025_3801.page_4.field_13", type="money", blank="zero")
    v20 = field(context, "ca.source_documents.2025_3801.page_4.field_20", type="money", blank="zero")
    return value(v6 + v13 + v20, evidence=[row_ev, col_ev])

@field_rule(
    target="ca.source_documents.2025_3801.page_4.field_25",
    type="money",
    mode="calculated",
    provides="multiple_forms_activity_total_allowed_loss",
)
def multiple_forms_activity_total_allowed_loss(context):
    f7 = field(context, "ca.source_documents.2025_3801.page_4.field_7", type="money")
    f14 = field(context, "ca.source_documents.2025_3801.page_4.field_14", type="money")
    f21 = field(context, "ca.source_documents.2025_3801.page_4.field_21", type="money")
    source = embedded("Total . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .\u25b6")
    allowed_text = embedded("Allowed loss")
    if f7 is None and f14 is None and f21 is None:
        return no_value(evidence=[source, allowed_text])
    v7 = field(context, "ca.source_documents.2025_3801.page_4.field_7", type="money", blank="zero")
    v14 = field(context, "ca.source_documents.2025_3801.page_4.field_14", type="money", blank="zero")
    v21 = field(context, "ca.source_documents.2025_3801.page_4.field_21", type="money", blank="zero")
    return value(v7 + v14 + v21, evidence=[source, allowed_text])
