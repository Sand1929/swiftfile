@decision_rule(target="md.form502su", kind="schedule")
def form_502su_filing_requirement(context):
    count = 0

    val_a = fact(
        context,
        "pension_subtraction_firefighters_policemen",
        type="money",
        label="Payments from a pension system to fire fighters and policemen for job-related injuries or disabilities (but not more than the amount included in your total income).",
    )
    if val_a is not None and val_a > dollars(0):
        count = count + 1

    val_b = fact(
        context,
        "pass_through_entities_subtractions",
        type="money",
        label="Net allowable subtractions from income from pass-through entities not attributable to decoupling",
    )
    if val_b is not None and val_b > dollars(0):
        count = count + 1

    val_c = fact(
        context,
        "fiduciary_subtractions",
        type="money",
        label="Net subtractions from income reported by a fiduciary.",
    )
    if val_c is not None and val_c > dollars(0):
        count = count + 1

    val_d = fact(
        context,
        "fiduciary_accumulated_income_distributions_subtraction",
        type="money",
        label="Distributions of accumulated income by a fiduciary, if income tax has been paid by the fiduciary to the State (but not more than the amount included in your total income).",
    )
    if val_d is not None and val_d > dollars(0):
        count = count + 1

    val_e = fact(
        context,
        "maryland_bonds_sale_profit_subtraction",
        type="money",
        label="Profit (without regard to losses) from the sale or exchange of bonds issued by the State or local governments of Maryland.",
    )
    if val_e is not None and val_e > dollars(0):
        count = count + 1

    val_f = fact(
        context,
        "keogh_plan_pre_1967_benefits_subtraction",
        type="money",
        label="Benefits received from a Keogh plan on which State income tax was paid prior to 1967. Attach statement.",
    )
    if val_f is not None and val_f > dollars(0):
        count = count + 1

    val_g = fact(
        context,
        "work_opportunity_credit_disallowed_wages_subtraction",
        type="money",
        label="Amount of wages and salaries disallowed as a deduction due to the Work Opportunity Credit allowed under the Internal Revenue Code Section 51.",
    )
    if val_g is not None and val_g > dollars(0):
        count = count + 1

    val_h = fact(
        context,
        "blind_reader_expenses_subtraction",
        type="money",
        label="Expenses up to $5,000 incurred by a blind person for a reader, or up to $1,000 incurred by an employer for a reader for a blind employee.",
    )
    if val_h is not None and val_h > dollars(0):
        count = count + 1

    val_i = fact(
        context,
        "reforestation_timber_expenses_subtraction",
        type="money",
        label="Expenses incurred for reforestation or timber stand improvement of commercial forest land",
    )
    if val_i is not None and val_i > dollars(0):
        count = count + 1

    val_j = fact(
        context,
        "official_vehicle_taxable_income_subtraction",
        type="money",
        label="The amount added to taxable income for the use of an official vehicle by a member of a state, county or local police or fire department. The amount is listed separately on your W-2.",
    )
    if val_j is not None and val_j > dollars(0):
        count = count + 1

    val_k = fact(
        context,
        "child_adoption_subtraction",
        type="money",
        label="Adoption of a child: $12,000 if the child adopted has a special need under the SSA; $10,000 for adoption of a child without a special need.",
    )
    if val_k is not None and val_k > dollars(0):
        count = count + 1

    val_l = fact(
        context,
        "enhanced_agricultural_management_equipment_subtraction",
        type="money",
        label="Purchase and installation costs of certain enhanced agricultural management equipment. Attach a copy of the certification.",
    )
    if val_l is not None and val_l > dollars(0):
        count = count + 1

    artist_sub = semantic_value(context, "artwork_contribution_subtraction.subtraction_amount", type="money", blank="zero")
    if artist_sub > dollars(0):
        count = count + 1

    val_n = fact(
        context,
        "length_of_service_award_program_payment_subtraction",
        type="money",
        label="Payment received under a fire, rescue, or ambulance personnel length of service award program that is funded by any county or municipal corporation of the State.",
    )
    if val_n is not None and val_n > dollars(0):
        count = count + 1

    val_o = fact(
        context,
        "farm_products_donated_gleaning_subtraction",
        type="money",
        label="Value of farm products you donated to a gleaning cooperative. Attach a copy of the certification.",
    )
    if val_o is not None and val_o > dollars(0):
        count = count + 1

    val_p = fact(
        context,
        "overseas_military_subtraction",
        type="money",
        label="Overseas military subtraction (Use worksheet from Instruction 13.).",
    )
    if val_p is not None and val_p > dollars(0):
        count = count + 1

    vehicle_sub = semantic_value(context, "charitable_vehicle_expenses_subtraction", type="money", blank="zero")
    if vehicle_sub > dollars(0):
        count = count + 1

    val_r = fact(
        context,
        "state_retirement_pickup_contribution_subtraction",
        type="money",
        label="Amount of pickup contribution shown on Form 1099R from the State retirement or pension systems included in federal adjusted gross income.",
    )
    if val_r is not None and val_r > dollars(0):
        count = count + 1

    val_s = fact(
        context,
        "dependent_child_investment_income_subtraction",
        type="money",
        label="Amount of interest and dividend income (including capital gain distributions) of a dependent child that is included in the parent’s federal gross income under the Internal Revenue Code Section 1(g)(7).",
    )
    if val_s is not None and val_s > dollars(0):
        count = count + 1

    val_t = fact(
        context,
        "relocation_assistance_payments_subtraction",
        type="money",
        label="Relocation and assistance payments received from the State of Maryland under Title 12 Subtitle 2 of the Real Property Article.",
    )
    if val_t is not None and val_t > dollars(0):
        count = count + 1

    val_u = fact(
        context,
        "military_retirement_income_subtraction",
        type="money",
        label="Military Retirement Income. Individuals at least 55 years of age on the last day of the taxable year may subtract up to $20,000 of military retirement income received in the taxable year. Individuals under the age of 55 on the last day of the taxable year may subtract up to $12,500 of military retirement income received in the taxable year.",
    )
    if val_u is not None and val_u > dollars(0):
        count = count + 1

    val_v = fact(
        context,
        "public_safety_employee_retirement_income_subtraction",
        type="money",
        label="Up to $15,000 in income from an employee retirement system that is attributable to service as a public safety employee for a taxpayer who is age 55 or older on the last day of the taxable year.",
    )
    if val_v is not None and val_v > dollars(0):
        count = count + 1

    val_va = fact(
        context,
        "volunteer_public_safety_personnel_subtraction",
        type="money",
        label="The Honorable Louis L. Goldstein Volunteer Police, Fire, Rescue and Emergency Medical Services Personnel Subtraction Modification Program. Attach a copy of the certification.",
    )
    if val_va is not None and val_va > dollars(0):
        count = count + 1

    val_w = fact(
        context,
        "foster_parent_unreimbursed_expenses_subtraction",
        type="money",
        label="Unreimbursed expenses incurred by a foster parent on behalf of a foster child.",
    )
    if val_w is not None and val_w > dollars(0):
        count = count + 1

    val_xa = fact(
        context,
        "prepaid_college_trust_advanced_tuition_payments_subtraction",
        type="money",
        label="Up to $2,500 per contract purchased for advanced tuition payments made to the Maryland Prepaid College Trust. See Administrative Release 32.",
    )
    if val_xa is not None and val_xa > dollars(0):
        count = count + 1

    val_xb = fact(
        context,
        "college_investment_plan_contributions_subtraction",
        type="money",
        label="Up to $2,500 per account contributor per beneficiary of the total of all amounts contributed to investment accounts under the Maryland College Investment Plan.",
    )
    if val_xb is not None and val_xb > dollars(0):
        count = count + 1

    val_xc = fact(
        context,
        "able_account_distribution_subtraction",
        type="money",
        label="Any amount included in federal adjusted gross income as a result of a distribution to a designated beneficiary from a Maryland ABLE account, unless it is a refund or non-qualified distribution.",
    )
    if val_xc is not None and val_xc > dollars(0):
        count = count + 1

    val_xd = fact(
        context,
        "able_program_contributions_subtraction",
        type="money",
        label="Up to $2,500 per ABLE account contributor per beneficiary of the total of all amounts contributed under the Maryland ABLE Program.",
    )
    if val_xd is not None and val_xd > dollars(0):
        count = count + 1

    val_xe = fact(
        context,
        "state_contribution_investment_account_subtraction",
        type="money",
        label="An amount included in federal adjusted gross income contributed by the State into an investment account under §18-19A-04.1 of the Education Article during the taxable year..",
    )
    if val_xe is not None and val_xe > dollars(0):
        count = count + 1

    val_y = fact(
        context,
        "holocaust_victim_reparation_income_subtraction",
        type="money",
        label="Any income that is related to tangible or intangible property that was seized, misappropriated or lost as a result of the actions or policies of Nazi Germany towards a Holocaust victim.",
    )
    if val_y is not None and val_y > dollars(0):
        count = count + 1

    val_z = fact(
        context,
        "elevator_handrails_expenses_subtraction",
        type="money",
        label="Expenses incurred to buy and install handrails in an existing elevator in a qualified healthcare facility or other building in which at least 50% of the space is used for medical purposes.",
    )
    if val_z is not None and val_z > dollars(0):
        count = count + 1

    val_aa = fact(
        context,
        "law_enforcement_firefighter_death_benefit_subtraction",
        type="money",
        label="Payments from a pension system, or a death benefit required by a Maryland municipal or county collective bargaining agreement, to the surviving spouse or other beneficiary of a law enforcement officer or firefighter whose death arises out of or in the course of their employment..",
    )
    if val_aa is not None and val_aa > dollars(0):
        count = count + 1

    val_ab = fact(
        context,
        "us_government_obligations_income_subtraction",
        type="money",
        label="Income from U.S. Government obligations (See Instruction 13.).",
    )
    if val_ab is not None and val_ab > dollars(0):
        count = count + 1

    val_bb = fact(
        context,
        "decoupling_depreciation_allowances_subtraction",
        type="money",
        label="Net subtraction modification to Maryland taxable income when claiming the federal depreciation allowances from which the State of Maryland has decoupled. Do not include depreciation under IRC section 168(n) reported under subtraction code dc. Complete and attach Form 500DM. See Technical Bulletin 38.",
    )
    if val_bb is not None and val_bb > dollars(0):
        count = count + 1

    val_cc = fact(
        context,
        "decoupling_nol_carryback_farming_loss_subtraction",
        type="money",
        label="Net subtraction modification to Maryland taxable income when using the federal special 2-year carryback (farming loss only) period for a net operating loss under federal law compared to Maryland taxable income without regard to federal provisions. Complete and attach Form 500DM..",
    )
    if val_cc is not None and val_cc > dollars(0):
        count = count + 1

    val_cd = fact(
        context,
        "decoupling_reacquisition_debt_instrument_deferred_income_subtraction",
        type="money",
        label="Net subtraction modification to Maryland taxable income resulting from the federal ratable inclusion of deferred income arising from business indebtedness discharged by reacquisition of a debt instrument. Complete and attach Form 500DM. See Technical Bulletin 38.",
    )
    if val_cd is not None and val_cd > dollars(0):
        count = count + 1

    val_da = fact(
        context,
        "decoupling_domestic_re_expensing_subtraction",
        type="money",
        label="Net subtraction modification from expensing domestic R&E. Complete and attach Form 500DM. See Technical Bulletin 38.",
    )
    if val_da is not None and val_da > dollars(0):
        count = count + 1

    val_dd = fact(
        context,
        "arts_entertainment_district_income_subtraction",
        type="money",
        label="Income derived within arts and entertainment district(s) by a qualifying residing artist. Complete and attach Form 502AE.",
    )
    if val_dd is not None and val_dd > dollars(0):
        count = count + 1

    val_de = fact(
        context,
        "decoupling_original_issue_discounts_deferral_subtraction",
        type="money",
        label="Net subtraction modification to Maryland taxable income resulting from the federal deferral of deduction for original issue discounts. Note: This is a reporting change. Complete and attach Form 500DM.",
    )
    if val_de is not None and val_de > dollars(0):
        count = count + 1

    val_dm = fact(
        context,
        "decoupling_other_items_subtraction",
        type="money",
        label="Net subtraction modification from other items affected by decoupling not reported elsewhere. Complete and attach Form 500DM. See Technical Bulletin 38",
    )
    if val_dm is not None and val_dm > dollars(0):
        count = count + 1

    val_ee = fact(
        context,
        "solar_energy_grant_subtraction",
        type="money",
        label="Amount received as a grant under the Solar Energy Grant Program administered by the Maryland Energy Administration but not more than the amount included in your total income.",
    )
    if val_ee is not None and val_ee > dollars(0):
        count = count + 1

    val_ff = fact(
        context,
        "nitrogen_removal_technology_sewage_system_subtraction",
        type="money",
        label="Amount of the cost difference between a conventional on-site sewage disposal system and a system that utilizes nitrogen removal technology, for which the Department of Environment’s payment assistance program does not cover.",
    )
    if val_ff is not None and val_ff > dollars(0):
        count = count + 1

    val_hh = fact(
        context,
        "us_obligations_exemption_phaseout_adjustment_subtraction",
        type="money",
        label="Net subtraction to adjust phase out of exemptions as a result of including U.S. obligations in your adjusted gross income.",
    )
    if val_hh is not None and val_hh > dollars(0):
        count = count + 1

    val_ii = fact(
        context,
        "build_america_bond_interest_subtraction",
        type="money",
        label="Interest on any Build America Bond that is included in your federal adjusted gross income. See Administrative Release 13",
    )
    if val_ii is not None and val_ii > dollars(0):
        count = count + 1

    val_jj = fact(
        context,
        "mdot_acquisition_principal_residence_gain_subtraction",
        type="money",
        label="Gain resulting from a payment from the Maryland Department of Transportation as a result of the acquisition of a portion of the property on which your principal residence is located",
    )
    if val_jj is not None and val_jj > dollars(0):
        count = count + 1

    val_kk = fact(
        context,
        "qualified_conservation_program_expenses_subtraction",
        type="money",
        label="Qualified conservation program expenses up to $500 for an application approved by the Department of Natural Resources to enter into a Forest Conservation and Management Plan.",
    )
    if val_kk is not None and val_kk > dollars(0):
        count = count + 1

    val_ll = fact(
        context,
        "foreclosure_settlement_payment_subtraction",
        type="money",
        label="Payment received as a result of a foreclosure settlement negotiated by the Maryland Attorney General.",
    )
    if val_ll is not None and val_ll > dollars(0):
        count = count + 1

    val_mm = fact(
        context,
        "claimant_unlawful_discrimination_noneconomic_damages_subtraction",
        type="money",
        label="Amount received by a claimant for noneconomic damages as a result of a claim of unlawful discrimination.",
    )
    if val_mm is not None and val_mm > dollars(0):
        count = count + 1

    val_nn = fact(
        context,
        "discharged_student_loan_indebtedness_subtraction",
        type="money",
        label="Amount of student loan indebtedness discharged. Attach notice",
    )
    if val_nn is not None and val_nn > dollars(0):
        count = count + 1

    val_oo = fact(
        context,
        "law_enforcement_officer_high_crime_area_subtraction",
        type="money",
        label="Up to $5,000 of income earned by an eligible law enforcement officer residing in a Maryland political subdivision with a crime rate that exceeds the state’s crime rate (See Instructions.).",
    )
    if val_oo is not None and val_oo > dollars(0):
        count = count + 1

    val_pp = fact(
        context,
        "olympic_medal_prize_money_subtraction",
        type="money",
        label="The value of any medal given by the International Olympic Committee, the International Paralympic Committee, the Special Olympics International Committee, or the International Committee of Sports for the Deaf AND any prize money or honoraria received from the United States Olympic Committee from a performance at the Olympic Games, the Paralympic Games, the Special Olympic Games, or the Deaflympic Games.",
    )
    if val_pp is not None and val_pp > dollars(0):
        count = count + 1

    val_qq = fact(
        context,
        "qualified_principal_residence_indebtedness_subtraction",
        type="money",
        label="Amount of qualified principal residence indebtedness included in federal adjusted gross income that was allowable as an exclusion under the Mortgage Forgiveness Debt Relief Act of 2007, as amended",
    )
    if val_qq is not None and val_qq > dollars(0):
        count = count + 1

    val_rr = fact(
        context,
        "perpetual_conservation_easement_compensation_subtraction",
        type="money",
        label="Up to $50,000 of compensation received by an individual during the taxable year in exchange for the sale of a perpetual conservation easement on real property located in Maryland. Any amount included in federal adjusted gross income for the first $50,000 of compensation received by an individual during the taxable year in exchange for the sale of a perpetual conservation easement on real property located in the State of Maryland..",
    )
    if val_rr is not None and val_rr > dollars(0):
        count = count + 1

    val_ss = fact(
        context,
        "living_organ_donor_unreimbursed_expenses_subtraction",
        type="money",
        label="Up to $10,000 of certain qualified unreimbursed expenses paid or incurred attributable to the donation of certain organs for organ transplantation by a living individual",
    )
    if val_ss is not None and val_ss > dollars(0):
        count = count + 1

    val_tt = fact(
        context,
        "teacher_classroom_supplies_unreimbursed_expenses_subtraction",
        type="money",
        label="Up to $250 of certain unreimbursed expenses paid or incurred by a full time K-12 teacher for the purchase of certain classroom supplies.",
    )
    if val_tt is not None and val_tt > dollars(0):
        count = count + 1

    val_uu = fact(
        context,
        "racing_facility_redevelopment_gain_income_subtraction",
        type="money",
        label="Gain recognized as the result of the sale of property for the redevelopment within Laurel Park, Pimlico Race Course, and/or Bowie Race Course Training Center, and for the amount of income recognized directly or indirectly by the state investment in the sites...",
    )
    if val_uu is not None and val_uu > dollars(0):
        count = count + 1

    val_vv = fact(
        context,
        "howard_county_rental_subsidy_subtraction",
        type="money",
        label="The value of a subsidy for rental expenses received by a resident of Howard County under the \"Live Where You Work\" program of the Downtown Columbia Plan. For more information, visit marylandcomptroller.gov..",
    )
    if val_vv is not None and val_vv > dollars(0):
        count = count + 1

    val_ww1 = fact(
        context,
        "first_time_homebuyer_savings_account_contributions",
        type="money",
        label="ww1. Enter amount contributed to a First Time Home Buyers Savings Account without interest.",
    )
    val_ww2 = fact(
        context,
        "first_time_homebuyer_savings_account_interest",
        type="money",
        label="ww2. Enter amount of interest earned from First Time Home Buyers Savings Account.",
    )
    has_ww = False
    if val_ww1 is not None and val_ww1 > dollars(0):
        has_ww = True
    if val_ww2 is not None and val_ww2 > dollars(0):
        has_ww = True
    if has_ww:
        count = count + 1

    val_xx = fact(
        context,
        "diaper_hygiene_products_donation_subtraction",
        type="money",
        label="xx. Up to $1,000 for donations of certain disposable diapers, certain hygiene products, and certain monetary gifts made by a taxpayer during the taxable year to certain qualified charitable entities. Attach documentation.",
    )
    if val_xx is not None and val_xx > dollars(0):
        count = count + 1

    val_ya = fact(
        context,
        "centenarian_resident_income_subtraction",
        type="money",
        label="ya. Amount of income up to $100,000 for resident taxpayers who are at least 100 years of age at the end of the taxable year (See Instructions.).",
    )
    if val_ya is not None and val_ya > dollars(0):
        count = count + 1

    val_yb = fact(
        context,
        "cannabis_business_expenses_subtraction",
        type="money",
        label="yb. Ordinary and necessary expenses for state licensed or registered cannabis businesses (See Instructions.)",
    )
    if val_yb is not None and val_yb > dollars(0):
        count = count + 1

    val_yc = fact(
        context,
        "union_dues_subtraction",
        type="money",
        label="yc. Amount of Union Dues (See Instructions.)",
    )
    if val_yc is not None and val_yc > dollars(0):
        count = count + 1

    val_yd = fact(
        context,
        "francis_scott_key_bridge_collapse_benefit_payment_subtraction",
        type="money",
        label="yd. Amount of the benefit payment provided to an individual or the family member of an individual as a result of the individual being injured or killed in the collapse of the Francis Scott Key Bridge.",
    )
    if val_yd is not None and val_yd > dollars(0):
        count = count + 1

    val_ye = fact(
        context,
        "fallen_workers_scholarship_fund_tuition_assistance_subtraction",
        type="money",
        label="ye. Amount of tuition assistance provided to the taxpayer through the Fallen Workers Scholarship Fund.",
    )
    if val_ye is not None and val_ye > dollars(0):
        count = count + 1

    val_yf = fact(
        context,
        "legislative_energy_relief_refunds_subtraction",
        type="money",
        label="yf. Amount of income included in federal adjusted gross income attributable to refunds or credits applied to your electricity bill as “Legislative Energy Relief Refunds.” Do not include any refund amounts that you did not report as income on your federal income tax return.",
    )
    if val_yf is not None and val_yf > dollars(0):
        count = count + 1

    code_1 = fact(
        context,
        "form_502su_subtractions_code.code_1",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    code_2 = fact(
        context,
        "form_502su_subtractions_code.code_2",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    code_3 = fact(
        context,
        "form_502su_subtractions_code.code_3",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    code_4 = fact(
        context,
        "form_502su_subtractions_code.code_4",
        type="text",
        label="Subtractions from attached Form 502SU.",
    )
    code_count = 0
    if code_1 is not None and code_1 != "":
        code_count = code_count + 1
    if code_2 is not None and code_2 != "":
        code_count = code_count + 1
    if code_3 is not None and code_3 != "":
        code_count = code_count + 1
    if code_4 is not None and code_4 != "":
        code_count = code_count + 1
    if code_count > count:
        count = code_count

    if count > 1:
        return outcome(
            "required",
            reason="Form 502SU is required because multiple subtractions apply.",
            evidence=[
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0005",
                    "If multiple subtractions ap-\nply, be sure to identify all of them on Form 502SU and attach it\nto your Form 502.",
                )
            ],
        )

    if count == 1:
        return outcome(
            "optional",
            reason="Form 502SU is optional because only one subtraction applies.",
            evidence=[
                instruction(
                    "md.source_documents.2025_resident_booklet.section_0005",
                    "Note: If only one of these subtractions applies to you, enter the\namount and the code letter on Line 13 of Form 502; then the use\nof Form 502SU may be optional.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Form 502SU is not applicable because no subtractions apply.",
        evidence=[
            instruction(
                "md.source_documents.2025_resident_booklet.section_0005",
                "Determine which subtractions apply to you and enter\nthe amount for each on Form 502SU.",
            )
        ],
    )
