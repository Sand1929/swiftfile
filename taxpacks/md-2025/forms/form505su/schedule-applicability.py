@decision_rule(target="md.form505su", kind="schedule")
def form_505su(context):
    codes_count = 0
    code_1 = fact(
        context,
        "other_subtractions_code_1",
        type="text",
        label="Other (Enter code letter(s) from Instruction 13.).",
    )
    if code_1 is not None and code_1 != "":
        codes_count = codes_count + 1

    code_2 = fact(
        context,
        "other_subtractions_code_2",
        type="text",
        label="Other (Enter code letter(s) from Instruction 13.).",
    )
    if code_2 is not None and code_2 != "":
        codes_count = codes_count + 1

    code_3 = fact(
        context,
        "other_subtractions_code_3",
        type="text",
        label="Other (Enter code letter(s) from Instruction 13.).",
    )
    if code_3 is not None and code_3 != "":
        codes_count = codes_count + 1

    code_4 = fact(
        context,
        "other_subtractions_code_4",
        type="text",
        label="Other (Enter code letter(s) from Instruction 13.).",
    )
    if code_4 is not None and code_4 != "":
        codes_count = codes_count + 1

    other_subtractions_amt = fact(
        context,
        "other_subtractions_amount",
        type="money",
        label="Other (Enter code letter(s) from Instruction 13.).",
    )

    items_count = 0

    sub_a = fact(
        context,
        "pension_subtraction_firefighters_policemen",
        type="money",
        label="Payments from a pension system to fire fighters and policemen for job-related injuries or disabilities (but not more than the amount included in your total income).",
    )
    if sub_a is not None and sub_a > dollars(0):
        items_count = items_count + 1

    sub_c = fact(
        context,
        "subtractions.state_local_tax_refunds",
        type="money",
        label="Amount of refunds of state or local income tax included on line 4 of Form 505",
    )
    if sub_c is not None and sub_c > dollars(0):
        items_count = items_count + 1

    sub_d = fact(
        context,
        "fiduciary_accumulated_income_distributions_subtraction",
        type="money",
        label="Distributions of accumulated income by a fiduciary, if income tax has been paid by the fiduciary to the State (but not more than the amount included in your total income).",
    )
    if sub_d is not None and sub_d > dollars(0):
        items_count = items_count + 1

    sub_e = fact(
        context,
        "maryland_bonds_sale_profit_subtraction",
        type="money",
        label="Profit (without regard to losses) from the sale or exchange of bonds issued by the State or local governments of Maryland.",
    )
    if sub_e is not None and sub_e > dollars(0):
        items_count = items_count + 1

    sub_j = fact(
        context,
        "official_vehicle_taxable_income_subtraction",
        type="money",
        label="The amount added to taxable income for the use of an official vehicle by a member of a state, county or local police or fire department. The amount is listed separately on your W-2.",
    )
    if sub_j is not None and sub_j > dollars(0):
        items_count = items_count + 1

    sub_n = fact(
        context,
        "length_of_service_award_program_payment_subtraction",
        type="money",
        label="Payment received under a fire, rescue, or ambulance personnel length of service award program that is funded by any county or municipal corporation of the State.",
    )
    if sub_n is not None and sub_n > dollars(0):
        items_count = items_count + 1

    sub_r = fact(
        context,
        "us_government_obligations_income_subtraction",
        type="money",
        label="Amount of interest on U.S. obligations; capital gains from the sale or exchange of U.S. obligations; dividends from mutual funds that invest in U.S. obligations",
    )
    if sub_r is not None and sub_r > dollars(0):
        items_count = items_count + 1

    sub_s = fact(
        context,
        "dependent_child_investment_income_subtraction",
        type="money",
        label="Amount of interest and dividend income (including capital gain distributions) of a dependent child that is included in the parent's federal gross income under the Internal Revenue Code Section 1(g)(7)",
    )
    if sub_s is not None and sub_s > dollars(0):
        items_count = items_count + 1

    sub_t = fact(
        context,
        "taxable_social_security_railroad_benefits",
        type="money",
        label="Taxable Social Security and RR benefits (Tier I, II and supplemental) included in Line 1.",
    )
    if sub_t is not None and sub_t > dollars(0):
        items_count = items_count + 1

    sub_u = fact(
        context,
        "military_retirement_income_subtraction",
        type="money",
        label="Military Retirement Income. Individuals at least 55 years of age on the last day of the taxable year may subtract up to $20,000 of military retirement income received in the taxable year. Individuals under the age of 55 on the last day of the taxable year may subtract up to $12,500 of military retirement income received in the taxable year.",
    )
    if sub_u is not None and sub_u > dollars(0):
        items_count = items_count + 1

    spouse_lower = fact(
        context,
        "spouse_lower_income_subject_to_maryland_tax",
        type="money",
        label="Income subject to Maryland tax of the spouse with the lower income",
    )
    if spouse_lower is not None and spouse_lower > dollars(0):
        items_count = items_count + 1

    sub_y = fact(
        context,
        "holocaust_victim_reparation_income_subtraction",
        type="money",
        label="Any income that is related to tangible or intangible property that was seized, misappropriated or lost as a result of the actions or policies of Nazi Germany towards a Holocaust victim.",
    )
    if sub_y is not None and sub_y > dollars(0):
        items_count = items_count + 1

    sub_aa = fact(
        context,
        "law_enforcement_firefighter_death_benefit_subtraction",
        type="money",
        label="Payments from a pension system, or a death benefit required by a Maryland municipal or county collective bargaining agreement, to the surviving spouse or other beneficiary of a law enforcement officer or firefighter whose death arises out of or in the course of their employment..",
    )
    if sub_aa is not None and sub_aa > dollars(0):
        items_count = items_count + 1

    sub_decoupling_pte = fact(
        context,
        "decoupling_from_pte",
        type="money",
        label="9. Decoupling from PTE. (See instructions.).",
    )
    sub_other_decoupling = fact(
        context,
        "decoupling_other_items_subtraction",
        type="money",
        label="Net subtraction modification from other items affected by decoupling not reported elsewhere",
    )
    if (sub_decoupling_pte is not None and sub_decoupling_pte > dollars(0)) or (
        sub_other_decoupling is not None and sub_other_decoupling > dollars(0)
    ):
        items_count = items_count + 1

    sub_dd1 = fact(
        context,
        "subtractions.arts_and_entertainment_district",
        type="money",
        label="Income derived within arts and entertainment district(s) by a qualifying residing artist",
    )
    sub_dd2 = fact(
        context,
        "form_502ae.subtraction_amount",
        type="money",
        label="Amount of subtraction claimed for income derived within arts and entertainment district(s) (Include this amount on line dd of Form 502SU or line dd of Form 505SU.)",
    )
    if (sub_dd1 is not None and sub_dd1 > dollars(0)) or (sub_dd2 is not None and sub_dd2 > dollars(0)):
        items_count = items_count + 1

    sub_ee = fact(
        context,
        "solar_energy_grant_subtraction",
        type="money",
        label="Amount received as a grant under the Solar Energy Grant Program administered by the Maryland Energy Administration but not more than the amount included in your total income.",
    )
    if sub_ee is not None and sub_ee > dollars(0):
        items_count = items_count + 1

    sub_gg = fact(
        context,
        "subtractions.military_spouse_earned_income",
        type="money",
        label="Amount of income for services performed in Maryland by the civilian spouse of a member of the armed forces",
    )
    if sub_gg is not None and sub_gg > dollars(0):
        items_count = items_count + 1

    sub_hh1 = fact(
        context,
        "recalculated_exemption_amount_us_obligations",
        type="money",
        label="Recalculated exemption amount using chart in Instruction 10",
    )
    if sub_hh1 is not None and sub_hh1 > dollars(0):
        items_count = items_count + 1

    sub_ii = fact(
        context,
        "build_america_bond_interest_subtraction",
        type="money",
        label="Interest on any Build America Bond that is included in your federal adjusted gross income. See Administrative Release 13",
    )
    if sub_ii is not None and sub_ii > dollars(0):
        items_count = items_count + 1

    sub_jj = fact(
        context,
        "mdot_acquisition_principal_residence_gain_subtraction",
        type="money",
        label="Gain resulting from a payment from the Maryland Department of Transportation as a result of the acquisition of a portion of the property on which your principal residence is located",
    )
    if sub_jj is not None and sub_jj > dollars(0):
        items_count = items_count + 1

    sub_mm = fact(
        context,
        "claimant_unlawful_discrimination_noneconomic_damages_subtraction",
        type="money",
        label="Amount received by a claimant for noneconomic damages as a result of a claim of unlawful discrimination.",
    )
    if sub_mm is not None and sub_mm > dollars(0):
        items_count = items_count + 1

    sub_nn = fact(
        context,
        "discharged_student_loan_indebtedness_subtraction",
        type="money",
        label="Amount of student loan indebtedness discharged. Attach notice",
    )
    if sub_nn is not None and sub_nn > dollars(0):
        items_count = items_count + 1

    sub_oo = fact(
        context,
        "olympic_medal_prize_money_subtraction",
        type="money",
        label="The value of any medal given by the International Olympic Committee, the International Paralympic Committee, the Special Olympics International Committee, or the International Committee of Sports for the Deaf AND any prize money or honoraria received from the United States Olympic Committee from a performance at the Olympic Games, the Paralympic Games, the Special Olympic Games, or the Deaflympic Games.",
    )
    if sub_oo is not None and sub_oo > dollars(0):
        items_count = items_count + 1

    sub_qq = fact(
        context,
        "qualified_principal_residence_indebtedness_subtraction",
        type="money",
        label="Amount of qualified principal residence indebtedness included in federal adjusted gross income that was allowable as an exclusion under the Mortgage Forgiveness Debt Relief Act of 2007, as amended",
    )
    if sub_qq is not None and sub_qq > dollars(0):
        items_count = items_count + 1

    sub_rr = fact(
        context,
        "perpetual_conservation_easement_compensation_subtraction",
        type="money",
        label="Up to $50,000 of compensation received by an individual during the taxable year in exchange for the sale of a perpetual conservation easement on real property located in Maryland. Any amount included in federal adjusted gross income for the first $50,000 of compensation received by an individual during the taxable year in exchange for the sale of a perpetual conservation easement on real property located in the State of Maryland..",
    )
    if sub_rr is not None and sub_rr > dollars(0):
        items_count = items_count + 1

    sub_xc = fact(
        context,
        "able_account_distribution_subtraction",
        type="money",
        label="Any amount included in federal adjusted gross income as a result of a distribution to a designated beneficiary from a Maryland ABLE account, unless it is a refund or non-qualified distribution.",
    )
    if sub_xc is not None and sub_xc > dollars(0):
        items_count = items_count + 1

    sub_xe = fact(
        context,
        "state_contribution_investment_account_subtraction",
        type="money",
        label="An amount included in federal adjusted gross income contributed by the State into an investment account under §18-19A-04.1 of the Education Article during the taxable year..",
    )
    if sub_xe is not None and sub_xe > dollars(0):
        items_count = items_count + 1

    sub_uu = fact(
        context,
        "racing_facility_redevelopment_gain_income_subtraction",
        type="money",
        label="Gain recognized as the result of the sale of property for the redevelopment within Laurel Park, Pimlico Race Course, and/or Bowie Race Course Training Center, and for the amount of income recognized directly or indirectly by the state investment in the sites...",
    )
    if sub_uu is not None and sub_uu > dollars(0):
        items_count = items_count + 1

    sub_yc = fact(
        context,
        "union_dues_subtraction",
        type="money",
        label="yc. Amount of Union Dues (See Instructions.)",
    )
    if sub_yc is not None and sub_yc > dollars(0):
        items_count = items_count + 1

    sub_yd = fact(
        context,
        "francis_scott_key_bridge_collapse_benefit_payment_subtraction",
        type="money",
        label="yd. Amount of the benefit payment provided to an individual or the family member of an individual as a result of the individual being injured or killed in the collapse of the Francis Scott Key Bridge.",
    )
    if sub_yd is not None and sub_yd > dollars(0):
        items_count = items_count + 1

    sub_ye = fact(
        context,
        "fallen_workers_scholarship_fund_tuition_assistance_subtraction",
        type="money",
        label="ye. Amount of tuition assistance provided to the taxpayer through the Fallen Workers Scholarship Fund.",
    )
    if sub_ye is not None and sub_ye > dollars(0):
        items_count = items_count + 1

    sub_yf = fact(
        context,
        "legislative_energy_relief_refunds_subtraction",
        type="money",
        label="yf. Amount of income included in federal adjusted gross income attributable to refunds or credits applied to your electricity bill as “Legislative Energy Relief Refunds.” Do not include any refund amounts that you did not report as income on your federal income tax return.",
    )
    if sub_yf is not None and sub_yf > dollars(0):
        items_count = items_count + 1

    sub_f = fact(
        context,
        "child_and_dependent_care_expenses",
        type="money",
        label="Child and dependent care expenses",
    )
    if sub_f is not None and sub_f > dollars(0):
        items_count = items_count + 1

    sub_g = fact(
        context,
        "work_opportunity_credit_disallowed_wages_subtraction",
        type="money",
        label="Amount of wages and salaries disallowed as a deduction due to the Work Opportunity Credit allowed under the Internal Revenue Code Section 51.",
    )
    if sub_g is not None and sub_g > dollars(0):
        items_count = items_count + 1

    sub_h = fact(
        context,
        "blind_reader_expenses_subtraction",
        type="money",
        label="Expenses up to $5,000 incurred by a blind person for a reader, or up to $1,000 incurred by an employer for a reader for a blind employee.",
    )
    if sub_h is not None and sub_h > dollars(0):
        items_count = items_count + 1

    sub_i = fact(
        context,
        "reforestation_timber_expenses_subtraction",
        type="money",
        label="Expenses incurred for reforestation or timber stand improvement of commercial forest land",
    )
    if sub_i is not None and sub_i > dollars(0):
        items_count = items_count + 1

    sub_k = fact(
        context,
        "child_adoption_subtraction",
        type="money",
        label="Adoption of a child: $12,000 if the child adopted has a special need under the SSA; $10,000 for adoption of a child without a special need.",
    )
    if sub_k is not None and sub_k > dollars(0):
        items_count = items_count + 1

    sub_l = fact(
        context,
        "enhanced_agricultural_management_equipment_subtraction",
        type="money",
        label="Purchase and installation costs of certain enhanced agricultural management equipment. Attach a copy of the certification.",
    )
    if sub_l is not None and sub_l > dollars(0):
        items_count = items_count + 1

    sub_m = semantic_value(
        context,
        "artwork_contribution_subtraction.subtraction_amount",
        type="money",
        blank="zero",
    )
    if sub_m is not None and sub_m > dollars(0):
        items_count = items_count + 1

    sub_o = fact(
        context,
        "farm_products_donated_gleaning_subtraction",
        type="money",
        label="Value of farm products you donated to a gleaning cooperative. Attach a copy of the certification.",
    )
    if sub_o is not None and sub_o > dollars(0):
        items_count = items_count + 1

    sub_q = semantic_value(
        context,
        "charitable_vehicle_expenses_subtraction",
        type="money",
        blank="zero",
    )
    if sub_q is not None and sub_q > dollars(0):
        items_count = items_count + 1

    sub_va = fact(
        context,
        "volunteer_public_safety_personnel_subtraction",
        type="money",
        label="The Honorable Louis L. Goldstein Volunteer Police, Fire, Rescue and Emergency Medical Services Personnel Subtraction Modification Program. Attach a copy of the certification.",
    )
    if sub_va is not None and sub_va > dollars(0):
        items_count = items_count + 1

    sub_xa = fact(
        context,
        "prepaid_college_trust_advanced_tuition_payments_subtraction",
        type="money",
        label="Up to $2,500 per contract purchased for advanced tuition payments made to the Maryland Prepaid College Trust. See Administrative Release 32.",
    )
    if sub_xa is not None and sub_xa > dollars(0):
        items_count = items_count + 1

    sub_xb = fact(
        context,
        "college_investment_plan_contributions_subtraction",
        type="money",
        label="Up to $2,500 per account contributor per beneficiary of the total of all amounts contributed to investment accounts under the Maryland College Investment Plan.",
    )
    if sub_xb is not None and sub_xb > dollars(0):
        items_count = items_count + 1

    sub_xd = fact(
        context,
        "able_program_contributions_subtraction",
        type="money",
        label="Up to $2,500 per ABLE account contributor per beneficiary of the total of all amounts contributed under the Maryland ABLE Program.",
    )
    if sub_xd is not None and sub_xd > dollars(0):
        items_count = items_count + 1

    sub_z = fact(
        context,
        "elevator_handrails_expenses_subtraction",
        type="money",
        label="Expenses incurred to buy and install handrails in an existing elevator in a qualified healthcare facility or other building in which at least 50% of the space is used for medical purposes.",
    )
    if sub_z is not None and sub_z > dollars(0):
        items_count = items_count + 1

    sub_ff = fact(
        context,
        "nitrogen_removal_technology_sewage_system_subtraction",
        type="money",
        label="Amount of the cost difference between a conventional on-site sewage disposal system and a system that utilizes nitrogen removal technology, for which the Department of Environment’s payment assistance program does not cover.",
    )
    if sub_ff is not None and sub_ff > dollars(0):
        items_count = items_count + 1

    sub_kk = fact(
        context,
        "qualified_conservation_program_expenses_subtraction",
        type="money",
        label="Qualified conservation program expenses up to $500 for an application approved by the Department of Natural Resources to enter into a Forest Conservation and Management Plan.",
    )
    if sub_kk is not None and sub_kk > dollars(0):
        items_count = items_count + 1

    sub_ll = fact(
        context,
        "foreclosure_settlement_payment_subtraction",
        type="money",
        label="Payment received as a result of a foreclosure settlement negotiated by the Maryland Attorney General.",
    )
    if sub_ll is not None and sub_ll > dollars(0):
        items_count = items_count + 1

    sub_pp = fact(
        context,
        "foster_parent_unreimbursed_expenses_subtraction",
        type="money",
        label="Unreimbursed expenses incurred by a foster parent on behalf of a foster child.",
    )
    if sub_pp is not None and sub_pp > dollars(0):
        items_count = items_count + 1

    sub_ss = fact(
        context,
        "living_organ_donor_unreimbursed_expenses_subtraction",
        type="money",
        label="Up to $10,000 of certain qualified unreimbursed expenses paid or incurred attributable to the donation of certain organs for organ transplantation by a living individual",
    )
    if sub_ss is not None and sub_ss > dollars(0):
        items_count = items_count + 1

    sub_tt = fact(
        context,
        "teacher_classroom_supplies_unreimbursed_expenses_subtraction",
        type="money",
        label="Up to $250 of certain unreimbursed expenses paid or incurred by a full time K-12 teacher for the purchase of certain classroom supplies.",
    )
    if sub_tt is not None and sub_tt > dollars(0):
        items_count = items_count + 1

    sub_xx = fact(
        context,
        "diaper_hygiene_products_donation_subtraction",
        type="money",
        label="xx. Up to $1,000 for donations of certain disposable diapers, certain hygiene products, and certain monetary gifts made by a taxpayer during the taxable year to certain qualified charitable entities. Attach documentation.",
    )
    if sub_xx is not None and sub_xx > dollars(0):
        items_count = items_count + 1

    sub_yb = fact(
        context,
        "cannabis_business_expenses_subtraction",
        type="money",
        label="yb. Ordinary and necessary expenses for state licensed or registered cannabis businesses (See Instructions.)",
    )
    if sub_yb is not None and sub_yb > dollars(0):
        items_count = items_count + 1

    sub_b = fact(
        context,
        "subtractions.pte_k1_subtractions",
        type="money",
        label="Net Maryland subtraction from Maryland Schedule K-1 (510/511) for your share of income from pass-through entities or fiduciaries not attributable to decoupling",
    )
    if sub_b is not None and sub_b > dollars(0):
        items_count = items_count + 1

    count = items_count
    if codes_count > count:
        count = codes_count
    if count == 0 and other_subtractions_amt is not None and other_subtractions_amt > dollars(0):
        count = 1

    if count > 1:
        return outcome(
            "required",
            reason="Form 505SU is required because multiple subtractions apply to income.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0005",
                    "If multiple subtractions apply, be sure to identify all of them on Form 505SU and attach it to your Form 505.",
                )
            ],
        )
    elif count == 1:
        return outcome(
            "optional",
            reason="Form 505SU is optional because only one subtraction applies to income.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0005",
                    "Note: If only one of these subtractions applies to you, enter the amount and code letter on Line 23 of Form 505, then the use of Form 505SU may be optional.",
                )
            ],
        )
    else:
        return outcome(
            "not_applicable",
            reason="Form 505SU is not applicable because no subtractions apply to income.",
            evidence=[
                instruction(
                    "md.source_documents.2025_nonresident_booklet.section_0005",
                    "Determine which subtractions apply to you and enter the amount for each on Form 505SU.",
                )
            ],
        )
