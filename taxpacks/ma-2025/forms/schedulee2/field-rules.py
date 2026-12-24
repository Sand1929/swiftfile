@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_1", type="text", mode="copied")
def schedule_e_2_taxpayer_name(context):
    name = fact(context, "taxpayer_name", type="text", label="Name of taxpayer")
    return value(name, evidence=[embedded("Name")])

@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_2", type="text", mode="copied")
def schedule_e_2_taxpayer_ssn(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Taxpayer's Social Security number")
    return value(ssn, evidence=[embedded("Social Security number")])

@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_3", type="text", mode="user_entry")
def schedule_e_2_entity_name(context):
    entity = fact(context, "schedulee2_entity_name", type="text", label="Name of entity")
    return value(entity, evidence=[embedded("Name of entity")])

@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_4", type="text", mode="user_entry")
def schedule_e_2_entity_ein(context):
    ein = fact(context, "entity_ein", type="text", label="Federal Identification number")
    return value(ein, evidence=[embedded("Federal Identification number")])

@field_rule(target='ma.source_documents.2025_schedule_e_2.page_1.field_5', type='choice', mode='choice')
def schedule_e_2_entity_type_s_corporation(context):
    entity_type = choice(context, 'schedulee2_entity_type', label='Entity type', description='Select whether this Schedule E-2 entity is an S corporation or a partnership.', options={'s_corporation': 'S corporations', 'partnership': 'Partnership'})
    ev = [embedded('Fill in one only:'), embedded('● S corporations')]
    if entity_type == 's_corporation':
        return value('s_corporation', evidence=[embedded('Fill in one only:'), embedded('● S corporations')])
    return no_value(evidence=[embedded('Fill in one only:'), embedded('● S corporations')])

@field_rule(target='ma.source_documents.2025_schedule_e_2.page_1.field_6', type='choice', mode='choice')
def schedule_e_2_entity_type_partnership(context):
    entity_type = choice(context, 'schedulee2_entity_type', label='Entity type', description='Select whether this Schedule E-2 entity is an S corporation or a partnership.', options={'s_corporation': 'S corporations', 'partnership': 'Partnership'})
    ev = [embedded('Fill in one only:'), embedded('● Partnership')]
    if entity_type == 'partnership':
        return value('partnership', evidence=[embedded('Fill in one only:'), embedded('● Partnership')])
    return no_value(evidence=[embedded('Fill in one only:'), embedded('● Partnership')])

@field_rule(target='ma.source_documents.2025_schedule_e_2.page_1.field_7', type='money', mode='user_entry')
def schedule_e_2_pte_excise_credit_claimed(context):
    credit = fact(context, 'schedulee2_pte_excise_credit_claimed', type='money', label='90% refundable PTE Excise Credit claimed from Massachusetts K-1', description='Amount of 90% refundable PTE Excise Credit claimed from Schedule SK-1, line 32e or Schedule 3K-1, line 41e issued by this entity.')
    return value(credit, evidence=[embedded('Enter amount of 90% refundable PTE Excise Credit claimed from the Massachusetts K-1 issued by this entity (see Schedule E instructions):'), instruction('ma.source_documents.2025_schedule_e.section_0008', 'The specific amount of PTE Excise Credit issued (if any)\nmust be reported on each separate Schedule E-2 that is filed by the tax-\npayer for each individual entity.')])

@field_rule(target='ma.source_documents.2025_schedule_e_2.page_1.field_8', type='money', mode='user_entry')
def schedule_e_2_passive_loss_allowed(context):
    loss = fact(context, 'passive_loss_allowed', type='money', label='Passive loss allowed', description='Passive loss allowed for this entity, entered as a positive amount.')
    return value(loss, evidence=[embedded('Passive loss allowed. (Enter as positive amount.)')])

@field_rule(target='ma.source_documents.2025_schedule_e_2.page_1.field_9', type='money', mode='user_entry')
def schedule_e_2_passive_income(context):
    income = fact(context, 'passive_income', type='money', label='Passive income (from U.S. Schedule K-1)')
    return value(income, evidence=[embedded('Passive income (from U.S. Schedule K-1)')])

@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_10", type="money", mode="user_entry")
def schedule_e_2_nonpassive_loss(context):
    loss = fact(
        context,
        "nonpassive_loss",
        type="money",
        label="Non-passive loss from U.S. Schedule K-1",
    )
    return value(loss, evidence=[embedded("Non-passive loss (from U.S. Schedule K-1). (Enter as positive amount.)")])

@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_11", type="money", mode="user_entry")
def schedule_e_2_section_179_expense_deduction(context):
    deduction = fact(
        context,
        "section_179_expense_deduction",
        type="money",
        label="Section 179 expense deduction from US Form 4562",
    )
    return value(
        deduction,
        evidence=[embedded("Section 179 expense deduction (from US Form 4562). (Enter as positive amount.)")],
    )

@field_rule(target="ma.source_documents.2025_schedule_e_2.page_1.field_12", type="money", mode="user_entry")
def schedule_e_2_nonpassive_income(context):
    income = fact(
        context,
        "nonpassive_income",
        type="money",
        label="Non-passive income from U.S. Schedule K-1",
    )
    return value(income, evidence=[embedded("Non-passive income (from U.S. Schedule K-1)")])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_13",
    type="money",
    mode="calculated",
    provides="combined_passive_and_nonpassive_income",
)
def schedule_e_2_combined_passive_and_nonpassive_income(context):
    line_2 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_9",
        type="money",
    )
    line_5 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_12",
        type="money",
    )
    source = embedded("Combine lines 2 and 5")
    if line_2 is None and line_5 is None:
        return no_value(evidence=[source])
    amount_2 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_9",
        type="money",
        blank="zero",
    )
    amount_5 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_12",
        type="money",
        blank="zero",
    )
    return value(amount_2 + amount_5, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_14",
    type="boolean",
    mode="calculated",
    provides="combined_losses_and_deductions_is_loss",
)
def schedule_e_2_combined_losses_and_deductions_is_loss(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_8",
        type="money",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_10",
        type="money",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_11",
        type="money",
    )
    source = embedded("Fill in oval if showing a loss")
    if line_1 is None and line_3 is None and line_4 is None:
        return value(False, evidence=[source])
    amount_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_8",
        type="money",
        blank="zero",
    )
    amount_3 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_10",
        type="money",
        blank="zero",
    )
    amount_4 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_11",
        type="money",
        blank="zero",
    )
    if amount_1 + amount_3 + amount_4 > 0:
        return value(True, evidence=[source])
    return value(False, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_15",
    type="money",
    mode="calculated",
    provides="combined_losses_and_deductions",
)
def schedule_e_2_combined_losses_and_deductions(context):
    line_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_8",
        type="money",
    )
    line_3 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_10",
        type="money",
    )
    line_4 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_11",
        type="money",
    )
    source = embedded("7 Combine lines 1, 3 and 4.")
    if line_1 is None and line_3 is None and line_4 is None:
        return no_value(evidence=[source])
    amount_1 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_8",
        type="money",
        blank="zero",
    )
    amount_3 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_10",
        type="money",
        blank="zero",
    )
    amount_4 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_11",
        type="money",
        blank="zero",
    )
    return value(amount_1 + amount_3 + amount_4, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_16",
    type="boolean",
    mode="calculated",
    provides="partnership_or_s_corp_income_or_loss_is_loss",
)
def schedule_e_2_partnership_or_s_corp_income_or_loss_is_loss(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_13",
        type="money",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_15",
        type="money",
    )
    source = embedded("Fill in oval if showing a loss")
    if line_6 is None and line_7 is None:
        return value(False, evidence=[source])
    amount_6 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_13",
        type="money",
        blank="zero",
    )
    amount_7 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_15",
        type="money",
        blank="zero",
    )
    if amount_6 - amount_7 < 0:
        return value(True, evidence=[source])
    return value(False, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_17",
    type="money",
    mode="calculated",
    provides="partnership_or_s_corp_income_or_loss",
)
def schedule_e_2_partnership_or_s_corp_income_or_loss(context):
    line_6 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_13",
        type="money",
    )
    line_7 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_15",
        type="money",
    )
    source = embedded(
        "8 Partnership or S corporation income or (loss). Combine lines 6 and 7. (Enter loss as negative amount.)."
    )
    if line_6 is None and line_7 is None:
        return no_value(evidence=[source])
    amount_6 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_13",
        type="money",
        blank="zero",
    )
    amount_7 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_15",
        type="money",
        blank="zero",
    )
    return value(amount_6 - amount_7, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_18",
    type="money",
    mode="user_entry",
)
def schedule_e_2_interest_other_than_ma_banks_and_dividends_included_in_line_8(context):
    interest_and_dividends = fact(
        context,
        "interest_other_than_ma_banks_and_dividends_included_in_line_8",
        type="money",
        label="Interest (other than from Massachusetts banks) and dividends if included in line 8",
    )
    return value(
        interest_and_dividends,
        evidence=[
            embedded("9 Interest (other than from Massachusetts banks) and dividends if included in line 8."),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_19",
    type="money",
    mode="user_entry",
)
def schedule_e_2_interest_from_ma_banks_included_in_line_8(context):
    interest = fact(
        context,
        "interest_from_ma_banks_included_in_line_8",
        type="money",
        label="Interest from Massachusetts banks if included in line 8",
    )
    return value(
        interest,
        evidence=[
            embedded("10 Interest from Massachusetts banks if included in line 8."),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_20",
    type="boolean",
    mode="calculated",
    provides="schedule_e_2_total_partnership_and_s_corp_income_or_loss_is_loss",
)
def schedule_e_2_total_partnership_and_s_corp_income_or_loss_is_loss(context):
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_17",
        type="money",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_18",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_19",
        type="money",
    )
    source = embedded("Fill in oval if showing a loss")
    if line_8 is None and line_9 is None and line_10 is None:
        return value(False, evidence=[source])
    amount_8 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_17",
        type="money",
        blank="zero",
    )
    amount_9 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_18",
        type="money",
        blank="zero",
    )
    amount_10 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_19",
        type="money",
        blank="zero",
    )
    if amount_8 - (amount_9 + amount_10) < 0:
        return value(True, evidence=[source])
    return value(False, evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_21",
    type="money",
    mode="calculated",
    provides="schedule_e_2_total_partnership_and_s_corp_income_or_loss",
)
def schedule_e_2_total_partnership_and_s_corp_income_or_loss(context):
    line_8 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_17",
        type="money",
    )
    line_9 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_18",
        type="money",
    )
    line_10 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_19",
        type="money",
    )
    source = embedded(
        "Line 11. Total partnership and S corporation income or (loss). Subtract the total of lines 9 and 10 from line 8. (Enter loss as negative amount.)"
    )
    if line_8 is None and line_9 is None and line_10 is None:
        return no_value(evidence=[source])
    amount_8 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_17",
        type="money",
        blank="zero",
    )
    amount_9 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_18",
        type="money",
        blank="zero",
    )
    amount_10 = field(
        context,
        "ma.source_documents.2025_schedule_e_2.page_1.field_19",
        type="money",
        blank="zero",
    )
    return value(amount_8 - (amount_9 + amount_10), evidence=[source])

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_22",
    type="boolean",
    mode="user_entry",
)
def schedule_e_2_has_prior_year_unallowed_loss_or_unreimbursed_expenses(context):
    unallowed = fact(
        context,
        "has_prior_year_unallowed_loss_or_unreimbursed_expenses",
        type="boolean",
        label="Reporting prior year unallowed loss or unreimbursed partnership expenses",
    )
    return value(
        unallowed,
        evidence=[
            embedded(
                "Line 12. Fill in if reporting any loss not allowed in a prior year due to the at-risk, or basis limitations; a prior year unallowed loss from a passive activity (if that loss was not reported on US Form 8582) or unreimbursed partnership expenses."
            ),
        ],
    )

@field_rule(
    target="ma.source_documents.2025_schedule_e_2.page_1.field_23",
    type="boolean",
    mode="user_entry",
)
def schedule_e_2_investment_not_at_risk(context):
    not_at_risk = fact(
        context,
        "investment_not_at_risk",
        type="boolean",
        label="Any amount of investment not at risk",
    )
    return value(
        not_at_risk,
        evidence=[
            embedded("13 Fill in if any amount of this investment not at risk..."),
        ],
    )
