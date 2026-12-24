@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_1",
    type="text",
    mode="copied",
)
def schedule2_name_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on Form 1040, 1040-SR, or 1040-NR",
    )
    if name is None:
        return no_value(
            evidence=[embedded("Name(s) shown on Form 1040, 1040-SR, or 1040-NR")]
        )
    return value(
        name, evidence=[embedded("Name(s) shown on Form 1040, 1040-SR, or 1040-NR")]
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_2",
    type="text",
    mode="copied",
)
def schedule2_taxpayer_ssn(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    if ssn is None:
        return no_value(evidence=[embedded("Your social security number")])
    return value(ssn, evidence=[embedded("Your social security number")])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_3', type='money', mode='copied')
def schedule2_line_1a_excess_advance_ptc_repayment(context):
    amount = semantic_value(context, 'excess_advance_ptc_repayment', type='money')
    source = instruction('federal.source_documents.i1040gi.section_0002', 'the amount you must repay will be shown\non Form 8962, line 29. Enter that\namount, if any, on line 1a.')
    if amount is None:
        return no_value(evidence=[embedded('Excess advance premium tax credit repayment. Attach Form 8962'), source])
    return value(amount, evidence=[embedded('Excess advance premium tax credit repayment. Attach Form 8962'), source])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_4', type='money', mode='user_entry')
def schedule2_line_1b_repayment_new_clean_vehicle_credit(context):
    amount = fact(context, 'repayment_new_clean_vehicle_credit', type='money', label='Repayment of new clean vehicle credit transferred to a dealer', description='Amount from Schedule A (Form 8936), Part I, line 4a, for Part II vehicles you must repay (total if more than one Schedule A).')
    ev = [embedded('Repayment of new clean vehicle credit(s) transferred to a registered dealer'), instruction('federal.source_documents.i1040gi.section_0002', 'enter the amount from Part I, line 4a, on\nSchedule 2, line 1b.')]
    if amount is None:
        return no_value(evidence=[embedded('Repayment of new clean vehicle credit(s) transferred to a registered dealer'), instruction('federal.source_documents.i1040gi.section_0002', 'enter the amount from Part I, line 4a, on\nSchedule 2, line 1b.')])
    return value(amount, evidence=[embedded('Repayment of new clean vehicle credit(s) transferred to a registered dealer'), instruction('federal.source_documents.i1040gi.section_0002', 'enter the amount from Part I, line 4a, on\nSchedule 2, line 1b.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_5', type='money', mode='user_entry')
def schedule2_line_1c_repayment_previously_owned_clean_vehicle_credit(context):
    amount = fact(context, 'repayment_previously_owned_clean_vehicle_credit', type='money', label='Repayment of previously owned clean vehicle credit transferred to a dealer', description='Amount from Schedule A (Form 8936), Part I, line 4a, for Part IV vehicles you must repay (total if more than one Schedule A).')
    ev = [embedded('Repayment of previously owned clean vehicle credit(s) transferred to a'), instruction('federal.source_documents.i1040gi.section_0002', 'enter the amount from Part I, line 4a, on\nSchedule 2, line 1c.')]
    if amount is None:
        return no_value(evidence=[embedded('Repayment of previously owned clean vehicle credit(s) transferred to a'), instruction('federal.source_documents.i1040gi.section_0002', 'enter the amount from Part I, line 4a, on\nSchedule 2, line 1c.')])
    return value(amount, evidence=[embedded('Repayment of previously owned clean vehicle credit(s) transferred to a'), instruction('federal.source_documents.i1040gi.section_0002', 'enter the amount from Part I, line 4a, on\nSchedule 2, line 1c.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_6', type='money', mode='user_entry')
def schedule2_line_1d_recapture_net_epe(context):
    amount = fact(context, 'recapture_net_epe', type='money', label='Recapture of net EPE (Form 4255, line 2a, column (l))', description='Net elective payment election recapture from Form 4255, line 2a, column (l).')
    ev = [embedded('Recapture of net EPE from Form 4255, line 2a, column (l)')]
    if amount is None:
        return no_value(evidence=[embedded('Recapture of net EPE from Form 4255, line 2a, column (l)')])
    return value(amount, evidence=[embedded('Recapture of net EPE from Form 4255, line 2a, column (l)')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_7', type='boolean', mode='user_entry')
def schedule2_line_1e_box_line_1a(context):
    checked = fact(context, 'excessive_payments_gross_epe_from_line_1a', type='boolean', label='Excessive payment on gross EPE reported on Form 4255, line 1a?', description='Did you report an amount on Form 4255, column (n)(1), line 1a?')
    ev = [embedded('Line 1a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 1a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])
    return value(checked, evidence=[embedded('Line 1a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_8', type='boolean', mode='user_entry')
def schedule2_line_1e_box_line_1c(context):
    checked = fact(context, 'excessive_payments_gross_epe_from_line_1c', type='boolean', label='Excessive payment on gross EPE reported on Form 4255, line 1c?', description='Did you report an amount on Form 4255, column (n)(1), line 1c?')
    ev = [embedded('Line 1c'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 1c'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])
    return value(checked, evidence=[embedded('Line 1c'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_9', type='boolean', mode='user_entry')
def schedule2_line_1e_box_line_1d(context):
    checked = fact(context, 'excessive_payments_gross_epe_from_line_1d', type='boolean', label='Excessive payment on gross EPE reported on Form 4255, line 1d?', description='Did you report an amount on Form 4255, column (n)(1), line 1d?')
    ev = [embedded('Line 1d'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 1d'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])
    return value(checked, evidence=[embedded('Line 1d'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_10', type='boolean', mode='user_entry')
def schedule2_line_1e_box_line_2a(context):
    checked = fact(context, 'excessive_payments_gross_epe_from_line_2a', type='boolean', label='Excessive payment on gross EPE reported on Form 4255, line 2a?', description='Did you report an amount on Form 4255, column (n)(1), line 2a?')
    ev = [embedded('Line 2a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 2a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])
    return value(checked, evidence=[embedded('Line 2a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1e.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_11', type='money', mode='user_entry')
def schedule2_line_1e_excessive_payments_amount(context):
    amount = fact(context, 'excessive_payments_gross_epe', type='money', label='Excessive payments on gross EPE (Form 4255, column (n)(1))', description='Total of amounts reported on Form 4255, column (n)(1), lines 1a, 1c, 1d, and 2a.')
    ev = [embedded('box and enter amount. See instructions.'), instruction('federal.source_documents.i1040gi.section_0002', 'If you checked more\nthan one box, enter the total amount on\nline 1e.')]
    if amount is None:
        return no_value(evidence=[embedded('box and enter amount. See instructions.'), instruction('federal.source_documents.i1040gi.section_0002', 'If you checked more\nthan one box, enter the total amount on\nline 1e.')])
    return value(amount, evidence=[embedded('box and enter amount. See instructions.'), instruction('federal.source_documents.i1040gi.section_0002', 'If you checked more\nthan one box, enter the total amount on\nline 1e.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_12', type='boolean', mode='user_entry')
def schedule2_line_1f_box_line_1a(context):
    checked = fact(context, 'excessive_payments_20_percent_from_line_1a', type='boolean', label='20% EP reported on Form 4255, line 1a?', description='Did you report an amount on Form 4255, column (n)(3), line 1a?')
    ev = [embedded('Line 1a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 1a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])
    return value(checked, evidence=[embedded('Line 1a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_13', type='boolean', mode='user_entry')
def schedule2_line_1f_box_line_1c(context):
    checked = fact(context, 'excessive_payments_20_percent_from_line_1c', type='boolean', label='20% EP reported on Form 4255, line 1c?', description='Did you report an amount on Form 4255, column (n)(3), line 1c?')
    ev = [embedded('Line 1c'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 1c'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])
    return value(checked, evidence=[embedded('Line 1c'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_14', type='boolean', mode='user_entry')
def schedule2_line_1f_box_line_1d(context):
    checked = fact(context, 'excessive_payments_20_percent_from_line_1d', type='boolean', label='20% EP reported on Form 4255, line 1d?', description='Did you report an amount on Form 4255, column (n)(3), line 1d?')
    ev = [embedded('Line 1d'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 1d'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])
    return value(checked, evidence=[embedded('Line 1d'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_15', type='boolean', mode='user_entry')
def schedule2_line_1f_box_line_2a(context):
    checked = fact(context, 'excessive_payments_20_percent_from_line_2a', type='boolean', label='20% EP reported on Form 4255, line 2a?', description='Did you report an amount on Form 4255, column (n)(3), line 2a?')
    ev = [embedded('Line 2a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')]
    if checked is None:
        return no_value(evidence=[embedded('Line 2a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])
    return value(checked, evidence=[embedded('Line 2a'), instruction('federal.source_documents.i1040gi.section_0002', 'check the applicable box and enter the\namount on line 1f.')])

@field_rule(target='federal.source_documents.f1040s2.page_1.field_16', type='money', mode='user_entry')
def schedule2_line_1f_twenty_percent_ep_amount(context):
    amount = fact(context, 'excessive_payments_20_percent_epe', type='money', label='20% excessive payment (Form 4255, column (n)(3))', description='Total of amounts reported on Form 4255, column (n)(3), lines 1a, 1c, 1d, and 2a.')
    ev = [embedded('20% EP from Form 4255. Check applicable box and enter amount. See'), instruction('federal.source_documents.i1040gi.section_0002', 'If you checked more\nthan one box, enter the total on line 1f.')]
    if amount is None:
        return no_value(evidence=[embedded('20% EP from Form 4255. Check applicable box and enter amount. See'), instruction('federal.source_documents.i1040gi.section_0002', 'If you checked more\nthan one box, enter the total on line 1f.')])
    return value(amount, evidence=[embedded('20% EP from Form 4255. Check applicable box and enter amount. See'), instruction('federal.source_documents.i1040gi.section_0002', 'If you checked more\nthan one box, enter the total on line 1f.')])

@field_rule(target="federal.source_documents.f1040s2.page_1.field_17", type="text", mode="user_entry")
def schedule2_line_1y_other_additions_description(context):
    desc = fact(context, "other_additions_to_tax_description", type="text", label="Other additions to tax: description", description="Identify each other addition to tax (for example ARPCR, EPE8933, NEPE8933, EPGEPE, 6418(g)(2)).")
    src = instruction("federal.source_documents.i1040gi.section_0002", "Line 1y. Other additions to tax. Enter\nthe following additions to tax.")
    if desc is None:
        return no_value(evidence=[embedded("Other additions to tax (see instructions):"), src])
    return value(desc, evidence=[embedded("Other additions to tax (see instructions):"), src])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_18", type="money", mode="user_entry")
def schedule2_line_1y_other_additions_amount(context):
    amount = fact(context, "other_additions_to_tax_amount", type="money", label="Other additions to tax: amount", description="Total amount of other additions to tax described on line 1y.")
    src = instruction("federal.source_documents.i1040gi.section_0002", "Line 1y. Other additions to tax. Enter\nthe following additions to tax.")
    if amount is None:
        return no_value(evidence=[embedded("Other additions to tax (see instructions):"), src])
    return value(amount, evidence=[embedded("Other additions to tax (see instructions):"), src])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_19", type="money", mode="calculated", provides="total_additions_to_tax")
def schedule2_line_1z_total_additions(context):
    l1a = field(context, "federal.source_documents.f1040s2.page_1.field_3", type="money", blank="zero")
    l1b = field(context, "federal.source_documents.f1040s2.page_1.field_4", type="money", blank="zero")
    l1c = field(context, "federal.source_documents.f1040s2.page_1.field_5", type="money", blank="zero")
    l1d = field(context, "federal.source_documents.f1040s2.page_1.field_6", type="money", blank="zero")
    l1e = field(context, "federal.source_documents.f1040s2.page_1.field_11", type="money", blank="zero")
    l1f = field(context, "federal.source_documents.f1040s2.page_1.field_16", type="money", blank="zero")
    l1y = field(context, "federal.source_documents.f1040s2.page_1.field_18", type="money", blank="zero")
    total = l1a + l1b + l1c + l1d + l1e + l1f + l1y
    return value(total, evidence=[embedded("Add lines 1a through 1y")])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_20", type="money", mode="copied")
def schedule2_line_2_alternative_minimum_tax(context):
    amt = semantic_value(context, "alternative_minimum_tax", type="money")
    src = instruction("federal.source_documents.i1040gi.section_0003", "Enter the amount\nfrom Form 6251, line 11, on line 2.")
    if amt is None or amt == dollars(0):
        return no_value(evidence=[embedded("Alternative minimum tax. Attach Form 6251"), src])
    return value(amt, evidence=[embedded("Alternative minimum tax. Attach Form 6251"), src])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_21", type="money", mode="calculated", provides="total_tax_part_1")
def schedule2_line_3_total_part_1(context):
    l1z = field(context, "federal.source_documents.f1040s2.page_1.field_19", type="money", blank="zero")
    l2 = field(context, "federal.source_documents.f1040s2.page_1.field_20", type="money", blank="zero")
    return value(l1z + l2, evidence=[embedded("Add lines 1z and 2. Enter here and on Form 1040, 1040-SR, or 1040-NR, line 17")])

@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def schedule2_self_employment_tax_exemption_form_4361(context):
    checked = fact(
        context,
        "self_employment_tax_exemption_form_4361",
        type="boolean",
        label="Self-employment tax exemption: 1 Form 4361",
    )
    if checked is None:
        return no_value(evidence=[embedded("4361")])
    return value(checked, evidence=[embedded("4361")])


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_23",
    type="boolean",
    mode="user_entry",
)
def schedule2_self_employment_tax_exemption_form_4029(context):
    checked = fact(
        context,
        "self_employment_tax_exemption_form_4029",
        type="boolean",
        label="Self-employment tax exemption: 2 Form 4029",
    )
    if checked is None:
        return no_value(evidence=[embedded("4029")])
    return value(checked, evidence=[embedded("4029")])


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def schedule2_self_employment_tax_other_exemption_claimed(context):
    checked = fact(
        context,
        "self_employment_tax_other_exemption_claimed",
        type="boolean",
        label="Self-employment tax exemption: 3 other exemption",
    )
    if checked is None:
        return no_value(evidence=[embedded("1 4361 2 4029 3 4")])
    return value(checked, evidence=[embedded("1 4361 2 4029 3 4")])


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_25",
    type="text",
    mode="user_entry",
)
def schedule2_self_employment_tax_other_exemption_description(context):
    description = fact(
        context,
        "self_employment_tax_other_exemption_description",
        type="text",
        label="Self-employment tax exemption: 3 other exemption description",
    )
    if description is None:
        return no_value(evidence=[embedded("1 4361 2 4029 3 4")])
    return value(description, evidence=[embedded("1 4361 2 4029 3 4")])


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_26",
    type="money",
    mode="copied",
)
def schedule2_self_employment_tax(context):
    tax = semantic_value(context, "self_employment_tax", type="money")
    if tax is None:
        return no_value(
            evidence=[
                embedded("Self-employment tax. Attach Schedule SE.")
            ]
        )
    return value(
        tax,
        evidence=[
            embedded("Self-employment tax. Attach Schedule SE.")
        ],
    )

@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_27",
    type="money",
    mode="user_entry",
)
def schedule2_social_security_medicare_tax_unreported_tips(context):
    amount = fact(
        context,
        "social_security_medicare_tax_unreported_tips",
        type="money",
        label="Social security and Medicare tax on unreported tip income. Attach Form 4137",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Social security and Medicare tax on unreported tip income. Attach Form 4137"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Social security and Medicare tax on unreported tip income. Attach Form 4137"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_28",
    type="money",
    mode="user_entry",
)
def schedule2_uncollected_social_security_medicare_tax_wages(context):
    amount = fact(
        context,
        "uncollected_social_security_medicare_tax_wages",
        type="money",
        label="Uncollected social security and Medicare tax on wages. Attach Form 8919",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Uncollected social security and Medicare tax on wages. Attach Form 8919 ."
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Uncollected social security and Medicare tax on wages. Attach Form 8919 ."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_29",
    type="money",
    mode="calculated",
    provides="total_additional_social_security_medicare_tax",
)
def schedule2_total_additional_social_security_medicare_tax(context):
    line_5 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_28",
        type="money",
        blank="zero",
    )
    total = line_5 + line_6
    return value(
        total,
        evidence=[
            embedded(
                "Total additional social security and Medicare tax. Add lines 5 and 6"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_30",
    type="boolean",
    mode="user_entry",
)
def schedule2_form_5329_not_required(context):
    checked = fact(
        context,
        "form_5329_not_required",
        type="boolean",
        label="Additional tax on IRAs or other tax-favored accounts: If not required, check here",
    )
    if checked is None:
        return no_value(
            evidence=[embedded("If not required, check here .")]
        )
    return value(
        checked,
        evidence=[embedded("If not required, check here .")],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_31",
    type="money",
    mode="user_entry",
)
def schedule2_additional_tax_iras_other_tax_favored_accounts(context):
    amount = fact(
        context,
        "additional_tax_iras_other_tax_favored_accounts",
        type="money",
        label="Additional tax on IRAs or other tax-favored accounts. Attach Form 5329 if required",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Additional tax on IRAs or other tax-favored accounts. Attach Form 5329 if required."
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Additional tax on IRAs or other tax-favored accounts. Attach Form 5329 if required."
            )
        ],
    )

@field_rule(target="federal.source_documents.f1040s2.page_1.field_32", type="money", mode="copied")
def schedule2_line_9_household_employment_taxes(context):
    amount = semantic_value(context, "total_household_employment_taxes", type="money")
    if amount is None:
        amount = semantic_value(
            context, "total_social_security_medicare_and_federal_income_taxes", type="money"
        )
    src = instruction("federal.source_documents.i1040gi.section_0008", "Enter the household employment taxes\nyou owe for having a household em-\nployee.")
    if amount is None or amount == dollars(0):
        return no_value(evidence=[embedded("Household employment taxes. Attach Schedule H"), src])
    return value(amount, evidence=[embedded("Household employment taxes. Attach Schedule H"), src])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_33", type="text", mode="informational")
def schedule2_line_10_reserved(context):
    return no_value(evidence=[embedded("Reserved for future use"), instruction("federal.source_documents.i1040gi.section_0009", "Line 10 has been reserved for future use.")])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_34", type="money", mode="copied")
def schedule2_line_11_additional_medicare_tax(context):
    amount = semantic_value(context, "total_additional_medicare_tax", type="money")
    src = instruction("federal.source_documents.i1040gi.section_0010", "See Form 8959 and its instructions if the\ntotal of your 2025 wages and any\nself-employment income was more than:")
    if amount is None or amount == dollars(0):
        return no_value(evidence=[embedded("Additional Medicare Tax. Attach Form 8959"), src])
    return value(amount, evidence=[embedded("Additional Medicare Tax. Attach Form 8959"), src])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_35", type="money", mode="copied")
def schedule2_line_12_net_investment_income_tax(context):
    amount = semantic_value(context, "net_investment_income_tax_individuals_amount", type="money")
    src = instruction("federal.source_documents.i1040gi.section_0011", "See Form 8960 and its instructions if the\namount on Form 1040, 1040-SR, or\n1040-NR, line 11b, is more than:")
    if amount is None or amount == dollars(0):
        return no_value(evidence=[embedded("Net investment income tax. Attach Form 8960"), src])
    return value(amount, evidence=[embedded("Net investment income tax. Attach Form 8960"), src])


@field_rule(target="federal.source_documents.f1040s2.page_1.field_36", type="money", mode="user_entry")
def schedule2_line_13_uncollected_tax_w2_box_12(context):
    amount = fact(context, "uncollected_social_security_medicare_rrta_tax_w2", type="money", label="Uncollected social security and Medicare or RRTA tax on tips or group-term life insurance", description="Total of Form W-2, box 12 amounts with codes A and B or M and N.")
    src = instruction("federal.source_documents.i1040gi.section_0012", "This tax\nshould be shown in box 12 of Form W-2\nwith codes A and B or M and N.")
    if amount is None:
        return no_value(evidence=[embedded("W-2, box 12"), src])
    return value(amount, evidence=[embedded("W-2, box 12"), src])

@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_37",
    type="money",
    mode="user_entry",
)
def schedule2_interest_installment_income_lots_timeshares(context):
    amount = fact(
        context,
        "interest_on_tax_due_installment_income_residential_lots_timeshares",
        type="money",
        label="Interest on tax due on installment income from the sale of certain residential lots and timeshares",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Interest on tax due on installment income from the sale of certain residential lots and timeshares"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Interest on tax due on installment income from the sale of certain residential lots and timeshares"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_38",
    type="money",
    mode="user_entry",
)
def schedule2_interest_deferred_tax_installment_sales_over_150000(context):
    amount = fact(
        context,
        "interest_on_deferred_tax_gain_installment_sales_over_150000",
        type="money",
        label="Interest on the deferred tax on gain from certain installment sales with a sales price over $150,000",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Interest on the deferred tax on gain from certain installment sales with a sales price over $150,000"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Interest on the deferred tax on gain from certain installment sales with a sales price over $150,000"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_1.field_39",
    type="money",
    mode="user_entry",
)
def schedule2_recapture_low_income_housing_credit(context):
    amount = fact(
        context,
        "recapture_low_income_housing_credit",
        type="money",
        label="Recapture of low-income housing credit. Attach Form 8611",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Recapture of low-income housing credit. Attach Form 8611"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Recapture of low-income housing credit. Attach Form 8611"
            )
        ],
    )

@field_rule(target='federal.source_documents.f1040s2.page_2.field_1', type='text', mode='user_entry')
def schedule2_line_17a_recapture_other_credits_description(context):
    desc = fact(context, 'recapture_other_credits_description', type='text', label='Recapture of other credits: type and form number', description='Identify each credit recapture, for example 3468, NEPE3468, NMCR, ECCFR, or 6418(g)(3).')
    ev = [embedded('Recapture of other credits. List type, form number, and amount:'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17a. Recapture of the following\ncredits.')]
    if desc is None:
        return no_value(evidence=[embedded('Recapture of other credits. List type, form number, and amount:'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17a. Recapture of the following\ncredits.')])
    return value(desc, evidence=[embedded('Recapture of other credits. List type, form number, and amount:'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17a. Recapture of the following\ncredits.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_2', type='money', mode='user_entry')
def schedule2_line_17a_recapture_other_credits_amount(context):
    amount = fact(context, 'recapture_other_credits_amount', type='money', label='Recapture of other credits: amount', description='Total amount of the credit recaptures listed on line 17a.')
    ev = [embedded('Recapture of other credits. List type, form number, and amount:'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17a. Recapture of the following\ncredits.')]
    if amount is None:
        return no_value(evidence=[embedded('Recapture of other credits. List type, form number, and amount:'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17a. Recapture of the following\ncredits.')])
    return value(amount, evidence=[embedded('Recapture of other credits. List type, form number, and amount:'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17a. Recapture of the following\ncredits.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_3', type='money', mode='user_entry')
def schedule2_line_17b_recapture_federal_mortgage_subsidy(context):
    amount = fact(context, 'recapture_federal_mortgage_subsidy', type='money', label='Recapture of federal mortgage subsidy (Form 8828)', description='Recapture tax from Form 8828 if you sold a home financed with a tax-exempt qualified mortgage bond or for which you claimed the mortgage interest credit.')
    ev = [embedded('Recapture of federal mortgage subsidy. If you sold your home, see instructions'), instruction('federal.source_documents.i1040gi.section_0016', 'may owe a recapture tax on the mort-\ngage subsidy. See Form 8828.')]
    if amount is None:
        return no_value(evidence=[embedded('Recapture of federal mortgage subsidy. If you sold your home, see instructions'), instruction('federal.source_documents.i1040gi.section_0016', 'may owe a recapture tax on the mort-\ngage subsidy. See Form 8828.')])
    return value(amount, evidence=[embedded('Recapture of federal mortgage subsidy. If you sold your home, see instructions'), instruction('federal.source_documents.i1040gi.section_0016', 'may owe a recapture tax on the mort-\ngage subsidy. See Form 8828.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_4', type='money', mode='calculated', provides='additional_tax_hsa_distributions')
def schedule2_line_17c_additional_tax_hsa_distributions(context):
    amount = semantic_value(context, 'hsa_distributions_additional_tax_amount', type='money')
    ev = [embedded('Additional tax on HSA distributions. Attach Form 8889 .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17c. Enter any additional tax on\nhealth savings account (HSA) distribu-\ntions you received from Form 8889,\nline 17b.')]
    if amount is None or amount == dollars(0):
        return no_value(evidence=[embedded('Additional tax on HSA distributions. Attach Form 8889 .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17c. Enter any additional tax on\nhealth savings account (HSA) distribu-\ntions you received from Form 8889,\nline 17b.')])
    return value(amount, evidence=[embedded('Additional tax on HSA distributions. Attach Form 8889 .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17c. Enter any additional tax on\nhealth savings account (HSA) distribu-\ntions you received from Form 8889,\nline 17b.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_5', type='money', mode='copied')
def schedule2_line_17d_additional_tax_hsa_failure_eligibility(context):
    amount = semantic_value(context, 'failure_to_maintain_hdhp_additional_tax_amount', type='money')
    ev = [embedded('d Additional tax on an HSA because you didn’t remain an eligible individual.'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17d. Enter any additional tax for\nfailure to remain an eligible individual\nduring the testing period from Form\n8889, line 21.')]
    if amount is None or amount == dollars(0):
        return no_value(evidence=[embedded('d Additional tax on an HSA because you didn’t remain an eligible individual.'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17d. Enter any additional tax for\nfailure to remain an eligible individual\nduring the testing period from Form\n8889, line 21.')])
    return value(amount, evidence=[embedded('d Additional tax on an HSA because you didn’t remain an eligible individual.'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17d. Enter any additional tax for\nfailure to remain an eligible individual\nduring the testing period from Form\n8889, line 21.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_6', type='money', mode='user_entry')
def schedule2_line_17e_additional_tax_archer_msa(context):
    amount = fact(context, 'additional_tax_archer_msa_distributions', type='money', label='Additional tax on Archer MSA distributions (Form 8853, line 9b)', description='Amount from Form 8853, line 9b.')
    ev = [embedded('Additional tax on Archer MSA distributions. Attach Form 8853'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17e. Enter any additional tax on\nArcher MSA distributions from Form\n8853, line 9b.')]
    if amount is None:
        return no_value(evidence=[embedded('Additional tax on Archer MSA distributions. Attach Form 8853'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17e. Enter any additional tax on\nArcher MSA distributions from Form\n8853, line 9b.')])
    return value(amount, evidence=[embedded('Additional tax on Archer MSA distributions. Attach Form 8853'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17e. Enter any additional tax on\nArcher MSA distributions from Form\n8853, line 9b.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_7', type='money', mode='user_entry')
def schedule2_line_17f_additional_tax_medicare_advantage_msa(context):
    amount = fact(context, 'additional_tax_medicare_advantage_msa_distributions', type='money', label='Additional tax on Medicare Advantage MSA distributions (Form 8853, line 13b)', description='Amount from Form 8853, line 13b.')
    ev = [embedded('Additional tax on Medicare Advantage MSA distributions. Attach Form 8853'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17f. Enter any additional tax on\nMedicare Advantage MSA distributions\nfrom Form 8853, line 13b.')]
    if amount is None:
        return no_value(evidence=[embedded('Additional tax on Medicare Advantage MSA distributions. Attach Form 8853'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17f. Enter any additional tax on\nMedicare Advantage MSA distributions\nfrom Form 8853, line 13b.')])
    return value(amount, evidence=[embedded('Additional tax on Medicare Advantage MSA distributions. Attach Form 8853'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17f. Enter any additional tax on\nMedicare Advantage MSA distributions\nfrom Form 8853, line 13b.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_8', type='money', mode='user_entry')
def schedule2_line_17g_recapture_charitable_fractional_interest(context):
    amount = fact(context, 'recapture_charitable_deduction_fractional_interest', type='money', label='Additional tax on recapture of a charitable deduction for a fractional interest in tangible personal property', description='See Pub. 526.')
    ev = [embedded('g Recapture of a charitable contribution deduction related to a fractional interest'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17g. Enter any additional tax on\nrecapture of a charitable contribution de-\nduction relating to a fractional interest in')]
    if amount is None:
        return no_value(evidence=[embedded('g Recapture of a charitable contribution deduction related to a fractional interest'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17g. Enter any additional tax on\nrecapture of a charitable contribution de-\nduction relating to a fractional interest in')])
    return value(amount, evidence=[embedded('g Recapture of a charitable contribution deduction related to a fractional interest'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17g. Enter any additional tax on\nrecapture of a charitable contribution de-\nduction relating to a fractional interest in')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_9', type='money', mode='user_entry')
def schedule2_line_17h_section_409a_additional_tax(context):
    amount = fact(context, 'tax_section_409a_nonqualified_deferred_compensation', type='money', label='Additional tax on income from a nonqualified deferred compensation plan that fails section 409A (20% of the amount included in income plus interest under section 409A(a)(1)(B)(ii))', description='Enter the additional tax, not the income amount. Do not enter the income shown in Form W-2 box 12 code Z or Form 1099-MISC box 15.')
    ev = [embedded('h Income you received from a nonqualified deferred compensation plan that fails'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17h. Enter any additional tax on\nincome you received from a nonquali-\nfied deferred compensation plan that\nfails to meet the requirements of section\n409A.')]
    if amount is None:
        return no_value(evidence=[embedded('h Income you received from a nonqualified deferred compensation plan that fails'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17h. Enter any additional tax on\nincome you received from a nonquali-\nfied deferred compensation plan that\nfails to meet the requirements of section\n409A.')])
    return value(amount, evidence=[embedded('h Income you received from a nonqualified deferred compensation plan that fails'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17h. Enter any additional tax on\nincome you received from a nonquali-\nfied deferred compensation plan that\nfails to meet the requirements of section\n409A.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_10', type='money', mode='user_entry')
def schedule2_line_17i_section_457a_additional_tax(context):
    amount = fact(context, 'tax_section_457a_nonqualified_deferred_compensation', type='money', label='Additional tax on compensation from a nonqualified deferred compensation plan described in section 457A (20% of the amount included in income plus interest under section 457A(c)(2))', description="Enter the additional tax, not the compensation amount itself. Applies only if the compensation would have been includible in an earlier year but wasn't determinable until 2025.")
    ev = [embedded('Compensation you received from a nonqualified deferred compensation plan'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17i. Enter any additional tax on\ncompensation you received from a non-\nqualified deferred compensation plan\ndescribed in section 457A')]
    if amount is None:
        return no_value(evidence=[embedded('Compensation you received from a nonqualified deferred compensation plan'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17i. Enter any additional tax on\ncompensation you received from a non-\nqualified deferred compensation plan\ndescribed in section 457A')])
    return value(amount, evidence=[embedded('Compensation you received from a nonqualified deferred compensation plan'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17i. Enter any additional tax on\ncompensation you received from a non-\nqualified deferred compensation plan\ndescribed in section 457A')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_11', type='money', mode='user_entry')
def schedule2_line_17j_section_72m5_excess_benefits_tax(context):
    amount = fact(context, 'section_72_m_5_excess_benefits_tax', type='money', label='Section 72(m)(5) excess benefits tax', description='See Pub. 560.')
    ev = [embedded('Section 72(m)(5) excess benefits tax'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17j. Enter any section 72(m)(5)\nexcess benefits tax.')]
    if amount is None:
        return no_value(evidence=[embedded('Section 72(m)(5) excess benefits tax'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17j. Enter any section 72(m)(5)\nexcess benefits tax.')])
    return value(amount, evidence=[embedded('Section 72(m)(5) excess benefits tax'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17j. Enter any section 72(m)(5)\nexcess benefits tax.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_12', type='money', mode='user_entry')
def schedule2_line_17k_golden_parachute_tax(context):
    amount = fact(context, 'golden_parachute_payments_tax', type='money', label='Tax on excess golden parachute payments', description='The 20% tax shown in Form W-2 box 12 code K, or 20% of the excess parachute payment in Form 1099-NEC box 3.')
    ev = [embedded('Golden parachute payments'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17k. If you received an excess\nparachute payment (EPP), you must pay\na 20% tax on it.')]
    if amount is None:
        return no_value(evidence=[embedded('Golden parachute payments'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17k. If you received an excess\nparachute payment (EPP), you must pay\na 20% tax on it.')])
    return value(amount, evidence=[embedded('Golden parachute payments'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17k. If you received an excess\nparachute payment (EPP), you must pay\na 20% tax on it.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_13', type='money', mode='user_entry')
def schedule2_line_17l_tax_accumulation_distribution_trusts(context):
    amount = fact(context, 'tax_accumulation_distribution_trusts', type='money', label='Tax on accumulation distribution of trusts (Form 4970)', description='See Form 4970.')
    ev = [embedded('Tax on accumulation distribution of trusts .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17l. Enter any tax on accumula-\ntion distribution of trusts.')]
    if amount is None:
        return no_value(evidence=[embedded('Tax on accumulation distribution of trusts .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17l. Enter any tax on accumula-\ntion distribution of trusts.')])
    return value(amount, evidence=[embedded('Tax on accumulation distribution of trusts .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17l. Enter any tax on accumula-\ntion distribution of trusts.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_14', type='money', mode='user_entry')
def schedule2_line_17m_excise_tax_insider_stock_compensation(context):
    amount = fact(context, 'excise_tax_insider_stock_compensation_expatriated_corporation', type='money', label='Excise tax on insider stock compensation from an expatriated corporation', description='See section 4985.')
    ev = [embedded('Excise tax on insider stock compensation from an expatriated corporation'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17m. Enter any excise tax on in-\nsider stock compensation from an expa-\ntriated corporation.')]
    if amount is None:
        return no_value(evidence=[embedded('Excise tax on insider stock compensation from an expatriated corporation'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17m. Enter any excise tax on in-\nsider stock compensation from an expa-\ntriated corporation.')])
    return value(amount, evidence=[embedded('Excise tax on insider stock compensation from an expatriated corporation'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17m. Enter any excise tax on in-\nsider stock compensation from an expa-\ntriated corporation.')])

@field_rule(target='federal.source_documents.f1040s2.page_2.field_15', type='money', mode='user_entry')
def schedule2_line_17n_look_back_interest(context):
    amount = fact(context, 'look_back_interest', type='money', label='Look-back interest under section 167(g) or 460(b) (Form 8697 or 8866)', description='Interest amount from Form 8697 or Form 8866.')
    ev = [embedded('Look-back interest under section 167(g) or 460(b) from Form 8697 or 8866 .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17n. Enter any look-back interest\nunder section 167(g) or 460(b).')]
    if amount is None:
        return no_value(evidence=[embedded('Look-back interest under section 167(g) or 460(b) from Form 8697 or 8866 .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17n. Enter any look-back interest\nunder section 167(g) or 460(b).')])
    return value(amount, evidence=[embedded('Look-back interest under section 167(g) or 460(b) from Form 8697 or 8866 .'), instruction('federal.source_documents.i1040gi.section_0016', 'Line 17n. Enter any look-back interest\nunder section 167(g) or 460(b).')])

@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_16",
    type="money",
    mode="user_entry",
)
def schedule2_tax_non_effectively_connected_income_nonresident_alien(context):
    amount = fact(
        context,
        "tax_non_effectively_connected_income_nonresident_alien",
        type="money",
        label="Tax on non-effectively connected income for any part of the year you were a nonresident alien from Form 1040-NR",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "Tax on non-effectively connected income for any part of the year you were a"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "Tax on non-effectively connected income for any part of the year you were a"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_17",
    type="money",
    mode="user_entry",
)
def schedule2_interest_section_1291_fund_line_16f(context):
    amount = fact(
        context,
        "interest_section_1291_fund_line_16f",
        type="money",
        label="Any interest from Form 8621, line 16f, relating to distributions from, and dispositions of, stock of a section 1291 fund",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded(
                    "p Any interest from Form 8621, line 16f, relating to distributions from, and"
                )
            ]
        )
    return value(
        amount,
        evidence=[
            embedded(
                "p Any interest from Form 8621, line 16f, relating to distributions from, and"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_18",
    type="money",
    mode="user_entry",
)
def schedule2_interest_section_1291_fund_line_24(context):
    amount = fact(
        context,
        "interest_section_1291_fund_line_24",
        type="money",
        label="Any interest from Form 8621, line 24",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Any interest from Form 8621, line 24 .")
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Any interest from Form 8621, line 24 .")
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_19",
    type="text",
    mode="calculated",
    provides="line_17z_other_additional_taxes_description",
)
def schedule2_other_additional_taxes_description(context):
    ev = [embedded("Any other taxes. List type and amount:")]
    description = fact(
        context,
        "other_additional_taxes_description",
        type="text",
        label="Any other taxes. List type and amount: description",
    )
    f8978 = fact(
        context,
        "form_8978_line_14_amount",
        type="money",
        label="Form 8978, line 14 (partner's additional reporting year tax adjustment; enter negative if negative)",
    )
    has_neg_8978_adj = False
    if f8978 is not None and f8978 < dollars(0):
        tax_18 = semantic_value(context, "tax_before_credits", type="money", blank="zero")
        ws_line_2 = max(dollars(0), abs(f8978) - tax_18)
        if ws_line_2 > dollars(0):
            l8_no_5329 = field(context, "federal.source_documents.f1040s2.page_1.field_30", type="boolean")
            l8_amt = field(context, "federal.source_documents.f1040s2.page_1.field_31", type="money", blank="zero")
            if l8_no_5329:
                l8_ch1 = l8_amt
            elif l8_amt > dollars(0):
                l8_ch1 = fact(
                    context,
                    "schedule2_line_8_chapter_1_portion",
                    type="money",
                    label="Chapter 1 tax portion of Schedule 2, line 8 (from Form 5329)",
                ) or dollars(0)
            else:
                l8_ch1 = dollars(0)
            other_amt = fact(
                context,
                "other_additional_taxes_amount",
                type="money",
                label="Any other taxes. List type and amount: amount",
            )
            other_ch1 = dollars(0)
            if other_amt is not None and other_amt > dollars(0):
                other_ch1 = fact(
                    context,
                    "schedule2_line_17z_other_chapter_1_portion",
                    type="money",
                    label="Chapter 1 tax portion of other taxes on Schedule 2, line 17z",
                ) or dollars(0)
            ws_line_1 = (
                l8_ch1
                + field(context, "federal.source_documents.f1040s2.page_1.field_37", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_1.field_38", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_1.field_39", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_2", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_3", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_4", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_5", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_6", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_7", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_8", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_9", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_10", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_11", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_15", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_16", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_17", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_18", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_22", type="money", blank="zero")
                + other_ch1
            )
            if ws_line_1 > dollars(0):
                has_neg_8978_adj = True
    if has_neg_8978_adj:
        if description is not None and description != "":
            return value(description + "; Form 8978 ADJ", evidence=ev)
        return value("Form 8978 ADJ", evidence=ev)
    if description is None:
        return no_value(evidence=ev)
    return value(description, evidence=ev)


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_20",
    type="money",
    mode="calculated",
    provides="line_17z_other_additional_taxes",
)
def schedule2_other_additional_taxes_amount(context):
    ev = [embedded("17z")]
    other_amt = fact(
        context,
        "other_additional_taxes_amount",
        type="money",
        label="Any other taxes. List type and amount: amount",
    )
    f8978 = fact(
        context,
        "form_8978_line_14_amount",
        type="money",
        label="Form 8978, line 14 (partner's additional reporting year tax adjustment; enter negative if negative)",
    )
    if f8978 is not None and f8978 < dollars(0):
        tax_18 = semantic_value(context, "tax_before_credits", type="money", blank="zero")
        ws_line_2 = max(dollars(0), abs(f8978) - tax_18)
        if ws_line_2 > dollars(0):
            l8_no_5329 = field(context, "federal.source_documents.f1040s2.page_1.field_30", type="boolean")
            l8_amt = field(context, "federal.source_documents.f1040s2.page_1.field_31", type="money", blank="zero")
            if l8_no_5329:
                l8_ch1 = l8_amt
            elif l8_amt > dollars(0):
                l8_ch1 = fact(
                    context,
                    "schedule2_line_8_chapter_1_portion",
                    type="money",
                    label="Chapter 1 tax portion of Schedule 2, line 8 (from Form 5329)",
                ) or dollars(0)
            else:
                l8_ch1 = dollars(0)
            other_ch1 = dollars(0)
            if other_amt is not None and other_amt > dollars(0):
                other_ch1 = fact(
                    context,
                    "schedule2_line_17z_other_chapter_1_portion",
                    type="money",
                    label="Chapter 1 tax portion of other taxes on Schedule 2, line 17z",
                ) or dollars(0)
            ws_line_1 = (
                l8_ch1
                + field(context, "federal.source_documents.f1040s2.page_1.field_37", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_1.field_38", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_1.field_39", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_2", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_3", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_4", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_5", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_6", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_7", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_8", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_9", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_10", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_11", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_15", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_16", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_17", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_18", type="money", blank="zero")
                + field(context, "federal.source_documents.f1040s2.page_2.field_22", type="money", blank="zero")
                + other_ch1
            )
            if ws_line_1 > dollars(0):
                neg_adj = min(ws_line_1, ws_line_2)
                base_other = other_amt if other_amt is not None else dollars(0)
                return value(base_other - neg_adj, evidence=ev)
    if other_amt is None:
        return no_value(evidence=ev)
    return value(other_amt, evidence=ev)

@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_21",
    type="money",
    mode="calculated",
    provides="total_additional_taxes",
)
def schedule2_total_additional_taxes(context):
    line_17a = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_17b = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_17c = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_4",
        type="money",
        blank="zero",
    )
    line_17d = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_5",
        type="money",
        blank="zero",
    )
    line_17e = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_6",
        type="money",
        blank="zero",
    )
    line_17f = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_17g = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_17h = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_17i = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_17j = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_17k = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_12",
        type="money",
        blank="zero",
    )
    line_17l = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_17m = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_17n = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_15",
        type="money",
        blank="zero",
    )
    line_17o = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_16",
        type="money",
        blank="zero",
    )
    line_17p = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_17",
        type="money",
        blank="zero",
    )
    line_17q = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_17z = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_20",
        type="money",
        blank="zero",
    )
    total = (
        line_17a
        + line_17b
        + line_17c
        + line_17d
        + line_17e
        + line_17f
        + line_17g
        + line_17h
        + line_17i
        + line_17j
        + line_17k
        + line_17l
        + line_17m
        + line_17n
        + line_17o
        + line_17p
        + line_17q
        + line_17z
    )
    return value(
        total,
        evidence=[embedded("Total additional taxes. Add lines 17a through 17z .")],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_22",
    type="money",
    mode="user_entry",
)
def schedule2_recapture_net_epe_line_1d(context):
    amount = fact(
        context,
        "recapture_net_epe_line_1d",
        type="money",
        label="Recapture of net EPE from Form 4255, line 1d, column (l)",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Recapture of net EPE from Form 4255, line 1d, column (l) .")
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Recapture of net EPE from Form 4255, line 1d, column (l) .")
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_23",
    type="money",
    mode="user_entry",
)
def schedule2_section_965_net_tax_liability_installment(context):
    amount = fact(
        context,
        "section_965_net_tax_liability_installment",
        type="money",
        label="Section 965 net tax liability installment from Form 965-A",
    )
    if amount is None:
        return no_value(
            evidence=[
                embedded("Section 965 net tax liability installment from Form 965-A")
            ]
        )
    return value(
        amount,
        evidence=[
            embedded("Section 965 net tax liability installment from Form 965-A")
        ],
    )


@field_rule(
    target="federal.source_documents.f1040s2.page_2.field_24",
    type="money",
    mode="calculated",
    provides="total_other_taxes",
)
def schedule2_total_other_taxes(context):
    line_4 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_11 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_34",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_36",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_37",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "federal.source_documents.f1040s2.page_1.field_39",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_19 = field(
        context,
        "federal.source_documents.f1040s2.page_2.field_22",
        type="money",
        blank="zero",
    )
    total = (
        line_4
        + line_7
        + line_8
        + line_9
        + line_11
        + line_12
        + line_13
        + line_14
        + line_15
        + line_16
        + line_18
        + line_19
    )
    return value(
        total,
        evidence=[
            embedded(
                "Add lines 4, 7 through 16, 18, and 19. These are your total other taxes. Enter here and on Form 1040"
            )
        ],
    )
