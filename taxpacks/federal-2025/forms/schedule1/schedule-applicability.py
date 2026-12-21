@decision_rule(target="federal.schedule1", kind="schedule")
def schedule1_requirement(context):
    cite_1099k = instruction(
        "federal.source_documents.i1040gi.section_0002",
        "If, for tax year 2025, you received a\nForm(s) 1099-K that shows payments\nthat were included in error (for example,\nmoney for gifts or reimbursements) or\nfor personal items that you sold at a loss\n(for example, an old refrigerator), enter\nthe amount that was included in error or\nfor personal items sold at a loss in the\nentry space at the top of Schedule 1.",
    )
    cite_part1 = instruction(
        "federal.source_documents.i1040gi.section_0001",
        "Additional income is entered on\nSchedule 1, Part I. The amount on\nline 10 of Schedule 1 is entered on Form\n1040, 1040-SR, or 1040-NR, line 8.",
    )
    cite_part2 = instruction(
        "federal.source_documents.i1040gi.section_0001",
        "Adjustments to income are entered on\nSchedule 1, Part II. The amount on\nline 26 is entered on Form 1040,\n1040-SR, or 1040-NR, line 10.",
    )
    cite_general = instruction(
        "federal.source_documents.i1040gi.section_0001",
        "Use Schedule 1 to report income or ad-\njustments to income that can’t be en-\ntered directly on Form 1040, 1040-SR,\nor 1040-NR.",
    )

    form_1099_k_error_or_loss_amount = fact(
        context,
        "form_1099_k_error_or_loss_amount",
        type="money",
        label="For 2025, enter the amount reported to you on Form(s) 1099-K that was included in error or for personal items sold at a loss",
    )
    if (
        form_1099_k_error_or_loss_amount is not None
        and form_1099_k_error_or_loss_amount > dollars(0)
    ):
        return outcome(
            "required",
            reason="Taxpayer has Form 1099-K amounts reported in error or for personal items sold at a loss to report on Schedule 1",
            evidence=[cite_1099k],
        )

    # Part I, Line 1: Taxable refunds, credits, or offsets of state and local income taxes
    refund_1099_g = (fact(context, "state_and_local_income_tax_refund_1099_g", type="money", label="State and local income tax refund from Form(s) 1099-G or similar statement") or dollars(0))
    if refund_1099_g > dollars(0):
        itemized_2024 = fact(context, "taxpayer_itemized_in_2024", type="boolean", label="Did you itemize deductions on your 2024 Schedule A?")
        elected_sales_tax_2024 = fact(context, "taxpayer_elected_general_sales_tax_in_2024", type="boolean", label="Did you elect to deduct state and local general sales taxes instead of state and local income taxes in 2024?")
        if itemized_2024 and not elected_sales_tax_2024:
            use_pub_525 = fact(context, "state_and_local_refund_use_pub_525", type="boolean", label="Do any of the exceptions apply requiring you to use Pub. 525 instead of the worksheet?")
            if use_pub_525:
                pub_525_amount = (fact(context, "taxable_state_and_local_refund_pub_525", type="money", label="Taxable part of refund from Pub. 525") or dollars(0))
                if pub_525_amount > dollars(0):
                    return outcome("required", reason="Taxpayer has additional income to report on Schedule 1, Part I", evidence=[cite_part1])
            else:
                prior_5d = fact(context, "prior_year_schedule_a_line_5d", type="money", label="2024 Schedule A, line 5d (state and local taxes)")
                prior_5e = fact(context, "prior_year_schedule_a_line_5e", type="money", label="2024 Schedule A, line 5e")
                prior_17 = fact(context, "prior_year_schedule_a_line_17", type="money", label="2024 Schedule A, line 17 (total itemized deductions)")
                if prior_5d is not None and prior_5e is not None and prior_17 is not None:
                    ws_line_1 = min(refund_1099_g, prior_5d)
                    if prior_5d > prior_5e:
                        ws_line_3 = max(dollars(0), ws_line_1 - (prior_5d - prior_5e))
                    else:
                        ws_line_3 = ws_line_1
                    if ws_line_3 > dollars(0):
                        prior_status = choice(
                            context,
                            "prior_year_filing_status",
                            label="Filing status on your 2024 Form 1040 or 1040-SR",
                            options={
                                "single": "Single",
                                "married_filing_jointly": "Married filing jointly",
                                "married_filing_separately": "Married filing separately",
                                "head_of_household": "Head of household",
                                "qualifying_surviving_spouse": "Qualifying surviving spouse",
                            },
                        )
                        ws_line_8 = dollars(0)
                        mfs_spouse_itemized = False
                        if prior_status == "married_filing_separately":
                            mfs_spouse_itemized = fact(context, "prior_year_mfs_spouse_itemized", type="boolean", label="Did your spouse itemize deductions on their 2024 return?")
                        if mfs_spouse_itemized:
                            ws_line_8 = prior_17
                        else:
                            if prior_status in ("single", "married_filing_separately"):
                                ws_line_5 = dollars(14600)
                            elif prior_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                                ws_line_5 = dollars(29200)
                            else:
                                ws_line_5 = dollars(21900)
                            num_boxes_raw = fact(context, "prior_year_age_blindness_boxes_count", type="whole_number", label="Number of 2024 age/blindness boxes checked")
                            num_boxes = 0 if num_boxes_raw is None else num_boxes_raw
                            if prior_status in ("single", "head_of_household"):
                                ws_line_6 = dollars(1950) * num_boxes
                            else:
                                ws_line_6 = dollars(1550) * num_boxes
                            ws_line_8 = max(dollars(0), prior_17 - (ws_line_5 + ws_line_6))
                        if min(ws_line_3, ws_line_8) > dollars(0):
                            return outcome("required", reason="Taxpayer has additional income to report on Schedule 1, Part I", evidence=[cite_part1])

    # Part I, Lines 2a through 7
    alimony_rec = (fact(context, "alimony_received", type="money", label="Alimony received") or dollars(0))
    sched_c = semantic_value(context, "net_profit_or_loss", type="money", blank="zero")
    other_gains = (fact(context, "other_gains_or_losses", type="money", label="Other gains or (losses)") or dollars(0))
    sched_e = semantic_value(context, "total_supplemental_income_or_loss", type="money", blank="zero")
    sched_f = semantic_value(context, "net_farm_profit_or_loss", type="money", blank="zero")
    unemp_rec = (fact(context, "unemployment_compensation", type="money", label="Unemployment compensation") or dollars(0))
    unemp_rep_chk = fact(context, "unemployment_compensation_repaid_overpayment_checked", type="boolean", label="Unemployment compensation. If you repaid a 2025 overpayment (see instructions), check here")
    unemp_rep = (fact(context, "unemployment_compensation_repaid_overpayment_amount", type="money", label="enter amount repaid:") or dollars(0))

    if (
        alimony_rec != dollars(0)
        or sched_c != dollars(0)
        or other_gains != dollars(0)
        or sched_e != dollars(0)
        or sched_f != dollars(0)
        or unemp_rec != dollars(0)
        or unemp_rep_chk
        or unemp_rep > dollars(0)
    ):
        return outcome(
            "required",
            reason="Taxpayer has additional income to report on Schedule 1, Part I",
            evidence=[cite_part1],
        )

    # Part I, Lines 8a through 8z (Other income)
    hsa_taxable = semantic_value(context, "hsa_taxable_distributions", type="money", blank="zero")
    hsa_hdhp = semantic_value(context, "failure_to_maintain_hdhp_total_income", type="money", blank="zero")
    other_inc_mag_a = (
        abs(fact(context, "net_operating_loss", type="money", label="Net operating loss deduction") or dollars(0))
        + abs(fact(context, "gambling_income", type="money", label="Gambling winnings") or dollars(0))
        + abs(fact(context, "cancellation_of_debt", type="money", label="Cancellation of debt") or dollars(0))
        + abs(fact(context, "foreign_earned_income_exclusion", type="money", label="Foreign earned income and housing exclusion (Form 2555, line 45)") or dollars(0))
        + abs(fact(context, "income_from_form_8853", type="money", label="Income from Form 8853") or dollars(0))
        + abs(hsa_taxable)
        + abs(hsa_hdhp)
    )
    other_inc_mag_b = (
        abs(fact(context, "alaska_permanent_fund_dividends", type="money", label="Alaska Permanent Fund dividends") or dollars(0))
        + abs(fact(context, "jury_duty_pay", type="money", label="Jury duty pay") or dollars(0))
        + abs(fact(context, "prizes_and_awards", type="money", label="Prizes and awards") or dollars(0))
        + abs(fact(context, "activity_not_engaged_in_for_profit_income", type="money", label="Activity not engaged in for profit income") or dollars(0))
        + abs(fact(context, "stock_options_income", type="money", label="Stock options income") or dollars(0))
        + abs(fact(context, "rental_of_personal_property_income", type="money", label="Income from renting personal property for profit (not as a business)") or dollars(0))
    )
    other_inc_mag_c = (
        abs(fact(context, "olympic_paralympic_medals_and_usoc_prize_money", type="money", label="Olympic and Paralympic medals and USOC prize money") or dollars(0))
        + abs(fact(context, "section_951a_inclusion", type="money", label="Section 951(a) inclusion") or dollars(0))
        + abs(fact(context, "section_951a_a_inclusion", type="money", label="Section 951A(a) inclusion") or dollars(0))
        + abs(fact(context, "section_461l_excess_business_loss_adjustment", type="money", label="Section 461(l) excess business loss adjustment") or dollars(0))
        + abs(fact(context, "taxable_distributions_from_able_account", type="money", label="Taxable distributions from an ABLE account (see instructions)") or dollars(0))
        + abs(fact(context, "scholarship_and_fellowship_grants_not_reported_on_w2", type="money", label="Scholarship and fellowship grants not reported on Form W-2") or dollars(0))
    )
    other_inc_mag_d = (
        abs(fact(context, "nontaxable_medicaid_waiver_payments", type="money", label="Nontaxable amount of Medicaid waiver payments included on Form 1040, line 1a or 1d (subtracted)") or dollars(0))
        + abs(fact(context, "pension_or_annuity_from_nonqualified_deferred_comp_or_section_457_plan", type="money", label="Pension or annuity from a nonqualifed deferred compensation plan or a nongovernmental section 457 plan") or dollars(0))
        + abs(fact(context, "wages_earned_while_incarcerated", type="money", label="Wages earned while incarcerated") or dollars(0))
        + abs(fact(context, "digital_assets_received_as_ordinary_income", type="money", label="Digital assets received as ordinary income not reported elsewhere. See instructions") or dollars(0))
        + abs(fact(context, "other_income_amount", type="money", label="Other income. List amount") or dollars(0))
    )
    if other_inc_mag_a + other_inc_mag_b + other_inc_mag_c + other_inc_mag_d > dollars(0):
        return outcome(
            "required",
            reason="Taxpayer has additional income to report on Schedule 1, Part I",
            evidence=[cite_part1],
        )

    # Part II, Lines 11 through 19a, 23
    hsa_ded = semantic_value(context, "hsa_deduction_amount", type="money", blank="zero")
    se_tax_ded = semantic_value(context, "deductible_part_of_self_employment_tax", type="money", blank="zero")
    adj_mag_a = (
        abs(fact(context, "educator_expenses", type="money", label="Educator expenses") or dollars(0))
        + abs(fact(context, "certain_business_expenses_reservists_performing_artists_fee_basis_gov_officials", type="money", label="Business expenses of reservists, performing artists, and fee-basis government officials (Form 2106)") or dollars(0))
        + abs(hsa_ded)
        + abs(fact(context, "moving_expenses_armed_forces", type="money", label="Moving expenses for members of the Armed Forces. Attach Form 3903") or dollars(0))
        + abs(se_tax_ded)
    )
    se_hi_use_7206 = fact(
        context,
        "self_employed_health_insurance_use_form_7206_or_pub_974",
        type="boolean",
        label="Do you meet an exception requiring Form 7206 or Pub. 974 for the self-employed health insurance deduction (more than one source of SE income, Form 2555, qualified long-term care insurance, or Marketplace coverage with PTC/APTC)?",
    )
    se_hi_amt = dollars(0)
    if se_hi_use_7206:
        se_hi_amt = fact(
            context,
            "self_employed_health_insurance_deduction_form_7206",
            type="money",
            label="Self-employed health insurance deduction figured on Form 7206 or Pub. 974",
        ) or dollars(0)
    else:
        se_hi_prem = fact(
            context,
            "self_employed_health_insurance_premiums_paid",
            type="money",
            label="Eligible self-employed health insurance premiums paid in 2025 (excluding months eligible for a subsidized employer plan and nontaxable retired PSO distributions)",
        ) or dollars(0)
        if se_hi_prem > dollars(0):
            opt_se = semantic_value(context, "self_employment_income_optional_methods_total", type="money")
            if opt_se is not None and opt_se > dollars(0):
                se_hi_biz = opt_se
            else:
                se_hi_src = choice(
                    context,
                    "self_employed_health_insurance_business_source",
                    label="Business source under which the health insurance plan is established",
                    options={
                        "schedule_c": "Schedule C",
                        "schedule_f": "Schedule F",
                        "partner_or_scorp": "Partner or more-than-2% S-corporation shareholder",
                    },
                )
                if se_hi_src == "schedule_c":
                    se_hi_biz = sched_c
                elif se_hi_src == "schedule_f":
                    se_hi_biz = sched_f
                else:
                    se_hi_biz = fact(
                        context,
                        "self_employed_health_insurance_business_earned_income",
                        type="money",
                        label="Net profit, partner SE earnings, or more-than-2% S-corporation shareholder Medicare wages (Form W-2, box 5) from the business under which the plan is established",
                    ) or dollars(0)
            sep_ded_16 = fact(context, "self_employed_sep_simple_and_qualified_plans", type="money", label="Self-employed SEP, SIMPLE, and qualified plans") or dollars(0)
            se_hi_amt = min(se_hi_prem, max(dollars(0), se_hi_biz - se_tax_ded - sep_ded_16))
    adj_mag_b = (
        abs(fact(context, "self_employed_sep_simple_and_qualified_plans", type="money", label="Self-employed SEP, SIMPLE, and qualified plans") or dollars(0))
        + abs(se_hi_amt)
        + abs(fact(context, "penalty_on_early_withdrawal_of_savings", type="money", label="Penalty on early withdrawal of savings") or dollars(0))
        + abs(fact(context, "alimony_paid", type="money", label="Alimony paid") or dollars(0))
        + abs(fact(context, "archer_msa_deduction", type="money", label="Archer MSA deduction") or dollars(0))
    )
    if adj_mag_a + adj_mag_b > dollars(0):
        return outcome(
            "required",
            reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
            evidence=[cite_part2],
        )

    # Part II, Lines 24a through 24k (Other adjustments; Line 24z is left blank for 2025)
    adj_other_a = (
        abs(fact(context, "jury_duty_pay_given_to_employer", type="money", label="Jury duty pay (see instructions)") or dollars(0))
        + abs(fact(context, "deductible_expenses_rental_of_personal_property_for_profit", type="money", label="Deductible expenses related to income reported on line 8l from the rental of personal property engaged in for profit") or dollars(0))
        + abs(fact(context, "nontaxable_olympic_paralympic_medals_and_usoc_prize_money", type="money", label="Nontaxable amount of the value of Olympic and Paralympic medals and USOC prize money reported on line 8m") or dollars(0))
        + abs(fact(context, "reforestation_amortization_and_expenses", type="money", label="Reforestation amortization and expenses") or dollars(0))
        + abs(fact(context, "repayment_of_supplemental_unemployment_benefits_trade_act_1974", type="money", label="Repayment of supplemental unemployment benefits under the Trade Act of 1974") or dollars(0))
        + abs(fact(context, "contributions_to_section_501c18d_pension_plans", type="money", label="Contributions to section 501(c)(18)(D) pension plans") or dollars(0))
    )
    adj_other_b = (
        abs(fact(context, "contributions_by_certain_chaplains_to_section_403b_plans", type="money", label="Contributions by certain chaplains to section 403(b) plans") or dollars(0))
        + abs(fact(context, "attorney_fees_and_court_costs_unlawful_discrimination_claims", type="money", label="Attorney fees and court costs for actions involving certain unlawful discrimination claims (see instructions)") or dollars(0))
        + abs(fact(context, "attorney_fees_and_court_costs_irs_whistleblower_award", type="money", label="Attorney fees and court costs you paid in connection with an award from the IRS for information you provided that helped the IRS detect tax law violations") or dollars(0))
        + abs(fact(context, "housing_deduction_form_2555", type="money", label="Housing deduction from Form 2555") or dollars(0))
        + abs(fact(context, "excess_deductions_section_67e_expenses_schedule_k1_form_1041", type="money", label="Excess deductions of section 67(e) expenses from Schedule K-1 (Form 1041)") or dollars(0))
    )
    if adj_other_a + adj_other_b > dollars(0):
        return outcome(
            "required",
            reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
            evidence=[cite_part2],
        )

    # Part II, Line 20 (IRA deduction) and Line 21 (Student loan interest deduction)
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
        },
    )
    mfj = status == "married_filing_jointly"
    mfs = status == "married_filing_separately"

    contrib_tp = (record(context, "traditional_ira_contributions.taxpayer", type="money", label="Traditional IRA contributions to your IRA for 2025") or dollars(0))
    contrib_sp = dollars(0)
    if mfj:
        contrib_sp = (record(context, "traditional_ira_contributions.spouse", type="money", label="Traditional IRA contributions to your spouse's IRA for 2025") or dollars(0))
    if contrib_tp + contrib_sp > dollars(0):
        covered_tp = fact(context, "covered_by_retirement_plan.taxpayer", type="boolean", label="Were you covered by a retirement plan at work or through self-employment in 2025?")
        covered_sp = False
        if mfj or mfs:
            covered_sp = fact(context, "covered_by_retirement_plan.spouse", type="boolean", label="Was your spouse covered by a retirement plan at work or through self-employment in 2025?")
        lived_apart = fact(context, "ira_deduction_mfs_lived_apart_entire_year_checked", type="boolean", label="Married filing separately and lived apart from your spouse for all of 2025?")
        if mfs and not covered_tp and covered_sp and not lived_apart:
            covered_tp = True
        any_covered = covered_tp or (mfj and covered_sp)
        if any_covered:
            excluded_ira = fact(
                context,
                "ira_covered_and_files_form_2555_8815_or_excludes_adoption_benefits",
                type="boolean",
                label="Do you file Form 2555 or 8815, or exclude employer-provided adoption benefits?",
            )
            if excluded_ira:
                ira_pub_590a = (fact(context, "ira_deduction_from_pub_590a", type="money", label="IRA deduction figured using the Pub. 590-A worksheet") or dollars(0))
                if ira_pub_590a > dollars(0):
                    return outcome(
                        "required",
                        reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
                        evidence=[cite_part2],
                    )
        wages_ira = fact(context, "wages_salaries_tips", type="money", label="Total amount from Form(s) W-2, box 1") or dollars(0)
        combat_ira = fact(context, "nontaxable_combat_pay_election", type="money", label="Nontaxable combat pay") or dollars(0)
        se_pre_ira = semantic_value(context, "net_earnings_from_self_employment_before_adjustments", type="money")
        se_opt_ira = semantic_value(context, "self_employment_income_optional_methods_total", type="money")
        if se_pre_ira is not None or se_opt_ira is not None:
            se_ira = (se_pre_ira if se_pre_ira is not None else dollars(0)) + (se_opt_ira if se_opt_ira is not None else dollars(0))
        else:
            se_ira = sched_c + sched_f
        comp_ira = wages_ira + alimony_rec + combat_ira + max(dollars(0), se_ira - se_tax_ded)
        if comp_ira > dollars(0):
            if not any_covered:
                return outcome(
                    "required",
                    reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
                    evidence=[cite_part2],
                )
            earned = semantic_value(context, "total_earned_income", type="money", blank="zero")
            interest = semantic_value(context, "taxable_interest_amount", type="money")
            if interest is None:
                interest = fact(context, "taxable_interest", type="money", label="Taxable interest") or dollars(0)
            dividends = semantic_value(context, "total_ordinary_dividends_amount", type="money")
            if dividends is None:
                dividends = fact(context, "ordinary_dividends", type="money", label="Ordinary dividends") or dollars(0)
            ira_taxable = semantic_value(context, "ira_distributions_taxable_amount", type="money", blank="zero")
            pensions = semantic_value(context, "pensions_and_annuities_taxable_amount", type="money", blank="zero")
            cap_gain = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
            ss_taxable_ira = semantic_value(context, "social_security_benefits_taxable_amount", type="money", blank="zero")
            approx_magi = earned + interest + dividends + ira_taxable + pensions + cap_gain + ss_taxable_ira
            if status in ("single", "head_of_household") or (mfs and lived_apart):
                ira_limit_tp = dollars(89000)
                ira_limit_sp = dollars(89000)
            elif status == "qualifying_surviving_spouse":
                ira_limit_tp = dollars(146000)
                ira_limit_sp = dollars(146000)
            elif mfj:
                ira_limit_tp = dollars(146000) if covered_tp else dollars(246000)
                ira_limit_sp = dollars(146000) if covered_sp else dollars(246000)
            else:
                ira_limit_tp = dollars(10000)
                ira_limit_sp = dollars(10000)
            if (contrib_tp > dollars(0) and approx_magi < ira_limit_tp) or (contrib_sp > dollars(0) and approx_magi < ira_limit_sp):
                return outcome(
                    "required",
                    reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
                    evidence=[cite_part2],
                )

    if status is not None and not mfs:
        interest_paid = (record(context, "student_loan_interest_paid", type="money", label="Interest you paid in 2025 on qualified student loans") or dollars(0))
        if interest_paid > dollars(0):
            claimed_you = fact(context, "taxpayer_actually_claimed_as_dependent_by_another", type="boolean", label="Are you actually claimed as a dependent on another person's 2025 tax return (for example, your parent's return)?")
            claimed_sp = False
            if mfj:
                claimed_sp = fact(context, "spouse_actually_claimed_as_dependent_by_another", type="boolean", label="Is your spouse actually claimed as a dependent on another person's 2025 tax return?")
            if not claimed_you and not claimed_sp:
                sl_excluded = fact(
                    context,
                    "student_loan_files_form_2555_4563_or_excludes_puerto_rico_income",
                    type="boolean",
                    label="Do you file Form 2555 or 4563, or exclude income from sources within Puerto Rico?",
                )
                if sl_excluded:
                    pub_970 = (fact(context, "student_loan_interest_deduction_from_pub_970", type="money", label="Student loan interest deduction figured using Pub. 970") or dollars(0))
                    if pub_970 > dollars(0):
                        return outcome(
                            "required",
                            reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
                            evidence=[cite_part2],
                        )
                else:
                    total_inc = semantic_value(context, "total_income", type="money", blank="zero")
                    sl_ceiling = dollars(200000) if mfj else dollars(100000)
                    if total_inc < sl_ceiling:
                        return outcome(
                            "required",
                            reason="Taxpayer has adjustments to income to report on Schedule 1, Part II",
                            evidence=[cite_part2],
                        )

    return outcome(
        "not_applicable",
        reason="Taxpayer has no additional income, adjustments to income, or Form 1099-K error or loss amounts to report on Schedule 1",
        evidence=[cite_general],
    )
