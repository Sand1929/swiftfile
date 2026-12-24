@field_rule(target="federal.source_documents.f8889.page_1.field_1", type="text", mode="copied")
def primary_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on Form 1040, 1040-SR, or 1040-NR")
    return value(name, evidence=[embedded("Name(s) shown on Form 1040, 1040-SR, or 1040-NR")])

@field_rule(target="federal.source_documents.f8889.page_1.field_2", type="text", mode="user_entry")
def hsa_beneficiary_ssn(context):
    ssn = fact(context, "hsa_beneficiary_ssn", type="text", label="Social security number of HSA beneficiary")
    return value(ssn, evidence=[embedded("Social security number of HSA beneficiary.")])

@field_rule(target="federal.source_documents.f8889.page_1.field_3", type="boolean", mode="choice")
def hdhp_coverage_type_self_only(context):
    selected = choice(context, "hdhp_coverage_type", label="HDHP coverage type", options={"family": "Family", "self_only": "Self-only"})
    return value(selected == "self_only", evidence=[embedded("Self-only")])

@field_rule(target="federal.source_documents.f8889.page_1.field_4", type="boolean", mode="choice")
def hdhp_coverage_type_family(context):
    selected = choice(context, "hdhp_coverage_type", label="HDHP coverage type", options={"family": "Family", "self_only": "Self-only"})
    return value(selected == "family", evidence=[embedded("Family")])

@field_rule(target="federal.source_documents.f8889.page_1.field_5", type="money", mode="user_entry")
def hsa_contributions_made(context):
    contributions = fact(context, "hsa_contributions_made", type="money", label="HSA contributions made for 2025")
    return value(contributions, evidence=[
        embedded("HSA contributions you made for 2025 (or those made on your behalf), including those made by the"),
        embedded("unextended due date of your tax return that were for 2025. Do not include employer contributions,"),
        embedded("contributions through a cafeteria plan, or rollovers. See instructions")
    ])

@field_rule(target="federal.source_documents.f8889.page_1.field_6", type="money", mode="calculated", provides="hsa_contribution_limit")
def hsa_contribution_limit(context):
    form_quote_1 = embedded("If you were under age 55 at the end of 2025 and, on the first day of every month during 2025, you")
    form_quote_2 = embedded("were, or were considered, an eligible individual with the same coverage, enter $4,300 ($8,550 for")
    form_quote_3 = embedded("family coverage). All others, see the instructions for the amount to enter")

    inst_4300 = instruction("federal.source_documents.i8889.section_0019", "Enter $4,300 on the line below for the month.")
    inst_5300 = instruction("federal.source_documents.i8889.section_0019", "If you were age 55 or older at the end of 2025, enter $5,300 for the month.")
    inst_8550 = instruction("federal.source_documents.i8889.section_0019", "Enter $8,550 on the line below for the month.")
    inst_9550 = instruction("federal.source_documents.i8889.section_0019", "If, at the end of 2025, you were unmarried and age 55 or older, enter $9,550 for the month.")
    inst_div12 = instruction("federal.source_documents.i8889.section_0019", "Limitation. Divide the total by 12.")

    is_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Can someone claim you as a dependent for 2025?")
    if is_dependent:
        return value(dollars(0), evidence=[form_quote_1, form_quote_2, form_quote_3])

    is_self = field(context, "federal.source_documents.f8889.page_1.field_3", type="boolean")
    is_family = field(context, "federal.source_documents.f8889.page_1.field_4", type="boolean")
    if is_self is not True and is_family is not True:
        return no_value(evidence=[form_quote_1, form_quote_2, form_quote_3])

    age_55_or_older = fact(context, "taxpayer.age_55_or_older", type="boolean", label="Were you age 55 or older at the end of 2025?")
    if age_55_or_older is None:
        if fact(context, "taxpayer_born_before_january_2_1961_indicator", type="boolean", label="You: Were born before January 2, 1961"):
            age_55_or_older = True
    is_unmarried = fact(context, "taxpayer.is_unmarried", type="boolean", label="Were you unmarried at the end of 2025?")
    if is_unmarried is None:
        fs_8889 = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
            },
        )
        if fs_8889 in ("single", "head_of_household"):
            is_unmarried = True
        elif fs_8889 in ("married_filing_jointly", "married_filing_separately"):
            is_unmarried = False
    same_coverage_all_year = fact(context, "hsa_eligible_same_coverage_all_year", type="boolean", label="Were you an eligible individual with the same HDHP coverage for all 12 months of 2025?")
    no_medicare_all_year = fact(context, "hsa_no_medicare_all_year", type="boolean", label="Were you free of Medicare enrollment for all 12 months of 2025?")
    eligible_all_year_flag = fact(context, "hsa_eligible_all_year", type="boolean", label="Were you, or considered to be, an eligible individual for the entire year of 2025?")

    full_year_same = (same_coverage_all_year and no_medicare_all_year) or (
        eligible_all_year_flag is True and no_medicare_all_year is not False
    )
    if not age_55_or_older and full_year_same:
        if is_family:
            return value(dollars(8550), evidence=[form_quote_1, form_quote_2, form_quote_3])
        return value(dollars(4300), evidence=[form_quote_1, form_quote_2, form_quote_3])

    if age_55_or_older and full_year_same:
        if is_family:
            if is_unmarried:
                return value(dollars(9550), evidence=[inst_9550])
            return value(dollars(8550), evidence=[inst_8550])
        return value(dollars(5300), evidence=[inst_5300])

    use_last_month_rule = election(context, "hsa_use_last_month_rule", label="Elect to use the last-month rule for HSA eligibility?")
    if use_last_month_rule:
        dec1_cov = choice(
            context,
            "hsa_december_1_hdhp_coverage_type",
            label="HDHP coverage type on December 1, 2025",
            options={"family": "Family", "self_only": "Self-only"},
        )
        dec1_family = (dec1_cov == "family") if dec1_cov is not None else (is_family is True)
        if dec1_family:
            if age_55_or_older and is_unmarried:
                return value(dollars(9550), evidence=[inst_9550])
            return value(dollars(8550), evidence=[inst_8550])
        if age_55_or_older:
            return value(dollars(5300), evidence=[inst_5300])
        return value(dollars(4300), evidence=[inst_4300])

    if age_55_or_older:
        self_rate = dollars(5300)
    else:
        self_rate = dollars(4300)

    if age_55_or_older and is_unmarried:
        family_rate = dollars(9550)
    else:
        family_rate = dollars(8550)

    months_self_only = fact(context, "hsa_eligible_months_self_only_coverage", type="whole_number", label="Number of months in 2025 with self-only HDHP coverage (eligible and not in Medicare)")
    months_family = fact(context, "hsa_eligible_months_family_coverage", type="whole_number", label="Number of months in 2025 with family HDHP coverage (eligible and not in Medicare)")
    if months_self_only is None and months_family is None:
        return no_value(evidence=[inst_div12])
    m_self = 0 if months_self_only is None else months_self_only
    m_fam = 0 if months_family is None else months_family

    total_all_months = (m_self * self_rate) + (m_fam * family_rate)
    worksheet_limitation = round_cents(total_all_months / 12)

    eligible_all_year = fact(context, "hsa_eligible_all_year", type="boolean", label="Were you, or considered to be, an eligible individual for the entire year of 2025?")
    if eligible_all_year:
        dec1_cov = choice(
            context,
            "hsa_december_1_hdhp_coverage_type",
            label="HDHP coverage type on December 1, 2025",
            options={"family": "Family", "self_only": "Self-only"},
        )
        dec1_family = (dec1_cov == "family") if dec1_cov is not None else (is_family is True)
        if dec1_family:
            dec_1_max = family_rate
        else:
            dec_1_max = self_rate
        return value(max(worksheet_limitation, dec_1_max), evidence=[inst_div12])

    return value(worksheet_limitation, evidence=[inst_div12])

@field_rule(target="federal.source_documents.f8889.page_1.field_7", type="money", mode="user_entry")
def archer_msa_contributions(context):
    amount = fact(context, "archer_msa_contributions", type="money", label="Archer MSA contributions for 2025 (from Form 8853, lines 1 and 2)", description="Amount you and your employer contributed to your Archer MSAs for 2025 from Form 8853, lines 1 and 2, plus any amount contributed to your spouse's Archer MSAs if either of you had family HDHP coverage during 2025.")
    return value(amount, evidence=[
        embedded("Enter the amount you and your employer contributed to your Archer MSAs for 2025 from Form 8853,"),
        embedded("lines 1 and 2. If you or your spouse had family coverage under an HDHP at any time during 2025, also"),
        embedded("include any amount contributed to your spouse\u2019s Archer MSAs")
    ])

@field_rule(target="federal.source_documents.f8889.page_1.field_8", type="money", mode="calculated", provides="hsa_limitation_after_archer_msa")
def hsa_limitation_after_archer_msa(context):
    source = embedded("Subtract line 4 from line 3. If zero or less, enter -0-")
    line_3 = field(context, "federal.source_documents.f8889.page_1.field_6", type="money")
    line_4 = field(context, "federal.source_documents.f8889.page_1.field_7", type="money", blank="zero")
    if line_3 is None:
        return no_value(evidence=[source])
    return value(max(line_3 - line_4, dollars(0)), evidence=[source])

@field_rule(target="federal.source_documents.f8889.page_1.field_9", type="money", mode="calculated", provides="hsa_limitation_amount")
def hsa_limitation_amount(context):
    form_quote = embedded("Enter the amount from line 5. But if you and your spouse each have separate HSAs and had family")
    line_5 = field(context, "federal.source_documents.f8889.page_1.field_8", type="money")
    if line_5 is None:
        return no_value(evidence=[form_quote])

    is_unmarried = fact(context, "taxpayer.is_unmarried", type="boolean", label="Were you unmarried at the end of 2025?")
    if is_unmarried:
        return value(line_5, evidence=[form_quote])

    separate_family = fact(context, "hsa_spouses_separate_hsas_family_coverage", type="boolean", label="Do you and your spouse each have separate HSAs and had family HDHP coverage at any time during 2025?")
    if not separate_family:
        return value(line_5, evidence=[form_quote])

    inst_rules = instruction("federal.source_documents.i8889.section_0021", "Spouses who have separate HSAs and had family coverage\nunder an HDHP at any time during 2025, use the following\nrules to figure the amount on line 6.")
    inst_step2 = instruction("federal.source_documents.i8889.section_0021", "Step 2. Divide the refigured contribution limit from Step 1\nequally between you and your spouse, unless you both agree\non a different allocation (such as allocating nothing to one\nspouse).")

    use_agreed = election(context, "hsa_use_agreed_spouse_allocation", label="Did you and your spouse agree on an allocation other than an equal split?", description="Spouses with separate HSAs and family coverage split the family contribution limit equally unless they agree on a different allocation.")
    taxpayer_pct = None
    if use_agreed:
        taxpayer_pct = fact(
            context,
            "hsa_agreed_allocation_taxpayer_share",
            type="rate",
            label="Your agreed share of the family contribution limit (as a decimal, e.g. 0.60 for 60%)",
        )

    family_each_month = fact(context, "hsa_treated_family_coverage_each_month", type="boolean", label="Were you treated as having family HDHP coverage for each month of 2025?")
    if family_each_month:
        inst_equal = instruction("federal.source_documents.i8889.section_0021", "If you are treated as having family coverage for each\nmonth, divide the amount on line 5 equally between you and\nyour spouse, unless you both agree on a different allocation\n(such as allocating nothing to one spouse). Enter your\nallocable share on line 6.")
        if use_agreed and taxpayer_pct is not None:
            return value(round_cents(line_5 * taxpayer_pct), evidence=[inst_rules, inst_equal])
        return value(round_cents(line_5 / 2), evidence=[inst_rules, inst_equal, inst_step2])

    inst_step1 = instruction("federal.source_documents.i8889.section_0021", "Step 1. Refigure the contribution limit that would have\nbeen entered on line 5 if you had entered on line 3 the total of\nthe worksheet amounts only for the months you were treated\nas having family coverage. When refiguring line 5, use the\nsame amount you previously entered on line 4.")
    inst_step3 = instruction("federal.source_documents.i8889.section_0021", "Step 3. Subtract the part of the contribution limit allocated\nto your spouse in Step 2 from the amount determined in Step\n1.")
    inst_step4 = instruction("federal.source_documents.i8889.section_0021", "Step 4. Determine any other contribution limits that apply\nfor the tax year and add that amount to the result in Step 3.\nEnter the total on line 6.")
    inst_8550 = instruction("federal.source_documents.i8889.section_0019", "Enter $8,550 on the line below for the month.")
    inst_4300 = instruction("federal.source_documents.i8889.section_0019", "Enter $4,300 on the line below\nfor the month.")
    inst_5300 = instruction("federal.source_documents.i8889.section_0019", "If you were age\n55 or older at the end of 2025,\nenter $5,300 for the month.")
    inst_div12 = instruction("federal.source_documents.i8889.section_0019", "Limitation. Divide the total by 12.")

    line_4 = field(context, "federal.source_documents.f8889.page_1.field_7", type="money", blank="zero")
    months_family = fact(context, "hsa_eligible_months_family_coverage", type="whole_number", label="Number of months in 2025 with family HDHP coverage (eligible and not in Medicare)")
    months_self_only = fact(context, "hsa_eligible_months_self_only_coverage", type="whole_number", label="Number of months in 2025 with self-only HDHP coverage (eligible and not in Medicare)")
    m_fam = 0 if months_family is None else months_family
    m_self = 0 if months_self_only is None else months_self_only
    age_55_or_older = fact(context, "taxpayer.age_55_or_older", type="boolean", label="Were you age 55 or older at the end of 2025?")

    family_line_3 = round_cents((m_fam * dollars(8550)) / 12)
    step1 = max(family_line_3 - line_4, dollars(0))

    if use_agreed and taxpayer_pct is not None:
        spouse_share = step1 - round_cents(step1 * taxpayer_pct)
    else:
        spouse_share = round_cents(step1 / 2)
    step3 = step1 - spouse_share

    if age_55_or_older:
        self_rate = dollars(5300)
        rate_cite = inst_5300
    else:
        self_rate = dollars(4300)
        rate_cite = inst_4300
    other_limit = round_cents((m_self * self_rate) / 12)

    return value(step3 + other_limit, evidence=[inst_rules, inst_step1, inst_step2, inst_step3, inst_step4, inst_8550, rate_cite, inst_div12])

@field_rule(target="federal.source_documents.f8889.page_1.field_10", type="money", mode="calculated", provides="hsa_additional_contribution_amount")
def hsa_additional_contribution_amount(context):
    quote_line7 = instruction(
        "federal.source_documents.i8889.section_0021",
        "If, at the end of 2025, you were age 55 or older and married, use the Additional Contribution Amount Worksheet (in these instructions) if both of the following apply."
    )
    quote_all = instruction(
        "federal.source_documents.i8889.section_0021",
        "If items (1) and (2) apply to all months during 2025, enter $1,000 on line 7."
    )
    quote_ws1 = instruction(
        "federal.source_documents.i8889.section_0022",
        "1. $1,000 × number of months eligible . . . . . . . . ."
    )
    quote_ws2 = instruction(
        "federal.source_documents.i8889.section_0022",
        "2. Divide line 1 by 12. Enter here and on line 7"
    )

    is_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Can someone claim you as a dependent for 2025?")
    if is_dependent:
        return value(dollars(0), evidence=[quote_line7])

    age_55_or_older = fact(context, "taxpayer.age_55_or_older", type="boolean", label="Were you age 55 or older at the end of 2025?")
    if age_55_or_older is None:
        if fact(context, "taxpayer_born_before_january_2_1961_indicator", type="boolean", label="You: Were born before January 2, 1961"):
            age_55_or_older = True
    is_unmarried = fact(context, "taxpayer.is_unmarried", type="boolean", label="Were you unmarried at the end of 2025?")
    if is_unmarried is None:
        fs_8889_l7 = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing jointly",
                "married_filing_separately": "Married filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
            },
        )
        if fs_8889_l7 in ("single", "head_of_household"):
            is_unmarried = True
        elif fs_8889_l7 in ("married_filing_jointly", "married_filing_separately"):
            is_unmarried = False

    if not age_55_or_older or is_unmarried:
        return value(dollars(0), evidence=[quote_line7])

    is_family = field(context, "federal.source_documents.f8889.page_1.field_4", type="boolean")
    same_coverage_all_year = fact(context, "hsa_eligible_same_coverage_all_year", type="boolean", label="Were you an eligible individual with the same HDHP coverage for all 12 months of 2025?")
    no_medicare_all_year = fact(context, "hsa_no_medicare_all_year", type="boolean", label="Were you free of Medicare enrollment for all 12 months of 2025?")

    if same_coverage_all_year and no_medicare_all_year:
        if is_family:
            return value(dollars(1000), evidence=[quote_all])
        return value(dollars(0), evidence=[quote_line7])

    use_last_month_rule = election(context, "hsa_use_last_month_rule", label="Elect to use the last-month rule for HSA eligibility?")
    if use_last_month_rule:
        dec1_cov = choice(
            context,
            "hsa_december_1_hdhp_coverage_type",
            label="HDHP coverage type on December 1, 2025",
            options={"family": "Family", "self_only": "Self-only"},
        )
        dec1_family = (dec1_cov == "family") if dec1_cov is not None else (is_family is True)
        if dec1_family:
            return value(dollars(1000), evidence=[quote_all])
        return value(dollars(0), evidence=[quote_line7])

    eligible_all_year = fact(context, "hsa_eligible_all_year", type="boolean", label="Were you, or considered to be, an eligible individual for the entire year of 2025?")
    dec1_cov = choice(
        context,
        "hsa_december_1_hdhp_coverage_type",
        label="HDHP coverage type on December 1, 2025",
        options={"family": "Family", "self_only": "Self-only"},
    )
    dec1_family = (dec1_cov == "family") if dec1_cov is not None else (is_family is True)
    if eligible_all_year and dec1_family:
        months = 12
    else:
        months_family = fact(context, "hsa_eligible_months_family_coverage", type="whole_number", label="Number of months in 2025 with family HDHP coverage (eligible and not in Medicare)")
        months = 0 if months_family is None else months_family

    if months <= 0:
        return value(dollars(0), evidence=[quote_line7])

    line_1 = months * dollars(1000)
    line_2 = round_cents(line_1 / 12)
    return value(line_2, evidence=[quote_ws1, quote_ws2])

@field_rule(target='federal.source_documents.f8889.page_1.field_11', type='money', mode='calculated', provides='hsa_limitation_plus_additional_contributions')
def hsa_limitation_plus_additional_contributions(context):
    line_6 = field(context, 'federal.source_documents.f8889.page_1.field_9', type='money', blank='zero')
    line_7 = field(context, 'federal.source_documents.f8889.page_1.field_10', type='money', blank='zero')
    return value(line_6 + line_7, evidence=[embedded('Add lines 6 and 7')])

@field_rule(target='federal.source_documents.f8889.page_1.field_12', type='money', mode='user_entry')
def hsa_employer_contributions(context):
    amount = fact(context, 'hsa_employer_contributions', type='money', label='Employer contributions made to your HSAs for 2025')
    return value(amount, evidence=[embedded('Employer contributions made to your HSAs for 2025')])

@field_rule(target='federal.source_documents.f8889.page_1.field_13', type='money', mode='user_entry')
def qualified_hsa_funding_distributions(context):
    amount = fact(context, 'qualified_hsa_funding_distributions', type='money', label='Qualified HSA funding distributions')
    return value(amount, evidence=[embedded('Qualified HSA funding distributions')])

@field_rule(target='federal.source_documents.f8889.page_1.field_14', type='money', mode='calculated', provides='hsa_total_employer_and_funding_distributions')
def hsa_total_employer_and_funding_distributions(context):
    line_9 = field(context, 'federal.source_documents.f8889.page_1.field_12', type='money', blank='zero')
    line_10 = field(context, 'federal.source_documents.f8889.page_1.field_13', type='money', blank='zero')
    return value(line_9 + line_10, evidence=[embedded('Add lines 9 and 10')])

@field_rule(target='federal.source_documents.f8889.page_1.field_15', type='money', mode='calculated', provides='hsa_limitation_after_employer_contributions')
def hsa_limitation_after_employer_contributions(context):
    line_8 = field(context, 'federal.source_documents.f8889.page_1.field_11', type='money', blank='zero')
    line_11 = field(context, 'federal.source_documents.f8889.page_1.field_14', type='money', blank='zero')
    diff = line_8 - line_11
    evidence = [embedded('Subtract line 11 from line 8. If zero or less, enter -0-')]
    if diff <= dollars(0):
        return value(dollars(0), evidence=[embedded('Subtract line 11 from line 8. If zero or less, enter -0-')])
    return value(diff, evidence=[embedded('Subtract line 11 from line 8. If zero or less, enter -0-')])

@field_rule(target="federal.source_documents.f8889.page_1.field_16", type="money", mode="calculated", provides="hsa_deduction_amount")
def hsa_deduction_amount(context):
    dependent_rule = instruction("federal.source_documents.i8889.section_0018", "Also, you cannot deduct contributions if you are someone else's dependent for 2025.")
    smaller_rule = instruction("federal.source_documents.i8889.section_0023", "Generally, enter the smaller of line 2 or line 12 on line 13 and\non Schedule 1 (Form 1040), Part II, line 13.")
    is_dependent = fact(context, "taxpayer_can_be_claimed_as_dependent", type="boolean", label="Can someone claim you as a dependent for 2025?")
    if is_dependent:
        return value(dollars(0), evidence=[dependent_rule])
    line_2 = field(context, "federal.source_documents.f8889.page_1.field_5", type="money", blank="zero")
    line_12 = field(context, "federal.source_documents.f8889.page_1.field_15", type="money", blank="zero")
    return value(min(line_2, line_12), evidence=[smaller_rule, embedded("HSA deduction (see instructions)")])

@field_rule(target="federal.source_documents.f8889.page_1.field_17", type="money", mode="user_entry")
def hsa_total_distributions_received(context):
    amount = fact(context, "hsa_total_distributions_received", type="money", label="Total distributions received in 2025 from all HSAs", description="Generally shown on Form 1099-SA, box 1.")
    return value(amount, evidence=[embedded("Total distributions you received in 2025 from all HSAs (see instructions)")])

@field_rule(target="federal.source_documents.f8889.page_1.field_18", type="money", mode="user_entry")
def hsa_rollovers_and_excess_contributions_withdrawn(context):
    amount = fact(context, "hsa_rollovers_and_excess_contributions_withdrawn", type="money", label="HSA distributions rolled over or excess contributions withdrawn", description="Distributions included on line 14a that you rolled over to another HSA, plus excess contributions (and their earnings) withdrawn by the due date of your return.")
    return value(amount, evidence=[
        embedded("Distributions included on line 14a that you rolled over to another HSA. Also include any excess"),
        embedded("contributions (and the earnings on those excess contributions) included on line 14a that were"),
        embedded("withdrawn by the due date of your return. See instructions")
    ])

@field_rule(target="federal.source_documents.f8889.page_1.field_19", type="money", mode="calculated", provides="hsa_net_distributions")
def hsa_net_distributions(context):
    line_14a = field(context, "federal.source_documents.f8889.page_1.field_17", type="money", blank="zero")
    line_14b = field(context, "federal.source_documents.f8889.page_1.field_18", type="money", blank="zero")
    return value(line_14a - line_14b, evidence=[embedded("Subtract line 14b from line 14a")])

@field_rule(target="federal.source_documents.f8889.page_1.field_20", type="money", mode="user_entry")
def hsa_qualified_medical_expenses(context):
    amount = fact(context, "hsa_qualified_medical_expenses", type="money", label="Qualified medical expenses paid using HSA distributions", description="Unreimbursed qualified medical expenses incurred after the HSA was established and paid with 2025 HSA distributions.")
    return value(amount, evidence=[embedded("Qualified medical expenses paid using HSA distributions (see instructions)")])

@field_rule(target="federal.source_documents.f8889.page_1.field_21", type="money", mode="calculated", provides="hsa_taxable_distributions")
def hsa_taxable_distributions(context):
    line_14c = field(context, "federal.source_documents.f8889.page_1.field_19", type="money", blank="zero")
    line_15 = field(context, "federal.source_documents.f8889.page_1.field_20", type="money", blank="zero")
    source = embedded("Taxable HSA distributions. Subtract line 15 from line 14c. If zero or less, enter -0-. Also, include this")
    diff = line_14c - line_15
    if diff < dollars(0):
        return value(dollars(0), evidence=[source])
    return value(diff, evidence=[source])

@field_rule(target="federal.source_documents.f8889.page_1.field_22", type="boolean", mode="user_entry")
def hsa_distributions_exception_to_additional_tax_checkbox(context):
    checked = fact(
        context,
        "hsa_distributions_exception_to_additional_tax_checkbox",
        type="boolean",
        label="If any of the distributions included on line 16 meet any of the Exceptions to the Additional 20% Tax (see instructions), check here"
    )
    return value(
        checked,
        evidence=[
            embedded("17 a If any of the distributions included on line 16 meet any of the Exceptions to the Additional 20%"),
            embedded("Tax (see instructions), check here")
        ]
    )

@field_rule(target="federal.source_documents.f8889.page_1.field_23", type="money", mode="calculated", provides="hsa_distributions_additional_tax_amount")
def hsa_distributions_additional_tax_amount(context):
    line_16 = field(context, "federal.source_documents.f8889.page_1.field_21", type="money", blank="zero")
    line_17a = field(context, "federal.source_documents.f8889.page_1.field_22", type="boolean")
    source = embedded("Additional 20% tax (see instructions). Enter 20% (0.20) of the distributions included on line 16 that")
    if line_16 == dollars(0):
        return value(dollars(0), evidence=[source])
    if line_17a:
        subject_amount = record(
            context,
            "hsa_distributions_subject_to_additional_tax",
            type="money",
            label="Amount of HSA distributions subject to additional 20% tax"
        )
        if subject_amount is None:
            subject_amount = dollars(0)
    else:
        subject_amount = line_16
    tax = round_cents(subject_amount * 0.20)
    return value(tax, evidence=[source])

@field_rule(target="federal.source_documents.f8889.page_1.field_24", type="money", mode="user_entry")
def failure_to_maintain_hdhp_last_month_rule_income(context):
    amount = fact(
        context,
        "failure_to_maintain_hdhp_last_month_rule_income",
        type="money",
        label="Last-month rule income from failure to maintain HDHP coverage"
    )
    return value(amount, evidence=[embedded("Last-month rule"), embedded("18")])

@field_rule(target="federal.source_documents.f8889.page_1.field_25", type="money", mode="user_entry")
def failure_to_maintain_hdhp_qualified_hsa_funding_distribution_income(context):
    amount = fact(
        context,
        "failure_to_maintain_hdhp_qualified_hsa_funding_distribution_income",
        type="money",
        label="Qualified HSA funding distribution income from failure to maintain HDHP coverage"
    )
    return value(amount, evidence=[embedded("Qualified HSA funding distribution"), embedded("19")])

@field_rule(target="federal.source_documents.f8889.page_1.field_26", type="money", mode="calculated", provides="failure_to_maintain_hdhp_total_income")
def failure_to_maintain_hdhp_total_income(context):
    line_18 = field(context, "federal.source_documents.f8889.page_1.field_24", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f8889.page_1.field_25", type="money", blank="zero")
    source = embedded("Total income. Add lines 18 and 19. Include this amount on Schedule 1 (Form 1040), Part I, line 8f")
    return value(line_18 + line_19, evidence=[source])

@field_rule(target="federal.source_documents.f8889.page_1.field_27", type="money", mode="calculated", provides="failure_to_maintain_hdhp_additional_tax_amount")
def failure_to_maintain_hdhp_additional_tax_amount(context):
    line_20 = field(context, "federal.source_documents.f8889.page_1.field_26", type="money", blank="zero")
    source = embedded("Additional tax. Multiply line 20 by 10% (0.10). Include this amount in the total on Schedule 2 (Form")
    return value(round_cents(line_20 * 0.10), evidence=[source])
