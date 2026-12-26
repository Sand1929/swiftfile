@decision_rule(target="va.form760py", kind="filing")
def form760py_filing_requirement(context):
    is_part_year = fact(
        context,
        "is_part_year_resident",
        type="boolean",
        label="Were you (or your spouse, if filing jointly or combined) a part-year Virginia resident in 2025?",
    )
    if is_part_year is False:
        return outcome(
            "not_applicable",
            reason="Neither taxpayer nor spouse was a part-year Virginia resident in 2025",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0015",
                    "You may be a part-year resident if your residency in Virginia\nbegan or ended during the taxable year.",
                ),
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0016",
                    "As a general rule, part-year residents file Form 760PY. If 1\nspouse is a full-year resident and the other is a part-year\nresident, the couple may file together on Form 760PY.",
                ),
            ],
        )

    scra_exempt = fact(
        context,
        "scra_other_state_election_exempt",
        type="boolean",
        label="Are you a military servicemember or spouse electing another state under SCRA with no non-SCRA part-year Virginia resident filing requirement in 2025?",
    )
    if scra_exempt:
        return outcome(
            "not_required",
            reason="Electing another state under SCRA with no non-SCRA part-year Virginia resident filing requirement",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0015",
                    "If the servicemember begins or ceases to serve in compliance\nwith military orders during the taxable year you may be\nrequired to file Form 760PY, Part-Year Resident Income\nTax Return.",
                ),
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0015",
                    "If the servicemember marries or divorces during the taxable\nyear and a state other than Virginia is elected under SCRA,\na Form 760PY is not required for such year for either the\nservicemember or their former spouse.",
                ),
            ],
        )

    all_va_income = fact(
        context,
        "all_income_from_virginia_sources_or_while_va_resident",
        type="boolean",
        label="Was all of your 2025 income from Virginia sources or received while you were a Virginia resident?",
    )
    if all_va_income:
        return outcome(
            "not_applicable",
            reason="All income was from Virginia sources or received while a Virginia resident, so Form 760 applies instead of Form 760PY",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0016",
                    "File Form 760 if you are a part-year resident and all of your\nincome came from Virginia sources or was received while\nyou were a Virginia resident.",
                )
            ],
        )

    status = choice(
        context,
        "filing_status",
        label="Filing Status",
        options={
            "single": "1",
            "married_filing_jointly": "2",
            "married_filing_separately": "3",
            "married_filing_combined": "4",
        },
    )
    if status is None:
        return outcome(
            "not_required",
            reason="Filing status has not been answered",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0027",
                    "Enter the correct number in the box to identify your filing\nstatus.",
                )
            ],
        )

    threshold = lookup(
        context,
        "va.form760py.filing_threshold",
        keys=[status],
        type="money",
        column="filing_threshold",
    )
    if threshold is None:
        return outcome(
            "not_required",
            reason="Filing status has not been answered",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0027",
                    "Enter the correct number in the box to identify your filing\nstatus.",
                )
            ],
        )

    vagi_a = semantic_value(
        context,
        "part_year_virginia_adjusted_gross_income",
        type="money",
        blank="zero",
    )

    if status == "married_filing_combined":
        vagi_b = semantic_value(
            context,
            "spouse_virginia_adjusted_gross_income",
            type="money",
            blank="zero",
        )
        vagi = vagi_a + vagi_b
    else:
        vagi = vagi_a

    if vagi >= threshold:
        if status == "married_filing_combined":
            return outcome(
                "must_file",
                reason="Combined Virginia Adjusted Gross Income meets or exceeds the filing threshold",
                evidence=[
                    instruction(
                        "va.source_documents.2025_form_760py_instructions.section_0014",
                        "If your Virginia Adjusted Gross Income (VAGI) is at or above\nthe threshold amount shown in the following table, you\nare required to file.",
                    ),
                    instruction(
                        "va.source_documents.2025_form_760py_instructions.section_0031",
                        "* When filing a combined return, compare the\nthreshold to the total of Columns A and B, Line 10.",
                    ),
                ],
            )
        return outcome(
            "must_file",
            reason="Virginia Adjusted Gross Income meets or exceeds the filing threshold",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0014",
                    "If your Virginia Adjusted Gross Income (VAGI) is at or above\nthe threshold amount shown in the following table, you\nare required to file.",
                )
            ],
        )

    overpayment = semantic_value(
        context,
        "overpayment_amount",
        type="money",
        blank="zero",
    )
    total_payments = semantic_value(
        context,
        "part_year_total_payments_and_credits",
        type="money",
        blank="zero",
    )
    if overpayment > dollars(0) or total_payments > dollars(0):
        return outcome(
            "must_file",
            reason="Filing Form 760PY is required to claim a refund of Virginia income tax withheld or estimated tax paid",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0014",
                    "If you are not required to file, but you had Virginia\nincome tax withheld or made estimated payments, you\nare entitled to a refund of the amount withheld or paid.\nYou must file a return to get a refund.",
                ),
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0031",
                    "If the amount on Line 10 is less than the amount shown below\nfor your filing status, your Virginia income tax is $0.00 and\nyou are entitled to a refund of any withholding or estimated\ntax paid.",
                ),
            ],
        )

    if status == "married_filing_combined":
        return outcome(
            "not_required",
            reason="Combined Virginia Adjusted Gross Income is less than the filing threshold and no overpayment or payments and credits are reported",
            evidence=[
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0031",
                    "If the amount on Line 10 is less than the amount shown below\nfor your filing status, your Virginia income tax is $0.00 and\nyou are entitled to a refund of any withholding or estimated\ntax paid.",
                ),
                instruction(
                    "va.source_documents.2025_form_760py_instructions.section_0031",
                    "* When filing a combined return, compare the\nthreshold to the total of Columns A and B, Line 10.",
                ),
            ],
        )

    return outcome(
        "not_required",
        reason="Virginia Adjusted Gross Income is less than the filing threshold and no overpayment or payments and credits are reported",
        evidence=[
            instruction(
                "va.source_documents.2025_form_760py_instructions.section_0031",
                "If the amount on Line 10 is less than the amount shown below\nfor your filing status, your Virginia income tax is $0.00 and\nyou are entitled to a refund of any withholding or estimated\ntax paid.",
            )
        ],
    )
