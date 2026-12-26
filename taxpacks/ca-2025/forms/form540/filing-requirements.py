@decision_rule(target="ca.form540", kind="filing")
def form_540_filing_requirement(context):
    full_year_resident = fact(
        context,
        "full_year_resident",
        type="boolean",
        label="Were you and your spouse/RDP residents during the entire year 2025?",
    )
    if not full_year_resident:
        return outcome(
            "not_applicable",
            reason="Taxpayer or spouse was not a California resident for the entire year; Form 540NR must be used instead.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0013",
                    "No. Use Form 540NR.",
                )
            ],
        )

    is_amended = fact(
        context,
        "is_amended_return",
        type="boolean",
        label="Check here if this is an AMENDED return.",
    )
    if is_amended:
        return outcome(
            "must_file",
            reason="Form 540 is used to amend an original or previously filed California resident income tax return.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0087",
                    "Use Form 540 to amend your original or previously ﬁled California resident income tax return.",
                )
            ],
        )

    california_form = choice(
        context,
        "california_filing_form",
        label="California tax return form filed",
        options={
            "form_540_or_540nr": "Form 540 or Form 540NR",
            "form_540_2ez": "Form 540 2EZ",
        },
    )
    if california_form == "form_540_2ez":
        return outcome(
            "not_required",
            reason="Taxpayer elects to file Form 540 2EZ instead of Form 540.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0013",
                    "Form 540 2EZ",
                )
            ],
        )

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

    can_be_claimed_as_dependent = fact(
        context,
        "taxpayer_can_be_claimed_as_dependent",
        type="boolean",
        label="If someone can claim you (or your spouse/RDP) as a dependent, check the box here. See instr.",
    )

    gross_income = fact(
        context,
        "california_gross_income",
        type="money",
        label="California gross income",
    )
    if gross_income is None:
        gross_income = dollars(0)

    if can_be_claimed_as_dependent:
        dep_deduction = semantic_value(context, "deductions", type="money")
        dep_itemized = semantic_value(
            context,
            "itemized_deductions_after_agi_limitation",
            type="money",
            blank="zero",
        )
        if dep_deduction is None or (
            dep_itemized > dollars(0) and dep_deduction == dep_itemized
        ):
            earned_income = fact(
                context,
                "dependent_standard_deduction_earned_income",
                type="money",
                label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2",
            )
            if earned_income is None:
                wages_fb = fact(
                    context,
                    "wages_salaries_tips",
                    type="money",
                    label="Wages, salaries, tips, etc.",
                )
                if wages_fb is not None and wages_fb > dollars(0):
                    earned_income = wages_fb + dollars(450)
                else:
                    earned_income = dollars(0)
            min_std_deduction = dollars(1350)
            if earned_income > min_std_deduction:
                line3_deduction = earned_income
            else:
                line3_deduction = min_std_deduction
            if (
                filing_status == "single"
                or filing_status == "married_filing_separately"
            ):
                max_std_deduction = dollars(5706)
            else:
                max_std_deduction = dollars(11412)
            if line3_deduction < max_std_deduction:
                dep_deduction = line3_deduction
            else:
                dep_deduction = max_std_deduction
            dep_std_cite = instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0026",
                "2. Minimum standard deduction: $1,350.00.\n3. Enter the larger of line 1 or line 2 here.\n4. Enter the amount shown for your ﬁling status:\nSingle or married/RDP ﬁling separately, enter $5,706.\nMarried/RDP ﬁling jointly, head of household, or qualifying surviving\nspouse/RDP, enter $11,412.\n5. Standard deduction. Enter the smaller of line 3 or line 4 here and on Form\n540, line 18.",
            )
        else:
            dep_std_cite = instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                "Dependent of\nanother person –\nAny ﬁling status\n\nAny age\nMore than your standard deduction\n(Use the California Standard Deduction\nWorksheet for Dependents to ﬁgure\nyour standard deduction.)",
            )
        gross_threshold = dep_deduction
        gross_chart_cite = dep_std_cite
        effective_gross_income = gross_income
    else:
        dependent_count = fact(
            context,
            "dependents_count",
            type="whole_number",
            label="Total dependent exemptions",
        )
        if dependent_count is None:
            dependent_count = 0

        senior_count = semantic_value(
            context, "exemptions.senior_count", type="whole_number"
        )

        if (
            filing_status == "married_filing_jointly"
            or filing_status == "married_filing_separately"
        ):
            if (
                filing_status == "married_filing_jointly"
                and senior_count is not None
            ):
                if senior_count <= 0:
                    married_age_group = "under_65_both_spouses"
                elif senior_count == 1:
                    married_age_group = "65_or_older_one_spouse"
                else:
                    married_age_group = "65_or_older_both_spouses"
            else:
                married_age_group = choice(
                    context,
                    "married_age_category_on_12_31_2025",
                    label="Age of you and your spouse/RDP on December 31, 2025",
                    options={
                        "under_65_both_spouses": "Under 65 (both spouses/RDPs)",
                        "65_or_older_one_spouse": "65 or older (one spouse/RDP)",
                        "65_or_older_both_spouses": "65 or older (both spouses/RDPs)",
                    },
                )
            if married_age_group == "under_65_both_spouses":
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "Under 65 (both\nspouses/RDPs)\n\n45,887\n61,720\n73,595",
                )
                if dependent_count <= 0:
                    gross_threshold = dollars(45887)
                elif dependent_count == 1:
                    gross_threshold = dollars(61720)
                else:
                    gross_threshold = dollars(73595)
            elif married_age_group == "65_or_older_both_spouses":
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "65 or older\n(both\nspouses/RDPs)\n\n61,187\n73,062\n82,562",
                )
                if dependent_count <= 0:
                    gross_threshold = dollars(61187)
                elif dependent_count == 1:
                    gross_threshold = dollars(73062)
                else:
                    gross_threshold = dollars(82562)
            else:
                gross_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "65 or older (one\nspouse/RDP)\n\n53,537\n65,412\n74,912",
                )
                if dependent_count <= 0:
                    gross_threshold = dollars(53537)
                elif dependent_count == 1:
                    gross_threshold = dollars(65412)
                else:
                    gross_threshold = dollars(74912)
        else:
            if senior_count is not None:
                if senior_count >= 1:
                    single_age_group = "65_or_older"
                else:
                    single_age_group = "under_65"
            else:
                single_age_group = choice(
                    context,
                    "age_category_on_12_31_2025",
                    label="Your age on December 31, 2025",
                    options={
                        "under_65": "Under 65",
                        "65_or_older": "65 or older",
                    },
                )
            if (
                filing_status == "single"
                or filing_status == "head_of_household"
            ):
                if single_age_group == "under_65":
                    gross_chart_cite = instruction(
                        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                        "Single or Head of\nhousehold\n\nUnder 65\n22,941\n38,774\n50,649",
                    )
                    if dependent_count <= 0:
                        gross_threshold = dollars(22941)
                    elif dependent_count == 1:
                        gross_threshold = dollars(38774)
                    else:
                        gross_threshold = dollars(50649)
                else:
                    gross_chart_cite = instruction(
                        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                        "65 or older\n30,591\n42,466\n51,966",
                    )
                    if dependent_count <= 0:
                        gross_threshold = dollars(30591)
                    elif dependent_count == 1:
                        gross_threshold = dollars(42466)
                    else:
                        gross_threshold = dollars(51966)
            else:
                if single_age_group == "under_65":
                    gross_chart_cite = instruction(
                        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                        "Under 65\nN/A\n38,774\n50,649",
                    )
                    if dependent_count <= 1:
                        gross_threshold = dollars(38774)
                    else:
                        gross_threshold = dollars(50649)
                else:
                    gross_chart_cite = instruction(
                        "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                        "Qualifying\nsurviving\nspouse/RDP\n\n65 or older\nN/A\n42,466\n51,966",
                    )
                    if dependent_count <= 1:
                        gross_threshold = dollars(42466)
                    else:
                        gross_threshold = dollars(51966)

        if filing_status == "married_filing_separately":
            spouse_gross_income = fact(
                context,
                "spouse_california_gross_income",
                type="money",
                label="Spouse's/RDP's California gross income (combined for married/RDP filing separately)",
            )
            if spouse_gross_income is None:
                spouse_gross_income = dollars(0)
            effective_gross_income = gross_income + spouse_gross_income
        else:
            effective_gross_income = gross_income

    if effective_gross_income > gross_threshold:
        return outcome(
            "must_file",
            reason="Gross income exceeds the California gross income filing threshold.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "If yes, you have a ﬁling requirement.",
                ),
                gross_chart_cite,
            ],
        )

    ca_agi = semantic_value(
        context,
        "ca_adjusted_gross_income",
        type="money",
        blank="zero",
    )

    if can_be_claimed_as_dependent:
        agi_threshold = gross_threshold
        agi_chart_cite = gross_chart_cite
        effective_agi = ca_agi
    else:
        if (
            filing_status == "married_filing_jointly"
            or filing_status == "married_filing_separately"
        ):
            if married_age_group == "under_65_both_spouses":
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "Under 65 (both\nspouses/RDPs)\n\n36,711\n52,544\n64,419",
                )
                if dependent_count <= 0:
                    agi_threshold = dollars(36711)
                elif dependent_count == 1:
                    agi_threshold = dollars(52544)
                else:
                    agi_threshold = dollars(64419)
            elif married_age_group == "65_or_older_both_spouses":
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "65 or older\n(both\nspouses/RDPs)\n\n52,011\n63,886\n73,386",
                )
                if dependent_count <= 0:
                    agi_threshold = dollars(52011)
                elif dependent_count == 1:
                    agi_threshold = dollars(63886)
                else:
                    agi_threshold = dollars(73386)
            else:
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "65 or older (one\nspouse/RDP)\n\n44,361\n56,236\n65,736",
                )
                if dependent_count <= 0:
                    agi_threshold = dollars(44361)
                elif dependent_count == 1:
                    agi_threshold = dollars(56236)
                else:
                    agi_threshold = dollars(65736)
        elif (
            filing_status == "single"
            or filing_status == "head_of_household"
        ):
            if single_age_group == "under_65":
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "Single or Head of\nhousehold\n\nUnder 65\n18,353\n34,186\n46,061",
                )
                if dependent_count <= 0:
                    agi_threshold = dollars(18353)
                elif dependent_count == 1:
                    agi_threshold = dollars(34186)
                else:
                    agi_threshold = dollars(46061)
            else:
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "65 or older\n26,003\n37,878\n47,378",
                )
                if dependent_count <= 0:
                    agi_threshold = dollars(26003)
                elif dependent_count == 1:
                    agi_threshold = dollars(37878)
                else:
                    agi_threshold = dollars(47378)
        else:
            if single_age_group == "under_65":
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "Qualifying\nsurviving\nspouse/RDP\n\nUnder 65\nN/A\n34,186\n46,061",
                )
                if dependent_count <= 1:
                    agi_threshold = dollars(34186)
                else:
                    agi_threshold = dollars(46061)
            else:
                agi_chart_cite = instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "65 or older\nN/A\n37,878\n47,378",
                )
                if dependent_count <= 1:
                    agi_threshold = dollars(37878)
                else:
                    agi_threshold = dollars(47378)

        if filing_status == "married_filing_separately":
            spouse_ca_agi = fact(
                context,
                "spouse_ca_adjusted_gross_income",
                type="money",
                label="Spouse's/RDP's California adjusted gross income (combined for married/RDP filing separately)",
            )
            if spouse_ca_agi is None:
                spouse_ca_agi = dollars(0)
            effective_agi = ca_agi + spouse_ca_agi
        else:
            effective_agi = ca_agi

    if effective_agi > agi_threshold:
        return outcome(
            "must_file",
            reason="Adjusted gross income exceeds the California adjusted gross income filing threshold.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "If yes, you have a ﬁling requirement.",
                ),
                agi_chart_cite,
            ],
        )

    total_tax = semantic_value(context, "total_tax", type="money", blank="zero")
    additional_tax = semantic_value(
        context, "additional_tax", type="money", blank="zero"
    )
    form540_amt = semantic_value(
        context, "form540.alternative_minimum_tax", type="money", blank="zero"
    )
    schedule_p_amt = semantic_value(
        context, "alternative_minimum_tax", type="money", blank="zero"
    )
    other_taxes = semantic_value(
        context, "other_taxes_and_credit_recapture", type="money", blank="zero"
    )
    tax_from_ftb_3800 = semantic_value(
        context, "tax_from_ftb_3800", type="boolean"
    )

    if tax_from_ftb_3800 is not None and tax_from_ftb_3800:
        return outcome(
            "must_file",
            reason="Taxpayer is subject to Form FTB 3800 tax computation for children with unearned income.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0006",
                    "For each child under age 19 or full-time\nstudent under age 24 who received more than $2,700 of unearned income in 2025,\ncomplete Form 540 and form FTB 3800, Tax Computation for Certain Children with\nUnearned Income, to ﬁgure the tax on a separate Form 540 for your child.",
                ),
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0007",
                    "If you have a tax liability for 2025 or owe any of the following taxes for 2025, you\nmust ﬁle Form 540.",
                ),
            ],
        )

    if (
        total_tax > dollars(0)
        or additional_tax > dollars(0)
        or form540_amt > dollars(0)
        or schedule_p_amt > dollars(0)
        or other_taxes > dollars(0)
    ):
        return outcome(
            "must_file",
            reason="Taxpayer has a 2025 California tax liability or owes additional tax, alternative minimum tax, or other taxes and credit recapture.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "If yes, you have a ﬁling requirement.",
                ),
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0007",
                    "If you have a tax liability for 2025 or owe any of the following taxes for 2025, you\nmust ﬁle Form 540.",
                ),
            ],
        )

    has_other_filing_requirement_situations = fact(
        context,
        "has_other_filing_requirement_situations",
        type="boolean",
        label="Do the instructions for 'Requirements for Children with Unearned Income' or 'Other Situations When You Must File' apply to you?",
    )
    if has_other_filing_requirement_situations:
        return outcome(
            "must_file",
            reason="Taxpayer has a filing requirement under requirements for children with unearned income or other situations when you must file.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                    "If yes, you have a ﬁling requirement.",
                ),
                instruction(
                    "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0007",
                    "If you have a tax liability for 2025 or owe any of the following taxes for 2025, you\nmust ﬁle Form 540.",
                ),
            ],
        )

    return outcome(
        "not_required",
        reason="Taxpayer does not meet the income thresholds, owes no California tax, and has no other California filing requirement.",
        evidence=[
            instruction(
                "ca.source_documents.2025_personal_income_tax_booklet_california_forms_instructions_540_ftb_ca_gov.section_0005",
                "Step 4: Are you married/RDP ﬁling separately with separate property income? If no,\nyou do not have a ﬁling requirement. If yes, prepare a tax return. If you owe tax, you\nhave a ﬁling requirement.",
            ),
            gross_chart_cite,
            agi_chart_cite,
        ],
    )
