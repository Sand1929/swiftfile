@field_rule(
    target="federal.source_documents.f1040sr.page_1.field_1",
    type="text",
    mode="copied",
)
def name_shown_on_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f1040sr.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_social_security_number(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(ssn, evidence=[embedded("Your social security number")])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_3', type='choice', mode='choice')
def part_i_box_1_single_65_or_older(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('1 You were 65 or older'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '1':
        return value(selected, evidence=[embedded('1 You were 65 or older'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('1 You were 65 or older'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_4', type='choice', mode='choice')
def part_i_box_2_single_under_65_disabled(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('2 You were under 65 and you retired on permanent and total disability'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '2':
        return value(selected, evidence=[embedded('2 You were under 65 and you retired on permanent and total disability'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('2 You were under 65 and you retired on permanent and total disability'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_5', type='choice', mode='choice')
def part_i_box_3_mfj_both_65_or_older(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('3 Both spouses were 65 or older'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '3':
        return value(selected, evidence=[embedded('3 Both spouses were 65 or older'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('3 Both spouses were 65 or older'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_6', type='choice', mode='choice')
def part_i_box_4_mfj_both_under_65_one_disabled(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('4 Both spouses were under 65, but only one spouse retired on permanent and'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '4':
        return value(selected, evidence=[embedded('4 Both spouses were under 65, but only one spouse retired on permanent and'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('4 Both spouses were under 65, but only one spouse retired on permanent and'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_7', type='choice', mode='choice')
def part_i_box_5_mfj_both_under_65_both_disabled(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('5 Both spouses were under 65, and both retired on permanent and total'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '5':
        return value(selected, evidence=[embedded('5 Both spouses were under 65, and both retired on permanent and total'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('5 Both spouses were under 65, and both retired on permanent and total'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_8', type='choice', mode='choice')
def part_i_box_6_mfj_one_65_other_disabled(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('6 One spouse was 65 or older, and the other spouse was under 65 and retired'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '6':
        return value(selected, evidence=[embedded('6 One spouse was 65 or older, and the other spouse was under 65 and retired'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('6 One spouse was 65 or older, and the other spouse was under 65 and retired'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_9', type='choice', mode='choice')
def part_i_box_7_mfj_one_65_other_not_disabled(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('7 One spouse was 65 or older, and the other spouse was under 65 and not'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '7':
        return value(selected, evidence=[embedded('7 One spouse was 65 or older, and the other spouse was under 65 and not'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('7 One spouse was 65 or older, and the other spouse was under 65 and not'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_10', type='choice', mode='choice')
def part_i_box_8_mfs_65_or_older_lived_apart(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('8 You were 65 or older and you lived apart from your spouse for all of 2025'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '8':
        return value(selected, evidence=[embedded('8 You were 65 or older and you lived apart from your spouse for all of 2025'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('8 You were 65 or older and you lived apart from your spouse for all of 2025'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(target='federal.source_documents.f1040sr.page_1.field_11', type='choice', mode='choice')
def part_i_box_9_mfs_under_65_disabled_lived_apart(context):
    selected = choice(context, 'filing_status_and_age_box', label='Schedule R Part I: filing status and age box', description='Check only one box in Part I of Schedule R that applies to you.', options={'1': 'Single, Head of household, or Qualifying surviving spouse: You were 65 or older', '2': 'Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability', '3': 'Married filing jointly: Both spouses were 65 or older', '4': 'Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability', '5': 'Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability', '6': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability', '7': 'Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability', '8': 'Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025', '9': 'Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025'})
    evidence = [embedded('9 You were under 65, you retired on permanent and total disability, and you'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')]
    if selected == '9':
        return value(selected, evidence=[embedded('9 You were under 65, you retired on permanent and total disability, and you'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])
    return no_value(evidence=[embedded('9 You were under 65, you retired on permanent and total disability, and you'), instruction('federal.source_documents.i1040sr.section_0009', 'Check the box in Part I of Schedule R that applies to you. Only')])

@field_rule(
    target="federal.source_documents.f1040sr.page_1.field_12",
    type="boolean",
    mode="user_entry",
)
def statement_of_permanent_and_total_disability(context):
    evidence = embedded("in 2025, check this box")
    selected = choice(
        context,
        "filing_status_and_age_box",
        label="Schedule R Part I: filing status and age box",
        description="Check only one box in Part I of Schedule R that applies to you.",
        options={
            "1": "Single, Head of household, or Qualifying surviving spouse: You were 65 or older",
            "2": "Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability",
            "3": "Married filing jointly: Both spouses were 65 or older",
            "4": "Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability",
            "5": "Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability",
            "6": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability",
            "7": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability",
            "8": "Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025",
            "9": "Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025",
        },
    )
    if selected not in ["2", "4", "5", "6", "9"]:
        return no_value(evidence=[evidence])
    checked = fact(
        context,
        "continued_permanent_total_disability",
        type="boolean",
        label="Part II Statement of Permanent and Total Disability: You filed a physician's statement for this disability for 1983 or an earlier year (or for a later year with the physician's signature on line B), AND due to your continued disabled condition you were unable to engage in any substantial gainful activity in 2025",
        description="Check only if BOTH conditions are met: (1) you filed a physician's statement for 1983 or earlier, or filed/got a statement after 1983 with line B signed by the physician; and (2) due to your continued disabled condition, you were unable to engage in any substantial gainful activity in 2025.",
    )
    if checked is None:
        return no_value(evidence=[evidence])
    return value(checked, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_1",
    type="money",
    mode="calculated",
    provides="initial_amount",
)
def line_10_initial_amount(context):
    form_text = embedded("If you checked (in Part I):")
    table_text = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "Use the following table to complete line 10.",
    )
    selected = choice(
        context,
        "filing_status_and_age_box",
        label="Check the box for your filing status and age",
        options={
            "1": "Single, Head of household, or Qualifying surviving spouse: You were 65 or older",
            "2": "Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability",
            "3": "Married filing jointly: Both spouses were 65 or older",
            "4": "Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability",
            "5": "Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability",
            "6": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability",
            "7": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability",
            "8": "Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025",
            "9": "Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025",
        },
    )
    if selected is None:
        return no_value(evidence=[form_text, table_text])
    if selected == "1":
        box_num = 1
    elif selected == "2":
        box_num = 2
    elif selected == "3":
        box_num = 3
    elif selected == "4":
        box_num = 4
    elif selected == "5":
        box_num = 5
    elif selected == "6":
        box_num = 6
    elif selected == "7":
        box_num = 7
    elif selected == "8":
        box_num = 8
    elif selected == "9":
        box_num = 9
    else:
        return no_value(evidence=[form_text, table_text])
    amount = lookup(
        context,
        "federal.scheduler.line_10",
        keys=[box_num],
        type="money",
        column="initial_amount",
    )
    if amount is None:
        return no_value(evidence=[form_text, table_text])
    return value(amount, evidence=[form_text, table_text])

@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_2",
    type="money",
    mode="calculated",
    provides="taxable_disability_income",
)
def line_11_taxable_disability_income(context):
    form_text = embedded("If you checked (in Part I):")
    table_intro = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "If you checked box 2, 4, 5, 6, or 9 in Part I, use the following\ntable to complete line 11.",
    )
    box_6_rule = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "the total of $5,000 plus the disability income\nyou reported on your tax return for the\nspouse who was under age 65.",
    )
    box_249_rule = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "the total amount of disability income you\nreported on your tax return.",
    )
    box_5_rule = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "the total amount of disability income you\nreported on your tax return for both you and\nyour spouse.",
    )
    selected = choice(
        context,
        "filing_status_and_age_box",
        label="Schedule R Part I: filing status and age box",
        description="Check only one box in Part I of Schedule R that applies to you.",
        options={
            "1": "Single, Head of household, or Qualifying surviving spouse: You were 65 or older",
            "2": "Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability",
            "3": "Married filing jointly: Both spouses were 65 or older",
            "4": "Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability",
            "5": "Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability",
            "6": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability",
            "7": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability",
            "8": "Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025",
            "9": "Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025",
        },
    )
    if selected in ["2", "9"]:
        own = fact(
            context,
            "taxpayer_disability_income",
            type="money",
            label="Your taxable disability income",
            description="Taxable disability income you reported on your tax return for yourself.",
        )
        if own is None:
            own = dollars(0)
        return value(own, evidence=[form_text, table_intro, box_249_rule])
    if selected == "4":
        who = choice(
            context,
            "schedule_r_spouse_under_65",
            label="Which spouse was under 65 and retired on permanent and total disability?",
            options={"taxpayer": "You", "spouse": "Your spouse"},
        )
        if who == "spouse":
            sp = fact(
                context,
                "spouse_disability_income",
                type="money",
                label="Your spouse's taxable disability income",
                description="Taxable disability income you reported on your joint return for your spouse.",
            )
            return value(sp if sp is not None else dollars(0), evidence=[form_text, table_intro, box_249_rule])
        if who == "taxpayer":
            own = fact(
                context,
                "taxpayer_disability_income",
                type="money",
                label="Your taxable disability income",
                description="Taxable disability income you reported on your tax return for yourself.",
            )
            return value(own if own is not None else dollars(0), evidence=[form_text, table_intro, box_249_rule])
        return no_value(evidence=[form_text, table_intro, box_249_rule])
    if selected == "5":
        own = fact(
            context,
            "taxpayer_disability_income",
            type="money",
            label="Your taxable disability income",
            description="Taxable disability income you reported on your tax return for yourself.",
        )
        sp = fact(
            context,
            "spouse_disability_income",
            type="money",
            label="Your spouse's taxable disability income",
            description="Taxable disability income you reported on your joint return for your spouse.",
        )
        if own is None:
            own = dollars(0)
        if sp is None:
            sp = dollars(0)
        return value(own + sp, evidence=[form_text, table_intro, box_5_rule])
    if selected == "6":
        who = choice(
            context,
            "schedule_r_spouse_under_65",
            label="Which spouse was under 65 and retired on permanent and total disability?",
            options={"taxpayer": "You", "spouse": "Your spouse"},
        )
        if who == "spouse":
            amt = fact(
                context,
                "spouse_disability_income",
                type="money",
                label="Your spouse's taxable disability income",
                description="Taxable disability income you reported on your joint return for your spouse.",
            )
        elif who == "taxpayer":
            amt = fact(
                context,
                "taxpayer_disability_income",
                type="money",
                label="Your taxable disability income",
                description="Taxable disability income you reported on your tax return for yourself.",
            )
        else:
            return no_value(evidence=[form_text, table_intro, box_6_rule])
        if amt is None:
            amt = dollars(0)
        return value(dollars(5000) + amt, evidence=[form_text, table_intro, box_6_rule])
    return no_value(evidence=[form_text, table_intro])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_3",
    type="money",
    mode="calculated",
    provides="base_amount_limited",
)
def line_12_base_amount_limited(context):
    form_text = embedded(
        "If you completed line 11, enter the smaller of line 10 or line 11. All others, enter the amount"
    )
    inst = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "The smaller of these two amounts will be entered on\nline 12.",
    )
    line_10 = field(context, "federal.source_documents.f1040sr.page_2.field_1", type="money")
    line_11 = field(context, "federal.source_documents.f1040sr.page_2.field_2", type="money")
    if line_10 is None:
        return no_value(evidence=[form_text, inst])
    if line_11 is None:
        return value(line_10, evidence=[form_text, inst])
    return value(min(line_10, line_11), evidence=[form_text, inst])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_4",
    type="money",
    mode="user_entry",
)
def line_13a_nontaxable_social_security(context):
    amount = fact(
        context,
        "nontaxable_social_security_railroad_benefits",
        type="money",
        label="Nontaxable social security and tier 1 railroad retirement benefits",
        description="Social security benefits (before Medicare premiums) and tier 1 railroad retirement benefits treated as social security that you (and your spouse if filing jointly) received for 2025 that aren't taxable.",
    )
    form_text = embedded("railroad retirement benefits treated as social security (see instructions)")
    inst = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "Enter any social security benefits (before deduction of Medicare\npremiums) you (and your spouse if filing jointly) received for\n2025 that aren’t taxable.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    return value(amount, evidence=[form_text, inst])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_5",
    type="money",
    mode="user_entry",
)
def line_13b_nontaxable_pensions(context):
    amount = fact(
        context,
        "nontaxable_pensions_annuities_disability_benefits",
        type="money",
        label="Nontaxable veterans' pensions and other excluded pensions, annuities, or disability benefits",
        description="Veterans' pensions (not military disability pensions) and any other pension, annuity, or disability benefit excluded from income under federal law other than the Internal Revenue Code, received for 2025.",
    )
    form_text = embedded("provision of law (see instructions) 13b")
    inst = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "Enter the total of the following types of income that you (and your\nspouse if filing jointly) received for 2025.",
    )
    if amount is None:
        return no_value(evidence=[form_text, inst])
    return value(amount, evidence=[form_text, inst])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_6",
    type="money",
    mode="calculated",
    provides="total_nontaxable_benefits",
)
def line_13c_total_nontaxable_benefits(context):
    line_13a = field(context, "federal.source_documents.f1040sr.page_2.field_4", type="money", blank="zero")
    line_13b = field(context, "federal.source_documents.f1040sr.page_2.field_5", type="money", blank="zero")
    form_text = embedded("13b, enter -0- on line 13c")
    inst = instruction(
        "federal.source_documents.i1040sr.section_0011",
        "Use lines 13a through 13c to figure the\nnontaxable portion.",
    )
    return value(line_13a + line_13b, evidence=[form_text, inst])

@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_7",
    type="money",
    mode="copied",
)
def line_14_adjusted_gross_income(context):
    form_text = embedded("Enter the amount from Form 1040 or 1040-SR,")
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    if agi is None:
        return no_value(evidence=[form_text])
    return value(agi, evidence=[form_text])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_8",
    type="money",
    mode="calculated",
    provides="income_limit_base",
)
def line_15_income_limit_base(context):
    form_text = embedded("If you checked (in Part I):")
    amounts_text = embedded(
        "Box Box Box 1 3, 8 or or 4, 2 9 5, 6, or 7 $10,000 $7,500 $5,000 } 15"
    )
    selected = choice(
        context,
        "filing_status_and_age_box",
        label="Schedule R Part I: filing status and age box",
        description="Check only one box in Part I of Schedule R that applies to you.",
        options={
            "1": "Single, Head of household, or Qualifying surviving spouse: You were 65 or older",
            "2": "Single, Head of household, or Qualifying surviving spouse: You were under 65 and you retired on permanent and total disability",
            "3": "Married filing jointly: Both spouses were 65 or older",
            "4": "Married filing jointly: Both spouses were under 65, but only one spouse retired on permanent and total disability",
            "5": "Married filing jointly: Both spouses were under 65, and both retired on permanent and total disability",
            "6": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and retired on permanent and total disability",
            "7": "Married filing jointly: One spouse was 65 or older, and the other spouse was under 65 and not retired on permanent and total disability",
            "8": "Married filing separately: You were 65 or older and you lived apart from your spouse for all of 2025",
            "9": "Married filing separately: You were under 65, you retired on permanent and total disability, and you lived apart from your spouse for all of 2025",
        },
    )
    if selected in ["1", "2"]:
        return value(dollars(7500), evidence=[form_text, amounts_text])
    if selected in ["3", "4", "5", "6", "7"]:
        return value(dollars(10000), evidence=[form_text, amounts_text])
    if selected in ["8", "9"]:
        return value(dollars(5000), evidence=[form_text, amounts_text])
    return no_value(evidence=[form_text, amounts_text])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_9",
    type="money",
    mode="calculated",
    provides="excess_adjusted_gross_income",
)
def line_16_excess_adjusted_gross_income(context):
    form_text = embedded("Subtract line 15 from line 14. If zero or less, enter")
    line_14 = field(context, "federal.source_documents.f1040sr.page_2.field_7", type="money")
    line_15 = field(context, "federal.source_documents.f1040sr.page_2.field_8", type="money")
    if line_14 is None or line_15 is None:
        return no_value(evidence=[form_text])
    return value(max(line_14 - line_15, dollars(0)), evidence=[form_text])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_10",
    type="money",
    mode="calculated",
    provides="half_excess_adjusted_gross_income",
)
def line_17_half_excess_agi(context):
    form_text = embedded("Enter one-half of line 16 .")
    extra = embedded(
        "Box Box Box 1 3, 8 or or 4, 2 9 5, 6, or 7 $10,000 $7,500 $5,000 } 15"
    )
    line_16 = field(context, "federal.source_documents.f1040sr.page_2.field_9", type="money")
    if line_16 is None:
        return no_value(evidence=[form_text, extra])
    return value(round_cents(line_16 / 2), evidence=[form_text, extra])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_11",
    type="money",
    mode="calculated",
    provides="total_nontaxable_benefits_and_half_excess_agi",
)
def line_18_nontaxable_plus_half_excess(context):
    form_text = embedded("Add lines 13c and 17")
    line_13c = field(context, "federal.source_documents.f1040sr.page_2.field_6", type="money", blank="zero")
    line_17 = field(context, "federal.source_documents.f1040sr.page_2.field_10", type="money", blank="zero")
    return value(line_13c + line_17, evidence=[form_text])

@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_12",
    type="money",
    mode="calculated",
    provides="net_credit_base",
)
def net_credit_base_line_19(context):
    cit_1 = embedded(
        "Subtract line 18 from line 12. If zero or less, stop; you can’t take the credit. Otherwise, go\nto line 20"
    )
    cit_2 = embedded("19")
    line_12 = field(
        context,
        "federal.source_documents.f1040sr.page_2.field_3",
        type="money",
    )
    line_18 = field(
        context,
        "federal.source_documents.f1040sr.page_2.field_11",
        type="money",
    )
    if line_12 is None or line_18 is None:
        return no_value(evidence=[cit_1, cit_2])
    if line_12 <= line_18:
        return no_value(evidence=[cit_1, cit_2])
    return value(line_12 - line_18, evidence=[cit_1, cit_2])


@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_13",
    type="money",
    mode="calculated",
    provides="tentative_credit_for_elderly_or_disabled",
)
def tentative_credit_for_elderly_or_disabled_line_20(context):
    cit_1 = embedded("Multiply line 19 by 15% (0.15)")
    cit_2 = embedded("20")
    line_19 = field(
        context,
        "federal.source_documents.f1040sr.page_2.field_12",
        type="money",
    )
    if line_19 is None:
        return no_value(evidence=[cit_1, cit_2])
    return value(round_cents(line_19 * 0.15), evidence=[cit_1, cit_2])

@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_14",
    type="money",
    mode="calculated",
    provides="tax_liability_limit_elderly_or_disabled",
)
def tax_liability_limit_line_21(context):
    form_text = embedded("Tax liability limit. Enter the amount from the Credit Limit Worksheet in the instructions")
    ws_1 = instruction(
        "federal.source_documents.i1040sr.section_0012",
        "1. Enter the amount from Form 1040 or 1040-SR, line 18",
    )
    ws_2 = instruction(
        "federal.source_documents.i1040sr.section_0012",
        "2. Enter the amount from Schedule 3 (Form 1040), lines 1, 2, and 6l",
    )
    ws_3 = instruction(
        "federal.source_documents.i1040sr.section_0012",
        "Subtract line 2 from line 1. Enter this amount on Schedule R (Form 1040), line 21. If\nzero or less, stop; you can’t take this credit",
    )
    line_19 = field(context, "federal.source_documents.f1040sr.page_2.field_12", type="money")
    if line_19 is None:
        return no_value(evidence=[form_text, ws_1, ws_3])
    line_1 = semantic_value(context, "tax_before_credits", type="money")
    if line_1 is None:
        return no_value(evidence=[form_text, ws_1, ws_3])
    ftc = semantic_value(context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero")
    care = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    adj = semantic_value(context, "negative_form_8978_adjustment_credit", type="money", blank="zero")
    line_2 = ftc + care + adj
    line_3 = line_1 - line_2
    if line_3 <= dollars(0):
        return no_value(evidence=[form_text, ws_1, ws_2, ws_3])
    return value(line_3, evidence=[form_text, ws_1, ws_2, ws_3])

@field_rule(
    target="federal.source_documents.f1040sr.page_2.field_15",
    type="money",
    mode="calculated",
    provides="credit_for_elderly_or_disabled",
)
def credit_for_elderly_or_disabled_line_22(context):
    cit_1 = embedded(
        "Credit for the elderly or the disabled. Enter the smaller of line 20 or line 21. Also enter\nthis amount on Schedule 3 (Form 1040), line 6d"
    )
    cit_2 = embedded("22")
    line_20 = field(
        context,
        "federal.source_documents.f1040sr.page_2.field_13",
        type="money",
    )
    line_21 = field(
        context,
        "federal.source_documents.f1040sr.page_2.field_14",
        type="money",
    )
    if line_20 is None or line_21 is None:
        return no_value(evidence=[cit_1, cit_2])
    return value(min(line_20, line_21), evidence=[cit_1, cit_2])
