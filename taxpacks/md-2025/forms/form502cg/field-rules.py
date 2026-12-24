@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_1",
    type="text",
    mode="user_entry"
)
def taxpayer_first_name_502cg(context):
    val = fact(
        context,
        "taxpayer_first_name",
        type="text",
        label="First Name"
    )
    if val is None:
        return no_value(evidence=[embedded("First Name")])
    return value(val, evidence=[embedded("First Name")])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_2",
    type="text",
    mode="user_entry"
)
def taxpayer_middle_initial_502cg(context):
    val = fact(
        context,
        "taxpayer_middle_initial",
        type="text",
        label="MI"
    )
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_3",
    type="text",
    mode="user_entry"
)
def taxpayer_last_name_502cg(context):
    val = fact(
        context,
        "taxpayer_last_name",
        type="text",
        label="Last Name"
    )
    if val is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(val, evidence=[embedded("Last Name")])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_4",
    type="text",
    mode="user_entry"
)
def taxpayer_ssn_502cg(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security Number"
    )
    if val is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(val, evidence=[embedded("Social Security Number")])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_5",
    type="text",
    mode="user_entry"
)
def spouse_first_name_502cg(context):
    val = fact(
        context,
        "spouse_first_name",
        type="text",
        label="Spouse’s First Name"
    )
    if val is None:
        return no_value(evidence=[embedded("Spouse’s First Name")])
    return value(val, evidence=[embedded("Spouse’s First Name")])

@field_rule(target='md.source_documents.2025_form_502cg.page_1.field_6', type='text', mode='user_entry')
def spouse_middle_initial_502cg(context):
    ev = [embedded('MI'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')]
    val = fact(context, 'spouse_middle_initial', type='text', label="Spouse's MI")
    if val is None:
        return no_value(evidence=[embedded('MI'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')])
    return value(val, evidence=[embedded('MI'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')])

@field_rule(target='md.source_documents.2025_form_502cg.page_1.field_7', type='text', mode='user_entry')
def spouse_last_name_502cg(context):
    ev = [embedded('Last Name'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')]
    val = fact(context, 'spouse_last_name', type='text', label="Spouse's Last Name")
    if val is None:
        return no_value(evidence=[embedded('Last Name'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')])
    return value(val, evidence=[embedded('Last Name'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')])

@field_rule(target='md.source_documents.2025_form_502cg.page_1.field_8', type='text', mode='user_entry')
def spouse_ssn_502cg(context):
    ev = [embedded('Social Security Number'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')]
    val = fact(context, 'spouse_ssn', type='text', label="Spouse's Social Security Number")
    if val is None:
        return no_value(evidence=[embedded('Social Security Number'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')])
    return value(val, evidence=[embedded('Social Security Number'), instruction('md.source_documents.2025_form_502cg.section_0004', 'If you are filing a joint Maryland return, also\nenter the name and Social Security number of your spouse.')])

@field_rule(target='md.source_documents.2025_form_502cg.page_1.field_9', type='money', mode='calculated', provides='net_capital_gain_income_in_maryland_agi')
def net_capital_gain_income_in_maryland_agi_502cg(context):
    form_ev = embedded('Net capital gain income included in Maryland adjusted gross income (Line 1c of Form 502 or Line 7 Column 2')
    zero_ev = embedded('of Form 505. If less than or equal to 0 enter 0 and go to Line 9.).')
    inst_ev = instruction('md.source_documents.2025_form_502cg.section_0005', 'Line 1: Enter the amount of federal net capital gain income in-\ncluded in your Maryland adjusted gross income. Residents use\nLine 1c of Form 502. Nonresidents use Line 7 Column 2 of Form\n505.')
    nr_agi = semantic_value(context, 'adjusted_gross_income_maryland', type='money')
    if nr_agi is not None:
        cap_gain = fact(context, 'capital_gain_or_loss_maryland', type='money', label='Maryland capital gain or (loss) from Line 7, Column 2 of Form 505', description='Maryland net capital gain or (loss) reported on Line 7, Column 2 of Maryland Form 505.')
        if cap_gain is None:
            cap_gain = fact(context, 'net_capital_gain_income_in_maryland_agi', type='money', label='Net capital gain income included in Maryland adjusted gross income')
    else:
        cap_gain = fact(context, 'net_capital_gain_income_in_maryland_agi', type='money', label='Net capital gain income included in Maryland adjusted gross income')
        if cap_gain is None:
            cap_gain = fact(context, 'capital_gain_or_loss_federal', type='money', label='Capital gain or (loss) from Line 1c of Form 502', description='Net capital gain or (loss) reported on Line 1c of Maryland Form 502.')
        if cap_gain is None:
            cap_gain = fact(context, 'capital_gain_or_loss_federal', type='money', label='Capital gain or (loss)')
    if cap_gain is None:
        return no_value(evidence=[form_ev, zero_ev, inst_ev])
    result = max(cap_gain, dollars(0))
    return value(result, evidence=[form_ev, zero_ev, inst_ev])

@field_rule(target='md.source_documents.2025_form_502cg.page_1.field_10', type='money', mode='user_entry')
def net_capital_gain_income_maryland_schedule_k1_502cg(context):
    form_ev = embedded('Net capital gain income reported on Maryland Schedule(s) K-1.')
    inst_ev = instruction('md.source_documents.2025_form_502cg.section_0005', 'Line 1a. Total the net capital gain income amounts from all\nMaryland Schedules K-1 (510/511) and Maryland Schedules K-1\n(504) and enter on Line 1a.')
    line_1 = field(context, 'md.source_documents.2025_form_502cg.page_1.field_9', type='money')
    if line_1 is not None and line_1 <= dollars(0):
        skip_ev = embedded('of Form 505. If less than or equal to 0 enter 0 and go to Line 9.).')
        return no_value(evidence=[skip_ev, form_ev])
    val = fact(context, 'net_capital_gain_income_maryland_schedule_k1', type='money', label='Net capital gain income reported on Maryland Schedule(s) K-1', description='Total net capital gain income from all Maryland Schedules K-1 (510/511) and Maryland Schedules K-1 (504), Section H, Line 1 (Column 1 for residents; Column 2 for nonresidents).')
    if val is None:
        return no_value(evidence=[form_ev, inst_ev])
    return value(val, evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_11",
    type="money",
    mode="calculated",
    provides="net_capital_gain_income_primary_residence",
)
def net_capital_gain_income_primary_residence_502cg(context):
    skip_ev = embedded(
        "of Form 505. If less than or equal to 0 enter 0 and go to Line 9.)."
    )
    form_ev_1 = embedded(
        "Net capital gain income from the sale or exchange of your primary residence reported on federal Form 8949"
    )
    form_ev_2 = embedded("or 6252 (see instructions).")
    inst_ev = instruction(
        "md.source_documents.2025_form_502cg.section_0005",
        "Line 2: The sale or exchange of your primary residence on fed-\n\neral Form 8949 or 6252. Do not include net capital gain income\nattributable to a sale totaling $1,500,000 or more.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cg.page_1.field_9",
        type="money",
    )
    if line_1 is not None and line_1 <= dollars(0):
        return no_value(evidence=[skip_ev])
    gain = fact(
        context,
        "primary_residence_net_capital_gain_form_8949_or_6252",
        type="money",
        label="Net capital gain from primary residence sale (federal Form 8949 or 6252)",
        description="Net capital gain income from the sale or exchange of your primary residence reported on federal Form 8949 or federal Form 6252 (including qualifying trust distributions under IRC §§ 671-679, excluding trust-reinvested proceeds reported on Form 504CG), to the extent included in Line 1",
    )
    if gain is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    if gain <= dollars(0):
        return value(dollars(0), evidence=[form_ev_1, form_ev_2, inst_ev])
    sale_total = fact(
        context,
        "primary_residence_sale_total",
        type="money",
        label="Total sale amount of primary residence (federal Form 8949 or 6252)",
        description="Total sale price or proceeds for the sale or exchange of your primary residence reported on federal Form 8949 or federal Form 6252",
    )
    if sale_total is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    if sale_total >= dollars(1500000):
        return value(dollars(0), evidence=[form_ev_1, form_ev_2, inst_ev])
    return value(max(dollars(0), gain), evidence=[form_ev_1, form_ev_2, inst_ev])


@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_12",
    type="money",
    mode="user_entry",
)
def net_capital_gain_income_retirement_savings_plan_502cg(context):
    skip_ev = embedded(
        "of Form 505. If less than or equal to 0 enter 0 and go to Line 9.)."
    )
    form_ev_1 = embedded(
        "Net capital gain income from the sale or exchange of assets held in a tax-advantaged retirement savings plan"
    )
    form_ev_2 = embedded("reported on federal Form 1040 Line 7.")
    inst_ev = instruction(
        "md.source_documents.2025_form_502cg.section_0005",
        "Line 3: The sale or exchange of assets held in a cash or de-\nferred arrangement plan under Internal Revenue Code (IRC) §\n401(k), a tax-sheltered annuity or custodial account under IRC\n§ 403(b), a deferred compensation plan under IRC § 457(b), an\nindividual retirement account or individual retirement annuity\nunder IRC § 458, a Roth individual retirement account under\nIRC § 458A, a defined contribution plan, a defined benefit plan,\nor a similar retirement savings plan.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cg.page_1.field_9",
        type="money",
    )
    if line_1 is not None and line_1 <= dollars(0):
        return no_value(evidence=[skip_ev])
    val = fact(
        context,
        "net_capital_gain_income_retirement_savings_plan",
        type="money",
        label="Net capital gain from tax-advantaged retirement savings plan assets",
        description="Net capital gain income from the sale or exchange of assets held in a tax-advantaged retirement savings plan reported on federal Form 1040 Line 7, to the extent included in Line 1",
    )
    if val is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    return value(val, evidence=[form_ev_1, form_ev_2, inst_ev])


@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_13",
    type="money",
    mode="calculated",
    provides="net_capital_gain_income_breeding_livestock",
)
def net_capital_gain_income_breeding_livestock_502cg(context):
    skip_ev = embedded(
        "of Form 505. If less than or equal to 0 enter 0 and go to Line 9.)."
    )
    form_ev_1 = embedded(
        "Net capital gain income from the sale or exchange of cattle, horses, or breeding livestock reported on"
    )
    form_ev_2 = embedded("federal Form 4797 (see instructions).")
    inst_ev = instruction(
        "md.source_documents.2025_form_502cg.section_0005",
        "Line 4: The sale or exchange of cattle, horses, or breeding live-\nstock reportable on federal Form 4797. If less than 50% of your\ngross income for the taxable year is from farming or ranching,\nleave blank.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cg.page_1.field_9",
        type="money",
    )
    if line_1 is not None and line_1 <= dollars(0):
        return no_value(evidence=[skip_ev])
    gain = fact(
        context,
        "breeding_livestock_net_capital_gain_form_4797",
        type="money",
        label="Net capital gain from cattle, horses, or breeding livestock (federal Form 4797)",
        description="Net capital gain income from the sale or exchange of cattle, horses, or breeding livestock reportable on federal Form 4797, to the extent included in Line 1",
    )
    if gain is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    gross_income = fact(
        context,
        "taxable_year_total_gross_income",
        type="money",
        label="Total gross income for the taxable year",
        description="Your total gross income for the taxable year from all sources",
    )
    farming_gross_income = fact(
        context,
        "farming_or_ranching_gross_income",
        type="money",
        label="Gross income from farming or ranching",
        description="Your gross income for the taxable year from farming or ranching",
    )
    if gross_income is None or farming_gross_income is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    if gross_income <= dollars(0) or farming_gross_income < round_cents(gross_income * 0.5):
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    return value(max(dollars(0), gain), evidence=[form_ev_1, form_ev_2, inst_ev])


@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_14",
    type="money",
    mode="user_entry",
)
def net_capital_gain_income_preservation_easement_502cg(context):
    skip_ev = embedded(
        "of Form 505. If less than or equal to 0 enter 0 and go to Line 9.)."
    )
    form_ev_1 = embedded(
        "Net capital gain income from the sale or exchange of land subject to a conservation, agricultural, or forest preservation"
    )
    form_ev_2 = embedded("easement reported on federal Form 8949 (see instructions)")
    inst_ev = instruction(
        "md.source_documents.2025_form_502cg.section_0005",
        "Line 5: The sale or exchange of land subject to a conservation,\nagricultural, or forest preservation easement reportable on\nfederal Form 8949. Do not include any net capital gain income\nalready reported on Line 2.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cg.page_1.field_9",
        type="money",
    )
    if line_1 is not None and line_1 <= dollars(0):
        return no_value(evidence=[skip_ev])
    val = fact(
        context,
        "net_capital_gain_income_preservation_easement",
        type="money",
        label="Net capital gain from land subject to a preservation easement",
        description="Net capital gain income from the sale or exchange of land subject to a conservation, agricultural, or forest preservation easement reported on federal Form 8949 (excluding any amount already reported on Line 2), to the extent included in Line 1",
    )
    if val is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    return value(val, evidence=[form_ev_1, form_ev_2, inst_ev])


@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_15",
    type="money",
    mode="user_entry",
)
def net_capital_gain_income_trade_or_business_property_502cg(context):
    skip_ev = embedded(
        "of Form 505. If less than or equal to 0 enter 0 and go to Line 9.)."
    )
    form_ev_1 = embedded(
        "Net capital gain income from the sale or exchange of property used in a trade or business reported on"
    )
    form_ev_2 = embedded("federal Form(s) 4797, 8824, or 6252 (see instructions).")
    inst_ev = instruction(
        "md.source_documents.2025_form_502cg.section_0005",
        "Line 6: The sale or exchange of property used in a trade or\nbusiness, the cost of which is deductible under IRC § 179, re-\nportable on federal Form(s) 4797, 8824, or 6252. Do not include\nany amounts classified as ordinary gain or the amount of any\nrecaptured deductions claimable in Parts 2 and 4 of Form 4797.",
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_502cg.page_1.field_9",
        type="money",
    )
    if line_1 is not None and line_1 <= dollars(0):
        return no_value(evidence=[skip_ev])
    val = fact(
        context,
        "net_capital_gain_income_trade_or_business_property",
        type="money",
        label="Net capital gain from trade or business property (IRC § 179)",
        description="Net capital gain income from the sale or exchange of property used in a trade or business deductible under IRC § 179 reported on federal Form(s) 4797, 8824, or 6252 (excluding ordinary gain or recaptured deductions claimable in Parts 2 and 4 of Form 4797), to the extent included in Line 1",
    )
    if val is None:
        return no_value(evidence=[form_ev_1, form_ev_2, inst_ev])
    return value(val, evidence=[form_ev_1, form_ev_2, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_16",
    type="money",
    mode="user_entry"
)
def net_capital_gain_income_affordable_housing_nonprofit_502cg(context):
    val = fact(
        context,
        "net_capital_gain_income_affordable_housing_nonprofit",
        type="money",
        label="Net capital gain income from the sale or exchange of affordable housing owned by a nonprofit organization reported on federal Form 1040 Line 7."
    )
    if val is None:
        return no_value(evidence=[embedded("Net capital gain income from the sale or exchange of affordable housing owned by a nonprofit organization reported")])
    return value(val, evidence=[embedded("Net capital gain income from the sale or exchange of affordable housing owned by a nonprofit organization reported")])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_17",
    type="money",
    mode="calculated",
    provides="net_capital_gain_income_not_subject_to_additional_tax"
)
def net_capital_gain_income_not_subject_to_additional_tax_502cg(context):
    line_1 = field(context, "md.source_documents.2025_form_502cg.page_1.field_9", type="money")
    ev_line_8 = embedded("Net capital gain income not subject to additional tax (enter the sum of Lines 2 through 7).")
    if line_1 is None:
        return no_value(evidence=[ev_line_8])
    ev_line_1 = embedded("If less than or equal to 0 enter 0 and go to Line 9.")
    if line_1 <= dollars(0):
        return no_value(evidence=[ev_line_1])
    line_2 = field(context, "md.source_documents.2025_form_502cg.page_1.field_11", type="money", blank="zero")
    line_3 = field(context, "md.source_documents.2025_form_502cg.page_1.field_12", type="money", blank="zero")
    line_4 = field(context, "md.source_documents.2025_form_502cg.page_1.field_13", type="money", blank="zero")
    line_5 = field(context, "md.source_documents.2025_form_502cg.page_1.field_14", type="money", blank="zero")
    line_6 = field(context, "md.source_documents.2025_form_502cg.page_1.field_15", type="money", blank="zero")
    line_7 = field(context, "md.source_documents.2025_form_502cg.page_1.field_16", type="money", blank="zero")
    tot = line_2 + line_3 + line_4 + line_5 + line_6 + line_7
    return value(tot, evidence=[ev_line_8])

@field_rule(
    target="md.source_documents.2025_form_502cg.page_1.field_18",
    type="money",
    mode="calculated",
    provides="net_capital_gain_income_subject_to_additional_tax"
)
def net_capital_gain_income_subject_to_additional_tax_502cg(context):
    line_1 = field(context, "md.source_documents.2025_form_502cg.page_1.field_9", type="money")
    ev = embedded("here and on Line 20a of Form 502 or Line 31a of Form 505. If less than 0 enter 0.).")
    if line_1 is None:
        return no_value(evidence=[ev])
    fagi = fact(context, "federal_adjusted_gross_income", type="money", label="Adjusted gross income from your federal return.")
    if fagi is not None and fagi <= dollars(350000):
        return value(dollars(0), evidence=[ev])
    line_8 = field(context, "md.source_documents.2025_form_502cg.page_1.field_17", type="money", blank="zero")
    res = line_1 - line_8
    zero = dollars(0)
    if res < zero:
        return value(zero, evidence=[ev])
    return value(res, evidence=[ev])
