@field_rule(target="ca.source_documents.2025_5805.page_1.field_1", type="text", mode="calculated", provides="ca.form5805.name_as_shown_on_return")
def name_as_shown_on_return(context):
    source = embedded("Name(s) as shown on return")
    return_form_type = choice(
        context,
        "ca.form5805.return_form_type",
        label="California return form",
        description="California tax return to which form FTB 5805 is attached",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form_type == "form_540":
        taxpayer_name = semantic_value(context, "taxpayer.name", type="text")
    elif return_form_type == "form_540nr":
        taxpayer_name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    elif return_form_type == "form_541":
        taxpayer_name = fact(
            context,
            "ca.form5805.form_541_entity_name",
            type="text",
            label="Estate or trust name (Form 541)",
        )
    else:
        return no_value(evidence=[source])
    if taxpayer_name is None or taxpayer_name == "":
        return no_value(evidence=[source])
    return value(taxpayer_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805.page_1.field_2",
    type="text",
    mode="calculated",
    provides="ca.form5805.taxpayer_identification_number",
)
def taxpayer_identification_number(context):
    return_form_type = choice(
        context,
        "ca.form5805.return_form_type",
        label="California return form",
        description="California tax return to which form FTB 5805 is attached",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    tin_label = embedded("SSN, ITIN, or FEIN")
    attach_note = embedded("Attach this form to the back of your Form 540, Form 540NR, or Form 541.")
    if return_form_type == "form_540":
        tin = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
            description="Primary taxpayer SSN or ITIN shown on Form 540",
        )
    elif return_form_type == "form_540nr":
        tin = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
            description="Primary taxpayer SSN or ITIN shown on Form 540NR",
        )
    elif return_form_type == "form_541":
        tin = fact(
            context,
            "ca.form5805.form_541_fein",
            type="text",
            label="Estate or trust FEIN (Form 541)",
            description="Federal employer identification number (FEIN) shown on Form 541",
        )
    else:
        return no_value(evidence=[tin_label, attach_note])
    if tin is None or tin == "":
        return no_value(evidence=[tin_label, attach_note])
    return value(tin, evidence=[tin_label, attach_note])

@field_rule(target='ca.source_documents.2025_5805.page_1.field_3', type='choice', mode='choice')
def penalty_waiver_requested_yes(context):
    requested = choice(context, 'ca.form5805.penalty_waiver_requested', label='Are you requesting a waiver of the penalty?', description='Select Yes if you are requesting a waiver of the underpayment of estimated tax penalty.', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('1 Are you requesting a waiver of the penalty?'), embedded('Yes'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1')]
    if requested == 'yes':
        return value('yes', evidence=[embedded('1 Are you requesting a waiver of the penalty?'), embedded('Yes'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1')])
    return no_value(evidence=[embedded('1 Are you requesting a waiver of the penalty?'), embedded('Yes'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1')])

@field_rule(target='ca.source_documents.2025_5805.page_1.field_4', type='choice', mode='choice')
def penalty_waiver_requested_no(context):
    requested = choice(context, 'ca.form5805.penalty_waiver_requested', label='Are you requesting a waiver of the penalty?', description='Select Yes if you are requesting a waiver of the underpayment of estimated tax penalty.', options={'yes': 'Yes', 'no': 'No'})
    evidence = [embedded('1 Are you requesting a waiver of the penalty?'), embedded('No')]
    if requested == 'no':
        return value('no', evidence=[embedded('1 Are you requesting a waiver of the penalty?'), embedded('No')])
    return no_value(evidence=[embedded('1 Are you requesting a waiver of the penalty?'), embedded('No')])

@field_rule(target='ca.source_documents.2025_5805.page_1.field_5', type='text', mode='user_entry')
def penalty_waiver_explanation_line_1(context):
    waiver_yes = field(context, 'ca.source_documents.2025_5805.page_1.field_3', type='choice')
    evidence = [embedded('Explanation Line 1 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')]
    if waiver_yes != 'yes':
        return no_value(evidence=[embedded('Explanation Line 1 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')])
    explanation = fact(context, 'ca.form5805.penalty_waiver_explanation.line_1', type='text', label='Explanation of penalty waiver request (line 1)', description='Explain why you are requesting a waiver of the estimated tax penalty (line 1 of 2).')
    if explanation is None:
        return no_value(evidence=[embedded('Explanation Line 1 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')])
    return value(explanation, evidence=[embedded('Explanation Line 1 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')])

@field_rule(target='ca.source_documents.2025_5805.page_1.field_6', type='text', mode='user_entry')
def penalty_waiver_explanation_line_2(context):
    waiver_yes = field(context, 'ca.source_documents.2025_5805.page_1.field_3', type='choice')
    evidence = [embedded('Explanation Line 2 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')]
    if waiver_yes != 'yes':
        return no_value(evidence=[embedded('Explanation Line 2 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')])
    explanation = fact(context, 'ca.form5805.penalty_waiver_explanation.line_2', type='text', label='Explanation of penalty waiver request (line 2)', description='Additional explanation for your estimated tax penalty waiver request (line 2 of 2, if needed).')
    if explanation is None:
        return no_value(evidence=[embedded('Explanation Line 2 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')])
    return value(explanation, evidence=[embedded('Explanation Line 2 of 2 . Limit of approximately 120 characters.'), embedded('provide an explanation below'), instruction('ca.source_documents.2025_5805_instructions.section_0004', 'Check the "Yes" box on form FTB 5805, Part I, Question 1, and in the space provided, explain why you are\nrequesting a waiver of the estimated penalty.')])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_7", type="choice", mode="choice")
def annualized_income_installment_method_used_yes(context):
    selected = choice(
        context,
        "ca.form5805.annualized_income_installment_method_used",
        label="Did you use the annualized income installment method?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    source = embedded("2 Did you use the annualized income installment method?")
    box = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[source, box])
    return no_value(evidence=[source, box])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_8", type="choice", mode="choice")
def annualized_income_installment_method_used_no(context):
    selected = choice(
        context,
        "ca.form5805.annualized_income_installment_method_used",
        label="Did you use the annualized income installment method?",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    source = embedded("2 Did you use the annualized income installment method?")
    box = embedded("No")
    if selected == "no":
        return value("no", evidence=[source, box])
    return no_value(evidence=[source, box])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_9", type="choice", mode="choice")
def withholding_not_equal_installments_yes(context):
    selected = choice(
        context,
        "ca.form5805.withholding_not_equal_installments",
        label="Was your California withholding not withheld in equal installments and are you able to show the actual amounts and dates withheld?",
        description="Select Yes if your California withholding was not withheld in equal installments and you can show the actual amounts withheld per period and the actual dates withheld.",
        options={
            "yes": "Yes",
            "no": "No",
            "na": "N/A",
        },
    )
    question = embedded("Line 3 . Was your California withholding not withheld in equal installments and are you able to show the actual amounts withheld per period and the actual dates withheld?")
    box = embedded("Yes")
    if selected == "yes":
        return value("yes", evidence=[question, box])
    return no_value(evidence=[question, box])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_10", type="choice", mode="choice")
def withholding_not_equal_installments_no(context):
    selected = choice(
        context,
        "ca.form5805.withholding_not_equal_installments",
        label="Was your California withholding not withheld in equal installments and are you able to show the actual amounts and dates withheld?",
        description="Select Yes if your California withholding was not withheld in equal installments and you can show the actual amounts withheld per period and the actual dates withheld.",
        options={
            "yes": "Yes",
            "no": "No",
            "na": "N/A",
        },
    )
    question = embedded("Line 3 . Was your California withholding not withheld in equal installments and are you able to show the actual amounts withheld per period and the actual dates withheld?")
    box = embedded("No")
    if selected == "no":
        return value("no", evidence=[question, box])
    return no_value(evidence=[question, box])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_11", type="choice", mode="choice")
def withholding_not_equal_installments_na(context):
    selected = choice(
        context,
        "ca.form5805.withholding_not_equal_installments",
        label="Was your California withholding not withheld in equal installments and are you able to show the actual amounts and dates withheld?",
        description="Select Yes if your California withholding was not withheld in equal installments and you can show the actual amounts withheld per period and the actual dates withheld.",
        options={
            "yes": "Yes",
            "no": "No",
            "na": "N/A",
        },
    )
    question = embedded("Line 3 . Was your California withholding not withheld in equal installments and are you able to show the actual amounts withheld per period and the actual dates withheld?")
    box = embedded("N/A")
    if selected == "na":
        return value("na", evidence=[question, box])
    return no_value(evidence=[question, box])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_12", type="money", mode="user_entry")
def actual_uneven_withholding_installment_1(context):
    uneven_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    condition = embedded("If “Yes,” enter the actual uneven amounts withheld on the spaces provided below.")
    prompt = embedded("4/15/25 $")
    if uneven_yes != "yes":
        return no_value(evidence=[condition, prompt])
    amount = fact(
        context,
        "ca.form5805.actual_uneven_withholding.installment_1",
        type="money",
        label="Actual California withholding for 4/15/25 period",
        description="Actual uneven California withholding amount for the period ending 4/15/25.",
    )
    if amount is None:
        return no_value(evidence=[condition, prompt])
    return value(amount, evidence=[condition, prompt])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_13", type="money", mode="user_entry")
def actual_uneven_withholding_installment_2(context):
    uneven_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    condition = embedded("If “Yes,” enter the actual uneven amounts withheld on the spaces provided below.")
    prompt = embedded("; 6/15/25 $")
    if uneven_yes != "yes":
        return no_value(evidence=[condition, prompt])
    amount = fact(
        context,
        "ca.form5805.actual_uneven_withholding.installment_2",
        type="money",
        label="Actual California withholding for 6/15/25 period",
        description="Actual uneven California withholding amount for the period ending 6/15/25.",
    )
    if amount is None:
        return no_value(evidence=[condition, prompt])
    return value(amount, evidence=[condition, prompt])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_14", type="money", mode="user_entry")
def actual_uneven_withholding_installment_3(context):
    uneven_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    condition = embedded("If “Yes,” enter the actual uneven amounts withheld on the spaces provided below.")
    prompt = embedded("9/15/25 $")
    if uneven_yes != "yes":
        return no_value(evidence=[condition, prompt])
    amount = fact(
        context,
        "ca.form5805.actual_uneven_withholding.installment_3",
        type="money",
        label="Actual California withholding for 9/15/25 period",
        description="Actual uneven California withholding amount for the period ending 9/15/25.",
    )
    if amount is None:
        return no_value(evidence=[condition, prompt])
    return value(amount, evidence=[condition, prompt])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_15", type="money", mode="user_entry")
def actual_uneven_withholding_installment_4(context):
    uneven_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    condition = embedded("If “Yes,” enter the actual uneven amounts withheld on the spaces provided below.")
    prompt = embedded("; 1/15/26 $")
    if uneven_yes != "yes":
        return no_value(evidence=[condition, prompt])
    amount = fact(
        context,
        "ca.form5805.actual_uneven_withholding.installment_4",
        type="money",
        label="Actual California withholding for 1/15/26 period",
        description="Actual uneven California withholding amount for the period ending 1/15/26.",
    )
    if amount is None:
        return no_value(evidence=[condition, prompt])
    return value(amount, evidence=[condition, prompt])

@field_rule(target="ca.source_documents.2025_5805.page_1.field_16", type="choice", mode="choice")
def date_of_death_less_than_two_years_yes(context):
    return_form_type = choice(
        context,
        "ca.form5805.return_form_type",
        label="California return form",
        description="California tax return to which form FTB 5805 is attached",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    question = embedded("4 For estates and trusts: Was the date of death less than two years from the end of the taxable year?")
    box = embedded("Yes")
    estates_rule = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if return_form_type != "form_541":
        return no_value(evidence=[question, box, estates_rule])
    selected = choice(
        context,
        "ca.form5805.date_of_death_less_than_two_years",
        label="Was the date of death less than two years from the end of the taxable year?",
        description="For estates and trusts (Form 541): Select Yes if the date of death was less than two years from the end of the taxable year.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "yes":
        return value("yes", evidence=[question, box, estates_rule])
    return no_value(evidence=[question, box, estates_rule])


@field_rule(target="ca.source_documents.2025_5805.page_1.field_17", type="choice", mode="choice")
def date_of_death_less_than_two_years_no(context):
    return_form_type = choice(
        context,
        "ca.form5805.return_form_type",
        label="California return form",
        description="California tax return to which form FTB 5805 is attached",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    question = embedded("4 For estates and trusts: Was the date of death less than two years from the end of the taxable year?")
    box = embedded("No")
    if return_form_type != "form_541":
        return no_value(evidence=[question, box])
    selected = choice(
        context,
        "ca.form5805.date_of_death_less_than_two_years",
        label="Was the date of death less than two years from the end of the taxable year?",
        description="For estates and trusts (Form 541): Select Yes if the date of death was less than two years from the end of the taxable year.",
        options={
            "yes": "Yes",
            "no": "No",
        },
    )
    if selected == "no":
        return value("no", evidence=[question, box])
    return no_value(evidence=[question, box])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_1",
    type="money",
    mode="calculated",
    provides="ca.form5805.current_year_tax",
)
def current_year_tax(context):
    form_line_1 = embedded("1 Current year tax. Enter your 2025 tax after credits. See instructions")
    estates_rule = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    line_1_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "Line 1 – Enter your 2025 tax liability from the following (excluding tax on lump-sum distributions and accumulation\ndistribution of trusts):\n\n• Form 540, add line 48, line 61, line 62, and any Internal Revenue Code (IRC) Section 453A interest from line 63.\n• Form 540NR, add line 63, line 71, line 72, and any IRC Section 453A interest from line 73.\n\n• Form 541, line 28.",
    )
    date_of_death_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    if date_of_death_yes == "yes":
        return no_value(evidence=[form_line_1, estates_rule])
    return_form_type = choice(
        context,
        "ca.form5805.return_form_type",
        label="California return form",
        description="California tax return to which form FTB 5805 is attached",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form_type == "form_540":
        line_48 = semantic_value(context, "tax_less_credits", type="money", blank="zero")
        line_34 = semantic_value(context, "additional_tax", type="money", blank="zero")
        line_61 = semantic_value(context, "form540.alternative_minimum_tax", type="money", blank="zero")
        line_62 = semantic_value(context, "behavioral_health_services_tax", type="money", blank="zero")
        line_63 = semantic_value(context, "other_taxes_and_credit_recapture", type="money", blank="zero")
        if line_63 > dollars(0):
            interest = fact(
                context,
                "ca.form5805.irc_section_453a_interest",
                type="money",
                label="IRC Section 453A interest from Form 540, line 63 or Form 540NR, line 73",
                description="Any Internal Revenue Code (IRC) Section 453A interest included on Form 540, line 63 or Form 540NR, line 73",
            )
            if interest is None:
                interest = dollars(0)
        else:
            interest = dollars(0)
        total = max(dollars(0), line_48 - line_34) + line_61 + line_62 + interest
        return value(total, evidence=[form_line_1, line_1_instr])
    if return_form_type == "form_540nr":
        line_63 = semantic_value(context, "ca.form540nr.tax_after_credits", type="money", blank="zero")
        line_41 = semantic_value(context, "ca.form540nr.other_taxes", type="money", blank="zero")
        line_71 = semantic_value(context, "ca.form540nr.alternative_minimum_tax", type="money", blank="zero")
        line_72 = semantic_value(context, "ca.form540nr.behavioral_health_services_tax", type="money", blank="zero")
        line_73 = semantic_value(context, "ca.form540nr.other_taxes_and_credit_recapture", type="money", blank="zero")
        if line_73 > dollars(0):
            interest = fact(
                context,
                "ca.form5805.irc_section_453a_interest",
                type="money",
                label="IRC Section 453A interest from Form 540, line 63 or Form 540NR, line 73",
                description="Any Internal Revenue Code (IRC) Section 453A interest included on Form 540, line 63 or Form 540NR, line 73",
            )
            if interest is None:
                interest = dollars(0)
        else:
            interest = dollars(0)
        total = max(dollars(0), line_63 - line_41) + line_71 + line_72 + interest
        return value(total, evidence=[form_line_1, line_1_instr])
    if return_form_type == "form_541":
        line_28 = fact(
            context,
            "ca.form5805.form_541_line_28_tax",
            type="money",
            label="2025 Form 541, line 28 tax liability",
            description="2025 tax liability from Form 541, line 28",
        )
        if line_28 is None:
            return no_value(evidence=[form_line_1, line_1_instr])
        line_21b = fact(
            context,
            "ca.form5805.form_541_line_21b_excluded_tax",
            type="money",
            label="2025 Form 541, line 21b tax on lump-sum and accumulation distributions",
            description="Tax on lump-sum distributions and accumulation distribution of trusts from 2025 Form 541, line 21b, if included in Form 541, line 28",
        )
        if line_21b is None:
            line_21b = dollars(0)
        total = max(dollars(0), line_28 - line_21b)
        return value(total, evidence=[form_line_1, line_1_instr])
    return no_value(evidence=[form_line_1, line_1_instr])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_2",
    type="money",
    mode="calculated",
    provides="ca.form5805.tax_times_90_percent",
)
def tax_times_90_percent(context):
    line_1 = field(context, "ca.source_documents.2025_5805.page_2.field_1", type="money")
    source = embedded("2 Multiply line 1 by 90% (.90)")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_1 * 0.90), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_3",
    type="money",
    mode="calculated",
    provides="ca.form5805.withholding_taxes",
)
def withholding_taxes(context):
    form_line_3 = embedded("3 Withholding taxes. Do not include any estimated tax payments on this line. See instructions")
    estates_rule = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    line_3_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "Line 3 – Enter the 2025 amounts from the following:\n\n• Form 540, line 71 and line 73.\n• Form 540NR, line 81 and line 83.\n• Form 541, line 29 and line 31.",
    )
    date_of_death_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    if date_of_death_yes == "yes":
        return no_value(evidence=[form_line_3, estates_rule])
    return_form_type = choice(
        context,
        "ca.form5805.return_form_type",
        label="California return form",
        description="California tax return to which form FTB 5805 is attached",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form_type == "form_540":
        line_71 = fact(
            context,
            "ca_income_tax_withheld",
            type="money",
            label="California income tax withheld (Form 540, line 71)",
            description="California income tax withheld reported on 2025 Form 540, line 71",
        )
        line_73 = fact(
            context,
            "withholding_form_592b_or_593",
            type="money",
            label="Withholding from Form 592-B and/or Form 593 (Form 540, line 73)",
            description="Withholding from Form 592-B and/or Form 593 reported on 2025 Form 540, line 73",
        )
        if line_71 is None:
            line_71 = dollars(0)
        if line_73 is None:
            line_73 = dollars(0)
        return value(line_71 + line_73, evidence=[form_line_3, line_3_instr])
    if return_form_type == "form_540nr":
        line_81 = fact(
            context,
            "ca.form540nr.ca_income_tax_withheld",
            type="money",
            label="California income tax withheld (Form 540NR, line 81)",
            description="California income tax withheld reported on 2025 Form 540NR, line 81",
        )
        line_83 = fact(
            context,
            "ca.form540nr.withholding_form_592b_593",
            type="money",
            label="Withholding from Form 592-B and/or Form 593 (Form 540NR, line 83)",
            description="Withholding from Form 592-B and/or Form 593 reported on 2025 Form 540NR, line 83",
        )
        if line_81 is None:
            line_81 = dollars(0)
        if line_83 is None:
            line_83 = dollars(0)
        return value(line_81 + line_83, evidence=[form_line_3, line_3_instr])
    if return_form_type == "form_541":
        line_29 = fact(
            context,
            "ca.form5805.form_541_line_29_withholding",
            type="money",
            label="California income tax withheld (Form 541, line 29)",
            description="California income tax withheld reported on 2025 Form 541, line 29",
        )
        line_31 = fact(
            context,
            "ca.form5805.form_541_line_31_withholding",
            type="money",
            label="Withholding from Form 592-B and/or Form 593 (Form 541, line 31)",
            description="Withholding from Form 592-B and/or Form 593 reported on 2025 Form 541, line 31",
        )
        if line_29 is None:
            line_29 = dollars(0)
        if line_31 is None:
            line_31 = dollars(0)
        return value(line_29 + line_31, evidence=[form_line_3, line_3_instr])
    return no_value(evidence=[form_line_3, line_3_instr])

@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_4",
    type="money",
    mode="calculated",
    provides="ca.form5805.tax_less_withholding",
)
def tax_less_withholding(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    line_1 = field(context, "ca.source_documents.2025_5805.page_2.field_1", type="money")
    line_3 = field(context, "ca.source_documents.2025_5805.page_2.field_3", type="money", blank="zero")
    source = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    if q4_yes == "yes" or line_1 is None:
        return no_value(evidence=[source])
    return value(line_1 - line_3, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_5",
    type="money",
    mode="calculated",
    provides="ca.form5805.prior_year_tax",
)
def prior_year_tax(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    line_2 = field(context, "ca.source_documents.2025_5805.page_2.field_2", type="money")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_5_embedded = embedded("5 Enter the tax shown on your 2024 tax return. See instructions. (110% (1.10) of that amount if the")
    line_5_agi_1 = embedded("California AGI shown on that return is more than $150,000, or if married/RDP filing a")
    line_5_agi_2 = embedded("separate return for 2025, more than $75,000).")
    line_5_intro = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "Line 5 – Enter your 2024 tax liability from the following (excluding tax on lump-sum distributions and accumulation\ndistribution of trusts):",
    )
    agi_110_source = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "If the California AGI shown on your 2024 California tax return is more than $150,000, or more than $75,000 if married/\nRDP ﬁling a separate tax return, then enter 110% (1.10) of the tax liability from your 2024 tax return on line 5.",
    )
    high_agi_source = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "If the California AGI on your 2025 tax return is equal to or greater than $1,000,000/$500,000 if married/RDP ﬁling\nseparately, enter 90% (.90) of the tax liability from your 2025 tax return on line 5.",
    )
    no_2024_return_source = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "If you did not ﬁle a tax return for 2024, or if your 2024 taxable year was less than 12 months, do not complete line 5.",
    )

    if q4_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, line_5_embedded])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
        ca_agi_2025 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
        ca_agi_2025 = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
    elif return_form == "form_541":
        is_mfs = False
        ca_agi_2025 = fact(
            context,
            "ca.form541.california_agi",
            type="money",
            label="2025 Form 541 California adjusted gross income (AGI)",
            description="California adjusted gross income shown on your 2025 Form 541.",
        )
    else:
        return no_value(evidence=[line_5_embedded])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    high_agi_threshold = dollars(500000) if is_mfs else dollars(1000000)
    if ca_agi_2025 is not None and ca_agi_2025 >= high_agi_threshold:
        if line_2 is None:
            return no_value(evidence=[high_agi_source])
        return value(line_2, evidence=[high_agi_source])

    filed_full_year_2024 = fact(
        context,
        "ca.form5805.filed_full_year_2024_return",
        type="boolean",
        label="Filed a 2024 California tax return for a full 12-month taxable year",
        description="Answer Yes if you filed a 2024 California tax return and your 2024 taxable year was a full 12 months.",
    )
    if not filed_full_year_2024:
        return no_value(evidence=[no_2024_return_source])

    tax_2024 = fact(
        context,
        "ca.form5805.prior_year_2024_tax_liability",
        type="money",
        label="2024 California tax liability from 2024 Form 540, Form 540NR, or Form 541",
        description="2024 tax liability from 2024 Form 540 (lines 48, 61, 62, and IRC Section 453A interest from line 63), 2024 Form 540NR (lines 63, 71, 72, and IRC Section 453A interest from line 73), or 2024 Form 541 (line 28), excluding tax on lump-sum distributions and accumulation distribution of trusts.",
    )
    if tax_2024 is None:
        return no_value(evidence=[line_5_embedded, line_5_intro])

    ca_agi_2024 = fact(
        context,
        "prior_year_2024_california_agi",
        type="money",
        label="2024 California adjusted gross income (AGI)",
        description="California adjusted gross income shown on your 2024 California tax return (Form 540, Form 540NR, or Form 541).",
    )
    agi_2024_threshold = dollars(75000) if is_mfs else dollars(150000)
    if ca_agi_2024 is not None and ca_agi_2024 > agi_2024_threshold:
        return value(
            round_dollars(tax_2024 * 1.10),
            evidence=[line_5_embedded, line_5_agi_1, line_5_agi_2, agi_110_source],
        )
    return value(tax_2024, evidence=[line_5_embedded, line_5_intro, agi_110_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_6",
    type="money",
    mode="calculated",
    provides="ca.form5805.required_annual_payment",
)
def required_annual_payment(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    line_2 = field(context, "ca.source_documents.2025_5805.page_2.field_2", type="money")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_5 = field(context, "ca.source_documents.2025_5805.page_2.field_5", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_6_embedded_1 = embedded("6 Required annual payment. Enter the smaller of line 2 or line 5. (If your California AGI is equal to or")
    line_6_embedded_2 = embedded("greater than $1,000,000/$500,000 for married/RDP filing a separate return, use line 2) . . . . . . . . . . . . 6")
    line_6_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0013",
        "If you did not ﬁle a tax return for 2024, or if your 2024 taxable year was less than 12 months, do not complete line 5.\nInstead, enter the amount from line 2 on line 6. If your California AGI is equal to or greater than $1,000,000/$500,000\nfor married/RDP ﬁling separately, use line 2.",
    )

    if q4_yes == "yes" or line_4 is None or line_2 is None:
        return no_value(evidence=[line_4_stop, line_6_embedded_1])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
        ca_agi_2025 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
        ca_agi_2025 = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
    elif return_form == "form_541":
        is_mfs = False
        ca_agi_2025 = fact(
            context,
            "ca.form541.california_agi",
            type="money",
            label="2025 Form 541 California adjusted gross income (AGI)",
            description="California adjusted gross income shown on your 2025 Form 541.",
        )
    else:
        return no_value(evidence=[line_6_embedded_1])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    high_agi_threshold = dollars(500000) if is_mfs else dollars(1000000)
    if ca_agi_2025 is not None and ca_agi_2025 >= high_agi_threshold:
        return value(line_2, evidence=[line_6_embedded_1, line_6_embedded_2, line_6_instr])

    if line_5 is None:
        return value(line_2, evidence=[line_6_embedded_1, line_6_instr])

    return value(min(line_2, line_5), evidence=[line_6_embedded_1, line_6_embedded_2])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_7",
    type="money",
    mode="copied",
)
def short_method_withholding_taxes(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_7_embedded = embedded("7 Enter the amount, if any, from Part II, line 3 above . . . . . . . . . . . . 7")
    short_method_caution = embedded(
        "Caution: See the instructions to find out if you can use the short method. If you answered “Yes’’ to Question 2 in Part I, skip this part and go to Part III."
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )

    if q4_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, short_method_caution, short_method_disqual])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_7_embedded])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    payment_made_late = fact(
        context,
        "ca.form5805.estimated_tax_payment_made_late",
        type="boolean",
        label="Made any 2025 estimated tax payment late",
        description="Did you make any 2025 California estimated tax payment after its required due date?",
    )
    if payment_made_late is True:
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_540nr":
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    else:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    if fy_end is not None and fy_end.strip() != "":
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_541":
        est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
    else:
        est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
    if est_paid_check is not None and est_paid_check > dollars(0):
        in_req_installments = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
            description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
        )
        if in_req_installments is not True:
            return no_value(evidence=[short_method_disqual])

    line_3 = field(context, "ca.source_documents.2025_5805.page_2.field_3", type="money")
    if line_3 is None:
        return no_value(evidence=[line_7_embedded])
    return value(line_3, evidence=[line_7_embedded])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_8",
    type="money",
    mode="calculated",
    provides="ca.form5805.short_method.estimated_tax_payments",
)
def short_method_estimated_tax_payments(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_8_embedded_1 = embedded("8 Enter the total amount, if any, of estimated tax")
    line_8_embedded_2 = embedded("payments you made")
    short_method_caution = embedded(
        "Caution: See the instructions to find out if you can use the short method. If you answered “Yes’’ to Question 2 in Part I, skip this part and go to Part III."
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )

    if q4_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, short_method_caution, short_method_disqual])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_8_embedded_1, line_8_embedded_2])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    payment_made_late = fact(
        context,
        "ca.form5805.estimated_tax_payment_made_late",
        type="boolean",
        label="Made any 2025 estimated tax payment late",
        description="Did you make any 2025 California estimated tax payment after its required due date?",
    )
    if payment_made_late is True:
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_540nr":
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    else:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    if fy_end is not None and fy_end.strip() != "":
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_541":
        est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
    else:
        est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
    if est_paid_check is not None and est_paid_check > dollars(0):
        in_req_installments = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
            description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
        )
        if in_req_installments is not True:
            return no_value(evidence=[short_method_disqual])

    if return_form == "form_540" or return_form == "form_540nr":
        estimated_payments = fact(
            context,
            "ca_estimated_tax_payments_other",
            type="money",
            label="2025 California estimated tax payments (excluding FTB 3519 extension payment)",
            description="Total 2025 California estimated tax payments made (excluding form FTB 3519 extension payment), as reported on Form 540, line 72 or Form 540NR, line 82.",
        )
        total = estimated_payments if estimated_payments is not None else dollars(0)
        return value(total, evidence=[line_8_embedded_1, line_8_embedded_2, short_method_disqual])

    estimated_payments_541 = fact(
        context,
        "ca.form541.estimated_tax_payments",
        type="money",
        label="2025 California estimated tax payments made from Form 541",
        description="Total 2025 California estimated tax payments made as reported on 2025 Form 541 (California Fiduciary Income Tax Return).",
    )
    total = estimated_payments_541 if estimated_payments_541 is not None else dollars(0)
    return value(total, evidence=[line_8_embedded_1, line_8_embedded_2, short_method_disqual])

@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_9",
    type="money",
    mode="calculated",
    provides="ca.form5805.short_method.total_payments",
)
def short_method_total_payments(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_9_embedded = embedded("9 Add line 7 and line 8 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 9")
    short_method_caution = embedded(
        "Caution: See the instructions to find out if you can use the short method. If you answered “Yes’’ to Question 2 in Part I, skip this part and go to Part III."
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )

    if q4_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, short_method_caution, short_method_disqual])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_9_embedded])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    payment_made_late = fact(
        context,
        "ca.form5805.estimated_tax_payment_made_late",
        type="boolean",
        label="Made any 2025 estimated tax payment late",
        description="Did you make any 2025 California estimated tax payment after its required due date?",
    )
    if payment_made_late is True:
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_540nr":
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    else:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    if fy_end is not None and fy_end.strip() != "":
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_541":
        est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
    else:
        est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
    if est_paid_check is not None and est_paid_check > dollars(0):
        in_req_installments = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
            description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
        )
        if in_req_installments is not True:
            return no_value(evidence=[short_method_disqual])

    line_7 = field(context, "ca.source_documents.2025_5805.page_2.field_7", type="money", blank="zero")
    line_8 = field(context, "ca.source_documents.2025_5805.page_2.field_8", type="money", blank="zero")
    return value(line_7 + line_8, evidence=[line_9_embedded])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_10",
    type="money",
    mode="calculated",
    provides="ca.form5805.short_method.total_underpayment",
)
def short_method_total_underpayment(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_10_embedded_1 = embedded("10 Total underpayment for the year. Subtract line 9 from line 6. If zero or less, stop here.")
    line_10_embedded_2 = embedded("You do not owe the penalty. Do not file form FTB 5805 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 10")
    short_method_caution = embedded(
        "Caution: See the instructions to find out if you can use the short method. If you answered “Yes’’ to Question 2 in Part I, skip this part and go to Part III."
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )

    if q4_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, short_method_caution, short_method_disqual])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_10_embedded_1, line_10_embedded_2])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    payment_made_late = fact(
        context,
        "ca.form5805.estimated_tax_payment_made_late",
        type="boolean",
        label="Made any 2025 estimated tax payment late",
        description="Did you make any 2025 California estimated tax payment after its required due date?",
    )
    if payment_made_late is True:
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_540nr":
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    else:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    if fy_end is not None and fy_end.strip() != "":
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_541":
        est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
    else:
        est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
    if est_paid_check is not None and est_paid_check > dollars(0):
        in_req_installments = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
            description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
        )
        if in_req_installments is not True:
            return no_value(evidence=[short_method_disqual])

    line_6 = field(context, "ca.source_documents.2025_5805.page_2.field_6", type="money")
    line_9 = field(context, "ca.source_documents.2025_5805.page_2.field_9", type="money", blank="zero")
    if line_6 is None:
        return no_value(evidence=[line_10_embedded_1, line_10_embedded_2])

    underpayment = line_6 - line_9
    if underpayment <= dollars(0):
        return value(dollars(0), evidence=[line_10_embedded_1, line_10_embedded_2])
    return value(underpayment, evidence=[line_10_embedded_1, line_10_embedded_2])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_11",
    type="money",
    mode="calculated",
    provides="ca.form5805.short_method.underpayment_multiplied",
)
def short_method_underpayment_multiplied(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_10_stop = embedded("10 Total underpayment for the year. Subtract line 9 from line 6. If zero or less, stop here.")
    line_11_embedded = embedded("11 Multiply line 10 by .05028767 . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 11")
    short_method_caution = embedded(
        "Caution: See the instructions to find out if you can use the short method. If you answered “Yes’’ to Question 2 in Part I, skip this part and go to Part III."
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )

    if q4_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, short_method_caution, short_method_disqual])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_11_embedded])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    payment_made_late = fact(
        context,
        "ca.form5805.estimated_tax_payment_made_late",
        type="boolean",
        label="Made any 2025 estimated tax payment late",
        description="Did you make any 2025 California estimated tax payment after its required due date?",
    )
    if payment_made_late is True:
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_540nr":
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    else:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    if fy_end is not None and fy_end.strip() != "":
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_541":
        est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
    else:
        est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
    if est_paid_check is not None and est_paid_check > dollars(0):
        in_req_installments = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
            description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
        )
        if in_req_installments is not True:
            return no_value(evidence=[short_method_disqual])

    line_10 = field(context, "ca.source_documents.2025_5805.page_2.field_10", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[line_10_stop, line_11_embedded])

    return value(round_dollars(line_10 * 0.05028767), evidence=[line_11_embedded])


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_12",
    type="money",
    mode="calculated",
    provides="ca.form5805.short_method.early_payment_reduction",
)
def short_method_early_payment_reduction(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")
    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_10_stop = embedded("10 Total underpayment for the year. Subtract line 9 from line 6. If zero or less, stop here.")
    line_12_zero = embedded("12 • If the amount on line 10 was paid on or after 4/15/26, enter -0-.")
    line_12_early = embedded("• If the amount on line 10 was paid before 4/15/26, enter the result of the following computation:")
    line_12_rate = embedded(".00019 . . . . . . . . . . . . . 12")
    short_method_caution = embedded(
        "Caution: See the instructions to find out if you can use the short method. If you answered “Yes’’ to Question 2 in Part I, skip this part and go to Part III."
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )

    if q4_yes == "yes" or q2_yes == "yes" or q3_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, short_method_caution, short_method_disqual])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_12_zero])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    payment_made_late = fact(
        context,
        "ca.form5805.estimated_tax_payment_made_late",
        type="boolean",
        label="Made any 2025 estimated tax payment late",
        description="Did you make any 2025 California estimated tax payment after its required due date?",
    )
    if payment_made_late is True:
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_540nr":
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    else:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
    if fy_end is not None and fy_end.strip() != "":
        return no_value(evidence=[short_method_disqual])
    if return_form == "form_541":
        est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
    else:
        est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
    if est_paid_check is not None and est_paid_check > dollars(0):
        in_req_installments = fact(
            context,
            "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
            type="boolean",
            label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
            description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
        )
        if in_req_installments is not True:
            return no_value(evidence=[short_method_disqual])

    line_10 = field(context, "ca.source_documents.2025_5805.page_2.field_10", type="money")
    if line_10 is None or line_10 <= dollars(0):
        return no_value(evidence=[line_10_stop, line_12_zero])

    days_early = fact(
        context,
        "ca.form5805.short_method.days_paid_before_april_15_2026",
        type="whole_number",
        label="Number of days the line 10 underpayment was paid before 4/15/26",
        description="Enter the number of days before April 15, 2026 that the total underpayment on line 10 was paid. Enter 0 if paid on or after April 15, 2026.",
    )
    if days_early is None or days_early <= 0:
        return value(dollars(0), evidence=[line_12_zero])

    return value(
        round_dollars(line_10 * days_early * 0.00019),
        evidence=[line_12_early, line_12_rate],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_2.field_13",
    type="money",
    mode="calculated",
    provides="ca.form5805.short_method.penalty",
)
def underpayment_penalty(context):
    q1_yes = field(context, "ca.source_documents.2025_5805.page_1.field_3", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q3_yes = field(context, "ca.source_documents.2025_5805.page_1.field_9", type="choice")
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    line_4 = field(context, "ca.source_documents.2025_5805.page_2.field_4", type="money")

    line_4_stop = embedded("4 Subtract line 3 from line 1. If less than $500 (or less than $250 if married/RDP filing a separate")
    line_10_stop = embedded("10 Total underpayment for the year. Subtract line 9 from line 6. If zero or less, stop here.")
    line_13_embedded_1 = embedded("13 PENALTY. Subtract line 12 from line 11. Enter the result here and on Form 540, line 113;")
    line_13_embedded_2 = embedded("Form 540NR, line 123; or Form 541, line 45. Also, check the box for “FTB 5805.’’ ▶ . . . . . . . . . . . .")
    waiver_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0004",
        "Write the amount you want\nwaived in parentheses on the dotted line next to Part II, line 13 (Worksheet II, line 14 if you use the regular\nmethod). Subtract this amount from the total penalty you ﬁgured without regard to the waiver, and enter the result\non Part II, line 13 (Worksheet II, line 14 if you use the regular method).",
    )
    short_method_disqual = instruction(
        "ca.source_documents.2025_5805_instructions.section_0014",
        'You may not use the short method if either of the following apply:\n\n• You made any estimated tax payment late.\n• You answered "Yes" to Part I, Question 3.',
    )
    ws2_line1_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0020",
        "Line 1 – Enter in column (a) through column (d) the amount of your required installment. For most taxpayers, this is\nthe amount shown on form FTB 5805, Side 2, Part II, line 6 multiplied by 30% for column (a) and column (d), enter -0-\nin column (c), and 40% for column (b). If you use the annualized income installment method, enter the amounts from\nform FTB 5805, Side 4, Part III, line 23.",
    )
    ws2_line2_withholding_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0020",
        "Enter in column (a) and column (d) the result of the amount shown on form FTB 5805, Part ll, line 3 multiplied by 30%,\nenter -0- in column (c) and 40% for column (b).",
    )
    ws2_line2_stop_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0022",
        "If line 2 is equal to or more than line 1 for\nall payment periods, stop here; you do not owe the penalty.",
    )
    ws2_lines_3_9_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0022",
        "4. Add line 2 and line 3",
    )
    ws2_line8_stop_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0020",
        "Line 8 – If line 8 is zero for all payment periods, you do not owe a penalty.",
    )
    ws2_days_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0021",
        "Use line 10 and line 12 to figure the number of days the underpayment remained unpaid. Use line 11 and line 13 to\nfigure the actual penalty amount by applying the rate against the underpayment for the number of days it remained\nunpaid.",
    )
    ws2_subsequent_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0021",
        "If a subsequent payment does not reduce the underpayment to zero, you will need to make an additional computation\nin the column.",
    )
    ws2_line11_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0022",
        "11. Underpayment on line 8 (see instructions) × (Number of days on line 10 ÷ 365)\n× .08",
    )
    ws2_line13_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0022",
        "13. Underpayment on line 8 (see instructions) × (Number of days on line 12 ÷ 365) ×\n.07",
    )
    ws2_line14_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0022",
        "14. PENALTY. Add amounts on line 11 and line 13 in all columns. Enter the total here, on form FTB 5805, Side\n2, Part II, line 13, and on Form 540, line 113; Form 540NR, line 123; or Form 541, line 45, and check the box on\nthat line",
    )

    if q4_yes == "yes" or line_4 is None:
        return no_value(evidence=[line_4_stop, line_13_embedded_1])
    if q1_yes != "yes" and q2_yes != "yes" and q3_yes != "yes":
        if not election(context, "ca.form5805.elect_to_file", label="Figure and attach the penalty on form FTB 5805"):
            return no_value(evidence=[line_13_embedded_1])
    is_farmer = fact(
        context,
        "is_farmer_or_fisherman",
        type="boolean",
        label="Are you a qualifying farmer or fisherman (form FTB 5805F)?",
    )
    if is_farmer:
        return no_value(evidence=[line_4_stop, line_13_embedded_1])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_540":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_540nr":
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
        is_mfs = filing_status == "married_filing_separately"
    elif return_form == "form_541":
        is_mfs = False
    else:
        return no_value(evidence=[line_13_embedded_1])

    min_tax_due = dollars(250) if is_mfs else dollars(500)
    if line_4 < min_tax_due:
        return no_value(evidence=[line_4_stop])

    # Side 1 IMPORTANT box prior-year exemptions (apply even when 2025 CA AGI >= $1M / $500k MFS)
    filed_full_year_2024_check = fact(
        context,
        "ca.form5805.filed_full_year_2024_return",
        type="boolean",
        label="Filed a 2024 California tax return for a full 12-month taxable year",
        description="Answer Yes if you filed a 2024 California tax return and your 2024 taxable year was a full 12 months.",
    )
    tax_2024_check = fact(
        context,
        "ca.form5805.prior_year_2024_tax_liability",
        type="money",
        label="2024 California tax liability from 2024 Form 540, Form 540NR, or Form 541",
        description="2024 tax liability from 2024 Form 540 (lines 48, 61, 62, and IRC Section 453A interest from line 63), 2024 Form 540NR (lines 63, 71, 72, and IRC Section 453A interest from line 73), or 2024 Form 541 (line 28), excluding tax on lump-sum distributions and accumulation distribution of trusts.",
    )
    if filed_full_year_2024_check and tax_2024_check is not None and tax_2024_check <= dollars(0):
        return no_value(evidence=[line_4_stop, line_13_embedded_1])
    if tax_2024_check is not None:
        wh_2024_check = fact(
            context,
            "ca.form5805.prior_year_2024_withholding_and_credits",
            type="money",
            label="2024 withholding and refundable credits (excluding estimated tax payments)",
        )
        if wh_2024_check is not None and (tax_2024_check - wh_2024_check) < min_tax_due:
            return no_value(evidence=[line_4_stop, line_13_embedded_1])

    use_regular_method = (q2_yes == "yes") or (q3_yes == "yes")
    if not use_regular_method:
        if return_form == "form_540nr":
            fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
        else:
            fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year filers only: Enter month of year end: month")
        if fy_end is not None and fy_end.strip() != "":
            use_regular_method = True
    if not use_regular_method:
        payment_made_late = fact(
            context,
            "ca.form5805.estimated_tax_payment_made_late",
            type="boolean",
            label="Made any 2025 estimated tax payment late",
            description="Did you make any 2025 California estimated tax payment after its required due date?",
        )
        use_regular_method = payment_made_late is True
    if not use_regular_method:
        if return_form == "form_541":
            est_paid_check = fact(context, "ca.form541.estimated_tax_payments", type="money", label="2025 California estimated tax payments made from Form 541")
        else:
            est_paid_check = fact(context, "ca_estimated_tax_payments_other", type="money", label="2025 California estimated tax payments (excluding FTB 3519 extension payment)")
        if est_paid_check is not None and est_paid_check > dollars(0):
            in_req_installments = fact(
                context,
                "ca.form5805.estimated_payments_in_required_30_40_0_30_installments",
                type="boolean",
                label="Were all 2025 estimated tax payments made in the required 30%/40%/0%/30% installments on time?",
                description="You can only use the short method if you made no estimated tax payments, or if you paid your estimated tax in the required 30%, 40%, 0%, 30% installments on or before each due date.",
            )
            if in_req_installments is not True:
                use_regular_method = True

    if not use_regular_method:
        line_10 = field(context, "ca.source_documents.2025_5805.page_2.field_10", type="money")
        if line_10 is None or line_10 <= dollars(0):
            return no_value(evidence=[line_10_stop, line_13_embedded_1])
        line_11 = field(context, "ca.source_documents.2025_5805.page_2.field_11", type="money")
        line_12 = field(context, "ca.source_documents.2025_5805.page_2.field_12", type="money", blank="zero")
        if line_11 is None:
            return no_value(evidence=[line_13_embedded_1, line_13_embedded_2])
        raw_penalty = max(dollars(0), line_11 - line_12)
        if q1_yes == "yes":
            waiver_amount = fact(
                context,
                "ca.form5805.penalty_waiver_amount",
                type="money",
                label="Amount of penalty requested to be waived",
                description="Amount of the underpayment penalty you are requesting to be waived (written in parentheses on the dotted line next to Part II, line 13 or Worksheet II, line 14).",
            )
            waived = waiver_amount if waiver_amount is not None else dollars(0)
            return value(
                max(dollars(0), raw_penalty - waived),
                evidence=[line_13_embedded_1, line_13_embedded_2, waiver_instr],
            )
        return value(raw_penalty, evidence=[line_13_embedded_1, line_13_embedded_2])

    # Regular Method (Worksheet II)
    if q2_yes == "yes":
        p3_a = field(context, "ca.source_documents.2025_5805.page_4.field_43", type="money")
        p3_b = field(context, "ca.source_documents.2025_5805.page_4.field_44", type="money")
        p3_c = field(context, "ca.source_documents.2025_5805.page_4.field_45", type="money")
        p3_d = field(context, "ca.source_documents.2025_5805.page_4.field_46", type="money")
        if p3_a is None and p3_b is None and p3_c is None and p3_d is None:
            return no_value(evidence=[ws2_line1_instr])
        req_a = p3_a if p3_a is not None else dollars(0)
        req_b = p3_b if p3_b is not None else dollars(0)
        req_c = p3_c if p3_c is not None else dollars(0)
        req_d = p3_d if p3_d is not None else dollars(0)
    else:
        line_6 = field(context, "ca.source_documents.2025_5805.page_2.field_6", type="money")
        if line_6 is None:
            return no_value(evidence=[ws2_line1_instr])
        req_a = round_dollars(line_6 * 0.30)
        req_b = round_dollars(line_6 * 0.40)
        req_c = dollars(0)
        req_d = round_dollars(line_6 * 0.30)

    if q3_yes == "yes":
        wh_a = field(context, "ca.source_documents.2025_5805.page_1.field_12", type="money", blank="zero")
        wh_b = field(context, "ca.source_documents.2025_5805.page_1.field_13", type="money", blank="zero")
        wh_c = field(context, "ca.source_documents.2025_5805.page_1.field_14", type="money", blank="zero")
        wh_d = field(context, "ca.source_documents.2025_5805.page_1.field_15", type="money", blank="zero")
    else:
        line_3 = field(context, "ca.source_documents.2025_5805.page_2.field_3", type="money", blank="zero")
        wh_a = round_dollars(line_3 * 0.30)
        wh_b = round_dollars(line_3 * 0.40)
        wh_c = dollars(0)
        wh_d = round_dollars(line_3 * 0.30)

    est_a = fact(
        context,
        "ca.form5805.worksheet_ii.estimated_tax_paid.period_1",
        type="money",
        label="Estimated tax paid by 4/15/25 (including 2024 overpayment applied)",
        description="Estimated tax payments made on or before April 15, 2025, including any 2024 tax overpayment elected to be applied to 2025 estimated tax.",
    )
    est_b = fact(
        context,
        "ca.form5805.worksheet_ii.estimated_tax_paid.period_2",
        type="money",
        label="Estimated tax paid after 4/15/25 and by 6/15/25",
        description="Estimated tax payments made after April 15, 2025 and on or before June 15, 2025.",
    )
    est_c = fact(
        context,
        "ca.form5805.worksheet_ii.estimated_tax_paid.period_3",
        type="money",
        label="Estimated tax paid after 6/15/25 and by 9/15/25",
        description="Estimated tax payments made after June 15, 2025 and on or before September 15, 2025.",
    )
    est_d = fact(
        context,
        "ca.form5805.worksheet_ii.estimated_tax_paid.period_4",
        type="money",
        label="Estimated tax paid after 9/15/25 and by 1/15/26 (including tax paid with return filed before 2/1/26)",
        description="Estimated tax payments made after September 15, 2025 and on or before January 15, 2026, including tax paid with your 2025 return if filed and paid before February 1, 2026.",
    )

    paid_a = wh_a + (est_a if est_a is not None else dollars(0))
    paid_b = wh_b + (est_b if est_b is not None else dollars(0))
    paid_c = wh_c + (est_c if est_c is not None else dollars(0))
    paid_d = wh_d + (est_d if est_d is not None else dollars(0))

    if paid_a >= req_a and paid_b >= req_b and paid_c >= req_c and paid_d >= req_d:
        return value(
            dollars(0),
            evidence=[short_method_disqual, ws2_line1_instr, ws2_line2_withholding_instr, ws2_line2_stop_instr],
        )

    # Worksheet II, Part I, lines 3-9
    # Column (a)
    l6_a = paid_a
    l7_a = dollars(0)
    if req_a >= l6_a:
        l8_a = req_a - l6_a
        l9_a = dollars(0)
    else:
        l8_a = dollars(0)
        l9_a = l6_a - req_a

    # Column (b)
    l3_b = l9_a
    l4_b = paid_b + l3_b
    l5_b = l7_a + l8_a
    l6_b = max(dollars(0), l4_b - l5_b)
    l7_b = (l5_b - l4_b) if l6_b == dollars(0) else dollars(0)
    if req_b >= l6_b:
        l8_b = req_b - l6_b
        l9_b = dollars(0)
    else:
        l8_b = dollars(0)
        l9_b = l6_b - req_b

    # Column (c)
    l3_c = l9_b
    l4_c = paid_c + l3_c
    l5_c = l7_b + l8_b
    l6_c = max(dollars(0), l4_c - l5_c)
    l7_c = (l5_c - l4_c) if l6_c == dollars(0) else dollars(0)
    if req_c >= l6_c:
        l8_c = req_c - l6_c
        l9_c = dollars(0)
    else:
        l8_c = dollars(0)
        l9_c = l6_c - req_c

    # Column (d)
    l3_d = l9_c
    l4_d = paid_d + l3_d
    l5_d = l7_c + l8_c
    l6_d = max(dollars(0), l4_d - l5_d)
    l8_d = (req_d - l6_d) if req_d >= l6_d else dollars(0)

    if l8_a <= dollars(0) and l8_b <= dollars(0) and l8_c <= dollars(0) and l8_d <= dollars(0):
        return value(
            dollars(0),
            evidence=[
                short_method_disqual,
                ws2_line1_instr,
                ws2_line2_withholding_instr,
                ws2_lines_3_9_instr,
                ws2_line8_stop_instr,
            ],
        )

    # Worksheet II, Part II, lines 10-13
    # Column (a)
    pen_rp1_a = dollars(0)
    pen_rp2_a = dollars(0)
    if l8_a > dollars(0):
        max_days_rp1_a = lookup(
            context,
            "ca.form5805.maximum_days_in_rate_period",
            keys=[whole_number(1), whole_number(1)],
            type="whole_number",
            column="max_days",
        )
        if max_days_rp1_a is None:
            max_days_rp1_a = whole_number(76)
        days_rp1_a = fact(
            context,
            "ca.form5805.worksheet_ii.rate_period_1_days.period_1",
            type="whole_number",
            label="Days from 4/15/25 to date column (a) underpayment was paid or 6/30/25",
            description="Worksheet II, line 10, column (a): Number of days from April 15, 2025 to the date the column (a) underpayment was paid or June 30, 2025, whichever is earlier (leave blank if unpaid through 6/30/25).",
        )
        used_rp1_a = (
            max_days_rp1_a
            if days_rp1_a is None
            else min(max(whole_number(0), days_rp1_a), max_days_rp1_a)
        )
        if used_rp1_a < max_days_rp1_a or (days_rp1_a is not None and used_rp1_a == max_days_rp1_a):
            rp1_pay_a = fact(
                context,
                "ca.form5805.worksheet_ii.rate_period_1_subsequent_payment.period_1",
                type="money",
                label="Subsequent payment applied to column (a) underpayment before 6/30/25",
                description="Amount paid before June 30, 2025 toward the column (a) underpayment (leave blank if paid in full).",
            )
            paid_rp1_a = (
                rp1_pay_a
                if rp1_pay_a is not None
                else (l8_a if used_rp1_a < max_days_rp1_a else dollars(0))
            )
            rem_rp1_a = max(dollars(0), l8_a - paid_rp1_a)
            pen_rp1_a = (
                l8_a * (used_rp1_a / 365) * 0.08
                + rem_rp1_a * ((max_days_rp1_a - used_rp1_a) / 365) * 0.08
            )
        else:
            rem_rp1_a = l8_a
            pen_rp1_a = l8_a * (max_days_rp1_a / 365) * 0.08

        if rem_rp1_a > dollars(0):
            max_days_rp2_a = lookup(
                context,
                "ca.form5805.maximum_days_in_rate_period",
                keys=[whole_number(1), whole_number(2)],
                type="whole_number",
                column="max_days",
            )
            if max_days_rp2_a is None:
                max_days_rp2_a = whole_number(289)
            days_rp2_a = fact(
                context,
                "ca.form5805.worksheet_ii.rate_period_2_days.period_1",
                type="whole_number",
                label="Days from 7/1/25 to date column (a) underpayment was paid or 4/15/26",
                description="Worksheet II, line 12, column (a): Number of days from July 1, 2025 to the date the remaining column (a) underpayment was paid or April 15, 2026, whichever is earlier (leave blank if unpaid through 4/15/26).",
            )
            used_rp2_a = (
                max_days_rp2_a
                if days_rp2_a is None
                else min(max(whole_number(0), days_rp2_a), max_days_rp2_a)
            )
            if used_rp2_a < max_days_rp2_a:
                rp2_pay_a = fact(
                    context,
                    "ca.form5805.worksheet_ii.rate_period_2_subsequent_payment.period_1",
                    type="money",
                    label="Subsequent payment applied to column (a) underpayment before 4/15/26",
                    description="Amount paid before April 15, 2026 toward the remaining column (a) underpayment (leave blank if paid in full).",
                )
                paid_rp2_a = rp2_pay_a if rp2_pay_a is not None else rem_rp1_a
                rem_rp2_a = max(dollars(0), rem_rp1_a - paid_rp2_a)
                pen_rp2_a = (
                    rem_rp1_a * (used_rp2_a / 365) * 0.07
                    + rem_rp2_a * ((max_days_rp2_a - used_rp2_a) / 365) * 0.07
                )
            else:
                pen_rp2_a = rem_rp1_a * (max_days_rp2_a / 365) * 0.07

    # Column (b)
    pen_rp1_b = dollars(0)
    pen_rp2_b = dollars(0)
    if l8_b > dollars(0):
        max_days_rp1_b = lookup(
            context,
            "ca.form5805.maximum_days_in_rate_period",
            keys=[whole_number(2), whole_number(1)],
            type="whole_number",
            column="max_days",
        )
        if max_days_rp1_b is None:
            max_days_rp1_b = whole_number(15)
        days_rp1_b = fact(
            context,
            "ca.form5805.worksheet_ii.rate_period_1_days.period_2",
            type="whole_number",
            label="Days from 6/15/25 to date column (b) underpayment was paid or 6/30/25",
            description="Worksheet II, line 10, column (b): Number of days from June 15, 2025 to the date the column (b) underpayment was paid or June 30, 2025, whichever is earlier (leave blank if unpaid through 6/30/25).",
        )
        used_rp1_b = (
            max_days_rp1_b
            if days_rp1_b is None
            else min(max(whole_number(0), days_rp1_b), max_days_rp1_b)
        )
        if used_rp1_b < max_days_rp1_b or (days_rp1_b is not None and used_rp1_b == max_days_rp1_b):
            rp1_pay_b = fact(
                context,
                "ca.form5805.worksheet_ii.rate_period_1_subsequent_payment.period_2",
                type="money",
                label="Subsequent payment applied to column (b) underpayment before 6/30/25",
                description="Amount paid before June 30, 2025 toward the column (b) underpayment (leave blank if paid in full).",
            )
            paid_rp1_b = (
                rp1_pay_b
                if rp1_pay_b is not None
                else (l8_b if used_rp1_b < max_days_rp1_b else dollars(0))
            )
            rem_rp1_b = max(dollars(0), l8_b - paid_rp1_b)
            pen_rp1_b = (
                l8_b * (used_rp1_b / 365) * 0.08
                + rem_rp1_b * ((max_days_rp1_b - used_rp1_b) / 365) * 0.08
            )
        else:
            rem_rp1_b = l8_b
            pen_rp1_b = l8_b * (max_days_rp1_b / 365) * 0.08

        if rem_rp1_b > dollars(0):
            max_days_rp2_b = lookup(
                context,
                "ca.form5805.maximum_days_in_rate_period",
                keys=[whole_number(2), whole_number(2)],
                type="whole_number",
                column="max_days",
            )
            if max_days_rp2_b is None:
                max_days_rp2_b = whole_number(289)
            days_rp2_b = fact(
                context,
                "ca.form5805.worksheet_ii.rate_period_2_days.period_2",
                type="whole_number",
                label="Days from 7/1/25 to date column (b) underpayment was paid or 4/15/26",
                description="Worksheet II, line 12, column (b): Number of days from July 1, 2025 to the date the remaining column (b) underpayment was paid or April 15, 2026, whichever is earlier (leave blank if unpaid through 4/15/26).",
            )
            used_rp2_b = (
                max_days_rp2_b
                if days_rp2_b is None
                else min(max(whole_number(0), days_rp2_b), max_days_rp2_b)
            )
            if used_rp2_b < max_days_rp2_b:
                rp2_pay_b = fact(
                    context,
                    "ca.form5805.worksheet_ii.rate_period_2_subsequent_payment.period_2",
                    type="money",
                    label="Subsequent payment applied to column (b) underpayment before 4/15/26",
                    description="Amount paid before April 15, 2026 toward the remaining column (b) underpayment (leave blank if paid in full).",
                )
                paid_rp2_b = rp2_pay_b if rp2_pay_b is not None else rem_rp1_b
                rem_rp2_b = max(dollars(0), rem_rp1_b - paid_rp2_b)
                pen_rp2_b = (
                    rem_rp1_b * (used_rp2_b / 365) * 0.07
                    + rem_rp2_b * ((max_days_rp2_b - used_rp2_b) / 365) * 0.07
                )
            else:
                pen_rp2_b = rem_rp1_b * (max_days_rp2_b / 365) * 0.07

    # Column (c)
    pen_rp2_c = dollars(0)
    if l8_c > dollars(0):
        max_days_rp2_c = lookup(
            context,
            "ca.form5805.maximum_days_in_rate_period",
            keys=[whole_number(3), whole_number(2)],
            type="whole_number",
            column="max_days",
        )
        if max_days_rp2_c is None:
            max_days_rp2_c = whole_number(212)
        days_rp2_c = fact(
            context,
            "ca.form5805.worksheet_ii.rate_period_2_days.period_3",
            type="whole_number",
            label="Days from 9/15/25 to date column (c) underpayment was paid or 4/15/26",
            description="Worksheet II, line 12, column (c): Number of days from September 15, 2025 to the date the column (c) underpayment was paid or April 15, 2026, whichever is earlier (leave blank if unpaid through 4/15/26).",
        )
        used_rp2_c = (
            max_days_rp2_c
            if days_rp2_c is None
            else min(max(whole_number(0), days_rp2_c), max_days_rp2_c)
        )
        if used_rp2_c < max_days_rp2_c:
            rp2_pay_c = fact(
                context,
                "ca.form5805.worksheet_ii.rate_period_2_subsequent_payment.period_3",
                type="money",
                label="Subsequent payment applied to column (c) underpayment before 4/15/26",
                description="Amount paid before April 15, 2026 toward the column (c) underpayment (leave blank if paid in full).",
            )
            paid_rp2_c = rp2_pay_c if rp2_pay_c is not None else l8_c
            rem_rp2_c = max(dollars(0), l8_c - paid_rp2_c)
            pen_rp2_c = (
                l8_c * (used_rp2_c / 365) * 0.07
                + rem_rp2_c * ((max_days_rp2_c - used_rp2_c) / 365) * 0.07
            )
        else:
            pen_rp2_c = l8_c * (max_days_rp2_c / 365) * 0.07

    # Column (d)
    pen_rp2_d = dollars(0)
    if l8_d > dollars(0):
        max_days_rp2_d = lookup(
            context,
            "ca.form5805.maximum_days_in_rate_period",
            keys=[whole_number(4), whole_number(2)],
            type="whole_number",
            column="max_days",
        )
        if max_days_rp2_d is None:
            max_days_rp2_d = whole_number(90)
        days_rp2_d = fact(
            context,
            "ca.form5805.worksheet_ii.rate_period_2_days.period_4",
            type="whole_number",
            label="Days from 1/15/26 to date column (d) underpayment was paid or 4/15/26",
            description="Worksheet II, line 12, column (d): Number of days from January 15, 2026 to the date the column (d) underpayment was paid or April 15, 2026, whichever is earlier (leave blank if unpaid through 4/15/26).",
        )
        used_rp2_d = (
            max_days_rp2_d
            if days_rp2_d is None
            else min(max(whole_number(0), days_rp2_d), max_days_rp2_d)
        )
        if used_rp2_d < max_days_rp2_d:
            rp2_pay_d = fact(
                context,
                "ca.form5805.worksheet_ii.rate_period_2_subsequent_payment.period_4",
                type="money",
                label="Subsequent payment applied to column (d) underpayment before 4/15/26",
                description="Amount paid before April 15, 2026 toward the column (d) underpayment (leave blank if paid in full).",
            )
            paid_rp2_d = rp2_pay_d if rp2_pay_d is not None else l8_d
            rem_rp2_d = max(dollars(0), l8_d - paid_rp2_d)
            pen_rp2_d = (
                l8_d * (used_rp2_d / 365) * 0.07
                + rem_rp2_d * ((max_days_rp2_d - used_rp2_d) / 365) * 0.07
            )
        else:
            pen_rp2_d = l8_d * (max_days_rp2_d / 365) * 0.07

    ws2_penalty = round_dollars(
        pen_rp1_a + pen_rp2_a + pen_rp1_b + pen_rp2_b + pen_rp2_c + pen_rp2_d
    )

    if q1_yes == "yes":
        waiver_amount = fact(
            context,
            "ca.form5805.penalty_waiver_amount",
            type="money",
            label="Amount of penalty requested to be waived",
            description="Amount of the underpayment penalty you are requesting to be waived (written in parentheses on the dotted line next to Part II, line 13 or Worksheet II, line 14).",
        )
        waived = waiver_amount if waiver_amount is not None else dollars(0)
        return value(
            max(dollars(0), ws2_penalty - waived),
            evidence=[
                short_method_disqual,
                ws2_line1_instr,
                ws2_line2_withholding_instr,
                ws2_lines_3_9_instr,
                ws2_days_instr,
                ws2_subsequent_instr,
                ws2_line11_instr,
                ws2_line13_instr,
                ws2_line14_instr,
                waiver_instr,
            ],
        )

    return value(
        ws2_penalty,
        evidence=[
            short_method_disqual,
            ws2_line1_instr,
            ws2_line2_withholding_instr,
            ws2_lines_3_9_instr,
            ws2_days_instr,
            ws2_subsequent_instr,
            ws2_line11_instr,
            ws2_line13_instr,
            ws2_line14_instr,
        ],
    )

@field_rule(target="ca.source_documents.2025_5805.page_3.field_1", type="money", mode="user_entry")
def part_iii_california_agi_col_a(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_1_text = embedded("1 Enter your California AGI for each period.")
    col_a_period = embedded("1/1/25 to 3/31/25")
    line_1_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 1 – Figure your total income minus your adjustments to income for each period from January 1, 2025 to the\nending date of each period (the amounts are cumulative). Include your share of partnership or S corporation income or\nloss items for the period.",
    )
    line_1_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 1 – Enter your total AGI for each period. Your total AGI is your AGI for the period from all sources.",
    )

    agi = fact(
        context,
        "ca.form5805.annualized.california_agi.col_a",
        type="money",
        label="California AGI for period (a) (1/1/25 to 3/31/25)",
        description="California AGI for 1/1/25 to 3/31/25 (Form 540NR filers: total AGI from all sources; Estates or Trusts: Form 541, line 20 attributable to 1/1/25 to 2/28/25).",
    )
    if agi is None:
        return no_value(evidence=[line_1_text, col_a_period, line_1_instr, line_1_540nr])
    return value(agi, evidence=[line_1_text, col_a_period, line_1_instr, line_1_540nr])


@field_rule(target="ca.source_documents.2025_5805.page_3.field_2", type="money", mode="user_entry")
def part_iii_california_agi_col_b(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_1_text = embedded("1 Enter your California AGI for each period.")
    col_b_period = embedded("1/1/25 to 5/31/25")
    line_1_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 1 – Figure your total income minus your adjustments to income for each period from January 1, 2025 to the\nending date of each period (the amounts are cumulative). Include your share of partnership or S corporation income or\nloss items for the period.",
    )
    line_1_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 1 – Enter your total AGI for each period. Your total AGI is your AGI for the period from all sources.",
    )

    agi = fact(
        context,
        "ca.form5805.annualized.california_agi.col_b",
        type="money",
        label="California AGI for period (b) (1/1/25 to 5/31/25)",
        description="California AGI for 1/1/25 to 5/31/25 (Form 540NR filers: total AGI from all sources; Estates or Trusts: Form 541, line 20 attributable to 1/1/25 to 4/30/25).",
    )
    if agi is None:
        return no_value(evidence=[line_1_text, col_b_period, line_1_instr, line_1_540nr])
    return value(agi, evidence=[line_1_text, col_b_period, line_1_instr, line_1_540nr])


@field_rule(target="ca.source_documents.2025_5805.page_3.field_3", type="money", mode="user_entry")
def part_iii_california_agi_col_c(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_1_text = embedded("1 Enter your California AGI for each period.")
    col_c_period = embedded("1/1/25 to 8/31/25")
    line_1_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 1 – Figure your total income minus your adjustments to income for each period from January 1, 2025 to the\nending date of each period (the amounts are cumulative). Include your share of partnership or S corporation income or\nloss items for the period.",
    )
    line_1_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 1 – Enter your total AGI for each period. Your total AGI is your AGI for the period from all sources.",
    )

    agi = fact(
        context,
        "ca.form5805.annualized.california_agi.col_c",
        type="money",
        label="California AGI for period (c) (1/1/25 to 8/31/25)",
        description="California AGI for 1/1/25 to 8/31/25 (Form 540NR filers: total AGI from all sources; Estates or Trusts: Form 541, line 20 attributable to 1/1/25 to 7/31/25).",
    )
    if agi is None:
        return no_value(evidence=[line_1_text, col_c_period, line_1_instr, line_1_540nr])
    return value(agi, evidence=[line_1_text, col_c_period, line_1_instr, line_1_540nr])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_4",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.california_agi.col_d",
)
def part_iii_california_agi_col_d(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_1_text = embedded("1 Enter your California AGI for each period.")
    col_d_period = embedded("1/1/25 to 12/31/25")
    estates_trusts_dates = embedded(
        "Estates and trusts, do not use the period ending dates\nshown to the right. Instead, use the following: 2/28/25,\n4/30/25, 7/31/25, and 11/30/25."
    )
    estates_trusts_line_1 = embedded("Estates or Trusts, enter the amount from Form 541,")
    line_1_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 1 – Figure your total income minus your adjustments to income for each period from January 1, 2025 to the\nending date of each period (the amounts are cumulative). Include your share of partnership or S corporation income or\nloss items for the period.",
    )
    line_1_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 1 – Enter your total AGI for each period. Your total AGI is your AGI for the period from all sources.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        description="Select the 2025 California tax return form you are filing (Form 540, Form 540NR, or Form 541).",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
        if ca_agi is None:
            return no_value(evidence=[line_1_text, col_d_period, line_1_instr])
        return value(ca_agi, evidence=[line_1_text, col_d_period, line_1_instr])

    if return_form == "form_540nr":
        total_agi = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        if total_agi is None:
            return no_value(evidence=[line_1_text, col_d_period, line_1_540nr])
        return value(total_agi, evidence=[line_1_text, col_d_period, line_1_540nr])

    if return_form == "form_541":
        form_541_agi = fact(
            context,
            "ca.form5805.annualized.california_agi.col_d_from_form_541",
            type="money",
            label="Taxable income from Form 541, line 20 for period (d) (1/1/25 to 11/30/25)",
            description="Estates or Trusts: amount from 2025 Form 541, California Fiduciary Income Tax Return, line 20 attributable to the period 1/1/25 to 11/30/25.",
        )
        if form_541_agi is None:
            return no_value(
                evidence=[line_1_text, estates_trusts_dates, estates_trusts_line_1, line_1_instr]
            )
        return value(
            form_541_agi,
            evidence=[line_1_text, estates_trusts_dates, estates_trusts_line_1, line_1_instr],
        )

    return no_value(evidence=[line_1_text, col_d_period, line_1_instr])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_5",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.annualization_amount",
)
def annualized_period_1_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("2 Annualization amounts. Estates or Trusts,")
    col_source = embedded(
        "Line 2 . Annualization amounts. Estates or Trusts, see instructions. Column (a). 1/1/25 to 3/31/25 . 4"
    )
    printed_source = embedded("4")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 2 – Form 541 filers. Do not use amounts shown in column (a) through column (d). Instead, use 6, 3, 1.71429,\nand 1.09091, respectively, as the annualization amounts.",
    )
    if return_form == "form_541":
        return value(6, evidence=[line_source, f541_inst])
    return value(4, evidence=[line_source, col_source, printed_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_6",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.annualization_amount",
)
def annualized_period_2_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("2 Annualization amounts. Estates or Trusts,")
    col_source = embedded("Line 2 . Column (b). 1/1/25 to 5/31/25 . 2.4")
    printed_source = embedded("2.4")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 2 – Form 541 filers. Do not use amounts shown in column (a) through column (d). Instead, use 6, 3, 1.71429,\nand 1.09091, respectively, as the annualization amounts.",
    )
    if return_form == "form_541":
        return value(3, evidence=[line_source, f541_inst])
    return value(2.4, evidence=[line_source, col_source, printed_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_7",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.annualization_amount",
)
def annualized_period_3_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("2 Annualization amounts. Estates or Trusts,")
    col_source = embedded("Line 2 . Column (c). 1/1/25 to 8/31/25 . 1.5")
    printed_source = embedded("1.5")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 2 – Form 541 filers. Do not use amounts shown in column (a) through column (d). Instead, use 6, 3, 1.71429,\nand 1.09091, respectively, as the annualization amounts.",
    )
    if return_form == "form_541":
        return value(1.71429, evidence=[line_source, f541_inst])
    return value(1.5, evidence=[line_source, col_source, printed_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_8",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.annualization_amount",
)
def annualized_period_4_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("2 Annualization amounts. Estates or Trusts,")
    col_source = embedded("Line 2 . Column (d). 1/1/25 to 12/31/25 . 1")
    printed_source = embedded("1")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 2 – Form 541 filers. Do not use amounts shown in column (a) through column (d). Instead, use 6, 3, 1.71429,\nand 1.09091, respectively, as the annualization amounts.",
    )
    if return_form == "form_541":
        return value(1.09091, evidence=[line_source, f541_inst])
    return value(1, evidence=[line_source, col_source, printed_source])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_9",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.annualized_income",
)
def annualized_income_period_1(context):
    line_1 = field(context, "ca.source_documents.2025_5805.page_3.field_1", type="money")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_5", type="rate")
    source = embedded("3 Annualized income. Multiply line 1 by line 2 . . . . . . . . . . 3")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    if line_1 is None or line_2 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_1 * line_2), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_10",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.annualized_income",
)
def annualized_income_period_2(context):
    line_1 = field(context, "ca.source_documents.2025_5805.page_3.field_2", type="money")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_6", type="rate")
    source = embedded("3 Annualized income. Multiply line 1 by line 2 . . . . . . . . . . 3")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    if line_1 is None or line_2 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_1 * line_2), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_11",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.annualized_income",
)
def annualized_income_period_3(context):
    line_1 = field(context, "ca.source_documents.2025_5805.page_3.field_3", type="money")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_7", type="rate")
    source = embedded("3 Annualized income. Multiply line 1 by line 2 . . . . . . . . . . 3")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    if line_1 is None or line_2 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_1 * line_2), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_12",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.annualized_income",
)
def annualized_income_period_4(context):
    line_1 = field(context, "ca.source_documents.2025_5805.page_3.field_4", type="money")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_8", type="rate")
    source = embedded("3 Annualized income. Multiply line 1 by line 2 . . . . . . . . . . 3")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    if line_1 is None or line_2 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_1 * line_2), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_13",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.itemized_deductions.col_a",
)
def part_iii_itemized_deductions_col_a(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_4_text = embedded("4 Enter your itemized deductions for the period shown in each")
    no_itemize_text = embedded("If you do not itemize deductions, enter -0- here and\non line 6.")
    estates_trusts_text = embedded(
        "Estates or Trusts, enter -0- here, skip to line 9,\nand enter the amount from line 3 on line 9"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    period_text = embedded("1/1/25 to 3/31/25")

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_541":
        return value(dollars(0), evidence=[line_4_text, estates_trusts_text, period_text])

    if return_form == "form_540":
        full_year_itemized = semantic_value(context, "itemized_deductions_combined", type="money")
        full_year_itemized_after_agi = semantic_value(
            context, "itemized_deductions_after_agi_limitation", type="money"
        )
    elif return_form == "form_540nr":
        full_year_itemized = semantic_value(
            context, "total_itemized_deductions_combined", type="money"
        )
        full_year_itemized_after_agi = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
    else:
        return no_value(evidence=[line_4_text, period_text])

    if full_year_itemized is None or full_year_itemized <= dollars(0):
        return value(dollars(0), evidence=[line_4_text, no_itemize_text, period_text])

    standard_deduction = field(
        context,
        "ca.source_documents.2025_5805.page_3.field_25",
        type="money",
        blank="zero",
    )
    if standard_deduction > dollars(0) and (
        full_year_itemized_after_agi is None
        or full_year_itemized_after_agi <= standard_deduction
    ):
        return value(
            dollars(0),
            evidence=[line_4_text, no_itemize_text, line_7_text, period_text],
        )

    period_deductions = fact(
        context,
        "ca.form5805.annualized.period_itemized_deductions.col_a",
        type="money",
        label="California itemized deductions for 1/1/25 to 3/31/25 (from federal Schedule A (Form 1040) adjusted for California)",
        description="Itemized deductions paid or incurred from 1/1/25 to 3/31/25, figured from federal Schedule A (Form 1040) with California adjustments (before the California AGI limitation).",
    )
    if period_deductions is None:
        return no_value(evidence=[line_4_text, period_text])
    return value(period_deductions, evidence=[line_4_text, period_text])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_14",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.itemized_deductions.col_b",
)
def part_iii_itemized_deductions_col_b(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_4_text = embedded("4 Enter your itemized deductions for the period shown in each")
    no_itemize_text = embedded("If you do not itemize deductions, enter -0- here and\non line 6.")
    estates_trusts_text = embedded(
        "Estates or Trusts, enter -0- here, skip to line 9,\nand enter the amount from line 3 on line 9"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    period_text = embedded("1/1/25 to 5/31/25")

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_541":
        return value(dollars(0), evidence=[line_4_text, estates_trusts_text, period_text])

    if return_form == "form_540":
        full_year_itemized = semantic_value(context, "itemized_deductions_combined", type="money")
        full_year_itemized_after_agi = semantic_value(
            context, "itemized_deductions_after_agi_limitation", type="money"
        )
    elif return_form == "form_540nr":
        full_year_itemized = semantic_value(
            context, "total_itemized_deductions_combined", type="money"
        )
        full_year_itemized_after_agi = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
    else:
        return no_value(evidence=[line_4_text, period_text])

    if full_year_itemized is None or full_year_itemized <= dollars(0):
        return value(dollars(0), evidence=[line_4_text, no_itemize_text, period_text])

    standard_deduction = field(
        context,
        "ca.source_documents.2025_5805.page_3.field_25",
        type="money",
        blank="zero",
    )
    if standard_deduction > dollars(0) and (
        full_year_itemized_after_agi is None
        or full_year_itemized_after_agi <= standard_deduction
    ):
        return value(
            dollars(0),
            evidence=[line_4_text, no_itemize_text, line_7_text, period_text],
        )

    period_deductions = fact(
        context,
        "ca.form5805.annualized.period_itemized_deductions.col_b",
        type="money",
        label="California itemized deductions for 1/1/25 to 5/31/25 (from federal Schedule A (Form 1040) adjusted for California)",
        description="Itemized deductions paid or incurred from 1/1/25 to 5/31/25, figured from federal Schedule A (Form 1040) with California adjustments (before the California AGI limitation).",
    )
    if period_deductions is None:
        return no_value(evidence=[line_4_text, period_text])
    return value(period_deductions, evidence=[line_4_text, period_text])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_15",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.itemized_deductions.col_c",
)
def part_iii_itemized_deductions_col_c(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_4_text = embedded("4 Enter your itemized deductions for the period shown in each")
    no_itemize_text = embedded("If you do not itemize deductions, enter -0- here and\non line 6.")
    estates_trusts_text = embedded(
        "Estates or Trusts, enter -0- here, skip to line 9,\nand enter the amount from line 3 on line 9"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    period_text = embedded("1/1/25 to 8/31/25")

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_541":
        return value(dollars(0), evidence=[line_4_text, estates_trusts_text, period_text])

    if return_form == "form_540":
        full_year_itemized = semantic_value(context, "itemized_deductions_combined", type="money")
        full_year_itemized_after_agi = semantic_value(
            context, "itemized_deductions_after_agi_limitation", type="money"
        )
    elif return_form == "form_540nr":
        full_year_itemized = semantic_value(
            context, "total_itemized_deductions_combined", type="money"
        )
        full_year_itemized_after_agi = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
    else:
        return no_value(evidence=[line_4_text, period_text])

    if full_year_itemized is None or full_year_itemized <= dollars(0):
        return value(dollars(0), evidence=[line_4_text, no_itemize_text, period_text])

    standard_deduction = field(
        context,
        "ca.source_documents.2025_5805.page_3.field_25",
        type="money",
        blank="zero",
    )
    if standard_deduction > dollars(0) and (
        full_year_itemized_after_agi is None
        or full_year_itemized_after_agi <= standard_deduction
    ):
        return value(
            dollars(0),
            evidence=[line_4_text, no_itemize_text, line_7_text, period_text],
        )

    period_deductions = fact(
        context,
        "ca.form5805.annualized.period_itemized_deductions.col_c",
        type="money",
        label="California itemized deductions for 1/1/25 to 8/31/25 (from federal Schedule A (Form 1040) adjusted for California)",
        description="Itemized deductions paid or incurred from 1/1/25 to 8/31/25, figured from federal Schedule A (Form 1040) with California adjustments (before the California AGI limitation).",
    )
    if period_deductions is None:
        return no_value(evidence=[line_4_text, period_text])
    return value(period_deductions, evidence=[line_4_text, period_text])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_16",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.itemized_deductions.col_d",
)
def part_iii_itemized_deductions_col_d(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_4_text = embedded("4 Enter your itemized deductions for the period shown in each")
    no_itemize_text = embedded("If you do not itemize deductions, enter -0- here and\non line 6.")
    estates_trusts_text = embedded(
        "Estates or Trusts, enter -0- here, skip to line 9,\nand enter the amount from line 3 on line 9"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    period_text = embedded("1/1/25 to 12/31/25")

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_541":
        return value(dollars(0), evidence=[line_4_text, estates_trusts_text, period_text])

    if return_form == "form_540":
        full_year_itemized = semantic_value(context, "itemized_deductions_combined", type="money")
        full_year_itemized_after_agi = semantic_value(
            context, "itemized_deductions_after_agi_limitation", type="money"
        )
    elif return_form == "form_540nr":
        full_year_itemized = semantic_value(
            context, "total_itemized_deductions_combined", type="money"
        )
        full_year_itemized_after_agi = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
    else:
        return no_value(evidence=[line_4_text, period_text])

    if full_year_itemized is None or full_year_itemized <= dollars(0):
        return value(dollars(0), evidence=[line_4_text, no_itemize_text, period_text])

    standard_deduction = field(
        context,
        "ca.source_documents.2025_5805.page_3.field_25",
        type="money",
        blank="zero",
    )
    if standard_deduction > dollars(0) and (
        full_year_itemized_after_agi is None
        or full_year_itemized_after_agi <= standard_deduction
    ):
        return value(
            dollars(0),
            evidence=[line_4_text, no_itemize_text, line_7_text, period_text],
        )

    return value(full_year_itemized, evidence=[line_4_text, period_text])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_17",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.itemized_deductions_annualization_amount",
)
def annualized_period_1_itemized_deductions_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("5 Annualization amounts. . . . . . . . . . . . . . . . . . . . . . . . . . . 5")
    f541_skip = embedded("Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9")
    if return_form == "form_541":
        return no_value(evidence=[line_source, f541_skip])

    col_source = embedded("Line 5 . Annualization amounts. Column (a). 1/1/25 to 3/31/25 . 4")
    printed_source = embedded("4")
    return value(4, evidence=[line_source, col_source, printed_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_18",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.itemized_deductions_annualization_amount",
)
def annualized_period_2_itemized_deductions_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("5 Annualization amounts. . . . . . . . . . . . . . . . . . . . . . . . . . . 5")
    f541_skip = embedded("Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9")
    if return_form == "form_541":
        return no_value(evidence=[line_source, f541_skip])

    col_source = embedded("Line 5 . Column (b). 1/1/25 to 5/31/25 . 2.4")
    printed_source = embedded("2.4")
    return value(2.4, evidence=[line_source, col_source, printed_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_19",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.itemized_deductions_annualization_amount",
)
def annualized_period_3_itemized_deductions_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("5 Annualization amounts. . . . . . . . . . . . . . . . . . . . . . . . . . . 5")
    f541_skip = embedded("Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9")
    if return_form == "form_541":
        return no_value(evidence=[line_source, f541_skip])

    col_source = embedded("Line 5 . Column (c). 1/1/25 to 8/31/25 . 1.5")
    printed_source = embedded("1.5")
    return value(1.5, evidence=[line_source, col_source, printed_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_20",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.itemized_deductions_annualization_amount",
)
def annualized_period_4_itemized_deductions_annualization_amount(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    line_source = embedded("5 Annualization amounts. . . . . . . . . . . . . . . . . . . . . . . . . . . 5")
    f541_skip = embedded("Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9")
    if return_form == "form_541":
        return no_value(evidence=[line_source, f541_skip])

    col_source = embedded("Line 5 . Column (d). 1/1/25 to 12/31/25 . 1")
    printed_source = embedded("1")
    return value(1, evidence=[line_source, col_source, printed_source])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_21",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.annualized_itemized_deductions",
)
def annualized_period_1_annualized_itemized_deductions(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "If your income varied during the year, you may be able to lower or eliminate the amount of one or more required\ninstallments by using the annualized income installment method.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_intro])

    line_6_label = embedded("6 Annualized itemized deductions. Multiply line 4 by line 5.")
    col_source = embedded(
        "Line 6 . Annualized itemized deductions. Multiply line 4 by line 5 . See instructions. Column (a). 1/1/25 to 3/31/25 ."
    )
    line_4_detail = embedded(
        "If you do not itemize deductions, enter -0- here and   on line 6. Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9"
    )
    line_6_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 6 – Multiply line 4 by line 5 and enter the result on line 6. Your annualized itemized deductions are limited if, in\nany quarter, federal annualized income (use Federal Annualized Income Worksheet below) is greater than:\n\n•  $504,411 (married/RDP filing jointly or qualifying surviving spouse/RDP).\n\n•  $252,203 (single or married/RDP filing separately).\n\n•  $378,310 (head of household).",
    )
    fed_ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "1. Enter your federal AGI* for each period (see\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 1). (Estates and trusts, enter your taxable income\nwithout your exemption for each period.)\n2. Annualization amounts. (Estates and trusts, see\t4\t2.4\t1.5\t1\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 2)\n3. Annualized federal income. Multiply line 1 by line 2",
    )
    ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "Use the following worksheet to figure the amount to enter on Part III, line 6 for each period federal annualized income\nreaches the above amounts.\n\n1. Enter the amount from Part III, line 4\n\n2. Add the amounts on federal Schedule A (Form 1040), line 4, line 9, and line 15 plus any gambling losses included\non line 16\n\n3. Subtract line 2 from line 1\n\n4. Enter the number from Part III, line 5\n\n5. Multiply the amount on line 1 by line 4. If the amount on line 3 is zero, stop here and enter the amount from line 5\non Part III, line 6.\n\n6. Multiply the amount on line 3 by the number on line 4\n\n7. Multiply the amount on line 6 by 80% (.80)\n\n8. Enter the amount from Federal Annualized Income Worksheet, line 3\n\n9. Enter the amount shown from line 6 line instructions for your filing status\n\n10. Subtract line 9 from line 8\n\n11. Multiply the amount on line 10 by 6% (.06)\n\n12. Enter the smaller of line 7 or line 11\n\n13. Subtract line 12 from line 5. Enter the result here and on Part III, line 6",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        return no_value(evidence=[line_6_label, line_4_detail, col_source])

    line_4 = field(context, "ca.source_documents.2025_5805.page_3.field_13", type="money")
    line_5 = field(context, "ca.source_documents.2025_5805.page_3.field_17", type="rate")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_5", type="rate")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[line_6_label, col_source])

    if line_4 <= dollars(0):
        return value(dollars(0), evidence=[line_6_label, line_4_detail, col_source])

    if line_2 is None:
        return no_value(evidence=[line_6_label, col_source, fed_ws_instr])

    if return_form == "form_540":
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
    elif return_form == "form_540nr":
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
    else:
        return no_value(evidence=[line_6_label, col_source])

    if filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
        threshold = dollars(504411)
    elif filing_status == "head_of_household":
        threshold = dollars(378310)
    elif filing_status in ("single", "married_filing_separately"):
        threshold = dollars(252203)
    else:
        return no_value(evidence=[line_6_label, col_source, line_6_instr])

    fed_agi = fact(
        context,
        "ca.form5805.annualized.federal_agi.col_a",
        type="money",
        label="Federal AGI for 1/1/25 to 3/31/25 (federal Form 2210, Schedule AI, Part I, line 1)",
        description="Federal adjusted gross income for 1/1/25 to 3/31/25, figured under the instructions for federal Form 2210, Schedule AI, Part I, line 1. Military servicemembers domiciled outside California must subtract military pay for the period from federal AGI.",
    )
    if fed_agi is None:
        return no_value(evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr])

    fed_annualized_income = fed_agi * line_2
    w1 = line_4
    w5 = w1 * line_5
    if fed_annualized_income <= threshold:
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr],
        )

    w2 = fact(
        context,
        "ca.form5805.annualized.excluded_itemized_deductions.col_a",
        type="money",
        label="Federal Schedule A (Form 1040) lines 4, 9, 15, and gambling losses on line 16 for 1/1/25 to 3/31/25",
        description="Sum of federal Schedule A (Form 1040), line 4 (medical and dental expenses), line 9 (investment interest), line 15 (casualty and theft losses), plus any gambling losses included on line 16 for the period 1/1/25 to 3/31/25.",
    )
    if w2 is None:
        w2 = dollars(0)

    w3 = max(dollars(0), w1 - w2)
    if w3 <= dollars(0):
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
        )

    w6 = w3 * line_5
    w7 = w6 * 0.80
    w10 = fed_annualized_income - threshold
    w11 = w10 * 0.06
    w12 = min(w7, w11)
    return value(
        round_dollars(w5 - w12),
        evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_22",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.annualized_itemized_deductions",
)
def annualized_period_2_annualized_itemized_deductions(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "If your income varied during the year, you may be able to lower or eliminate the amount of one or more required\ninstallments by using the annualized income installment method.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_intro])

    line_6_label = embedded("6 Annualized itemized deductions. Multiply line 4 by line 5.")
    col_source = embedded("Line 6 . Column (b). 1/1/25 to 5/31/25 .")
    line_4_detail = embedded(
        "If you do not itemize deductions, enter -0- here and   on line 6. Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9"
    )
    line_6_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 6 – Multiply line 4 by line 5 and enter the result on line 6. Your annualized itemized deductions are limited if, in\nany quarter, federal annualized income (use Federal Annualized Income Worksheet below) is greater than:\n\n•  $504,411 (married/RDP filing jointly or qualifying surviving spouse/RDP).\n\n•  $252,203 (single or married/RDP filing separately).\n\n•  $378,310 (head of household).",
    )
    fed_ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "1. Enter your federal AGI* for each period (see\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 1). (Estates and trusts, enter your taxable income\nwithout your exemption for each period.)\n2. Annualization amounts. (Estates and trusts, see\t4\t2.4\t1.5\t1\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 2)\n3. Annualized federal income. Multiply line 1 by line 2",
    )
    ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "Use the following worksheet to figure the amount to enter on Part III, line 6 for each period federal annualized income\nreaches the above amounts.\n\n1. Enter the amount from Part III, line 4\n\n2. Add the amounts on federal Schedule A (Form 1040), line 4, line 9, and line 15 plus any gambling losses included\non line 16\n\n3. Subtract line 2 from line 1\n\n4. Enter the number from Part III, line 5\n\n5. Multiply the amount on line 1 by line 4. If the amount on line 3 is zero, stop here and enter the amount from line 5\non Part III, line 6.\n\n6. Multiply the amount on line 3 by the number on line 4\n\n7. Multiply the amount on line 6 by 80% (.80)\n\n8. Enter the amount from Federal Annualized Income Worksheet, line 3\n\n9. Enter the amount shown from line 6 line instructions for your filing status\n\n10. Subtract line 9 from line 8\n\n11. Multiply the amount on line 10 by 6% (.06)\n\n12. Enter the smaller of line 7 or line 11\n\n13. Subtract line 12 from line 5. Enter the result here and on Part III, line 6",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        return no_value(evidence=[line_6_label, line_4_detail, col_source])

    line_4 = field(context, "ca.source_documents.2025_5805.page_3.field_14", type="money")
    line_5 = field(context, "ca.source_documents.2025_5805.page_3.field_18", type="rate")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_6", type="rate")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[line_6_label, col_source])

    if line_4 <= dollars(0):
        return value(dollars(0), evidence=[line_6_label, line_4_detail, col_source])

    if line_2 is None:
        return no_value(evidence=[line_6_label, col_source, fed_ws_instr])

    if return_form == "form_540":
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
    elif return_form == "form_540nr":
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
    else:
        return no_value(evidence=[line_6_label, col_source])

    if filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
        threshold = dollars(504411)
    elif filing_status == "head_of_household":
        threshold = dollars(378310)
    elif filing_status in ("single", "married_filing_separately"):
        threshold = dollars(252203)
    else:
        return no_value(evidence=[line_6_label, col_source, line_6_instr])

    fed_agi = fact(
        context,
        "ca.form5805.annualized.federal_agi.col_b",
        type="money",
        label="Federal AGI for 1/1/25 to 5/31/25 (federal Form 2210, Schedule AI, Part I, line 1)",
        description="Federal adjusted gross income for 1/1/25 to 5/31/25, figured under the instructions for federal Form 2210, Schedule AI, Part I, line 1. Military servicemembers domiciled outside California must subtract military pay for the period from federal AGI.",
    )
    if fed_agi is None:
        return no_value(evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr])

    fed_annualized_income = fed_agi * line_2
    w1 = line_4
    w5 = w1 * line_5
    if fed_annualized_income <= threshold:
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr],
        )

    w2 = fact(
        context,
        "ca.form5805.annualized.excluded_itemized_deductions.col_b",
        type="money",
        label="Federal Schedule A (Form 1040) lines 4, 9, 15, and gambling losses on line 16 for 1/1/25 to 5/31/25",
        description="Sum of federal Schedule A (Form 1040), line 4 (medical and dental expenses), line 9 (investment interest), line 15 (casualty and theft losses), plus any gambling losses included on line 16 for the period 1/1/25 to 5/31/25.",
    )
    if w2 is None:
        w2 = dollars(0)

    w3 = max(dollars(0), w1 - w2)
    if w3 <= dollars(0):
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
        )

    w6 = w3 * line_5
    w7 = w6 * 0.80
    w10 = fed_annualized_income - threshold
    w11 = w10 * 0.06
    w12 = min(w7, w11)
    return value(
        round_dollars(w5 - w12),
        evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_23",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.annualized_itemized_deductions",
)
def annualized_period_3_annualized_itemized_deductions(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "If your income varied during the year, you may be able to lower or eliminate the amount of one or more required\ninstallments by using the annualized income installment method.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_intro])

    line_6_label = embedded("6 Annualized itemized deductions. Multiply line 4 by line 5.")
    col_source = embedded("Line 6 . Column (c). 1/1/25 to 8/31/25 .")
    line_4_detail = embedded(
        "If you do not itemize deductions, enter -0- here and   on line 6. Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9"
    )
    line_6_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 6 – Multiply line 4 by line 5 and enter the result on line 6. Your annualized itemized deductions are limited if, in\nany quarter, federal annualized income (use Federal Annualized Income Worksheet below) is greater than:\n\n•  $504,411 (married/RDP filing jointly or qualifying surviving spouse/RDP).\n\n•  $252,203 (single or married/RDP filing separately).\n\n•  $378,310 (head of household).",
    )
    fed_ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "1. Enter your federal AGI* for each period (see\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 1). (Estates and trusts, enter your taxable income\nwithout your exemption for each period.)\n2. Annualization amounts. (Estates and trusts, see\t4\t2.4\t1.5\t1\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 2)\n3. Annualized federal income. Multiply line 1 by line 2",
    )
    ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "Use the following worksheet to figure the amount to enter on Part III, line 6 for each period federal annualized income\nreaches the above amounts.\n\n1. Enter the amount from Part III, line 4\n\n2. Add the amounts on federal Schedule A (Form 1040), line 4, line 9, and line 15 plus any gambling losses included\non line 16\n\n3. Subtract line 2 from line 1\n\n4. Enter the number from Part III, line 5\n\n5. Multiply the amount on line 1 by line 4. If the amount on line 3 is zero, stop here and enter the amount from line 5\non Part III, line 6.\n\n6. Multiply the amount on line 3 by the number on line 4\n\n7. Multiply the amount on line 6 by 80% (.80)\n\n8. Enter the amount from Federal Annualized Income Worksheet, line 3\n\n9. Enter the amount shown from line 6 line instructions for your filing status\n\n10. Subtract line 9 from line 8\n\n11. Multiply the amount on line 10 by 6% (.06)\n\n12. Enter the smaller of line 7 or line 11\n\n13. Subtract line 12 from line 5. Enter the result here and on Part III, line 6",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        return no_value(evidence=[line_6_label, line_4_detail, col_source])

    line_4 = field(context, "ca.source_documents.2025_5805.page_3.field_15", type="money")
    line_5 = field(context, "ca.source_documents.2025_5805.page_3.field_19", type="rate")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_7", type="rate")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[line_6_label, col_source])

    if line_4 <= dollars(0):
        return value(dollars(0), evidence=[line_6_label, line_4_detail, col_source])

    if line_2 is None:
        return no_value(evidence=[line_6_label, col_source, fed_ws_instr])

    if return_form == "form_540":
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
    elif return_form == "form_540nr":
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
    else:
        return no_value(evidence=[line_6_label, col_source])

    if filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
        threshold = dollars(504411)
    elif filing_status == "head_of_household":
        threshold = dollars(378310)
    elif filing_status in ("single", "married_filing_separately"):
        threshold = dollars(252203)
    else:
        return no_value(evidence=[line_6_label, col_source, line_6_instr])

    fed_agi = fact(
        context,
        "ca.form5805.annualized.federal_agi.col_c",
        type="money",
        label="Federal AGI for 1/1/25 to 8/31/25 (federal Form 2210, Schedule AI, Part I, line 1)",
        description="Federal adjusted gross income for 1/1/25 to 8/31/25, figured under the instructions for federal Form 2210, Schedule AI, Part I, line 1. Military servicemembers domiciled outside California must subtract military pay for the period from federal AGI.",
    )
    if fed_agi is None:
        return no_value(evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr])

    fed_annualized_income = fed_agi * line_2
    w1 = line_4
    w5 = w1 * line_5
    if fed_annualized_income <= threshold:
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr],
        )

    w2 = fact(
        context,
        "ca.form5805.annualized.excluded_itemized_deductions.col_c",
        type="money",
        label="Federal Schedule A (Form 1040) lines 4, 9, 15, and gambling losses on line 16 for 1/1/25 to 8/31/25",
        description="Sum of federal Schedule A (Form 1040), line 4 (medical and dental expenses), line 9 (investment interest), line 15 (casualty and theft losses), plus any gambling losses included on line 16 for the period 1/1/25 to 8/31/25.",
    )
    if w2 is None:
        w2 = dollars(0)

    w3 = max(dollars(0), w1 - w2)
    if w3 <= dollars(0):
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
        )

    w6 = w3 * line_5
    w7 = w6 * 0.80
    w10 = fed_annualized_income - threshold
    w11 = w10 * 0.06
    w12 = min(w7, w11)
    return value(
        round_dollars(w5 - w12),
        evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_24",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.annualized_itemized_deductions",
)
def annualized_period_4_annualized_itemized_deductions(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "If your income varied during the year, you may be able to lower or eliminate the amount of one or more required\ninstallments by using the annualized income installment method.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_intro])

    line_6_label = embedded("6 Annualized itemized deductions. Multiply line 4 by line 5.")
    col_source = embedded("Line 6 . Column (d). 1/1/25 to 12/31/25 .")
    line_4_detail = embedded(
        "If you do not itemize deductions, enter -0- here and   on line 6. Estates or Trusts, enter -0- here, skip to line 9,   and enter the amount from line 3 on line 9"
    )
    line_6_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "Line 6 – Multiply line 4 by line 5 and enter the result on line 6. Your annualized itemized deductions are limited if, in\nany quarter, federal annualized income (use Federal Annualized Income Worksheet below) is greater than:\n\n•  $504,411 (married/RDP filing jointly or qualifying surviving spouse/RDP).\n\n•  $252,203 (single or married/RDP filing separately).\n\n•  $378,310 (head of household).",
    )
    fed_ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "1. Enter your federal AGI* for each period (see\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 1). (Estates and trusts, enter your taxable income\nwithout your exemption for each period.)\n2. Annualization amounts. (Estates and trusts, see\t4\t2.4\t1.5\t1\ninstructions for federal Form 2210, Schedule AI, Part I,\nline 2)\n3. Annualized federal income. Multiply line 1 by line 2",
    )
    ws_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0016",
        "Use the following worksheet to figure the amount to enter on Part III, line 6 for each period federal annualized income\nreaches the above amounts.\n\n1. Enter the amount from Part III, line 4\n\n2. Add the amounts on federal Schedule A (Form 1040), line 4, line 9, and line 15 plus any gambling losses included\non line 16\n\n3. Subtract line 2 from line 1\n\n4. Enter the number from Part III, line 5\n\n5. Multiply the amount on line 1 by line 4. If the amount on line 3 is zero, stop here and enter the amount from line 5\non Part III, line 6.\n\n6. Multiply the amount on line 3 by the number on line 4\n\n7. Multiply the amount on line 6 by 80% (.80)\n\n8. Enter the amount from Federal Annualized Income Worksheet, line 3\n\n9. Enter the amount shown from line 6 line instructions for your filing status\n\n10. Subtract line 9 from line 8\n\n11. Multiply the amount on line 10 by 6% (.06)\n\n12. Enter the smaller of line 7 or line 11\n\n13. Subtract line 12 from line 5. Enter the result here and on Part III, line 6",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        return no_value(evidence=[line_6_label, line_4_detail, col_source])

    line_4 = field(context, "ca.source_documents.2025_5805.page_3.field_16", type="money")
    line_5 = field(context, "ca.source_documents.2025_5805.page_3.field_20", type="rate")
    line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_8", type="rate")
    if line_4 is None or line_5 is None:
        return no_value(evidence=[line_6_label, col_source])

    if line_4 <= dollars(0):
        return value(dollars(0), evidence=[line_6_label, line_4_detail, col_source])

    if return_form == "form_540":
        sched_ca_line_29 = semantic_value(
            context, "itemized_deductions_after_agi_limitation", type="money"
        )
        if sched_ca_line_29 is not None:
            return value(
                sched_ca_line_29,
                evidence=[line_6_label, col_source, line_6_instr, ws_instr],
            )
    elif return_form == "form_540nr":
        sched_ca_nr_line_29 = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
        if sched_ca_nr_line_29 is not None:
            return value(
                sched_ca_nr_line_29,
                evidence=[line_6_label, col_source, line_6_instr, ws_instr],
            )
    else:
        return no_value(evidence=[line_6_label, col_source])

    if line_2 is None:
        return no_value(evidence=[line_6_label, col_source, fed_ws_instr])

    if return_form == "form_540":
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
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (federal Form 1040 or 1040-SR, line 11b)",
            description="Enter federal adjusted gross income (AGI) from federal Form 1040 or 1040-SR, line 11b (2025 Form 540, line 13).",
        )
    else:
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
        fed_agi = semantic_value(context, "adjusted_gross_income_federal_amount", type="money")
        if fed_agi is None:
            fed_agi = fact(
                context,
                "federal_adjusted_gross_income",
                type="money",
                label="Federal adjusted gross income (AGI) (federal Form 1040, 1040-SR, or 1040-NR, line 11b)",
                description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b (2025 Form 540NR, line 13).",
            )

    if filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
        threshold = dollars(504411)
    elif filing_status == "head_of_household":
        threshold = dollars(378310)
    elif filing_status in ("single", "married_filing_separately"):
        threshold = dollars(252203)
    else:
        return no_value(evidence=[line_6_label, col_source, line_6_instr])

    if fed_agi is None:
        return no_value(evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr])

    fed_annualized_income = fed_agi * line_2
    w1 = line_4
    w5 = w1 * line_5
    if fed_annualized_income <= threshold:
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr],
        )

    w2 = fact(
        context,
        "ca.form5805.annualized.excluded_itemized_deductions.col_d",
        type="money",
        label="Federal Schedule A (Form 1040) lines 4, 9, 15, and gambling losses on line 16 for 1/1/25 to 12/31/25",
        description="Sum of federal Schedule A (Form 1040), line 4 (medical and dental expenses), line 9 (investment interest), line 15 (casualty and theft losses), plus any gambling losses included on line 16 for the period 1/1/25 to 12/31/25.",
    )
    if w2 is None:
        w2 = dollars(0)

    w3 = max(dollars(0), w1 - w2)
    if w3 <= dollars(0):
        return value(
            round_dollars(w5),
            evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
        )

    w6 = w3 * line_5
    w7 = w6 * 0.80
    w10 = fed_annualized_income - threshold
    w11 = w10 * 0.06
    w12 = min(w7, w11)
    return value(
        round_dollars(w5 - w12),
        evidence=[line_6_label, col_source, line_6_instr, fed_ws_instr, ws_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_25",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.standard_deduction_col_a",
)
def annualized_standard_deduction_col_a(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    schedule_use = embedded(
        "Use this schedule ONLY if you earned taxable income at an UNEVEN RATE during 2025 (see Example A)."
    )
    part_iii_intro = instruction(
        "ca.source_documents.2025_5805_instructions.section_0015",
        "If your income varied during the year, you may be able to lower or eliminate the amount of one or more required\ninstallments by using the annualized income installment method.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[schedule_use, part_iii_intro])

    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    line_7_cont = embedded("or Form 540NR, line 18. Enter the total standard")
    line_7_end = embedded("deduction amount in each column. See instructions")
    col_a = embedded(
        "Line 7 .  Enter your standard deduction from your 2025 Form 540 or Form 540NR, line 18 . Enter the total standard deduction amount in each column. See instructions. Column (a). 1/1/25 to 3/31/25 ."
    )
    estates_skip = embedded(
        "Estates or Trusts, enter -0- here, skip to line 9,\nand enter the amount from line 3 on line 9"
    )
    line_7_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 7 – Enter the total standard deduction allowed for your filing status in each column even if you itemized your\ndeductions.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        return no_value(evidence=[line_7_text, estates_skip, col_a])

    if return_form == "form_540":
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
    elif return_form == "form_540nr":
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
    else:
        return no_value(evidence=[line_7_text, line_7_cont, line_7_end, col_a, line_7_instr])

    if filing_status == "married_filing_separately":
        spouse_itemizes = fact(
            context,
            "spouse_itemizes_deductions",
            type="boolean",
            label="Does your spouse/RDP itemize deductions on a separate return?",
            description="Answer Yes if your spouse/RDP itemizes deductions on a separate California return; your allowed standard deduction is $0.",
        )
        if spouse_itemizes is True:
            return value(
                dollars(0),
                evidence=[line_7_text, line_7_cont, line_7_end, col_a, line_7_instr],
            )

    if filing_status in ("single", "married_filing_separately"):
        base_standard_deduction = dollars(5706)
    elif filing_status in (
        "married_filing_jointly",
        "head_of_household",
        "qualifying_surviving_spouse",
    ):
        base_standard_deduction = dollars(11412)
    else:
        return no_value(evidence=[line_7_text, line_7_cont, line_7_end, col_a, line_7_instr])

    if return_form == "form_540":
        is_dependent = fact(
            context,
            "taxpayer_can_be_claimed_as_dependent",
            type="boolean",
            label="Can someone claim you (or your spouse/RDP) as a dependent?",
            description="Check if someone can claim you (or your spouse/RDP) as a dependent on their tax return (Form 540, line 6).",
        )
    else:
        is_dependent = fact(
            context,
            "taxpayer_can_be_claimed_as_dependent",
            type="boolean",
            label="Can someone claim you (or your spouse/RDP) as a dependent?",
            description="Check if someone can claim you (or your spouse/RDP) as a dependent on their tax return (Form 540NR, line 6).",
        )

    if is_dependent is True:
        earned_income = fact(
            context,
            "dependent_standard_deduction_earned_income",
            type="money",
            label="Earned income from federal Form 1040 or 1040-SR Standard Deduction Worksheet for Dependents, line 2",
            description="Enter your earned income from line 2 of the Standard Deduction Worksheet for Dependents in the instructions for federal Form 1040 or 1040-SR.",
        )
        if earned_income is None:
            wages_dep = fact(context, "wages_salaries_tips", type="money", label="Wages, salaries, tips, etc.")
            earned_income_or_0 = (wages_dep + dollars(450)) if wages_dep is not None else dollars(0)
        else:
            earned_income_or_0 = earned_income
        standard_deduction = min(
            max(earned_income_or_0, dollars(1350)),
            base_standard_deduction,
        )
        return value(
            standard_deduction,
            evidence=[line_7_text, line_7_cont, line_7_end, col_a, line_7_instr],
        )

    return value(
        base_standard_deduction,
        evidence=[line_7_text, line_7_cont, line_7_end, col_a, line_7_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_26",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.standard_deduction_col_b",
)
def annualized_standard_deduction_col_b(context):
    col_a_deduction = field(
        context, "ca.source_documents.2025_5805.page_3.field_25", type="money"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    line_7_cont = embedded("or Form 540NR, line 18. Enter the total standard")
    line_7_end = embedded("deduction amount in each column. See instructions")
    col_b = embedded("Line 7 .  Column (b). 1/1/25 to 5/31/25 .")
    line_7_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 7 – Enter the total standard deduction allowed for your filing status in each column even if you itemized your\ndeductions.",
    )
    if col_a_deduction is None:
        return no_value(evidence=[line_7_text, line_7_cont, line_7_end, col_b, line_7_instr])
    return value(
        col_a_deduction,
        evidence=[line_7_text, line_7_cont, line_7_end, col_b, line_7_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_27",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.standard_deduction_col_c",
)
def annualized_standard_deduction_col_c(context):
    col_a_deduction = field(
        context, "ca.source_documents.2025_5805.page_3.field_25", type="money"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    line_7_cont = embedded("or Form 540NR, line 18. Enter the total standard")
    line_7_end = embedded("deduction amount in each column. See instructions . . . . 7")
    col_c = embedded("Line 7 .  Column (c). 1/1/25 to 8/31/25 .")
    line_7_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 7 – Enter the total standard deduction allowed for your filing status in each column even if you itemized your\ndeductions.",
    )
    if col_a_deduction is None:
        return no_value(evidence=[line_7_text, line_7_cont, line_7_end, col_c, line_7_instr])
    return value(
        col_a_deduction,
        evidence=[line_7_text, line_7_cont, line_7_end, col_c, line_7_instr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_28",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.standard_deduction_col_d",
)
def annualized_standard_deduction_col_d(context):
    col_a_deduction = field(
        context, "ca.source_documents.2025_5805.page_3.field_25", type="money"
    )
    line_7_text = embedded("7 Enter your standard deduction from your 2025 Form 540")
    line_7_cont = embedded("or Form 540NR, line 18. Enter the total standard")
    line_7_end = embedded("deduction amount in each column. See instructions")
    col_d = embedded("Line 7 .  Column (d). 1/1/25 to 12/31/25 .")
    line_7_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 7 – Enter the total standard deduction allowed for your filing status in each column even if you itemized your\ndeductions.",
    )
    if col_a_deduction is None:
        return no_value(evidence=[line_7_text, line_7_cont, line_7_end, col_d, line_7_instr])
    return value(
        col_a_deduction,
        evidence=[line_7_text, line_7_cont, line_7_end, col_d, line_7_instr],
    )

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_29",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.larger_of_itemized_or_standard_deductions",
)
def annualized_larger_of_itemized_or_standard_deductions_period_1(context):
    line_6_raw = field(context, "ca.source_documents.2025_5805.page_3.field_21", type="money")
    line_7_raw = field(context, "ca.source_documents.2025_5805.page_3.field_25", type="money")
    source = embedded("8 Enter line 6 or line 7, whichever is larger . . . . . . . . . . . . 8")
    if line_6_raw is None and line_7_raw is None:
        return no_value(evidence=[source])
    line_6 = field(context, "ca.source_documents.2025_5805.page_3.field_21", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5805.page_3.field_25", type="money", blank="zero")
    return value(max(line_6, line_7), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_30",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.larger_of_itemized_or_standard_deductions",
)
def annualized_larger_of_itemized_or_standard_deductions_period_2(context):
    line_6_raw = field(context, "ca.source_documents.2025_5805.page_3.field_22", type="money")
    line_7_raw = field(context, "ca.source_documents.2025_5805.page_3.field_26", type="money")
    source = embedded("8 Enter line 6 or line 7, whichever is larger . . . . . . . . . . . . 8")
    if line_6_raw is None and line_7_raw is None:
        return no_value(evidence=[source])
    line_6 = field(context, "ca.source_documents.2025_5805.page_3.field_22", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5805.page_3.field_26", type="money", blank="zero")
    return value(max(line_6, line_7), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_31",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.larger_of_itemized_or_standard_deductions",
)
def annualized_larger_of_itemized_or_standard_deductions_period_3(context):
    line_6_raw = field(context, "ca.source_documents.2025_5805.page_3.field_23", type="money")
    line_7_raw = field(context, "ca.source_documents.2025_5805.page_3.field_27", type="money")
    source = embedded("8 Enter line 6 or line 7, whichever is larger . . . . . . . . . . . . 8")
    if line_6_raw is None and line_7_raw is None:
        return no_value(evidence=[source])
    line_6 = field(context, "ca.source_documents.2025_5805.page_3.field_23", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5805.page_3.field_27", type="money", blank="zero")
    return value(max(line_6, line_7), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_32",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.larger_of_itemized_or_standard_deductions",
)
def annualized_larger_of_itemized_or_standard_deductions_period_4(context):
    line_6_raw = field(context, "ca.source_documents.2025_5805.page_3.field_24", type="money")
    line_7_raw = field(context, "ca.source_documents.2025_5805.page_3.field_28", type="money")
    source = embedded("8 Enter line 6 or line 7, whichever is larger . . . . . . . . . . . . 8")
    if line_6_raw is None and line_7_raw is None:
        return no_value(evidence=[source])
    line_6 = field(context, "ca.source_documents.2025_5805.page_3.field_24", type="money", blank="zero")
    line_7 = field(context, "ca.source_documents.2025_5805.page_3.field_28", type="money", blank="zero")
    return value(max(line_6, line_7), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_33",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.annualized_taxable_income",
)
def annualized_taxable_income_period_1(context):
    line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_9", type="money")
    source = embedded("9 Subtract line 8 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . 9")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    if line_3 is None:
        return no_value(evidence=[source, col, period])
    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        estate_source = embedded("Estates or Trusts, enter -0- here, skip to line 9,")
        return value(line_3, evidence=[source, estate_source, col, period])
    line_8 = field(context, "ca.source_documents.2025_5805.page_3.field_29", type="money", blank="zero")
    return value(line_3 - line_8, evidence=[source, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_34",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.annualized_taxable_income",
)
def annualized_taxable_income_period_2(context):
    line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_10", type="money")
    source = embedded("9 Subtract line 8 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . 9")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    if line_3 is None:
        return no_value(evidence=[source, col, period])
    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        estate_source = embedded("Estates or Trusts, enter -0- here, skip to line 9,")
        return value(line_3, evidence=[source, estate_source, col, period])
    line_8 = field(context, "ca.source_documents.2025_5805.page_3.field_30", type="money", blank="zero")
    return value(line_3 - line_8, evidence=[source, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_35",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.annualized_taxable_income",
)
def annualized_taxable_income_period_3(context):
    line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_11", type="money")
    source = embedded("9 Subtract line 8 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . 9")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    if line_3 is None:
        return no_value(evidence=[source, col, period])
    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        estate_source = embedded("Estates or Trusts, enter -0- here, skip to line 9,")
        return value(line_3, evidence=[source, estate_source, col, period])
    line_8 = field(context, "ca.source_documents.2025_5805.page_3.field_31", type="money", blank="zero")
    return value(line_3 - line_8, evidence=[source, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_36",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.annualized_taxable_income",
)
def annualized_taxable_income_period_4(context):
    line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_12", type="money")
    source = embedded("9 Subtract line 8 from line 3 . . . . . . . . . . . . . . . . . . . . . . . . 9")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    if line_3 is None:
        return no_value(evidence=[source, col, period])
    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )
    if return_form == "form_541":
        estate_source = embedded("Estates or Trusts, enter -0- here, skip to line 9,")
        return value(line_3, evidence=[source, estate_source, col, period])
    line_8 = field(context, "ca.source_documents.2025_5805.page_3.field_32", type="money", blank="zero")
    return value(line_3 - line_8, evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_37",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.tax",
)
def annualized_tax_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    line_10_1 = embedded("10 Figure the tax on the amount in each column of line 9 using")
    line_10_2 = embedded("the tax table or the tax rate schedule in the instructions for")
    line_10_3 = embedded("Form 540, Form 540NR, or Form 541. Also, include any tax")
    line_10_4 = embedded("from form FTB 3803. Estates or Trusts, see instructions. . 10")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 10 – Form 541 filers. Figure the tax on the amount in each column of line 9 using the tax rate schedule in your\ntax booklet. Also, include any tax from:\n\n•  Form FTB 5870A, Tax on Accumulation Distribution of Trusts\n\n•  IRC Section 453A tax",
    )

    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_33", type="money")
    if line_9 is None:
        return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540" or return_form == "form_540nr":
        if line_9 <= dollars(0) or line_9 <= dollars(50) or line_9 < dollars(51):
            base_tax = dollars(0)
        else:
            if return_form == "form_540":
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
            else:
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

            if line_9 <= dollars(99950):
                eval_income = (
                    ((line_9 - dollars(51)) // dollars(100)) * dollars(100) + dollars(100)
                )
            elif line_9 <= dollars(100000):
                eval_income = dollars(99975) + cents(50)
            else:
                eval_income = line_9

            if filing_status in ("single", "married_filing_separately"):
                b1, t1 = dollars(11079), cents(11079)
                b2, t2 = dollars(26264), cents(41449)
                b3, t3 = dollars(41452), cents(102201)
                b4, t4 = dollars(57542), cents(198741)
                b5, t5 = dollars(72724), cents(320197)
                b6, t6 = dollars(371479), cents(3098619)
                b7, t7 = dollars(445771), cents(3863827)
                b8, t8 = dollars(742953), cents(7221984)
            elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                b1, t1 = dollars(22158), cents(22158)
                b2, t2 = dollars(52528), cents(82898)
                b3, t3 = dollars(82904), cents(204402)
                b4, t4 = dollars(115084), cents(397482)
                b5, t5 = dollars(145448), cents(640394)
                b6, t6 = dollars(742958), cents(6197237)
                b7, t7 = dollars(891542), cents(7727652)
                b8, t8 = dollars(1485906), cents(14443965)
            elif filing_status == "head_of_household":
                b1, t1 = dollars(22173), cents(22173)
                b2, t2 = dollars(52530), cents(82887)
                b3, t3 = dollars(67716), cents(143631)
                b4, t4 = dollars(83805), cents(240165)
                b5, t5 = dollars(98990), cents(361645)
                b6, t6 = dollars(505208), cents(4139472)
                b7, t7 = dollars(606251), cents(5180215)
                b8, t8 = dollars(1010417), cents(9747291)
            else:
                return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

            if eval_income <= b1:
                base_tax = round_dollars(round_cents(eval_income * 0.01))
            elif eval_income <= b2:
                base_tax = round_dollars(t1 + round_cents((eval_income - b1) * 0.02))
            elif eval_income <= b3:
                base_tax = round_dollars(t2 + round_cents((eval_income - b2) * 0.04))
            elif eval_income <= b4:
                base_tax = round_dollars(t3 + round_cents((eval_income - b3) * 0.06))
            elif eval_income <= b5:
                base_tax = round_dollars(t4 + round_cents((eval_income - b4) * 0.08))
            elif eval_income <= b6:
                base_tax = round_dollars(t5 + round_cents((eval_income - b5) * 0.093))
            elif eval_income <= b7:
                base_tax = round_dollars(t6 + round_cents((eval_income - b6) * 0.103))
            elif eval_income <= b8:
                base_tax = round_dollars(t7 + round_cents((eval_income - b7) * 0.113))
            else:
                base_tax = round_dollars(t8 + round_cents((eval_income - b8) * 0.123))

        full_year_ftb3803 = semantic_value(
            context, "tax_on_child_investment_income", type="money", blank="zero"
        )
        if full_year_ftb3803 > dollars(0):
            ftb3803_tax = fact(
                context,
                "ca.form5805.annualized.ftb3803_tax.col_a",
                type="money",
                label="Tax from form FTB 3803 for 1/1/25 to 3/31/25",
                description="Any tax from form FTB 3803 (Parents' Election to Report Child's Interest and Dividends) attributable to the period 1/1/25 to 3/31/25.",
            )
            if ftb3803_tax is None:
                ftb3803_tax = dollars(0)
        else:
            ftb3803_tax = dollars(0)

        return value(
            base_tax + ftb3803_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period],
        )

    if return_form == "form_541":
        if line_9 <= dollars(0):
            base_tax = dollars(0)
        else:
            base_tax = fact(
                context,
                "ca.form5805.annualized.tax_on_taxable_income.col_a",
                type="money",
                label="Form 541 tax on line 9 annualized taxable income for 1/1/25 to 2/28/25 (Form 541 Tax Rate Schedule)",
                description="Tax figured on Part III, line 9, column (a) using the 2025 Form 541 Tax Rate Schedule in the Form 541 tax booklet.",
            )
            if base_tax is None:
                return no_value(
                    evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst]
                )

        ftb5870a_tax = fact(
            context,
            "ca.form5805.annualized.ftb5870a_tax.col_a",
            type="money",
            label="Form FTB 5870A tax for 1/1/25 to 2/28/25",
            description="Any tax from Form FTB 5870A (Tax on Accumulation Distribution of Trusts) attributable to the Form 541 period 1/1/25 to 2/28/25.",
        )
        if ftb5870a_tax is None:
            ftb5870a_tax = dollars(0)

        irc_453a_tax = fact(
            context,
            "ca.form5805.annualized.irc_453a_tax.col_a",
            type="money",
            label="IRC Section 453A tax for 1/1/25 to 2/28/25 (Form 541)",
            description="Any IRC Section 453A tax from the Form 541 instructions attributable to the period 1/1/25 to 2/28/25.",
        )
        if irc_453a_tax is None:
            irc_453a_tax = dollars(0)

        return value(
            base_tax + ftb5870a_tax + irc_453a_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst],
        )

    return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_38",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.tax",
)
def annualized_tax_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    line_10_1 = embedded("10 Figure the tax on the amount in each column of line 9 using")
    line_10_2 = embedded("the tax table or the tax rate schedule in the instructions for")
    line_10_3 = embedded("Form 540, Form 540NR, or Form 541. Also, include any tax")
    line_10_4 = embedded("from form FTB 3803. Estates or Trusts, see instructions. . 10")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 10 – Form 541 filers. Figure the tax on the amount in each column of line 9 using the tax rate schedule in your\ntax booklet. Also, include any tax from:\n\n•  Form FTB 5870A, Tax on Accumulation Distribution of Trusts\n\n•  IRC Section 453A tax",
    )

    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_34", type="money")
    if line_9 is None:
        return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540" or return_form == "form_540nr":
        if line_9 <= dollars(0) or line_9 <= dollars(50) or line_9 < dollars(51):
            base_tax = dollars(0)
        else:
            if return_form == "form_540":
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
            else:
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

            if line_9 <= dollars(99950):
                eval_income = (
                    ((line_9 - dollars(51)) // dollars(100)) * dollars(100) + dollars(100)
                )
            elif line_9 <= dollars(100000):
                eval_income = dollars(99975) + cents(50)
            else:
                eval_income = line_9

            if filing_status in ("single", "married_filing_separately"):
                b1, t1 = dollars(11079), cents(11079)
                b2, t2 = dollars(26264), cents(41449)
                b3, t3 = dollars(41452), cents(102201)
                b4, t4 = dollars(57542), cents(198741)
                b5, t5 = dollars(72724), cents(320197)
                b6, t6 = dollars(371479), cents(3098619)
                b7, t7 = dollars(445771), cents(3863827)
                b8, t8 = dollars(742953), cents(7221984)
            elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                b1, t1 = dollars(22158), cents(22158)
                b2, t2 = dollars(52528), cents(82898)
                b3, t3 = dollars(82904), cents(204402)
                b4, t4 = dollars(115084), cents(397482)
                b5, t5 = dollars(145448), cents(640394)
                b6, t6 = dollars(742958), cents(6197237)
                b7, t7 = dollars(891542), cents(7727652)
                b8, t8 = dollars(1485906), cents(14443965)
            elif filing_status == "head_of_household":
                b1, t1 = dollars(22173), cents(22173)
                b2, t2 = dollars(52530), cents(82887)
                b3, t3 = dollars(67716), cents(143631)
                b4, t4 = dollars(83805), cents(240165)
                b5, t5 = dollars(98990), cents(361645)
                b6, t6 = dollars(505208), cents(4139472)
                b7, t7 = dollars(606251), cents(5180215)
                b8, t8 = dollars(1010417), cents(9747291)
            else:
                return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

            if eval_income <= b1:
                base_tax = round_dollars(round_cents(eval_income * 0.01))
            elif eval_income <= b2:
                base_tax = round_dollars(t1 + round_cents((eval_income - b1) * 0.02))
            elif eval_income <= b3:
                base_tax = round_dollars(t2 + round_cents((eval_income - b2) * 0.04))
            elif eval_income <= b4:
                base_tax = round_dollars(t3 + round_cents((eval_income - b3) * 0.06))
            elif eval_income <= b5:
                base_tax = round_dollars(t4 + round_cents((eval_income - b4) * 0.08))
            elif eval_income <= b6:
                base_tax = round_dollars(t5 + round_cents((eval_income - b5) * 0.093))
            elif eval_income <= b7:
                base_tax = round_dollars(t6 + round_cents((eval_income - b6) * 0.103))
            elif eval_income <= b8:
                base_tax = round_dollars(t7 + round_cents((eval_income - b7) * 0.113))
            else:
                base_tax = round_dollars(t8 + round_cents((eval_income - b8) * 0.123))

        full_year_ftb3803 = semantic_value(
            context, "tax_on_child_investment_income", type="money", blank="zero"
        )
        if full_year_ftb3803 > dollars(0):
            ftb3803_tax = fact(
                context,
                "ca.form5805.annualized.ftb3803_tax.col_b",
                type="money",
                label="Tax from form FTB 3803 for 1/1/25 to 5/31/25",
                description="Any tax from form FTB 3803 (Parents' Election to Report Child's Interest and Dividends) attributable to the period 1/1/25 to 5/31/25.",
            )
            if ftb3803_tax is None:
                ftb3803_tax = dollars(0)
        else:
            ftb3803_tax = dollars(0)

        return value(
            base_tax + ftb3803_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period],
        )

    if return_form == "form_541":
        if line_9 <= dollars(0):
            base_tax = dollars(0)
        else:
            base_tax = fact(
                context,
                "ca.form5805.annualized.tax_on_taxable_income.col_b",
                type="money",
                label="Form 541 tax on line 9 annualized taxable income for 1/1/25 to 4/30/25 (Form 541 Tax Rate Schedule)",
                description="Tax figured on Part III, line 9, column (b) using the 2025 Form 541 Tax Rate Schedule in the Form 541 tax booklet.",
            )
            if base_tax is None:
                return no_value(
                    evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst]
                )

        ftb5870a_tax = fact(
            context,
            "ca.form5805.annualized.ftb5870a_tax.col_b",
            type="money",
            label="Form FTB 5870A tax for 1/1/25 to 4/30/25",
            description="Any tax from Form FTB 5870A (Tax on Accumulation Distribution of Trusts) attributable to the Form 541 period 1/1/25 to 4/30/25.",
        )
        if ftb5870a_tax is None:
            ftb5870a_tax = dollars(0)

        irc_453a_tax = fact(
            context,
            "ca.form5805.annualized.irc_453a_tax.col_b",
            type="money",
            label="IRC Section 453A tax for 1/1/25 to 4/30/25 (Form 541)",
            description="Any IRC Section 453A tax from the Form 541 instructions attributable to the period 1/1/25 to 4/30/25.",
        )
        if irc_453a_tax is None:
            irc_453a_tax = dollars(0)

        return value(
            base_tax + ftb5870a_tax + irc_453a_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst],
        )

    return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_39",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.tax",
)
def annualized_tax_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    line_10_1 = embedded("10 Figure the tax on the amount in each column of line 9 using")
    line_10_2 = embedded("the tax table or the tax rate schedule in the instructions for")
    line_10_3 = embedded("Form 540, Form 540NR, or Form 541. Also, include any tax")
    line_10_4 = embedded("from form FTB 3803. Estates or Trusts, see instructions. . 10")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 10 – Form 541 filers. Figure the tax on the amount in each column of line 9 using the tax rate schedule in your\ntax booklet. Also, include any tax from:\n\n•  Form FTB 5870A, Tax on Accumulation Distribution of Trusts\n\n•  IRC Section 453A tax",
    )

    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_35", type="money")
    if line_9 is None:
        return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540" or return_form == "form_540nr":
        if line_9 <= dollars(0) or line_9 <= dollars(50) or line_9 < dollars(51):
            base_tax = dollars(0)
        else:
            if return_form == "form_540":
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
            else:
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

            if line_9 <= dollars(99950):
                eval_income = (
                    ((line_9 - dollars(51)) // dollars(100)) * dollars(100) + dollars(100)
                )
            elif line_9 <= dollars(100000):
                eval_income = dollars(99975) + cents(50)
            else:
                eval_income = line_9

            if filing_status in ("single", "married_filing_separately"):
                b1, t1 = dollars(11079), cents(11079)
                b2, t2 = dollars(26264), cents(41449)
                b3, t3 = dollars(41452), cents(102201)
                b4, t4 = dollars(57542), cents(198741)
                b5, t5 = dollars(72724), cents(320197)
                b6, t6 = dollars(371479), cents(3098619)
                b7, t7 = dollars(445771), cents(3863827)
                b8, t8 = dollars(742953), cents(7221984)
            elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                b1, t1 = dollars(22158), cents(22158)
                b2, t2 = dollars(52528), cents(82898)
                b3, t3 = dollars(82904), cents(204402)
                b4, t4 = dollars(115084), cents(397482)
                b5, t5 = dollars(145448), cents(640394)
                b6, t6 = dollars(742958), cents(6197237)
                b7, t7 = dollars(891542), cents(7727652)
                b8, t8 = dollars(1485906), cents(14443965)
            elif filing_status == "head_of_household":
                b1, t1 = dollars(22173), cents(22173)
                b2, t2 = dollars(52530), cents(82887)
                b3, t3 = dollars(67716), cents(143631)
                b4, t4 = dollars(83805), cents(240165)
                b5, t5 = dollars(98990), cents(361645)
                b6, t6 = dollars(505208), cents(4139472)
                b7, t7 = dollars(606251), cents(5180215)
                b8, t8 = dollars(1010417), cents(9747291)
            else:
                return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

            if eval_income <= b1:
                base_tax = round_dollars(round_cents(eval_income * 0.01))
            elif eval_income <= b2:
                base_tax = round_dollars(t1 + round_cents((eval_income - b1) * 0.02))
            elif eval_income <= b3:
                base_tax = round_dollars(t2 + round_cents((eval_income - b2) * 0.04))
            elif eval_income <= b4:
                base_tax = round_dollars(t3 + round_cents((eval_income - b3) * 0.06))
            elif eval_income <= b5:
                base_tax = round_dollars(t4 + round_cents((eval_income - b4) * 0.08))
            elif eval_income <= b6:
                base_tax = round_dollars(t5 + round_cents((eval_income - b5) * 0.093))
            elif eval_income <= b7:
                base_tax = round_dollars(t6 + round_cents((eval_income - b6) * 0.103))
            elif eval_income <= b8:
                base_tax = round_dollars(t7 + round_cents((eval_income - b7) * 0.113))
            else:
                base_tax = round_dollars(t8 + round_cents((eval_income - b8) * 0.123))

        full_year_ftb3803 = semantic_value(
            context, "tax_on_child_investment_income", type="money", blank="zero"
        )
        if full_year_ftb3803 > dollars(0):
            ftb3803_tax = fact(
                context,
                "ca.form5805.annualized.ftb3803_tax.col_c",
                type="money",
                label="Tax from form FTB 3803 for 1/1/25 to 8/31/25",
                description="Any tax from form FTB 3803 (Parents' Election to Report Child's Interest and Dividends) attributable to the period 1/1/25 to 8/31/25.",
            )
            if ftb3803_tax is None:
                ftb3803_tax = dollars(0)
        else:
            ftb3803_tax = dollars(0)

        return value(
            base_tax + ftb3803_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period],
        )

    if return_form == "form_541":
        if line_9 <= dollars(0):
            base_tax = dollars(0)
        else:
            base_tax = fact(
                context,
                "ca.form5805.annualized.tax_on_taxable_income.col_c",
                type="money",
                label="Form 541 tax on line 9 annualized taxable income for 1/1/25 to 7/31/25 (Form 541 Tax Rate Schedule)",
                description="Tax figured on Part III, line 9, column (c) using the 2025 Form 541 Tax Rate Schedule in the Form 541 tax booklet.",
            )
            if base_tax is None:
                return no_value(
                    evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst]
                )

        ftb5870a_tax = fact(
            context,
            "ca.form5805.annualized.ftb5870a_tax.col_c",
            type="money",
            label="Form FTB 5870A tax for 1/1/25 to 7/31/25",
            description="Any tax from Form FTB 5870A (Tax on Accumulation Distribution of Trusts) attributable to the Form 541 period 1/1/25 to 7/31/25.",
        )
        if ftb5870a_tax is None:
            ftb5870a_tax = dollars(0)

        irc_453a_tax = fact(
            context,
            "ca.form5805.annualized.irc_453a_tax.col_c",
            type="money",
            label="IRC Section 453A tax for 1/1/25 to 7/31/25 (Form 541)",
            description="Any IRC Section 453A tax from the Form 541 instructions attributable to the period 1/1/25 to 7/31/25.",
        )
        if irc_453a_tax is None:
            irc_453a_tax = dollars(0)

        return value(
            base_tax + ftb5870a_tax + irc_453a_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst],
        )

    return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_40",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.tax",
)
def annualized_tax_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    line_10_1 = embedded("10 Figure the tax on the amount in each column of line 9 using")
    line_10_2 = embedded("the tax table or the tax rate schedule in the instructions for")
    line_10_3 = embedded("Form 540, Form 540NR, or Form 541. Also, include any tax")
    line_10_4 = embedded("from form FTB 3803. Estates or Trusts, see instructions. . 10")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    f541_inst = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 10 – Form 541 filers. Figure the tax on the amount in each column of line 9 using the tax rate schedule in your\ntax booklet. Also, include any tax from:\n\n•  Form FTB 5870A, Tax on Accumulation Distribution of Trusts\n\n•  IRC Section 453A tax",
    )

    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_36", type="money")
    if line_9 is None:
        return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540" or return_form == "form_540nr":
        if line_9 <= dollars(0) or line_9 <= dollars(50) or line_9 < dollars(51):
            base_tax = dollars(0)
        else:
            if return_form == "form_540":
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
            else:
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

            if line_9 <= dollars(99950):
                eval_income = (
                    ((line_9 - dollars(51)) // dollars(100)) * dollars(100) + dollars(100)
                )
            elif line_9 <= dollars(100000):
                eval_income = dollars(99975) + cents(50)
            else:
                eval_income = line_9

            if filing_status in ("single", "married_filing_separately"):
                b1, t1 = dollars(11079), cents(11079)
                b2, t2 = dollars(26264), cents(41449)
                b3, t3 = dollars(41452), cents(102201)
                b4, t4 = dollars(57542), cents(198741)
                b5, t5 = dollars(72724), cents(320197)
                b6, t6 = dollars(371479), cents(3098619)
                b7, t7 = dollars(445771), cents(3863827)
                b8, t8 = dollars(742953), cents(7221984)
            elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
                b1, t1 = dollars(22158), cents(22158)
                b2, t2 = dollars(52528), cents(82898)
                b3, t3 = dollars(82904), cents(204402)
                b4, t4 = dollars(115084), cents(397482)
                b5, t5 = dollars(145448), cents(640394)
                b6, t6 = dollars(742958), cents(6197237)
                b7, t7 = dollars(891542), cents(7727652)
                b8, t8 = dollars(1485906), cents(14443965)
            elif filing_status == "head_of_household":
                b1, t1 = dollars(22173), cents(22173)
                b2, t2 = dollars(52530), cents(82887)
                b3, t3 = dollars(67716), cents(143631)
                b4, t4 = dollars(83805), cents(240165)
                b5, t5 = dollars(98990), cents(361645)
                b6, t6 = dollars(505208), cents(4139472)
                b7, t7 = dollars(606251), cents(5180215)
                b8, t8 = dollars(1010417), cents(9747291)
            else:
                return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

            if eval_income <= b1:
                base_tax = round_dollars(round_cents(eval_income * 0.01))
            elif eval_income <= b2:
                base_tax = round_dollars(t1 + round_cents((eval_income - b1) * 0.02))
            elif eval_income <= b3:
                base_tax = round_dollars(t2 + round_cents((eval_income - b2) * 0.04))
            elif eval_income <= b4:
                base_tax = round_dollars(t3 + round_cents((eval_income - b3) * 0.06))
            elif eval_income <= b5:
                base_tax = round_dollars(t4 + round_cents((eval_income - b4) * 0.08))
            elif eval_income <= b6:
                base_tax = round_dollars(t5 + round_cents((eval_income - b5) * 0.093))
            elif eval_income <= b7:
                base_tax = round_dollars(t6 + round_cents((eval_income - b6) * 0.103))
            elif eval_income <= b8:
                base_tax = round_dollars(t7 + round_cents((eval_income - b7) * 0.113))
            else:
                base_tax = round_dollars(t8 + round_cents((eval_income - b8) * 0.123))

        ftb3803_tax = semantic_value(
            context, "tax_on_child_investment_income", type="money", blank="zero"
        )

        return value(
            base_tax + ftb3803_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period],
        )

    if return_form == "form_541":
        if line_9 <= dollars(0):
            base_tax = dollars(0)
        else:
            base_tax = fact(
                context,
                "ca.form5805.annualized.tax_on_taxable_income.col_d",
                type="money",
                label="Form 541 tax on line 9 annualized taxable income for 1/1/25 to 11/30/25 (Form 541 Tax Rate Schedule)",
                description="Tax figured on Part III, line 9, column (d) using the 2025 Form 541 Tax Rate Schedule in the Form 541 tax booklet.",
            )
            if base_tax is None:
                return no_value(
                    evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst]
                )

        ftb5870a_tax = fact(
            context,
            "ca.form5805.annualized.ftb5870a_tax.col_d",
            type="money",
            label="Form FTB 5870A tax for 1/1/25 to 11/30/25",
            description="Any tax from Form FTB 5870A (Tax on Accumulation Distribution of Trusts) attributable to the Form 541 period 1/1/25 to 11/30/25.",
        )
        if ftb5870a_tax is None:
            ftb5870a_tax = dollars(0)

        irc_453a_tax = fact(
            context,
            "ca.form5805.annualized.irc_453a_tax.col_d",
            type="money",
            label="IRC Section 453A tax for 1/1/25 to 11/30/25 (Form 541)",
            description="Any IRC Section 453A tax from the Form 541 instructions attributable to the period 1/1/25 to 11/30/25.",
        )
        if irc_453a_tax is None:
            irc_453a_tax = dollars(0)

        return value(
            base_tax + ftb5870a_tax + irc_453a_tax,
            evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, f541_inst],
        )

    return no_value(evidence=[line_10_1, line_10_2, line_10_3, line_10_4, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_41",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.exemption_credits",
)
def annualized_exemption_credits_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_11_1 = embedded("11 Enter the total amount of exemption credits from your")
    line_11_2 = embedded("2025 Form 540, line 32 or Form 541, line 22. If you filed")
    line_11_3 = embedded("Form 540NR, see instructions")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    line_11_instr_540 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 11 – If your exemption credits were limited by AGI, it may be to your advantage to make a separate computation\nfor each period. If you choose, you may complete the exemption credit worksheet in your tax booklet for each period.",
    )
    line_11_instr_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "If you ﬁled Form 540NR, complete the AGI Limitation Worksheet found in your tax booklet and transfer the amount\nfrom line n to form FTB 5805, Part III, line 11.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        exemption_credits = semantic_value(context, "exemption_credits", type="money")
        if exemption_credits is None:
            return no_value(
                evidence=[line_11_1, line_11_2, col, period, line_11_instr_540]
            )
        return value(
            exemption_credits,
            evidence=[line_11_1, line_11_2, col, period, line_11_instr_540],
        )

    if return_form == "form_540nr":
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
        if filing_status in ("single", "married_filing_separately"):
            threshold = dollars(252203)
        elif filing_status == "head_of_household":
            threshold = dollars(378310)
        elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
            threshold = dollars(504411)
        else:
            return no_value(
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
            )

        fed_agi = semantic_value(
            context, "adjusted_gross_income_federal_amount", type="money"
        )
        if fed_agi is None:
            fed_agi = fact(
                context,
                "federal_adjusted_gross_income",
                type="money",
                label="Federal adjusted gross income (AGI) (federal Form 1040, 1040-SR, or 1040-NR, line 11b)",
                description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b (2025 Form 540NR, line 13).",
            )

        total_exemption = semantic_value(
            context, "ca.form540nr.total_exemption_amount", type="money"
        )
        if fed_agi is None or fed_agi <= threshold:
            if total_exemption is None:
                return no_value(
                    evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
                )
            return value(
                total_exemption,
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
            )

        cnt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_count", type="whole_number", blank="zero"
        )
        cnt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_count", type="whole_number", blank="zero"
        )
        cnt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_count", type="whole_number", blank="zero"
        )
        cnt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_count", type="whole_number", blank="zero"
        )
        amt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_amount", type="money", blank="zero"
        )
        amt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_amount", type="money", blank="zero"
        )
        amt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_amount", type="money", blank="zero"
        )
        amt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_amount", type="money", blank="zero"
        )

        excess = fed_agi - threshold
        step = (
            dollars(1250)
            if filing_status == "married_filing_separately"
            else dollars(2500)
        )
        quotient = excess // step
        line_d = quotient + 1 if quotient * step < excess else quotient
        line_e = line_d * dollars(6)
        line_i = max(
            dollars(0),
            (amt_7 + amt_8 + amt_9) - line_e * (cnt_7 + cnt_8 + cnt_9),
        )
        line_m = max(dollars(0), amt_10 - line_e * cnt_10)
        return value(
            line_i + line_m,
            evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
        )

    if return_form == "form_541":
        form_541_exemption = fact(
            context,
            "ca.form5805.form_541_line_22_exemption_credits",
            type="money",
            label="2025 Form 541, line 22 exemption credit",
            description="Total exemption credit from 2025 Form 541, California Fiduciary Income Tax Return, line 22.",
        )
        if form_541_exemption is None:
            return no_value(evidence=[line_11_1, line_11_2, col, period])
        return value(form_541_exemption, evidence=[line_11_1, line_11_2, col, period])

    return no_value(evidence=[line_11_1, line_11_2, line_11_3, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_42",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.exemption_credits",
)
def annualized_exemption_credits_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_11_1 = embedded("11 Enter the total amount of exemption credits from your")
    line_11_2 = embedded("2025 Form 540, line 32 or Form 541, line 22. If you filed")
    line_11_3 = embedded("Form 540NR, see instructions")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    line_11_instr_540 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 11 – If your exemption credits were limited by AGI, it may be to your advantage to make a separate computation\nfor each period. If you choose, you may complete the exemption credit worksheet in your tax booklet for each period.",
    )
    line_11_instr_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "If you ﬁled Form 540NR, complete the AGI Limitation Worksheet found in your tax booklet and transfer the amount\nfrom line n to form FTB 5805, Part III, line 11.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        exemption_credits = semantic_value(context, "exemption_credits", type="money")
        if exemption_credits is None:
            return no_value(
                evidence=[line_11_1, line_11_2, col, period, line_11_instr_540]
            )
        return value(
            exemption_credits,
            evidence=[line_11_1, line_11_2, col, period, line_11_instr_540],
        )

    if return_form == "form_540nr":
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
        if filing_status in ("single", "married_filing_separately"):
            threshold = dollars(252203)
        elif filing_status == "head_of_household":
            threshold = dollars(378310)
        elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
            threshold = dollars(504411)
        else:
            return no_value(
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
            )

        fed_agi = semantic_value(
            context, "adjusted_gross_income_federal_amount", type="money"
        )
        if fed_agi is None:
            fed_agi = fact(
                context,
                "federal_adjusted_gross_income",
                type="money",
                label="Federal adjusted gross income (AGI) (federal Form 1040, 1040-SR, or 1040-NR, line 11b)",
                description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b (2025 Form 540NR, line 13).",
            )

        total_exemption = semantic_value(
            context, "ca.form540nr.total_exemption_amount", type="money"
        )
        if fed_agi is None or fed_agi <= threshold:
            if total_exemption is None:
                return no_value(
                    evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
                )
            return value(
                total_exemption,
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
            )

        cnt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_count", type="whole_number", blank="zero"
        )
        cnt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_count", type="whole_number", blank="zero"
        )
        cnt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_count", type="whole_number", blank="zero"
        )
        cnt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_count", type="whole_number", blank="zero"
        )
        amt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_amount", type="money", blank="zero"
        )
        amt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_amount", type="money", blank="zero"
        )
        amt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_amount", type="money", blank="zero"
        )
        amt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_amount", type="money", blank="zero"
        )

        excess = fed_agi - threshold
        step = (
            dollars(1250)
            if filing_status == "married_filing_separately"
            else dollars(2500)
        )
        quotient = excess // step
        line_d = quotient + 1 if quotient * step < excess else quotient
        line_e = line_d * dollars(6)
        line_i = max(
            dollars(0),
            (amt_7 + amt_8 + amt_9) - line_e * (cnt_7 + cnt_8 + cnt_9),
        )
        line_m = max(dollars(0), amt_10 - line_e * cnt_10)
        return value(
            line_i + line_m,
            evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
        )

    if return_form == "form_541":
        form_541_exemption = fact(
            context,
            "ca.form5805.form_541_line_22_exemption_credits",
            type="money",
            label="2025 Form 541, line 22 exemption credit",
            description="Total exemption credit from 2025 Form 541, California Fiduciary Income Tax Return, line 22.",
        )
        if form_541_exemption is None:
            return no_value(evidence=[line_11_1, line_11_2, col, period])
        return value(form_541_exemption, evidence=[line_11_1, line_11_2, col, period])

    return no_value(evidence=[line_11_1, line_11_2, line_11_3, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_43",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.exemption_credits",
)
def annualized_exemption_credits_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_11_1 = embedded("11 Enter the total amount of exemption credits from your")
    line_11_2 = embedded("2025 Form 540, line 32 or Form 541, line 22. If you filed")
    line_11_3 = embedded("Form 540NR, see instructions")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    line_11_instr_540 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 11 – If your exemption credits were limited by AGI, it may be to your advantage to make a separate computation\nfor each period. If you choose, you may complete the exemption credit worksheet in your tax booklet for each period.",
    )
    line_11_instr_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "If you ﬁled Form 540NR, complete the AGI Limitation Worksheet found in your tax booklet and transfer the amount\nfrom line n to form FTB 5805, Part III, line 11.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        exemption_credits = semantic_value(context, "exemption_credits", type="money")
        if exemption_credits is None:
            return no_value(
                evidence=[line_11_1, line_11_2, col, period, line_11_instr_540]
            )
        return value(
            exemption_credits,
            evidence=[line_11_1, line_11_2, col, period, line_11_instr_540],
        )

    if return_form == "form_540nr":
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
        if filing_status in ("single", "married_filing_separately"):
            threshold = dollars(252203)
        elif filing_status == "head_of_household":
            threshold = dollars(378310)
        elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
            threshold = dollars(504411)
        else:
            return no_value(
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
            )

        fed_agi = semantic_value(
            context, "adjusted_gross_income_federal_amount", type="money"
        )
        if fed_agi is None:
            fed_agi = fact(
                context,
                "federal_adjusted_gross_income",
                type="money",
                label="Federal adjusted gross income (AGI) (federal Form 1040, 1040-SR, or 1040-NR, line 11b)",
                description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b (2025 Form 540NR, line 13).",
            )

        total_exemption = semantic_value(
            context, "ca.form540nr.total_exemption_amount", type="money"
        )
        if fed_agi is None or fed_agi <= threshold:
            if total_exemption is None:
                return no_value(
                    evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
                )
            return value(
                total_exemption,
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
            )

        cnt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_count", type="whole_number", blank="zero"
        )
        cnt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_count", type="whole_number", blank="zero"
        )
        cnt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_count", type="whole_number", blank="zero"
        )
        cnt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_count", type="whole_number", blank="zero"
        )
        amt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_amount", type="money", blank="zero"
        )
        amt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_amount", type="money", blank="zero"
        )
        amt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_amount", type="money", blank="zero"
        )
        amt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_amount", type="money", blank="zero"
        )

        excess = fed_agi - threshold
        step = (
            dollars(1250)
            if filing_status == "married_filing_separately"
            else dollars(2500)
        )
        quotient = excess // step
        line_d = quotient + 1 if quotient * step < excess else quotient
        line_e = line_d * dollars(6)
        line_i = max(
            dollars(0),
            (amt_7 + amt_8 + amt_9) - line_e * (cnt_7 + cnt_8 + cnt_9),
        )
        line_m = max(dollars(0), amt_10 - line_e * cnt_10)
        return value(
            line_i + line_m,
            evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
        )

    if return_form == "form_541":
        form_541_exemption = fact(
            context,
            "ca.form5805.form_541_line_22_exemption_credits",
            type="money",
            label="2025 Form 541, line 22 exemption credit",
            description="Total exemption credit from 2025 Form 541, California Fiduciary Income Tax Return, line 22.",
        )
        if form_541_exemption is None:
            return no_value(evidence=[line_11_1, line_11_2, col, period])
        return value(form_541_exemption, evidence=[line_11_1, line_11_2, col, period])

    return no_value(evidence=[line_11_1, line_11_2, line_11_3, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_44",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.exemption_credits",
)
def annualized_exemption_credits_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_11_1 = embedded("11 Enter the total amount of exemption credits from your")
    line_11_2 = embedded("2025 Form 540, line 32 or Form 541, line 22. If you filed")
    line_11_3 = embedded("Form 540NR, see instructions")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    line_11_instr_540 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 11 – If your exemption credits were limited by AGI, it may be to your advantage to make a separate computation\nfor each period. If you choose, you may complete the exemption credit worksheet in your tax booklet for each period.",
    )
    line_11_instr_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "If you ﬁled Form 540NR, complete the AGI Limitation Worksheet found in your tax booklet and transfer the amount\nfrom line n to form FTB 5805, Part III, line 11.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        exemption_credits = semantic_value(context, "exemption_credits", type="money")
        if exemption_credits is None:
            return no_value(
                evidence=[line_11_1, line_11_2, col, period, line_11_instr_540]
            )
        return value(
            exemption_credits,
            evidence=[line_11_1, line_11_2, col, period, line_11_instr_540],
        )

    if return_form == "form_540nr":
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
        if filing_status in ("single", "married_filing_separately"):
            threshold = dollars(252203)
        elif filing_status == "head_of_household":
            threshold = dollars(378310)
        elif filing_status in ("married_filing_jointly", "qualifying_surviving_spouse"):
            threshold = dollars(504411)
        else:
            return no_value(
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
            )

        fed_agi = semantic_value(
            context, "adjusted_gross_income_federal_amount", type="money"
        )
        if fed_agi is None:
            fed_agi = fact(
                context,
                "federal_adjusted_gross_income",
                type="money",
                label="Federal adjusted gross income (AGI) (federal Form 1040, 1040-SR, or 1040-NR, line 11b)",
                description="Enter federal adjusted gross income (AGI) from federal Form 1040, 1040-SR, or 1040-NR, line 11b (2025 Form 540NR, line 13).",
            )

        total_exemption = semantic_value(
            context, "ca.form540nr.total_exemption_amount", type="money"
        )
        if fed_agi is None or fed_agi <= threshold:
            if total_exemption is None:
                return no_value(
                    evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr]
                )
            return value(
                total_exemption,
                evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
            )

        cnt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_count", type="whole_number", blank="zero"
        )
        cnt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_count", type="whole_number", blank="zero"
        )
        cnt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_count", type="whole_number", blank="zero"
        )
        cnt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_count", type="whole_number", blank="zero"
        )
        amt_7 = semantic_value(
            context, "ca.form540nr.personal_exemption_amount", type="money", blank="zero"
        )
        amt_8 = semantic_value(
            context, "ca.form540nr.blind_exemption_amount", type="money", blank="zero"
        )
        amt_9 = semantic_value(
            context, "ca.form540nr.senior_exemption_amount", type="money", blank="zero"
        )
        amt_10 = semantic_value(
            context, "ca.form540nr.dependent_exemption_amount", type="money", blank="zero"
        )

        excess = fed_agi - threshold
        step = (
            dollars(1250)
            if filing_status == "married_filing_separately"
            else dollars(2500)
        )
        quotient = excess // step
        line_d = quotient + 1 if quotient * step < excess else quotient
        line_e = line_d * dollars(6)
        line_i = max(
            dollars(0),
            (amt_7 + amt_8 + amt_9) - line_e * (cnt_7 + cnt_8 + cnt_9),
        )
        line_m = max(dollars(0), amt_10 - line_e * cnt_10)
        return value(
            line_i + line_m,
            evidence=[line_11_1, line_11_2, line_11_3, col, period, line_11_instr_540nr],
        )

    if return_form == "form_541":
        form_541_exemption = fact(
            context,
            "ca.form5805.form_541_line_22_exemption_credits",
            type="money",
            label="2025 Form 541, line 22 exemption credit",
            description="Total exemption credit from 2025 Form 541, California Fiduciary Income Tax Return, line 22.",
        )
        if form_541_exemption is None:
            return no_value(evidence=[line_11_1, line_11_2, col, period])
        return value(form_541_exemption, evidence=[line_11_1, line_11_2, col, period])

    return no_value(evidence=[line_11_1, line_11_2, line_11_3, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_45",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.tax_less_exemption_credits",
)
def annualized_tax_less_exemption_credits_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_12_1 = embedded("12 Subtract line 11 from line 10. Form 540NR filers,")
    line_12_2 = embedded("complete Worksheet I on page 3 of the instructions . . . . 12")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    nr_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Complete Worksheet I, Prorated Tax for Form 540NR Filers, below.",
    )
    ws_i = instruction(
        "ca.source_documents.2025_5805_instructions.section_0019",
        "A. Tax on annualized total taxable income from Part III, line 10\n\nB. Annualized total taxable income from Part III, line 9\n\nC. Annualized California tax rate: Divide line A by line B\n\nD. California AGI. Enter the amount from Schedule CA (540NR),\nPart IV, line 1 that is applicable for the period\n\nE. Annualization amounts\n4\n2.4\n1.5\n1\n\nF. Annualized California AGI. Multiply line D by line E\n\nG. Annualized Total AGI. Enter the amount from Part III, line 3.\n\nH. Annualized itemized or standard deduction rate. Divide line F\nby line G. Do not enter more than 1.0000\n\nI. Enter the amount from Part III, line 8\n\nJ. Prorated standard deduction or annualized itemized\ndeductions. Multiply line I by line H\n\nK. Annualized California taxable income. Subtract line J from\nline F\n\nL. Annualized California prorated tax before exemption credit.\nMultiply line K by line C\n\nM. Exemption credits. Enter the amount from Part III, line 11\n\nN. Annualized credit rate. Divide line K by line B\nO. Annualized prorated exemption credits. Multiply line M by\nline N\nP. Annualized California tax after exemption credits. Subtract\nline O from line L. Enter this amount here and on Part III, line 12",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    line_10 = field(context, "ca.source_documents.2025_5805.page_3.field_37", type="money")
    if line_10 is None:
        return no_value(evidence=[line_12_1, line_12_2, col, period])
    line_11 = field(
        context, "ca.source_documents.2025_5805.page_3.field_41", type="money", blank="zero"
    )

    if return_form in ("form_540", "form_541"):
        return value(line_10 - line_11, evidence=[line_12_1, col, period])

    if return_form == "form_540nr":
        line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_33", type="money")
        line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_5", type="rate")
        line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_9", type="money")
        line_8 = field(
            context, "ca.source_documents.2025_5805.page_3.field_29", type="money", blank="zero"
        )
        if line_9 is None or line_2 is None or line_3 is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        d = fact(
            context,
            "ca.form5805.worksheet_i.california_agi.col_a",
            type="money",
            label="California AGI for 1/1/25 to 3/31/25 (Schedule CA (540NR), Part IV, line 1)",
            description="California AGI from Schedule CA (540NR), Part IV, line 1 applicable to the period 1/1/25 to 3/31/25.",
        )
        if d is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        rate_c = (line_10 / line_9) if line_9 > dollars(0) else 0
        f = d * line_2
        if f <= dollars(0):
            h = 0
        elif line_3 <= dollars(0):
            h = 1
        else:
            h = max(0, min(f / line_3, 1))
        j = line_8 * h
        k = max(dollars(0), f - j)
        l = k * rate_c
        rate_n = (k / line_9) if line_9 > dollars(0) else 0
        o = line_11 * rate_n
        return value(
            round_dollars(l - o),
            evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i],
        )

    return no_value(evidence=[line_12_1, line_12_2, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_46",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.tax_less_exemption_credits",
)
def annualized_tax_less_exemption_credits_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_12_1 = embedded("12 Subtract line 11 from line 10. Form 540NR filers,")
    line_12_2 = embedded("complete Worksheet I on page 3 of the instructions . . . . 12")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    nr_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Complete Worksheet I, Prorated Tax for Form 540NR Filers, below.",
    )
    ws_i = instruction(
        "ca.source_documents.2025_5805_instructions.section_0019",
        "A. Tax on annualized total taxable income from Part III, line 10\n\nB. Annualized total taxable income from Part III, line 9\n\nC. Annualized California tax rate: Divide line A by line B\n\nD. California AGI. Enter the amount from Schedule CA (540NR),\nPart IV, line 1 that is applicable for the period\n\nE. Annualization amounts\n4\n2.4\n1.5\n1\n\nF. Annualized California AGI. Multiply line D by line E\n\nG. Annualized Total AGI. Enter the amount from Part III, line 3.\n\nH. Annualized itemized or standard deduction rate. Divide line F\nby line G. Do not enter more than 1.0000\n\nI. Enter the amount from Part III, line 8\n\nJ. Prorated standard deduction or annualized itemized\ndeductions. Multiply line I by line H\n\nK. Annualized California taxable income. Subtract line J from\nline F\n\nL. Annualized California prorated tax before exemption credit.\nMultiply line K by line C\n\nM. Exemption credits. Enter the amount from Part III, line 11\n\nN. Annualized credit rate. Divide line K by line B\nO. Annualized prorated exemption credits. Multiply line M by\nline N\nP. Annualized California tax after exemption credits. Subtract\nline O from line L. Enter this amount here and on Part III, line 12",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    line_10 = field(context, "ca.source_documents.2025_5805.page_3.field_38", type="money")
    if line_10 is None:
        return no_value(evidence=[line_12_1, line_12_2, col, period])
    line_11 = field(
        context, "ca.source_documents.2025_5805.page_3.field_42", type="money", blank="zero"
    )

    if return_form in ("form_540", "form_541"):
        return value(line_10 - line_11, evidence=[line_12_1, col, period])

    if return_form == "form_540nr":
        line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_34", type="money")
        line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_6", type="rate")
        line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_10", type="money")
        line_8 = field(
            context, "ca.source_documents.2025_5805.page_3.field_30", type="money", blank="zero"
        )
        if line_9 is None or line_2 is None or line_3 is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        d = fact(
            context,
            "ca.form5805.worksheet_i.california_agi.col_b",
            type="money",
            label="California AGI for 1/1/25 to 5/31/25 (Schedule CA (540NR), Part IV, line 1)",
            description="California AGI from Schedule CA (540NR), Part IV, line 1 applicable to the period 1/1/25 to 5/31/25.",
        )
        if d is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        rate_c = (line_10 / line_9) if line_9 > dollars(0) else 0
        f = d * line_2
        if f <= dollars(0):
            h = 0
        elif line_3 <= dollars(0):
            h = 1
        else:
            h = max(0, min(f / line_3, 1))
        j = line_8 * h
        k = max(dollars(0), f - j)
        l = k * rate_c
        rate_n = (k / line_9) if line_9 > dollars(0) else 0
        o = line_11 * rate_n
        return value(
            round_dollars(l - o),
            evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i],
        )

    return no_value(evidence=[line_12_1, line_12_2, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_47",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.tax_less_exemption_credits",
)
def annualized_tax_less_exemption_credits_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_12_1 = embedded("12 Subtract line 11 from line 10. Form 540NR filers,")
    line_12_2 = embedded("complete Worksheet I on page 3 of the instructions . . . . 12")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    nr_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Complete Worksheet I, Prorated Tax for Form 540NR Filers, below.",
    )
    ws_i = instruction(
        "ca.source_documents.2025_5805_instructions.section_0019",
        "A. Tax on annualized total taxable income from Part III, line 10\n\nB. Annualized total taxable income from Part III, line 9\n\nC. Annualized California tax rate: Divide line A by line B\n\nD. California AGI. Enter the amount from Schedule CA (540NR),\nPart IV, line 1 that is applicable for the period\n\nE. Annualization amounts\n4\n2.4\n1.5\n1\n\nF. Annualized California AGI. Multiply line D by line E\n\nG. Annualized Total AGI. Enter the amount from Part III, line 3.\n\nH. Annualized itemized or standard deduction rate. Divide line F\nby line G. Do not enter more than 1.0000\n\nI. Enter the amount from Part III, line 8\n\nJ. Prorated standard deduction or annualized itemized\ndeductions. Multiply line I by line H\n\nK. Annualized California taxable income. Subtract line J from\nline F\n\nL. Annualized California prorated tax before exemption credit.\nMultiply line K by line C\n\nM. Exemption credits. Enter the amount from Part III, line 11\n\nN. Annualized credit rate. Divide line K by line B\nO. Annualized prorated exemption credits. Multiply line M by\nline N\nP. Annualized California tax after exemption credits. Subtract\nline O from line L. Enter this amount here and on Part III, line 12",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    line_10 = field(context, "ca.source_documents.2025_5805.page_3.field_39", type="money")
    if line_10 is None:
        return no_value(evidence=[line_12_1, line_12_2, col, period])
    line_11 = field(
        context, "ca.source_documents.2025_5805.page_3.field_43", type="money", blank="zero"
    )

    if return_form in ("form_540", "form_541"):
        return value(line_10 - line_11, evidence=[line_12_1, col, period])

    if return_form == "form_540nr":
        line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_35", type="money")
        line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_7", type="rate")
        line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_11", type="money")
        line_8 = field(
            context, "ca.source_documents.2025_5805.page_3.field_31", type="money", blank="zero"
        )
        if line_9 is None or line_2 is None or line_3 is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        d = fact(
            context,
            "ca.form5805.worksheet_i.california_agi.col_c",
            type="money",
            label="California AGI for 1/1/25 to 8/31/25 (Schedule CA (540NR), Part IV, line 1)",
            description="California AGI from Schedule CA (540NR), Part IV, line 1 applicable to the period 1/1/25 to 8/31/25.",
        )
        if d is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        rate_c = (line_10 / line_9) if line_9 > dollars(0) else 0
        f = d * line_2
        if f <= dollars(0):
            h = 0
        elif line_3 <= dollars(0):
            h = 1
        else:
            h = max(0, min(f / line_3, 1))
        j = line_8 * h
        k = max(dollars(0), f - j)
        l = k * rate_c
        rate_n = (k / line_9) if line_9 > dollars(0) else 0
        o = line_11 * rate_n
        return value(
            round_dollars(l - o),
            evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i],
        )

    return no_value(evidence=[line_12_1, line_12_2, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_48",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.tax_less_exemption_credits",
)
def annualized_tax_less_exemption_credits_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_12_1 = embedded("12 Subtract line 11 from line 10. Form 540NR filers,")
    line_12_2 = embedded("complete Worksheet I on page 3 of the instructions . . . . 12")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    nr_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Complete Worksheet I, Prorated Tax for Form 540NR Filers, below.",
    )
    ws_i = instruction(
        "ca.source_documents.2025_5805_instructions.section_0019",
        "A. Tax on annualized total taxable income from Part III, line 10\n\nB. Annualized total taxable income from Part III, line 9\n\nC. Annualized California tax rate: Divide line A by line B\n\nD. California AGI. Enter the amount from Schedule CA (540NR),\nPart IV, line 1 that is applicable for the period\n\nE. Annualization amounts\n4\n2.4\n1.5\n1\n\nF. Annualized California AGI. Multiply line D by line E\n\nG. Annualized Total AGI. Enter the amount from Part III, line 3.\n\nH. Annualized itemized or standard deduction rate. Divide line F\nby line G. Do not enter more than 1.0000\n\nI. Enter the amount from Part III, line 8\n\nJ. Prorated standard deduction or annualized itemized\ndeductions. Multiply line I by line H\n\nK. Annualized California taxable income. Subtract line J from\nline F\n\nL. Annualized California prorated tax before exemption credit.\nMultiply line K by line C\n\nM. Exemption credits. Enter the amount from Part III, line 11\n\nN. Annualized credit rate. Divide line K by line B\nO. Annualized prorated exemption credits. Multiply line M by\nline N\nP. Annualized California tax after exemption credits. Subtract\nline O from line L. Enter this amount here and on Part III, line 12",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    line_10 = field(context, "ca.source_documents.2025_5805.page_3.field_40", type="money")
    if line_10 is None:
        return no_value(evidence=[line_12_1, line_12_2, col, period])
    line_11 = field(
        context, "ca.source_documents.2025_5805.page_3.field_44", type="money", blank="zero"
    )

    if return_form in ("form_540", "form_541"):
        return value(line_10 - line_11, evidence=[line_12_1, col, period])

    if return_form == "form_540nr":
        line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_36", type="money")
        line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_8", type="rate")
        line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_12", type="money")
        line_8 = field(
            context, "ca.source_documents.2025_5805.page_3.field_32", type="money", blank="zero"
        )
        if line_9 is None or line_2 is None or line_3 is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        d = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
        if d is None:
            return no_value(evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i])

        rate_c = (line_10 / line_9) if line_9 > dollars(0) else 0
        f = d * line_2
        if f <= dollars(0):
            h = 0
        elif line_3 <= dollars(0):
            h = 1
        else:
            h = max(0, min(f / line_3, 1))
        j = line_8 * h
        k = max(dollars(0), f - j)
        l = k * rate_c
        rate_n = (k / line_9) if line_9 > dollars(0) else 0
        o = line_11 * rate_n
        return value(
            round_dollars(l - o),
            evidence=[line_12_1, line_12_2, col, period, nr_instr, ws_i],
        )

    return no_value(evidence=[line_12_1, line_12_2, col, period])

@field_rule(target="ca.source_documents.2025_5805.page_3.field_49", type="money", mode="user_entry")
def annualized_period_credits_col_a(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_13_1 = embedded("13 Enter the total credit amount from your 2025 Form 540,")
    line_13_2 = embedded("line 47; or Form 541, line 23. Form 540NR filers,")
    line_13_3 = embedded("see instructions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    line_13_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 13 – Enter the special credits you are entitled to because of events that occurred during the months shown in the\ncolumn headings.\n\nCredit Limitation – If your special credits were limited by tentative minimum tax (TMT), it may be to your advantage\nto make a separate computation for each period. If you choose, you may complete a separate Schedule P (540,\n540NR, or 541), Alternative Minimum Tax and Credit Limitations, for each period.",
    )
    line_13_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 13 – Reﬁgure Form 540NR, line 51 through line 62. Prorate the credits on line 51 through line 53 using the ratio\nfrom Worksheet I, line N.",
    )

    credits = fact(
        context,
        "ca.form5805.annualized.period_credits.col_a",
        type="money",
        label="Special credits for period (a) (1/1/25 to 3/31/25)",
        description="Total special credits you are entitled to because of events during 1/1/25 to 3/31/25 (Form 540, line 47; Form 541, line 23 for 1/1/25 to 2/28/25; Form 540NR filers: refigure Form 540NR, lines 51 through 62, prorating lines 51 through 53 using the ratio from Worksheet I, line N).",
    )
    if credits is None:
        credits = fact(
            context,
            "annualized_period_credits_col_a",
            type="money",
            label="Special credits for period (a) (1/1/25 to 3/31/25)",
        )
    if credits is None:
        return no_value(
            evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr, line_13_540nr]
        )
    return value(
        credits,
        evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr, line_13_540nr],
    )


@field_rule(target="ca.source_documents.2025_5805.page_3.field_50", type="money", mode="user_entry")
def annualized_period_credits_col_b(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_13_1 = embedded("13 Enter the total credit amount from your 2025 Form 540,")
    line_13_2 = embedded("line 47; or Form 541, line 23. Form 540NR filers,")
    line_13_3 = embedded("see instructions . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 13")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    line_13_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 13 – Enter the special credits you are entitled to because of events that occurred during the months shown in the\ncolumn headings.\n\nCredit Limitation – If your special credits were limited by tentative minimum tax (TMT), it may be to your advantage\nto make a separate computation for each period. If you choose, you may complete a separate Schedule P (540,\n540NR, or 541), Alternative Minimum Tax and Credit Limitations, for each period.",
    )
    line_13_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 13 – Reﬁgure Form 540NR, line 51 through line 62. Prorate the credits on line 51 through line 53 using the ratio\nfrom Worksheet I, line N.",
    )

    credits = fact(
        context,
        "ca.form5805.annualized.period_credits.col_b",
        type="money",
        label="Special credits for period (b) (1/1/25 to 5/31/25)",
        description="Total special credits you are entitled to because of events during 1/1/25 to 5/31/25 (Form 540, line 47; Form 541, line 23 for 1/1/25 to 4/30/25; Form 540NR filers: refigure Form 540NR, lines 51 through 62, prorating lines 51 through 53 using the ratio from Worksheet I, line N).",
    )
    if credits is None:
        return no_value(
            evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr, line_13_540nr]
        )
    return value(
        credits,
        evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr, line_13_540nr],
    )


@field_rule(target="ca.source_documents.2025_5805.page_3.field_51", type="money", mode="user_entry")
def annualized_period_credits_col_c(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_13_1 = embedded("13 Enter the total credit amount from your 2025 Form 540,")
    line_13_2 = embedded("line 47; or Form 541, line 23. Form 540NR filers,")
    line_13_3 = embedded("see instructions")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    line_13_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 13 – Enter the special credits you are entitled to because of events that occurred during the months shown in the\ncolumn headings.\n\nCredit Limitation – If your special credits were limited by tentative minimum tax (TMT), it may be to your advantage\nto make a separate computation for each period. If you choose, you may complete a separate Schedule P (540,\n540NR, or 541), Alternative Minimum Tax and Credit Limitations, for each period.",
    )
    line_13_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 13 – Reﬁgure Form 540NR, line 51 through line 62. Prorate the credits on line 51 through line 53 using the ratio\nfrom Worksheet I, line N.",
    )

    credits = fact(
        context,
        "ca.form5805.annualized.period_credits.col_c",
        type="money",
        label="Special credits for period (c) (1/1/25 to 8/31/25)",
        description="Total special credits you are entitled to because of events during 1/1/25 to 8/31/25 (Form 540, line 47; Form 541, line 23 for 1/1/25 to 7/31/25; Form 540NR filers: refigure Form 540NR, lines 51 through 62, prorating lines 51 through 53 using the ratio from Worksheet I, line N).",
    )
    if credits is None:
        return no_value(
            evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr, line_13_540nr]
        )
    return value(
        credits,
        evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr, line_13_540nr],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_3.field_52",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_credits.col_d",
)
def annualized_period_credits_col_d(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    skip_q4 = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    if q4_yes == "yes":
        return no_value(evidence=[skip_q4])

    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q2_yes != "yes":
        return no_value(evidence=[part_iii_req])

    line_13_1 = embedded("13 Enter the total credit amount from your 2025 Form 540,")
    line_13_2 = embedded("line 47; or Form 541, line 23. Form 540NR filers,")
    line_13_3 = embedded("see instructions")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    estates_dates = embedded(
        "Estates and trusts, do not use the period ending dates\nshown to the right. Instead, use the following: 2/28/25,\n4/30/25, 7/31/25, and 11/30/25."
    )
    line_13_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 13 – Enter the special credits you are entitled to because of events that occurred during the months shown in the\ncolumn headings.\n\nCredit Limitation – If your special credits were limited by tentative minimum tax (TMT), it may be to your advantage\nto make a separate computation for each period. If you choose, you may complete a separate Schedule P (540,\n540NR, or 541), Alternative Minimum Tax and Credit Limitations, for each period.",
    )
    line_13_540nr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0018",
        "Line 13 – Reﬁgure Form 540NR, line 51 through line 62. Prorate the credits on line 51 through line 53 using the ratio\nfrom Worksheet I, line N.",
    )
    ws_i = instruction(
        "ca.source_documents.2025_5805_instructions.section_0019",
        "A. Tax on annualized total taxable income from Part III, line 10\n\nB. Annualized total taxable income from Part III, line 9\n\nC. Annualized California tax rate: Divide line A by line B\n\nD. California AGI. Enter the amount from Schedule CA (540NR),\nPart IV, line 1 that is applicable for the period\n\nE. Annualization amounts\n4\n2.4\n1.5\n1\n\nF. Annualized California AGI. Multiply line D by line E\n\nG. Annualized Total AGI. Enter the amount from Part III, line 3.\n\nH. Annualized itemized or standard deduction rate. Divide line F\nby line G. Do not enter more than 1.0000\n\nI. Enter the amount from Part III, line 8\n\nJ. Prorated standard deduction or annualized itemized\ndeductions. Multiply line I by line H\n\nK. Annualized California taxable income. Subtract line J from\nline F\n\nL. Annualized California prorated tax before exemption credit.\nMultiply line K by line C\n\nM. Exemption credits. Enter the amount from Part III, line 11\n\nN. Annualized credit rate. Divide line K by line B\nO. Annualized prorated exemption credits. Multiply line M by\nline N\nP. Annualized California tax after exemption credits. Subtract\nline O from line L. Enter this amount here and on Part III, line 12",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        total_credits = semantic_value(context, "total_credits", type="money")
        if total_credits is None:
            return no_value(evidence=[line_13_1, line_13_2, col, period, line_13_instr])
        return value(total_credits, evidence=[line_13_1, line_13_2, col, period, line_13_instr])

    if return_form == "form_540nr":
        total_credits = semantic_value(context, "ca.form540nr.total_credits", type="money")
        if total_credits is None:
            return no_value(
                evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_540nr, ws_i]
            )
        line_51 = semantic_value(
            context, "ca.form540nr.joint_custody_head_of_household_credit", type="money", blank="zero"
        )
        line_52 = semantic_value(
            context, "ca.form540nr.dependent_parent_credit", type="money", blank="zero"
        )
        line_53 = semantic_value(
            context, "ca.form540nr.senior_head_of_household_credit", type="money", blank="zero"
        )
        line_55 = semantic_value(
            context, "ca.form540nr.special_credit_amount", type="money", blank="zero"
        )
        if line_51 <= dollars(0) and line_52 <= dollars(0) and line_53 <= dollars(0):
            return value(
                total_credits,
                evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_540nr],
            )

        line_9 = field(context, "ca.source_documents.2025_5805.page_3.field_36", type="money")
        line_2 = field(context, "ca.source_documents.2025_5805.page_3.field_8", type="rate")
        line_3 = field(context, "ca.source_documents.2025_5805.page_3.field_12", type="money")
        line_8 = field(
            context, "ca.source_documents.2025_5805.page_3.field_32", type="money", blank="zero"
        )
        d = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
        if line_9 is None or line_2 is None or line_3 is None or d is None:
            return value(
                total_credits,
                evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_540nr, ws_i],
            )

        f = d * line_2
        if f <= dollars(0):
            h = 0
        elif line_3 <= dollars(0):
            h = 1
        else:
            h = max(0, min(f / line_3, 1))
        j = line_8 * h
        k = max(dollars(0), f - j)
        rate_n = (k / line_9) if line_9 > dollars(0) else 0
        capped_rate_n = max(0, min(rate_n, 1))
        refigured_line_55 = (
            min(round_dollars(line_51 * capped_rate_n), dollars(610))
            + min(round_dollars(line_52 * capped_rate_n), dollars(610))
            + min(round_dollars(line_53 * capped_rate_n), dollars(1860))
        )
        adjusted_total = max(dollars(0), total_credits - line_55 + refigured_line_55)
        return value(
            adjusted_total,
            evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_540nr, ws_i],
        )

    if return_form == "form_541":
        form_541_credits = fact(
            context,
            "ca.form5805.form_541_line_23_credits",
            type="money",
            label="2025 Form 541, line 23 total credits",
            description="Total credit amount from 2025 Form 541, California Fiduciary Income Tax Return, line 23 attributable to the period 1/1/25 to 11/30/25.",
        )
        if form_541_credits is None:
            return no_value(evidence=[line_13_1, line_13_2, col, estates_dates, line_13_instr])
        return value(
            form_541_credits,
            evidence=[line_13_1, line_13_2, col, estates_dates, line_13_instr],
        )

    return no_value(evidence=[line_13_1, line_13_2, line_13_3, col, period, line_13_instr])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_1",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.tax_less_credits",
)
def annualized_tax_less_credits_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14a_1 = embedded("Subtract line 13 from line 12.")
    line_14a_2 = embedded("If zero or less, enter -0- . . . . . . . . . . . . . . . . . . . . . . 14a")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    line_12 = field(context, "ca.source_documents.2025_5805.page_3.field_45", type="money")
    if line_12 is None:
        return no_value(evidence=[line_14a_1, line_14a_2, col, period])
    line_13 = field(context, "ca.source_documents.2025_5805.page_3.field_49", type="money", blank="zero")
    return value(max(dollars(0), line_12 - line_13), evidence=[line_14a_1, line_14a_2, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_2",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.tax_less_credits",
)
def annualized_tax_less_credits_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14a_1 = embedded("Subtract line 13 from line 12.")
    line_14a_2 = embedded("If zero or less, enter -0- . . . . . . . . . . . . . . . . . . . . . . 14a")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    line_12 = field(context, "ca.source_documents.2025_5805.page_3.field_46", type="money")
    if line_12 is None:
        return no_value(evidence=[line_14a_1, line_14a_2, col, period])
    line_13 = field(context, "ca.source_documents.2025_5805.page_3.field_50", type="money", blank="zero")
    return value(max(dollars(0), line_12 - line_13), evidence=[line_14a_1, line_14a_2, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_3",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.tax_less_credits",
)
def annualized_tax_less_credits_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14a_1 = embedded("Subtract line 13 from line 12.")
    line_14a_2 = embedded("If zero or less, enter -0- . . . . . . . . . . . . . . . . . . . . . . 14a")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    line_12 = field(context, "ca.source_documents.2025_5805.page_3.field_47", type="money")
    if line_12 is None:
        return no_value(evidence=[line_14a_1, line_14a_2, col, period])
    line_13 = field(context, "ca.source_documents.2025_5805.page_3.field_51", type="money", blank="zero")
    return value(max(dollars(0), line_12 - line_13), evidence=[line_14a_1, line_14a_2, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_4",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.tax_less_credits",
)
def annualized_tax_less_credits_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14a_1 = embedded("Subtract line 13 from line 12.")
    line_14a_2 = embedded("If zero or less, enter -0- . . . . . . . . . . . . . . . . . . . . . . 14a")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    line_12 = field(context, "ca.source_documents.2025_5805.page_3.field_48", type="money")
    if line_12 is None:
        return no_value(evidence=[line_14a_1, line_14a_2, col, period])
    line_13 = field(context, "ca.source_documents.2025_5805.page_3.field_52", type="money", blank="zero")
    return value(max(dollars(0), line_12 - line_13), evidence=[line_14a_1, line_14a_2, col, period])


@field_rule(target="ca.source_documents.2025_5805.page_4.field_5", type="money", mode="user_entry")
def annualized_amt_and_bhst_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14b_1 = embedded("Enter the alternative minimum tax and")
    line_14b_2 = embedded("behavioral health tax. See instructions . . . . . . . . . . . . 14b")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    line_14b_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 14b – Figure the alternative minimum tax and behavioral health services tax you owe based on income earned\nduring the periods shown in the column headings. For column (d), enter the amounts from your 2025 Form 540, line\n61 and line 62; 2025 Form 540NR, line 71 and line 72; or 2025 Form 541, line 26 and line 27.",
    )
    amount = fact(
        context,
        "ca.form5805.annualized.alternative_minimum_tax_and_behavioral_health_tax.col_a",
        type="money",
        label="Alternative minimum tax and behavioral health services tax for period (a) (1/1/25 to 3/31/25)",
        description="Alternative minimum tax and behavioral health services tax owed based on income earned during period (a) (1/1/25 to 3/31/25, or 1/1/25 to 2/28/25 for estates and trusts).",
    )
    if amount is None:
        return no_value(evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])
    return value(amount, evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])


@field_rule(target="ca.source_documents.2025_5805.page_4.field_6", type="money", mode="user_entry")
def annualized_amt_and_bhst_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14b_1 = embedded("Enter the alternative minimum tax and")
    line_14b_2 = embedded("behavioral health tax. See instructions . . . . . . . . . . . . 14b")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    line_14b_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 14b – Figure the alternative minimum tax and behavioral health services tax you owe based on income earned\nduring the periods shown in the column headings. For column (d), enter the amounts from your 2025 Form 540, line\n61 and line 62; 2025 Form 540NR, line 71 and line 72; or 2025 Form 541, line 26 and line 27.",
    )
    amount = fact(
        context,
        "ca.form5805.annualized.alternative_minimum_tax_and_behavioral_health_tax.col_b",
        type="money",
        label="Alternative minimum tax and behavioral health services tax for period (b) (1/1/25 to 5/31/25)",
        description="Alternative minimum tax and behavioral health services tax owed based on income earned during period (b) (1/1/25 to 5/31/25, or 1/1/25 to 4/30/25 for estates and trusts).",
    )
    if amount is None:
        return no_value(evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])
    return value(amount, evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])


@field_rule(target="ca.source_documents.2025_5805.page_4.field_7", type="money", mode="user_entry")
def annualized_amt_and_bhst_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14b_1 = embedded("Enter the alternative minimum tax and")
    line_14b_2 = embedded("behavioral health tax. See instructions . . . . . . . . . . . . 14b")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    line_14b_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 14b – Figure the alternative minimum tax and behavioral health services tax you owe based on income earned\nduring the periods shown in the column headings. For column (d), enter the amounts from your 2025 Form 540, line\n61 and line 62; 2025 Form 540NR, line 71 and line 72; or 2025 Form 541, line 26 and line 27.",
    )
    amount = fact(
        context,
        "ca.form5805.annualized.alternative_minimum_tax_and_behavioral_health_tax.col_c",
        type="money",
        label="Alternative minimum tax and behavioral health services tax for period (c) (1/1/25 to 8/31/25)",
        description="Alternative minimum tax and behavioral health services tax owed based on income earned during period (c) (1/1/25 to 8/31/25, or 1/1/25 to 7/31/25 for estates and trusts).",
    )
    if amount is None:
        return no_value(evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])
    return value(amount, evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_8",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.alternative_minimum_tax_and_behavioral_health_tax.col_d",
)
def annualized_amt_and_bhst_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_14b_1 = embedded("Enter the alternative minimum tax and")
    line_14b_2 = embedded("behavioral health tax. See instructions . . . . . . . . . . . . 14b")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    line_14b_instr = instruction(
        "ca.source_documents.2025_5805_instructions.section_0017",
        "Line 14b – Figure the alternative minimum tax and behavioral health services tax you owe based on income earned\nduring the periods shown in the column headings. For column (d), enter the amounts from your 2025 Form 540, line\n61 and line 62; 2025 Form 540NR, line 71 and line 72; or 2025 Form 541, line 26 and line 27.",
    )

    return_form = choice(
        context,
        "ca.form5805.return_form_type",
        label="California tax return form filed",
        options={
            "form_540": "Form 540",
            "form_540nr": "Form 540NR",
            "form_541": "Form 541",
        },
    )

    if return_form == "form_540":
        line_61 = semantic_value(
            context, "form540.alternative_minimum_tax", type="money", blank="zero"
        )
        line_62 = semantic_value(
            context, "behavioral_health_services_tax", type="money", blank="zero"
        )
        return value(
            line_61 + line_62,
            evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr],
        )

    if return_form == "form_540nr":
        line_71 = semantic_value(
            context, "ca.form540nr.alternative_minimum_tax", type="money", blank="zero"
        )
        line_72 = semantic_value(
            context, "ca.form540nr.behavioral_health_services_tax", type="money", blank="zero"
        )
        return value(
            line_71 + line_72,
            evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr],
        )

    if return_form == "form_541":
        line_26 = fact(
            context,
            "ca.form5805.form_541_line_26_amt",
            type="money",
            label="2025 Form 541, line 26 alternative minimum tax",
            description="Alternative minimum tax from 2025 Form 541, California Fiduciary Income Tax Return, line 26.",
        )
        line_27 = fact(
            context,
            "ca.form5805.form_541_line_27_bhst",
            type="money",
            label="2025 Form 541, line 27 behavioral health services tax",
            description="Behavioral health services tax from 2025 Form 541, California Fiduciary Income Tax Return, line 27.",
        )
        amt_541 = line_26 if line_26 is not None else dollars(0)
        bhst_541 = line_27 if line_27 is not None else dollars(0)
        return value(
            amt_541 + bhst_541,
            evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr],
        )

    return no_value(evidence=[line_14b_1, line_14b_2, col, period, line_14b_instr])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_9",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.tax_plus_alternative_minimum_and_behavioral_health_tax",
)
def annualized_total_tax_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source = embedded("Add line 14a and line 14b . . . . . . . . . . . . . . . . . . . . . 14c")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    line_14a_raw = field(context, "ca.source_documents.2025_5805.page_4.field_1", type="money")
    line_14b_raw = field(context, "ca.source_documents.2025_5805.page_4.field_5", type="money")
    if line_14a_raw is None and line_14b_raw is None:
        return no_value(evidence=[source, col, period])
    line_14a = field(context, "ca.source_documents.2025_5805.page_4.field_1", type="money", blank="zero")
    line_14b = field(context, "ca.source_documents.2025_5805.page_4.field_5", type="money", blank="zero")
    return value(line_14a + line_14b, evidence=[source, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_10",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.tax_plus_alternative_minimum_and_behavioral_health_tax",
)
def annualized_total_tax_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source = embedded("Add line 14a and line 14b . . . . . . . . . . . . . . . . . . . . . 14c")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    line_14a_raw = field(context, "ca.source_documents.2025_5805.page_4.field_2", type="money")
    line_14b_raw = field(context, "ca.source_documents.2025_5805.page_4.field_6", type="money")
    if line_14a_raw is None and line_14b_raw is None:
        return no_value(evidence=[source, col, period])
    line_14a = field(context, "ca.source_documents.2025_5805.page_4.field_2", type="money", blank="zero")
    line_14b = field(context, "ca.source_documents.2025_5805.page_4.field_6", type="money", blank="zero")
    return value(line_14a + line_14b, evidence=[source, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_11",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.tax_plus_alternative_minimum_and_behavioral_health_tax",
)
def annualized_total_tax_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source = embedded("Add line 14a and line 14b . . . . . . . . . . . . . . . . . . . . . 14c")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    line_14a_raw = field(context, "ca.source_documents.2025_5805.page_4.field_3", type="money")
    line_14b_raw = field(context, "ca.source_documents.2025_5805.page_4.field_7", type="money")
    if line_14a_raw is None and line_14b_raw is None:
        return no_value(evidence=[source, col, period])
    line_14a = field(context, "ca.source_documents.2025_5805.page_4.field_3", type="money", blank="zero")
    line_14b = field(context, "ca.source_documents.2025_5805.page_4.field_7", type="money", blank="zero")
    return value(line_14a + line_14b, evidence=[source, col, period])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_12",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.tax_plus_alternative_minimum_and_behavioral_health_tax",
)
def annualized_total_tax_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source = embedded("Add line 14a and line 14b . . . . . . . . . . . . . . . . . . . . . 14c")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    line_14a_raw = field(context, "ca.source_documents.2025_5805.page_4.field_4", type="money")
    line_14b_raw = field(context, "ca.source_documents.2025_5805.page_4.field_8", type="money")
    if line_14a_raw is None and line_14b_raw is None:
        return no_value(evidence=[source, col, period])
    line_14a = field(context, "ca.source_documents.2025_5805.page_4.field_4", type="money", blank="zero")
    line_14b = field(context, "ca.source_documents.2025_5805.page_4.field_8", type="money", blank="zero")
    return value(line_14a + line_14b, evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_13",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.applicable_percentage",
)
def annualized_period_1_applicable_percentage(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded("15 Applicable percentage . . . . . . . . . . . . . . . . . . . . . 15")
    col_source = embedded("Line 15 . Applicable percentage. Column (a). 1/1/25 to 3/31/25 . 27%.")
    pct_source = embedded("27%")
    return value(0.27, evidence=[line_source, col_source, pct_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_14",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.applicable_percentage",
)
def annualized_period_2_applicable_percentage(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded("15 Applicable percentage . . . . . . . . . . . . . . . . . . . . . 15")
    col_source = embedded("Line 15 . Column (b). 1/1/25 to 5/31/25 . 63%.")
    pct_source = embedded("63%")
    return value(0.63, evidence=[line_source, col_source, pct_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_15",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.applicable_percentage",
)
def annualized_period_3_applicable_percentage(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded("15 Applicable percentage . . . . . . . . . . . . . . . . . . . . . 15")
    col_source = embedded("Line 15 . Column (c). 1/1/25 to 8/31/25 . 63%.")
    pct_source = embedded("63%")
    return value(0.63, evidence=[line_source, col_source, pct_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_16",
    type="rate",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.applicable_percentage",
)
def annualized_period_4_applicable_percentage(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded("15 Applicable percentage . . . . . . . . . . . . . . . . . . . . . 15")
    col_source = embedded("Line 15 . Column (d). 1/1/25 to 12/31/25 . 90%.")
    pct_source = embedded("90%")
    return value(0.90, evidence=[line_source, col_source, pct_source])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_17",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.tax_times_applicable_percentage",
)
def annualized_tax_times_applicable_percentage_period_1(context):
    line_14c = field(context, "ca.source_documents.2025_5805.page_4.field_9", type="money")
    line_15 = field(context, "ca.source_documents.2025_5805.page_4.field_13", type="rate")
    source = embedded("16 Multiply line 14c by line 15 . . . . . . . . . . . . . . . . . . . . . . . 16")
    col = embedded("(a)")
    period = embedded("1/1/25 to 3/31/25")
    if line_14c is None or line_15 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_14c * line_15), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_18",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.tax_times_applicable_percentage",
)
def annualized_tax_times_applicable_percentage_period_2(context):
    line_14c = field(context, "ca.source_documents.2025_5805.page_4.field_10", type="money")
    line_15 = field(context, "ca.source_documents.2025_5805.page_4.field_14", type="rate")
    source = embedded("16 Multiply line 14c by line 15 . . . . . . . . . . . . . . . . . . . . . . . 16")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    if line_14c is None or line_15 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_14c * line_15), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_19",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.tax_times_applicable_percentage",
)
def annualized_tax_times_applicable_percentage_period_3(context):
    line_14c = field(context, "ca.source_documents.2025_5805.page_4.field_11", type="money")
    line_15 = field(context, "ca.source_documents.2025_5805.page_4.field_15", type="rate")
    source = embedded("16 Multiply line 14c by line 15 . . . . . . . . . . . . . . . . . . . . . . . 16")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    if line_14c is None or line_15 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_14c * line_15), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_20",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.tax_times_applicable_percentage",
)
def annualized_tax_times_applicable_percentage_period_4(context):
    line_14c = field(context, "ca.source_documents.2025_5805.page_4.field_12", type="money")
    line_15 = field(context, "ca.source_documents.2025_5805.page_4.field_16", type="rate")
    source = embedded("16 Multiply line 14c by line 15 . . . . . . . . . . . . . . . . . . . . . . . 16")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    if line_14c is None or line_15 is None:
        return no_value(evidence=[source, col, period])
    return value(round_dollars(line_14c * line_15), evidence=[source, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_21",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.combined_amounts_from_preceding_columns",
)
def annualized_combined_amounts_from_preceding_columns_period_2(context):
    source1 = embedded("17 Enter the combined amounts shown on line 23")
    source2 = embedded("from all preceding columns . . . . . . . . . . . . . . . . . . . . . . . 17")
    col = embedded("(b)")
    period = embedded("1/1/25 to 5/31/25")
    line_23_a = field(context, "ca.source_documents.2025_5805.page_4.field_43", type="money")
    if line_23_a is None:
        return no_value(evidence=[source1, source2, col, period])
    return value(line_23_a, evidence=[source1, source2, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_22",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.combined_amounts_from_preceding_columns",
)
def annualized_combined_amounts_from_preceding_columns_period_3(context):
    source1 = embedded("17 Enter the combined amounts shown on line 23")
    source2 = embedded("from all preceding columns . . . . . . . . . . . . . . . . . . . . . . . 17")
    col = embedded("(c)")
    period = embedded("1/1/25 to 8/31/25")
    line_23_a_raw = field(context, "ca.source_documents.2025_5805.page_4.field_43", type="money")
    line_23_b_raw = field(context, "ca.source_documents.2025_5805.page_4.field_44", type="money")
    if line_23_a_raw is None and line_23_b_raw is None:
        return no_value(evidence=[source1, source2, col, period])
    line_23_a = field(context, "ca.source_documents.2025_5805.page_4.field_43", type="money", blank="zero")
    line_23_b = field(context, "ca.source_documents.2025_5805.page_4.field_44", type="money", blank="zero")
    return value(line_23_a + line_23_b, evidence=[source1, source2, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_23",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.combined_amounts_from_preceding_columns",
)
def annualized_combined_amounts_from_preceding_columns_period_4(context):
    source1 = embedded("17 Enter the combined amounts shown on line 23")
    source2 = embedded("from all preceding columns . . . . . . . . . . . . . . . . . . . . . . . 17")
    col = embedded("(d)")
    period = embedded("1/1/25 to 12/31/25")
    line_23_a_raw = field(context, "ca.source_documents.2025_5805.page_4.field_43", type="money")
    line_23_b_raw = field(context, "ca.source_documents.2025_5805.page_4.field_44", type="money")
    line_23_c_raw = field(context, "ca.source_documents.2025_5805.page_4.field_45", type="money")
    if line_23_a_raw is None and line_23_b_raw is None and line_23_c_raw is None:
        return no_value(evidence=[source1, source2, col, period])
    line_23_a = field(context, "ca.source_documents.2025_5805.page_4.field_43", type="money", blank="zero")
    line_23_b = field(context, "ca.source_documents.2025_5805.page_4.field_44", type="money", blank="zero")
    line_23_c = field(context, "ca.source_documents.2025_5805.page_4.field_45", type="money", blank="zero")
    return value(line_23_a + line_23_b + line_23_c, evidence=[source1, source2, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_24",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.tax_less_preceding_columns",
)
def annualized_tax_less_preceding_columns_period_1(context):
    line_16 = field(context, "ca.source_documents.2025_5805.page_4.field_17", type="money")
    source1 = embedded("18 Subtract line 17 from line 16. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18")
    if line_16 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_16), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_25",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.tax_less_preceding_columns",
)
def annualized_tax_less_preceding_columns_period_2(context):
    line_16 = field(context, "ca.source_documents.2025_5805.page_4.field_18", type="money")
    line_17 = field(context, "ca.source_documents.2025_5805.page_4.field_21", type="money", blank="zero")
    source1 = embedded("18 Subtract line 17 from line 16. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18")
    if line_16 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_16 - line_17), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_26",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.tax_less_preceding_columns",
)
def annualized_tax_less_preceding_columns_period_3(context):
    line_16 = field(context, "ca.source_documents.2025_5805.page_4.field_19", type="money")
    line_17 = field(context, "ca.source_documents.2025_5805.page_4.field_22", type="money", blank="zero")
    source1 = embedded("18 Subtract line 17 from line 16. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18")
    if line_16 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_16 - line_17), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_27",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.tax_less_preceding_columns",
)
def annualized_tax_less_preceding_columns_period_4(context):
    line_16 = field(context, "ca.source_documents.2025_5805.page_4.field_20", type="money")
    line_17 = field(context, "ca.source_documents.2025_5805.page_4.field_23", type="money", blank="zero")
    source1 = embedded("18 Subtract line 17 from line 16. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 18")
    if line_16 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_16 - line_17), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_28",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.percentage_of_required_annual_payment",
)
def annualized_percentage_of_required_annual_payment_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source_1 = embedded("19 Enter 30% of the amount shown on form FTB 5805,")
    source_2 = embedded("Part ll, line 6 in columns (a & d), enter 40% of the")
    source_3 = embedded("amount on line 6 in column b, enter -0- in column c. . . . 19")
    col_source = embedded(
        "Line 19 . Enter 30% of the amount shown on form FTB 5805, Part Two, line 6 in columns (a & d), enter 40% of the amount on line 6 in column b, enter 0 in column c. Column (a). 1/1/25 to 3/31/25 ."
    )
    line_6 = field(context, "ca.source_documents.2025_5805.page_2.field_6", type="money")
    if line_6 is None:
        return no_value(evidence=[source_1, source_2, source_3, col_source])
    return value(
        round_dollars(line_6 * 0.30),
        evidence=[source_1, source_2, source_3, col_source],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_29",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.percentage_of_required_annual_payment",
)
def annualized_percentage_of_required_annual_payment_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source_1 = embedded("19 Enter 30% of the amount shown on form FTB 5805,")
    source_2 = embedded("Part ll, line 6 in columns (a & d), enter 40% of the")
    source_3 = embedded("amount on line 6 in column b, enter -0- in column c. . . . 19")
    col_source = embedded("Line 19 . Column (b). 1/1/25 to 5/31/25 .")
    line_6 = field(context, "ca.source_documents.2025_5805.page_2.field_6", type="money")
    if line_6 is None:
        return no_value(evidence=[source_1, source_2, source_3, col_source])
    return value(
        round_dollars(line_6 * 0.40),
        evidence=[source_1, source_2, source_3, col_source],
    )


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_30",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.percentage_of_required_annual_payment",
)
def annualized_percentage_of_required_annual_payment_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source_1 = embedded("19 Enter 30% of the amount shown on form FTB 5805,")
    source_2 = embedded("Part ll, line 6 in columns (a & d), enter 40% of the")
    source_3 = embedded("amount on line 6 in column b, enter -0- in column c. . . . 19")
    col_source = embedded("Line 19 . Column (c). 1/1/25 to 8/31/25 .")
    line_6 = field(context, "ca.source_documents.2025_5805.page_2.field_6", type="money")
    if line_6 is None:
        return no_value(evidence=[source_1, source_2, source_3, col_source])
    return value(dollars(0), evidence=[source_1, source_2, source_3, col_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_31",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.percentage_of_required_annual_payment",
)
def annualized_percentage_of_required_annual_payment_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    source_1 = embedded("19 Enter 30% of the amount shown on form FTB 5805,")
    source_2 = embedded("Part ll, line 6 in columns (a & d), enter 40% of the")
    source_3 = embedded("amount on line 6 in column b, enter -0- in column c. . . . 19")
    col_source = embedded("Line 19 . Column (d). 1/1/25 to 12/31/25 .")
    line_6 = field(context, "ca.source_documents.2025_5805.page_2.field_6", type="money")
    if line_6 is None:
        return no_value(evidence=[source_1, source_2, source_3, col_source])
    return value(
        round_dollars(line_6 * 0.30),
        evidence=[source_1, source_2, source_3, col_source],
    )

@field_rule(target='ca.source_documents.2025_5805.page_4.field_32', type='money', mode='copied')
def annualized_amount_from_line_22_preceding_column_period_2(context):
    source1 = embedded('20 Enter the amount from line 22 from')
    source2 = embedded('the preceding column . . . . . . . . . . . . . . . . . . . . . . . . . . . 20')
    col = embedded('(b)')
    period = embedded('1/1/25 to 5/31/25')
    evidence = [source1, source2, col, period]
    amount = field(context, 'ca.source_documents.2025_5805.page_4.field_39', type='money')
    if amount is None:
        return no_value(evidence=[source1, source2, col, period])
    return value(amount, evidence=[source1, source2, col, period])

@field_rule(target='ca.source_documents.2025_5805.page_4.field_33', type='money', mode='copied')
def annualized_amount_from_line_22_preceding_column_period_3(context):
    source1 = embedded('20 Enter the amount from line 22 from')
    source2 = embedded('the preceding column . . . . . . . . . . . . . . . . . . . . . . . . . . . 20')
    col = embedded('(c)')
    period = embedded('1/1/25 to 8/31/25')
    evidence = [source1, source2, col, period]
    amount = field(context, 'ca.source_documents.2025_5805.page_4.field_40', type='money')
    if amount is None:
        return no_value(evidence=[source1, source2, col, period])
    return value(amount, evidence=[source1, source2, col, period])

@field_rule(target='ca.source_documents.2025_5805.page_4.field_34', type='money', mode='copied')
def annualized_amount_from_line_22_preceding_column_period_4(context):
    source1 = embedded('20 Enter the amount from line 22 from')
    source2 = embedded('the preceding column . . . . . . . . . . . . . . . . . . . . . . . . . . . 20')
    col = embedded('(d)')
    period = embedded('1/1/25 to 12/31/25')
    evidence = [source1, source2, col, period]
    amount = field(context, 'ca.source_documents.2025_5805.page_4.field_41', type='money')
    if amount is None:
        return no_value(evidence=[source1, source2, col, period])
    return value(amount, evidence=[source1, source2, col, period])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_35",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.percentage_of_required_annual_payment_plus_amount_from_preceding_column",
)
def annualized_regular_installment_plus_preceding_savings_period_1(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded(
        "21 Add line 19 and line 20 . . . . . . . . . . . . . . . . . . . . . . . . . . 21"
    )
    col_source = embedded("(a)")
    period_source = embedded("1/1/25 to 3/31/25")
    line_19 = field(context, "ca.source_documents.2025_5805.page_4.field_28", type="money")
    if line_19 is None:
        return no_value(evidence=[line_source, col_source, period_source])
    return value(line_19, evidence=[line_source, col_source, period_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_36",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.percentage_of_required_annual_payment_plus_amount_from_preceding_column",
)
def annualized_regular_installment_plus_preceding_savings_period_2(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded(
        "21 Add line 19 and line 20 . . . . . . . . . . . . . . . . . . . . . . . . . . 21"
    )
    col_source = embedded("(b)")
    period_source = embedded("1/1/25 to 5/31/25")
    line_19 = field(context, "ca.source_documents.2025_5805.page_4.field_29", type="money")
    if line_19 is None:
        return no_value(evidence=[line_source, col_source, period_source])
    line_20 = field(
        context,
        "ca.source_documents.2025_5805.page_4.field_32",
        type="money",
        blank="zero",
    )
    return value(line_19 + line_20, evidence=[line_source, col_source, period_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_37",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.percentage_of_required_annual_payment_plus_amount_from_preceding_column",
)
def annualized_regular_installment_plus_preceding_savings_period_3(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded(
        "21 Add line 19 and line 20 . . . . . . . . . . . . . . . . . . . . . . . . . . 21"
    )
    col_source = embedded("(c)")
    period_source = embedded("1/1/25 to 8/31/25")
    line_19 = field(context, "ca.source_documents.2025_5805.page_4.field_30", type="money")
    if line_19 is None:
        return no_value(evidence=[line_source, col_source, period_source])
    line_20 = field(
        context,
        "ca.source_documents.2025_5805.page_4.field_33",
        type="money",
        blank="zero",
    )
    return value(line_19 + line_20, evidence=[line_source, col_source, period_source])


@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_38",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.percentage_of_required_annual_payment_plus_amount_from_preceding_column",
)
def annualized_regular_installment_plus_preceding_savings_period_4(context):
    q4_yes = field(context, "ca.source_documents.2025_5805.page_1.field_16", type="choice")
    q2_yes = field(context, "ca.source_documents.2025_5805.page_1.field_7", type="choice")
    q4_skip = instruction(
        "ca.source_documents.2025_5805_instructions.section_0006",
        'If you answer "Yes" to\nPart I, Question 4, complete Part I only and attach form FTB 5805 to the back of your tax return.',
    )
    part_iii_req = instruction(
        "ca.source_documents.2025_5805_instructions.section_0005",
        "If your income varied during the year and you use the annualized income installment method to determine your\nestimate payment requirements, you must complete form FTB 5805, including Side 3 and Side 4.",
    )
    if q4_yes == "yes" or q2_yes != "yes":
        return no_value(evidence=[q4_skip, part_iii_req])

    line_source = embedded(
        "21 Add line 19 and line 20 . . . . . . . . . . . . . . . . . . . . . . . . . . 21"
    )
    col_source = embedded("(d)")
    period_source = embedded("1/1/25 to 12/31/25")
    line_19 = field(context, "ca.source_documents.2025_5805.page_4.field_31", type="money")
    if line_19 is None:
        return no_value(evidence=[line_source, col_source, period_source])
    line_20 = field(
        context,
        "ca.source_documents.2025_5805.page_4.field_34",
        type="money",
        blank="zero",
    )
    return value(line_19 + line_20, evidence=[line_source, col_source, period_source])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_39",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.regular_installment_less_annualized_installment",
)
def annualized_regular_installment_less_annualized_installment_period_1(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_24", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_35", type="money")
    source1 = embedded("22 Subtract line 18 from line 21. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_21 - line_18), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_40",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.regular_installment_less_annualized_installment",
)
def annualized_regular_installment_less_annualized_installment_period_2(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_25", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_36", type="money")
    source1 = embedded("22 Subtract line 18 from line 21. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_21 - line_18), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_41",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.regular_installment_less_annualized_installment",
)
def annualized_regular_installment_less_annualized_installment_period_3(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_26", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_37", type="money")
    source1 = embedded("22 Subtract line 18 from line 21. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_21 - line_18), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_42",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.regular_installment_less_annualized_installment",
)
def annualized_regular_installment_less_annualized_installment_period_4(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_27", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_38", type="money")
    source1 = embedded("22 Subtract line 18 from line 21. If zero or less,")
    source2 = embedded("enter -0-. . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . 22")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source1, source2])
    return value(max(dollars(0), line_21 - line_18), evidence=[source1, source2])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_43",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_1.smaller_of_annualized_or_regular_installment",
)
def annualized_smaller_of_annualized_or_regular_installment_period_1(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_24", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_35", type="money")
    source = embedded("23 Enter line 18 or line 21, whichever is less, for each column. Transfer these amounts to Worksheet II, line 1, on page 4 of the instructions.")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source])
    return value(min(line_18, line_21), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_44",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_2.smaller_of_annualized_or_regular_installment",
)
def annualized_smaller_of_annualized_or_regular_installment_period_2(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_25", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_36", type="money")
    source = embedded("23 Enter line 18 or line 21, whichever is less, for each column. Transfer these amounts to Worksheet II, line 1, on page 4 of the instructions.")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source])
    return value(min(line_18, line_21), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_45",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_3.smaller_of_annualized_or_regular_installment",
)
def annualized_smaller_of_annualized_or_regular_installment_period_3(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_26", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_37", type="money")
    source = embedded("23 Enter line 18 or line 21, whichever is less, for each column. Transfer these amounts to Worksheet II, line 1, on page 4 of the instructions.")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source])
    return value(min(line_18, line_21), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805.page_4.field_46",
    type="money",
    mode="calculated",
    provides="ca.form5805.annualized.period_4.smaller_of_annualized_or_regular_installment",
)
def annualized_smaller_of_annualized_or_regular_installment_period_4(context):
    line_18 = field(context, "ca.source_documents.2025_5805.page_4.field_27", type="money")
    line_21 = field(context, "ca.source_documents.2025_5805.page_4.field_38", type="money")
    source = embedded("23 Enter line 18 or line 21, whichever is less, for each column. Transfer these amounts to Worksheet II, line 1, on page 4 of the instructions.")
    if line_18 is None or line_21 is None:
        return no_value(evidence=[source])
    return value(min(line_18, line_21), evidence=[source])
