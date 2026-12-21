@decision_rule(target="ca.form3803", kind="schedule")
def parents_election_child_interest_dividends(context):
    income_limit_quote = instruction(
        "ca.source_documents.2025_3803_instructions.section_0004",
        "Had gross income for 2025 that was less than $13,500.",
    )

    form540_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
    form540_taxable = semantic_value(context, "ca_taxable_income", type="money")
    form540nr_agi = semantic_value(
        context, "ca.form540nr.adjusted_gross_income_all_sources", type="money"
    )
    form540nr_taxable = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    is_form540nr = (
        (form540nr_agi is not None or form540nr_taxable is not None)
        and form540_agi is None
        and form540_taxable is None
    )

    if is_form540nr:
        parent_filing_status = choice(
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
    else:
        parent_filing_status = choice(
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

    is_married_filing = (
        parent_filing_status == "married_filing_jointly"
        or parent_filing_status == "married_filing_separately"
    )
    married_to_other_parent = False
    if is_married_filing:
        married_to_other_parent = fact(
            context,
            "parent_married_or_rdp_to_other_parent",
            type="boolean",
            label="Were you and the child's other parent married to each other or in an RDP for 2025?",
        )

    if married_to_other_parent:
        if parent_filing_status == "married_filing_jointly":
            section_b_evidence = instruction(
                "ca.source_documents.2025_3803_instructions.section_0005",
                "You and the child's other parent were married to each other or in an RDP and you \ufb01le a joint return for 2025.",
            )
        else:
            higher_income_than_other_parent = fact(
                context,
                "parent_has_higher_taxable_income_than_other_parent",
                type="boolean",
                label="Did you have the higher taxable income compared to the child's other parent for 2025?",
            )
            if not higher_income_than_other_parent:
                return outcome(
                    "not_applicable",
                    reason="Married/RDP parent filing separately does not have the higher taxable income.",
                    evidence=[
                        instruction(
                            "ca.source_documents.2025_3803_instructions.section_0005",
                            "You and the child's other parent were married to each other or in an RDP but you \ufb01le separate returns for 2025\nAND you had the higher taxable income.",
                        )
                    ],
                )
            section_b_evidence = instruction(
                "ca.source_documents.2025_3803_instructions.section_0005",
                "You and the child's other parent were married to each other or in an RDP but you \ufb01le separate returns for 2025\nAND you had the higher taxable income.",
            )
    else:
        unmarried_lived_together = fact(
            context,
            "parents_unmarried_lived_together_with_child",
            type="boolean",
            label="Were you and the child's other parent not married or in an RDP, and did you live together with the child during 2025?",
        )
        if unmarried_lived_together:
            higher_income_than_other_parent = fact(
                context,
                "parent_has_higher_taxable_income_than_other_parent",
                type="boolean",
                label="Did you have the higher taxable income compared to the child's other parent for 2025?",
            )
            if not higher_income_than_other_parent:
                return outcome(
                    "not_applicable",
                    reason="Unmarried parent living with the child's other parent does not have the higher taxable income.",
                    evidence=[
                        instruction(
                            "ca.source_documents.2025_3803_instructions.section_0005",
                            "If you and the child's other parent were not married or in an RDP but you lived together during the year with the child,\nyou qualify to make the election only if you are the parent with the higher taxable income.",
                        )
                    ],
                )
            section_b_evidence = instruction(
                "ca.source_documents.2025_3803_instructions.section_0005",
                "If you and the child's other parent were not married or in an RDP but you lived together during the year with the child,\nyou qualify to make the election only if you are the parent with the higher taxable income.",
            )
        else:
            is_custodial_parent = fact(
                context,
                "parent_is_custodial_parent",
                type="boolean",
                label="Did you have custody of the child for most of 2025 (were you the custodial parent)?",
            )
            if not is_custodial_parent:
                return outcome(
                    "not_applicable",
                    reason="Parent was not the custodial parent of the child for most of the year.",
                    evidence=[
                        instruction(
                            "ca.source_documents.2025_3803_instructions.section_0005",
                            "You were unmarried, treated as unmarried for state income tax purposes, or separated from the child's other\nparent by a divorce, separate maintenance decree, or termination of an RDP, and you had custody of your child\nfor most of the year (you were the custodial parent).",
                        )
                    ],
                )
            section_b_evidence = instruction(
                "ca.source_documents.2025_3803_instructions.section_0005",
                "You were unmarried, treated as unmarried for state income tax purposes, or separated from the child's other\nparent by a divorce, separate maintenance decree, or termination of an RDP, and you had custody of your child\nfor most of the year (you were the custodial parent).",
            )
            remarried_or_new_rdp = is_married_filing
            if not remarried_or_new_rdp and parent_filing_status == "head_of_household":
                remarried_or_new_rdp = fact(
                    context,
                    "parent_remarried_or_new_rdp",
                    type="boolean",
                    label="Did you remarry or enter into another RDP with someone other than the child's other parent?",
                )
            if remarried_or_new_rdp:
                if parent_filing_status != "married_filing_jointly":
                    higher_income_than_new_spouse = fact(
                        context,
                        "parent_has_higher_taxable_income_than_new_spouse",
                        type="boolean",
                        label="Did you have higher taxable income than your new spouse/RDP for 2025?",
                    )
                    if not higher_income_than_new_spouse:
                        return outcome(
                            "not_applicable",
                            reason="Remarried custodial parent not filing a joint return does not have higher taxable income than new spouse/RDP.",
                            evidence=[
                                instruction(
                                    "ca.source_documents.2025_3803_instructions.section_0005",
                                    "If you were the custodial parent and you remarried or entered\ninto another RDP, you may make the election on a joint return with your new spouse/RDP (your child's\nstepparent). But if you and your new spouse/RDP do not \ufb01le a joint return, you qualify to make the election only if\nyou had higher taxable income than your new spouse/RDP.",
                                )
                            ],
                        )
                section_b_evidence = instruction(
                    "ca.source_documents.2025_3803_instructions.section_0005",
                    "If you were the custodial parent and you remarried or entered\ninto another RDP, you may make the election on a joint return with your new spouse/RDP (your child's\nstepparent). But if you and your new spouse/RDP do not \ufb01le a joint return, you qualify to make the election only if\nyou had higher taxable income than your new spouse/RDP.",
                )

    child_age_ok = fact(
        context,
        "child_qualifies_age_or_student",
        type="boolean",
        label="Was the child age 18 and under or a full-time student under age 24 at the end of 2025?",
    )
    if not child_age_ok:
        return outcome(
            "not_applicable",
            reason="Child was not under age 19 or a full-time student under age 24 at the end of 2025.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Was under age 19 or a full-time student under age 24 at the end of 2025.",
                )
            ],
        )

    child_required_to_file = fact(
        context,
        "child_required_to_file_return",
        type="boolean",
        label="Is your child required to file a 2025 income tax return?",
    )
    if not child_required_to_file:
        return outcome(
            "not_applicable",
            reason="Child is not required to file a 2025 income tax return.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Is required to \ufb01le a 2025 income tax return.",
                )
            ],
        )

    child_joint_return = fact(
        context,
        "child_files_joint_return",
        type="boolean",
        label="Does the child file a joint return for 2025?",
    )
    if child_joint_return:
        return outcome(
            "not_applicable",
            reason="Child files a joint return for 2025.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Does not \ufb01le a joint return for 2025.",
                )
            ],
        )

    income_only_interest_dividends = fact(
        context,
        "child_income_only_interest_and_dividends",
        type="boolean",
        label="Did the child have income only from interest and dividends, including capital gain distributions?",
    )
    if not income_only_interest_dividends:
        return outcome(
            "not_applicable",
            reason="Child had income other than interest, dividends, and capital gain distributions.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Had income only from interest and dividends, including capital gain distributions.",
                )
            ],
        )

    taxable_interest = fact(
        context,
        "child_taxable_interest_income",
        type="money",
        label="Enter your child’s taxable interest income",
    )
    ordinary_dividends = fact(
        context,
        "child_ordinary_dividends",
        type="money",
        label="Enter your child’s ordinary dividends. If none, enter 0 . If your child received any dividends as a nominee, see instructions",
    )
    capital_gains = fact(
        context,
        "child_capital_gain_distributions",
        type="money",
        label="Enter your child’s capital gain distributions. If your child received any capital gain distributions as a nominee, see instructions",
    )
    if taxable_interest is None:
        taxable_interest = dollars(0)
    if ordinary_dividends is None:
        ordinary_dividends = dollars(0)
    if capital_gains is None:
        capital_gains = dollars(0)
    gross_income = taxable_interest + ordinary_dividends + capital_gains

    if gross_income >= dollars(13500):
        return outcome(
            "not_applicable",
            reason="Child's gross income was not less than $13,500.",
            evidence=[income_limit_quote],
        )

    child_made_estimated_payments = fact(
        context,
        "child_made_estimated_tax_payments",
        type="boolean",
        label="Did your child make estimated tax payments for 2025?",
    )
    if child_made_estimated_payments:
        return outcome(
            "not_applicable",
            reason="Child made estimated tax payments for 2025.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Made no estimated tax payments for 2025.",
                )
            ],
        )

    child_overpayment_applied = fact(
        context,
        "child_prior_year_overpayment_applied",
        type="boolean",
        label="Did your child have any overpayment of tax shown on his or her 2024 return applied to 2025 estimated taxes?",
    )
    if child_overpayment_applied:
        return outcome(
            "not_applicable",
            reason="Child had 2024 overpayment of tax applied to 2025 estimated taxes.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Did not have any overpayment of tax shown on his or her 2024 return applied to the 2025 estimated taxes.",
                )
            ],
        )

    child_tax_withheld = fact(
        context,
        "child_had_tax_withheld",
        type="boolean",
        label="Did your child have state income tax withheld from his or her income (backup withholding)?",
    )
    if child_tax_withheld:
        return outcome(
            "not_applicable",
            reason="Child had state income tax withheld from income.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0004",
                    "Had no state income tax withheld from his or her income (backup withholding).",
                )
            ],
        )

    parent_elected = fact(
        context,
        "parent_elected_ftb_3803",
        type="boolean",
        label="Did the parent elect to include the child's unearned income on the parent's tax return (form FTB 3803)?",
    )
    if parent_elected:
        return outcome(
            "required",
            reason="Parent elected to report child's interest and dividends on parent's tax return.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3803_instructions.section_0006",
                    "To make the election, complete and attach form FTB 3803 to your Form 540 or Form 540NR",
                ),
                section_b_evidence,
                income_limit_quote,
            ],
        )

    return outcome(
        "optional",
        reason="Parent qualifies to elect to report child's interest and dividends on parent's tax return.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3803_instructions.section_0004",
                "Parents may elect to report their child's income on their California income tax return by completing form FTB 3803,",
            ),
            section_b_evidence,
            income_limit_quote,
        ],
    )
