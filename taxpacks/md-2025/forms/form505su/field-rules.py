@field_rule(target="md.source_documents.2025_form_505su.page_1.field_1", type="text", mode="user_entry")
def page_1_field_1(context):
    val = fact(context, "taxpayer_first_name", type="text", label="Your First Name")
    if val is None:
        return no_value(evidence=[embedded("First Name")])
    return value(val, evidence=[embedded("First Name")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_2", type="text", mode="user_entry")
def page_1_field_2(context):
    val = fact(context, "taxpayer_middle_initial", type="text", label="MI")
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_3", type="text", mode="user_entry")
def page_1_field_3(context):
    val = fact(context, "taxpayer_last_name", type="text", label="Your Last Name")
    if val is None:
        return no_value(evidence=[embedded("Last Name")])
    return value(val, evidence=[embedded("Last Name")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_4", type="text", mode="user_entry")
def page_1_field_4(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Taxpayer Identification Number")
    if val is None:
        return no_value(evidence=[embedded("Social Security Number")])
    return value(val, evidence=[embedded("Social Security Number")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_5", type="text", mode="user_entry")
def page_1_field_5(context):
    val = fact(context, "spouse_first_name", type="text", label="Spouse's First Name")
    if val is None:
        return no_value(evidence=[embedded("Spouse's First Name")])
    return value(val, evidence=[embedded("Spouse's First Name")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_6", type="text", mode="user_entry")
def page_1_field_6(context):
    val = fact(context, "spouse_middle_initial", type="text", label="Spouse's MI")
    if val is None:
        return no_value(evidence=[embedded("MI")])
    return value(val, evidence=[embedded("MI")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_7", type="text", mode="user_entry")
def page_1_field_7(context):
    val = fact(context, "spouse_last_name", type="text", label="Spouse's Last Name")
    if val is None:
        return no_value(evidence=[embedded("Spouse's Last Name")])
    return value(val, evidence=[embedded("Spouse's Last Name")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_8", type="text", mode="user_entry")
def page_1_field_8(context):
    val = fact(context, "spouse_ssn", type="text", label="Spouse's Social Security Number")
    if val is None:
        return no_value(evidence=[embedded("Spouse's Social Security Number")])
    return value(val, evidence=[embedded("Spouse's Social Security Number")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_9", type="money", mode="user_entry")
def page_1_field_9(context):
    val = fact(
        context,
        "pension_subtraction_firefighters_policemen",
        type="money",
        label="Payments from a pension system to firemen and policemen for job-related injuries or disabilities",
    )
    if val is None:
        return no_value(evidence=[embedded("a. Payments from a pension system to firemen and policemen for job-related injuries or")])
    return value(val, evidence=[embedded("a. Payments from a pension system to firemen and policemen for job-related injuries or")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_10", type="money", mode="user_entry")
def page_1_field_10(context):
    val = fact(
        context,
        "taxable_refunds_credits_offsets_federal",
        type="money",
        label="Amount of refunds of state or local income tax included on line 4 of Form 505",
    )
    if val is None:
        return no_value(evidence=[embedded("c. Amount of refunds of state or local income tax included on line 4 of Form 505. . . . . . . . c.")])
    return value(val, evidence=[embedded("c. Amount of refunds of state or local income tax included on line 4 of Form 505. . . . . . . . c.")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_11", type="money", mode="user_entry")
def fiduciary_accumulated_income_distributions_subtraction(context):
    val = fact(
        context,
        "fiduciary_accumulated_income_distributions_subtraction",
        type="money",
        label="Distributions of accumulated income by a fiduciary, if income tax has been paid by the fiduciary to the State (but not more than the amount included in your total income)",
    )
    if val is None:
        return no_value(evidence=[embedded("fiduciary to the State (but not more than the amount included in your total income). . . . . . . . . d.")])
    return value(val, evidence=[embedded("fiduciary to the State (but not more than the amount included in your total income). . . . . . . . . d.")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_12", type="money", mode="user_entry")
def maryland_bonds_sale_profit_subtraction(context):
    val = fact(
        context,
        "maryland_bonds_sale_profit_subtraction",
        type="money",
        label="Profit (without regard to losses) from the sale or exchange of bonds issued by the State or local governments of Maryland",
    )
    if val is None:
        return no_value(evidence=[embedded("local governments of Maryland . . . . . . . . . . . . . . . . . . . . . . . . . e.")])
    return value(val, evidence=[embedded("local governments of Maryland . . . . . . . . . . . . . . . . . . . . . . . . . e.")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_13", type="money", mode="user_entry")
def official_vehicle_taxable_income_subtraction(context):
    val = fact(
        context,
        "official_vehicle_taxable_income_subtraction",
        type="money",
        label="Amount added to taxable income for the use of an official vehicle by a member of a state, county or local police or fire department. The amount is listed separately on your W-2.",
    )
    if val is None:
        return no_value(evidence=[embedded("county or local police or fire department. The amount is listed separately on your W-2. . . . . j.")])
    return value(val, evidence=[embedded("county or local police or fire department. The amount is listed separately on your W-2. . . . . j.")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_14", type="money", mode="user_entry")
def length_of_service_award_program_payment_subtraction(context):
    val = fact(
        context,
        "length_of_service_award_program_payment_subtraction",
        type="money",
        label="Payment received under a fire, rescue, or ambulance personnel length of service award program that is funded by any county or municipal corporation of the State",
    )
    if val is None:
        return no_value(evidence=[embedded("program that is funded by any county or municipal corporation of the State. . . . . . . . . n.")])
    return value(val, evidence=[embedded("program that is funded by any county or municipal corporation of the State. . . . . . . . . n.")])

@field_rule(target="md.source_documents.2025_form_505su.page_1.field_15", type="money", mode="user_entry")
def subtractions_us_obligations(context):
    val = fact(
        context,
        "us_government_obligations_income_subtraction",
        type="money",
        label="Amount of interest on U.S. obligations; capital gains from the sale or exchange of U.S. obligations; dividends from mutual funds that invest in U.S. obligations",
    )
    if val is None:
        return no_value(evidence=[embedded("obligations; dividends from mutual funds that invest in U.S. obligations. . . . . . . . . . r.")])
    return value(val, evidence=[embedded("obligations; dividends from mutual funds that invest in U.S. obligations. . . . . . . . . . r.")])

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_16",
    type="money",
    mode="user_entry",
)
def subtractions_dependent_child_interest_dividends(context):
    val = fact(
        context,
        "dependent_child_investment_income_subtraction",
        type="money",
        label="Amount of interest and dividend income (including capital gain distributions) of a dependent child that is included in the parent's federal gross income under the Internal Revenue Code Section 1(g)(7)",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("Section 1(g)(7). . . . . . . . . . . . . . . . . . . . . . . . . s.")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("Section 1(g)(7). . . . . . . . . . . . . . . . . . . . . . . . . s.")
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_17",
    type="money",
    mode="user_entry",
)
def taxable_social_security_railroad_benefits(context):
    val = fact(
        context,
        "taxable_social_security_railroad_benefits",
        type="money",
        label="Social Security, Tier I, Tier II and/or supplemental Railroad Retirement benefits included in your federal adjusted gross income",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("your federal adjusted gross income. . . . . . . . . . . . . . . . . t.")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("your federal adjusted gross income. . . . . . . . . . . . . . . . . t.")
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_18",
    type="money",
    mode="user_entry",
)
def military_retirement_income_subtraction(context):
    val = fact(
        context,
        "military_retirement_income_subtraction",
        type="money",
        label="Military Retirement Income",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("retirement income received in the taxable year.. . . . . . . . . . . . . . . . . . . u.")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("retirement income received in the taxable year.. . . . . . . . . . . . . . . . . . . u.")
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_19",
    type="money",
    mode="calculated",
    provides="subtractions.two_earner_married_subtraction",
)
def two_earner_married_subtraction(context):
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
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    source = embedded("if both spouses have income subject to Maryland tax and file a joint return. . . . . . . . . w.")
    cap_quote = embedded("w. Lesser of $1,200 or the income subject to Maryland tax of the spouse with the lower income")
    if status != "married_filing_jointly":
        return no_value(evidence=[source])
    lower_income = fact(
        context,
        "spouse_lower_income_subject_to_maryland_tax",
        type="money",
        label="Income subject to Maryland tax of the spouse with the lower income",
    )
    if lower_income is None or lower_income <= dollars(0):
        return no_value(evidence=[source])
    limit = dollars(1200)
    return value(min(limit, lower_income), evidence=[cap_quote, source])

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_20",
    type="money",
    mode="user_entry",
)
def holocaust_victim_reparation_income_subtraction(context):
    val = fact(
        context,
        "holocaust_victim_reparation_income_subtraction",
        type="money",
        label="Any income that is related to tangible or intangible property that was seized, misappropriated or lost as a result of the actions or policies of Nazi Germany towards a Holocaust victim",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded("or lost as a result of the actions or policies of Nazi Germany towards a Holocaust victim . . . . y.")
            ]
        )
    return value(
        val,
        evidence=[
            embedded("or lost as a result of the actions or policies of Nazi Germany towards a Holocaust victim . . . . y.")
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_21",
    type="money",
    mode="user_entry",
)
def law_enforcement_firefighter_death_benefit_subtraction(context):
    val = fact(
        context,
        "law_enforcement_firefighter_death_benefit_subtraction",
        type="money",
        label="Payments from a pension system, or a death benefit required by a Maryland municipal or county collective bargaining agreement, to the surviving spouse or other beneficiary of a law enforcement officer or firefighter whose death arises out of or in the course of their employment",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "officer or firefighter whose death arises out of or in the course of their employment. . . . . . . . .aa."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "officer or firefighter whose death arises out of or in the course of their employment. . . . . . . . .aa."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_22",
    type="money",
    mode="copied",
)
def depreciation_deductions_difference(context):
    ev = [embedded("500DM. See Technical Bulletin 38. . . . . . . . . . . . . . . . . bb.")]
    val = semantic_value(context, "depreciation_deductions_difference", type="money")
    if val is None or val >= dollars(0):
        return no_value(evidence=ev)
    return value(abs(val), evidence=ev)

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_23",
    type="money",
    mode="copied",
)
def nol_deductions_difference(context):
    ev = [embedded("Maryland taxable income without regard to federal provisions. Complete and attach Form 500DM.. . cc.")]
    val = semantic_value(context, "nol_deductions_difference", type="money")
    if val is None or val >= dollars(0):
        return no_value(evidence=ev)
    return value(abs(val), evidence=ev)

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_24",
    type="money",
    mode="copied",
)
def discharge_of_business_indebtedness_difference(context):
    ev = [embedded("of a debt instrument. Complete and attach Form 500DM. See Technical Bulletin 38. . . . cd.")]
    val = semantic_value(
        context, "discharge_of_business_indebtedness_difference", type="money"
    )
    if val is None or val >= dollars(0):
        return no_value(evidence=ev)
    return value(abs(val), evidence=ev)

@field_rule(
    target="md.source_documents.2025_form_505su.page_1.field_25",
    type="money",
    mode="copied",
)
def expensing_domestic_re_difference(context):
    ev = [embedded("See Technical Bulletin 38. . . . . . . . . . . . . . . . . . . . . . da.")]
    val = semantic_value(context, "expensing_domestic_re_difference", type="money")
    if val is None or val >= dollars(0):
        return no_value(evidence=ev)
    return value(abs(val), evidence=ev)

@field_rule(target='md.source_documents.2025_form_505su.page_2.field_1', type='text', mode='copied')
def page_2_field_1_taxpayer_ssn(context):
    val = fact(context, 'taxpayer_ssn', type='text', label='Taxpayer Identification Number')
    if val is None:
        return no_value(evidence=[embedded('SSN')])
    return value(val, evidence=[embedded('SSN')])

@field_rule(target='md.source_documents.2025_form_505su.page_2.field_2', type='text', mode='copied')
def page_2_field_2_taxpayer_name(context):
    val = fact(context, 'taxpayer_name', type='text', label='Name of taxpayer(s)')
    if val is None:
        return no_value(evidence=[embedded('NAME')])
    return value(val, evidence=[embedded('NAME')])

@field_rule(target='md.source_documents.2025_form_505su.page_2.field_3', type='money', mode='user_entry')
def income_derived_within_arts_and_entertainment_districts(context):
    val = fact(context, 'form_502ae.subtraction_amount', type='money', label='Amount of subtraction claimed for income derived within arts and entertainment district(s)')
    ev = [embedded('dd. Income derived within arts and entertainment district(s) by a qualifying residing artist.'), embedded('Complete and attach Form 502AE. . . . . . . . . . . . . . . . . . . . . . dd.')]
    if val is None:
        return no_value(evidence=[embedded('dd. Income derived within arts and entertainment district(s) by a qualifying residing artist.'), embedded('Complete and attach Form 502AE. . . . . . . . . . . . . . . . . . . . . . dd.')])
    return value(val, evidence=[embedded('dd. Income derived within arts and entertainment district(s) by a qualifying residing artist.'), embedded('Complete and attach Form 502AE. . . . . . . . . . . . . . . . . . . . . . dd.')])

@field_rule(target='md.source_documents.2025_form_505su.page_2.field_4', type='money', mode='copied')
def page_2_field_4_original_issue_discounts_difference(context):
    val = semantic_value(context, 'original_issue_discounts_difference', type='money')
    ev = [embedded('de. Net subtraction modification to Maryland taxable income resulting from the federal deferral of'), embedded('deduction for original issue discounts. Note: This is a reporting change. Complete and attach'), embedded('Form 500DM. See Technical Bulletin 38.. . . . . . . . . . . . . . . . . . . . . de.')]
    if val is None or val >= dollars(0):
        return no_value(evidence=ev)
    return value(abs(val), evidence=ev)

@field_rule(target='md.source_documents.2025_form_505su.page_2.field_5', type='money', mode='user_entry')
def page_2_field_5_decoupling_other_items_subtraction(context):
    val = fact(context, 'decoupling_other_items_subtraction', type='money', label='Net subtraction modification from other items affected by decoupling not reported elsewhere. Complete and attach Form 500DM. See Technical Bulletin 38')
    ev = [embedded('dm. Net subtraction modification from other items affected by decoupling not reported elsewhere.'), embedded('Complete and attach Form 500DM . . . . . . . . . . . . . . . . . . . . . dm.')]
    if val is None:
        return no_value(evidence=[embedded('dm. Net subtraction modification from other items affected by decoupling not reported elsewhere.'), embedded('Complete and attach Form 500DM . . . . . . . . . . . . . . . . . . . . . dm.')])
    return value(val, evidence=[embedded('dm. Net subtraction modification from other items affected by decoupling not reported elsewhere.'), embedded('Complete and attach Form 500DM . . . . . . . . . . . . . . . . . . . . . dm.')])

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_6",
    type="money",
    mode="user_entry",
)
def solar_energy_grant_subtraction(context):
    val = fact(
        context,
        "solar_energy_grant_subtraction",
        type="money",
        label="Amount received as a grant under the Solar Energy Grant Program administered by the Maryland Energy Administration but not more than the amount included in your total income.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Maryland Energy Administration but not more than the amount included in your total income. . ee."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Maryland Energy Administration but not more than the amount included in your total income. . ee."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_7",
    type="money",
    mode="user_entry",
)
def military_spouse_earned_income_subtraction(context):
    val = fact(
        context,
        "subtractions.military_spouse_earned_income",
        type="money",
        label="Amount of income for services performed in Maryland by the civilian spouse of a member of the armed forces",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "armed forces . . . . . . . . . . . . . . . . . . . . . . . . . gg."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "armed forces . . . . . . . . . . . . . . . . . . . . . . . . . gg."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_8",
    type="money",
    mode="calculated",
    provides="subtractions.exemption_phase_out_us_obligations",
)
def exemption_phase_out_us_obligations(context):
    form_ev = embedded(
        "in your adjusted gross income. . . . . . . . . . . . . . . . . . . . . . . . . hh."
    )
    thresh_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0006",
        "income exceeds $100,000 ($150,000 if filing joint, head\nof household, or qualifying surviving spouse)",
    )
    line_r = field(
        context,
        "md.source_documents.2025_form_505su.page_1.field_15",
        type="money",
        blank="zero",
    )
    if line_r <= dollars(0):
        return no_value(evidence=[form_ev, thresh_ev])

    fagi = semantic_value(context, "adjusted_gross_income_federal", type="money")
    if fagi is None:
        return no_value(evidence=[form_ev, thresh_ev])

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
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )

    if status in (
        "married_filing_jointly",
        "head_of_household",
        "qualifying_surviving_spouse",
    ):
        threshold = dollars(150000)
    else:
        threshold = dollars(100000)

    if fagi <= threshold:
        return no_value(evidence=[form_ev, thresh_ev])

    ws_ev_1 = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0007",
        "Line 1: Enter the exemption amount to be\nreported on Line 28 of Form 505,\nusing the chart in Instruction 10",
    )
    line_1 = semantic_value(context, "total_exemption_amount", type="money")
    if line_1 is None:
        return no_value(evidence=[form_ev, ws_ev_1])

    line_2 = fagi
    line_3 = line_r
    line_4 = line_2 - line_3

    ws_ev_5 = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0007",
        "Line 5: Recalculate your exemption\namount using the chart in\nInstruction 10 using the income\nfrom Line 4.",
    )
    line_5 = fact(
        context,
        "recalculated_exemption_amount_us_obligations",
        type="money",
        label="Recalculated exemption amount using chart in Instruction 10",
        description="Recalculate your exemption amount using the chart in Instruction 10 of the Maryland Nonresident Tax Booklet using the income from Line 4 of Worksheet 13A. Remember to add your $1,000 exemptions for age and blindness, if applicable.",
    )
    if line_5 is None:
        return no_value(evidence=[form_ev, ws_ev_5])

    ws_ev_6 = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0007",
        "Line 6: Subtract the exemption amount\ncalculated in Line 1 from the\nexemption amount calculated in\nLine 5.",
    )
    diff = line_5 - line_1
    if diff <= dollars(0):
        return no_value(evidence=[form_ev, ws_ev_6])

    ws_ev_sub = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0007",
        "If the amount is greater than zero (0), enter this amount\nas a subtraction on Line hh of Form 505SU.",
    )
    return value(diff, evidence=[form_ev, ws_ev_6, ws_ev_sub])

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_9",
    type="money",
    mode="user_entry",
)
def build_america_bond_interest_subtraction(context):
    val = fact(
        context,
        "build_america_bond_interest_subtraction",
        type="money",
        label="Interest income from Build America Bonds. See Administrative Release 13.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "ii. Interest income from Build America Bonds. See Administrative Release 13. . . . . . . . . ii."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "ii. Interest income from Build America Bonds. See Administrative Release 13. . . . . . . . . ii."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_10",
    type="money",
    mode="user_entry",
)
def mdot_acquisition_principal_residence_gain_subtraction(context):
    val = fact(
        context,
        "mdot_acquisition_principal_residence_gain_subtraction",
        type="money",
        label="Gain resulting from a payment from the Maryland Department of Transportation as a result of the acquisition of a portion of the property on which your principal residence is located.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "of the acquisition of a portion of the property on which your principal residence is located. . . jj."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "of the acquisition of a portion of the property on which your principal residence is located. . . jj."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_11",
    type="money",
    mode="user_entry",
)
def claimant_unlawful_discrimination_noneconomic_damages_subtraction(context):
    val = fact(
        context,
        "claimant_unlawful_discrimination_noneconomic_damages_subtraction",
        type="money",
        label="Amount received by a claimant for noneconomic damages as a result of a claim of unlawful discrimination.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "discrimination. . . . . . . . . . . . . . . . . . . . . . . . mm."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "discrimination. . . . . . . . . . . . . . . . . . . . . . . . mm."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_12",
    type="money",
    mode="user_entry",
)
def discharged_student_loan_indebtedness_subtraction(context):
    val = fact(
        context,
        "discharged_student_loan_indebtedness_subtraction",
        type="money",
        label="Amount of student loan indebtedness discharged. Attach notice.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "nn. Amount of student loan indebtedness discharged. Attach notice. . . . . . . . . . . . nn."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "nn. Amount of student loan indebtedness discharged. Attach notice. . . . . . . . . . . . nn."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_13",
    type="money",
    mode="user_entry",
)
def olympic_medal_prize_money_subtraction(context):
    val = fact(
        context,
        "olympic_medal_prize_money_subtraction",
        type="money",
        label="The value of any medal given by the International Olympic Committee, the International Paralympic Committee, the Special Olympics International Committee, or the International Committee of Sports for the Deaf AND any prize money or honoraria received from the United States Olympic Committee from a performance at the Olympic Games, the Paralympic Games, the Special Olympic Games, or the Deaflympic Games",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "the Special Olympic Games, or the Deaflympic Games . . . . . . . . . . . . . . . . oo."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "the Special Olympic Games, or the Deaflympic Games . . . . . . . . . . . . . . . . oo."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_14",
    type="money",
    mode="calculated",
    provides="subtractions.qualified_principal_residence_indebtedness",
)
def qualified_principal_residence_indebtedness_subtraction(context):
    form_ev = embedded(
        "that was allowable as an exclusion under the Mortgage Forgiveness Debt Relief Act of 2007, as\namended. . . . . . . . . . . . . . . . . . . . . . . . . . qq."
    )
    inst_ev = instruction(
        "md.source_documents.2025_nonresident_booklet.section_0008",
        "The subtraction may not\nexceed $100,000 for taxpayers who file single or married\nfiling separately, and may not exceed $200,000 for married\nfiling joint, head of household, or qualifying surviving\nspouse).",
    )
    amt = fact(
        context,
        "qualified_principal_residence_indebtedness_subtraction",
        type="money",
        label="Amount of qualified principal residence indebtedness included in federal adjusted gross income that was allowable as an exclusion under the Mortgage Forgiveness Debt Relief Act of 2007, as amended",
    )
    if amt is None or amt <= dollars(0):
        return no_value(evidence=[form_ev, inst_ev])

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
            "dependent_taxpayer": "Dependent taxpayer",
        },
    )
    if status in (
        "married_filing_jointly",
        "head_of_household",
        "qualifying_surviving_spouse",
    ):
        limit = dollars(200000)
    else:
        limit = dollars(100000)

    return value(min(amt, limit), evidence=[form_ev, inst_ev])

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_15",
    type="money",
    mode="user_entry",
)
def perpetual_conservation_easement_compensation_subtraction(context):
    val = fact(
        context,
        "perpetual_conservation_easement_compensation_subtraction",
        type="money",
        label="Up to $50,000 of compensation received by an individual during the taxable year in exchange for the sale of a perpetual conservation easement on real property located in Maryland",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "for the sale of a perpetual conservation easement on real property located in Maryland. . . . rr."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "for the sale of a perpetual conservation easement on real property located in Maryland. . . . rr."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_16",
    type="money",
    mode="user_entry",
)
def able_account_distribution_subtraction(context):
    val = fact(
        context,
        "able_account_distribution_subtraction",
        type="money",
        label="Amount of a distribution to a designated beneficiary from a Maryland ABLE account, unless it is a refund or non-qualified distribution.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "is a refund or non-qualified distribution. . . . . . . . . . . . . . . . . . . . . xc."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "is a refund or non-qualified distribution. . . . . . . . . . . . . . . . . . . . . xc."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_17",
    type="money",
    mode="user_entry",
)
def state_contribution_investment_account_subtraction(context):
    val = fact(
        context,
        "state_contribution_investment_account_subtraction",
        type="money",
        label="An amount included in federal adjusted gross income contributed by the State into an investment account under §18-19A-04.1 of the Education Article during the taxable year.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "investment account under §18-19A-04.1 of the Education Article during the taxable year. . . . . .xe."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "investment account under §18-19A-04.1 of the Education Article during the taxable year. . . . . .xe."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_18",
    type="money",
    mode="user_entry",
)
def union_dues_subtraction(context):
    val = fact(
        context,
        "union_dues_subtraction",
        type="money",
        label="Amount of Union Dues (See Instructions.)",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "yc. Amount of Union Dues (See Instructions.). . . . . . . . . . . . . . . . . . . . . yc."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "yc. Amount of Union Dues (See Instructions.). . . . . . . . . . . . . . . . . . . . . yc."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_19",
    type="money",
    mode="user_entry",
)
def francis_scott_key_bridge_collapse_benefit_payment_subtraction(context):
    val = fact(
        context,
        "francis_scott_key_bridge_collapse_benefit_payment_subtraction",
        type="money",
        label="Amount of the benefit payment provided to an individual or the family member of an individual as a result of the individual being injured or killed in the collapse of the Francis Scott Key Bridge.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "a result of the individual being injured or killed in the collapse of the Francis Scott Key Bridge. . . . .yd."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "a result of the individual being injured or killed in the collapse of the Francis Scott Key Bridge. . . . .yd."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_20",
    type="money",
    mode="user_entry",
)
def fallen_workers_scholarship_fund_tuition_assistance_subtraction(context):
    val = fact(
        context,
        "fallen_workers_scholarship_fund_tuition_assistance_subtraction",
        type="money",
        label="Amount of tuition assistance provided to the taxpayer through the Fallen Workers Scholarship Fund.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "ye. Amount of tuition assistance provided to the taxpayer through the Fallen Workers Scholarship Fund..ye."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "ye. Amount of tuition assistance provided to the taxpayer through the Fallen Workers Scholarship Fund..ye."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_21",
    type="money",
    mode="calculated",
    provides="subtractions.part_1_subtotal",
)
def subtractions_part_1_subtotal(context):
    source = embedded(
        "1. Subtotal. Add all lines in Part I and enter the amount here . . . . . . . . . . . . . . 1."
    )
    line_a = field(context, "md.source_documents.2025_form_505su.page_1.field_9", type="money", blank="zero")
    line_c = field(context, "md.source_documents.2025_form_505su.page_1.field_10", type="money", blank="zero")
    line_d = field(context, "md.source_documents.2025_form_505su.page_1.field_11", type="money", blank="zero")
    line_e = field(context, "md.source_documents.2025_form_505su.page_1.field_12", type="money", blank="zero")
    line_j = field(context, "md.source_documents.2025_form_505su.page_1.field_13", type="money", blank="zero")
    line_n = field(context, "md.source_documents.2025_form_505su.page_1.field_14", type="money", blank="zero")
    line_r = field(context, "md.source_documents.2025_form_505su.page_1.field_15", type="money", blank="zero")
    line_s = field(context, "md.source_documents.2025_form_505su.page_1.field_16", type="money", blank="zero")
    line_t = field(context, "md.source_documents.2025_form_505su.page_1.field_17", type="money", blank="zero")
    line_u = field(context, "md.source_documents.2025_form_505su.page_1.field_18", type="money", blank="zero")
    line_w = field(context, "md.source_documents.2025_form_505su.page_1.field_19", type="money", blank="zero")
    line_y = field(context, "md.source_documents.2025_form_505su.page_1.field_20", type="money", blank="zero")
    line_aa = field(context, "md.source_documents.2025_form_505su.page_1.field_21", type="money", blank="zero")
    line_bb = field(context, "md.source_documents.2025_form_505su.page_1.field_22", type="money", blank="zero")
    line_cc = field(context, "md.source_documents.2025_form_505su.page_1.field_23", type="money", blank="zero")
    line_cd = field(context, "md.source_documents.2025_form_505su.page_1.field_24", type="money", blank="zero")
    line_da = field(context, "md.source_documents.2025_form_505su.page_1.field_25", type="money", blank="zero")

    line_dd = field(context, "md.source_documents.2025_form_505su.page_2.field_3", type="money", blank="zero")
    line_de = field(context, "md.source_documents.2025_form_505su.page_2.field_4", type="money", blank="zero")
    line_dm = field(context, "md.source_documents.2025_form_505su.page_2.field_5", type="money", blank="zero")
    line_ee = field(context, "md.source_documents.2025_form_505su.page_2.field_6", type="money", blank="zero")
    line_gg = field(context, "md.source_documents.2025_form_505su.page_2.field_7", type="money", blank="zero")
    line_hh = field(context, "md.source_documents.2025_form_505su.page_2.field_8", type="money", blank="zero")
    line_ii = field(context, "md.source_documents.2025_form_505su.page_2.field_9", type="money", blank="zero")
    line_jj = field(context, "md.source_documents.2025_form_505su.page_2.field_10", type="money", blank="zero")
    line_mm = field(context, "md.source_documents.2025_form_505su.page_2.field_11", type="money", blank="zero")
    line_nn = field(context, "md.source_documents.2025_form_505su.page_2.field_12", type="money", blank="zero")
    line_oo = field(context, "md.source_documents.2025_form_505su.page_2.field_13", type="money", blank="zero")
    line_qq = field(context, "md.source_documents.2025_form_505su.page_2.field_14", type="money", blank="zero")
    line_rr = field(context, "md.source_documents.2025_form_505su.page_2.field_15", type="money", blank="zero")
    line_xc = field(context, "md.source_documents.2025_form_505su.page_2.field_16", type="money", blank="zero")
    line_xe = field(context, "md.source_documents.2025_form_505su.page_2.field_17", type="money", blank="zero")
    line_yc = field(context, "md.source_documents.2025_form_505su.page_2.field_18", type="money", blank="zero")
    line_yd = field(context, "md.source_documents.2025_form_505su.page_2.field_19", type="money", blank="zero")
    line_ye = field(context, "md.source_documents.2025_form_505su.page_2.field_20", type="money", blank="zero")
    line_uu = field(context, "md.source_documents.2025_form_505su.page_2.field_24", type="money", blank="zero")
    line_yf = field(context, "md.source_documents.2025_form_505su.page_2.field_25", type="money", blank="zero")

    total = sum([
        line_a, line_c, line_d, line_e, line_j, line_n, line_r, line_s, line_t,
        line_u, line_w, line_y, line_aa, line_bb, line_cc, line_cd, line_da,
        line_dd, line_de, line_dm, line_ee, line_gg, line_hh, line_ii, line_jj,
        line_mm, line_nn, line_oo, line_qq, line_rr, line_xc, line_xe, line_yc,
        line_yd, line_ye, line_uu, line_yf,
    ])
    if total == dollars(0):
        return no_value(evidence=[source])
    return value(total, evidence=[source])

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_22",
    type="money",
    mode="user_entry",
)
def child_and_dependent_care_expenses(context):
    val = fact(
        context,
        "child_and_dependent_care_expenses",
        type="money",
        label="Child and dependent care expenses",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "f. Child and dependent care expenses. . . . . . . . . . . . . . . . . . . . . . . f."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "f. Child and dependent care expenses. . . . . . . . . . . . . . . . . . . . . . . f."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_23",
    type="money",
    mode="user_entry",
)
def work_opportunity_credit_disallowed_wages_subtraction(context):
    val = fact(
        context,
        "work_opportunity_credit_disallowed_wages_subtraction",
        type="money",
        label="Amount of wages and salaries disallowed as a deduction due to the Work Opportunity Credit allowed under the Internal Revenue Code Section 51.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "allowed under the Internal Revenue Code Section 51 . . . . . . . . . . . . . . . . . g."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "allowed under the Internal Revenue Code Section 51 . . . . . . . . . . . . . . . . . g."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_24",
    type="money",
    mode="user_entry",
)
def racing_facility_redevelopment_gain_income_subtraction(context):
    val = fact(
        context,
        "racing_facility_redevelopment_gain_income_subtraction",
        type="money",
        label="Gain recognized as the result of the sale of property for the redevelopment within Laurel Park, Pimlico Race Course, and/or Bowie Race Course Training Center, and for the amount of income recognized directly or indirectly by the state investment in the sites...",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "recognized directly or indirectly by the state investment in the sites.. . . . . . . . . . . uu."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "recognized directly or indirectly by the state investment in the sites.. . . . . . . . . . . uu."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_2.field_25",
    type="money",
    mode="user_entry",
)
def legislative_energy_relief_refunds_subtraction(context):
    val = fact(
        context,
        "legislative_energy_relief_refunds_subtraction",
        type="money",
        label="Amount of income included in federal adjusted gross income attributable to refunds or credits applied to your electricity bill as “Legislative Energy Relief Refunds.” Do not include any refund amounts that you did not report as income on your federal income tax return.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "amounts that you did not report as income on your federal income tax return.. . . . . . . yf."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "amounts that you did not report as income on your federal income tax return.. . . . . . . yf."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_1",
    type="money",
    mode="user_entry",
)
def blind_reader_expenses_subtraction(context):
    val = fact(
        context,
        "blind_reader_expenses_subtraction",
        type="money",
        label="Expenses up to $5,000 incurred by a blind person for a reader, or up to $1,000 incurred by an employer for a reader for a blind employee",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "employer for a reader for a blind employee . . . . . . . . . . . . . . . . . . . . h."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "employer for a reader for a blind employee . . . . . . . . . . . . . . . . . . . . h."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_2",
    type="money",
    mode="user_entry",
)
def reforestation_timber_expenses_subtraction(context):
    val = fact(
        context,
        "reforestation_timber_expenses_subtraction",
        type="money",
        label="Expenses incurred for reforestation or timber stand improvement of commercial forest land.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Expenses incurred for reforestation or timber stand improvement of commercial forest land. . . i."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Expenses incurred for reforestation or timber stand improvement of commercial forest land. . . i."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_3",
    type="money",
    mode="user_entry",
)
def child_adoption_subtraction(context):
    val = fact(
        context,
        "child_adoption_subtraction",
        type="money",
        label="Up to $12,000 in expenses incurred by parents to adopt a child with special needs through a public or nonprofit adoption agency; up to $10,000 for adoption of a child without special needs",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "or nonprofit adoption agency; up to $10,000 for adoption of a child without special needs . . . k."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "or nonprofit adoption agency; up to $10,000 for adoption of a child without special needs . . . k."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_4",
    type="money",
    mode="user_entry",
)
def enhanced_agricultural_management_equipment_subtraction(context):
    val = fact(
        context,
        "enhanced_agricultural_management_equipment_subtraction",
        type="money",
        label="Purchase and installation costs of certain enhanced agricultural management equipment. Attach a copy of the certification.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "a copy of the certification. . . . . . . . . . . . . . . . . . . . . . . . . . l."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "a copy of the certification. . . . . . . . . . . . . . . . . . . . . . . . . . l."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_5",
    type="money",
    mode="copied",
)
def deductible_artist_contribution(context):
    val = semantic_value(
        context,
        "artwork_contribution_subtraction.subtraction_amount",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Deductible artist's contribution. Complete and attach Form 502AC . . . . . . . . . . m."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Deductible artist's contribution. Complete and attach Form 502AC . . . . . . . . . . m."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_6",
    type="money",
    mode="user_entry",
)
def farm_products_donated_gleaning_subtraction(context):
    val = fact(
        context,
        "farm_products_donated_gleaning_subtraction",
        type="money",
        label="Value of farm products you donated to a gleaning cooperative. Attach a copy of the certification.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "certification. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . o."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "certification. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . o."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_7",
    type="money",
    mode="copied",
)
def unreimbursed_charitable_travel_expenses(context):
    val = semantic_value(
        context,
        "charitable_vehicle_expenses_subtraction",
        type="money",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Unreimbursed charitable travel expenses. Complete and attach Form 502V. . . . . . . . q."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Unreimbursed charitable travel expenses. Complete and attach Form 502V. . . . . . . . q."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_8",
    type="money",
    mode="user_entry",
)
def volunteer_public_safety_personnel_subtraction(context):
    val = fact(
        context,
        "volunteer_public_safety_personnel_subtraction",
        type="money",
        label="The Honorable Louis L. Goldstein Volunteer Police, Fire, Rescue and Emergency Medical Services Personnel Subtraction Modification Program. Attach a copy of the certification.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Personnel Subtraction Modification Program. Attach a copy of the certification. . . . . . va."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Personnel Subtraction Modification Program. Attach a copy of the certification. . . . . . va."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_9",
    type="money",
    mode="user_entry",
)
def prepaid_college_trust_advanced_tuition_payments_subtraction(context):
    val = fact(
        context,
        "prepaid_college_trust_advanced_tuition_payments_subtraction",
        type="money",
        label="Up to $2,500 per contract purchased for advanced tuition payments made to the Maryland Prepaid College Trust. See Administrative Release 32.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Prepaid College Trust. See Administrative Release 32. . . . . . . . . . . . . . . . xa."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Prepaid College Trust. See Administrative Release 32. . . . . . . . . . . . . . . . xa."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_10",
    type="money",
    mode="user_entry",
)
def college_investment_plan_contributions_subtraction(context):
    val = fact(
        context,
        "college_investment_plan_contributions_subtraction",
        type="money",
        label="Up to $2,500 per account contributor per beneficiary of the total of all amounts contributed to investment accounts under the Maryland College Investment Plan",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "investment accounts under the Maryland College Investment Plan . . . . . . . . . . . xb."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "investment accounts under the Maryland College Investment Plan . . . . . . . . . . . xb."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_11",
    type="money",
    mode="user_entry",
)
def able_program_contributions_subtraction(context):
    val = fact(
        context,
        "able_program_contributions_subtraction",
        type="money",
        label="Up to $2,500 per ABLE account contributor per beneficiary of the total of all amounts contributed under the Maryland ABLE Program.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "contributed under the Maryland ABLE Program. . . . . . . . . . . . . . . . . . . xd."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "contributed under the Maryland ABLE Program. . . . . . . . . . . . . . . . . . . xd."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_12",
    type="money",
    mode="user_entry",
)
def elevator_handrails_expenses_subtraction(context):
    val = fact(
        context,
        "elevator_handrails_expenses_subtraction",
        type="money",
        label="Expenses incurred to buy and install handrails in an existing elevator in a qualified healthcare facility or other building in which at least 50% of the space is used for medical purposes.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "facility or other building in which at least 50% of the space is used for medical purposes. . . . z."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "facility or other building in which at least 50% of the space is used for medical purposes. . . . z."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_13",
    type="money",
    mode="user_entry",
)
def nitrogen_removal_technology_sewage_system_subtraction(context):
    val = fact(
        context,
        "nitrogen_removal_technology_sewage_system_subtraction",
        type="money",
        label="Amount of the cost difference between a conventional on-site sewage disposal system and a system that utilizes nitrogen removal technology, for which the Department of Environment's payment assistance program does not cover",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "payment assistance program does not cover . . . . . . . . . . . . . . . . . . . . ff."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "payment assistance program does not cover . . . . . . . . . . . . . . . . . . . . ff."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_14",
    type="money",
    mode="user_entry",
)
def qualified_conservation_program_expenses_subtraction(context):
    val = fact(
        context,
        "qualified_conservation_program_expenses_subtraction",
        type="money",
        label="Qualified conservation program expenses up to $500 for an application approved by the Department of Natural Resources to enter into a Forest Conservation and Management Plan.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Department of Natural Resources to enter into a Forest Conservation and Management Plan. . kk."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Department of Natural Resources to enter into a Forest Conservation and Management Plan. . kk."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_15",
    type="money",
    mode="user_entry",
)
def foreclosure_settlement_payment_subtraction(context):
    val = fact(
        context,
        "foreclosure_settlement_payment_subtraction",
        type="money",
        label="Payment received as a result of a foreclosure settlement negotiated by the Maryland Attorney General.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "General. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ll."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "General. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . ll."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_16",
    type="money",
    mode="user_entry",
)
def foster_parent_unreimbursed_expenses_subtraction(context):
    val = fact(
        context,
        "foster_parent_unreimbursed_expenses_subtraction",
        type="money",
        label="Unreimbursed expenses incurred by a foster parent on behalf of a foster child.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "pp. Unreimbursed expenses incurred by a foster parent on behalf of a foster child. . . . . . . pp."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "pp. Unreimbursed expenses incurred by a foster parent on behalf of a foster child. . . . . . . pp."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_17",
    type="money",
    mode="user_entry",
)
def living_organ_donor_unreimbursed_expenses_subtraction(context):
    val = fact(
        context,
        "living_organ_donor_unreimbursed_expenses_subtraction",
        type="money",
        label="Up to $10,000 of certain qualified unreimbursed expenses paid or incurred attributable to the donation of certain organs for organ transplantation by a living individual",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "donation of certain organs for organ transplantation by a living individual . . . . . . . . . ss."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "donation of certain organs for organ transplantation by a living individual . . . . . . . . . ss."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_18",
    type="money",
    mode="user_entry",
)
def teacher_classroom_supplies_unreimbursed_expenses_subtraction(context):
    val = fact(
        context,
        "teacher_classroom_supplies_unreimbursed_expenses_subtraction",
        type="money",
        label="Up to $250 of certain unreimbursed expenses paid or incurred by a full time K-12 teacher for the purchase of certain classroom supplies.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "teacher for the purchase of certain classroom supplies. . . . . . . . . . . . . . . . tt."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "teacher for the purchase of certain classroom supplies. . . . . . . . . . . . . . . . tt."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_19",
    type="money",
    mode="user_entry",
)
def diaper_hygiene_products_donation_subtraction(context):
    val = fact(
        context,
        "diaper_hygiene_products_donation_subtraction",
        type="money",
        label="Up to $1,000 for donations of certain disposable diapers, certain hygiene products, and certain monetary gifts made by a taxpayer during the taxable year to certain qualified charitable entities. Attach documentation.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Attach documentation. . . . . . . . . . . . . . . . . . . . . xx."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Attach documentation. . . . . . . . . . . . . . . . . . . . . xx."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_20",
    type="money",
    mode="user_entry",
)
def cannabis_business_expenses_subtraction(context):
    val = fact(
        context,
        "cannabis_business_expenses_subtraction",
        type="money",
        label="Ordinary and necessary expenses for State licensed or registered cannabis businesses (See Instructions).",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "(See Instructions). . . . . . . . . . . . . . . . . . . . . . . yb."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "(See Instructions). . . . . . . . . . . . . . . . . . . . . . . yb."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_21",
    type="text",
    mode="user_entry",
)
def cannabis_business_license_or_registration_number(context):
    val = fact(
        context,
        "cannabis_business_license_or_registration_number",
        type="text",
        label="Maryland Cannabis Administration Business License or Registration Number:",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Maryland Cannabis Administration Business License or Registration Number:"
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "Maryland Cannabis Administration Business License or Registration Number:"
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_22",
    type="money",
    mode="calculated",
    provides="subtractions.part_2_subtotal",
)
def subtractions_part_2_subtotal(context):
    source = embedded(
        "Subtotal. Add all lines in Part II and enter the amount here. . . . . . . . . . . . . . 2."
    )
    line_f = field(
        context,
        "md.source_documents.2025_form_505su.page_2.field_22",
        type="money",
        blank="zero",
    )
    line_g = field(
        context,
        "md.source_documents.2025_form_505su.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_h = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_1",
        type="money",
        blank="zero",
    )
    line_i = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_2",
        type="money",
        blank="zero",
    )
    line_k = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_3",
        type="money",
        blank="zero",
    )
    line_l = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_4",
        type="money",
        blank="zero",
    )
    line_m = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_5",
        type="money",
        blank="zero",
    )
    line_o = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_6",
        type="money",
        blank="zero",
    )
    line_q = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_7",
        type="money",
        blank="zero",
    )
    line_va = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_8",
        type="money",
        blank="zero",
    )
    line_xa = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_9",
        type="money",
        blank="zero",
    )
    line_xb = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_10",
        type="money",
        blank="zero",
    )
    line_xd = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_11",
        type="money",
        blank="zero",
    )
    line_z = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_12",
        type="money",
        blank="zero",
    )
    line_ff = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_13",
        type="money",
        blank="zero",
    )
    line_kk = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_14",
        type="money",
        blank="zero",
    )
    line_ll = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_15",
        type="money",
        blank="zero",
    )
    line_pp = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_16",
        type="money",
        blank="zero",
    )
    line_ss = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_17",
        type="money",
        blank="zero",
    )
    line_tt = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_18",
        type="money",
        blank="zero",
    )
    line_xx = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_19",
        type="money",
        blank="zero",
    )
    line_yb = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_20",
        type="money",
        blank="zero",
    )

    total = sum([
        line_f, line_g, line_h, line_i, line_k, line_l, line_m, line_o,
        line_q, line_va, line_xa, line_xb, line_xd, line_z, line_ff,
        line_kk, line_ll, line_pp, line_ss, line_tt, line_xx, line_yb,
    ])
    if total == dollars(0):
        return no_value(evidence=[source])
    return value(total, evidence=[source])

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_23",
    type="money",
    mode="user_entry",
)
def pte_k1_subtractions(context):
    val = fact(
        context,
        "subtractions.pte_k1_subtractions",
        type="money",
        label="Net Maryland subtraction from Maryland Schedule K-1 (510/511) for your share of income from pass-through entities or fiduciaries not attributable to decoupling",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "pass-through entities or fiduciaries not attributable to decoupling . . . . . . . . . . . . b."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "pass-through entities or fiduciaries not attributable to decoupling . . . . . . . . . . . . b."
            )
        ],
    )

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_24",
    type="money",
    mode="calculated",
    provides="subtractions.part_3_subtotal",
)
def subtractions_part_3_subtotal(context):
    source = embedded(
        "Subtotal. Add all lines in Part III and enter the amount here . . . . . . . . . . . . . . 3."
    )
    line_b = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_23",
        type="money",
        blank="zero",
    )
    if line_b == dollars(0):
        return no_value(evidence=[source])
    return value(line_b, evidence=[source])

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_25",
    type="money",
    mode="calculated",
    provides="subtractions.total_subtractions",
)
def subtractions_total(context):
    source = embedded(
        "Total. Add all lines 1, 2, and 3, and enter the amount here and on line 23 of Form 505. . . . . . 4."
    )
    line_1 = field(
        context,
        "md.source_documents.2025_form_505su.page_2.field_21",
        type="money",
        blank="zero",
    )
    line_2 = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_22",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "md.source_documents.2025_form_505su.page_3.field_24",
        type="money",
        blank="zero",
    )
    total = line_1 + line_2 + line_3
    if total == dollars(0):
        return no_value(evidence=[source])
    return value(total, evidence=[source])

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_26",
    type="text",
    mode="copied",
)
def page_3_taxpayer_name(context):
    val = fact(context, "taxpayer_name", type="text", label="Name")
    if val is None:
        val = fact(context, "taxpayer_name", type="text", label="Taxpayer Name")
    if val is None:
        return no_value(evidence=[embedded("NAME")])
    return value(val, evidence=[embedded("NAME")])

@field_rule(
    target="md.source_documents.2025_form_505su.page_3.field_27",
    type="text",
    mode="copied",
)
def page_3_taxpayer_ssn(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security Number",
    )
    if val is None:
        val = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Taxpayer Identification Number",
        )
    if val is None:
        return no_value(evidence=[embedded("SSN")])
    return value(val, evidence=[embedded("SSN")])
