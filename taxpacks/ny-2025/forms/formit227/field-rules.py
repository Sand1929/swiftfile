@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_1", type="text", mode="copied")
def it227_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) as shown on your Form IT-201 or IT-203")
    cite = embedded("Name(s) as shown on your Form IT-201 or IT-203")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_2", type="text", mode="copied")
def it227_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your Social Security number")
    cite = embedded("Your Social Security number")
    if ssn is None:
        return no_value(evidence=[cite])
    return value(ssn, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_3", type="money", mode="user_entry")
def it227_line_1_gift_to_wildlife(context):
    amt = fact(context, "voluntary_contribution_gift_to_wildlife", type="money", label="Return a Gift to Wildlife")
    cite = embedded("1 Return a Gift to Wildlife ..........")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_4", type="money", mode="user_entry")
def it227_line_2_missing_and_exploited_children(context):
    amt = fact(context, "voluntary_contribution_missing_and_exploited_children", type="money", label="Missing and Exploited Children")
    cite = embedded("2 Missing and Exploited Children")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_5", type="money", mode="user_entry")
def it227_line_3_breast_cancer_research(context):
    amt = fact(context, "voluntary_contribution_breast_cancer_research", type="money", label="Breast Cancer Research")
    cite = embedded("3 Breast Cancer Research .......")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_6", type="money", mode="user_entry")
def it227_line_4_alzheimers_fund(context):
    amt = fact(context, "voluntary_contribution_alzheimers_fund", type="money", label="Alzheimer’s Fund")
    cite = embedded("4 Alzheimer’s Fund ...................")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_7", type="money", mode="user_entry")
def it227_line_5_olympic_fund(context):
    amt = fact(context, "voluntary_contribution_olympic_fund", type="money", label="Olympic Fund (see instructions)")
    cite = embedded("5 Olympic Fund (see instructions)")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_8", type="money", mode="user_entry")
def it227_line_6_prostate_cancer(context):
    amt = fact(context, "voluntary_contribution_prostate_cancer", type="money", label="Prostate Cancer")
    cite = embedded("6 Prostate Cancer .....................")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_9", type="money", mode="user_entry")
def it227_line_7_911_memorial(context):
    amt = fact(context, "voluntary_contribution_911_memorial", type="money", label="9/11 Memorial")
    cite = embedded("7 9/11 Memorial ........................")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_10", type="money", mode="user_entry")
def it227_line_8_volunteer_firefighting(context):
    amt = fact(context, "voluntary_contribution_volunteer_firefighting", type="money", label="Volunteer Firefighting")
    cite = embedded("8 Volunteer Firefighting .............")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_11", type="money", mode="user_entry")
def it227_line_9_teen_health_education(context):
    amt = fact(context, "voluntary_contribution_teen_health_education", type="money", label="Teen Health Education")
    cite = embedded("9 Teen Health Education ...........")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_12", type="money", mode="user_entry")
def it227_line_10_veterans_remembrance(context):
    amt = fact(context, "voluntary_contribution_veterans_remembrance", type="money", label="Veterans Remembrance")
    cite = embedded("10 Veterans Remembrance ........")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_13", type="money", mode="user_entry")
def it227_line_11_homeless_veterans(context):
    amt = fact(context, "voluntary_contribution_homeless_veterans", type="money", label="Homeless Veterans")
    cite = embedded("11 Homeless Veterans ................")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_14", type="money", mode="user_entry")
def it227_line_12_mental_illness_anti_stigma(context):
    amt = fact(context, "voluntary_contribution_mental_illness_anti_stigma", type="money", label="Mental Illness Anti-Stigma")
    cite = embedded("12 Mental Illness Anti-Stigma .....")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_15", type="money", mode="user_entry")
def it227_line_13_womens_cancers_fund(context):
    amt = fact(context, "voluntary_contribution_womens_cancers_fund", type="money", label="Women’s Cancers Fund")
    cite = embedded("13 Women’s Cancers Fund ........")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_16", type="money", mode="user_entry")
def it227_line_14_autism_fund(context):
    amt = fact(context, "voluntary_contribution_autism_fund", type="money", label="Autism Fund")
    cite = embedded("14 Autism Fund ........................... 14")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_17", type="money", mode="user_entry")
def it227_line_15_veterans_homes(context):
    amt = fact(context, "voluntary_contribution_veterans_homes", type="money", label="Veterans’ Homes")
    cite = embedded("15 Veterans’ Homes ................... 15")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_18", type="money", mode="user_entry")
def it227_line_16_love_your_library_fund(context):
    amt = fact(context, "voluntary_contribution_love_your_library_fund", type="money", label="Love Your Library Fund")
    cite = embedded("16 Love Your Library Fund .......... 16")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_19", type="money", mode="user_entry")
def it227_line_17_lupus_fund(context):
    amt = fact(context, "voluntary_contribution_lupus_fund", type="money", label="Lupus Fund")
    cite = embedded("17 Lupus Fund ............................ 17")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_20", type="money", mode="user_entry")
def it227_line_18_military_family_fund(context):
    amt = fact(context, "voluntary_contribution_military_family_fund", type="money", label="Military Family Fund")
    cite = embedded("18 Military Family Fund ............... 18")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_21", type="money", mode="user_entry")
def it227_line_19_cuny_fund(context):
    amt = fact(context, "voluntary_contribution_cuny_fund", type="money", label="CUNY Fund")
    cite = embedded("19 CUNY Fund ........................... 19")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_22", type="money", mode="user_entry")
def it227_line_20_life_pass_it_on_fund(context):
    amt = fact(context, "voluntary_contribution_life_pass_it_on_fund", type="money", label="Life Pass It On Fund")
    cite = embedded("20 Life Pass It On Fund .............. 20")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_23", type="money", mode="user_entry")
def it227_line_21_als_research_and_education(context):
    amt = fact(context, "voluntary_contribution_als_research_and_education", type="money", label="ALS Research and Education")
    cite = embedded("21 ALS Research and Education 21")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_24", type="money", mode="user_entry")
def it227_line_22_school_based_health_centers(context):
    amt = fact(context, "voluntary_contribution_school_based_health_centers", type="money", label="School-Based Health Centers")
    cite = embedded("22 School-Based Health Centers 22")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_25", type="money", mode="user_entry")
def it227_line_23_gifts_to_food_banks_fund(context):
    amt = fact(context, "voluntary_contribution_gifts_to_food_banks_fund", type="money", label="Gifts to Food Banks Fund")
    cite = embedded("23 Gifts to Food Banks Fund ...... 23")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_26", type="money", mode="user_entry")
def it227_line_24_home_delivered_meals_for_seniors(context):
    amt = fact(context, "voluntary_contribution_home_delivered_meals_for_seniors", type="money", label="Home Delivered Meals for Seniors")
    cite = embedded("24 Home Delivered Meals for")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_27", type="money", mode="user_entry")
def it227_line_25_gift_to_the_arts_fund(context):
    amt = fact(context, "voluntary_contribution_gift_to_the_arts_fund", type="money", label="Gift to The Arts Fund")
    cite = embedded("25 Gift to The Arts Fund .............. 25")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_28", type="money", mode="user_entry")
def it227_line_26_leukemia_lymphoma_and_myeloma_fund(context):
    amt = fact(context, "voluntary_contribution_leukemia_lymphoma_and_myeloma_fund", type="money", label="Leukemia, Lymphoma, and Myeloma Fund")
    cite = embedded("26 Leukemia, Lymphoma, and")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_29", type="money", mode="user_entry")
def it227_line_27_campaign_finance_fund(context):
    amt = fact(context, "voluntary_contribution_campaign_finance_fund", type="money", label="New York State Campaign Finance Fund (see instr.)")
    cite = embedded("27 New York State Campaign")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_30", type="money", mode="user_entry")
def it227_line_28_william_b_hoyt_memorial_trust_fund(context):
    amt = fact(context, "voluntary_contribution_william_b_hoyt_memorial_children_and_family_trust_fund", type="money", label="William B. Hoyt Memorial Children and Family Trust Fund")
    cite = embedded("28 William B. Hoyt Memorial")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_31", type="money", mode="user_entry")
def it227_line_29_firearm_violence_research_fund(context):
    amt = fact(
        context,
        "voluntary_contribution_firearm_violence_research_fund",
        type="money",
        label="Firearm Violence Research Fund",
    )
    cite = embedded("29 Firearm Violence Research\n  Fund.................................... 29")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_32", type="money", mode="user_entry")
def it227_line_30_substance_use_disorder_fund(context):
    amt = fact(
        context,
        "voluntary_contribution_substance_use_disorder_education_and_recovery_fund",
        type="money",
        label="Substance Use Disorder Education and Recovery Fund",
    )
    cite = embedded("30 Substance Use Disorder\n  Education and Recovery\n  Fund ................................... 30")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_33", type="money", mode="user_entry")
def it227_line_31_thoroughbred_race_horse_aftercare(context):
    amt = fact(
        context,
        "voluntary_contribution_retired_and_rescued_thoroughbred_race_horse_aftercare",
        type="money",
        label="Retired and Rescued Thoroughbred Race Horse Aftercare",
    )
    cite = embedded("31 Retired and Rescued\n  Thoroughbred Race Horse\n  Aftercare ............................. 31")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_34", type="money", mode="user_entry")
def it227_line_32_standardbred_race_horse_aftercare(context):
    amt = fact(
        context,
        "voluntary_contribution_retired_and_rescued_standardbred_race_horse_aftercare",
        type="money",
        label="Retired and Rescued Standardbred Race Horse Aftercare",
    )
    cite = embedded("32 Retired and Rescued\n  Standardbred Race Horse\n  Aftercare ............................. 32")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_35", type="money", mode="user_entry")
def it227_line_33_gifts_for_state_library_system(context):
    amt = fact(
        context,
        "voluntary_contribution_gifts_for_the_state_library_system",
        type="money",
        label="Gifts for the State Library System",
    )
    cite = embedded("33 Gifts for the State Library\n  System ............................... 33")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_36", type="money", mode="user_entry")
def it227_line_34_lyme_and_tick_borne_diseases(context):
    amt = fact(
        context,
        "voluntary_contribution_gift_for_lyme_and_tick_borne_diseases_education_research_and_prevention",
        type="money",
        label="Gift for Lyme and Tick-Borne Diseases Education, Research, and Prevention",
    )
    cite = embedded("34 Gift for Lyme and Tick-Borne\n  Diseases Education,\n  Research, and Prevention 34")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_37", type="money", mode="user_entry")
def it227_line_35_diabetes_research_and_education(context):
    amt = fact(
        context,
        "voluntary_contribution_diabetes_research_and_education_fund",
        type="money",
        label="Diabetes Research and Education Fund",
    )
    cite = embedded("35 Diabetes Research and\n  Education Fund .................. 35")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(target="ny.source_documents.it227_2025_fill_in.page_1.field_38", type="money", mode="user_entry")
def it227_line_36_childhood_cancer_research(context):
    amt = fact(
        context,
        "voluntary_contribution_childhood_cancer_research_fund",
        type="money",
        label="Childhood Cancer Research Fund",
    )
    cite = embedded("36 Childhood Cancer Research\n  Fund ................................... 36")
    if amt is None:
        return no_value(evidence=[cite])
    return value(amt, evidence=[cite])

@field_rule(
    target="ny.source_documents.it227_2025_fill_in.page_1.field_39",
    type="money",
    mode="calculated",
    provides="total_voluntary_contributions",
)
def it227_part_2_line_1_total_contributions(context):
    l1 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_3", type="money", blank="zero")
    l2 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_4", type="money", blank="zero")
    l3 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_5", type="money", blank="zero")
    l4 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_6", type="money", blank="zero")
    l5 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_7", type="money", blank="zero")
    l6 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_8", type="money", blank="zero")
    l7 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_9", type="money", blank="zero")
    l8 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_10", type="money", blank="zero")
    l9 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_11", type="money", blank="zero")
    l10 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_12", type="money", blank="zero")
    l11 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_13", type="money", blank="zero")
    l12 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_14", type="money", blank="zero")
    l13 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_15", type="money", blank="zero")
    l14 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_16", type="money", blank="zero")
    l15 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_17", type="money", blank="zero")
    l16 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_18", type="money", blank="zero")
    l17 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_19", type="money", blank="zero")
    l18 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_20", type="money", blank="zero")
    l19 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_21", type="money", blank="zero")
    l20 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_22", type="money", blank="zero")
    l21 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_23", type="money", blank="zero")
    l22 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_24", type="money", blank="zero")
    l23 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_25", type="money", blank="zero")
    l24 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_26", type="money", blank="zero")
    l25 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_27", type="money", blank="zero")
    l26 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_28", type="money", blank="zero")
    l27 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_29", type="money", blank="zero")
    l28 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_30", type="money", blank="zero")
    l29 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_31", type="money", blank="zero")
    l30 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_32", type="money", blank="zero")
    l31 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_33", type="money", blank="zero")
    l32 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_34", type="money", blank="zero")
    l33 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_35", type="money", blank="zero")
    l34 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_36", type="money", blank="zero")
    l35 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_37", type="money", blank="zero")
    l36 = field(context, "ny.source_documents.it227_2025_fill_in.page_1.field_38", type="money", blank="zero")

    total = sum([
        l1, l2, l3, l4, l5, l6, l7, l8, l9, l10,
        l11, l12, l13, l14, l15, l16, l17, l18, l19, l20,
        l21, l22, l23, l24, l25, l26, l27, l28, l29, l30,
        l31, l32, l33, l34, l35, l36,
    ])
    cite = embedded(
        "1 Total (add Part 1, lines 1 through 36); enter here and on Form IT-201, line 60, or Form IT-203,\n"
        "  line 57 ......................................................................................................................................\n"
        "1"
    )
    return value(total, evidence=[cite])
