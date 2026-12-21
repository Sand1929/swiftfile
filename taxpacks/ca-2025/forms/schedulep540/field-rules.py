@field_rule(target="ca.source_documents.2025_540_p.page_1.field_1", type="text", mode="copied")
def name_as_shown_on_form_540(context):
    source = embedded("Name(s) as shown on Form 540")
    taxpayer_name = semantic_value(context, "taxpayer.name", type="text")
    if taxpayer_name is None:
        return no_value(evidence=[source])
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
        spouse_first = fact(context, "spouse_first_name", type="text", label="Spouse's/RDP's first name")
        spouse_initial = fact(context, "spouse.middle_initial", type="text", label="Spouse's/RDP's middle initial")
        spouse_last = fact(context, "spouse_last_name", type="text", label="Spouse's/RDP's last name")
        spouse_suffix = fact(context, "spouse.suffix", type="text", label="Spouse's/RDP's suffix")
        spouse_name = ""
        for part in (spouse_first, spouse_initial, spouse_last, spouse_suffix):
            if part is not None and part != "":
                if spouse_name == "":
                    spouse_name = part
                else:
                    spouse_name = spouse_name + " " + part
        if spouse_name != "":
            return value(taxpayer_name + " and " + spouse_name, evidence=[source])
    return value(taxpayer_name, evidence=[source])


@field_rule(target="ca.source_documents.2025_540_p.page_1.field_2", type="text", mode="user_entry")
def taxpayer_ssn_or_itin(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    source = embedded("Your SSN or I T I N")
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(target="ca.source_documents.2025_540_p.page_1.field_3", type="money", mode="copied")
def standard_deduction_adjustment(context):
    source = embedded(
        "1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard"
    )
    source_cont = embedded("deduction from Form 540, line 18, and go to line 6")
    deductions = semantic_value(context, "deductions", type="money")
    if deductions is None:
        return no_value(evidence=[source, source_cont])
    itemized = semantic_value(context, "itemized_deductions_after_agi_limitation", type="money")
    if itemized is not None and itemized == deductions:
        return no_value(evidence=[source, source_cont])
    return value(deductions, evidence=[source, source_cont])


@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_4",
    type="money",
    mode="calculated",
    provides="medical_and_dental_expenses_adjustment",
)
def medical_and_dental_expenses_adjustment(context):
    line_1_skip = embedded(
        "1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard"
    )
    line_1_skip_cont = embedded("deduction from Form 540, line 18, and go to line 6")
    line_2 = embedded(
        "2 Medical and dental expenses. Enter the smaller of federal Schedule A (Form 1040), line 4, or 2½% (.025)"
    )
    line_2_cont = embedded("of federal Form 1040 or 1040-SR, line 11b. See instructions")
    line_2_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Do not include any adjustment for diﬀerences between federal and California laws.",
    )
    line_1 = field(context, "ca.source_documents.2025_540_p.page_1.field_3", type="money")
    if line_1 is not None:
        return no_value(evidence=[line_1_skip, line_1_skip_cont])
    medical = semantic_value(context, "medical_and_dental_expenses_federal", type="money")
    if medical is None:
        return no_value(evidence=[line_2, line_2_cont, line_2_instr])
    agi = semantic_value(context, "federal_agi_for_medical_expenses", type="money")
    if agi is None:
        agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from federal Form 1040 or 1040-SR, line 11b (Form 540, line 13).",
        )
    if agi is None:
        return no_value(evidence=[line_2, line_2_cont, line_2_instr])
    result = max(min(medical, round_dollars(agi * 0.025)), dollars(0))
    return value(result, evidence=[line_2, line_2_cont, line_2_instr])


@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_5",
    type="money",
    mode="calculated",
    provides="personal_property_and_real_property_taxes",
)
def personal_property_and_real_property_taxes(context):
    line_1_skip = embedded(
        "1 If you itemized deductions, go to line 2. If you did not itemize deductions, enter your standard"
    )
    line_1_skip_cont = embedded("deduction from Form 540, line 18, and go to line 6")
    line_3 = embedded("3 Personal property taxes and real property taxes. See instructions")
    line_3_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Enter on this line any of the following from Schedule CA (540), Part II, lines 5b and 5c, column A and line 6 (column A\nminus column B).\n\n• State and local personal property taxes\n• State, local, or foreign real property taxes",
    )
    line_1 = field(context, "ca.source_documents.2025_540_p.page_1.field_3", type="money")
    if line_1 is not None:
        return no_value(evidence=[line_1_skip, line_1_skip_cont])
    real_estate = fact(
        context,
        "state_and_local_real_estate_taxes_federal",
        type="money",
        label="State and local real estate taxes (Schedule CA (540), Part II, line 5b, col. A)",
    )
    personal_property = fact(
        context,
        "state_and_local_personal_property_taxes_federal",
        type="money",
        label="State and local personal property taxes (Schedule CA (540), Part II, line 5c, col. A)",
    )
    other_taxes_fed = fact(
        context,
        "other_taxes_federal",
        type="money",
        label="Other taxes - federal amount (Schedule CA (540), Part II, line 6, col. A)",
    )
    other_taxes_sub = fact(
        context,
        "other_taxes_subtractions",
        type="money",
        label="Other taxes - subtractions (Schedule CA (540), Part II, line 6, col. B)",
    )
    other_taxes_add = fact(
        context,
        "other_taxes_additions",
        type="money",
        label="Other taxes - additions (Schedule CA (540), Part II, line 6, col. C)",
    )
    if (
        real_estate is None
        and personal_property is None
        and other_taxes_fed is None
        and other_taxes_sub is None
        and other_taxes_add is None
    ):
        return no_value(evidence=[line_3, line_3_instr])
    other_fed_amt = other_taxes_fed if other_taxes_fed is not None else dollars(0)
    other_sub_amt = other_taxes_sub if other_taxes_sub is not None else dollars(0)
    other_add_amt = other_taxes_add if other_taxes_add is not None else dollars(0)
    net_other_taxes = max(dollars(0), other_fed_amt - other_sub_amt + other_add_amt)
    if net_other_taxes > dollars(0):
        line_6_prop = fact(
            context,
            "schedule_ca_line_6_property_taxes",
            type="money",
            label="Personal and real property taxes in Schedule CA (540), Part II, line 6",
            description="Portion of net Schedule CA (540), Part II, line 6 (column A minus column B plus column C) consisting of state and local personal property taxes or state, local, or foreign real property taxes.",
        )
        if line_6_prop is None:
            line_6_prop_amt = min(max(other_add_amt, dollars(0)), net_other_taxes)
        else:
            line_6_prop_amt = min(max(line_6_prop, dollars(0)), net_other_taxes)
    else:
        line_6_prop_amt = dollars(0)
    real_estate_amt = real_estate if real_estate is not None else dollars(0)
    personal_property_amt = personal_property if personal_property is not None else dollars(0)
    total = real_estate_amt + personal_property_amt + line_6_prop_amt
    return value(total, evidence=[line_3, line_3_instr])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_6", type="money", mode="user_entry")
def schedule_p_line_4_home_mortgage_interest(context):
    skip = embedded("deduction from Form 540, line 18, and go to line 6")
    label = embedded("4 Certain interest on a home mortgage not used to buy, build, or improve your home. See instructions")
    guide = instruction("ca.source_documents.2025_540_p_instructions.section_0020",
                        "Enter home mortgage interest in which the proceeds were used for purposes other than buying, building, or improving\nyour principal residence or a quali\ufb01ed dwelling that is your second home (see IRC Section 163(h)(3)).")
    line_1 = field(context, "ca.source_documents.2025_540_p.page_1.field_3", type="money")
    if line_1 is not None:
        return no_value(evidence=[skip])
    interest = fact(context, "home_mortgage_interest_not_used_for_home", type="money",
                    label="Home mortgage interest on loans not used to buy, build, or improve your home",
                    description="Home mortgage interest (from Schedule CA (540), Part II, line 8a, 8b, or 8c, column A plus column C) on loans whose proceeds were used for purposes other than buying, building, or improving your main home or qualified second home. Do not include interest on a mortgage taken out before July 1, 1982, secured by your main home or a qualified dwelling.")
    return value(interest, evidence=[label, guide])


@field_rule(target="ca.source_documents.2025_540_p.page_1.field_7", type="money", mode="copied")
def schedule_p_line_5_miscellaneous_itemized(context):
    skip = embedded("deduction from Form 540, line 18, and go to line 6")
    label = embedded("Miscellaneous itemized deductions. See instructions")
    guide = instruction("ca.source_documents.2025_540_p_instructions.section_0020",
                        "Enter on this line the amount from Schedule CA (540), Part II, line 25.")
    line_1 = field(context, "ca.source_documents.2025_540_p.page_1.field_3", type="money")
    if line_1 is not None:
        return no_value(evidence=[skip])
    misc = semantic_value(context, "allowable_miscellaneous_deductions", type="money")
    if misc is None:
        return no_value(evidence=[label, guide])
    return value(misc, evidence=[label, guide])


@field_rule(target="ca.source_documents.2025_540_p.page_1.field_8", type="money", mode="user_entry")
def schedule_p_line_6_property_tax_refund(context):
    label = embedded("6 Refund of personal property taxes and real property taxes. See instructions")
    note = embedded("Do not include your state income tax refund on this line.")
    guide = instruction("ca.source_documents.2025_540_p_instructions.section_0020",
                        "Enter on this line any refund of taxes you received if all of the following apply:")
    refund = fact(context, "refund_of_personal_and_real_property_taxes", type="money",
                  label="Refund of personal property and real property taxes",
                  description="Refunds received of state/local personal property taxes or state, local, or foreign real property taxes attributable to and deducted in a taxable year after 1986. Do not include your state income tax refund. Enter as a positive amount.")
    return value(refund, evidence=[label, note, guide])


@field_rule(target="ca.source_documents.2025_540_p.page_1.field_9", type="money", mode="user_entry")
def schedule_p_line_7_investment_interest_adjustment(context):
    label = embedded("7 Investment interest expense adjustment. See instructions")
    guide = instruction("ca.source_documents.2025_540_p_instructions.section_0020",
                        "Enter on this line any investment interest expense adjustment.")
    guide_2 = instruction("ca.source_documents.2025_540_p_instructions.section_0020",
                          "Your adjustment is the difference between your AMT form FTB 3526, line 8, and your regular tax form FTB 3526, line\n8. If the amount figured for AMT is more than the amount figured for regular tax, enter the adjustment as a negative\namount.")
    adjustment = fact(context, "investment_interest_expense_adjustment", type="money",
                      label="AMT investment interest expense adjustment",
                      description="Difference between your AMT form FTB 3526, line 8, and your regular tax form FTB 3526, line 8 (negative if the AMT amount is larger). Enter no adjustment if you did not itemize, unless you reported investment interest on federal Schedule E.")
    return value(adjustment, evidence=[label, guide, guide_2])

@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_10",
    type="money",
    mode="calculated",
    provides="post_1986_depreciation_adjustment",
)
def schedule_p_line_8_post_1986_depreciation(context):
    label = embedded("8 Post-1986 depreciation. See instructions")
    ads_intro = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "If you filed federal Schedules C, E, or F and have tangible property which you began depreciating after 1986, you\nmust use the Alternative Depreciation System (ADS) to calculate AMT depreciation as follows:",
    )
    pre_1999_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "For property placed in service before 1999, refigure the AMT depreciation using the ADS, with the same convention\nused for the regular tax. See the table within this line instruction for the method and recovery period to use.",
    )
    post_1998_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "For property placed in service after 1998, no adjustment is necessary if the property is IRC Section 1250(c) property\nor tangible property (other than IRC Section 1250(c) property) depreciated using the straight-line method or 150%\ndeclining balance method for regular tax. For any other tangible property, use the 150% declining balance method,\nswitching to the straight-line method the first tax year that it provides a larger deduction. Use the same convention and\nrecovery period used for regular tax.",
    )
    grapevine_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Grapevines replanted as a result of phylloxera infestation or Pierce's Disease that are depreciated over 5 years\nfor regular tax must be depreciated over 10 years for AMT.",
    )
    k1_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Partners, S corporation shareholders, and LLC members: Enter the amount shown on the Schedule K-1 (565,\n100S, or 568) issued by your partnership, S corporation, or LLC.",
    )
    diff_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Enter on line 8 the difference between depreciation for regular tax and depreciation for AMT.",
    )
    neg_instr = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "If the AMT depreciation is more than the regular tax depreciation, enter the diﬀerence on line 8 as a negative amount.",
    )

    has_pre_1999 = fact(
        context,
        "has_post_1986_pre_1999_tangible_property",
        type="boolean",
        label="Post-1986 tangible property placed in service before 1999?",
        description=(
            "Did you file federal Schedules C, E, or F and have tangible property placed in service "
            "after 1986 and before 1999 (excluding employee business expenses, passive activities, "
            "at-risk or basis-limited activities, tax shelter farm activities, and trade or business "
            "property excluded under the AMTI exclusion)?"
        ),
    )
    ads_method = None
    if has_pre_1999 is True:
        property_type = choice(
            context,
            "ca.schedulep540.depreciation_property_type",
            label="Pre-1999 tangible property category (ADS table)",
            description=(
                "Category of tangible property placed in service after 1986 and before 1999 to "
                "determine the Alternative Depreciation System (ADS) method and recovery period."
            ),
            options={
                "irc_1250c_property": "IRC Section 1250(c) property",
                "other_tangible_straight_line": "Tangible property (other than IRC Section 1250(c) property) depreciated using straight-line for regular tax",
                "any_other_tangible_property": "Any other tangible property",
            },
        )
        if property_type is not None:
            ads_method = lookup(
                context,
                "ca.schedulep540.depreciation_table",
                keys=[property_type],
                type="text",
                column="ads_method",
            )

    if ads_method is not None:
        has_property_adjustment = True
    else:
        has_post_1998_or_grapevines = fact(
            context,
            "has_post_1998_or_grapevine_amt_depreciation",
            type="boolean",
            label="Post-1998 non-exempt tangible property or replanted grapevines?",
            description=(
                "Did you file federal Schedules C, E, or F and have tangible property placed in service "
                "after 1998 requiring an AMT depreciation adjustment (other than IRC Section 1250(c) "
                "property or property depreciated using straight-line or 150% declining balance for "
                "regular tax) or grapevines replanted due to phylloxera infestation or Pierce's Disease?"
            ),
        )
        has_property_adjustment = has_post_1998_or_grapevines is True

    if has_property_adjustment:
        regular_dep = fact(
            context,
            "post_1986_regular_tax_depreciation",
            type="money",
            label="Post-1986 depreciation for regular tax (federal Schedules C, E, or F)",
            description=(
                "Total California regular-tax depreciation for eligible post-1986 tangible property "
                "reported on federal Schedules C, E, or F (including pre-1999 property, non-exempt "
                "post-1998 property, and replanted grapevines, from federal Form 4562 / form FTB 3885A). "
                "Exclude depreciation from employee expenses, passive activities, at-risk/basis-limited "
                "activities, tax shelter farm activities, and excluded AMTI trade or business property."
            ),
        )
        amt_dep = fact(
            context,
            "post_1986_amt_depreciation",
            type="money",
            label="Post-1986 depreciation refigured for AMT (federal Pub. 946 / IRC Section 168(g))",
            description=(
                "Total AMT depreciation for the same eligible post-1986 tangible property, refigured "
                "under the Alternative Depreciation System (ADS) per federal Pub. 946 and IRC Section "
                "168(g) (using the ADS table method for pre-1999 property, 150% declining balance "
                "switching to straight-line for non-exempt post-1998 property, and 10-year depreciation "
                "for replanted grapevines)."
            ),
        )
        regular_val = regular_dep if regular_dep is not None else dollars(0)
        amt_val = amt_dep if amt_dep is not None else dollars(0)
        property_diff = regular_val - amt_val
    else:
        regular_dep = None
        amt_dep = None
        property_diff = dollars(0)

    k1_adj = fact(
        context,
        "post_1986_depreciation_k1_adjustment",
        type="money",
        label="Post-1986 depreciation adjustment from Schedule K-1 (565, 100S, or 568)",
        description=(
            "Total post-1986 depreciation AMT adjustment shown on California Schedule K-1 (565), "
            "Schedule K-1 (100S), or Schedule K-1 (568) issued by your partnership, S corporation, "
            "or LLC (excluding amounts from passive activities, at-risk or basis-limited activities, "
            "tax shelter farm activities, or excluded AMTI trade or business activities)."
        ),
    )

    if regular_dep is None and amt_dep is None and k1_adj is None:
        return no_value(
            evidence=[
                label,
                ads_intro,
                pre_1999_instr,
                post_1998_instr,
                grapevine_instr,
                k1_instr,
                diff_instr,
                neg_instr,
            ]
        )

    k1_val = k1_adj if k1_adj is not None else dollars(0)
    total = property_diff + k1_val
    return value(
        total,
        evidence=[
            label,
            ads_intro,
            pre_1999_instr,
            post_1998_instr,
            grapevine_instr,
            k1_instr,
            diff_instr,
            neg_instr,
        ],
    )

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_11", type="money", mode="user_entry")
def adjusted_gain_or_loss_adjustment(context):
    adj = fact(context, "adjusted_gain_or_loss_adjustment", type="money", label="Adjusted gain or loss")
    if adj is None:
        return no_value(evidence=[embedded("9 Adjusted gain or loss. See instructions")])
    return value(adj, evidence=[embedded("9 Adjusted gain or loss. See instructions")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_12", type="money", mode="user_entry")
def incentive_stock_options_adjustment(context):
    adj = fact(context, "incentive_stock_options_adjustment", type="money", label="Incentive stock options (ISOs) and California qualified stock options (CQSOs)")
    if adj is None:
        return no_value(evidence=[embedded("10 Incentive stock options (ISOs) and California qualified stock options (CQSOs). See instructions")])
    return value(adj, evidence=[embedded("10 Incentive stock options (ISOs) and California qualified stock options (CQSOs). See instructions")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_13", type="money", mode="user_entry")
def passive_activities_adjustment(context):
    adj = fact(context, "passive_activities_adjustment", type="money", label="Passive activities adjustment")
    if adj is None:
        return no_value(evidence=[embedded("11 Passive activities adjustment. See instructions")])
    return value(adj, evidence=[embedded("11 Passive activities adjustment. See instructions")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_14", type="money", mode="user_entry")
def beneficiaries_of_estates_and_trusts_adjustment(context):
    adj = fact(context, "beneficiaries_of_estates_and_trusts_adjustment", type="money", label="Beneficiaries of estates and trusts")
    if adj is None:
        return no_value(evidence=[embedded("12 Beneficiaries of estates and trusts. Enter the amount from Schedule K-1 (541), line 12a")])
    return value(adj, evidence=[embedded("12 Beneficiaries of estates and trusts. Enter the amount from Schedule K-1 (541), line 12a")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_15", type="money", mode="user_entry")
def circulation_expenditures_adjustment(context):
    adj = fact(context, "circulation_expenditures_adjustment", type="money", label="Circulation expenditures")
    if adj is None:
        return no_value(evidence=[embedded("a Circulation expenditures")])
    return value(adj, evidence=[embedded("a Circulation expenditures")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_16", type="money", mode="user_entry")
def depletion_adjustment(context):
    adj = fact(context, "depletion_adjustment", type="money", label="Depletion")
    if adj is None:
        return no_value(evidence=[embedded("b Depletion")])
    return value(adj, evidence=[embedded("b Depletion")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_17", type="money", mode="user_entry")
def installment_sales_adjustment(context):
    adj = fact(context, "installment_sales_adjustment", type="money", label="Installment sales")
    if adj is None:
        return no_value(evidence=[embedded("c Installment sales")])
    return value(adj, evidence=[embedded("c Installment sales")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_18", type="money", mode="user_entry")
def intangible_drilling_costs_adjustment(context):
    adj = fact(context, "intangible_drilling_costs_adjustment", type="money", label="Intangible drilling costs")
    if adj is None:
        return no_value(evidence=[embedded("d Intangible drilling costs")])
    return value(adj, evidence=[embedded("d Intangible drilling costs")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_19", type="money", mode="user_entry")
def long_term_contracts_adjustment(context):
    adj = fact(context, "long_term_contracts_adjustment", type="money", label="Long-term contracts")
    if adj is None:
        return no_value(evidence=[embedded("e Long-term contracts")])
    return value(adj, evidence=[embedded("e Long-term contracts")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_20", type="money", mode="user_entry")
def loss_limitations_adjustment(context):
    adj = fact(context, "loss_limitations_adjustment", type="money", label="Loss limitations")
    if adj is None:
        return no_value(evidence=[embedded("f Loss limitations.")])
    return value(adj, evidence=[embedded("f Loss limitations.")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_21", type="money", mode="user_entry")
def mining_costs_adjustment(context):
    adj = fact(context, "mining_costs_adjustment", type="money", label="Mining costs")
    if adj is None:
        return no_value(evidence=[embedded("g Mining costs")])
    return value(adj, evidence=[embedded("g Mining costs")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_22", type="money", mode="user_entry")
def patrons_adjustment(context):
    adj = fact(context, "patrons_adjustment", type="money", label="Patron’s adjustment.")
    if adj is None:
        return no_value(evidence=[embedded("h Patron’s adjustment.")])
    return value(adj, evidence=[embedded("h Patron’s adjustment.")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_23", type="money", mode="user_entry")
def pollution_control_facilities_adjustment(context):
    adj = fact(context, "pollution_control_facilities_adjustment", type="money", label="Pollution control facilities")
    if adj is None:
        return no_value(evidence=[embedded("i Pollution control facilities")])
    return value(adj, evidence=[embedded("i Pollution control facilities")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_24", type="money", mode="user_entry")
def research_and_experimental_adjustment(context):
    adj = fact(context, "research_and_experimental_adjustment", type="money", label="Research and experimental")
    if adj is None:
        return no_value(evidence=[embedded("j Research and experimental")])
    return value(adj, evidence=[embedded("j Research and experimental")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_25", type="money", mode="user_entry")
def tax_shelter_farm_activities_adjustment(context):
    adj = fact(context, "tax_shelter_farm_activities_adjustment", type="money", label="Tax shelter farm activities")
    if adj is None:
        return no_value(evidence=[embedded("k Tax shelter farm activities")])
    return value(adj, evidence=[embedded("k Tax shelter farm activities")])

@field_rule(target="ca.source_documents.2025_540_p.page_1.field_26", type="money", mode="user_entry")
def related_adjustments_adjustment(context):
    adj = fact(context, "related_adjustments_adjustment", type="money", label="Related adjustments")
    if adj is None:
        return no_value(evidence=[embedded("l Related adjustments")])
    return value(adj, evidence=[embedded("l Related adjustments")])

@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_27",
    type="money",
    mode="calculated",
    provides="other_adjustments_and_preferences_total",
)
def other_adjustments_and_preferences_total(context):
    f_a = field(context, "ca.source_documents.2025_540_p.page_1.field_15", type="money")
    f_b = field(context, "ca.source_documents.2025_540_p.page_1.field_16", type="money")
    f_c = field(context, "ca.source_documents.2025_540_p.page_1.field_17", type="money")
    f_d = field(context, "ca.source_documents.2025_540_p.page_1.field_18", type="money")
    f_e = field(context, "ca.source_documents.2025_540_p.page_1.field_19", type="money")
    f_f = field(context, "ca.source_documents.2025_540_p.page_1.field_20", type="money")
    f_g = field(context, "ca.source_documents.2025_540_p.page_1.field_21", type="money")
    f_h = field(context, "ca.source_documents.2025_540_p.page_1.field_22", type="money")
    f_i = field(context, "ca.source_documents.2025_540_p.page_1.field_23", type="money")
    f_j = field(context, "ca.source_documents.2025_540_p.page_1.field_24", type="money")
    f_k = field(context, "ca.source_documents.2025_540_p.page_1.field_25", type="money")
    f_l = field(context, "ca.source_documents.2025_540_p.page_1.field_26", type="money")
    source = embedded("Add amounts on line a through line l, and enter total here")
    if (
        f_a is None
        and f_b is None
        and f_c is None
        and f_d is None
        and f_e is None
        and f_f is None
        and f_g is None
        and f_h is None
        and f_i is None
        and f_j is None
        and f_k is None
        and f_l is None
    ):
        return no_value(evidence=[source])
    total = (
        (dollars(0) if f_a is None else f_a)
        + (dollars(0) if f_b is None else f_b)
        + (dollars(0) if f_c is None else f_c)
        + (dollars(0) if f_d is None else f_d)
        + (dollars(0) if f_e is None else f_e)
        + (dollars(0) if f_f is None else f_f)
        + (dollars(0) if f_g is None else f_g)
        + (dollars(0) if f_h is None else f_h)
        + (dollars(0) if f_i is None else f_i)
        + (dollars(0) if f_j is None else f_j)
        + (dollars(0) if f_k is None else f_k)
        + (dollars(0) if f_l is None else f_l)
    )
    return value(total, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_adjustments_and_preferences",
)
def schedule_p_line_14_total_adjustments_and_preferences(context):
    source = embedded("14 Total Adjustments and Preferences. Combine line 1 through line 13")
    line_1 = field(context, "ca.source_documents.2025_540_p.page_1.field_3", type="money", blank="zero")
    line_2 = field(context, "ca.source_documents.2025_540_p.page_1.field_4", type="money", blank="zero")
    line_3 = field(context, "ca.source_documents.2025_540_p.page_1.field_5", type="money", blank="zero")
    line_4 = field(context, "ca.source_documents.2025_540_p.page_1.field_6", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_540_p.page_1.field_7", type="money", blank="zero")
    line_6 = field(context, "ca.source_documents.2025_540_p.page_1.field_8", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_540_p.page_1.field_9", type="money", blank="zero")
    line_8 = field(context, "ca.source_documents.2025_540_p.page_1.field_10", type="money", blank="zero")
    line_9 = field(context, "ca.source_documents.2025_540_p.page_1.field_11", type="money", blank="zero")
    line_10 = field(context, "ca.source_documents.2025_540_p.page_1.field_12", type="money", blank="zero")
    line_11 = field(context, "ca.source_documents.2025_540_p.page_1.field_13", type="money", blank="zero")
    line_12 = field(context, "ca.source_documents.2025_540_p.page_1.field_14", type="money", blank="zero")
    line_13 = field(context, "ca.source_documents.2025_540_p.page_1.field_27", type="money", blank="zero")
    total = (
        line_1
        + line_2
        + line_3
        + line_4
        + line_5
        - abs(line_6)
        + line_7
        + line_8
        + line_9
        + line_10
        + line_11
        + line_12
        + line_13
    )
    return value(total, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_29",
    type="money",
    mode="copied",
)
def schedule_p_line_15_taxable_income(context):
    label = embedded("15 Enter taxable income from Form 540, line 19. See instructions")
    guide = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Enter on this line the amount from Form 540, line 19. If Form 540, line 19 is zero, subtract Form 540, line 18 from\nForm 540, line 17 and enter the result as a negative amount.",
    )
    taxable_income = semantic_value(context, "ca_taxable_income", type="money")
    if taxable_income is None:
        return no_value(evidence=[label, guide])
    if taxable_income > dollars(0):
        return value(taxable_income, evidence=[label, guide])
    ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
    deductions = semantic_value(context, "deductions", type="money", blank="zero")
    if ca_agi is None:
        return value(taxable_income, evidence=[label, guide])
    return value(ca_agi - deductions, evidence=[label, guide])


@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_30",
    type="money",
    mode="calculated",
    provides="net_operating_loss_deduction",
)
def schedule_p_line_16_net_operating_loss_deduction(context):
    source_1 = embedded(
        "16 Net operating loss (NOL) deductions from Schedule CA (540), Part I, Section B, line 9b1, line 9b2,"
    )
    source_2 = embedded("and line 9b3, column B. Enter as a positive amount")
    line_9b1 = semantic_value(context, "disaster_loss_deduction_subtractions", type="money", blank="zero")
    line_9b2 = semantic_value(context, "nol_deduction_ftb_3805v_subtractions", type="money", blank="zero")
    line_9b3 = fact(
        context,
        "nol_deduction_ftb_3805z_3807_3809_subtractions",
        type="money",
        label="NOL deduction from form FTB 3805Z, FTB 3807, or FTB 3809",
        description="Subtraction amount from Schedule CA (540), Part I, Section B, line 9b3, column B",
    )
    if line_9b3 is None:
        line_9b3 = dollars(0)
    total = abs(line_9b1) + abs(line_9b2) + abs(line_9b3)
    return value(total, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_1.field_31",
    type="money",
    mode="user_entry",
)
def schedule_p_line_17_amti_exclusion(context):
    label = embedded("17 AMTI exclusion. See instructions")
    guide = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "If zero or less, enter -0-.",
    )
    guide_2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0018",
        "• In Part I, line 17, enter all taxable income attributable to any trade or business.",
    )
    amount = fact(
        context,
        "amti_exclusion",
        type="money",
        label="AMTI exclusion",
        description="If you are a qualified taxpayer (own or have an ownership interest in a trade or business with aggregate gross receipts less than $1,000,000), enter your taxable income attributable to any trade or business. Enter as a positive amount; if zero or less, enter 0.",
    )
    if amount is None:
        return no_value(evidence=[label, guide, guide_2])
    return value(max(dollars(0), amount), evidence=[label, guide, guide_2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_1",
    type="money",
    mode="calculated",
    provides="itemized_deductions_limitation",
)
def schedule_p_line_18_itemized_deductions_limitation(context):
    label = embedded("filing status, see instructions.")
    guide = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "If you itemized deductions for California purposes and your federal AGI is more than the amount shown on line 18,\nyour California itemized deductions were limited for regular tax. For AMT, this limitation does not apply. Enter the\namount from line 9 of the Itemized Deductions Worksheet in the instructions for Schedule CA (540), Part II, line 29.",
    )
    line_1 = field(context, "ca.source_documents.2025_540_p.page_1.field_3", type="money")
    if line_1 is not None:
        return no_value(evidence=[label, guide])
    combined = semantic_value(context, "itemized_deductions_combined", type="money")
    after_limitation = semantic_value(context, "itemized_deductions_after_agi_limitation", type="money")
    if combined is None or after_limitation is None:
        return no_value(evidence=[label, guide])
    limitation = combined - after_limitation
    if limitation <= dollars(0):
        return no_value(evidence=[label, guide])
    return value(limitation, evidence=[label, guide])

@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_2",
    type="money",
    mode="calculated",
    provides="adjustments_and_taxable_income_combined",
)
def schedule_p_line_19_combined_adjustments_and_taxable_income(context):
    source = embedded("19 Combine line 14 through line 18")
    exclusion_note = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Qualiﬁed taxpayers must exclude income from any trade or business when ﬁguring AMTI.",
    )
    limitation_note = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "If you itemized deductions for California purposes and your federal AGI is more than the amount shown on line 18,\nyour California itemized deductions were limited for regular tax. For AMT, this limitation does not apply.",
    )
    line_14 = field(context, "ca.source_documents.2025_540_p.page_1.field_28", type="money", blank="zero")
    line_15 = field(context, "ca.source_documents.2025_540_p.page_1.field_29", type="money", blank="zero")
    line_16 = field(context, "ca.source_documents.2025_540_p.page_1.field_30", type="money", blank="zero")
    line_17 = field(context, "ca.source_documents.2025_540_p.page_1.field_31", type="money", blank="zero")
    line_18 = field(context, "ca.source_documents.2025_540_p.page_2.field_1", type="money", blank="zero")
    total = line_14 + line_15 + line_16 - line_17 - line_18
    return value(total, evidence=[source, exclusion_note, limitation_note])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_3",
    type="money",
    mode="user_entry",
)
def schedule_p_line_20_alternative_minimum_tax_nol_deduction(context):
    label = embedded("20 Alternative minimum tax NOL deduction. See instructions")
    guide = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Enter on line 20 the lesser of the NOL carryover from Step 2 or 90% of the amount on line 19.",
    )
    nol_amount = fact(
        context,
        "alternative_minimum_tax_nol_deduction",
        type="money",
        label="Alternative minimum tax NOL deduction",
        description="Prior-year AMT net operating loss (NOL) carryover available for 2025 (from refigured form FTB 3805V, FTB 3805Z, FTB 3807, or FTB 3809 under AMT rules, if not subject to the 2024-2026 NOL suspension). Limited to 90% of Schedule P (540), Part I, line 19.",
    )
    if nol_amount is None:
        return no_value(evidence=[label, guide])
    # 2024-2026 NOL suspension (R&TC § 17276.24): AMT NOL is suspended when net business income >= $1M and MAGI >= $1M (unless disaster loss).
    # FTB 3805V suspension test: federal AGI before NOL and California-law
    # Section B lines 3, 4 and 6, plus Schedule E and section 1231 income.
    fed_agi = fact(context, "federal_adjusted_gross_income", type="money", label="Federal adjusted gross income")
    fed_nol = fact(context, "federal_net_operating_loss_federal", type="money", label="Federal net operating loss federal")
    ca_agi_20 = (fed_agi if fed_agi is not None else dollars(0)) + (abs(fed_nol) if fed_nol is not None else dollars(0))
    business_fed = fact(context, "business_income_or_loss_federal", type="money", label="Business income or loss federal")
    business_subtraction = semantic_value(context, "schedule_ca_540.business_income_subtractions", type="money")
    if business_subtraction is None:
        business_subtraction = fact(context, "business_income_or_loss_subtractions", type="money", label="Business income or loss subtractions")
    business_addition = semantic_value(context, "schedule_ca_540.business_income_additions", type="money")
    if business_addition is None:
        business_addition = fact(context, "business_income_or_loss_additions", type="money", label="Business income or loss additions")
    business = (
        (business_fed if business_fed is not None else dollars(0))
        - (business_subtraction if business_subtraction is not None else dollars(0))
        + (business_addition if business_addition is not None else dollars(0))
    )
    other_fed = fact(context, "other_gains_or_losses_federal", type="money", label="Other gains or losses federal")
    other_subtraction = semantic_value(context, "ordinary_gain_or_loss_adjustment_subtraction", type="money", blank="zero")
    other_addition = semantic_value(context, "ordinary_gain_or_loss_adjustment_addition", type="money", blank="zero")
    other = (
        (other_fed if other_fed is not None else dollars(0))
        - (other_subtraction if other_subtraction is not None else dollars(0))
        + (other_addition if other_addition is not None else dollars(0))
    )
    farm_fed = fact(context, "farm_income_or_loss_federal", type="money", label="Farm income or loss federal")
    farm_subtraction = fact(context, "farm_income_or_loss_subtractions", type="money", label="Farm income or loss subtractions")
    farm_addition = fact(context, "farm_income_or_loss_additions", type="money", label="Farm income or loss additions")
    farm = (
        (farm_fed if farm_fed is not None else dollars(0))
        - (farm_subtraction if farm_subtraction is not None else dollars(0))
        + (farm_addition if farm_addition is not None else dollars(0))
    )
    sched_e = fact(context, "federal_schedule_e_lines_26_32_40_ca_amounts", type="money", label="Federal schedule e lines 26 32 40 ca amounts")
    gain_4797 = semantic_value(context, "net_irc_section_1231_gain", type="money")
    if gain_4797 is None:
        gain_4797 = semantic_value(context, "section_1231_gain_or_loss", type="money")
    if gain_4797 is None:
        gain_4797 = fact(context, "federal_form_4797_line_9_ca_amount", type="money", label="Federal form 4797 line 9 ca amount")
    net_bus_20 = (
        business + other + farm
        + (sched_e if sched_e is not None else dollars(0))
        + (gain_4797 if gain_4797 is not None else dollars(0))
    )
    disaster_20 = fact(context, "declared_disaster_loss_included", type="money", label="2025 declared disaster loss included in line 3a")
    dis_types_20 = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    has_prior_dis_20 = (
        fact(context, "prior_year_nol_type_row_1", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 1)") in dis_types_20
        or fact(context, "prior_year_nol_type_row_2", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 2)") in dis_types_20
        or fact(context, "prior_year_nol_type_row_3", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 3)") in dis_types_20
        or fact(context, "prior_year_nol_type_row_4", type="text", label="Prior Year NOLs - (c) Type of NOL (Row 4)") in dis_types_20
    )
    if (
        ca_agi_20 is not None
        and ca_agi_20 >= dollars(1000000)
        and net_bus_20 >= dollars(1000000)
        and (disaster_20 is None or disaster_20 <= dollars(0))
        and not has_prior_dis_20
    ):
        return value(dollars(0), evidence=[label, guide])
    nonnegative_nol = max(dollars(0), nol_amount)
    line_19 = field(context, "ca.source_documents.2025_540_p.page_2.field_2", type="money")
    if line_19 is None:
        return value(nonnegative_nol, evidence=[label, guide])
    limit = round_dollars(max(dollars(0), line_19) * 0.90)
    return value(min(nonnegative_nol, limit), evidence=[label, guide])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_4",
    type="money",
    mode="calculated",
    provides="alternative_minimum_taxable_income",
)
def schedule_p_line_21_alternative_minimum_taxable_income(context):
    label = embedded(
        "21 Alternative Minimum Taxable Income. Subtract line 20 from line 19 (if married/RDP filing separately and\nline 21 is more than $479,188, see instructions)"
    )
    worksheet_guide = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0020",
        "Married/RDP taxpayers ﬁling separate returns complete the following worksheet if line 21 is more than $479,188.\n\n1. Enter the amount from Schedule P (540), Part I, line 21.\n2. Maximum exemption amount $479,188.\n3. Subtract line 2 from line 1.\n4. Multiply line 3 by 25% (.25).\n5. Enter the smaller of line 4 or $61,830.\n6. Add line 1 and line 5. Enter the result here and replace the amount on Schedule P (540), Part I, line 21, with this\namount.",
    )
    line_19 = field(context, "ca.source_documents.2025_540_p.page_2.field_2", type="money", blank="zero")
    line_20 = field(context, "ca.source_documents.2025_540_p.page_2.field_3", type="money", blank="zero")
    amti = line_19 - line_20
    if amti > dollars(479188):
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
            excess = amti - dollars(479188)
            add_back = min(round_dollars(excess * 0.25), dollars(61830))
            return value(amti + add_back, evidence=[label, worksheet_guide])
    return value(amti, evidence=[label, worksheet_guide])

@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_5",
    type="money",
    mode="calculated",
    provides="exemption_amount",
)
def schedule_p_line_22_exemption_amount(context):
    form_label = embedded(
        "22 Exemption Amount (If this schedule is for a certain child under age 24, see instructions.)"
    )
    worksheet_zero = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0022",
        "If line 21 (AMTI) is equal to or more than $718,804 if single or head of household; $958,413 if married/RDP \ufb01ling\njointly or qualifying surviving spouse/RDP; $479,188 if married/RDP \ufb01ling separately, your exemption amount is zero.\nDo not complete this worksheet; instead, enter -0- on line 22.",
    )
    worksheet_lines = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0022",
        "1. Enter $92,749 if single or head of household; $123,667 if married/RDP \ufb01ling jointly or qualifying surviving spouse/\nRDP; $61,830 if married/RDP \ufb01ling separately\n2. Enter your AMTI from Schedule P (540), Part I, line 21\n3. Enter $347,808 if single or head of household; $463,745 if married/RDP \ufb01ling jointly or qualifying surviving\nspouse/RDP; $231,868 if married/RDP \ufb01ling separately\n4. Subtract line 3 from line 2. If zero or less, enter -0-\n5. Multiply line 4 by 25% (.25)\n6. Subtract line 5 from line 1. If zero or less, enter -0-. If any of the three conditions under \"Certain Children Under\nAge 24\" apply to you, go to line 7. Otherwise, enter this amount on Schedule P (540), Part II, line 22 and complete\nSchedule P (540)\n7. Minimum exemption amount for certain children under age 24 $9,750.\n8. Enter your earned income*, if any.\n9. Add line 7 and line 8.\n10. Enter the smaller of line 6 or line 9 here and on Schedule P (540), Part II, line 22",
    )
    child_rules = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0021",
        "Your exemption amount is limited to the amount of your earned income plus $9,750 if condition 1, 2, or 3 below\napplies to you.\n\n1. You were under age 18 at the end of 2025.\n2. You were age 18 at the end of 2025 and did not have earned income that was more than half of your support.\n3. You were a full-time student over age 18 and under age 24 at the end of 2025 and did not have earned income\nthat was more than half of your support.",
    )
    child_joint_exception = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0021",
        "Do not complete this worksheet if the child \ufb01led a joint tax return for 2025 or if both parents were deceased at the end\nof 2025.",
    )
    jan_1_2002_rule = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0021",
        "If you were born on January 1, 2002, you are considered to be age 24 at the end of 2025. Your exemption amount is\nnot limited.",
    )

    line_21 = field(context, "ca.source_documents.2025_540_p.page_2.field_4", type="money")
    if line_21 is None:
        return no_value(evidence=[form_label, worksheet_zero, worksheet_lines])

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
    if status is None:
        return no_value(evidence=[form_label, worksheet_zero, worksheet_lines])

    if status in ("single", "head_of_household"):
        line_1 = dollars(92749)
        line_3 = dollars(347808)
        phaseout_ceiling = dollars(718804)
    elif status in ("married_filing_jointly", "qualifying_surviving_spouse"):
        line_1 = dollars(123667)
        line_3 = dollars(463745)
        phaseout_ceiling = dollars(958413)
    elif status == "married_filing_separately":
        line_1 = dollars(61830)
        line_3 = dollars(231868)
        phaseout_ceiling = dollars(479188)
    else:
        return no_value(evidence=[form_label, worksheet_zero, worksheet_lines])

    if line_21 >= phaseout_ceiling:
        return value(dollars(0), evidence=[form_label, worksheet_zero, worksheet_lines])

    line_4 = max(dollars(0), line_21 - line_3)
    line_5 = round_dollars(line_4 * 0.25)
    line_6 = max(dollars(0), line_1 - line_5)

    if line_6 <= dollars(0):
        return value(dollars(0), evidence=[form_label, worksheet_zero, worksheet_lines])

    if status == "married_filing_jointly":
        return value(line_6, evidence=[form_label, worksheet_lines, child_joint_exception])

    dob = fact(
        context,
        "taxpayer_date_of_birth",
        type="date",
        label="Your DOB (mm/dd/yyyy)",
    )
    if dob is not None and dob <= date("2002-01-01"):
        return value(line_6, evidence=[form_label, worksheet_lines, jan_1_2002_rule])

    child_under_24_applies = fact(
        context,
        "child_under_24_exemption_applies",
        type="boolean",
        label="Does the AMT exemption limit for certain children under age 24 apply?",
        description=(
            "Answer Yes if you did not file a joint return for 2025, at least one parent was alive at "
            "the end of 2025, and any of the following apply: (1) you were under age 18 at the end of "
            "2025, (2) you were age 18 at the end of 2025 and did not have earned income that was more "
            "than half of your support, or (3) you were a full-time student over age 18 and under age "
            "24 at the end of 2025 and did not have earned income that was more than half of your support."
        ),
    )
    if child_under_24_applies is True:
        line_7 = dollars(9750)
        earned_income = fact(
            context,
            "taxpayer_earned_income",
            type="money",
            label="Your earned income",
            description="Earned income (wages, tips, and other payments received for personal services performed) for the Schedule P (540) Exemption Worksheet, line 8.",
        )
        line_8 = max(dollars(0), earned_income) if earned_income is not None else dollars(0)
        line_9 = line_7 + line_8
        line_10 = min(line_6, line_9)
        return value(
            line_10,
            evidence=[form_label, worksheet_lines, child_rules, child_joint_exception],
        )

    return value(
        line_6,
        evidence=[form_label, worksheet_lines, child_rules, child_joint_exception, jan_1_2002_rule],
    )

@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_6",
    type="money",
    mode="calculated",
    provides="alternative_minimum_taxable_income_less_exemption",
)
def alternative_minimum_taxable_income_less_exemption(context):
    line_21 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_4",
        type="money",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_5",
        type="money",
        blank="zero",
    )
    source = embedded("23 Subtract line 22 from line 21. If zero or less, enter -0-. See instructions")
    if line_21 is None:
        return no_value(evidence=[source])
    if line_21 <= line_22:
        return value(dollars(0), evidence=[source])
    return value(line_21 - line_22, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_7",
    type="money",
    mode="calculated",
    provides="tentative_minimum_tax",
)
def tentative_minimum_tax(context):
    line_23 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_6",
        type="money",
    )
    source = embedded("24 Tentative Minimum Tax. Multiply line 23 by 7.0% (.07)")
    if line_23 is None:
        return no_value(evidence=[source])
    if line_23 <= dollars(0):
        return value(dollars(0), evidence=[source])
    return value(round_dollars(line_23 * 0.07), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_8",
    type="money",
    mode="copied",
)
def regular_tax_before_credits(context):
    tax_amount = semantic_value(context, "tax", type="money")
    source = embedded("25 Regular tax before credits from Form 540, line 31")
    if tax_amount is None:
        return no_value(evidence=[source])
    return value(tax_amount, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_9",
    type="money",
    mode="calculated",
    provides="alternative_minimum_tax",
)
def alternative_minimum_tax(context):
    line_24 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_7",
        type="money",
    )
    line_25 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_8",
        type="money",
        blank="zero",
    )
    source = embedded(
        "26 Alternative Minimum Tax. Subtract line 25 from line 24. If zero or less, enter -0- here and on Form 540,"
    )
    if line_24 is None:
        return no_value(evidence=[source])
    if line_24 <= line_25:
        return value(dollars(0), evidence=[source])
    return value(line_24 - line_25, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_10",
    type="money",
    mode="copied",
)
def tax_plus_additional_tax(context):
    tax_amount = semantic_value(context, "tax_plus_additional_tax", type="money")
    source = embedded("1 Enter the amount from Form 540, line 35")
    if tax_amount is None:
        return no_value(evidence=[source])
    return value(tax_amount, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_11",
    type="money",
    mode="copied",
)
def part_iii_line_2_tentative_minimum_tax(context):
    tmt = field(context, "ca.source_documents.2025_540_p.page_2.field_7", type="money")
    source = embedded("2 Enter the tentative minimum tax from Part II, line 24")
    if tmt is None:
        return no_value(evidence=[source])
    return value(tmt, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_12",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_before_credits",
)
def excess_tax_balance_before_credits(context):
    line_1 = field(context, "ca.source_documents.2025_540_p.page_2.field_10", type="money")
    line_2 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_11",
        type="money",
        blank="zero",
    )
    source = embedded(
        "3 Subtract line 2 from line 1. If zero or less enter -0- and see instructions. This is your excess tax which may be offset by credits."
    )
    col_label = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0025",
        "Line 3 – Subtract line 2 from line 1. If the amount is zero or less than zero, go to question 1. If the amount is more\n\nthan zero, go to Section A1 Instructions.",
    )
    if line_1 is None:
        return no_value(evidence=[source, col_label, inst])
    excess = max(dollars(0), line_1 - line_2)
    return value(excess, evidence=[source, col_label, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_13",
    type="money",
    mode="user_entry",
)
def prison_inmate_labor_credit(context):
    source_line = embedded("4 Code: 162 Prison inmate labor credit (FTB 3507)")
    source_col = embedded("(a) Credit amount")
    inst_sec_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0025",
        "Line 3 – Subtract line 2 from line 1. If the amount is zero or less than zero, go to question 1.",
    )
    inst_no_carryover = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0025",
        "• No You may not take the credit this year or in future years.",
    )
    inst_a1 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0026",
        "Line 4 and Line 5 – If you have any of the credits listed in this section, complete column (a) through column (c) for\neach credit in the order listed.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    line_3c = field(context, "ca.source_documents.2025_540_p.page_2.field_12", type="money")
    if line_3c is not None and line_3c <= dollars(0):
        return no_value(evidence=[source_line, inst_sec_a, inst_no_carryover])
    credit = fact(
        context,
        "prison_inmate_labor_credit",
        type="money",
        label="Prison inmate labor credit (FTB 3507)",
        description="Amount of Prison Inmate Labor credit available from form FTB 3507",
    )
    if credit is None:
        return no_value(evidence=[source_line, source_col, inst_a1])
    return value(credit, evidence=[source_line, source_col, inst_a1, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_14",
    type="money",
    mode="calculated",
    provides="prison_inmate_labor_credit_used",
)
def prison_inmate_labor_credit_used(context):
    source_line = embedded("4 Code: 162 Prison inmate labor credit (FTB 3507)")
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 4 . Column B*. Credit used this year. *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_a1 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0026",
        "Line 4 and Line 5 – If you have any of the credits listed in this section, complete column (a) through column (c) for\neach credit in the order listed.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000.",
    )
    inst_a1_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0026",
        "For taxable years beginning on or after January 1, 2024, and before January 1, 2027, if you did not claim all or a\nportion of the Prison Inmate Labor credit due to the $5,000,000 business credit limitation, only the disallowed portion\nof the credit may be carried over by the number of taxable years the credit is not allowed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_2.field_13", type="money")
    prev_balance = field(context, "ca.source_documents.2025_540_p.page_2.field_12", type="money")
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_line, source_col, inst_a1, inst_col_b])
    prior_business_credits_used = dollars(0)
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[
            source_line,
            source_col,
            source_cap,
            inst_a1,
            inst_col_b,
            inst_bcl,
            inst_a1_bcl,
        ],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_15",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_prison_inmate_labor_credit",
)
def excess_tax_balance_after_prison_inmate_labor_credit(context):
    source_line = embedded("4 Code: 162 Prison inmate labor credit (FTB 3507)")
    source_col = embedded("(c) Tax balance that may be offset by credits")
    inst_a1 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0026",
        "Line 4 and Line 5 – If you have any of the credits listed in this section, complete column (a) through column (c) for\neach credit in the order listed.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    prev_balance = field(context, "ca.source_documents.2025_540_p.page_2.field_12", type="money")
    credit_used = field(context, "ca.source_documents.2025_540_p.page_2.field_14", type="money")
    if prev_balance is None or credit_used is None:
        return no_value(evidence=[source_line, source_col, inst_a1, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_line, source_col, inst_a1, inst_col_c])

@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_16",
    type="money",
    mode="copied",
)
def child_and_dependent_care_expenses_credit(context):
    credit = semantic_value(context, "child_and_dependent_care_credit", type="money")
    source = embedded("5 Code: 232 Child and dependent care expenses credit (FTB 3506)")
    col = embedded("(a) Credit amount")
    if credit is None or credit <= dollars(0):
        return no_value(evidence=[source, col])
    return value(credit, evidence=[source, col])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_17",
    type="money",
    mode="calculated",
    provides="child_and_dependent_care_expenses_credit_used",
)
def child_and_dependent_care_expenses_credit_used(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_16",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    source = embedded("5 Code: 232 Child and dependent care expenses credit (FTB 3506)")
    col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)",
    )
    prev_balance = line_4c if line_4c is not None else line_3c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    credit_used = max(dollars(0), min(credit_amount, prev_balance))
    return value(credit_used, evidence=[source, col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_2.field_18",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_child_and_dependent_care_expenses_credit",
)
def excess_tax_balance_after_child_and_dependent_care_expenses_credit(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_16",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_17",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    source = embedded("5 Code: 232 Child and dependent care expenses credit (FTB 3506)")
    col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "the balance in column (c) of the previous line.",
    )
    prev_balance = line_4c if line_4c is not None else line_3c
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    rem_balance = max(dollars(0), prev_balance - credit_used)
    return value(rem_balance, evidence=[source, col, inst])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_1",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_6_code(context):
    source_line = embedded("6 Code:")
    source_native = embedded("Section A2 . Line 6 . Code:  Enter 3 digit credit code.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "excess_tax_carryover_credit_line_6_code",
        type="text",
        label="Section A2, line 6 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section A2, line 6",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(code, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_2",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_6_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 6 . Credit name.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "excess_tax_carryover_credit_line_6_name",
        type="text",
        label="Section A2, line 6 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section A2, line 6",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(name, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_3",
    type="money",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_6_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 6 . Column A. Credit amount.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "excess_tax_carryover_credit_line_6_amount",
        type="money",
        label="Section A2, line 6 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section A2, line 6",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_a2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_4",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_6_used",
)
def excess_tax_carryover_credit_line_6_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 6 . Column B*. Credit used this year. *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_3",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_a2, inst_col_b])
    if credit_code == "184":
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_a2, inst_col_b])
    prior_business_credits_used = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_a2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_5",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_carryover_credit_line_6",
)
def excess_tax_balance_after_carryover_credit_line_6(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 6 . Column C. Tax balance that may be offset by credits.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_a2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_6",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_6_carryover",
)
def excess_tax_carryover_credit_line_6_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 6 . Column D. Credit carryover.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_3",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code != "184" and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "excess_tax_carryover_credit_line_6_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 6 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 6 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "excess_tax_carryover_credit_line_6_refundable_amount_ftb_3870",
                type="money",
                label="Line 6 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 6 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_a2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_a2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_7",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_7_code(context):
    source_line = embedded("7 Code:")
    source_native = embedded("Line 7 . Code: Enter 3 digit credit code.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "excess_tax_carryover_credit_line_7_code",
        type="text",
        label="Section A2, line 7 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section A2, line 7",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(code, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_8",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_7_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 7 . Credit name.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "excess_tax_carryover_credit_line_7_name",
        type="text",
        label="Section A2, line 7 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section A2, line 7",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(name, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_9",
    type="money",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_7_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 7 . Column A. Credit amount.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "excess_tax_carryover_credit_line_7_amount",
        type="money",
        label="Section A2, line 7 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section A2, line 7",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_a2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_10",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_7_used",
)
def excess_tax_carryover_credit_line_7_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 7 .  Column B*. Credit used this year. *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_9",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_a2, inst_col_b])
    if credit_code == "184":
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_a2, inst_col_b])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = line_4b + (
        dollars(0) if line_6_code == "184" else line_6b
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_a2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_11",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_carryover_credit_line_7",
)
def excess_tax_balance_after_carryover_credit_line_7(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 7 . Column C. Tax balance that may be offset by credits.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_a2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_12",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_7_carryover",
)
def excess_tax_carryover_credit_line_7_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 7 . Column D. Credit carryover.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_9",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code != "184" and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "excess_tax_carryover_credit_line_7_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 7 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 7 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "excess_tax_carryover_credit_line_7_refundable_amount_ftb_3870",
                type="money",
                label="Line 7 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 7 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_a2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_a2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_13",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_8_code(context):
    source_line = embedded("8 Code:")
    source_native = embedded("Line 8 . Code: Enter 3 digit credit code.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "excess_tax_carryover_credit_line_8_code",
        type="text",
        label="Section A2, line 8 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section A2, line 8",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(code, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_14",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_8_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 8 . Credit name.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "excess_tax_carryover_credit_line_8_name",
        type="text",
        label="Section A2, line 8 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section A2, line 8",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(name, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_15",
    type="money",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_8_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 8 . Column A. Credit amount.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "excess_tax_carryover_credit_line_8_amount",
        type="money",
        label="Section A2, line 8 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section A2, line 8",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_a2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_16",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_8_used",
)
def excess_tax_carryover_credit_line_8_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 8 .  Column B*. Credit used this year.  *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_15",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_a2, inst_col_b])
    if credit_code == "184":
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_a2, inst_col_b])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_7_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    line_7b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = (
        line_4b
        + (dollars(0) if line_6_code == "184" else line_6b)
        + (dollars(0) if line_7_code == "184" else line_7b)
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_a2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_17",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_carryover_credit_line_8",
)
def excess_tax_balance_after_carryover_credit_line_8(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 8 . Column C. Tax balance that may be offset by credits.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_a2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_18",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_8_carryover",
)
def excess_tax_carryover_credit_line_8_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 8 . Column D. Credit carryover.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_15",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code != "184" and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "excess_tax_carryover_credit_line_8_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 8 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 8 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "excess_tax_carryover_credit_line_8_refundable_amount_ftb_3870",
                type="money",
                label="Line 8 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 8 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_a2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_a2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_19",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_9_code(context):
    source_line = embedded("9 Code:")
    source_native = embedded("Line 9 . Code: Enter 3 digit credit code.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "excess_tax_carryover_credit_line_9_code",
        type="text",
        label="Section A2, line 9 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section A2, line 9",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(code, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_20",
    type="text",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_9_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 9 . Credit name.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "excess_tax_carryover_credit_line_9_name",
        type="text",
        label="Section A2, line 9 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section A2, line 9",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_a2])
    return value(name, evidence=[source_line, source_native, inst_a2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_21",
    type="money",
    mode="user_entry",
)
def excess_tax_carryover_credit_line_9_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 9 . Column A. Credit amount.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "excess_tax_carryover_credit_line_9_amount",
        type="money",
        label="Section A2, line 9 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section A2, line 9",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_a2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_22",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_9_used",
)
def excess_tax_carryover_credit_line_9_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 9 .  Column B*. Credit used this year. *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_19",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_21",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_17",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_8c is not None:
        prev_balance = line_8c
    elif line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_a2, inst_col_b])
    if credit_code == "184":
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_a2, inst_col_b])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_7_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    line_7b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_8_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = (
        line_4b
        + (dollars(0) if line_6_code == "184" else line_6b)
        + (dollars(0) if line_7_code == "184" else line_7b)
        + (dollars(0) if line_8_code == "184" else line_8b)
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_a2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_23",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_carryover_credit_line_9",
)
def excess_tax_balance_after_carryover_credit_line_9(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 9 . Column C. Tax balance that may be offset by credits.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_22",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_17",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_8c is not None:
        prev_balance = line_8c
    elif line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_a2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_24",
    type="money",
    mode="calculated",
    provides="excess_tax_carryover_credit_line_9_carryover",
)
def excess_tax_carryover_credit_line_9_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 9 . Column D. Credit carryover.")
    inst_a2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0027",
        "Line 6 through Line 10 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_19",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_21",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_22",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_17",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    if line_8c is not None:
        prev_balance = line_8c
    elif line_7c is not None:
        prev_balance = line_7c
    elif line_6c is not None:
        prev_balance = line_6c
    elif line_5c is not None:
        prev_balance = line_5c
    elif line_4c is not None:
        prev_balance = line_4c
    else:
        prev_balance = line_3c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_a2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code != "184" and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "excess_tax_carryover_credit_line_9_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 9 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 9 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "excess_tax_carryover_credit_line_9_refundable_amount_ftb_3870",
                type="money",
                label="Line 9 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 9 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_a2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_a2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_25",
    type="money",
    mode="user_entry",
)
def prior_year_alternative_minimum_tax_credit(context):
    credit = fact(
        context,
        "prior_year_alternative_minimum_tax_credit",
        type="money",
        label="Credit for prior year alternative minimum tax (a) Credit amount",
    )
    source_code = embedded("10 Code: 188")
    source_name = embedded("Credit for prior year alternative minimum tax")
    source_col = embedded("(a) Credit amount")
    if credit is None:
        return no_value(evidence=[source_code, source_name, source_col])
    return value(credit, evidence=[source_code, source_name, source_col])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_26",
    type="money",
    mode="calculated",
    provides="prior_year_alternative_minimum_tax_credit_used",
)
def prior_year_alternative_minimum_tax_credit_used(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_25",
        type="money",
    )
    line_9c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_23",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_17",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    source_code = embedded("10 Code: 188")
    source_name = embedded("Credit for prior year alternative minimum tax")
    source_col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)",
    )
    prev_balance = (
        line_9c
        if line_9c is not None
        else (
            line_8c
            if line_8c is not None
            else (
                line_7c
                if line_7c is not None
                else (
                    line_6c
                    if line_6c is not None
                    else (
                        line_5c
                        if line_5c is not None
                        else (line_4c if line_4c is not None else line_3c)
                    )
                )
            )
        )
    )
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_code, source_name, source_col, inst])
    credit_used = max(dollars(0), min(credit_amount, prev_balance))
    return value(credit_used, evidence=[source_code, source_name, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_27",
    type="money",
    mode="calculated",
    provides="excess_tax_balance_after_prior_year_alternative_minimum_tax_credit",
)
def excess_tax_balance_after_prior_year_alternative_minimum_tax_credit(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_25",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_26",
        type="money",
    )
    line_9c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_23",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_17",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    source_code = embedded("10 Code: 188")
    source_name = embedded("Credit for prior year alternative minimum tax")
    source_col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "the balance in column (c) of the previous line.",
    )
    prev_balance = (
        line_9c
        if line_9c is not None
        else (
            line_8c
            if line_8c is not None
            else (
                line_7c
                if line_7c is not None
                else (
                    line_6c
                    if line_6c is not None
                    else (
                        line_5c
                        if line_5c is not None
                        else (line_4c if line_4c is not None else line_3c)
                    )
                )
            )
        )
    )
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source_code, source_name, source_col, inst])
    rem_balance = max(dollars(0), prev_balance - credit_used)
    return value(rem_balance, evidence=[source_code, source_name, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_28",
    type="money",
    mode="calculated",
    provides="prior_year_alternative_minimum_tax_credit_carryover",
)
def prior_year_alternative_minimum_tax_credit_carryover(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_25",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_26",
        type="money",
    )
    source_code = embedded("10 Code: 188")
    source_name = embedded("Credit for prior year alternative minimum tax")
    source_col = embedded("(d) Credit carryover")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)",
    )
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_code, source_name, source_col, inst])
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_code, source_name, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_29",
    type="money",
    mode="calculated",
    provides="tax_balance_before_section_b_credits",
)
def tax_balance_before_section_b_credits(context):
    line_1 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_10",
        type="money",
    )
    line_2 = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_11",
        type="money",
        blank="zero",
    )
    line_3c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_12",
        type="money",
    )
    line_10c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_27",
        type="money",
    )
    line_9c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_23",
        type="money",
    )
    line_8c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_17",
        type="money",
    )
    line_7c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_11",
        type="money",
    )
    line_6c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_5",
        type="money",
    )
    line_5c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_18",
        type="money",
    )
    line_4c = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_15",
        type="money",
    )
    source_sub = embedded(
        "11 If Part III, line 3 is zero, enter the amount from line 1. If line 3 is more than zero, enter the total of line 2 and the last entry in column (c)."
    )
    source_col = embedded("(c) Tax balance that may be offset by credits")
    if line_1 is None:
        return no_value(evidence=[source_sub, source_col])
    if line_3c is None or line_3c <= dollars(0):
        return value(line_1, evidence=[source_sub, source_col])
    last_c = (
        line_10c
        if line_10c is not None
        else (
            line_9c
            if line_9c is not None
            else (
                line_8c
                if line_8c is not None
                else (
                    line_7c
                    if line_7c is not None
                    else (
                        line_6c
                        if line_6c is not None
                        else (
                            line_5c
                            if line_5c is not None
                            else (line_4c if line_4c is not None else line_3c)
                        )
                    )
                )
            )
        )
    )
    return value(line_2 + last_c, evidence=[source_sub, source_col])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_30",
    type="money",
    mode="calculated",
    provides="joint_custody_head_of_household_credit",
)
def joint_custody_head_of_household_credit(context):
    source_code = embedded("12 Code: 170 Credit for joint custody head of household")
    source_col = embedded("(a) Credit amount")
    line_1 = field(context, "ca.source_documents.2025_540_p.page_2.field_10", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[source_code, source_col])
    filing_status = choice(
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
    eligible_status = False
    if filing_status == "single":
        eligible_status = True
    elif filing_status == "married_filing_separately":
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP for all of 2025",
        )
        if lived_apart:
            eligible_status = True
    if not eligible_status:
        return no_value(evidence=[source_code, source_col])
    furnished = fact(
        context,
        "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement",
        type="boolean",
        label="Furnished more than one-half of household expenses for a child under a decree of dissolution or separate maintenance",
    )
    if not furnished:
        return no_value(evidence=[source_code, source_col])
    days = fact(
        context,
        "joint_custody_hoh_days_in_home",
        type="whole_number",
        label="Number of days the child lived in your home during 2025",
    )
    if days is None or days < whole_number(146) or days > whole_number(219):
        return no_value(evidence=[source_code, source_col])
    credit = min(round_dollars(line_1 * 0.30), dollars(610))
    if credit <= dollars(0):
        return no_value(evidence=[source_code, source_col])
    return value(credit, evidence=[source_code, source_col])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_31",
    type="money",
    mode="calculated",
    provides="joint_custody_head_of_household_credit_used",
)
def joint_custody_head_of_household_credit_used(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_30",
        type="money",
    )
    prev_balance = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("12 Code: 170 Credit for joint custody head of household")
    source_col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)",
    )
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    credit_used = max(dollars(0), min(credit_amount, prev_balance))
    return value(credit_used, evidence=[source_code, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_32",
    type="money",
    mode="calculated",
    provides="tax_balance_after_joint_custody_head_of_household_credit",
)
def tax_balance_after_joint_custody_head_of_household_credit(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_30",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_31",
        type="money",
    )
    prev_balance = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("12 Code: 170 Credit for joint custody head of household")
    source_col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "the balance in column (c) of the previous line.",
    )
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    rem_balance = max(dollars(0), prev_balance - credit_used)
    return value(rem_balance, evidence=[source_code, source_col, inst])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_33",
    type="money",
    mode="calculated",
    provides="dependent_parent_credit",
)
def dependent_parent_credit(context):
    source_code = embedded("13 Code: 173 Credit for dependent parent")
    source_col = embedded("(a) Credit amount")
    line_1 = field(context, "ca.source_documents.2025_540_p.page_2.field_10", type="money")
    if line_1 is None or line_1 <= dollars(0):
        return no_value(evidence=[source_code, source_col])
    line_12a = field(context, "ca.source_documents.2025_540_p.page_3.field_30", type="money")
    if line_12a is not None and line_12a > dollars(0):
        return no_value(evidence=[source_code, source_col])
    filing_status = choice(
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
    if filing_status != "married_filing_separately":
        return no_value(evidence=[source_code, source_col])
    lived_apart = fact(
        context,
        "lived_apart_from_spouse_all_year",
        type="boolean",
        label="Lived apart from spouse/RDP for all of 2025",
    )
    if not lived_apart:
        not_member = fact(
            context,
            "spouse_not_member_of_household_last_six_months",
            type="boolean",
            label="Spouse/RDP was not a member of your household during the last six months of 2025",
        )
        if not not_member:
            return no_value(evidence=[source_code, source_col])
    furnished_parent = fact(
        context,
        "furnished_over_half_dependent_parent_home",
        type="boolean",
        label="Furnished over half the household expenses for a dependent parent",
    )
    if not furnished_parent:
        return no_value(evidence=[source_code, source_col])
    credit = min(round_dollars(line_1 * 0.30), dollars(610))
    if credit <= dollars(0):
        return no_value(evidence=[source_code, source_col])
    return value(credit, evidence=[source_code, source_col])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_34",
    type="money",
    mode="calculated",
    provides="dependent_parent_credit_used",
)
def dependent_parent_credit_used(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_33",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("13 Code: 173 Credit for dependent parent")
    source_col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)",
    )
    prev_balance = line_12c if line_12c is not None else line_11c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    credit_used = max(dollars(0), min(credit_amount, prev_balance))
    return value(credit_used, evidence=[source_code, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_35",
    type="money",
    mode="calculated",
    provides="tax_balance_after_dependent_parent_credit",
)
def tax_balance_after_dependent_parent_credit(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_33",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_34",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("13 Code: 173 Credit for dependent parent")
    source_col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "the balance in column (c) of the previous line.",
    )
    prev_balance = line_12c if line_12c is not None else line_11c
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    rem_balance = max(dollars(0), prev_balance - credit_used)
    return value(rem_balance, evidence=[source_code, source_col, inst])

@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_36",
    type="money",
    mode="calculated",
    provides="senior_head_of_household_credit",
)
def senior_head_of_household_credit(context):
    source_code = embedded("14 Code: 163 Credit for senior head of household")
    source_col = embedded("(a) Credit amount")
    dob = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
    fs_shoh = choice(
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
    sp_dob = (
        fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)")
        if fs_shoh == "married_filing_jointly"
        else None
    )
    senior_ok = (dob is not None and dob <= date("1961-01-01")) or (
        sp_dob is not None and sp_dob <= date("1961-01-01")
    )
    if not senior_ok:
        return no_value(evidence=[source_code, source_col])
    ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
    if ca_agi is None or ca_agi > dollars(98652):
        return no_value(evidence=[source_code, source_col])
    ca_taxable = semantic_value(context, "ca_taxable_income", type="money")
    if ca_taxable is None or ca_taxable <= dollars(0):
        return no_value(evidence=[source_code, source_col])
    qualified_hoh = fact(
        context,
        "qualified_hoh_2023_or_2024_deceased_qualifying_person",
        type="boolean",
        label="Qualified as head of household in 2023 or 2024 and the qualifying individual died in 2023 or 2024",
    )
    if not qualified_hoh:
        return no_value(evidence=[source_code, source_col])
    credit = min(round_dollars(ca_taxable * 0.02), dollars(1860))
    if credit <= dollars(0):
        return no_value(evidence=[source_code, source_col])
    return value(credit, evidence=[source_code, source_col])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_37",
    type="money",
    mode="calculated",
    provides="senior_head_of_household_credit_used",
)
def senior_head_of_household_credit_used(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_36",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("14 Code: 163 Credit for senior head of household")
    source_col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)",
    )
    prev_balance = (
        line_13c
        if line_13c is not None
        else (line_12c if line_12c is not None else line_11c)
    )
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    credit_used = max(dollars(0), min(credit_amount, prev_balance))
    return value(credit_used, evidence=[source_code, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_3.field_38",
    type="money",
    mode="calculated",
    provides="tax_balance_after_senior_head_of_household_credit",
)
def tax_balance_after_senior_head_of_household_credit(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_36",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_37",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("14 Code: 163 Credit for senior head of household")
    source_col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "the balance in column (c) of the previous line.",
    )
    prev_balance = (
        line_13c
        if line_13c is not None
        else (line_12c if line_12c is not None else line_11c)
    )
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    rem_balance = max(dollars(0), prev_balance - credit_used)
    return value(rem_balance, evidence=[source_code, source_col, inst])

@field_rule(target="ca.source_documents.2025_540_p.page_3.field_39", type="money", mode="calculated")
def nonrefundable_renters_credit_amount(context):
    source = embedded("15 Nonrefundable renter’s credit")
    col = embedded("(a) Credit amount")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
    if ca_agi is None:
        return no_value(evidence=[source, col, inst])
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
    if status is None:
        return no_value(evidence=[source, col, inst])
    is_single = status == "single"
    is_mfj = status == "married_filing_jointly"
    is_mfs = status == "married_filing_separately"
    is_hoh = status == "head_of_household"
    is_qss = status == "qualifying_surviving_spouse"
    agi_limit = dollars(53994) if (is_single or is_mfs) else dollars(107988)
    if ca_agi > agi_limit:
        return no_value(evidence=[source, col, inst])
    ca_resident_all_year = fact(
        context,
        "renters_credit.ca_resident_entire_year",
        type="boolean",
        label="Were you a resident of California for the entire year in 2025?",
        description="Military personnel who are not legal residents of California do not qualify, though a spouse/RDP who was a California resident during 2025 may qualify.",
    )
    if ca_resident_all_year is None:
        ca_resident_all_year = fact(
            context,
            "ca_resident_all_2025",
            type="boolean",
            label="Were you a resident of California for the entire year in 2025?",
        )
    if not ca_resident_all_year:
        return no_value(evidence=[source, col, inst])
    paid_rent_half_year = fact(
        context,
        "renters_credit.paid_rent_at_least_half_year",
        type="boolean",
        label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        description="Includes a mobile home that you owned on rented land in California.",
    )
    if paid_rent_half_year is None:
        paid_rent_half_year = fact(
            context,
            "paid_rent_principal_residence_half_year",
            type="boolean",
            label="Did you pay rent for at least half of 2025 on your principal residence in California?",
        )
    if not paid_rent_half_year:
        return no_value(evidence=[source, col, inst])
    can_be_dep = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
    )
    if can_be_dep:
        if is_mfj:
            both_deps = fact(
                context,
                "both_spouses_can_be_claimed_as_dependents",
                type="boolean",
                label="Can both you and your spouse/RDP be claimed as dependents on someone else's tax return?",
            )
            if both_deps:
                taxpayer_is_dep = True
            else:
                spouse_is_dep = fact(
                    context,
                    "spouse_can_be_claimed_as_dependent",
                    type="boolean",
                    label="Is your spouse/RDP (rather than you) the one who can be claimed as a dependent on someone else's tax return?",
                )
                taxpayer_is_dep = not spouse_is_dep
        else:
            taxpayer_is_dep = True
        if taxpayer_is_dep:
            lived_with_claimer = fact(
                context,
                "renters_credit.lived_in_home_of_claiming_person_over_half_year",
                type="boolean",
                label="Did you live for more than half of 2025 in the home of the person who can claim you as a dependent?",
            )
            if lived_with_claimer:
                return no_value(evidence=[source, col, inst])
    property_exempt = fact(
        context,
        "renters_credit.rented_property_exempt_from_property_tax",
        type="boolean",
        label="Was the property you rented exempt from property tax for more than half of 2025?",
        description="Answer No if you or your landlord paid possessory interest taxes for the property you rented.",
    )
    if property_exempt:
        return no_value(evidence=[source, col, inst])
    taxpayer_homeowner_exemption = fact(
        context,
        "renters_credit.taxpayer_claimed_homeowner_exemption",
        type="boolean",
        label="Did you claim the homeowner's property tax exemption anytime during 2025?",
    )
    if taxpayer_homeowner_exemption:
        if not is_mfj:
            return no_value(evidence=[source, col, inst])
        spouse_homeowner_exemption = fact(
            context,
            "renters_credit.spouse_claimed_homeowner_exemption",
            type="boolean",
            label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
        )
        if spouse_homeowner_exemption:
            return no_value(evidence=[source, col, inst])
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if not lived_apart:
            return no_value(evidence=[source, col, inst])
        return value(dollars(60), evidence=[source, col, inst])
    if is_single:
        return value(dollars(60), evidence=[source, col, inst])
    if is_qss:
        return value(dollars(120), evidence=[source, col, inst])
    if is_hoh:
        married_in_2025 = fact(
            context,
            "renters_credit.married_or_rdp_in_2025",
            type="boolean",
            label="Were you married or in a registered domestic partnership (RDP) in 2025?",
        )
        if married_in_2025:
            spouse_homeowner_exemption = fact(
                context,
                "renters_credit.spouse_claimed_homeowner_exemption",
                type="boolean",
                label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
            )
            if spouse_homeowner_exemption:
                lived_apart = fact(
                    context,
                    "lived_apart_from_spouse_all_year",
                    type="boolean",
                    label="Lived apart from spouse/RDP at all times during the year",
                )
                if not lived_apart:
                    return no_value(evidence=[source, col, inst])
        return value(dollars(120), evidence=[source, col, inst])
    spouse_homeowner_exemption = fact(
        context,
        "renters_credit.spouse_claimed_homeowner_exemption",
        type="boolean",
        label="Did your spouse/RDP claim the homeowner's property tax exemption anytime during 2025?",
    )
    if spouse_homeowner_exemption:
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if not lived_apart:
            return no_value(evidence=[source, col, inst])
        return value(dollars(60), evidence=[source, col, inst])
    if is_mfs:
        lived_apart = fact(
            context,
            "lived_apart_from_spouse_all_year",
            type="boolean",
            label="Lived apart from spouse/RDP at all times during the year",
        )
        if lived_apart:
            return value(dollars(60), evidence=[source, col, inst])
        mfs_alloc = choice(
            context,
            "renters_credit.mfs_credit_allocation",
            label="If married/RDP filing separately and you did not live apart all year, how much of the $120 renter's credit are you claiming?",
            options={
                "half_60": "Half ($60 each)",
                "full_120": "Full ($120, spouse/RDP claims $0)",
                "none_0": "None ($0, spouse/RDP claims full $120)",
            },
        )
        if mfs_alloc == "none_0":
            return no_value(evidence=[source, col, inst])
        if mfs_alloc == "full_120":
            return value(dollars(120), evidence=[source, col, inst])
        if mfs_alloc == "half_60":
            return value(dollars(60), evidence=[source, col, inst])
        full_mfs_claim = fact(
            context,
            "renters_credit.mfs_claiming_full_credit_same_residence",
            type="boolean",
            label="Are you claiming the full $120 renter's credit for the shared rental residence (with spouse/RDP claiming $0)?",
        )
        return value(dollars(120) if full_mfs_claim else dollars(60), evidence=[source, col, inst])
    return value(dollars(120), evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_3.field_40", type="money", mode="calculated",
            provides="nonrefundable_renters_credit_used")
def nonrefundable_renters_credit_used(context):
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_3.field_39", type="money")
    line_14c = field(context, "ca.source_documents.2025_540_p.page_3.field_38", type="money")
    line_13c = field(context, "ca.source_documents.2025_540_p.page_3.field_35", type="money")
    line_12c = field(context, "ca.source_documents.2025_540_p.page_3.field_32", type="money")
    line_11c = field(context, "ca.source_documents.2025_540_p.page_3.field_29", type="money")
    source = embedded("15 Nonrefundable renter’s credit")
    col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)",
    )
    prev_balance = (
        line_14c if line_14c is not None
        else (line_13c if line_13c is not None
              else (line_12c if line_12c is not None else line_11c))
    )
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    used = max(dollars(0), min(credit_amount, prev_balance))
    return value(used, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_3.field_41", type="money", mode="calculated",
            provides="tax_balance_after_nonrefundable_renters_credit")
def tax_balance_after_nonrefundable_renters_credit(context):
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_3.field_39", type="money")
    credit_used = field(context, "ca.source_documents.2025_540_p.page_3.field_40", type="money")
    line_14c = field(context, "ca.source_documents.2025_540_p.page_3.field_38", type="money")
    line_13c = field(context, "ca.source_documents.2025_540_p.page_3.field_35", type="money")
    line_12c = field(context, "ca.source_documents.2025_540_p.page_3.field_32", type="money")
    line_11c = field(context, "ca.source_documents.2025_540_p.page_3.field_29", type="money")
    source = embedded("15 Nonrefundable renter’s credit")
    col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "the balance in column (c) of the previous line.",
    )
    prev_balance = (
        line_14c if line_14c is not None
        else (line_13c if line_13c is not None
              else (line_12c if line_12c is not None else line_11c))
    )
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    return value(max(dollars(0), prev_balance - credit_used), evidence=[source, col, inst])

@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_1",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_16_code(context):
    source_line = embedded("16 Code:")
    source_native = embedded("Section B2 . Line 16 . Code: Enter 3 digit credit code.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "net_tax_carryover_credit_line_16_code",
        type="text",
        label="Section B2, line 16 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section B2, line 16",
    )
    if code is None:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
        )
        if has_adoption:
            return value(text("197"), evidence=[source_line, source_native, inst_b2])
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(code, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_2",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_16_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 16 . Credit name.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "net_tax_carryover_credit_line_16_name",
        type="text",
        label="Section B2, line 16 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section B2, line 16",
    )
    if name is None:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
        )
        if has_adoption:
            return value(text("Child Adoption Costs"), evidence=[source_line, source_native, inst_b2])
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(name, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_3",
    type="money",
    mode="user_entry",
)
def net_tax_carryover_credit_line_16_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 16 . Column A. Credit amount.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "net_tax_carryover_credit_line_16_amount",
        type="money",
        label="Section B2, line 16 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section B2, line 16",
    )
    if amount is None:
        has_adoption = fact(
            context,
            "has_qualifying_ca_child_adoption_2025",
            type="boolean",
            label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
        )
        if has_adoption:
            adopt = dollars(0)
            c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
            if c1 is not None and c1 > dollars(0):
                adopt = adopt + min(round_dollars(c1 * 0.50), dollars(2500))
            has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
            if has_c2:
                c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
                if c2 is not None and c2 > dollars(0):
                    adopt = adopt + min(round_dollars(c2 * 0.50), dollars(2500))
            has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
            if has_more:
                c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
                if c_more is not None and c_more > dollars(0):
                    adopt = adopt + c_more
            if adopt > dollars(0):
                return value(adopt, evidence=[source_col, source_native, inst_b2, inst_col_a])
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_b2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_4",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_16_used",
)
def net_tax_carryover_credit_line_16_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 16 . Column B*. Credit used this year.  *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000. This limitation does\nnot apply to the Low-Income Housing Credit or the PTE Elective Tax Credit.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_1",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_3",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_b2, inst_col_b])
    if credit_code in ("172", "197"):
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_b2, inst_col_b, inst_bcl])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_7_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    line_7b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_8_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_9_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_19",
        type="text",
    )
    line_9b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_22",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = (
        line_4b
        + (dollars(0) if line_6_code == "184" else line_6b)
        + (dollars(0) if line_7_code == "184" else line_7b)
        + (dollars(0) if line_8_code == "184" else line_8b)
        + (dollars(0) if line_9_code == "184" else line_9b)
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_b2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_5",
    type="money",
    mode="calculated",
    provides="tax_balance_after_carryover_credit_line_16",
)
def tax_balance_after_carryover_credit_line_16(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 16 . Column C. Tax balance that may be offset by credits.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_4",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_b2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_6",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_16_carryover",
)
def net_tax_carryover_credit_line_16_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 16 . Column D. Credit carryover.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_1",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_3",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_4",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code not in ("172", "197") and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "net_tax_carryover_credit_line_16_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 16 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 16 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "net_tax_carryover_credit_line_16_refundable_amount_ftb_3870",
                type="money",
                label="Line 16 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 16 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_b2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_b2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_7",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_17_code(context):
    source_line = embedded("17 Code:")
    source_native = embedded("Line 17 . Code: Enter 3 digit credit code.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "net_tax_carryover_credit_line_17_code",
        type="text",
        label="Section B2, line 17 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section B2, line 17",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(code, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_8",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_17_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 17 . Credit name.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "net_tax_carryover_credit_line_17_name",
        type="text",
        label="Section B2, line 17 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section B2, line 17",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(name, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_9",
    type="money",
    mode="user_entry",
)
def net_tax_carryover_credit_line_17_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 17 . Column A. Credit amount.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "net_tax_carryover_credit_line_17_amount",
        type="money",
        label="Section B2, line 17 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section B2, line 17",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_b2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_10",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_17_used",
)
def net_tax_carryover_credit_line_17_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 17 . Column B*. Credit used this year. *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000. This limitation does\nnot apply to the Low-Income Housing Credit or the PTE Elective Tax Credit.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_7",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_9",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_b2, inst_col_b])
    if credit_code in ("172", "197"):
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_b2, inst_col_b, inst_bcl])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_7_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    line_7b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_8_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_9_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_19",
        type="text",
    )
    line_9b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_22",
        type="money",
        blank="zero",
    )
    line_16_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_1",
        type="text",
    )
    line_16b = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_4",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = (
        line_4b
        + (dollars(0) if line_6_code == "184" else line_6b)
        + (dollars(0) if line_7_code == "184" else line_7b)
        + (dollars(0) if line_8_code == "184" else line_8b)
        + (dollars(0) if line_9_code == "184" else line_9b)
        + (dollars(0) if line_16_code in ("172", "197") else line_16b)
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_b2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_11",
    type="money",
    mode="calculated",
    provides="tax_balance_after_carryover_credit_line_17",
)
def tax_balance_after_carryover_credit_line_17(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 17 . Column C. Tax balance that may be offset by credits.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_10",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_b2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_12",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_17_carryover",
)
def net_tax_carryover_credit_line_17_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 17 . Column D. Credit carryover.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_7",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_9",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_10",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code not in ("172", "197") and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "net_tax_carryover_credit_line_17_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 17 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 17 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "net_tax_carryover_credit_line_17_refundable_amount_ftb_3870",
                type="money",
                label="Line 17 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 17 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_b2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_b2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_13",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_18_code(context):
    source_line = embedded("18 Code:")
    source_native = embedded("Line 18 . Code: Enter 3 digit credit code.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "net_tax_carryover_credit_line_18_code",
        type="text",
        label="Section B2, line 18 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section B2, line 18",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(code, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_14",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_18_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 18 . Credit name.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "net_tax_carryover_credit_line_18_name",
        type="text",
        label="Section B2, line 18 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section B2, line 18",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(name, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_15",
    type="money",
    mode="user_entry",
)
def net_tax_carryover_credit_line_18_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 18 . Column A. Credit amount.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "net_tax_carryover_credit_line_18_amount",
        type="money",
        label="Section B2, line 18 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section B2, line 18",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_b2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_16",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_18_used",
)
def net_tax_carryover_credit_line_18_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 18 . Column B*. Credit used this year.  *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000. This limitation does\nnot apply to the Low-Income Housing Credit or the PTE Elective Tax Credit.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_13",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_15",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_b2, inst_col_b])
    if credit_code in ("172", "197"):
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_b2, inst_col_b, inst_bcl])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_7_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    line_7b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_8_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_9_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_19",
        type="text",
    )
    line_9b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_22",
        type="money",
        blank="zero",
    )
    line_16_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_1",
        type="text",
    )
    line_16b = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_4",
        type="money",
        blank="zero",
    )
    line_17_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_7",
        type="text",
    )
    line_17b = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_10",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = (
        line_4b
        + (dollars(0) if line_6_code == "184" else line_6b)
        + (dollars(0) if line_7_code == "184" else line_7b)
        + (dollars(0) if line_8_code == "184" else line_8b)
        + (dollars(0) if line_9_code == "184" else line_9b)
        + (dollars(0) if line_16_code in ("172", "197") else line_16b)
        + (dollars(0) if line_17_code in ("172", "197") else line_17b)
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_b2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_17",
    type="money",
    mode="calculated",
    provides="tax_balance_after_carryover_credit_line_18",
)
def tax_balance_after_carryover_credit_line_18(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 18 . Column C. Tax balance that may be offset by credits.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_16",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_b2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_18",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_18_carryover",
)
def net_tax_carryover_credit_line_18_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 18 . Column D. Credit carryover.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_13",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_15",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_16",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code not in ("172", "197") and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "net_tax_carryover_credit_line_18_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 18 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 18 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "net_tax_carryover_credit_line_18_refundable_amount_ftb_3870",
                type="money",
                label="Line 18 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 18 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_b2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_b2, inst_col_d])

@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_19",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_19_code(context):
    source_line = embedded("19 Code:")
    source_native = embedded("Line 19 . Code: Enter 3 digit credit code.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    code = fact(
        context,
        "net_tax_carryover_credit_line_19_code",
        type="text",
        label="Section B2, line 19 credit code",
        description="Three-digit credit code from the Schedule P (540) Credit Table for the credit claimed on Section B2, line 19",
    )
    if code is None:
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(code, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_20",
    type="text",
    mode="user_entry",
)
def net_tax_carryover_credit_line_19_name(context):
    source_line = embedded("Credit Name:")
    source_native = embedded("Line 19 . Credit name.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    name = fact(
        context,
        "net_tax_carryover_credit_line_19_name",
        type="text",
        label="Section B2, line 19 credit name",
        description="Name of the credit from the Schedule P (540) Credit Table claimed on Section B2, line 19",
    )
    if name is None:
        return no_value(evidence=[source_line, source_native, inst_b2])
    return value(name, evidence=[source_line, source_native, inst_b2])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_21",
    type="money",
    mode="user_entry",
)
def net_tax_carryover_credit_line_19_amount(context):
    source_col = embedded("(a) Credit amount")
    source_native = embedded("Line 19 . Column A. Credit amount.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_a = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(a) Enter the amount of credit available to oﬀset tax.",
    )
    amount = fact(
        context,
        "net_tax_carryover_credit_line_19_amount",
        type="money",
        label="Section B2, line 19 credit amount",
        description="Total credit amount available to offset tax for the credit entered on Section B2, line 19",
    )
    if amount is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_a])
    return value(amount, evidence=[source_col, source_native, inst_b2, inst_col_a])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_22",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_19_used",
)
def net_tax_carryover_credit_line_19_used(context):
    source_col = embedded("(b)* Credit used this year")
    source_cap = embedded(
        "Line 19 . Column B*. Credit used this year.  *If the taxpayer is subject to the business credit limitation, the total of the business credits in Part 3, Sections A and B, column (b) cannot exceed $5,000,000. See instructions."
    )
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_b = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(b) Figure the amount of credit you are able to use this year by entering the smaller of the amount in column (a)\nor the amount in column (c) from the previous line.",
    )
    inst_bcl = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "Business Credit Limitation – For taxable years beginning on or after January 1, 2024, and before January 1, 2027,\nthere is a $5,000,000 limitation on the application of business credits. The total of all business credits including the\ncarryover of any credit for the taxable year may not reduce the “net tax” by more than $5,000,000. This limitation does\nnot apply to the Low-Income Housing Credit or the PTE Elective Tax Credit.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_19",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_21",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_17",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_col, inst_b2, inst_col_b])
    if credit_code in ("172", "197"):
        used = max(dollars(0), min(credit_amount, prev_balance))
        return value(used, evidence=[source_col, inst_b2, inst_col_b, inst_bcl])
    line_4b = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_6_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_1",
        type="text",
    )
    line_6b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_7_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_7",
        type="text",
    )
    line_7b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_8_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_13",
        type="text",
    )
    line_8b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_9_code = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_19",
        type="text",
    )
    line_9b = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_22",
        type="money",
        blank="zero",
    )
    line_16_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_1",
        type="text",
    )
    line_16b = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_4",
        type="money",
        blank="zero",
    )
    line_17_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_7",
        type="text",
    )
    line_17b = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_10",
        type="money",
        blank="zero",
    )
    line_18_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_13",
        type="text",
    )
    line_18b = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_16",
        type="money",
        blank="zero",
    )
    prior_business_credits_used = (
        line_4b
        + (dollars(0) if line_6_code == "184" else line_6b)
        + (dollars(0) if line_7_code == "184" else line_7b)
        + (dollars(0) if line_8_code == "184" else line_8b)
        + (dollars(0) if line_9_code == "184" else line_9b)
        + (dollars(0) if line_16_code in ("172", "197") else line_16b)
        + (dollars(0) if line_17_code in ("172", "197") else line_17b)
        + (dollars(0) if line_18_code in ("172", "197") else line_18b)
    )
    remaining_cap = max(dollars(0), dollars(5000000) - prior_business_credits_used)
    used = max(dollars(0), min(credit_amount, prev_balance, remaining_cap))
    return value(
        used,
        evidence=[source_col, source_cap, inst_b2, inst_col_b, inst_bcl],
    )


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_23",
    type="money",
    mode="calculated",
    provides="tax_balance_after_carryover_credit_line_19",
)
def tax_balance_after_carryover_credit_line_19(context):
    source_col = embedded("(c) Tax balance that may be offset by credits")
    source_native = embedded("Line 19 . Column C. Tax balance that may be offset by credits.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_c = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(c) Figure the amount of tax remaining to be oﬀset by other credits by subtracting the amount in column (b) from\n\nthe balance in column (c) of the previous line.",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_22",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_17",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_used is None or prev_balance is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_c])
    remaining = max(dollars(0), prev_balance - credit_used)
    return value(remaining, evidence=[source_col, source_native, inst_b2, inst_col_c])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_24",
    type="money",
    mode="calculated",
    provides="net_tax_carryover_credit_line_19_carryover",
)
def net_tax_carryover_credit_line_19_carryover(context):
    source_col = embedded("(d) Credit carryover")
    source_native = embedded("Line 19 . Column D. Credit carryover.")
    inst_b2 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0029",
        "Line 16 through Line 19 – Follow the Credit Table Instructions to ﬁnd out in which section to claim your credit. Then\ncomplete column (a) through column (d) for each credit in each section before going to the next section.",
    )
    inst_col_d = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0033",
        "(d) Enter the amount of credit carryover available to use in future years by subtracting the amount in column (b)\nand any business credit amount elected to be refundable, in future years, on form FTB 3870, if applicable, from\nthe amount in column (a).",
    )
    inst_ftb_3870 = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0006",
        "For each taxable year of the limitation, taxpayers may make an irrevocable election to receive an annual refundable\ncredit amount, in future tax years, for business credits disallowed due to the $5,000,000 limitation. The election must\nbe made annually by completing form FTB 3870, Election for Refundable Credit, and attaching it to an original, timely\nﬁled tax return.",
    )
    credit_code = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_19",
        type="text",
    )
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_21",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_22",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_17",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    if line_18c is not None:
        prev_balance = line_18c
    elif line_17c is not None:
        prev_balance = line_17c
    elif line_16c is not None:
        prev_balance = line_16c
    elif line_15c is not None:
        prev_balance = line_15c
    elif line_14c is not None:
        prev_balance = line_14c
    elif line_13c is not None:
        prev_balance = line_13c
    elif line_12c is not None:
        prev_balance = line_12c
    else:
        prev_balance = line_11c
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_col, source_native, inst_b2, inst_col_d])
    uncapped_used = (
        max(dollars(0), min(credit_amount, prev_balance))
        if prev_balance is not None
        else credit_used
    )
    if credit_code not in ("172", "197") and credit_used < uncapped_used:
        elected_refundable = election(
            context,
            "net_tax_carryover_credit_line_19_elect_refundable_ftb_3870",
            label="Elect to make disallowed line 19 business credit refundable on form FTB 3870?",
            description="Did you elect on form FTB 3870, Election for Refundable Credit, to receive an annual refundable credit in future years for any portion of the line 19 business credit disallowed by the $5,000,000 limitation?",
        )
        refundable_amount = dollars(0)
        if elected_refundable:
            entered_refundable = fact(
                context,
                "net_tax_carryover_credit_line_19_refundable_amount_ftb_3870",
                type="money",
                label="Line 19 business credit amount elected refundable on form FTB 3870",
                description="Amount of the line 19 business credit disallowed due to the $5,000,000 limitation that you elected to be refundable in future years on form FTB 3870",
            )
            if entered_refundable is not None:
                refundable_amount = max(dollars(0), entered_refundable)
        carryover = max(dollars(0), credit_amount - credit_used - refundable_amount)
        return value(
            carryover,
            evidence=[source_col, source_native, inst_b2, inst_col_d, inst_ftb_3870],
        )
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_col, source_native, inst_b2, inst_col_d])

@field_rule(target="ca.source_documents.2025_540_p.page_4.field_25", type="money", mode="copied")
def other_state_tax_credit_amount(context):
    credit = semantic_value(context, "schedule_s.part_2.other_state_tax_credit", type="money")
    source = embedded("Other state tax credit")
    col = embedded("Section B3 . Line 20 . Code: 187, Other state tax credit. Column A. Credit amount.")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0030",
        "Line 20 – If you have Other State Tax Credit, complete column (a) through column (c). Get California Schedule S,\nOther State Tax Credit, for more information.",
    )
    if credit is None or credit <= dollars(0):
        return no_value(evidence=[source, col, inst])
    return value(credit, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_26", type="money", mode="calculated",
            provides="other_state_tax_credit_used")
def other_state_tax_credit_used(context):
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_25", type="money")
    line_19c = field(context, "ca.source_documents.2025_540_p.page_4.field_23", type="money")
    line_18c = field(context, "ca.source_documents.2025_540_p.page_4.field_17", type="money")
    line_17c = field(context, "ca.source_documents.2025_540_p.page_4.field_11", type="money")
    line_16c = field(context, "ca.source_documents.2025_540_p.page_4.field_5", type="money")
    line_15c = field(context, "ca.source_documents.2025_540_p.page_3.field_41", type="money")
    line_14c = field(context, "ca.source_documents.2025_540_p.page_3.field_38", type="money")
    line_13c = field(context, "ca.source_documents.2025_540_p.page_3.field_35", type="money")
    line_12c = field(context, "ca.source_documents.2025_540_p.page_3.field_32", type="money")
    line_11c = field(context, "ca.source_documents.2025_540_p.page_3.field_29", type="money")
    source = embedded("20 Code: 187 Other state tax credit")
    col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0030",
        "Line 20 – If you have Other State Tax Credit, complete column (a) through column (c).",
    )
    prev_balance = line_11c
    for candidate in (line_12c, line_13c, line_14c, line_15c, line_16c, line_17c, line_18c, line_19c):
        if candidate is not None:
            prev_balance = candidate
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    used = max(dollars(0), min(credit_amount, prev_balance))
    return value(used, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_27", type="money", mode="calculated",
            provides="tax_balance_after_other_state_tax_credit")
def tax_balance_after_other_state_tax_credit(context):
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_25", type="money")
    credit_used = field(context, "ca.source_documents.2025_540_p.page_4.field_26", type="money")
    line_19c = field(context, "ca.source_documents.2025_540_p.page_4.field_23", type="money")
    line_18c = field(context, "ca.source_documents.2025_540_p.page_4.field_17", type="money")
    line_17c = field(context, "ca.source_documents.2025_540_p.page_4.field_11", type="money")
    line_16c = field(context, "ca.source_documents.2025_540_p.page_4.field_5", type="money")
    line_15c = field(context, "ca.source_documents.2025_540_p.page_3.field_41", type="money")
    line_14c = field(context, "ca.source_documents.2025_540_p.page_3.field_38", type="money")
    line_13c = field(context, "ca.source_documents.2025_540_p.page_3.field_35", type="money")
    line_12c = field(context, "ca.source_documents.2025_540_p.page_3.field_32", type="money")
    line_11c = field(context, "ca.source_documents.2025_540_p.page_3.field_29", type="money")
    source = embedded("20 Code: 187 Other state tax credit")
    col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0030",
        "Line 20 – If you have Other State Tax Credit, complete column (a) through column (c).",
    )
    prev_balance = line_11c
    for candidate in (line_12c, line_13c, line_14c, line_15c, line_16c, line_17c, line_18c, line_19c):
        if candidate is not None:
            prev_balance = candidate
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    return value(max(dollars(0), prev_balance - credit_used), evidence=[source, col, inst])

@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_28",
    type="money",
    mode="copied",
)
def pass_through_entity_elective_tax_credit_amount(context):
    credit = semantic_value(context, "total_available_credit", type="money")
    source = embedded("21 Code: 242 Pass-through entity elective tax credit")
    col = embedded("(a) Credit amount")
    if credit is None or credit <= dollars(0):
        return no_value(evidence=[source, col])
    return value(credit, evidence=[source, col])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_29",
    type="money",
    mode="calculated",
    provides="pass_through_entity_elective_tax_credit_used",
)
def pass_through_entity_elective_tax_credit_used(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_28",
        type="money",
    )
    line_20c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_27",
        type="money",
    )
    line_19c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_23",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_17",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("21 Code: 242 Pass-through entity elective tax credit")
    source_col = embedded("(b)* Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0031",
        "Line 21 – If you have pass-through entity elective tax credit, complete column (a) through column (d). Get form FTB\n3804-CR, for more information.",
    )
    prev_balance = (
        line_20c
        if line_20c is not None
        else (
            line_19c
            if line_19c is not None
            else (
                line_18c
                if line_18c is not None
                else (
                    line_17c
                    if line_17c is not None
                    else (
                        line_16c
                        if line_16c is not None
                        else (
                            line_15c
                            if line_15c is not None
                            else (
                                line_14c
                                if line_14c is not None
                                else (
                                    line_13c
                                    if line_13c is not None
                                    else (line_12c if line_12c is not None else line_11c)
                                )
                            )
                        )
                    )
                )
            )
        )
    )
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    capped_credit = credit_amount
    has_smllc = fact(
        context,
        "pte_credit_includes_disregarded_smllc",
        type="boolean",
        label="Does your PTE elective tax credit include credit from a disregarded SMLLC?",
    )
    if has_smllc:
        smllc_cr = fact(context, "pte_credit_from_disregarded_smllc", type="money", label="PTE elective tax credit from disregarded SMLLC")
        reg_with = fact(context, "regular_tax_with_disregarded_smllc_income", type="money", label="Regular tax with disregarded SMLLC income")
        reg_without = fact(context, "regular_tax_without_disregarded_smllc_income", type="money", label="Regular tax without disregarded SMLLC income")
        if smllc_cr is not None and reg_with is not None and reg_without is not None:
            smllc_limit = max(dollars(0), reg_with - reg_without)
            non_smllc = max(dollars(0), credit_amount - smllc_cr)
            capped_credit = non_smllc + min(smllc_cr, smllc_limit)
    credit_used = max(dollars(0), min(capped_credit, prev_balance))
    return value(credit_used, evidence=[source_code, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_30",
    type="money",
    mode="calculated",
    provides="tax_balance_after_pass_through_entity_elective_tax_credit",
)
def tax_balance_after_pass_through_entity_elective_tax_credit(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_28",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_29",
        type="money",
    )
    line_20c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_27",
        type="money",
    )
    line_19c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_23",
        type="money",
    )
    line_18c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_17",
        type="money",
    )
    line_17c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_11",
        type="money",
    )
    line_16c = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_5",
        type="money",
    )
    line_15c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_41",
        type="money",
    )
    line_14c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_38",
        type="money",
    )
    line_13c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_35",
        type="money",
    )
    line_12c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_32",
        type="money",
    )
    line_11c = field(
        context,
        "ca.source_documents.2025_540_p.page_3.field_29",
        type="money",
    )
    source_code = embedded("21 Code: 242 Pass-through entity elective tax credit")
    source_col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0031",
        "Line 21 – If you have pass-through entity elective tax credit, complete column (a) through column (d). Get form FTB\n3804-CR, for more information.",
    )
    prev_balance = (
        line_20c
        if line_20c is not None
        else (
            line_19c
            if line_19c is not None
            else (
                line_18c
                if line_18c is not None
                else (
                    line_17c
                    if line_17c is not None
                    else (
                        line_16c
                        if line_16c is not None
                        else (
                            line_15c
                            if line_15c is not None
                            else (
                                line_14c
                                if line_14c is not None
                                else (
                                    line_13c
                                    if line_13c is not None
                                    else (line_12c if line_12c is not None else line_11c)
                                )
                            )
                        )
                    )
                )
            )
        )
    )
    if credit_amount is None or credit_used is None or prev_balance is None:
        return no_value(evidence=[source_code, source_col, inst])
    rem_balance = max(dollars(0), prev_balance - credit_used)
    return value(rem_balance, evidence=[source_code, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_31",
    type="money",
    mode="calculated",
    provides="pass_through_entity_elective_tax_credit_carryover",
)
def pass_through_entity_elective_tax_credit_carryover(context):
    credit_amount = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_28",
        type="money",
    )
    credit_used = field(
        context,
        "ca.source_documents.2025_540_p.page_4.field_29",
        type="money",
    )
    source_code = embedded("21 Code: 242 Pass-through entity elective tax credit")
    source_col = embedded("(d) Credit carryover")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0031",
        "Line 21 – If you have pass-through entity elective tax credit, complete column (a) through column (d). Get form FTB\n3804-CR, for more information.",
    )
    if credit_amount is None or credit_used is None:
        return no_value(evidence=[source_code, source_col, inst])
    carryover = max(dollars(0), credit_amount - credit_used)
    return value(carryover, evidence=[source_code, source_col, inst])


@field_rule(
    target="ca.source_documents.2025_540_p.page_4.field_32",
    type="money",
    mode="copied",
)
def alternative_minimum_tax_part_iii_section_c(context):
    amt = field(
        context,
        "ca.source_documents.2025_540_p.page_2.field_9",
        type="money",
    )
    source = embedded("22 Enter your alternative minimum tax from Side 2, Part II, line 26.")
    col = embedded("(c) Tax balance that may be offset by credits")
    if amt is None:
        return no_value(evidence=[source, col])
    return value(amt, evidence=[source, col])

@field_rule(target="ca.source_documents.2025_540_p.page_4.field_33", type="money", mode="copied")
def solar_energy_credit_carryover_amount_line_23a(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    col = embedded("(a) Credit amount")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    code_16 = field(context, "ca.source_documents.2025_540_p.page_4.field_1", type="text")
    code_17 = field(context, "ca.source_documents.2025_540_p.page_4.field_7", type="text")
    code_18 = field(context, "ca.source_documents.2025_540_p.page_4.field_13", type="text")
    code_19 = field(context, "ca.source_documents.2025_540_p.page_4.field_19", type="text")
    carry = None
    if code_16 is not None and code_16 == "180":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_6", type="money")
    elif code_17 is not None and code_17 == "180":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_12", type="money")
    elif code_18 is not None and code_18 == "180":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_18", type="money")
    elif code_19 is not None and code_19 == "180":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_24", type="money")
    if carry is None or carry <= dollars(0):
        return no_value(evidence=[source, col, inst])
    return value(carry, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_34", type="money", mode="calculated",
            provides="solar_energy_credit_carryover_used")
def solar_energy_credit_carryover_used_line_23b(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    col = embedded("(b) Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_33", type="money")
    line_22c = field(context, "ca.source_documents.2025_540_p.page_4.field_32", type="money")
    if credit_amount is None or line_22c is None:
        return no_value(evidence=[source, col, inst])
    used = max(dollars(0), min(credit_amount, line_22c))
    return value(used, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_35", type="money", mode="calculated",
            provides="tax_balance_after_solar_energy_credit_carryover")
def tax_balance_after_solar_energy_credit_line_23c(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_33", type="money")
    used = field(context, "ca.source_documents.2025_540_p.page_4.field_34", type="money")
    line_22c = field(context, "ca.source_documents.2025_540_p.page_4.field_32", type="money")
    if credit_amount is None or used is None or line_22c is None:
        return no_value(evidence=[source, col, inst])
    return value(max(dollars(0), line_22c - used), evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_36", type="money", mode="calculated",
            provides="solar_energy_credit_carryover")
def solar_energy_credit_carryover_line_23d(context):
    source = embedded("23 Code: 180 Solar energy credit carryover from Section B2, column (d)")
    col = embedded("(d) Credit carryover")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_33", type="money")
    used = field(context, "ca.source_documents.2025_540_p.page_4.field_34", type="money")
    if credit_amount is None or used is None:
        return no_value(evidence=[source, col, inst])
    return value(max(dollars(0), credit_amount - used), evidence=[source, col, inst])

@field_rule(target="ca.source_documents.2025_540_p.page_4.field_37", type="money", mode="copied")
def commercial_solar_energy_credit_carryover_amount_line_24a(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2, column (d)")
    col = embedded("(a) Credit amount")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    code_16 = field(context, "ca.source_documents.2025_540_p.page_4.field_1", type="text")
    code_17 = field(context, "ca.source_documents.2025_540_p.page_4.field_7", type="text")
    code_18 = field(context, "ca.source_documents.2025_540_p.page_4.field_13", type="text")
    code_19 = field(context, "ca.source_documents.2025_540_p.page_4.field_19", type="text")
    carry = None
    if code_16 is not None and code_16 == "181":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_6", type="money")
    elif code_17 is not None and code_17 == "181":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_12", type="money")
    elif code_18 is not None and code_18 == "181":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_18", type="money")
    elif code_19 is not None and code_19 == "181":
        carry = field(context, "ca.source_documents.2025_540_p.page_4.field_24", type="money")
    if carry is None or carry <= dollars(0):
        return no_value(evidence=[source, col, inst])
    return value(carry, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_38", type="money", mode="calculated",
            provides="commercial_solar_energy_credit_carryover_used")
def commercial_solar_energy_credit_carryover_used_line_24b(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2, column (d)")
    col = embedded("(b) Credit used this year")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_37", type="money")
    line_23c = field(context, "ca.source_documents.2025_540_p.page_4.field_35", type="money")
    line_22c = field(context, "ca.source_documents.2025_540_p.page_4.field_32", type="money")
    prev_balance = line_23c if line_23c is not None else line_22c
    if credit_amount is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    used = max(dollars(0), min(credit_amount, prev_balance))
    return value(used, evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_39", type="money", mode="calculated",
            provides="tax_balance_after_commercial_solar_energy_credit_carryover")
def tax_balance_after_commercial_solar_energy_credit_line_24c(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2, column (d)")
    col = embedded("(c) Tax balance that may be offset by credits")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_37", type="money")
    used = field(context, "ca.source_documents.2025_540_p.page_4.field_38", type="money")
    line_23c = field(context, "ca.source_documents.2025_540_p.page_4.field_35", type="money")
    line_22c = field(context, "ca.source_documents.2025_540_p.page_4.field_32", type="money")
    prev_balance = line_23c if line_23c is not None else line_22c
    if credit_amount is None or used is None or prev_balance is None:
        return no_value(evidence=[source, col, inst])
    return value(max(dollars(0), prev_balance - used), evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_40", type="money", mode="calculated",
            provides="commercial_solar_energy_credit_carryover")
def commercial_solar_energy_credit_carryover_line_24d(context):
    source = embedded("24 Code: 181 Commercial solar energy credit carryover from Section B2, column (d)")
    col = embedded("(d) Credit carryover")
    inst = instruction(
        "ca.source_documents.2025_540_p_instructions.section_0032",
        "Line 23 and Line 24 – If you have any of the credits listed in this section, complete column (a) through column (d) for\neach credit in the order listed.",
    )
    credit_amount = field(context, "ca.source_documents.2025_540_p.page_4.field_37", type="money")
    used = field(context, "ca.source_documents.2025_540_p.page_4.field_38", type="money")
    if credit_amount is None or used is None:
        return no_value(evidence=[source, col, inst])
    return value(max(dollars(0), credit_amount - used), evidence=[source, col, inst])


@field_rule(target="ca.source_documents.2025_540_p.page_4.field_41", type="money", mode="copied")
def adjusted_amt_line_25c(context):
    source = embedded("25 Adjusted AMT. Enter the balance from line 24, column (c) here and on Form 540, line 61.")
    col = embedded("(c) Tax balance that may be offset by credits")
    line_24c = field(context, "ca.source_documents.2025_540_p.page_4.field_39", type="money")
    line_23c = field(context, "ca.source_documents.2025_540_p.page_4.field_35", type="money")
    line_22c = field(context, "ca.source_documents.2025_540_p.page_4.field_32", type="money")
    if line_24c is not None:
        return value(line_24c, evidence=[source, col])
    if line_23c is not None:
        return value(line_23c, evidence=[source, col])
    if line_22c is not None:
        return value(line_22c, evidence=[source, col])
    return no_value(evidence=[source, col])
