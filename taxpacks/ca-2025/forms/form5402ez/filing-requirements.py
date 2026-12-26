@decision_rule(target="ca.form5402ez", kind="filing")
def form_540_2ez_filing_requirement(context):
    full_year_resident = fact(
        context,
        "full_year_resident",
        type="boolean",
        label="Were you and your spouse/RDP residents during the entire year 2025?",
    )
    if not full_year_resident:
        nr_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
            "If you are a nonresident or part-year resident, get Form 540NR, California\nNonresident or Part-Year Resident Income Tax Return.",
        )
        return outcome(
            "not_applicable",
            reason="Taxpayer was not a full-year California resident; Form 540NR applies instead of Form 540 2EZ.",
            evidence=[nr_cite],
        )

    filing_form = choice(
        context,
        "california_filing_form",
        label="California tax return form filed",
        options={
            "form_540_or_540nr": "Form 540 or Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if filing_form != "form_540_2ez":
        form540_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
            "download and print Form 540, California\nResident Income Tax Return",
        )
        return outcome(
            "not_required",
            reason="Taxpayer is filing Form 540 (or Form 540NR) rather than Form 540 2EZ.",
            evidence=[form540_cite],
        )

    # The simplified return cannot represent these amounts. Check individual
    # components before netting: offsetting entries do not restore eligibility.
    unsupported = fact(context, "did_not_itemize_federal_itemize_california", type="boolean", label="Itemizing in California")
    entry_1 = fact(context, "ca_estimated_tax_payments_other", type="money", label="Estimated and other payments")
    if entry_1 is not None and entry_1 != dollars(0):
        unsupported = True
    entry_2 = fact(context, "withholding_form_592b_or_593", type="money", label="Withholding on Forms 592-B or 593")
    if entry_2 is not None and entry_2 != dollars(0):
        unsupported = True
    entry_3 = fact(context, "ira_deduction_federal", type="money", label="IRA deduction")
    if entry_3 is not None and entry_3 != dollars(0):
        unsupported = True
    entry_4 = fact(context, "student_loan_interest_deduction_federal", type="money", label="Student loan interest deduction")
    if entry_4 is not None and entry_4 != dollars(0):
        unsupported = True
    entry_5 = fact(context, "deductible_part_of_self_employment_tax_federal", type="money", label="Deductible self-employment tax")
    if entry_5 is not None and entry_5 != dollars(0):
        unsupported = True
    entry_6 = fact(context, "business_income_or_loss_federal", type="money", label="Business income or loss")
    if entry_6 is not None and entry_6 != dollars(0):
        unsupported = True
    entry_7 = fact(context, "other_gains_or_losses_federal", type="money", label="Other gains or losses")
    if entry_7 is not None and entry_7 != dollars(0):
        unsupported = True
    entry_8 = fact(context, "farm_income_or_loss_federal", type="money", label="Farm income or loss")
    if entry_8 is not None and entry_8 != dollars(0):
        unsupported = True
    entry_9 = fact(context, "capital_gain_or_loss_federal", type="money", label="Capital gain or loss")
    if entry_9 is not None and entry_9 != dollars(0):
        unsupported = True
    entry_10 = fact(
        context,
        "rental_real_estate_royalties_partnerships_s_corporations_trusts_federal",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts, etc.",
    )
    if entry_10 is not None and entry_10 != dollars(0):
        unsupported = True
    entry_11 = fact(context, "alimony_received_federal", type="money", label="Alimony received")
    if entry_11 is not None and entry_11 != dollars(0):
        unsupported = True
    entry_12 = fact(context, "other_income_federal", type="money", label="Other income")
    if entry_12 is not None and entry_12 != dollars(0):
        unsupported = True
    entry_13 = fact(context, "health_savings_account_deduction_federal", type="money", label="HSA deduction")
    if entry_13 is not None and entry_13 != dollars(0):
        unsupported = True
    entry_14 = fact(context, "educator_expenses_federal", type="money", label="Educator expenses")
    if entry_14 is not None and entry_14 != dollars(0):
        unsupported = True
    entry_15 = fact(context, "alimony_paid_federal", type="money", label="Alimony paid")
    if entry_15 is not None and entry_15 != dollars(0):
        unsupported = True
    entry_16 = fact(
        context,
        "penalty_on_early_withdrawal_of_savings_federal",
        type="money",
        label="Penalty on early withdrawal of savings",
    )
    if entry_16 is not None and entry_16 != dollars(0):
        unsupported = True
    # Disqualify federal+CA itemizers when itemized deductions exceed the California standard deduction
    item_mortgage = fact(
        context,
        "home_mortgage_interest_and_points_form_1098_federal",
        type="money",
        label="Home mortgage interest and points (Form 1098)",
    )
    item_re_tax = fact(
        context,
        "state_and_local_real_estate_taxes_federal",
        type="money",
        label="State and local real estate taxes",
    )
    item_charity = fact(
        context,
        "gifts_by_cash_or_check_federal",
        type="money",
        label="Gifts by cash or check",
    )
    item_sum = (
        (item_mortgage if item_mortgage is not None and item_mortgage > dollars(0) else dollars(0))
        + (item_re_tax if item_re_tax is not None and item_re_tax > dollars(0) else dollars(0))
        + (item_charity if item_charity is not None and item_charity > dollars(0) else dollars(0))
    )
    sched_ca_itemized = semantic_value(context, "itemized_deductions_after_agi_limitation", type="money")
    if sched_ca_itemized is not None and sched_ca_itemized > item_sum:
        item_sum = sched_ca_itemized
    fs_for_item = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    std_ded_2ez = dollars(5706) if fs_for_item == "single" else dollars(11412)
    if item_sum > std_ded_2ez:
        unsupported = True
    # Disqualifying credits / schedules not supported on Form 540 2EZ
    if election(context, "claim_child_and_dependent_care_credit", label="Claim child and dependent care credit"):
        unsupported = True
    if election(context, "claim_other_state_tax_credit", label="Claim other state tax credit"):
        unsupported = True
    if fact(context, "has_qualifying_ca_child_adoption_2025", type="boolean", label="Has qualifying child adoption"):
        unsupported = True
    if fact(context, "qualified_hoh_2023_or_2024_deceased_qualifying_person", type="boolean", label="Qualified for Senior HoH credit"):
        unsupported = True
    if fact(context, "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement", type="boolean", label="Qualified for JCHoH credit"):
        unsupported = True
    if fact(context, "furnished_over_half_dependent_parent_home", type="boolean", label="Qualified for Dependent Parent credit"):
        unsupported = True
    if fact(context, "has_repealed_credit_carryover", type="boolean", label="Has repealed credit carryover"):
        unsupported = True
    if fact(context, "received_current_year_pte_elective_tax_credit", type="boolean", label="Received PTE elective tax credit"):
        unsupported = True
    if unsupported:
        return outcome(
            "not_required",
            reason="Use Form 540 for other income sources, adjustments, itemization or other payments.",
            evidence=[
                instruction("ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003", "Types of\nIncome"),
                instruction("ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003", "No adjustments to total income, such as student loan interest\ndeduction, IRA deduction, etc."),
                instruction("ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003", "Standard deduction only."),
                instruction("ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003", "Only withholding shown on federal Form(s) W-2 and 1099-R"),
            ],
        )

    tp_blind = fact(
        context,
        "taxpayer_is_blind",
        type="boolean",
        label="Taxpayer is blind",
    )
    sp_blind = fact(
        context,
        "spouse_is_blind",
        type="boolean",
        label="Spouse/RDP is blind",
    )
    if tp_blind or sp_blind:
        blind_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
            "Not blind",
        )
        return outcome(
            "not_required",
            reason="Blind taxpayers do not qualify to use Form 540 2EZ and must file Form 540.",
            evidence=[blind_cite],
        )

    filing_status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if (
        filing_status != "single"
        and filing_status != "married_filing_jointly"
        and filing_status != "head_of_household"
        and filing_status != "qualifying_surviving_spouse"
    ):
        mfs_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0009",
            "You are married/RDP and ﬁle a separate tax return. Get Form 540 online at\nftb.ca.gov/forms",
        )
        return outcome(
            "not_required",
            reason="Filing status is not eligible for Form 540 2EZ; use Form 540.",
            evidence=[mfs_cite],
        )

    line16_income = semantic_value(context, "total_income", type="money", blank="zero")

    if filing_status == "single" or filing_status == "head_of_household":
        income_limit_single_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
            "$100,000 or less (single or head of household)",
        )
        if line16_income > dollars(100000):
            return outcome(
                "not_required",
                reason="Total income exceeds $100,000 for Single or Head of Household; taxpayer does not qualify for Form 540 2EZ and must use Form 540.",
                evidence=[income_limit_single_cite],
            )
    else:
        income_limit_mfj_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
            "$200,000 or less (married/RDP ﬁling jointly or qualifying\nsurviving spouse/RDP)",
        )
        if line16_income > dollars(200000):
            return outcome(
                "not_required",
                reason="Total income exceeds $200,000 for Married/RDP filing jointly or Qualifying surviving spouse/RDP; taxpayer does not qualify for Form 540 2EZ and must use Form 540.",
                evidence=[income_limit_mfj_cite],
            )

    dependents_count = fact(
        context,
        "dependents_count",
        type="whole_number",
        label="Dependents: (Do not include yourself or your spouse/RDP) Enter number of dependents here.",
    )
    num_dependents = 0
    if dependents_count is not None:
        num_dependents = dependents_count

    dep_limit_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
        "Dependents\n0 – 3 allowed",
    )
    dep_limit_line8_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0018",
        "If you claim more than three dependents, get Form 540 online at ftb.ca.gov/forms",
    )
    if num_dependents > 3:
        return outcome(
            "not_required",
            reason="Claiming more than 3 dependents disqualifies use of Form 540 2EZ; use Form 540.",
            evidence=[dep_limit_cite, dep_limit_line8_cite],
        )

    can_be_claimed = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
    )
    if can_be_claimed:
        dep_own_dep_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
            "Note: You cannot use Form 540 2EZ if you can be claimed as a dependent and any\nof the following are true:\n\nYou have a dependent of your own.",
        )
        if num_dependents > 0:
            return outcome(
                "not_required",
                reason="Taxpayer can be claimed as a dependent and claims a dependent of their own; Form 540 2EZ cannot be used.",
                evidence=[dep_own_dep_cite],
            )

        if filing_status == "single":
            dep_inc_single_cite = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
                "You are single and your total income is less than or equal to $18,956.",
            )
            if line16_income <= dollars(18956):
                return outcome(
                    "not_required",
                    reason="Single taxpayer who can be claimed as a dependent with total income of $18,956 or less cannot use Form 540 2EZ; use Form 540.",
                    evidence=[dep_own_dep_cite, dep_inc_single_cite],
                )
        elif filing_status == "head_of_household":
            dep_inc_hoh_cite = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
                "You are head of household and your total income is less than or equal to\n$26,762.",
            )
            if line16_income <= dollars(26762):
                return outcome(
                    "not_required",
                    reason="Head of household taxpayer who can be claimed as a dependent with total income of $26,762 or less cannot use Form 540 2EZ; use Form 540.",
                    evidence=[dep_own_dep_cite, dep_inc_hoh_cite],
                )
        else:
            dep_inc_mfj_cite = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
                "You are married/RDP ﬁling jointly or a qualifying surviving spouse/RDP and\nyour total income is less than or equal to $37,862.",
            )
            if line16_income <= dollars(37862):
                return outcome(
                    "not_required",
                    reason="Married/RDP filing jointly or Qualifying surviving spouse/RDP taxpayer who can be claimed as a dependent with total income of $37,862 or less cannot use Form 540 2EZ; use Form 540.",
                    evidence=[dep_own_dep_cite, dep_inc_mfj_cite],
                )

        total_wages = fact(
            context,
            "total_wages",
            type="money",
            label="9 Total wages (federal Form W-2, box 16). See instructions.",
        )
        wages = dollars(0)
        if total_wages is not None:
            wages = total_wages

        if filing_status == "single":
            dep_wage_single_cite = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0016",
                "Note: You cannot use Form 540 2EZ if your total wages are less than the following\namounts based on your ﬁling status:\n\nSingle: $5,256",
            )
            if wages < dollars(5256):
                return outcome(
                    "not_required",
                    reason="Single taxpayer who can be claimed as a dependent with total wages under $5,256 cannot use Form 540 2EZ; use Form 540.",
                    evidence=[dep_wage_single_cite],
                )
        else:
            dep_wage_other_cite = instruction(
                "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0016",
                "Married/RDP ﬁling jointly, head of household, or qualifying surviving\nspouse/RDP: $10,962",
            )
            if wages < dollars(10962):
                return outcome(
                    "not_required",
                    reason="Taxpayer who can be claimed as a dependent with total wages under $10,962 cannot use Form 540 2EZ; use Form 540.",
                    evidence=[dep_wage_other_cite],
                )

    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Check here if this is an AMENDED return.",
    )
    if is_amended:
        amended_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0067",
            "Use Form 540 2EZ to amend your original or previously ﬁled California resident\nincome tax return. Check the box at the top of Form 540 2EZ indicating AMENDED\nreturn.",
        )
        return outcome(
            "must_file",
            reason="Taxpayer qualifies for Form 540 2EZ and is filing an amended California resident return.",
            evidence=[amended_cite],
        )

    ca_gross_income = fact(
        context,
        "california_gross_income",
        type="money",
        label="California gross income",
    )
    gross_income = line16_income
    if ca_gross_income is not None:
        gross_income = ca_gross_income

    step1 = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0004",
        "If yes, you have a ﬁling requirement. If no, go to Step 2.",
    )
    step2 = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0006",
        "If yes, you have a ﬁling requirement. If no,\nyou do not have a ﬁling requirement.",
    )

    if can_be_claimed:
        gross_chart_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
            "Dependent of\nanother person\n\nAny age\nMore than your standard deduction,\nsee Frequently Asked Questions,\n\nquestion 1.",
        )
        agi_chart_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
            "Dependent of\nanother person\n— Any ﬁling\nstatus\n\nAny age\nMore than your standard deduction,\nsee Frequently Asked Questions,\nquestion 1.",
        )
        age_or_dep_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0076",
            "Single: $5,256\nMarried/RDP ﬁling jointly, head of household, or qualifying surviving\nspouse/RDP: $10,962\nThe amounts above represent the standard deduction minus $450.",
        )
        if filing_status == "single":
            std_deduction = dollars(5256) + dollars(450)
        else:
            std_deduction = dollars(10962) + dollars(450)
        gross_threshold = std_deduction
        agi_threshold = std_deduction
    else:
        age_or_dep_cite = instruction(
            "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0017",
            "If you (or if married/RDP, your spouse/RDP) are 65 years of age or older, enter 1; if\nboth are 65 years of age or older, enter 2.",
        )
        senior_exemption_count = semantic_value(
            context,
            "senior_exemption_count",
            type="whole_number",
        )
        senior_count = 0
        if senior_exemption_count is not None:
            senior_count = senior_exemption_count

        if filing_status == "single" or filing_status == "head_of_household":
            if senior_count >= 1:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "65 or older\n30,591\n42,466\n51,966",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "65 or older\n26,003\n37,878\n47,378",
                )
                if num_dependents == 0:
                    gross_threshold = dollars(30591)
                    agi_threshold = dollars(26003)
                elif num_dependents == 1:
                    gross_threshold = dollars(42466)
                    agi_threshold = dollars(37878)
                else:
                    gross_threshold = dollars(51966)
                    agi_threshold = dollars(47378)
            else:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "Under 65\n22,941\n38,774\n50,649",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "Under 65\n18,353\n34,186\n46,061",
                )
                if num_dependents == 0:
                    gross_threshold = dollars(22941)
                    agi_threshold = dollars(18353)
                elif num_dependents == 1:
                    gross_threshold = dollars(38774)
                    agi_threshold = dollars(34186)
                else:
                    gross_threshold = dollars(50649)
                    agi_threshold = dollars(46061)
        elif filing_status == "married_filing_jointly":
            if senior_count >= 2:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "65 or older (both\nspouses/RDPs)\n\n61,187\n73,062\n82,562",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "65 or older (both\nspouses/RDPs)\n\n52,011\n63,886\n73,386",
                )
                if num_dependents == 0:
                    gross_threshold = dollars(61187)
                    agi_threshold = dollars(52011)
                elif num_dependents == 1:
                    gross_threshold = dollars(73062)
                    agi_threshold = dollars(63886)
                else:
                    gross_threshold = dollars(82562)
                    agi_threshold = dollars(73386)
            elif senior_count == 1:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "65 or older (one\nspouse/RDP)\n\n53,537\n65,412\n74,912",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "65 or older (one\nspouse/RDP)\n\n44,361\n56,236\n65,736",
                )
                if num_dependents == 0:
                    gross_threshold = dollars(53537)
                    agi_threshold = dollars(44361)
                elif num_dependents == 1:
                    gross_threshold = dollars(65412)
                    agi_threshold = dollars(56236)
                else:
                    gross_threshold = dollars(74912)
                    agi_threshold = dollars(65736)
            else:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "Under 65 (both\nspouses/RDPs)\n\n45,887\n61,720\n73,595",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "Under 65 (both\nspouses/RDPs)\n\n36,711\n52,544\n64,419",
                )
                if num_dependents == 0:
                    gross_threshold = dollars(45887)
                    agi_threshold = dollars(36711)
                elif num_dependents == 1:
                    gross_threshold = dollars(61720)
                    agi_threshold = dollars(52544)
                else:
                    gross_threshold = dollars(73595)
                    agi_threshold = dollars(64419)
        else:
            if senior_count >= 1:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "65 or older\nN/A\n42,466\n51,966",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "65 or older\nN/A\n37,878\n47,378",
                )
                if num_dependents >= 2:
                    gross_threshold = dollars(51966)
                    agi_threshold = dollars(47378)
                else:
                    gross_threshold = dollars(42466)
                    agi_threshold = dollars(37878)
            else:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0005",
                    "Under 65\nN/A\n38,774\n50,649",
                )
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0007",
                    "Under 65\nN/A\n34,186\n46,061",
                )
                if num_dependents >= 2:
                    gross_threshold = dollars(50649)
                    agi_threshold = dollars(46061)
                else:
                    gross_threshold = dollars(38774)
                    agi_threshold = dollars(34186)

    if gross_income > gross_threshold:
        return outcome(
            "must_file",
            reason="California gross income exceeds the Step 1 California Gross Income chart threshold.",
            evidence=[step1, gross_chart_cite, age_or_dep_cite],
        )

    if line16_income > agi_threshold:
        return outcome(
            "must_file",
            reason="California adjusted gross income (Line 16 total income) exceeds the Step 2 California Adjusted Gross Income chart threshold.",
            evidence=[step1, step2, agi_chart_cite, age_or_dep_cite],
        )

    withholding_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0006",
        "If you do not have a ﬁling requirement, you\nmust ﬁle a tax return to claim your withholding.",
    )
    withheld = fact(
        context,
        "total_tax_withheld",
        type="money",
        label="22 Total tax withheld (federal Form W-2, box 17 or federal Form 1099-R, box 14).",
    )
    if withheld is not None and withheld > dollars(0):
        return outcome(
            "must_file",
            reason="No income-based filing requirement, but filing is recommended to claim a refund of California tax withheld.",
            evidence=[step2, gross_chart_cite, agi_chart_cite, age_or_dep_cite, withholding_cite],
        )

    credit_cite = instruction(
        "ca.source_documents.2025_form_540_2ez_personal_income_tax_booklet_california_forms_instructions_ftb_ca_gov.section_0003",
        "Refundable California Earned Income Tax Credit\nRefundable Young Child Tax Credit\nRefundable Foster Youth Tax Credit",
    )
    eitc = semantic_value(context, "california_earned_income_tax_credit", type="money", blank="zero")
    yctc = semantic_value(context, "young_child_tax_credit", type="money", blank="zero")
    fytc = semantic_value(context, "foster_youth_tax_credit", type="money", blank="zero")
    if eitc > dollars(0) or yctc > dollars(0) or fytc > dollars(0):
        return outcome(
            "must_file",
            reason="No income-based filing requirement, but filing is recommended to claim a refund of a refundable credit (EITC, YCTC, or FYTC).",
            evidence=[step2, gross_chart_cite, agi_chart_cite, age_or_dep_cite, credit_cite],
        )

    return outcome(
        "not_required",
        reason="Neither the California gross income nor adjusted gross income filing threshold is exceeded, and there is no withholding or refundable credit to claim.",
        evidence=[step1, step2, gross_chart_cite, agi_chart_cite, age_or_dep_cite],
    )
