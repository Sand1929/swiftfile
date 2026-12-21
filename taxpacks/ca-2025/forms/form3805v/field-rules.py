@field_rule(target="ca.source_documents.2025_3805v.page_1.field_1", type="text", mode="user_entry")
def names_as_shown_on_tax_return(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Names as shown on tax return",
        description="Names as shown on tax return",
    )
    if name is None:
        return no_value(evidence=[embedded("Names as shown on tax return")])
    return value(name, evidence=[embedded("Names as shown on tax return")])

@field_rule(target="ca.source_documents.2025_3805v.page_1.field_2", type="text", mode="user_entry")
def ssn_or_itin(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="SSN or ITIN",
        description="Your SSN or ITIN",
    )
    if tin is None:
        return no_value(evidence=[embedded("SSN or ITIN")])
    return value(tin, evidence=[embedded("SSN or ITIN")])

@field_rule(target="ca.source_documents.2025_3805v.page_1.field_3", type="text", mode="user_entry")
def fein(context):
    fein_val = fact(
        context,
        "taxpayer_fein",
        type="text",
        label="FEIN",
        description="Federal Employer Identification Number",
    )
    if fein_val is None:
        return no_value(evidence=[embedded("FEIN")])
    return value(fein_val, evidence=[embedded("FEIN")])

@field_rule(target="ca.source_documents.2025_3805v.page_1.field_4", type="money", mode="copied")
def adjusted_gross_income(context):
    agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
    evidence_source = embedded("Adjusted gross income from 2025 Form 540, line 17. If negative, use brackets. Estates and Trusts, begin on line 3")
    if agi is None:
        return no_value(evidence=[evidence_source])
    return value(agi, evidence=[evidence_source])

@field_rule(target="ca.source_documents.2025_3805v.page_1.field_5", type="money", mode="copied")
def itemized_or_standard_deductions(context):
    ded_amt = semantic_value(context, "deductions", type="money")
    evidence_source = embedded("Itemized deductions or standard deduction from 2025 Form 540, line 18")
    if ded_amt is None:
        return no_value(evidence=[evidence_source])
    return value(ded_amt, evidence=[evidence_source])

@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_6",
    type="money",
    mode="calculated",
    provides="combined_income_and_deductions",
)
def combined_income_and_deductions(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency in ("nonresident", "part_year_resident"):
        return no_value(
            evidence=[
                embedded(
                    "Section A — California Residents Only (Nonresidents and Part-Year Residents Only, go to Section B.)"
                ),
                instruction(
                    "ca.source_documents.2025_3805v_instructions.section_0004",
                    "Do not complete Part I, Section A.",
                ),
            ]
        )
    line_1 = field(context, "ca.source_documents.2025_3805v.page_1.field_4", type="money")
    form_source = embedded(
        "a Combine line 1 and line 2. (Estates and Trusts, enter taxable income, see instructions.) If negative, use brackets."
    )
    positive_source = embedded(
        "If positive, enter 0 here and on line 25. Do not complete the rest of Section A. You do not have a current year NOL."
    )
    if line_1 is not None:
        line_2 = field(
            context, "ca.source_documents.2025_3805v.page_1.field_5", type="money", blank="zero"
        )
        combined = line_1 - line_2
        if combined > dollars(0):
            return value(dollars(0), evidence=[form_source, positive_source])
        return value(combined, evidence=[form_source])
    estate_or_trust_source = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 3a – Estates or trusts, enter the amount from your 2025 Form 541, line 20a or Form 109, line 9.",
    )
    estate_or_trust_income = fact(
        context,
        "estate_or_trust_taxable_income",
        type="money",
        label="Estate or trust taxable income (2025 Form 541, line 20a or Form 109, line 9)",
        description="Taxable income from 2025 Form 541, line 20a or Form 109, line 9 for estates and trusts",
    )
    if estate_or_trust_income is None:
        return no_value(evidence=[form_source, estate_or_trust_source])
    result = min(estate_or_trust_income, dollars(0))
    return value(result, evidence=[form_source, positive_source, estate_or_trust_source])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_7",
    type="money",
    mode="user_entry",
)
def declared_disaster_loss_included(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_1.field_6", type="money")
    if line_3a is None or line_3a >= dollars(0):
        return no_value(
            evidence=[
                embedded(
                    "If positive, enter 0 here and on line 25. Do not complete the rest of Section A. You do not have a current year NOL."
                )
            ]
        )
    disaster_loss = fact(
        context,
        "declared_disaster_loss_included",
        type="money",
        label="2025 declared disaster loss included in line 3a",
        description="2025 declared disaster loss included in line 3a, entered as a positive number",
    )
    source = embedded("b 2025 declared disaster loss included in line 3a. Enter as a positive number")
    if disaster_loss is None:
        return no_value(evidence=[source])
    return value(disaster_loss, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_8",
    type="money",
    mode="calculated",
    provides="combined_income_and_disaster_loss",
)
def combined_income_and_disaster_loss(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_1.field_6", type="money")
    if line_3a is None or line_3a >= dollars(0):
        return no_value(
            evidence=[
                embedded(
                    "If positive, enter 0 here and on line 25. Do not complete the rest of Section A. You do not have a current year NOL."
                )
            ]
        )
    line_3b = field(
        context, "ca.source_documents.2025_3805v.page_1.field_7", type="money", blank="zero"
    )
    source = embedded("Combine line 3a and line 3b. If negative, use brackets and continue to line 4.")
    return value(line_3a + line_3b, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_9",
    type="money",
    mode="user_entry",
)
def nonbusiness_capital_losses(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(
            evidence=[
                embedded(
                    "Combine line 3a and line 3b. If negative, use brackets and continue to line 4."
                )
            ]
        )
    losses = fact(
        context,
        "nonbusiness_capital_losses",
        type="money",
        label="Nonbusiness capital losses",
        description="Nonbusiness capital losses entered as a positive number",
    )
    source = embedded("Nonbusiness capital losses")
    if losses is None:
        return no_value(evidence=[source])
    return value(losses, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_10",
    type="money",
    mode="user_entry",
)
def nonbusiness_capital_gains(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(
            evidence=[
                embedded(
                    "Combine line 3a and line 3b. If negative, use brackets and continue to line 4."
                )
            ]
        )
    gains = fact(
        context,
        "nonbusiness_capital_gains",
        type="money",
        label="Nonbusiness capital gains",
        description="Nonbusiness capital gains entered as a positive number",
    )
    source = embedded("Nonbusiness capital gains")
    if gains is None:
        return no_value(evidence=[source])
    return value(gains, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_11",
    type="money",
    mode="calculated",
    provides="excess_nonbusiness_capital_losses",
)
def section_a_excess_nonbusiness_capital_losses(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 6. If line 4 is more than line 5, enter the difference; otherwise, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_10",
        type="money",
        blank="zero",
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_12",
    type="money",
    mode="calculated",
    provides="excess_nonbusiness_capital_gains",
)
def section_a_excess_nonbusiness_capital_gains(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 7. If line 4 is less than line 5, enter the difference; otherwise, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_10",
        type="money",
        blank="zero",
    )
    if line_4 < line_5:
        return value(line_5 - line_4, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_13",
    type="money",
    mode="user_entry",
)
def section_a_nonbusiness_deductions(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded("Line 8. Nonbusiness deductions. See instructions.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 8 – Enter deductions that are not related to a trade or business and are not related to your employment (such as\ntaxes, medical expenses, alimony, charitable contributions, and your contributions to individual retirement plans). If\nyou do not itemize your deductions, your nonbusiness deductions include the standard deduction. A casualty loss is\nconsidered a “business expense” regardless of whether it is connected with a trade or business; do not include it as a\nnonbusiness deduction.",
    )
    deductions = fact(
        context,
        "nonbusiness_deductions",
        type="money",
        label="Nonbusiness deductions",
        description="Deductions not related to a trade or business or employment (including the standard deduction if you do not itemize, and excluding casualty losses).",
    )
    if deductions is None:
        line_2_ded = field(context, "ca.source_documents.2025_3805v.page_1.field_5", type="money")
        itemized_ca = semantic_value(context, "itemized_deductions_after_agi_limitation", type="money")
        if line_2_ded is not None and line_2_ded > dollars(0) and (
            itemized_ca is None or itemized_ca < line_2_ded
        ):
            return value(line_2_ded, evidence=[form_ev, instr_ev])
        return no_value(evidence=[form_ev, instr_ev])
    return value(deductions, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_14",
    type="money",
    mode="user_entry",
)
def section_a_nonbusiness_income_other_than_capital_gains(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 9. Nonbusiness income other than capital gains. See instructions."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 9 – Enter income that is not related to a trade or business (such as dividends, pensions, annuities, income from\nan endowment, or interest earned on investments).",
    )
    income = fact(
        context,
        "nonbusiness_income_other_than_capital_gains",
        type="money",
        label="Nonbusiness income other than capital gains",
        description="Income not related to a trade or business, such as dividends, pensions, annuities, income from an endowment, or interest earned on investments.",
    )
    if income is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(income, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_15",
    type="money",
    mode="calculated",
    provides="total_nonbusiness_capital_gains_and_other_income",
)
def section_a_total_nonbusiness_capital_gains_and_other_income(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded("Line 10. Add line 7 and line 9.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_7 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_12",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_14",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_9, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_16",
    type="money",
    mode="calculated",
    provides="excess_nonbusiness_deductions",
)
def section_a_excess_nonbusiness_deductions(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 11. If line 8 is more than line 10, enter the difference; otherwise, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 11 and Line 12 – You may subtract nonbusiness deductions only from nonbusiness income, including any\nnonbusiness capital gains that remain after deducting nonbusiness capital losses. If your nonbusiness deductions are\nlarger than your nonbusiness income, you may not deduct the excess.",
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_15",
        type="money",
        blank="zero",
    )
    if line_8 > line_10:
        return value(line_8 - line_10, evidence=[form_ev, instr_ev])
    return value(dollars(0), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_17",
    type="money",
    mode="calculated",
    provides="excess_nonbusiness_income",
)
def section_a_excess_nonbusiness_income(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 12. If line 8 is less than line 10, enter the difference; otherwise, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 11 and Line 12 – You may subtract nonbusiness deductions only from nonbusiness income, including any\nnonbusiness capital gains that remain after deducting nonbusiness capital losses. If your nonbusiness deductions are\nlarger than your nonbusiness income, you may not deduct the excess.",
    )
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_13",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_15",
        type="money",
        blank="zero",
    )
    if line_8 < line_10:
        return value(line_10 - line_8, evidence=[form_ev, instr_ev])
    return value(dollars(0), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_18",
    type="money",
    mode="user_entry",
)
def section_a_business_capital_losses(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded("Line 13. Business capital losses.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    losses = fact(
        context,
        "business_capital_losses",
        type="money",
        label="Business capital losses",
        description="Business capital losses (enter as a positive number).",
    )
    if losses is None:
        return no_value(evidence=[form_ev])
    return value(losses, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_19",
    type="money",
    mode="user_entry",
)
def section_a_business_capital_gains(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded("Line 14. Business capital gains.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    gains = fact(
        context,
        "business_capital_gains",
        type="money",
        label="Business capital gains",
        description="Business capital gains (enter as a positive number).",
    )
    if gains is None:
        return no_value(evidence=[form_ev])
    return value(gains, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_20",
    type="money",
    mode="calculated",
    provides="total_business_capital_gains_and_excess_nonbusiness_income",
)
def section_a_total_business_capital_gains_and_excess_nonbusiness_income(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded("Line 15. Add line 12 and line 14.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_12 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_17",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_19",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_14, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_21",
    type="money",
    mode="calculated",
    provides="excess_business_capital_losses",
)
def section_a_excess_business_capital_losses(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the"
    )
    form_ev = embedded(
        "Line 16. If line 13 is more than line 15, enter the difference; otherwise, enter 0. See instructions."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 16 – You may deduct business capital losses only up to the total of business capital gains and any nonbusiness\ncapital gains that remain after deducting nonbusiness capital losses and other nonbusiness deductions.",
    )
    line_13 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_20",
        type="money",
        blank="zero",
    )
    if line_13 > line_15:
        return value(line_13 - line_15, evidence=[form_ev, instr_ev])
    return value(dollars(0), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_22",
    type="money",
    mode="calculated",
    provides="total_excess_capital_losses",
)
def section_a_total_excess_capital_losses(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the"
    )
    form_ev = embedded("Line 17. Add line 6 and line 16.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_6 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_21",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_16, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_23",
    type="money",
    mode="calculated",
    provides="section_a_schedule_d_net_capital_loss",
)
def section_a_schedule_d_net_capital_loss(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the"
    )
    form_ev = embedded(
        "Line 18. Enter the loss, if any, from Schedule D (540), line 8. Estates and Trusts, enter the loss, if any, from Schedule D (541), line 9, column (c). If you do not have a loss on that line, skip line 18 through line 21 and enter on line 22 the amount from line 17."
    )
    positive_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers. See instructions."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    net_gain_or_loss = semantic_value(
        context, "capital_gain_loss.net_gain_or_loss", type="money"
    )
    if net_gain_or_loss is not None:
        if net_gain_or_loss < dollars(0):
            return value(abs(net_gain_or_loss), evidence=[form_ev, positive_ev])
        return no_value(evidence=[form_ev])
    line_1 = field(context, "ca.source_documents.2025_3805v.page_1.field_4", type="money")
    is_estate_or_trust = line_1 is None
    has_federal_capital_loss = False
    if not is_estate_or_trust:
        fed_cap_gain_loss = fact(
            context,
            "capital_gain_or_loss_federal",
            type="money",
            label="Federal capital gain or (loss) (federal Form 1040, line 7)",
            description="Capital gain or (loss) from federal Form 1040, line 7 (Schedule CA (540), Part I, Section A, line 7a, column A)",
        )
        if fed_cap_gain_loss is not None and fed_cap_gain_loss < dollars(0):
            has_federal_capital_loss = True
    if is_estate_or_trust or has_federal_capital_loss:
        external_net_loss = fact(
            context,
            "external_schedule_d_net_capital_loss",
            type="money",
            label="Net capital loss before limitation (federal Schedule D (Form 1040), line 16 or Schedule D (541), line 9, column (c))",
            description="Net capital loss before the $3,000/$1,500 limitation from federal Schedule D (Form 1040), line 16 when Schedule D (540) is not filed, or from California Schedule D (541), line 9, column (c) for estates and trusts",
        )
        if external_net_loss is not None and external_net_loss != dollars(0):
            return value(abs(external_net_loss), evidence=[form_ev, positive_ev])
    return no_value(evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_24",
    type="money",
    mode="calculated",
    provides="section_a_schedule_d_allowable_capital_loss",
)
def section_a_schedule_d_allowable_capital_loss(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the"
    )
    skip_18_ev = embedded(
        "If you do not have a loss on that line, skip line 18\nthrough line 21 and enter on line 22 the amount from line 17"
    )
    form_ev = embedded(
        "Line 19. Enter the loss, if any, from Schedule D (540), line 9. Estates and Trusts, enter the loss, if any, from Schedule D (541), line 10. Enter as a positive number."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(context, "ca.source_documents.2025_3805v.page_1.field_23", type="money")
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    allowable_loss = semantic_value(
        context, "capital_gain_loss.allowable_loss", type="money"
    )
    if allowable_loss is not None:
        return value(abs(allowable_loss), evidence=[form_ev])
    line_1 = field(context, "ca.source_documents.2025_3805v.page_1.field_4", type="money")
    if line_1 is not None:
        fed_cap_gain_loss = fact(
            context,
            "capital_gain_or_loss_federal",
            type="money",
            label="Federal capital gain or (loss) (federal Form 1040, line 7)",
            description="Capital gain or (loss) from federal Form 1040, line 7 (Schedule CA (540), Part I, Section A, line 7a, column A)",
        )
        if fed_cap_gain_loss is not None and fed_cap_gain_loss < dollars(0):
            return value(abs(fed_cap_gain_loss), evidence=[form_ev])
    external_allowable_loss = fact(
        context,
        "external_schedule_d_allowable_capital_loss",
        type="money",
        label="Allowable capital loss (Schedule D (541), line 10 or federal Schedule D (Form 1040), line 21)",
        description="Allowable capital loss from California Schedule D (541), line 10 for estates and trusts, or from federal Schedule D (Form 1040), line 21",
    )
    if external_allowable_loss is not None and external_allowable_loss != dollars(0):
        return value(abs(external_allowable_loss), evidence=[form_ev])
    return no_value(evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_25",
    type="money",
    mode="calculated",
    provides="excess_capital_loss_over_limitation",
)
def section_a_excess_capital_loss_over_limitation(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the"
    )
    skip_18_ev = embedded(
        "If you do not have a loss on that line, skip line 18\nthrough line 21 and enter on line 22 the amount from line 17"
    )
    form_ev = embedded(
        "Line 20. If line 18 is more than line 19, enter the difference; otherwise, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(context, "ca.source_documents.2025_3805v.page_1.field_23", type="money")
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_24",
        type="money",
        blank="zero",
    )
    if line_18 > line_19:
        return value(line_18 - line_19, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_26",
    type="money",
    mode="calculated",
    provides="excess_capital_loss_limitation_over_loss",
)
def section_a_excess_capital_loss_limitation_over_loss(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_3c_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    skip_18_ev = embedded(
        "Line 18. Enter the loss, if any, from Schedule D (540), line 8. Estates and Trusts, enter the loss, if any, from Schedule D (541), line 9, column (c). If you do not have a loss on that line, skip line 18 through line 21 and enter on line 22 the amount from line 17."
    )
    form_ev = embedded(
        "Line 21. If line 19 is more than line 18, enter the difference; otherwise, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_1.field_23", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_24",
        type="money",
        blank="zero",
    )
    if line_19 > line_18:
        return value(line_19 - line_18, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_27",
    type="money",
    mode="calculated",
    provides="net_capital_loss_adjustment",
)
def section_a_net_capital_loss_adjustment(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 22. Subtract line 20 from line 17. If zero or less, enter 0."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_17 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_25",
        type="money",
        blank="zero",
    )
    return value(max(line_17 - line_20, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_28",
    type="money",
    mode="user_entry",
)
def section_a_prior_year_nol_and_disaster_loss_carryovers(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 23. N O L and disaster loss carryovers from prior years. See instructions."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 23 – Enter the amount of your prior year NOL and disaster loss carryover from your 2024 form FTB 3805V, Part\nIII, line 5 and line 6.",
    )
    carryovers = fact(
        context,
        "prior_year_nol_and_disaster_loss_carryovers",
        type="money",
        label="NOL and disaster loss carryovers from prior years",
        description="Prior year NOL and disaster loss carryover from your 2024 form FTB 3805V, Part III, line 5 and line 6.",
    )
    if carryovers is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryovers, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_29",
    type="money",
    mode="calculated",
    provides="total_nol_adjustments",
)
def section_a_total_nol_adjustments(context):
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded("Line 24. Add lines 11, 21, 22, and 23.")
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_11 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_16",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_28",
        type="money",
        blank="zero",
    )
    return value(line_11 + line_21 + line_22 + line_23, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_1.field_30",
    type="money",
    mode="calculated",
    provides="current_year_nol",
)
def section_a_current_year_nol(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_1.field_6", type="money")
    line_3a_ev = embedded(
        "Line 3a. Combine line 1 and line 2. (Estates and Trusts, enter taxable income, see instructions.) If negative, use brackets. If positive, enter 0 here and on line 25. Do not complete the rest of Section A. You do not have a current year N O L. Complete Part II and Part III if you have a carryover from prior years."
    )
    line_3c_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4. If zero or more, do not complete the rest of Part I. Enter the amount from line 3b, if any, in Part III, line 3, column (d) and complete Part II and Part III as instructed."
    )
    form_ev = embedded(
        "Line 25. Current Year N O L. Combine line 3c and line 24. If more than zero, enter 0. You do not have a current year N O L to carryover. See instructions."
    )
    if line_3a is None:
        return no_value(evidence=[line_3a_ev, form_ev])
    if line_3a >= dollars(0):
        return value(dollars(0), evidence=[line_3a_ev, form_ev])
    line_3c = field(context, "ca.source_documents.2025_3805v.page_1.field_8", type="money")
    if line_3c is None or line_3c >= dollars(0):
        return value(dollars(0), evidence=[line_3c_ev, form_ev])
    line_24 = field(
        context,
        "ca.source_documents.2025_3805v.page_1.field_29",
        type="money",
        blank="zero",
    )
    return value(min(line_3c + line_24, dollars(0)), evidence=[form_ev])

@field_rule(target="ca.source_documents.2025_3805v.page_2.field_1", type="money", mode="copied")
def section_b_adjusted_gross_income_col_a(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    section_ev = embedded(
        "Section B — Nonresidents and Part-Year Residents Only — Computation of Current Year California NOL"
    )
    form_ev = embedded(
        "Section B, Line 1. Adjusted gross income. See instructions. If negative, use brackets, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 1 – Enter the amount from 2025 Form 540NR, line 17.",
    )
    if residency == "resident":
        return no_value(evidence=[section_ev, form_ev])
    agi = semantic_value(
        context, "ca.form540nr.adjusted_gross_income_all_sources", type="money"
    )
    if agi is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(agi, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3805v.page_2.field_2", type="money", mode="copied")
def section_b_adjusted_gross_income_col_b(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    section_ev = embedded(
        "Section B — Nonresidents and Part-Year Residents Only — Computation of Current Year California NOL"
    )
    form_ev = embedded(
        "Line 1. Adjusted gross income. See instructions. If negative, use brackets, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 1 – Enter the amount from 2025 Form 540NR, line 32.",
    )
    if residency == "resident":
        return no_value(evidence=[section_ev, form_ev])
    ca_agi = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
    if ca_agi is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(ca_agi, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3805v.page_2.field_3", type="money", mode="user_entry")
def section_b_adjusted_gross_income_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 1. Adjusted gross income. See instructions. If negative, use brackets, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    agi_col_c = fact(
        context,
        "section_b_adjusted_gross_income_col_c",
        type="money",
        label="Adjusted gross income while a California resident",
        description="Adjusted gross income earned or received during the portion of the year you were a California resident (Section B, line 1, column (c)).",
    )
    if agi_col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(agi_col_c, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3805v.page_2.field_4", type="money", mode="user_entry")
def section_b_adjusted_gross_income_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 1. Adjusted gross income. See instructions. If negative, use brackets, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    agi_col_d = fact(
        context,
        "section_b_adjusted_gross_income_col_d",
        type="money",
        label="California-source adjusted gross income while a nonresident",
        description="Adjusted gross income earned or received from California sources during the portion of the year you were a nonresident (Section B, line 1, column (d)).",
    )
    if agi_col_d is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(agi_col_d, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_5",
    type="money",
    mode="calculated",
    provides="section_b_adjusted_gross_income_col_e",
)
def section_b_adjusted_gross_income_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 1. Adjusted gross income. See instructions. If negative, use brackets, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    col_c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_3", type="money"
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_2.field_4", type="money"
    )
    if col_c is None and col_d is None:
        return no_value(evidence=[form_ev])
    col_c_amt = col_c if col_c is not None else dollars(0)
    col_d_amt = col_d if col_d is not None else dollars(0)
    return value(col_c_amt + col_d_amt, evidence=[form_ev])

@field_rule(target="ca.source_documents.2025_3805v.page_2.field_6", type="money", mode="copied")
def section_b_itemized_or_standard_deduction_col_a(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    section_ev = embedded(
        "Section B — Nonresidents and Part-Year Residents Only — Computation of Current Year California NOL"
    )
    form_ev = embedded(
        "Line 2. Itemized deductions or standard deduction. See instructions, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 2 – Enter the amount from 2025 Form 540NR, line 18.",
    )
    if residency == "resident":
        return no_value(evidence=[section_ev, form_ev])
    deduction = semantic_value(
        context, "ca.form540nr.itemized_or_standard_deduction", type="money"
    )
    if deduction is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(deduction, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3805v.page_2.field_7", type="money", mode="copied")
def section_b_itemized_or_standard_deduction_col_b(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    section_ev = embedded(
        "Section B — Nonresidents and Part-Year Residents Only — Computation of Current Year California NOL"
    )
    form_ev = embedded(
        "Line 2. Itemized deductions or standard deduction. See instructions, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 2 – Enter the amount from 2025 Schedule CA (540NR), Part IV, line 4.",
    )
    if residency == "resident":
        return no_value(evidence=[section_ev, form_ev])
    ca_deduction = semantic_value(
        context, "ca_itemized_or_standard_deductions", type="money"
    )
    if ca_deduction is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(ca_deduction, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3805v.page_2.field_8", type="money", mode="user_entry")
def section_b_itemized_or_standard_deduction_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 2. Itemized deductions or standard deduction. See instructions, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    deduction_col_c = fact(
        context,
        "section_b_itemized_or_standard_deduction_col_c",
        type="money",
        label="Itemized deductions or standard deduction while a California resident",
        description="Itemized deductions or standard deduction for the portion of the year you were a California resident, entered as a positive amount (Section B, line 2, column (c)).",
    )
    if deduction_col_c is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(deduction_col_c, evidence=[form_ev, instr_ev])


@field_rule(target="ca.source_documents.2025_3805v.page_2.field_9", type="money", mode="user_entry")
def section_b_itemized_or_standard_deduction_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 2. Itemized deductions or standard deduction. See instructions, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    deduction_col_d = fact(
        context,
        "section_b_itemized_or_standard_deduction_col_d",
        type="money",
        label="California-source itemized deductions or standard deduction while a nonresident",
        description="Itemized deductions or standard deduction attributable to California sources during the portion of the year you were a nonresident, entered as a positive amount (Section B, line 2, column (d)).",
    )
    if deduction_col_d is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(deduction_col_d, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_10",
    type="money",
    mode="calculated",
    provides="section_b_itemized_or_standard_deduction_col_e",
)
def section_b_itemized_or_standard_deduction_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 2. Itemized deductions or standard deduction. See instructions, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    col_c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_8", type="money"
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_2.field_9", type="money"
    )
    if col_c is None and col_d is None:
        return no_value(evidence=[form_ev])
    col_c_amt = col_c if col_c is not None else dollars(0)
    col_d_amt = col_d if col_d is not None else dollars(0)
    return value(col_c_amt + col_d_amt, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_11",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_deductions_col_a",
)
def section_b_combined_income_and_deductions_col_a(context):
    line_1 = field(context, "ca.source_documents.2025_3805v.page_2.field_1", type="money")
    line_2 = field(context, "ca.source_documents.2025_3805v.page_2.field_6", type="money")
    form_ev = embedded(
        "Line 3a. Combine line 1 and line 2. See instructions, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    if line_1 is None and line_2 is None:
        return no_value(evidence=[form_ev])
    agi = line_1 if line_1 is not None else dollars(0)
    ded = line_2 if line_2 is not None else dollars(0)
    combined = agi - ded
    if combined > dollars(0):
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(combined, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_12",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_deductions_col_b",
)
def section_b_combined_income_and_deductions_col_b(context):
    line_1 = field(context, "ca.source_documents.2025_3805v.page_2.field_2", type="money")
    line_2 = field(context, "ca.source_documents.2025_3805v.page_2.field_7", type="money")
    form_ev = embedded(
        "Line 3a. Combine line 1 and line 2. See instructions, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    if line_1 is None and line_2 is None:
        return no_value(evidence=[form_ev])
    agi = line_1 if line_1 is not None else dollars(0)
    ded = line_2 if line_2 is not None else dollars(0)
    combined = agi - ded
    if combined > dollars(0):
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(combined, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_13",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_deductions_col_c",
)
def section_b_combined_income_and_deductions_col_c(context):
    line_1 = field(context, "ca.source_documents.2025_3805v.page_2.field_3", type="money")
    line_2 = field(context, "ca.source_documents.2025_3805v.page_2.field_8", type="money")
    form_ev = embedded(
        "Line 3a. Combine line 1 and line 2. See instructions, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_1 is None and line_2 is None:
        return no_value(evidence=[form_ev])
    agi = line_1 if line_1 is not None else dollars(0)
    ded = line_2 if line_2 is not None else dollars(0)
    return value(agi - ded, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_14",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_deductions_col_d",
)
def section_b_combined_income_and_deductions_col_d(context):
    line_1 = field(context, "ca.source_documents.2025_3805v.page_2.field_4", type="money")
    line_2 = field(context, "ca.source_documents.2025_3805v.page_2.field_9", type="money")
    form_ev = embedded(
        "Line 3a. Combine line 1 and line 2. See instructions, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_1 is None and line_2 is None:
        return no_value(evidence=[form_ev])
    agi = line_1 if line_1 is not None else dollars(0)
    ded = line_2 if line_2 is not None else dollars(0)
    return value(agi - ded, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_15",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_deductions_col_e",
)
def section_b_combined_income_and_deductions_col_e(context):
    col_c = field(context, "ca.source_documents.2025_3805v.page_2.field_13", type="money")
    col_d = field(context, "ca.source_documents.2025_3805v.page_2.field_14", type="money")
    form_ev = embedded(
        "Line 3a. Combine line 1 and line 2. See instructions, (e) Total. Combine columns (c) and (d)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    if col_c is None and col_d is None:
        return no_value(evidence=[form_ev])
    col_c_val = col_c if col_c is not None else dollars(0)
    col_d_val = col_d if col_d is not None else dollars(0)
    combined = col_c_val + col_d_val
    if combined > dollars(0):
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(combined, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_16",
    type="money",
    mode="user_entry",
)
def section_b_declared_disaster_loss_col_a(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_2.field_11", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3b. 2025 declared disaster loss included in line 3a. Enter as a positive number, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3a is None or line_3a >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    disaster_loss = fact(
        context,
        "section_b_declared_disaster_loss_included_col_a",
        type="money",
        label="2025 declared disaster loss included in line 3a (column a)",
        description="2025 declared disaster loss included in line 3a (as if a CA resident for the entire year). Enter as a positive number.",
    )
    if disaster_loss is None:
        return no_value(evidence=[form_ev])
    return value(disaster_loss, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_17",
    type="money",
    mode="user_entry",
)
def section_b_declared_disaster_loss_col_b(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_2.field_12", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3b. 2025 declared disaster loss included in line 3a. Enter as a positive number, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3a is None or line_3a >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    disaster_loss = fact(
        context,
        "section_b_declared_disaster_loss_included_col_b",
        type="money",
        label="2025 declared disaster loss included in line 3a (column b)",
        description="2025 declared disaster loss included in line 3a from CA sources (as if a nonresident for the entire year). Enter as a positive number.",
    )
    if disaster_loss is None:
        return no_value(evidence=[form_ev])
    return value(disaster_loss, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_18",
    type="money",
    mode="user_entry",
)
def section_b_declared_disaster_loss_col_c(context):
    line_3a_e = field(context, "ca.source_documents.2025_3805v.page_2.field_15", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3b. 2025 declared disaster loss included in line 3a. Enter as a positive number, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3a_e is None or line_3a_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    disaster_loss = fact(
        context,
        "section_b_declared_disaster_loss_included_col_c",
        type="money",
        label="2025 declared disaster loss included in line 3a (column c)",
        description="2025 declared disaster loss included in line 3a for the portion of the year you were a CA resident. Enter as a positive number.",
    )
    if disaster_loss is None:
        return no_value(evidence=[form_ev])
    return value(disaster_loss, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_19",
    type="money",
    mode="user_entry",
)
def section_b_declared_disaster_loss_col_d(context):
    line_3a_e = field(context, "ca.source_documents.2025_3805v.page_2.field_15", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3b. 2025 declared disaster loss included in line 3a. Enter as a positive number, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3a_e is None or line_3a_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    disaster_loss = fact(
        context,
        "section_b_declared_disaster_loss_included_col_d",
        type="money",
        label="2025 declared disaster loss included in line 3a (column d)",
        description="2025 declared disaster loss included in line 3a from CA sources for the portion of the year you were a nonresident. Enter as a positive number.",
    )
    if disaster_loss is None:
        return no_value(evidence=[form_ev])
    return value(disaster_loss, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_20",
    type="money",
    mode="calculated",
    provides="section_b_declared_disaster_loss_included_col_e",
)
def section_b_declared_disaster_loss_col_e(context):
    line_3a_e = field(context, "ca.source_documents.2025_3805v.page_2.field_15", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3b. 2025 declared disaster loss included in line 3a. Enter as a positive number, (e) Total. Combine columns (c) and (d)."
    )
    if line_3a_e is None or line_3a_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_18",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_19",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_21",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_disaster_loss_col_a",
)
def section_b_combined_income_and_disaster_loss_col_a(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_2.field_11", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3a is None or line_3a >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_3b = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_16",
        type="money",
        blank="zero",
    )
    return value(line_3a + line_3b, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_22",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_disaster_loss_col_b",
)
def section_b_combined_income_and_disaster_loss_col_b(context):
    line_3a = field(context, "ca.source_documents.2025_3805v.page_2.field_12", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3a is None or line_3a >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_3b = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_17",
        type="money",
        blank="zero",
    )
    return value(line_3a + line_3b, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_23",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_disaster_loss_col_c",
)
def section_b_combined_income_and_disaster_loss_col_c(context):
    line_3a_e = field(context, "ca.source_documents.2025_3805v.page_2.field_15", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3a_e is None or line_3a_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_3a_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_13",
        type="money",
        blank="zero",
    )
    line_3b_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_18",
        type="money",
        blank="zero",
    )
    return value(line_3a_c + line_3b_c, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_24",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_disaster_loss_col_d",
)
def section_b_combined_income_and_disaster_loss_col_d(context):
    line_3a_e = field(context, "ca.source_documents.2025_3805v.page_2.field_15", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3a_e is None or line_3a_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_3a_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_14",
        type="money",
        blank="zero",
    )
    line_3b_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_19",
        type="money",
        blank="zero",
    )
    return value(line_3a_d + line_3b_d, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_25",
    type="money",
    mode="calculated",
    provides="section_b_combined_income_and_disaster_loss_col_e",
)
def section_b_combined_income_and_disaster_loss_col_e(context):
    line_3a_e = field(context, "ca.source_documents.2025_3805v.page_2.field_15", type="money")
    skip_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    form_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    if line_3a_e is None or line_3a_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_23",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_24",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_26",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_losses_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 4. Nonbusiness capital losses, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    losses = fact(
        context,
        "section_b_nonbusiness_capital_losses_col_a",
        type="money",
        label="Nonbusiness capital losses (column a)",
        description="Nonbusiness capital losses as if you were a California resident for the entire year, entered as a positive number (Section B, line 4, column (a)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(losses, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_27",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_losses_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 4. Nonbusiness capital losses, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    losses = fact(
        context,
        "section_b_nonbusiness_capital_losses_col_b",
        type="money",
        label="Nonbusiness capital losses (column b)",
        description="Nonbusiness capital losses from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 4, column (b)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(losses, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_28",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_losses_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 4. Nonbusiness capital losses, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    losses = fact(
        context,
        "section_b_nonbusiness_capital_losses_col_c",
        type="money",
        label="Nonbusiness capital losses while a California resident (column c)",
        description="Nonbusiness capital losses incurred during the portion of the year you were a California resident, entered as a positive number (Section B, line 4, column (c)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(losses, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_29",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_losses_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 4. Nonbusiness capital losses, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    losses = fact(
        context,
        "section_b_nonbusiness_capital_losses_col_d",
        type="money",
        label="California-source nonbusiness capital losses while a nonresident (column d)",
        description="Nonbusiness capital losses from California sources incurred during the portion of the year you were a nonresident, entered as a positive number (Section B, line 4, column (d)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(losses, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_30",
    type="money",
    mode="calculated",
    provides="section_b_nonbusiness_capital_losses_col_e",
)
def section_b_nonbusiness_capital_losses_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 4. Nonbusiness capital losses, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_28",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_29",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_31",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_gains_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 5. Nonbusiness capital gains, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    gains = fact(
        context,
        "section_b_nonbusiness_capital_gains_col_a",
        type="money",
        label="Nonbusiness capital gains (column a)",
        description="Nonbusiness capital gains as if you were a California resident for the entire year, entered as a positive number (Section B, line 5, column (a)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(gains, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_32",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_gains_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 5. Nonbusiness capital gains, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    gains = fact(
        context,
        "section_b_nonbusiness_capital_gains_col_b",
        type="money",
        label="Nonbusiness capital gains (column b)",
        description="Nonbusiness capital gains from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 5, column (b)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(gains, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_33",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_gains_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 5. Nonbusiness capital gains, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    gains = fact(
        context,
        "section_b_nonbusiness_capital_gains_col_c",
        type="money",
        label="Nonbusiness capital gains while a California resident (column c)",
        description="Nonbusiness capital gains earned or received during the portion of the year you were a California resident, entered as a positive number (Section B, line 5, column (c)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(gains, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_34",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_capital_gains_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 5. Nonbusiness capital gains, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    gains = fact(
        context,
        "section_b_nonbusiness_capital_gains_col_d",
        type="money",
        label="California-source nonbusiness capital gains while a nonresident (column d)",
        description="Nonbusiness capital gains from California sources earned or received during the portion of the year you were a nonresident, entered as a positive number (Section B, line 5, column (d)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(gains, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_35",
    type="money",
    mode="calculated",
    provides="section_b_nonbusiness_capital_gains_col_e",
)
def section_b_nonbusiness_capital_gains_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 5. Nonbusiness capital gains, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_33",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_34",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_36",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_losses_col_a",
)
def section_b_excess_nonbusiness_capital_losses_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 6. If line 4 is more than line 5, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_31",
        type="money",
        blank="zero",
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_37",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_losses_col_b",
)
def section_b_excess_nonbusiness_capital_losses_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 6. If line 4 is more than line 5, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_32",
        type="money",
        blank="zero",
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_38",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_losses_col_c",
)
def section_b_excess_nonbusiness_capital_losses_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 6. If line 4 is more than line 5, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_28",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_33",
        type="money",
        blank="zero",
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_39",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_losses_col_d",
)
def section_b_excess_nonbusiness_capital_losses_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 6. If line 4 is more than line 5, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_34",
        type="money",
        blank="zero",
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_40",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_losses_col_e",
)
def section_b_excess_nonbusiness_capital_losses_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 6. If line 4 is more than line 5, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_35",
        type="money",
        blank="zero",
    )
    if line_4 > line_5:
        return value(line_4 - line_5, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_41",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_gains_col_a",
)
def section_b_excess_nonbusiness_capital_gains_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 7. If line 4 is less than line 5, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_26",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_31",
        type="money",
        blank="zero",
    )
    if line_4 < line_5:
        return value(line_5 - line_4, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_42",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_gains_col_b",
)
def section_b_excess_nonbusiness_capital_gains_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 7. If line 4 is less than line 5, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_27",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_32",
        type="money",
        blank="zero",
    )
    if line_4 < line_5:
        return value(line_5 - line_4, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_43",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_gains_col_c",
)
def section_b_excess_nonbusiness_capital_gains_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 7. If line 4 is less than line 5, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_28",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_33",
        type="money",
        blank="zero",
    )
    if line_4 < line_5:
        return value(line_5 - line_4, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_44",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_gains_col_d",
)
def section_b_excess_nonbusiness_capital_gains_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 7. If line 4 is less than line 5, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_29",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_34",
        type="money",
        blank="zero",
    )
    if line_4 < line_5:
        return value(line_5 - line_4, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_45",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_capital_gains_col_e",
)
def section_b_excess_nonbusiness_capital_gains_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 7. If line 4 is less than line 5, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_4 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_30",
        type="money",
        blank="zero",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_35",
        type="money",
        blank="zero",
    )
    if line_4 < line_5:
        return value(line_5 - line_4, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_46",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_deductions_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 8. Nonbusiness deductions, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 8 – Enter deductions that are not related to a trade or business and are not related to your employment (such as\ntaxes, medical expenses, alimony, charitable contributions, and your contributions to individual retirement plans). If\nyou do not itemize your deductions, your nonbusiness deductions include the standard deduction. A casualty loss is\nconsidered a “business expense” regardless of whether it is connected with a trade or business; do not include it as a\nnonbusiness deduction.",
    )
    deductions = fact(
        context,
        "section_b_nonbusiness_deductions_col_a",
        type="money",
        label="Nonbusiness deductions (column a)",
        description="Nonbusiness deductions as if you were a California resident for the entire year, entered as a positive number (Section B, line 8, column (a)).",
    )
    if deductions is None:
        line_2a = field(context, "ca.source_documents.2025_3805v.page_2.field_6", type="money")
        itemized_nr = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
        if line_2a is not None and line_2a > dollars(0) and (
            itemized_nr is None or itemized_nr < line_2a
        ):
            return value(line_2a, evidence=[form_ev, pos_ev, instr_ev])
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(deductions, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_47",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_deductions_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 8. Nonbusiness deductions, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 8 – Enter deductions that are not related to a trade or business and are not related to your employment (such as\ntaxes, medical expenses, alimony, charitable contributions, and your contributions to individual retirement plans). If\nyou do not itemize your deductions, your nonbusiness deductions include the standard deduction. A casualty loss is\nconsidered a “business expense” regardless of whether it is connected with a trade or business; do not include it as a\nnonbusiness deduction.",
    )
    deductions = fact(
        context,
        "section_b_nonbusiness_deductions_col_b",
        type="money",
        label="Nonbusiness deductions (column b)",
        description="Nonbusiness deductions from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 8, column (b)).",
    )
    if deductions is None:
        line_2a = field(context, "ca.source_documents.2025_3805v.page_2.field_6", type="money")
        line_2b = field(context, "ca.source_documents.2025_3805v.page_2.field_7", type="money")
        itemized_nr = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
        if line_2b is not None and line_2b > dollars(0) and (
            itemized_nr is None or (line_2a is not None and itemized_nr < line_2a)
        ):
            return value(line_2b, evidence=[form_ev, pos_ev, instr_ev])
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(deductions, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_48",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_deductions_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 8. Nonbusiness deductions, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    deductions = fact(
        context,
        "section_b_nonbusiness_deductions_col_c",
        type="money",
        label="Nonbusiness deductions while a California resident (column c)",
        description="Nonbusiness deductions for the portion of the year you were a California resident, entered as a positive number (Section B, line 8, column (c)).",
    )
    if deductions is None:
        line_2a = field(context, "ca.source_documents.2025_3805v.page_2.field_6", type="money")
        line_2c = field(context, "ca.source_documents.2025_3805v.page_2.field_8", type="money")
        itemized_nr = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
        if line_2c is not None and line_2c > dollars(0) and (
            itemized_nr is None or (line_2a is not None and itemized_nr < line_2a)
        ):
            return value(line_2c, evidence=[form_ev, pos_ev, instr_ev])
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(deductions, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_49",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_deductions_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 8. Nonbusiness deductions, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    deductions = fact(
        context,
        "section_b_nonbusiness_deductions_col_d",
        type="money",
        label="California-source nonbusiness deductions while a nonresident (column d)",
        description="Nonbusiness deductions from California sources for the portion of the year you were a nonresident, entered as a positive number (Section B, line 8, column (d)).",
    )
    if deductions is None:
        line_2a = field(context, "ca.source_documents.2025_3805v.page_2.field_6", type="money")
        line_2d = field(context, "ca.source_documents.2025_3805v.page_2.field_9", type="money")
        itemized_nr = semantic_value(
            context, "schedule_ca_540nr_itemized_deductions_after_agi_limitation", type="money"
        )
        if line_2d is not None and line_2d > dollars(0) and (
            itemized_nr is None or (line_2a is not None and itemized_nr < line_2a)
        ):
            return value(line_2d, evidence=[form_ev, pos_ev, instr_ev])
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(deductions, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_50",
    type="money",
    mode="calculated",
    provides="section_b_nonbusiness_deductions_col_e",
)
def section_b_nonbusiness_deductions_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 8. Nonbusiness deductions, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_48",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_49",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_51",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_income_other_than_capital_gains_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 9. Nonbusiness income other than capital gains, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 9 – Enter income that is not related to a trade or business (such as dividends, pensions, annuities, income from\nan endowment, or interest earned on investments).",
    )
    income = fact(
        context,
        "section_b_nonbusiness_income_other_than_capital_gains_col_a",
        type="money",
        label="Nonbusiness income other than capital gains (column a)",
        description="Nonbusiness income other than capital gains as if you were a California resident for the entire year, entered as a positive number (Section B, line 9, column (a)).",
    )
    if income is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(income, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_52",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_income_other_than_capital_gains_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 9. Nonbusiness income other than capital gains, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 9 – Enter income that is not related to a trade or business (such as dividends, pensions, annuities, income from\nan endowment, or interest earned on investments).",
    )
    income = fact(
        context,
        "section_b_nonbusiness_income_other_than_capital_gains_col_b",
        type="money",
        label="Nonbusiness income other than capital gains (column b)",
        description="Nonbusiness income other than capital gains from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 9, column (b)).",
    )
    if income is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(income, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_53",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_income_other_than_capital_gains_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 9. Nonbusiness income other than capital gains, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    income = fact(
        context,
        "section_b_nonbusiness_income_other_than_capital_gains_col_c",
        type="money",
        label="Nonbusiness income other than capital gains while a California resident (column c)",
        description="Nonbusiness income other than capital gains earned or received during the portion of the year you were a California resident, entered as a positive number (Section B, line 9, column (c)).",
    )
    if income is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(income, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_54",
    type="money",
    mode="user_entry",
)
def section_b_nonbusiness_income_other_than_capital_gains_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 9. Nonbusiness income other than capital gains, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    income = fact(
        context,
        "section_b_nonbusiness_income_other_than_capital_gains_col_d",
        type="money",
        label="California-source nonbusiness income other than capital gains while a nonresident (column d)",
        description="Nonbusiness income other than capital gains from California sources earned or received during the portion of the year you were a nonresident, entered as a positive number (Section B, line 9, column (d)).",
    )
    if income is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(income, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_55",
    type="money",
    mode="calculated",
    provides="section_b_nonbusiness_income_other_than_capital_gains_col_e",
)
def section_b_nonbusiness_income_other_than_capital_gains_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 9. Nonbusiness income other than capital gains, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_53",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_54",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_56",
    type="money",
    mode="calculated",
    provides="section_b_total_nonbusiness_capital_gains_and_other_income_col_a",
)
def section_b_total_nonbusiness_capital_gains_and_other_income_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 10. Add line 7 and line 9, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_7 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_41",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_51",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_9, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_57",
    type="money",
    mode="calculated",
    provides="section_b_total_nonbusiness_capital_gains_and_other_income_col_b",
)
def section_b_total_nonbusiness_capital_gains_and_other_income_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 10. Add line 7 and line 9, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_7 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_42",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_52",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_9, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_58",
    type="money",
    mode="calculated",
    provides="section_b_total_nonbusiness_capital_gains_and_other_income_col_c",
)
def section_b_total_nonbusiness_capital_gains_and_other_income_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 10. Add line 7 and line 9, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_7 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_43",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_53",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_9, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_59",
    type="money",
    mode="calculated",
    provides="section_b_total_nonbusiness_capital_gains_and_other_income_col_d",
)
def section_b_total_nonbusiness_capital_gains_and_other_income_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 10. Add line 7 and line 9, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_7 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_44",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_54",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_9, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_60",
    type="money",
    mode="calculated",
    provides="section_b_total_nonbusiness_capital_gains_and_other_income_col_e",
)
def section_b_total_nonbusiness_capital_gains_and_other_income_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 10. Add line 7 and line 9, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_7 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_45",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_55",
        type="money",
        blank="zero",
    )
    return value(line_7 + line_9, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_61",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_deductions_col_a",
)
def section_b_excess_nonbusiness_deductions_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 11. If line 8 is more than line 10, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_56",
        type="money",
        blank="zero",
    )
    if line_8 > line_10:
        return value(line_8 - line_10, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_62",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_deductions_col_b",
)
def section_b_excess_nonbusiness_deductions_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 11. If line 8 is more than line 10, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_47",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_57",
        type="money",
        blank="zero",
    )
    if line_8 > line_10:
        return value(line_8 - line_10, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_63",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_deductions_col_c",
)
def section_b_excess_nonbusiness_deductions_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 11. If line 8 is more than line 10, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_48",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_58",
        type="money",
        blank="zero",
    )
    if line_8 > line_10:
        return value(line_8 - line_10, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_64",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_deductions_col_d",
)
def section_b_excess_nonbusiness_deductions_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 11. If line 8 is more than line 10, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_49",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_59",
        type="money",
        blank="zero",
    )
    if line_8 > line_10:
        return value(line_8 - line_10, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_65",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_deductions_col_e",
)
def section_b_excess_nonbusiness_deductions_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 11. If line 8 is more than line 10, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_50",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_60",
        type="money",
        blank="zero",
    )
    if line_8 > line_10:
        return value(line_8 - line_10, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_66",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_income_col_a",
)
def section_b_excess_nonbusiness_income_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 12. If line 8 is less than line 10, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_56",
        type="money",
        blank="zero",
    )
    if line_8 < line_10:
        return value(line_10 - line_8, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_67",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_income_col_b",
)
def section_b_excess_nonbusiness_income_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 12. If line 8 is less than line 10, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_47",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_57",
        type="money",
        blank="zero",
    )
    if line_8 < line_10:
        return value(line_10 - line_8, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_68",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_income_col_c",
)
def section_b_excess_nonbusiness_income_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 12. If line 8 is less than line 10, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_48",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_58",
        type="money",
        blank="zero",
    )
    if line_8 < line_10:
        return value(line_10 - line_8, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_69",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_income_col_d",
)
def section_b_excess_nonbusiness_income_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 12. If line 8 is less than line 10, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_49",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_59",
        type="money",
        blank="zero",
    )
    if line_8 < line_10:
        return value(line_10 - line_8, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_70",
    type="money",
    mode="calculated",
    provides="section_b_excess_nonbusiness_income_col_e",
)
def section_b_excess_nonbusiness_income_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 12. If line 8 is less than line 10, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_8 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_50",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_60",
        type="money",
        blank="zero",
    )
    if line_8 < line_10:
        return value(line_10 - line_8, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_71",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_losses_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 13. Business capital losses, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    losses = fact(
        context,
        "section_b_business_capital_losses_col_a",
        type="money",
        label="Business capital losses (column a)",
        description="Business capital losses as if you were a California resident for the entire year, entered as a positive number (Section B, line 13, column (a)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(losses, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_72",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_losses_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 13. Business capital losses, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    losses = fact(
        context,
        "section_b_business_capital_losses_col_b",
        type="money",
        label="Business capital losses (column b)",
        description="Business capital losses from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 13, column (b)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(losses, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_73",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_losses_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 13. Business capital losses, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    losses = fact(
        context,
        "section_b_business_capital_losses_col_c",
        type="money",
        label="Business capital losses while a California resident (column c)",
        description="Business capital losses incurred during the portion of the year you were a California resident, entered as a positive number (Section B, line 13, column (c)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(losses, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_74",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_losses_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 13. Business capital losses, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    losses = fact(
        context,
        "section_b_business_capital_losses_col_d",
        type="money",
        label="California-source business capital losses while a nonresident (column d)",
        description="Business capital losses from California sources incurred during the portion of the year you were a nonresident, entered as a positive number (Section B, line 13, column (d)).",
    )
    if losses is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(losses, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_75",
    type="money",
    mode="calculated",
    provides="section_b_business_capital_losses_col_e",
)
def section_b_business_capital_losses_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 13. Business capital losses, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_73",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_74",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_76",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_gains_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 14. Business capital gains, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    gains = fact(
        context,
        "section_b_business_capital_gains_col_a",
        type="money",
        label="Business capital gains (column a)",
        description="Business capital gains as if you were a California resident for the entire year, entered as a positive number (Section B, line 14, column (a)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(gains, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_77",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_gains_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 14. Business capital gains, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    gains = fact(
        context,
        "section_b_business_capital_gains_col_b",
        type="money",
        label="Business capital gains (column b)",
        description="Business capital gains from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 14, column (b)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(gains, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_78",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_gains_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 14. Business capital gains, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    gains = fact(
        context,
        "section_b_business_capital_gains_col_c",
        type="money",
        label="Business capital gains while a California resident (column c)",
        description="Business capital gains earned or received during the portion of the year you were a California resident, entered as a positive number (Section B, line 14, column (c)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(gains, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_79",
    type="money",
    mode="user_entry",
)
def section_b_business_capital_gains_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 14. Business capital gains, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    gains = fact(
        context,
        "section_b_business_capital_gains_col_d",
        type="money",
        label="California-source business capital gains while a nonresident (column d)",
        description="Business capital gains from California sources earned or received during the portion of the year you were a nonresident, entered as a positive number (Section B, line 14, column (d)).",
    )
    if gains is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(gains, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_80",
    type="money",
    mode="calculated",
    provides="section_b_business_capital_gains_col_e",
)
def section_b_business_capital_gains_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 14. Business capital gains, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_78",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_79",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_81",
    type="money",
    mode="calculated",
    provides="section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_a",
)
def section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 15. Add line 12 and line 14, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_12 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_66",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_76",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_14, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_82",
    type="money",
    mode="calculated",
    provides="section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_b",
)
def section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 15. Add line 12 and line 14, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_12 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_67",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_77",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_14, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_83",
    type="money",
    mode="calculated",
    provides="section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_c",
)
def section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 15. Add line 12 and line 14, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_12 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_68",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_78",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_14, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_84",
    type="money",
    mode="calculated",
    provides="section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_d",
)
def section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 15. Add line 12 and line 14, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_12 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_69",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_79",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_14, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_85",
    type="money",
    mode="calculated",
    provides="section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_e",
)
def section_b_total_business_capital_gains_and_excess_nonbusiness_income_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 15. Add line 12 and line 14, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_12 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_70",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_80",
        type="money",
        blank="zero",
    )
    return value(line_12 + line_14, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_86",
    type="money",
    mode="calculated",
    provides="section_b_excess_business_capital_losses_col_a",
)
def section_b_excess_business_capital_losses_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 16. If line 13 is more than line 15, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_13 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_71",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_81",
        type="money",
        blank="zero",
    )
    if line_13 > line_15:
        return value(line_13 - line_15, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_87",
    type="money",
    mode="calculated",
    provides="section_b_excess_business_capital_losses_col_b",
)
def section_b_excess_business_capital_losses_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 16. If line 13 is more than line 15, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_13 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_72",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_82",
        type="money",
        blank="zero",
    )
    if line_13 > line_15:
        return value(line_13 - line_15, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_88",
    type="money",
    mode="calculated",
    provides="section_b_excess_business_capital_losses_col_c",
)
def section_b_excess_business_capital_losses_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 16. If line 13 is more than line 15, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_13 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_73",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_83",
        type="money",
        blank="zero",
    )
    if line_13 > line_15:
        return value(line_13 - line_15, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_89",
    type="money",
    mode="calculated",
    provides="section_b_excess_business_capital_losses_col_d",
)
def section_b_excess_business_capital_losses_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 16. If line 13 is more than line 15, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_13 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_74",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_84",
        type="money",
        blank="zero",
    )
    if line_13 > line_15:
        return value(line_13 - line_15, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_90",
    type="money",
    mode="calculated",
    provides="section_b_excess_business_capital_losses_col_e",
)
def section_b_excess_business_capital_losses_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 16. If line 13 is more than line 15, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_13 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_75",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_85",
        type="money",
        blank="zero",
    )
    if line_13 > line_15:
        return value(line_13 - line_15, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_91",
    type="money",
    mode="calculated",
    provides="section_b_total_excess_capital_losses_col_a",
)
def section_b_total_excess_capital_losses_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 17. Add line 6 and line 16, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_6 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_36",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_86",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_16, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_92",
    type="money",
    mode="calculated",
    provides="section_b_total_excess_capital_losses_col_b",
)
def section_b_total_excess_capital_losses_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 17. Add line 6 and line 16, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_6 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_37",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_87",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_16, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_93",
    type="money",
    mode="calculated",
    provides="section_b_total_excess_capital_losses_col_c",
)
def section_b_total_excess_capital_losses_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 17. Add line 6 and line 16, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_6 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_38",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_88",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_16, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_94",
    type="money",
    mode="calculated",
    provides="section_b_total_excess_capital_losses_col_d",
)
def section_b_total_excess_capital_losses_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 17. Add line 6 and line 16, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_6 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_39",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_89",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_16, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_95",
    type="money",
    mode="calculated",
    provides="section_b_total_excess_capital_losses_col_e",
)
def section_b_total_excess_capital_losses_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 17. Add line 6 and line 16, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_6 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_40",
        type="money",
        blank="zero",
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_90",
        type="money",
        blank="zero",
    )
    return value(line_6 + line_16, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_96",
    type="money",
    mode="copied",
)
def section_b_schedule_d_capital_loss_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 18. Enter the loss, if any, from line 4 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. See instructions, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    net_gain_or_loss = semantic_value(
        context, "net_capital_gain_or_loss", type="money"
    )
    if net_gain_or_loss is None or net_gain_or_loss >= dollars(0):
        return no_value(evidence=[form_ev, instr_ev])
    return value(abs(net_gain_or_loss), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_97",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_capital_loss_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 18. Enter the loss, if any, from line 4 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. See instructions, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    loss = fact(
        context,
        "section_b_schedule_d_capital_loss_col_b",
        type="money",
        label="Schedule D (540NR) Worksheet line 4 capital loss from CA sources (as if nonresident all year)",
        description="Loss, if any, from line 4 of the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents (CA-source amounts as if you were a nonresident for the entire year). Enter as a positive amount.",
    )
    if loss is None or loss <= dollars(0):
        return no_value(evidence=[form_ev, instr_ev])
    return value(loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_98",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_capital_loss_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 18. Enter the loss, if any, from line 4 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. See instructions, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    loss = fact(
        context,
        "section_b_schedule_d_capital_loss_col_c",
        type="money",
        label="Schedule D (540NR) Worksheet line 4 capital loss while a CA resident",
        description="Loss, if any, from line 4 of the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents for the portion of the year you were a CA resident. Enter as a positive amount.",
    )
    if loss is None or loss <= dollars(0):
        return no_value(evidence=[form_ev, instr_ev])
    return value(loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_99",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_capital_loss_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 18. Enter the loss, if any, from line 4 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. See instructions, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    loss = fact(
        context,
        "section_b_schedule_d_capital_loss_col_d",
        type="money",
        label="Schedule D (540NR) Worksheet line 4 CA-source capital loss while a nonresident",
        description="Loss, if any, from line 4 of the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents from CA sources during the portion of the year you were a nonresident. Enter as a positive amount.",
    )
    if loss is None or loss <= dollars(0):
        return no_value(evidence=[form_ev, instr_ev])
    return value(loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_100",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_capital_loss_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 18. Enter the loss, if any, from line 4 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. See instructions, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    loss_col_e = fact(
        context,
        "section_b_schedule_d_capital_loss_col_e",
        type="money",
        label="Loss from line 4, column E of Schedule D (540NR) Worksheet for nonresidents and part-year residents (enter as a positive number)",
    )
    if loss_col_e is None or loss_col_e <= dollars(0):
        return no_value(evidence=[form_ev, instr_ev])
    return value(loss_col_e, evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_101",
    type="money",
    mode="copied",
)
def section_b_schedule_d_allowable_capital_loss_col_a(context):
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_96", type="money"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 19. Enter the loss, if any, from line 5 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. Enter as a positive number, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    allowable = semantic_value(context, "allowable_capital_loss", type="money")
    if allowable is None:
        return no_value(evidence=[form_ev])
    return value(abs(allowable), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_102",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_allowable_capital_loss_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 19. Enter the loss, if any, from line 5 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. Enter as a positive number, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_97", type="money"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    loss = fact(
        context,
        "section_b_schedule_d_allowable_capital_loss_col_b",
        type="money",
        label="Schedule D (540NR) Worksheet line 5 allowable capital loss from CA sources (as if nonresident all year)",
        description="Loss, if any, from line 5 of the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents (CA-source amounts as if you were a nonresident for the entire year). Enter as a positive number.",
    )
    if loss is None:
        return no_value(evidence=[form_ev, pos_ev])
    return value(loss, evidence=[form_ev, pos_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_103",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_allowable_capital_loss_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 19. Enter the loss, if any, from line 5 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. Enter as a positive number, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_98", type="money"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    loss = fact(
        context,
        "section_b_schedule_d_allowable_capital_loss_col_c",
        type="money",
        label="Schedule D (540NR) Worksheet line 5 allowable capital loss while a CA resident",
        description="Loss, if any, from line 5 of the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents for the portion of the year you were a California resident. Enter as a positive number.",
    )
    if loss is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(loss, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_104",
    type="money",
    mode="user_entry",
)
def section_b_schedule_d_allowable_capital_loss_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 19. Enter the loss, if any, from line 5 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. Enter as a positive number, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_99", type="money"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    loss = fact(
        context,
        "section_b_schedule_d_allowable_capital_loss_col_d",
        type="money",
        label="Schedule D (540NR) Worksheet line 5 CA-source allowable capital loss while a nonresident",
        description="Loss, if any, from line 5 of the Schedule D (540NR) Worksheet for Nonresidents and Part-Year Residents from California sources during the portion of the year you were a nonresident. Enter as a positive number.",
    )
    if loss is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(loss, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_105",
    type="money",
    mode="calculated",
    provides="section_b_schedule_d_allowable_capital_loss_col_e",
)
def section_b_schedule_d_allowable_capital_loss_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 19. Enter the loss, if any, from line 5 of Schedule D (540N R) Worksheet for nonresidents and part-year residents. Enter as a positive number, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_100", type="money"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    if line_18_e is None or line_18_e <= dollars(0):
        return no_value(evidence=[skip_18_ev, form_ev])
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
    cap = dollars(1500) if filing_status == "married_filing_separately" else dollars(3000)
    return value(min(line_18_e, cap), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_106",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_over_limitation_col_a",
)
def section_b_excess_capital_loss_over_limitation_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 20. If line 18 is more than line 19, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_96", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_101",
        type="money",
        blank="zero",
    )
    if line_18 > line_19:
        return value(line_18 - line_19, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_107",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_over_limitation_col_b",
)
def section_b_excess_capital_loss_over_limitation_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 20. If line 18 is more than line 19, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_97", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_102",
        type="money",
        blank="zero",
    )
    if line_18 > line_19:
        return value(line_18 - line_19, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_108",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_over_limitation_col_c",
)
def section_b_excess_capital_loss_over_limitation_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 20. If line 18 is more than line 19, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_98", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_103",
        type="money",
        blank="zero",
    )
    if line_18 > line_19:
        return value(line_18 - line_19, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_109",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_over_limitation_col_d",
)
def section_b_excess_capital_loss_over_limitation_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 20. If line 18 is more than line 19, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_99", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_104",
        type="money",
        blank="zero",
    )
    if line_18 > line_19:
        return value(line_18 - line_19, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_110",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_over_limitation_col_e",
)
def section_b_excess_capital_loss_over_limitation_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 20. If line 18 is more than line 19, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_100", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_105",
        type="money",
        blank="zero",
    )
    if line_18 > line_19:
        return value(line_18 - line_19, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_111",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_limitation_over_loss_col_a",
)
def section_b_excess_capital_loss_limitation_over_loss_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 21. If line 19 is more than line 18, enter the difference; otherwise, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_96", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_101",
        type="money",
        blank="zero",
    )
    if line_19 > line_18:
        return value(line_19 - line_18, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_112",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_limitation_over_loss_col_b",
)
def section_b_excess_capital_loss_limitation_over_loss_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 21. If line 19 is more than line 18, enter the difference; otherwise, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_97", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_102",
        type="money",
        blank="zero",
    )
    if line_19 > line_18:
        return value(line_19 - line_18, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_113",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_limitation_over_loss_col_c",
)
def section_b_excess_capital_loss_limitation_over_loss_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 21. If line 19 is more than line 18, enter the difference; otherwise, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_98", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_103",
        type="money",
        blank="zero",
    )
    if line_19 > line_18:
        return value(line_19 - line_18, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_114",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_limitation_over_loss_col_d",
)
def section_b_excess_capital_loss_limitation_over_loss_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 21. If line 19 is more than line 18, enter the difference; otherwise, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_99", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_104",
        type="money",
        blank="zero",
    )
    if line_19 > line_18:
        return value(line_19 - line_18, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_115",
    type="money",
    mode="calculated",
    provides="section_b_excess_capital_loss_limitation_over_loss_col_e",
)
def section_b_excess_capital_loss_limitation_over_loss_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_3c_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    skip_18_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 18 – If you do not have a loss on Schedule D (540NR) instructions, Worksheet for Nonresidents and Part-Year\nResidents, line 4, skip line 18 through line 21 and enter on line 22 the amount from line 17.",
    )
    form_ev = embedded(
        "Line 21. If line 19 is more than line 18, enter the difference; otherwise, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_3c_ev, form_ev])
    line_18 = field(
        context, "ca.source_documents.2025_3805v.page_2.field_100", type="money"
    )
    if line_18 is None:
        return no_value(evidence=[skip_18_ev, form_ev])
    line_19 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_105",
        type="money",
        blank="zero",
    )
    if line_19 > line_18:
        return value(line_19 - line_18, evidence=[form_ev])
    return value(dollars(0), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_116",
    type="money",
    mode="calculated",
    provides="section_b_net_capital_loss_adjustment_col_a",
)
def section_b_net_capital_loss_adjustment_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 22. Subtract line 20 from line 17. If zero or less, enter 0, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_17 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_91",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_106",
        type="money",
        blank="zero",
    )
    return value(max(line_17 - line_20, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_117",
    type="money",
    mode="calculated",
    provides="section_b_net_capital_loss_adjustment_col_b",
)
def section_b_net_capital_loss_adjustment_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 22. Subtract line 20 from line 17. If zero or less, enter 0, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_17 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_92",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_107",
        type="money",
        blank="zero",
    )
    return value(max(line_17 - line_20, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_118",
    type="money",
    mode="calculated",
    provides="section_b_net_capital_loss_adjustment_col_c",
)
def section_b_net_capital_loss_adjustment_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 22. Subtract line 20 from line 17. If zero or less, enter 0, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_17 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_93",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_108",
        type="money",
        blank="zero",
    )
    return value(max(line_17 - line_20, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_119",
    type="money",
    mode="calculated",
    provides="section_b_net_capital_loss_adjustment_col_d",
)
def section_b_net_capital_loss_adjustment_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 22. Subtract line 20 from line 17. If zero or less, enter 0, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_17 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_94",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_109",
        type="money",
        blank="zero",
    )
    return value(max(line_17 - line_20, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_120",
    type="money",
    mode="calculated",
    provides="section_b_net_capital_loss_adjustment_col_e",
)
def section_b_net_capital_loss_adjustment_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 22. Subtract line 20 from line 17. If zero or less, enter 0, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_17 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_95",
        type="money",
        blank="zero",
    )
    line_20 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_110",
        type="money",
        blank="zero",
    )
    return value(max(line_17 - line_20, dollars(0)), evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_121",
    type="money",
    mode="user_entry",
)
def section_b_prior_year_nol_and_disaster_loss_carryovers_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 23. N O L and disaster loss carryovers from prior years, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 23 – Enter the amount of your prior year NOL and disaster loss carryover from your 2024 form FTB 3805V, Part\nIII, line 5 and line 6.",
    )
    carryovers = fact(
        context,
        "section_b_prior_year_nol_and_disaster_loss_carryovers_col_a",
        type="money",
        label="NOL and disaster loss carryovers from prior years (column a)",
        description="Prior year NOL and disaster loss carryovers as if you were a California resident for the entire year, entered as a positive number (Section B, line 23, column (a)).",
    )
    if carryovers is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(carryovers, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_122",
    type="money",
    mode="user_entry",
)
def section_b_prior_year_nol_and_disaster_loss_carryovers_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    form_ev = embedded(
        "Line 23. N O L and disaster loss carryovers from prior years, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 23 – Enter the amount of your prior year NOL and disaster loss carryover from your 2024 form FTB 3805V, Part\nIII, line 5 and line 6.",
    )
    carryovers = fact(
        context,
        "section_b_prior_year_nol_and_disaster_loss_carryovers_col_b",
        type="money",
        label="NOL and disaster loss carryovers from prior years (column b)",
        description="Prior year NOL and disaster loss carryovers from California sources as if you were a nonresident for the entire year, entered as a positive number (Section B, line 23, column (b)).",
    )
    if carryovers is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(carryovers, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_123",
    type="money",
    mode="user_entry",
)
def section_b_prior_year_nol_and_disaster_loss_carryovers_col_c(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 23. N O L and disaster loss carryovers from prior years, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    carryovers = fact(
        context,
        "section_b_prior_year_nol_and_disaster_loss_carryovers_col_c",
        type="money",
        label="NOL and disaster loss carryovers from prior years while a California resident (column c)",
        description="Prior year NOL and disaster loss carryovers for the portion of the year you were a California resident, entered as a positive number (Section B, line 23, column (c)).",
    )
    if carryovers is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(carryovers, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_124",
    type="money",
    mode="user_entry",
)
def section_b_prior_year_nol_and_disaster_loss_carryovers_col_d(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 23. N O L and disaster loss carryovers from prior years, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    pos_ev = embedded(
        "Enter amounts on line 4 through line 24 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Complete columns (c) and (d), line 1 through line 25 using the dates of transactions.",
    )
    carryovers = fact(
        context,
        "section_b_prior_year_nol_and_disaster_loss_carryovers_col_d",
        type="money",
        label="California-source NOL and disaster loss carryovers from prior years while a nonresident (column d)",
        description="Prior year NOL and disaster loss carryovers from California sources for the portion of the year you were a nonresident, entered as a positive number (Section B, line 23, column (d)).",
    )
    if carryovers is None:
        return no_value(evidence=[form_ev, pos_ev, instr_ev])
    return value(carryovers, evidence=[form_ev, pos_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_125",
    type="money",
    mode="calculated",
    provides="section_b_prior_year_nol_and_disaster_loss_carryovers_col_e",
)
def section_b_prior_year_nol_and_disaster_loss_carryovers_col_e(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    part_year_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Part-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    form_ev = embedded(
        "Line 23. N O L and disaster loss carryovers from prior years, (e) Total. Combine columns (c) and (d)."
    )
    if residency != "part_year_resident":
        return no_value(evidence=[part_year_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Combine line 3a and line 3b. If negative,\nuse brackets and continue to line 4"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    col_c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_123",
        type="money",
        blank="zero",
    )
    col_d = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_124",
        type="money",
        blank="zero",
    )
    return value(col_c + col_d, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_126",
    type="money",
    mode="calculated",
    provides="section_b_total_nol_adjustments_col_a",
)
def section_b_total_nol_adjustments_col_a(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 24. Add lines 11, 21, 22, 23, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_11 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_61",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_111",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_116",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_121",
        type="money",
        blank="zero",
    )
    return value(line_11 + line_21 + line_22 + line_23, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_127",
    type="money",
    mode="calculated",
    provides="section_b_total_nol_adjustments_col_b",
)
def section_b_total_nol_adjustments_col_b(context):
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 24. Add lines 11, 21, 22, 23, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3c is None or line_3c >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_11 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_62",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_112",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_117",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_122",
        type="money",
        blank="zero",
    )
    return value(line_11 + line_21 + line_22 + line_23, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_128",
    type="money",
    mode="calculated",
    provides="section_b_total_nol_adjustments_col_c",
)
def section_b_total_nol_adjustments_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 24. Add lines 11, 21, 22, 23, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_11 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_63",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_113",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_118",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_123",
        type="money",
        blank="zero",
    )
    return value(line_11 + line_21 + line_22 + line_23, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_129",
    type="money",
    mode="calculated",
    provides="section_b_total_nol_adjustments_col_d",
)
def section_b_total_nol_adjustments_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 24. Add lines 11, 21, 22, 23, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_11 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_64",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_114",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_119",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_124",
        type="money",
        blank="zero",
    )
    return value(line_11 + line_21 + line_22 + line_23, evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_130",
    type="money",
    mode="calculated",
    provides="section_b_total_nol_adjustments_col_e",
)
def section_b_total_nol_adjustments_col_e(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 24. Add lines 11, 21, 22, 23, (e) Total. Combine columns (c) and (d)."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_11 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_65",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_115",
        type="money",
        blank="zero",
    )
    line_22 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_120",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_125",
        type="money",
        blank="zero",
    )
    return value(line_11 + line_21 + line_22 + line_23, evidence=[form_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_131",
    type="money",
    mode="calculated",
    provides="section_b_current_year_nol_col_a",
)
def section_b_current_year_nol_col_a(context):
    line_3a = field(
        context, "ca.source_documents.2025_3805v.page_2.field_11", type="money"
    )
    line_3a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    line_3c_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    form_ev = embedded(
        "Line 25. Current Year N O L. Combine line 3c and line 24. If more than zero, enter 0. See instructions, (a) Enter total amounts as if you were a C A resident for entire year."
    )
    if line_3a is None:
        return no_value(evidence=[line_3a_ev, form_ev])
    if line_3a >= dollars(0):
        return value(dollars(0), evidence=[line_3a_ev, form_ev])
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_21", type="money"
    )
    if line_3c is None or line_3c >= dollars(0):
        return value(dollars(0), evidence=[line_3c_ev, form_ev])
    line_24 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_126",
        type="money",
        blank="zero",
    )
    return value(min(line_3c + line_24, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_132",
    type="money",
    mode="calculated",
    provides="section_b_current_year_nol_col_b",
)
def section_b_current_year_nol_col_b(context):
    line_3a = field(
        context, "ca.source_documents.2025_3805v.page_2.field_12", type="money"
    )
    line_3a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    line_3c_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    form_ev = embedded(
        "Line 25. Current Year N O L. Combine line 3c and line 24. If more than zero, enter 0. See instructions, (b) Enter amounts earned or received from C A sources as if you were a nonresident for the entire year."
    )
    if line_3a is None:
        return no_value(evidence=[line_3a_ev, form_ev])
    if line_3a >= dollars(0):
        return value(dollars(0), evidence=[line_3a_ev, form_ev])
    line_3c = field(
        context, "ca.source_documents.2025_3805v.page_2.field_22", type="money"
    )
    if line_3c is None or line_3c >= dollars(0):
        return value(dollars(0), evidence=[line_3c_ev, form_ev])
    line_24 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_127",
        type="money",
        blank="zero",
    )
    return value(min(line_3c + line_24, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_133",
    type="money",
    mode="calculated",
    provides="section_b_current_year_nol_col_c",
)
def section_b_current_year_nol_col_c(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 25. Current Year N O L. Combine line 3c and line 24. If more than zero, enter 0. See instructions, (c) Enter amounts earned or received during the portion of the year you were a C A resident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_3c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_23",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_128",
        type="money",
        blank="zero",
    )
    return value(min(line_3c + line_24, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_134",
    type="money",
    mode="calculated",
    provides="section_b_current_year_nol_col_d",
)
def section_b_current_year_nol_col_d(context):
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    skip_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 25. Current Year N O L. Combine line 3c and line 24. If more than zero, enter 0. See instructions, (d) Enter amounts earned or received from C A sources during the portion of the year you were a nonresident."
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return no_value(evidence=[skip_ev, form_ev])
    line_3c = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_24",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_129",
        type="money",
        blank="zero",
    )
    return value(min(line_3c + line_24, dollars(0)), evidence=[form_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_2.field_135",
    type="money",
    mode="calculated",
    provides="section_b_current_year_nol_col_e",
)
def section_b_current_year_nol_col_e(context):
    line_3a_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_15", type="money"
    )
    line_3a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Line 3a – If negative, use brackets. If positive, enter -0- here and on line 25.",
    )
    line_3c_ev = embedded(
        "Line 3c. Combine line 3a and line 3b. If negative, use brackets and continue to line 4, (e) Total. Combine columns (c) and (d)."
    )
    form_ev = embedded(
        "Line 25. Current Year N O L. Combine line 3c and line 24. If more than zero, enter 0. See instructions, (e) Total. Combine columns (c) and (d)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Column (e), line 25 – Enter the current year NOL on line 25.",
    )
    if line_3a_e is None:
        return no_value(evidence=[line_3a_ev, form_ev])
    if line_3a_e >= dollars(0):
        return value(dollars(0), evidence=[line_3a_ev, form_ev])
    line_3c_e = field(
        context, "ca.source_documents.2025_3805v.page_2.field_25", type="money"
    )
    if line_3c_e is None or line_3c_e >= dollars(0):
        return value(dollars(0), evidence=[line_3c_ev, form_ev])
    line_24_e = field(
        context,
        "ca.source_documents.2025_3805v.page_2.field_130",
        type="money",
        blank="zero",
    )
    return value(min(line_3c_e + line_24_e, dollars(0)), evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_1",
    type="money",
    mode="calculated",
    provides="part_ii_taxable_income",
)
def part_ii_taxable_income(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    form_ev = embedded("Part II, Line 1. Taxable income. See instructions.")
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )
    if not is_540nr:
        resident_ev = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0009",
            "Line 1 – Form 540 ﬁlers: Subtract 2025 Form 540, line 18 from Form 540, line 17. If negative, use brackets.",
        )
        agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
        if agi is None:
            return no_value(evidence=[form_ev, resident_ev])
        ded = semantic_value(context, "deductions", type="money", blank="zero")
        return value(agi - ded, evidence=[form_ev, resident_ev])
    nr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Form 540NR ﬁlers: Subtract 2025 Schedule CA (540NR), Part IV, line 4 from Schedule CA (540NR), Part IV, line 1. If\nnegative, use brackets.",
    )
    ca_agi = semantic_value(
        context, "adjusted_gross_income_ca_amount", type="money"
    )
    if ca_agi is None:
        return no_value(evidence=[form_ev, nr_ev])
    ca_ded = semantic_value(
        context, "ca_itemized_or_standard_deductions", type="money", blank="zero"
    )
    return value(ca_agi - ca_ded, evidence=[form_ev, nr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_2",
    type="money",
    mode="calculated",
    provides="part_ii_capital_loss_deduction",
)
def part_ii_capital_loss_deduction(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    form_ev = embedded("Line 2. Capital loss deduction included in line 1.")
    pos_ev = embedded(
        "Enter amounts on line 2 through line 5 as if they were all positive numbers."
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )
    if not is_540nr:
        resident_ev = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0009",
            "Line 2 – Form 540 ﬁlers: Enter as a positive number the net capital loss deduction from your 2025 Schedule D (540),\nline 9 or Schedule D (541), line 10.",
        )
        net_gain_or_loss = semantic_value(
            context, "capital_gain_loss.net_gain_or_loss", type="money"
        )
        if net_gain_or_loss is not None:
            if net_gain_or_loss < dollars(0):
                allowable_loss = semantic_value(
                    context,
                    "capital_gain_loss.allowable_loss",
                    type="money",
                    blank="zero",
                )
                return value(
                    abs(allowable_loss), evidence=[form_ev, pos_ev, resident_ev]
                )
            return value(dollars(0), evidence=[form_ev, pos_ev, resident_ev])
        fed_cap_gain_loss = fact(
            context,
            "capital_gain_or_loss_federal",
            type="money",
            label="Federal capital gain or (loss) (federal Form 1040, line 7)",
            description="Capital gain or (loss) from federal Form 1040, line 7 (Schedule CA (540), Part I, Section A, line 7a, column A)",
        )
        if fed_cap_gain_loss is not None and fed_cap_gain_loss < dollars(0):
            return value(
                abs(fed_cap_gain_loss), evidence=[form_ev, pos_ev, resident_ev]
            )
        return value(dollars(0), evidence=[form_ev, pos_ev, resident_ev])
    nr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Form 540NR ﬁlers: Enter your net capital loss from your 2025 Schedule CA (540NR), Part II, Section A, line 7a,\ncolumn E, determined in accordance with Schedule D (540NR).",
    )
    ca_cap_gain_loss = fact(
        context,
        "capital_gain_or_loss_ca_amount",
        type="money",
        label="California capital gain or (loss) (Schedule CA (540NR), Part II, Section A, line 7a, column E)",
        description="Net capital gain or (loss) from your 2025 Schedule CA (540NR), Part II, Section A, line 7a, column E, determined in accordance with Schedule D (540NR).",
    )
    if ca_cap_gain_loss is not None and ca_cap_gain_loss < dollars(0):
        return value(abs(ca_cap_gain_loss), evidence=[form_ev, pos_ev, nr_ev])
    return value(dollars(0), evidence=[form_ev, pos_ev, nr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_3",
    type="money",
    mode="calculated",
    provides="part_ii_disaster_loss_carryover",
)
def part_ii_disaster_loss_carryover(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    form_ev = embedded("Line 3. Disaster loss carryover included in line 1.")
    pos_ev = embedded(
        "Enter amounts on line 2 through line 5 as if they were all positive numbers."
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )
    if not is_540nr:
        resident_ev = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0009",
            "Line 3 – Form 540 ﬁlers: Enter as a positive number the disaster loss carryover deduction from your 2025 Schedule\nCA (540), Part I, Section B, line 9b1, column B or Form 541, line 15a.",
        )
        disaster_loss = semantic_value(
            context,
            "disaster_loss_deduction_subtractions",
            type="money",
            blank="zero",
        )
        return value(abs(disaster_loss), evidence=[form_ev, pos_ev, resident_ev])
    nr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Form 540NR ﬁlers: Enter the disaster loss carryover deduction amount from your 2025 Schedule CA (540NR), Part\nII, Section B, line 9b1, column E.",
    )
    disaster_loss = semantic_value(
        context,
        "disaster_loss_deduction_ca_amount",
        type="money",
        blank="zero",
    )
    return value(abs(disaster_loss), evidence=[form_ev, pos_ev, nr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_4",
    type="money",
    mode="calculated",
    provides="part_ii_nol_carryover",
)
def part_ii_nol_carryover(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    form_ev = embedded("Line 4. N O L carryover included in line 1.")
    pos_ev = embedded(
        "Enter amounts on line 2 through line 5 as if they were all positive numbers."
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )
    if not is_540nr:
        resident_ev = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0009",
            "Line 4 – Form 540 ﬁlers: Enter as a positive number the NOL carryover deduction from your 2025 Schedule CA\n(540), Part I, Section B, line 9b2, column B or Form 541, line 15a",
        )
        nol_ded = semantic_value(
            context,
            "nol_deduction_ftb_3805v_subtractions",
            type="money",
            blank="zero",
        )
        return value(abs(nol_ded), evidence=[form_ev, pos_ev, resident_ev])
    nr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Form 540NR ﬁlers: Enter the NOL carryover deduction amount from your 2025 Schedule CA (540NR), Part II,\nSection B, Section B, line 9b2, column E.",
    )
    nol_ded = fact(
        context,
        "nol_deduction_ftb_3805v_ca_amount",
        type="money",
        label="NOL carryover deduction (Schedule CA (540NR), Part II, Section B, line 9b2, column E)",
        description="NOL carryover deduction amount from your 2025 Schedule CA (540NR), Part II, Section B, line 9b2, column E.",
    )
    if nol_ded is None:
        return value(dollars(0), evidence=[form_ev, pos_ev, nr_ev])
    return value(abs(nol_ded), evidence=[form_ev, pos_ev, nr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_5",
    type="money",
    mode="user_entry",
)
def part_ii_adjustments_to_itemized_deductions(context):
    form_ev = embedded(
        "Line 5. Adjustments to itemized deductions. See instructions."
    )
    pos_ev = embedded(
        "Enter amounts on line 2 through line 5 as if they were all positive numbers."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Line 5 – Enter as a positive number the adjustments to itemized deductions, used to ﬁgure your federal NOL\ncarryover. For more information, get the instructions for federal Form 172, Net Operating Losses (NOLs) for\nIndividuals, Estates, and Trusts.",
    )
    adjustments = fact(
        context,
        "part_ii_adjustments_to_itemized_deductions",
        type="money",
        label="Adjustments to itemized deductions",
        description="Adjustments to itemized deductions used to figure your federal NOL carryover (federal Form 172), entered as a positive number.",
    )
    if adjustments is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(adjustments, evidence=[form_ev, pos_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_6",
    type="money",
    mode="calculated",
    provides="modified_taxable_income",
)
def part_ii_modified_taxable_income(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    form_ev = embedded(
        "Line 6. M T I. Combine line 1 through line 5. If line 6 is zero or less, enter 0."
    )
    mti_purpose_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Use this part to determine what your 2025 income (loss) was before taking any NOL carryover, or disaster loss\ncarryover deductions. This adjusted amount is called your MTI.",
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )

    line_5 = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_5",
        type="money",
        blank="zero",
    )

    if not is_540nr:
        resident_ev = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0009",
            "Line 1 – Form 540 ﬁlers: Subtract 2025 Form 540, line 18 from Form 540, line 17. If negative, use brackets.",
        )
        resident_cap_ev = instruction(
            "ca.source_documents.2025_3805v_instructions.section_0009",
            "Line 2 – Form 540 ﬁlers: Enter as a positive number the net capital loss deduction from your 2025 Schedule D (540),\nline 9 or Schedule D (541), line 10.",
        )
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from 2025 Form 540, line 13 (federal Form 1040 or 1040-SR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
        if fed_agi is None:
            return no_value(evidence=[form_ev, mti_purpose_ev, resident_ev])

        sub_1z = semantic_value(
            context,
            "total_wages_salaries_tips_subtractions",
            type="money",
            blank="zero",
        )
        sub_2b = fact(
            context,
            "taxable_interest_subtractions",
            type="money",
            label="Taxable interest subtractions (Schedule CA, line 2b, column B)",
            description="California subtraction adjustment for taxable interest from Schedule CA (540), Part I, Section A, line 2b, column B.",
        )
        sub_3b = fact(
            context,
            "ordinary_dividends_subtractions",
            type="money",
            label="Ordinary dividends subtractions (Schedule CA, line 3b, column B)",
            description="California subtraction adjustment for ordinary dividends from Schedule CA (540), Part I, Section A, line 3b, column B.",
        )
        sub_4b = fact(
            context,
            "taxable_ira_distributions_subtractions",
            type="money",
            label="Taxable IRA distributions subtractions (Schedule CA, line 4b, column B)",
            description="California subtraction adjustment for taxable IRA distributions from Schedule CA (540), Part I, Section A, line 4b, column B.",
        )
        sub_5b = fact(
            context,
            "taxable_pensions_and_annuities_subtractions",
            type="money",
            label="Taxable pensions and annuities subtractions (Schedule CA, line 5b, column B)",
            description="California subtraction adjustment for taxable pensions and annuities from Schedule CA (540), Part I, Section A, line 5b, column B.",
        )
        sub_6b = semantic_value(
            context,
            "taxable_social_security_benefits_subtractions",
            type="money",
            blank="zero",
        )
        sub_7a = semantic_value(
            context,
            "capital_gain_loss.schedule_ca_subtraction",
            type="money",
            blank="zero",
        )
        sub_b1 = semantic_value(
            context,
            "taxable_refunds_credits_offsets_of_state_and_local_income_taxes_subtractions",
            type="money",
            blank="zero",
        )
        sub_b3 = semantic_value(
            context,
            "schedule_ca_540.business_income_subtractions",
            type="money",
        )
        if sub_b3 is None:
            sub_b3 = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column B.",
            )
        sub_b4 = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_subtraction",
            type="money",
            blank="zero",
        )
        sub_b5 = fact(
            context,
            "rental_real_estate_royalties_partnerships_s_corporations_trusts_subtractions",
            type="money",
            label="Rental real estate, royalties, partnerships, S corporations, trusts subtractions (Schedule CA, Section B, line 5, column B)",
            description="California subtraction adjustment for rental real estate, royalties, partnerships, S corporations, and trusts from Schedule CA (540), Part I, Section B, line 5, column B.",
        )
        sub_b6 = fact(
            context,
            "farm_income_or_loss_subtractions",
            type="money",
            label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
            description="California subtraction adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column B.",
        )
        sub_b7 = semantic_value(
            context,
            "unemployment_compensation_subtractions",
            type="money",
            blank="zero",
        )
        sub_b9a = semantic_value(
            context,
            "total_other_income_subtractions",
            type="money",
            blank="zero",
        )
        sub_26 = semantic_value(
            context,
            "total_adjustments_to_income_subtractions",
            type="money",
            blank="zero",
        )

        pre_nol_col_b = (
            sub_1z
            + (sub_2b if sub_2b is not None else dollars(0))
            + (sub_3b if sub_3b is not None else dollars(0))
            + (sub_4b if sub_4b is not None else dollars(0))
            + (sub_5b if sub_5b is not None else dollars(0))
            + sub_6b
            + sub_7a
            + sub_b1
            + (sub_b3 if sub_b3 is not None else dollars(0))
            + sub_b4
            + (sub_b5 if sub_b5 is not None else dollars(0))
            + (sub_b6 if sub_b6 is not None else dollars(0))
            + sub_b7
            + sub_b9a
            - sub_26
        )
        col_c_additions = semantic_value(
            context,
            "adjusted_gross_income_additions",
            type="money",
            blank="zero",
        )
        ded = semantic_value(
            context, "deductions", type="money", blank="zero"
        )

        net_gain_or_loss = semantic_value(
            context, "capital_gain_loss.net_gain_or_loss", type="money"
        )
        if net_gain_or_loss is not None:
            if net_gain_or_loss < dollars(0):
                allowable_loss = semantic_value(
                    context,
                    "capital_gain_loss.allowable_loss",
                    type="money",
                    blank="zero",
                )
                cap_loss = abs(allowable_loss)
            else:
                cap_loss = dollars(0)
        else:
            fed_cap_gain_loss = fact(
                context,
                "capital_gain_or_loss_federal",
                type="money",
                label="Federal capital gain or (loss) (federal Form 1040, line 7)",
                description="Capital gain or (loss) from federal Form 1040, line 7 (Schedule CA (540), Part I, Section A, line 7a, column A)",
            )
            if fed_cap_gain_loss is not None and fed_cap_gain_loss < dollars(0):
                cap_loss = abs(fed_cap_gain_loss)
            else:
                cap_loss = dollars(0)

        mti = fed_agi - pre_nol_col_b + col_c_additions - ded + cap_loss + line_5
        return value(
            max(mti, dollars(0)),
            evidence=[form_ev, mti_purpose_ev, resident_ev, resident_cap_ev],
        )

    nr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Form 540NR ﬁlers: Subtract 2025 Schedule CA (540NR), Part IV, line 4 from Schedule CA (540NR), Part IV, line 1. If\nnegative, use brackets.",
    )
    nr_cap_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0009",
        "Form 540NR ﬁlers: Enter your net capital loss from your 2025 Schedule CA (540NR), Part II, Section A, line 7a,\ncolumn E, determined in accordance with Schedule D (540NR).",
    )

    wages_ca = semantic_value(context, "total_wages_ca_amount", type="money")
    interest_ca = fact(
        context,
        "taxable_interest_ca_amount",
        type="money",
        label="California taxable interest (Schedule CA (540NR), line 2b, column E)",
        description="Taxable interest from Schedule CA (540NR), Part II, Section A, line 2b, column E.",
    )
    dividends_ca = fact(
        context,
        "ordinary_dividends_ca_amount",
        type="money",
        label="California ordinary dividends (Schedule CA (540NR), line 3b, column E)",
        description="Ordinary dividends from Schedule CA (540NR), Part II, Section A, line 3b, column E.",
    )
    ira_ca = fact(
        context,
        "taxable_ira_distributions_ca_amount",
        type="money",
        label="California taxable IRA distributions (Schedule CA (540NR), line 4b, column E)",
        description="Taxable IRA distributions from Schedule CA (540NR), Part II, Section A, line 4b, column E.",
    )
    pensions_ca = fact(
        context,
        "taxable_pensions_and_annuities_ca_amount",
        type="money",
        label="California taxable pensions and annuities (Schedule CA (540NR), line 5b, column E)",
        description="Taxable pensions and annuities from Schedule CA (540NR), Part II, Section A, line 5b, column E.",
    )
    cap_gain_loss_ca = fact(
        context,
        "capital_gain_or_loss_ca_amount",
        type="money",
        label="California capital gain or (loss) (Schedule CA (540NR), Part II, Section A, line 7a, column E)",
        description="Net capital gain or (loss) from your 2025 Schedule CA (540NR), Part II, Section A, line 7a, column E, determined in accordance with Schedule D (540NR).",
    )
    alimony_ca = fact(
        context,
        "alimony_received_ca_amount",
        type="money",
        label="California alimony received (Schedule CA (540NR), Section B, line 2a, column E)",
        description="Alimony received from Schedule CA (540NR), Part II, Section B, line 2a, column E.",
    )
    business_ca = fact(
        context,
        "business_income_or_loss_ca_amount",
        type="money",
        label="California business income or (loss) (Schedule CA (540NR), Section B, line 3, column E)",
        description="Business income or (loss) from Schedule CA (540NR), Part II, Section B, line 3, column E.",
    )
    other_gains_ca = fact(
        context,
        "other_gains_or_losses_ca_amount",
        type="money",
        label="California other gains or (losses) (Schedule CA (540NR), Section B, line 4, column E)",
        description="Other gains or (losses) from Schedule CA (540NR), Part II, Section B, line 4, column E.",
    )
    rental_ca = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_ca_amount",
        type="money",
        label="California rental real estate, royalties, partnerships, S corporations, trusts (Schedule CA (540NR), Section B, line 5, column E)",
        description="Rental real estate, royalties, partnerships, S corporations, trusts, etc. from Schedule CA (540NR), Part II, Section B, line 5, column E.",
    )
    farm_ca = fact(
        context,
        "farm_income_or_loss_ca_amount",
        type="money",
        label="California farm income or (loss) (Schedule CA (540NR), Section B, line 6, column E)",
        description="Farm income or (loss) from Schedule CA (540NR), Part II, Section B, line 6, column E.",
    )
    other_income_ca = semantic_value(
        context, "total_other_income_ca_amount", type="money"
    )
    adjustments_ca = semantic_value(
        context, "total_adjustments_to_income_ca_amount", type="money"
    )

    if (
        wages_ca is None
        and interest_ca is None
        and dividends_ca is None
        and ira_ca is None
        and pensions_ca is None
        and cap_gain_loss_ca is None
        and alimony_ca is None
        and business_ca is None
        and other_gains_ca is None
        and rental_ca is None
        and farm_ca is None
        and other_income_ca is None
        and adjustments_ca is None
    ):
        return no_value(evidence=[form_ev, mti_purpose_ev, nr_ev])

    col_e = (
        (wages_ca if wages_ca is not None else dollars(0))
        + (interest_ca if interest_ca is not None else dollars(0))
        + (dividends_ca if dividends_ca is not None else dollars(0))
        + (ira_ca if ira_ca is not None else dollars(0))
        + (pensions_ca if pensions_ca is not None else dollars(0))
        + (cap_gain_loss_ca if cap_gain_loss_ca is not None else dollars(0))
        + (alimony_ca if alimony_ca is not None else dollars(0))
        + (business_ca if business_ca is not None else dollars(0))
        + (other_gains_ca if other_gains_ca is not None else dollars(0))
        + (rental_ca if rental_ca is not None else dollars(0))
        + (farm_ca if farm_ca is not None else dollars(0))
        + (other_income_ca if other_income_ca is not None else dollars(0))
        - (adjustments_ca if adjustments_ca is not None else dollars(0))
    )

    nr_fed_agi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal adjusted gross income (AGI) (Form 540NR, line 13)",
        description="Federal adjusted gross income from 2025 Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
    )
    if nr_fed_agi is None:
        nr_fed_agi = semantic_value(
            context, "adjusted_gross_income_federal_amount", type="money"
        )
    nr_fed_agi_val = nr_fed_agi if nr_fed_agi is not None else dollars(0)

    nr_additions = semantic_value(
        context,
        "nonresident_adjusted_gross_income_additions",
        type="money",
        blank="zero",
    )
    nr_sub_1z = semantic_value(
        context, "total_wages_subtractions", type="money", blank="zero"
    )
    nr_sub_2b = fact(
        context,
        "taxable_interest_subtractions",
        type="money",
        label="Taxable interest subtractions (Schedule CA, line 2b, column B)",
        description="California subtraction adjustment for taxable interest from Schedule CA (540NR), Part II, Section A, line 2b, column B.",
    )
    nr_sub_3b = fact(
        context,
        "ordinary_dividends_subtractions",
        type="money",
        label="Ordinary dividends subtractions (Schedule CA, line 3b, column B)",
        description="California subtraction adjustment for ordinary dividends from Schedule CA (540NR), Part II, Section A, line 3b, column B.",
    )
    nr_sub_4b = fact(
        context,
        "taxable_ira_distributions_subtractions",
        type="money",
        label="Taxable IRA distributions subtractions (Schedule CA, line 4b, column B)",
        description="California subtraction adjustment for taxable IRA distributions from Schedule CA (540NR), Part II, Section A, line 4b, column B.",
    )
    nr_sub_5b = fact(
        context,
        "taxable_pensions_and_annuities_subtractions",
        type="money",
        label="Taxable pensions and annuities subtractions (Schedule CA, line 5b, column B)",
        description="California subtraction adjustment for taxable pensions and annuities from Schedule CA (540NR), Part II, Section A, line 5b, column B.",
    )
    nr_sub_6b = semantic_value(
        context,
        "schedule_ca_540nr_taxable_social_security_benefits_subtractions",
        type="money",
        blank="zero",
    )
    nr_sub_7a = semantic_value(
        context,
        "capital_gain_adjustment_subtraction",
        type="money",
        blank="zero",
    )
    nr_sub_b1 = semantic_value(
        context,
        "schedule_ca_540nr_taxable_state_local_refunds_subtractions",
        type="money",
        blank="zero",
    )
    nr_sub_b3 = fact(
        context,
        "business_income_or_loss_subtractions",
        type="money",
        label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
        description="California subtraction adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column B.",
    )
    nr_sub_b4 = semantic_value(
        context,
        "ordinary_gain_or_loss_adjustment_subtraction",
        type="money",
        blank="zero",
    )
    nr_sub_b5 = fact(
        context,
        "rental_real_estate_royalties_partnerships_etc_subtractions",
        type="money",
        label="Rental real estate, royalties, partnerships, S corporations, trusts subtractions (Schedule CA (540NR), Section B, line 5, column B)",
        description="California subtraction adjustment for rental real estate, royalties, partnerships, S corporations, and trusts from Schedule CA (540NR), Part II, Section B, line 5, column B.",
    )
    nr_sub_b6 = fact(
        context,
        "farm_income_or_loss_subtractions",
        type="money",
        label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
        description="California subtraction adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column B.",
    )
    nr_sub_b7 = semantic_value(
        context,
        "ca_540nr_schedule_ca_unemployment_compensation_subtractions",
        type="money",
        blank="zero",
    )
    nr_sub_b9a = semantic_value(
        context,
        "ca_scheduleca540nr_total_other_income_subtractions",
        type="money",
        blank="zero",
    )
    nr_sub_26 = semantic_value(
        context,
        "total_adjustments_to_income_subtractions_540nr",
        type="money",
        blank="zero",
    )

    nr_pre_nol_col_b = (
        nr_sub_1z
        + (nr_sub_2b if nr_sub_2b is not None else dollars(0))
        + (nr_sub_3b if nr_sub_3b is not None else dollars(0))
        + (nr_sub_4b if nr_sub_4b is not None else dollars(0))
        + (nr_sub_5b if nr_sub_5b is not None else dollars(0))
        + nr_sub_6b
        + nr_sub_7a
        + nr_sub_b1
        + (nr_sub_b3 if nr_sub_b3 is not None else dollars(0))
        + nr_sub_b4
        + (nr_sub_b5 if nr_sub_b5 is not None else dollars(0))
        + (nr_sub_b6 if nr_sub_b6 is not None else dollars(0))
        + nr_sub_b7
        + nr_sub_b9a
        - nr_sub_26
    )
    col_d = nr_fed_agi_val + nr_additions - nr_pre_nol_col_b

    if col_d <= dollars(0) or col_e <= dollars(0):
        deduction_ratio = 0
    else:
        deduction_ratio = round_rate(min(col_e / col_d, 1), 4)

    total_deduction = semantic_value(
        context,
        "ca.form540nr.itemized_or_standard_deduction",
        type="money",
        blank="zero",
    )
    ca_deduction = round_dollars(total_deduction * deduction_ratio)

    nr_cap_loss = (
        abs(cap_gain_loss_ca)
        if cap_gain_loss_ca is not None and cap_gain_loss_ca < dollars(0)
        else dollars(0)
    )
    mti = col_e - ca_deduction + nr_cap_loss + line_5
    return value(
        max(mti, dollars(0)),
        evidence=[form_ev, mti_purpose_ev, nr_ev, nr_cap_ev],
    )


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_7",
    type="money",
    mode="calculated",
    provides="part_iii_mti_available_balance",
)
def part_iii_mti_available_balance(context):
    mti = field(
        context, "ca.source_documents.2025_3805v.page_3.field_6", type="money"
    )
    form_ev = embedded(
        "Part III, Line 1.  MT I from Part II, line 6. If your net business income is $1,000,000 or more and modified adjusted gross income (AGI) is $1,000,000 or more for the taxable year, see instructions, (g) Available balance."
    )
    line_1_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Line 1 – Enter the MTI from Part II, line 6. This is the maximum NOL carryover deduction you are allowed for 2025.",
    )
    suspension_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "The NOL carryover deduction is suspended for the 2024, 2025, and 2026 taxable years, if your net business income is\n$1,000,000 or more and modiﬁed AGI is $1,000,000 or more. Net business income is reﬂected, respectively, on\nSchedule CA (540/540NR), Section B, line 3, line 4, and line 6 as adjusted by Column B (subtractions) and Column C\n(additions); the federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, using\nCalifornia amounts; and the federal Form 4797, Sales of Business Property, line 9, using California amounts. Modiﬁed\nAGI is reﬂected on the Form 540, line 13 and Form 540NR, line 13 without regard to the federal NOL carryover\ndeduction. You may continue to compute and carryover an NOL during the suspension period.\n\nHowever, taxpayers with net business income or modiﬁed AGI of less than $1,000,000 or with disaster loss\ncarryovers are not aﬀected by the NOL suspension rules.",
    )
    if mti is None:
        return no_value(evidence=[form_ev, line_1_ev])
    if mti <= dollars(0):
        return value(dollars(0), evidence=[form_ev, line_1_ev])

    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )

    if not is_540nr:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from 2025 Form 540, line 13 (federal Form 1040 or 1040-SR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal",
            type="money",
            label="Federal net operating loss (Schedule CA (540), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540), Part I, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )
    else:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (Form 540NR, line 13)",
            description="Federal adjusted gross income from 2025 Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal_amount",
            type="money",
            label="Federal net operating loss (Schedule CA (540NR), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540NR), Part II, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context,
                "schedule_ca_540nr_federal_net_operating_loss_additions",
                type="money",
            )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )

    modified_agi = (fed_agi if fed_agi is not None else dollars(0)) + (
        abs(fed_nol) if fed_nol is not None else dollars(0)
    )
    if modified_agi < dollars(1000000):
        return value(mti, evidence=[form_ev, line_1_ev, suspension_ev])

    if not is_540nr:
        bus_fed = fact(
            context,
            "business_income_or_loss_federal",
            type="money",
            label="Business income or (loss) (Schedule CA (540), Section B, line 3, column A)",
            description="Federal business income or (loss) from Schedule CA (540), Part I, Section B, line 3, column A.",
        )
        bus_sub = semantic_value(
            context,
            "schedule_ca_540.business_income_subtractions",
            type="money",
        )
        if bus_sub is None:
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column B.",
            )
        bus_add = semantic_value(
            context,
            "schedule_ca_540.business_income_additions",
            type="money",
        )
        if bus_add is None:
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column C.",
            )
        line_3_ca = (
            (bus_fed if bus_fed is not None else dollars(0))
            - (bus_sub if bus_sub is not None else dollars(0))
            + (bus_add if bus_add is not None else dollars(0))
        )

        other_gains_fed = fact(
            context,
            "other_gains_or_losses_federal",
            type="money",
            label="Other gains or (losses) (Schedule CA (540), Section B, line 4, column A)",
            description="Federal other gains or (losses) from Schedule CA (540), Part I, Section B, line 4, column A.",
        )
        other_gains_sub = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_subtraction",
            type="money",
            blank="zero",
        )
        other_gains_add = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_addition",
            type="money",
            blank="zero",
        )
        line_4_ca = (
            (other_gains_fed if other_gains_fed is not None else dollars(0))
            - other_gains_sub
            + other_gains_add
        )

        farm_fed = fact(
            context,
            "farm_income_or_loss_federal",
            type="money",
            label="Farm income or (loss) (Schedule CA (540), Section B, line 6, column A)",
            description="Federal farm income or (loss) from Schedule CA (540), Part I, Section B, line 6, column A.",
        )
        farm_sub = fact(
            context,
            "farm_income_or_loss_subtractions",
            type="money",
            label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
            description="California subtraction adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column B.",
        )
        farm_add = fact(
            context,
            "farm_income_or_loss_additions",
            type="money",
            label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
            description="California addition adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column C.",
        )
        line_6_ca = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_sub if farm_sub is not None else dollars(0))
            + (farm_add if farm_add is not None else dollars(0))
        )
    else:
        line_3_ca = semantic_value(
            context, "business_income_or_loss_ca_law_amount", type="money"
        )
        if line_3_ca is None:
            bus_fed = fact(
                context,
                "business_income_or_loss_federal_amount",
                type="money",
                label="Business income or (loss) (Schedule CA (540NR), Section B, line 3, column A)",
                description="Federal business income or (loss) from Schedule CA (540NR), Part II, Section B, line 3, column A.",
            )
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column B.",
            )
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column C.",
            )
            line_3_ca = (
                (bus_fed if bus_fed is not None else dollars(0))
                - (bus_sub if bus_sub is not None else dollars(0))
                + (bus_add if bus_add is not None else dollars(0))
            )

        line_4_ca = semantic_value(
            context, "other_gains_or_losses_ca_law_amount", type="money"
        )
        if line_4_ca is None:
            other_gains_fed = fact(
                context,
                "other_gains_or_losses_federal_amount",
                type="money",
                label="Other gains or (losses) (Schedule CA (540NR), Section B, line 4, column A)",
                description="Federal other gains or (losses) from Schedule CA (540NR), Part II, Section B, line 4, column A.",
            )
            other_gains_sub = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_subtraction",
                type="money",
                blank="zero",
            )
            other_gains_add = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_addition",
                type="money",
                blank="zero",
            )
            line_4_ca = (
                (other_gains_fed if other_gains_fed is not None else dollars(0))
                - other_gains_sub
                + other_gains_add
            )

        line_6_ca = semantic_value(
            context, "farm_income_or_loss_ca_law_amount", type="money"
        )
        if line_6_ca is None:
            farm_fed = fact(
                context,
                "farm_income_or_loss_federal_amount",
                type="money",
                label="Farm income or (loss) (Schedule CA (540NR), Section B, line 6, column A)",
                description="Federal farm income or (loss) from Schedule CA (540NR), Part II, Section B, line 6, column A.",
            )
            farm_sub = fact(
                context,
                "farm_income_or_loss_subtractions",
                type="money",
                label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
                description="California subtraction adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column B.",
            )
            farm_add = fact(
                context,
                "farm_income_or_loss_additions",
                type="money",
                label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
                description="California addition adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column C.",
            )
            line_6_ca = (
                (farm_fed if farm_fed is not None else dollars(0))
                - (farm_sub if farm_sub is not None else dollars(0))
                + (farm_add if farm_add is not None else dollars(0))
            )

    sched_e_ca = fact(
        context,
        "federal_schedule_e_lines_26_32_40_ca_amounts",
        type="money",
        label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)",
        description="Combined total of federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, figured using California amounts.",
    )
    form_4797_line_9_ca = semantic_value(
        context, "net_irc_section_1231_gain", type="money"
    )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = semantic_value(
            context, "section_1231_gain_or_loss", type="money"
        )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = fact(
            context,
            "federal_form_4797_line_9_ca_amount",
            type="money",
            label="Federal Form 4797, line 9 (California amount)",
            description="Amount from federal Form 4797, Sales of Business Property, line 9, figured using California amounts (when California Schedule D-1 is not filed).",
        )

    net_business_income = (
        line_3_ca
        + line_4_ca
        + line_6_ca
        + (sched_e_ca if sched_e_ca is not None else dollars(0))
        + (
            form_4797_line_9_ca
            if form_4797_line_9_ca is not None
            else dollars(0)
        )
    )
    if net_business_income < dollars(1000000):
        return value(mti, evidence=[form_ev, line_1_ev, suspension_ev])

    row_1_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_10", type="text"
    )
    row_2_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_18", type="text"
    )
    row_3_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_26", type="text"
    )
    row_4_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_34", type="text"
    )
    current_yr_disaster = fact(
        context,
        "declared_disaster_loss_included",
        type="money",
        label="2025 declared disaster loss included in line 3a",
    )
    sec_b_dis_b = fact(
        context,
        "section_b_declared_disaster_loss_included_col_b",
        type="money",
        label="2025 declared disaster loss (Section B, col. (b))",
    )
    sec_b_dis_c = fact(
        context,
        "section_b_declared_disaster_loss_included_col_c",
        type="money",
        label="2025 declared disaster loss (Section B, col. (c))",
    )
    sec_b_dis_d = fact(
        context,
        "section_b_declared_disaster_loss_included_col_d",
        type="money",
        label="2025 declared disaster loss (Section B, col. (d))",
    )
    has_curr_disaster = (
        (current_yr_disaster is not None and current_yr_disaster > dollars(0))
        or (sec_b_dis_b is not None and sec_b_dis_b > dollars(0))
        or (sec_b_dis_c is not None and sec_b_dis_c > dollars(0))
        or (sec_b_dis_d is not None and sec_b_dis_d > dollars(0))
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    if (
        row_1_type in disaster_types
        or row_2_type in disaster_types
        or row_3_type in disaster_types
        or row_4_type in disaster_types
        or has_curr_disaster
    ):
        return value(mti, evidence=[form_ev, line_1_ev, suspension_ev])
    return value(dollars(0), evidence=[form_ev, line_1_ev, suspension_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_8",
    type="text",
    mode="user_entry",
)
def prior_year_nol_year_of_loss_row_1(context):
    form_ev = embedded("Prior Year N O Ls, Line 2. (a) Year of loss (yyyy) (1).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (a) – Enter the years, earliest ﬁrst, the loss was incurred.",
    )
    year_of_loss = fact(
        context,
        "prior_year_nol_year_of_loss_row_1",
        type="text",
        label="Prior year NOL (row 1) — Year of loss (yyyy)",
        description="Year the prior year NOL or disaster loss was incurred, entered earliest first (Part III, line 2, row 1, column (a)).",
    )
    if year_of_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(year_of_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_9",
    type="text",
    mode="user_entry",
)
def prior_year_nol_code_row_1(context):
    form_ev = embedded("Line 2. (b) Code See instructions (1).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (b) – If the loss is from a new business or eligible small business, enter the Standard Industrial Classiﬁcation\n(SIC) Code for the new business or eligible small business from the SIC Manual.\n\nIf this is a farming enterprise, enter the agricultural activity code from federal Schedule F (Form 1040), Proﬁt or Loss\nFrom Farming.\n\nIf the loss is from a pass-through entity, such as a partnership, S corporation, or limited liability company (LLC), enter\nthe partnership’s FEIN, the California corporation number, or the LLC’s California Secretary of State ﬁle number from\nSchedules K-1 (100S, 565, or 568), Share of Income, Deductions, Credits, etc.\n\nIf the loss is due to a disaster, enter the disaster code from the Declared Disasters list.",
    )
    code = fact(
        context,
        "prior_year_nol_code_row_1",
        type="text",
        label="Prior year NOL (row 1) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number), or disaster code from the Declared Disasters list (Part III, line 2, row 1, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_10",
    type="text",
    mode="user_entry",
)
def prior_year_nol_type_row_1(context):
    form_ev = embedded("Line 2. (c) Type of N O L See below (1).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (c) – Enter the type of NOL from the NOL Carryover table at the end of these instructions.",
    )
    nol_type = fact(
        context,
        "prior_year_nol_type_row_1",
        type="text",
        label="Prior year NOL (row 1) — Type of NOL (GEN, NB, ESB, or DIS)",
        description="Type of prior year NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS) (Part III, line 2, row 1, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_11",
    type="money",
    mode="user_entry",
)
def prior_year_nol_initial_loss_row_1(context):
    form_ev = embedded("Line 2. (d) Initial loss (1).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (d) – Enter the Current Year NOL amount related to the Year of loss you entered in column (a) on the same\nline.",
    )
    initial_loss = fact(
        context,
        "prior_year_nol_initial_loss_row_1",
        type="money",
        label="Prior year NOL (row 1) — Initial loss",
        description="Initial NOL amount related to the year of loss in column (a) from Part I, line 25 of the loss year's form FTB 3805V (Part III, line 2, row 1, column (d)).",
    )
    if initial_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(initial_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_12",
    type="money",
    mode="user_entry",
)
def prior_year_nol_carryover_from_prior_year_row_1(context):
    form_ev = embedded("Line 2. (e) Carryover from 2024 (1).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (e) – Enter the amount from your 2024 form FTB 3805V, Part III, column (h).",
    )
    carryover = fact(
        context,
        "prior_year_nol_carryover_from_prior_year_row_1",
        type="money",
        label="Prior year NOL (row 1) — Carryover from 2024",
        description="Carryover from your 2024 form FTB 3805V, Part III, column (h) (Part III, line 2, row 1, column (e)).",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_13",
    type="money",
    mode="calculated",
    provides="prior_year_nol_amount_used_row_1",
)
def prior_year_nol_amount_used_row_1(context):
    form_ev = embedded("Line 2. (f) Amount used in 2025 (1).")
    col_f_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (f) – Enter the smaller of the amount in column (e) or the balance in column (g). If column (g) of the previous\nline has been reduced to zero, your remaining NOL carryover may be eligible for carryover to 2026.",
    )
    suspension_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "The NOL carryover deduction is suspended for the 2024, 2025, and 2026 taxable years, if your net business income is\n$1,000,000 or more and modiﬁed AGI is $1,000,000 or more. Net business income is reﬂected, respectively, on\nSchedule CA (540/540NR), Section B, line 3, line 4, and line 6 as adjusted by Column B (subtractions) and Column C\n(additions); the federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, using\nCalifornia amounts; and the federal Form 4797, Sales of Business Property, line 9, using California amounts. Modiﬁed\nAGI is reﬂected on the Form 540, line 13 and Form 540NR, line 13 without regard to the federal NOL carryover\ndeduction. You may continue to compute and carryover an NOL during the suspension period.\n\nHowever, taxpayers with net business income or modiﬁed AGI of less than $1,000,000 or with disaster loss\ncarryovers are not aﬀected by the NOL suspension rules.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_12", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if col_e <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
    )
    if prev_balance is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if prev_balance <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    row_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_10", type="text"
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    if row_type in disaster_types:
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )

    if not is_540nr:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from 2025 Form 540, line 13 (federal Form 1040 or 1040-SR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal",
            type="money",
            label="Federal net operating loss (Schedule CA (540), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540), Part I, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )
    else:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (Form 540NR, line 13)",
            description="Federal adjusted gross income from 2025 Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal_amount",
            type="money",
            label="Federal net operating loss (Schedule CA (540NR), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540NR), Part II, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context,
                "schedule_ca_540nr_federal_net_operating_loss_additions",
                type="money",
            )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )

    modified_agi = (fed_agi if fed_agi is not None else dollars(0)) + (
        abs(fed_nol) if fed_nol is not None else dollars(0)
    )
    if modified_agi < dollars(1000000):
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    if not is_540nr:
        bus_fed = fact(
            context,
            "business_income_or_loss_federal",
            type="money",
            label="Business income or (loss) (Schedule CA (540), Section B, line 3, column A)",
            description="Federal business income or (loss) from Schedule CA (540), Part I, Section B, line 3, column A.",
        )
        bus_sub = semantic_value(
            context,
            "schedule_ca_540.business_income_subtractions",
            type="money",
        )
        if bus_sub is None:
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column B.",
            )
        bus_add = semantic_value(
            context,
            "schedule_ca_540.business_income_additions",
            type="money",
        )
        if bus_add is None:
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column C.",
            )
        line_3_ca = (
            (bus_fed if bus_fed is not None else dollars(0))
            - (bus_sub if bus_sub is not None else dollars(0))
            + (bus_add if bus_add is not None else dollars(0))
        )

        other_gains_fed = fact(
            context,
            "other_gains_or_losses_federal",
            type="money",
            label="Other gains or (losses) (Schedule CA (540), Section B, line 4, column A)",
            description="Federal other gains or (losses) from Schedule CA (540), Part I, Section B, line 4, column A.",
        )
        other_gains_sub = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_subtraction",
            type="money",
            blank="zero",
        )
        other_gains_add = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_addition",
            type="money",
            blank="zero",
        )
        line_4_ca = (
            (other_gains_fed if other_gains_fed is not None else dollars(0))
            - other_gains_sub
            + other_gains_add
        )

        farm_fed = fact(
            context,
            "farm_income_or_loss_federal",
            type="money",
            label="Farm income or (loss) (Schedule CA (540), Section B, line 6, column A)",
            description="Federal farm income or (loss) from Schedule CA (540), Part I, Section B, line 6, column A.",
        )
        farm_sub = fact(
            context,
            "farm_income_or_loss_subtractions",
            type="money",
            label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
            description="California subtraction adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column B.",
        )
        farm_add = fact(
            context,
            "farm_income_or_loss_additions",
            type="money",
            label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
            description="California addition adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column C.",
        )
        line_6_ca = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_sub if farm_sub is not None else dollars(0))
            + (farm_add if farm_add is not None else dollars(0))
        )
    else:
        line_3_ca = semantic_value(
            context, "business_income_or_loss_ca_law_amount", type="money"
        )
        if line_3_ca is None:
            bus_fed = fact(
                context,
                "business_income_or_loss_federal_amount",
                type="money",
                label="Business income or (loss) (Schedule CA (540NR), Section B, line 3, column A)",
                description="Federal business income or (loss) from Schedule CA (540NR), Part II, Section B, line 3, column A.",
            )
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column B.",
            )
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column C.",
            )
            line_3_ca = (
                (bus_fed if bus_fed is not None else dollars(0))
                - (bus_sub if bus_sub is not None else dollars(0))
                + (bus_add if bus_add is not None else dollars(0))
            )

        line_4_ca = semantic_value(
            context, "other_gains_or_losses_ca_law_amount", type="money"
        )
        if line_4_ca is None:
            other_gains_fed = fact(
                context,
                "other_gains_or_losses_federal_amount",
                type="money",
                label="Other gains or (losses) (Schedule CA (540NR), Section B, line 4, column A)",
                description="Federal other gains or (losses) from Schedule CA (540NR), Part II, Section B, line 4, column A.",
            )
            other_gains_sub = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_subtraction",
                type="money",
                blank="zero",
            )
            other_gains_add = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_addition",
                type="money",
                blank="zero",
            )
            line_4_ca = (
                (other_gains_fed if other_gains_fed is not None else dollars(0))
                - other_gains_sub
                + other_gains_add
            )

        line_6_ca = semantic_value(
            context, "farm_income_or_loss_ca_law_amount", type="money"
        )
        if line_6_ca is None:
            farm_fed = fact(
                context,
                "farm_income_or_loss_federal_amount",
                type="money",
                label="Farm income or (loss) (Schedule CA (540NR), Section B, line 6, column A)",
                description="Federal farm income or (loss) from Schedule CA (540NR), Part II, Section B, line 6, column A.",
            )
            farm_sub = fact(
                context,
                "farm_income_or_loss_subtractions",
                type="money",
                label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
                description="California subtraction adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column B.",
            )
            farm_add = fact(
                context,
                "farm_income_or_loss_additions",
                type="money",
                label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
                description="California addition adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column C.",
            )
            line_6_ca = (
                (farm_fed if farm_fed is not None else dollars(0))
                - (farm_sub if farm_sub is not None else dollars(0))
                + (farm_add if farm_add is not None else dollars(0))
            )

    sched_e_ca = fact(
        context,
        "federal_schedule_e_lines_26_32_40_ca_amounts",
        type="money",
        label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)",
        description="Combined total of federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, figured using California amounts.",
    )
    form_4797_line_9_ca = semantic_value(
        context, "net_irc_section_1231_gain", type="money"
    )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = semantic_value(
            context, "section_1231_gain_or_loss", type="money"
        )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = fact(
            context,
            "federal_form_4797_line_9_ca_amount",
            type="money",
            label="Federal Form 4797, line 9 (California amount)",
            description="Amount from federal Form 4797, Sales of Business Property, line 9, figured using California amounts (when California Schedule D-1 is not filed).",
        )

    net_business_income = (
        line_3_ca
        + line_4_ca
        + line_6_ca
        + (sched_e_ca if sched_e_ca is not None else dollars(0))
        + (
            form_4797_line_9_ca
            if form_4797_line_9_ca is not None
            else dollars(0)
        )
    )
    if net_business_income >= dollars(1000000):
        return value(dollars(0), evidence=[form_ev, col_f_ev, suspension_ev])
    return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_14",
    type="money",
    mode="calculated",
    provides="prior_year_nol_available_balance_row_1",
)
def prior_year_nol_available_balance_row_1(context):
    form_ev = embedded("Line 2. (g) Available balance (1).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (g) – Subtract column (f) from the balance in column (g) of the previous line and enter the result.",
    )
    col_f = field(
        context, "ca.source_documents.2025_3805v.page_3.field_13", type="money"
    )
    if col_f is None:
        return no_value(evidence=[form_ev, instr_ev])
    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
    )
    if prev_balance is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(max(prev_balance - col_f, dollars(0)), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_15",
    type="money",
    mode="calculated",
    provides="prior_year_nol_carryover_to_subsequent_year_row_1",
)
def prior_year_nol_carryover_to_subsequent_year_row_1(context):
    form_ev = embedded(
        "Line 2. (h) Carryover to 2026 column (e) minus column (f) (1)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (h) – Subtract the amount in column (f) from the amount in column (e) and enter the result.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_12", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, instr_ev])
    col_f = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_13",
        type="money",
        blank="zero",
    )
    return value(max(col_e - col_f, dollars(0)), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_16",
    type="text",
    mode="user_entry",
)
def prior_year_nol_year_of_loss_row_2(context):
    form_ev = embedded("Line 2. (a) Year of loss (yyyy) (2).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (a) – Enter the years, earliest ﬁrst, the loss was incurred.",
    )
    year_of_loss = fact(
        context,
        "prior_year_nol_year_of_loss_row_2",
        type="text",
        label="Prior year NOL (row 2) — Year of loss (yyyy)",
        description="Year the prior year NOL or disaster loss was incurred, entered earliest first (Part III, line 2, row 2, column (a)).",
    )
    if year_of_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(year_of_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_17",
    type="text",
    mode="user_entry",
)
def prior_year_nol_code_row_2(context):
    form_ev = embedded("Line 2. (b) Code See instructions (2).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (b) – If the loss is from a new business or eligible small business, enter the Standard Industrial Classiﬁcation\n(SIC) Code for the new business or eligible small business from the SIC Manual.\n\nIf this is a farming enterprise, enter the agricultural activity code from federal Schedule F (Form 1040), Proﬁt or Loss\nFrom Farming.\n\nIf the loss is from a pass-through entity, such as a partnership, S corporation, or limited liability company (LLC), enter\nthe partnership’s FEIN, the California corporation number, or the LLC’s California Secretary of State ﬁle number from\nSchedules K-1 (100S, 565, or 568), Share of Income, Deductions, Credits, etc.\n\nIf the loss is due to a disaster, enter the disaster code from the Declared Disasters list.",
    )
    code = fact(
        context,
        "prior_year_nol_code_row_2",
        type="text",
        label="Prior year NOL (row 2) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number), or disaster code from the Declared Disasters list (Part III, line 2, row 2, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_18",
    type="text",
    mode="user_entry",
)
def prior_year_nol_type_row_2(context):
    form_ev = embedded("Line 2. (c) Type of N O L See below (2).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (c) – Enter the type of NOL from the NOL Carryover table at the end of these instructions.",
    )
    nol_type = fact(
        context,
        "prior_year_nol_type_row_2",
        type="text",
        label="Prior year NOL (row 2) — Type of NOL (GEN, NB, ESB, or DIS)",
        description="Type of prior year NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS) (Part III, line 2, row 2, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_19",
    type="money",
    mode="user_entry",
)
def prior_year_nol_initial_loss_row_2(context):
    form_ev = embedded("Line 2. (d) Initial loss (2).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (d) – Enter the Current Year NOL amount related to the Year of loss you entered in column (a) on the same\nline.",
    )
    initial_loss = fact(
        context,
        "prior_year_nol_initial_loss_row_2",
        type="money",
        label="Prior year NOL (row 2) — Initial loss",
        description="Initial NOL amount related to the year of loss in column (a) from Part I, line 25 of the loss year's form FTB 3805V (Part III, line 2, row 2, column (d)).",
    )
    if initial_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(initial_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_20",
    type="money",
    mode="user_entry",
)
def prior_year_nol_carryover_from_prior_year_row_2(context):
    form_ev = embedded("Line 2. (e) Carryover from 2024 (2).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (e) – Enter the amount from your 2024 form FTB 3805V, Part III, column (h).",
    )
    carryover = fact(
        context,
        "prior_year_nol_carryover_from_prior_year_row_2",
        type="money",
        label="Prior year NOL (row 2) — Carryover from 2024",
        description="Carryover from your 2024 form FTB 3805V, Part III, column (h) (Part III, line 2, row 2, column (e)).",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_21",
    type="money",
    mode="calculated",
    provides="prior_year_nol_amount_used_row_2",
)
def prior_year_nol_amount_used_row_2(context):
    form_ev = embedded("Line 2. (f) Amount used in 2025 (2).")
    col_f_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (f) – Enter the smaller of the amount in column (e) or the balance in column (g). If column (g) of the previous\nline has been reduced to zero, your remaining NOL carryover may be eligible for carryover to 2026.",
    )
    suspension_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "The NOL carryover deduction is suspended for the 2024, 2025, and 2026 taxable years, if your net business income is\n$1,000,000 or more and modiﬁed AGI is $1,000,000 or more. Net business income is reﬂected, respectively, on\nSchedule CA (540/540NR), Section B, line 3, line 4, and line 6 as adjusted by Column B (subtractions) and Column C\n(additions); the federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, using\nCalifornia amounts; and the federal Form 4797, Sales of Business Property, line 9, using California amounts. Modiﬁed\nAGI is reﬂected on the Form 540, line 13 and Form 540NR, line 13 without regard to the federal NOL carryover\ndeduction. You may continue to compute and carryover an NOL during the suspension period.\n\nHowever, taxpayers with net business income or modiﬁed AGI of less than $1,000,000 or with disaster loss\ncarryovers are not aﬀected by the NOL suspension rules.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_20", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if col_e <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if prev_balance <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    row_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_18", type="text"
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    if row_type in disaster_types:
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )

    if not is_540nr:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from 2025 Form 540, line 13 (federal Form 1040 or 1040-SR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal",
            type="money",
            label="Federal net operating loss (Schedule CA (540), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540), Part I, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )
    else:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (Form 540NR, line 13)",
            description="Federal adjusted gross income from 2025 Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal_amount",
            type="money",
            label="Federal net operating loss (Schedule CA (540NR), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540NR), Part II, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context,
                "schedule_ca_540nr_federal_net_operating_loss_additions",
                type="money",
            )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )

    modified_agi = (fed_agi if fed_agi is not None else dollars(0)) + (
        abs(fed_nol) if fed_nol is not None else dollars(0)
    )
    if modified_agi < dollars(1000000):
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    if not is_540nr:
        bus_fed = fact(
            context,
            "business_income_or_loss_federal",
            type="money",
            label="Business income or (loss) (Schedule CA (540), Section B, line 3, column A)",
            description="Federal business income or (loss) from Schedule CA (540), Part I, Section B, line 3, column A.",
        )
        bus_sub = semantic_value(
            context,
            "schedule_ca_540.business_income_subtractions",
            type="money",
        )
        if bus_sub is None:
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column B.",
            )
        bus_add = semantic_value(
            context,
            "schedule_ca_540.business_income_additions",
            type="money",
        )
        if bus_add is None:
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column C.",
            )
        line_3_ca = (
            (bus_fed if bus_fed is not None else dollars(0))
            - (bus_sub if bus_sub is not None else dollars(0))
            + (bus_add if bus_add is not None else dollars(0))
        )

        other_gains_fed = fact(
            context,
            "other_gains_or_losses_federal",
            type="money",
            label="Other gains or (losses) (Schedule CA (540), Section B, line 4, column A)",
            description="Federal other gains or (losses) from Schedule CA (540), Part I, Section B, line 4, column A.",
        )
        other_gains_sub = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_subtraction",
            type="money",
            blank="zero",
        )
        other_gains_add = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_addition",
            type="money",
            blank="zero",
        )
        line_4_ca = (
            (other_gains_fed if other_gains_fed is not None else dollars(0))
            - other_gains_sub
            + other_gains_add
        )

        farm_fed = fact(
            context,
            "farm_income_or_loss_federal",
            type="money",
            label="Farm income or (loss) (Schedule CA (540), Section B, line 6, column A)",
            description="Federal farm income or (loss) from Schedule CA (540), Part I, Section B, line 6, column A.",
        )
        farm_sub = fact(
            context,
            "farm_income_or_loss_subtractions",
            type="money",
            label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
            description="California subtraction adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column B.",
        )
        farm_add = fact(
            context,
            "farm_income_or_loss_additions",
            type="money",
            label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
            description="California addition adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column C.",
        )
        line_6_ca = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_sub if farm_sub is not None else dollars(0))
            + (farm_add if farm_add is not None else dollars(0))
        )
    else:
        line_3_ca = semantic_value(
            context, "business_income_or_loss_ca_law_amount", type="money"
        )
        if line_3_ca is None:
            bus_fed = fact(
                context,
                "business_income_or_loss_federal_amount",
                type="money",
                label="Business income or (loss) (Schedule CA (540NR), Section B, line 3, column A)",
                description="Federal business income or (loss) from Schedule CA (540NR), Part II, Section B, line 3, column A.",
            )
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column B.",
            )
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column C.",
            )
            line_3_ca = (
                (bus_fed if bus_fed is not None else dollars(0))
                - (bus_sub if bus_sub is not None else dollars(0))
                + (bus_add if bus_add is not None else dollars(0))
            )

        line_4_ca = semantic_value(
            context, "other_gains_or_losses_ca_law_amount", type="money"
        )
        if line_4_ca is None:
            other_gains_fed = fact(
                context,
                "other_gains_or_losses_federal_amount",
                type="money",
                label="Other gains or (losses) (Schedule CA (540NR), Section B, line 4, column A)",
                description="Federal other gains or (losses) from Schedule CA (540NR), Part II, Section B, line 4, column A.",
            )
            other_gains_sub = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_subtraction",
                type="money",
                blank="zero",
            )
            other_gains_add = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_addition",
                type="money",
                blank="zero",
            )
            line_4_ca = (
                (other_gains_fed if other_gains_fed is not None else dollars(0))
                - other_gains_sub
                + other_gains_add
            )

        line_6_ca = semantic_value(
            context, "farm_income_or_loss_ca_law_amount", type="money"
        )
        if line_6_ca is None:
            farm_fed = fact(
                context,
                "farm_income_or_loss_federal_amount",
                type="money",
                label="Farm income or (loss) (Schedule CA (540NR), Section B, line 6, column A)",
                description="Federal farm income or (loss) from Schedule CA (540NR), Part II, Section B, line 6, column A.",
            )
            farm_sub = fact(
                context,
                "farm_income_or_loss_subtractions",
                type="money",
                label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
                description="California subtraction adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column B.",
            )
            farm_add = fact(
                context,
                "farm_income_or_loss_additions",
                type="money",
                label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
                description="California addition adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column C.",
            )
            line_6_ca = (
                (farm_fed if farm_fed is not None else dollars(0))
                - (farm_sub if farm_sub is not None else dollars(0))
                + (farm_add if farm_add is not None else dollars(0))
            )

    sched_e_ca = fact(
        context,
        "federal_schedule_e_lines_26_32_40_ca_amounts",
        type="money",
        label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)",
        description="Combined total of federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, figured using California amounts.",
    )
    form_4797_line_9_ca = semantic_value(
        context, "net_irc_section_1231_gain", type="money"
    )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = semantic_value(
            context, "section_1231_gain_or_loss", type="money"
        )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = fact(
            context,
            "federal_form_4797_line_9_ca_amount",
            type="money",
            label="Federal Form 4797, line 9 (California amount)",
            description="Amount from federal Form 4797, Sales of Business Property, line 9, figured using California amounts (when California Schedule D-1 is not filed).",
        )

    net_business_income = (
        line_3_ca
        + line_4_ca
        + line_6_ca
        + (sched_e_ca if sched_e_ca is not None else dollars(0))
        + (
            form_4797_line_9_ca
            if form_4797_line_9_ca is not None
            else dollars(0)
        )
    )
    if net_business_income >= dollars(1000000):
        return value(dollars(0), evidence=[form_ev, col_f_ev, suspension_ev])
    return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_22",
    type="money",
    mode="calculated",
    provides="prior_year_nol_available_balance_row_2",
)
def prior_year_nol_available_balance_row_2(context):
    form_ev = embedded("Line 2. (g) Available balance (2).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (g) – Subtract column (f) from the balance in column (g) of the previous line and enter the result.",
    )
    col_f = field(
        context, "ca.source_documents.2025_3805v.page_3.field_21", type="money"
    )
    if col_f is None:
        return no_value(evidence=[form_ev, instr_ev])
    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(max(prev_balance - col_f, dollars(0)), evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_23",
    type="money",
    mode="calculated",
    provides="prior_year_nol_carryover_to_subsequent_year_row_2",
)
def prior_year_nol_carryover_to_subsequent_year_row_2(context):
    form_ev = embedded(
        "Line 2. (h) Carryover to 2026 column (e) minus column (f) (2)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (h) – Subtract the amount in column (f) from the amount in column (e) and enter the result.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_20", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, instr_ev])
    col_f = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_21",
        type="money",
        blank="zero",
    )
    return value(max(col_e - col_f, dollars(0)), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_24",
    type="text",
    mode="user_entry",
)
def prior_year_nol_year_of_loss_row_3(context):
    form_ev = embedded("Line 2. (a) Year of loss (yyyy) (3).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (a) – Enter the years, earliest ﬁrst, the loss was incurred.",
    )
    year_of_loss = fact(
        context,
        "prior_year_nol_year_of_loss_row_3",
        type="text",
        label="Prior year NOL (row 3) — Year of loss (yyyy)",
        description="Year the prior year NOL or disaster loss was incurred, entered earliest first (Part III, line 2, row 3, column (a)).",
    )
    if year_of_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(year_of_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_25",
    type="text",
    mode="user_entry",
)
def prior_year_nol_code_row_3(context):
    form_ev = embedded("Line 2. (b) Code See instructions (3).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (b) – If the loss is from a new business or eligible small business, enter the Standard Industrial Classiﬁcation\n(SIC) Code for the new business or eligible small business from the SIC Manual.\n\nIf this is a farming enterprise, enter the agricultural activity code from federal Schedule F (Form 1040), Proﬁt or Loss\nFrom Farming.\n\nIf the loss is from a pass-through entity, such as a partnership, S corporation, or limited liability company (LLC), enter\nthe partnership’s FEIN, the California corporation number, or the LLC’s California Secretary of State ﬁle number from\nSchedules K-1 (100S, 565, or 568), Share of Income, Deductions, Credits, etc.\n\nIf the loss is due to a disaster, enter the disaster code from the Declared Disasters list.",
    )
    code = fact(
        context,
        "prior_year_nol_code_row_3",
        type="text",
        label="Prior year NOL (row 3) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number), or disaster code from the Declared Disasters list (Part III, line 2, row 3, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_26",
    type="text",
    mode="user_entry",
)
def prior_year_nol_type_row_3(context):
    form_ev = embedded("Line 2. (c) Type of N O L See below (3).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (c) – Enter the type of NOL from the NOL Carryover table at the end of these instructions.",
    )
    nol_type = fact(
        context,
        "prior_year_nol_type_row_3",
        type="text",
        label="Prior year NOL (row 3) — Type of NOL (GEN, NB, ESB, or DIS)",
        description="Type of prior year NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS) (Part III, line 2, row 3, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_27",
    type="money",
    mode="user_entry",
)
def prior_year_nol_initial_loss_row_3(context):
    form_ev = embedded("Line 2. (d) Initial loss (3).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (d) – Enter the Current Year NOL amount related to the Year of loss you entered in column (a) on the same\nline.",
    )
    initial_loss = fact(
        context,
        "prior_year_nol_initial_loss_row_3",
        type="money",
        label="Prior year NOL (row 3) — Initial loss",
        description="Initial NOL amount related to the year of loss in column (a) from Part I, line 25 of the loss year's form FTB 3805V (Part III, line 2, row 3, column (d)).",
    )
    if initial_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(initial_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_28",
    type="money",
    mode="user_entry",
)
def prior_year_nol_carryover_from_prior_year_row_3(context):
    form_ev = embedded("Line 2. (e) Carryover from 2024 (3).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (e) – Enter the amount from your 2024 form FTB 3805V, Part III, column (h).",
    )
    carryover = fact(
        context,
        "prior_year_nol_carryover_from_prior_year_row_3",
        type="money",
        label="Prior year NOL (row 3) — Carryover from 2024",
        description="Carryover from your 2024 form FTB 3805V, Part III, column (h) (Part III, line 2, row 3, column (e)).",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_29",
    type="money",
    mode="calculated",
    provides="prior_year_nol_amount_used_row_3",
)
def prior_year_nol_amount_used_row_3(context):
    form_ev = embedded("Line 2. (f) Amount used in 2025 (3).")
    col_f_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (f) – Enter the smaller of the amount in column (e) or the balance in column (g). If column (g) of the previous\nline has been reduced to zero, your remaining NOL carryover may be eligible for carryover to 2026.",
    )
    suspension_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "The NOL carryover deduction is suspended for the 2024, 2025, and 2026 taxable years, if your net business income is\n$1,000,000 or more and modiﬁed AGI is $1,000,000 or more. Net business income is reﬂected, respectively, on\nSchedule CA (540/540NR), Section B, line 3, line 4, and line 6 as adjusted by Column B (subtractions) and Column C\n(additions); the federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, using\nCalifornia amounts; and the federal Form 4797, Sales of Business Property, line 9, using California amounts. Modiﬁed\nAGI is reﬂected on the Form 540, line 13 and Form 540NR, line 13 without regard to the federal NOL carryover\ndeduction. You may continue to compute and carryover an NOL during the suspension period.\n\nHowever, taxpayers with net business income or modiﬁed AGI of less than $1,000,000 or with disaster loss\ncarryovers are not aﬀected by the NOL suspension rules.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_28", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if col_e <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_22", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if prev_balance <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    row_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_26", type="text"
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    if row_type in disaster_types:
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )

    if not is_540nr:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from 2025 Form 540, line 13 (federal Form 1040 or 1040-SR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal",
            type="money",
            label="Federal net operating loss (Schedule CA (540), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540), Part I, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )
    else:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (Form 540NR, line 13)",
            description="Federal adjusted gross income from 2025 Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal_amount",
            type="money",
            label="Federal net operating loss (Schedule CA (540NR), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540NR), Part II, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context,
                "schedule_ca_540nr_federal_net_operating_loss_additions",
                type="money",
            )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )

    modified_agi = (fed_agi if fed_agi is not None else dollars(0)) + (
        abs(fed_nol) if fed_nol is not None else dollars(0)
    )
    if modified_agi < dollars(1000000):
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    if not is_540nr:
        bus_fed = fact(
            context,
            "business_income_or_loss_federal",
            type="money",
            label="Business income or (loss) (Schedule CA (540), Section B, line 3, column A)",
            description="Federal business income or (loss) from Schedule CA (540), Part I, Section B, line 3, column A.",
        )
        bus_sub = semantic_value(
            context,
            "schedule_ca_540.business_income_subtractions",
            type="money",
        )
        if bus_sub is None:
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column B.",
            )
        bus_add = semantic_value(
            context,
            "schedule_ca_540.business_income_additions",
            type="money",
        )
        if bus_add is None:
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column C.",
            )
        line_3_ca = (
            (bus_fed if bus_fed is not None else dollars(0))
            - (bus_sub if bus_sub is not None else dollars(0))
            + (bus_add if bus_add is not None else dollars(0))
        )

        other_gains_fed = fact(
            context,
            "other_gains_or_losses_federal",
            type="money",
            label="Other gains or (losses) (Schedule CA (540), Section B, line 4, column A)",
            description="Federal other gains or (losses) from Schedule CA (540), Part I, Section B, line 4, column A.",
        )
        other_gains_sub = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_subtraction",
            type="money",
            blank="zero",
        )
        other_gains_add = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_addition",
            type="money",
            blank="zero",
        )
        line_4_ca = (
            (other_gains_fed if other_gains_fed is not None else dollars(0))
            - other_gains_sub
            + other_gains_add
        )

        farm_fed = fact(
            context,
            "farm_income_or_loss_federal",
            type="money",
            label="Farm income or (loss) (Schedule CA (540), Section B, line 6, column A)",
            description="Federal farm income or (loss) from Schedule CA (540), Part I, Section B, line 6, column A.",
        )
        farm_sub = fact(
            context,
            "farm_income_or_loss_subtractions",
            type="money",
            label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
            description="California subtraction adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column B.",
        )
        farm_add = fact(
            context,
            "farm_income_or_loss_additions",
            type="money",
            label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
            description="California addition adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column C.",
        )
        line_6_ca = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_sub if farm_sub is not None else dollars(0))
            + (farm_add if farm_add is not None else dollars(0))
        )
    else:
        line_3_ca = semantic_value(
            context, "business_income_or_loss_ca_law_amount", type="money"
        )
        if line_3_ca is None:
            bus_fed = fact(
                context,
                "business_income_or_loss_federal_amount",
                type="money",
                label="Business income or (loss) (Schedule CA (540NR), Section B, line 3, column A)",
                description="Federal business income or (loss) from Schedule CA (540NR), Part II, Section B, line 3, column A.",
            )
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column B.",
            )
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column C.",
            )
            line_3_ca = (
                (bus_fed if bus_fed is not None else dollars(0))
                - (bus_sub if bus_sub is not None else dollars(0))
                + (bus_add if bus_add is not None else dollars(0))
            )

        line_4_ca = semantic_value(
            context, "other_gains_or_losses_ca_law_amount", type="money"
        )
        if line_4_ca is None:
            other_gains_fed = fact(
                context,
                "other_gains_or_losses_federal_amount",
                type="money",
                label="Other gains or (losses) (Schedule CA (540NR), Section B, line 4, column A)",
                description="Federal other gains or (losses) from Schedule CA (540NR), Part II, Section B, line 4, column A.",
            )
            other_gains_sub = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_subtraction",
                type="money",
                blank="zero",
            )
            other_gains_add = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_addition",
                type="money",
                blank="zero",
            )
            line_4_ca = (
                (other_gains_fed if other_gains_fed is not None else dollars(0))
                - other_gains_sub
                + other_gains_add
            )

        line_6_ca = semantic_value(
            context, "farm_income_or_loss_ca_law_amount", type="money"
        )
        if line_6_ca is None:
            farm_fed = fact(
                context,
                "farm_income_or_loss_federal_amount",
                type="money",
                label="Farm income or (loss) (Schedule CA (540NR), Section B, line 6, column A)",
                description="Federal farm income or (loss) from Schedule CA (540NR), Part II, Section B, line 6, column A.",
            )
            farm_sub = fact(
                context,
                "farm_income_or_loss_subtractions",
                type="money",
                label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
                description="California subtraction adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column B.",
            )
            farm_add = fact(
                context,
                "farm_income_or_loss_additions",
                type="money",
                label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
                description="California addition adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column C.",
            )
            line_6_ca = (
                (farm_fed if farm_fed is not None else dollars(0))
                - (farm_sub if farm_sub is not None else dollars(0))
                + (farm_add if farm_add is not None else dollars(0))
            )

    sched_e_ca = fact(
        context,
        "federal_schedule_e_lines_26_32_40_ca_amounts",
        type="money",
        label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)",
        description="Combined total of federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, figured using California amounts.",
    )
    form_4797_line_9_ca = semantic_value(
        context, "net_irc_section_1231_gain", type="money"
    )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = semantic_value(
            context, "section_1231_gain_or_loss", type="money"
        )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = fact(
            context,
            "federal_form_4797_line_9_ca_amount",
            type="money",
            label="Federal Form 4797, line 9 (California amount)",
            description="Amount from federal Form 4797, Sales of Business Property, line 9, figured using California amounts (when California Schedule D-1 is not filed).",
        )

    net_business_income = (
        line_3_ca
        + line_4_ca
        + line_6_ca
        + (sched_e_ca if sched_e_ca is not None else dollars(0))
        + (
            form_4797_line_9_ca
            if form_4797_line_9_ca is not None
            else dollars(0)
        )
    )
    if net_business_income >= dollars(1000000):
        return value(dollars(0), evidence=[form_ev, col_f_ev, suspension_ev])
    return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_30",
    type="money",
    mode="calculated",
    provides="prior_year_nol_available_balance_row_3",
)
def prior_year_nol_available_balance_row_3(context):
    form_ev = embedded("Line 2. (g) Available balance (3).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (g) – Subtract column (f) from the balance in column (g) of the previous line and enter the result.",
    )
    col_f = field(
        context, "ca.source_documents.2025_3805v.page_3.field_29", type="money"
    )
    if col_f is None:
        return no_value(evidence=[form_ev, instr_ev])
    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_22", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(max(prev_balance - col_f, dollars(0)), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_31",
    type="money",
    mode="calculated",
    provides="prior_year_nol_carryover_to_subsequent_year_row_3",
)
def prior_year_nol_carryover_to_subsequent_year_row_3(context):
    form_ev = embedded(
        "Line 2. (h) Carryover to 2026 column (e) minus column (f) (3)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (h) – Subtract the amount in column (f) from the amount in column (e) and enter the result.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_28", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, instr_ev])
    col_f = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_29",
        type="money",
        blank="zero",
    )
    return value(max(col_e - col_f, dollars(0)), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_32",
    type="text",
    mode="user_entry",
)
def prior_year_nol_year_of_loss_row_4(context):
    form_ev = embedded("Line 2. (a) Year of loss (yyyy) (4).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (a) – Enter the years, earliest ﬁrst, the loss was incurred.",
    )
    year_of_loss = fact(
        context,
        "prior_year_nol_year_of_loss_row_4",
        type="text",
        label="Prior year NOL (row 4) — Year of loss (yyyy)",
        description="Year the prior year NOL or disaster loss was incurred, entered earliest first (Part III, line 2, row 4, column (a)).",
    )
    if year_of_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(year_of_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_33",
    type="text",
    mode="user_entry",
)
def prior_year_nol_code_row_4(context):
    form_ev = embedded("Line 2. (b) Code See instructions (4).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "Column (b) – If the loss is from a new business or eligible small business, enter the Standard Industrial Classiﬁcation\n(SIC) Code for the new business or eligible small business from the SIC Manual.\n\nIf this is a farming enterprise, enter the agricultural activity code from federal Schedule F (Form 1040), Proﬁt or Loss\nFrom Farming.\n\nIf the loss is from a pass-through entity, such as a partnership, S corporation, or limited liability company (LLC), enter\nthe partnership’s FEIN, the California corporation number, or the LLC’s California Secretary of State ﬁle number from\nSchedules K-1 (100S, 565, or 568), Share of Income, Deductions, Credits, etc.\n\nIf the loss is due to a disaster, enter the disaster code from the Declared Disasters list.",
    )
    code = fact(
        context,
        "prior_year_nol_code_row_4",
        type="text",
        label="Prior year NOL (row 4) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number), or disaster code from the Declared Disasters list (Part III, line 2, row 4, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_34",
    type="text",
    mode="user_entry",
)
def prior_year_nol_type_row_4(context):
    form_ev = embedded("Line 2. (c) Type of N O L See below (4).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (c) – Enter the type of NOL from the NOL Carryover table at the end of these instructions.",
    )
    nol_type = fact(
        context,
        "prior_year_nol_type_row_4",
        type="text",
        label="Prior year NOL (row 4) — Type of NOL (GEN, NB, ESB, or DIS)",
        description="Type of prior year NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS) (Part III, line 2, row 4, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_35",
    type="money",
    mode="user_entry",
)
def prior_year_nol_initial_loss_row_4(context):
    form_ev = embedded("Line 2. (d) Initial loss (4).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (d) – Enter the Current Year NOL amount related to the Year of loss you entered in column (a) on the same\nline.",
    )
    initial_loss = fact(
        context,
        "prior_year_nol_initial_loss_row_4",
        type="money",
        label="Prior year NOL (row 4) — Initial loss",
        description="Initial NOL amount related to the year of loss in column (a) from Part I, line 25 of the loss year's form FTB 3805V (Part III, line 2, row 4, column (d)).",
    )
    if initial_loss is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(initial_loss, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_36",
    type="money",
    mode="user_entry",
)
def prior_year_nol_carryover_from_prior_year_row_4(context):
    form_ev = embedded("Line 2. (e) Carryover from 2024 (4).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (e) – Enter the amount from your 2024 form FTB 3805V, Part III, column (h).",
    )
    carryover = fact(
        context,
        "prior_year_nol_carryover_from_prior_year_row_4",
        type="money",
        label="Prior year NOL (row 4) — Carryover from 2024",
        description="Carryover from your 2024 form FTB 3805V, Part III, column (h) (Part III, line 2, row 4, column (e)).",
    )
    if carryover is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(carryover, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_37",
    type="money",
    mode="calculated",
    provides="prior_year_nol_amount_used_row_4",
)
def prior_year_nol_amount_used_row_4(context):
    form_ev = embedded("Line 2. (f) Amount used in 2025 (4).")
    col_f_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (f) – Enter the smaller of the amount in column (e) or the balance in column (g). If column (g) of the previous\nline has been reduced to zero, your remaining NOL carryover may be eligible for carryover to 2026.",
    )
    suspension_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0010",
        "The NOL carryover deduction is suspended for the 2024, 2025, and 2026 taxable years, if your net business income is\n$1,000,000 or more and modiﬁed AGI is $1,000,000 or more. Net business income is reﬂected, respectively, on\nSchedule CA (540/540NR), Section B, line 3, line 4, and line 6 as adjusted by Column B (subtractions) and Column C\n(additions); the federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, using\nCalifornia amounts; and the federal Form 4797, Sales of Business Property, line 9, using California amounts. Modiﬁed\nAGI is reﬂected on the Form 540, line 13 and Form 540NR, line 13 without regard to the federal NOL carryover\ndeduction. You may continue to compute and carryover an NOL during the suspension period.\n\nHowever, taxpayers with net business income or modiﬁed AGI of less than $1,000,000 or with disaster loss\ncarryovers are not aﬀected by the NOL suspension rules.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_36", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if col_e <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_30", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_22", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, col_f_ev])
    if prev_balance <= dollars(0):
        return value(dollars(0), evidence=[form_ev, col_f_ev])

    row_type = field(
        context, "ca.source_documents.2025_3805v.page_3.field_34", type="text"
    )
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    if row_type in disaster_types:
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    is_540nr = (
        residency in ("nonresident", "part_year_resident")
        or (
            semantic_value(context, "ca.form540nr.itemized_or_standard_deduction", type="money") is not None
            and semantic_value(context, "deductions", type="money") is None
        )
    )

    if not is_540nr:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI)",
            description="Federal adjusted gross income from 2025 Form 540, line 13 (federal Form 1040 or 1040-SR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal",
            type="money",
            label="Federal net operating loss (Schedule CA (540), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540), Part I, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )
    else:
        fed_agi = fact(
            context,
            "federal_adjusted_gross_income",
            type="money",
            label="Federal adjusted gross income (AGI) (Form 540NR, line 13)",
            description="Federal adjusted gross income from 2025 Form 540NR, line 13 (federal Form 1040, 1040-SR, or 1040-NR, line 11b).",
        )
        if fed_agi is None:
            fed_agi = semantic_value(
                context, "adjusted_gross_income_federal_amount", type="money"
            )
        fed_nol = fact(
            context,
            "federal_net_operating_loss_federal_amount",
            type="money",
            label="Federal net operating loss (Schedule CA (540NR), Section B, line 8a, column A)",
            description="Federal net operating loss deduction from Schedule CA (540NR), Part II, Section B, line 8a, column A.",
        )
        if fed_nol is None:
            fed_nol = semantic_value(
                context,
                "schedule_ca_540nr_federal_net_operating_loss_additions",
                type="money",
            )
        if fed_nol is None:
            fed_nol = semantic_value(
                context, "federal_net_operating_loss_additions", type="money"
            )

    modified_agi = (fed_agi if fed_agi is not None else dollars(0)) + (
        abs(fed_nol) if fed_nol is not None else dollars(0)
    )
    if modified_agi < dollars(1000000):
        return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

    if not is_540nr:
        bus_fed = fact(
            context,
            "business_income_or_loss_federal",
            type="money",
            label="Business income or (loss) (Schedule CA (540), Section B, line 3, column A)",
            description="Federal business income or (loss) from Schedule CA (540), Part I, Section B, line 3, column A.",
        )
        bus_sub = semantic_value(
            context,
            "schedule_ca_540.business_income_subtractions",
            type="money",
        )
        if bus_sub is None:
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column B.",
            )
        bus_add = semantic_value(
            context,
            "schedule_ca_540.business_income_additions",
            type="money",
        )
        if bus_add is None:
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540), Part I, Section B, line 3, column C.",
            )
        line_3_ca = (
            (bus_fed if bus_fed is not None else dollars(0))
            - (bus_sub if bus_sub is not None else dollars(0))
            + (bus_add if bus_add is not None else dollars(0))
        )

        other_gains_fed = fact(
            context,
            "other_gains_or_losses_federal",
            type="money",
            label="Other gains or (losses) (Schedule CA (540), Section B, line 4, column A)",
            description="Federal other gains or (losses) from Schedule CA (540), Part I, Section B, line 4, column A.",
        )
        other_gains_sub = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_subtraction",
            type="money",
            blank="zero",
        )
        other_gains_add = semantic_value(
            context,
            "ordinary_gain_or_loss_adjustment_addition",
            type="money",
            blank="zero",
        )
        line_4_ca = (
            (other_gains_fed if other_gains_fed is not None else dollars(0))
            - other_gains_sub
            + other_gains_add
        )

        farm_fed = fact(
            context,
            "farm_income_or_loss_federal",
            type="money",
            label="Farm income or (loss) (Schedule CA (540), Section B, line 6, column A)",
            description="Federal farm income or (loss) from Schedule CA (540), Part I, Section B, line 6, column A.",
        )
        farm_sub = fact(
            context,
            "farm_income_or_loss_subtractions",
            type="money",
            label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
            description="California subtraction adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column B.",
        )
        farm_add = fact(
            context,
            "farm_income_or_loss_additions",
            type="money",
            label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
            description="California addition adjustment for farm income or loss from Schedule CA (540), Part I, Section B, line 6, column C.",
        )
        line_6_ca = (
            (farm_fed if farm_fed is not None else dollars(0))
            - (farm_sub if farm_sub is not None else dollars(0))
            + (farm_add if farm_add is not None else dollars(0))
        )
    else:
        line_3_ca = semantic_value(
            context, "business_income_or_loss_ca_law_amount", type="money"
        )
        if line_3_ca is None:
            bus_fed = fact(
                context,
                "business_income_or_loss_federal_amount",
                type="money",
                label="Business income or (loss) (Schedule CA (540NR), Section B, line 3, column A)",
                description="Federal business income or (loss) from Schedule CA (540NR), Part II, Section B, line 3, column A.",
            )
            bus_sub = fact(
                context,
                "business_income_or_loss_subtractions",
                type="money",
                label="Business income or (loss) subtractions (Schedule CA, Section B, line 3, column B)",
                description="California subtraction adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column B.",
            )
            bus_add = fact(
                context,
                "business_income_or_loss_additions",
                type="money",
                label="Business income or (loss) additions (Schedule CA, Section B, line 3, column C)",
                description="California addition adjustment for business income or loss from Schedule CA (540NR), Part II, Section B, line 3, column C.",
            )
            line_3_ca = (
                (bus_fed if bus_fed is not None else dollars(0))
                - (bus_sub if bus_sub is not None else dollars(0))
                + (bus_add if bus_add is not None else dollars(0))
            )

        line_4_ca = semantic_value(
            context, "other_gains_or_losses_ca_law_amount", type="money"
        )
        if line_4_ca is None:
            other_gains_fed = fact(
                context,
                "other_gains_or_losses_federal_amount",
                type="money",
                label="Other gains or (losses) (Schedule CA (540NR), Section B, line 4, column A)",
                description="Federal other gains or (losses) from Schedule CA (540NR), Part II, Section B, line 4, column A.",
            )
            other_gains_sub = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_subtraction",
                type="money",
                blank="zero",
            )
            other_gains_add = semantic_value(
                context,
                "ordinary_gain_or_loss_adjustment_addition",
                type="money",
                blank="zero",
            )
            line_4_ca = (
                (other_gains_fed if other_gains_fed is not None else dollars(0))
                - other_gains_sub
                + other_gains_add
            )

        line_6_ca = semantic_value(
            context, "farm_income_or_loss_ca_law_amount", type="money"
        )
        if line_6_ca is None:
            farm_fed = fact(
                context,
                "farm_income_or_loss_federal_amount",
                type="money",
                label="Farm income or (loss) (Schedule CA (540NR), Section B, line 6, column A)",
                description="Federal farm income or (loss) from Schedule CA (540NR), Part II, Section B, line 6, column A.",
            )
            farm_sub = fact(
                context,
                "farm_income_or_loss_subtractions",
                type="money",
                label="Farm income or (loss) subtractions (Schedule CA, Section B, line 6, column B)",
                description="California subtraction adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column B.",
            )
            farm_add = fact(
                context,
                "farm_income_or_loss_additions",
                type="money",
                label="Farm income or (loss) additions (Schedule CA, Section B, line 6, column C)",
                description="California addition adjustment for farm income or loss from Schedule CA (540NR), Part II, Section B, line 6, column C.",
            )
            line_6_ca = (
                (farm_fed if farm_fed is not None else dollars(0))
                - (farm_sub if farm_sub is not None else dollars(0))
                + (farm_add if farm_add is not None else dollars(0))
            )

    sched_e_ca = fact(
        context,
        "federal_schedule_e_lines_26_32_40_ca_amounts",
        type="money",
        label="Federal Schedule E (Form 1040), lines 26, 32, and 40 (California amounts)",
        description="Combined total of federal Schedule E (Form 1040), Supplemental Income and Loss, line 26, line 32, and line 40, figured using California amounts.",
    )
    form_4797_line_9_ca = semantic_value(
        context, "net_irc_section_1231_gain", type="money"
    )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = semantic_value(
            context, "section_1231_gain_or_loss", type="money"
        )
    if form_4797_line_9_ca is None:
        form_4797_line_9_ca = fact(
            context,
            "federal_form_4797_line_9_ca_amount",
            type="money",
            label="Federal Form 4797, line 9 (California amount)",
            description="Amount from federal Form 4797, Sales of Business Property, line 9, figured using California amounts (when California Schedule D-1 is not filed).",
        )

    net_business_income = (
        line_3_ca
        + line_4_ca
        + line_6_ca
        + (sched_e_ca if sched_e_ca is not None else dollars(0))
        + (
            form_4797_line_9_ca
            if form_4797_line_9_ca is not None
            else dollars(0)
        )
    )
    if net_business_income >= dollars(1000000):
        return value(dollars(0), evidence=[form_ev, col_f_ev, suspension_ev])
    return value(min(col_e, prev_balance), evidence=[form_ev, col_f_ev, suspension_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_38",
    type="money",
    mode="calculated",
    provides="prior_year_nol_available_balance_row_4",
)
def prior_year_nol_available_balance_row_4(context):
    form_ev = embedded("Line 2. (g) Available balance (4).")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (g) – Subtract column (f) from the balance in column (g) of the previous line and enter the result.",
    )
    col_f = field(
        context, "ca.source_documents.2025_3805v.page_3.field_37", type="money"
    )
    if col_f is None:
        return no_value(evidence=[form_ev, instr_ev])
    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_30", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_22", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(max(prev_balance - col_f, dollars(0)), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_39",
    type="money",
    mode="calculated",
    provides="prior_year_nol_carryover_to_subsequent_year_row_4",
)
def prior_year_nol_carryover_to_subsequent_year_row_4(context):
    form_ev = embedded(
        "Line 2. (h) Carryover to 2026 column (e) minus column (f) (4)."
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0012",
        "Column (h) – Subtract the amount in column (f) from the amount in column (e) and enter the result.",
    )
    col_e = field(
        context, "ca.source_documents.2025_3805v.page_3.field_36", type="money"
    )
    if col_e is None:
        return no_value(evidence=[form_ev, instr_ev])
    col_f = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_37",
        type="money",
        blank="zero",
    )
    return value(max(col_e - col_f, dollars(0)), evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_40",
    type="text",
    mode="user_entry",
)
def current_year_disaster_loss_code(context):
    form_ev = embedded("Current Year N O Ls, Line 3. (b) Code See instructions.")
    line_3_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "If you deduct the current year disaster loss on the current year tax return (did not elect IRC Section 165(i)), use line\n3 to claim your 2025 disaster loss in the current taxable year.",
    )
    col_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) – Enter the disaster loss code.",
    )
    initial_loss = field(
        context, "ca.source_documents.2025_3805v.page_3.field_41", type="money"
    )
    if initial_loss is None or initial_loss <= dollars(0):
        return no_value(evidence=[form_ev, line_3_ev])
    code = fact(
        context,
        "current_year_disaster_loss_code",
        type="text",
        label="2025 disaster loss code",
        description="Disaster loss code from the Declared Disasters list for your 2025 declared disaster loss (Part III, line 3, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, col_b_ev])
    return value(code, evidence=[form_ev, col_b_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_41",
    type="money",
    mode="calculated",
    provides="current_year_disaster_loss_initial_loss",
)
def current_year_disaster_loss_initial_loss(context):
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    form_ev = embedded("Line 3. (d) Initial loss.")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (d) – Enter your 2025 disaster loss from Part I, line 3b.",
    )
    section_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    if residency is None or residency == "resident":
        disaster_loss = field(
            context, "ca.source_documents.2025_3805v.page_1.field_7", type="money"
        )
        if disaster_loss is None:
            return no_value(evidence=[form_ev, instr_ev])
        return value(abs(disaster_loss), evidence=[form_ev, instr_ev])
    if residency == "part_year_resident":
        disaster_loss = field(
            context, "ca.source_documents.2025_3805v.page_2.field_20", type="money"
        )
        if disaster_loss is None:
            return no_value(evidence=[form_ev, instr_ev, section_b_ev])
        return value(abs(disaster_loss), evidence=[form_ev, instr_ev, section_b_ev])
    if residency == "nonresident":
        disaster_loss = field(
            context, "ca.source_documents.2025_3805v.page_2.field_17", type="money"
        )
        if disaster_loss is None:
            return no_value(evidence=[form_ev, instr_ev, section_b_ev])
        return value(abs(disaster_loss), evidence=[form_ev, instr_ev, section_b_ev])
    return no_value(evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_42",
    type="money",
    mode="calculated",
    provides="current_year_disaster_loss_amount_used",
)
def current_year_disaster_loss_amount_used(context):
    form_ev = embedded("Line 3. (f) Amount used in 2025.")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (f) – Enter the smaller of the amount in column (d) or the balance in column (g) of the previous line.",
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_3.field_41", type="money"
    )
    if col_d is None:
        return no_value(evidence=[form_ev, instr_ev])
    if col_d <= dollars(0):
        return value(dollars(0), evidence=[form_ev, instr_ev])

    prev_balance = field(
        context, "ca.source_documents.2025_3805v.page_3.field_38", type="money"
    )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_30", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_22", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_14", type="money"
        )
    if prev_balance is None:
        prev_balance = field(
            context, "ca.source_documents.2025_3805v.page_3.field_7", type="money"
        )
    if prev_balance is None:
        return no_value(evidence=[form_ev, instr_ev])
    if prev_balance <= dollars(0):
        return value(dollars(0), evidence=[form_ev, instr_ev])
    return value(min(col_d, prev_balance), evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_43",
    type="money",
    mode="calculated",
    provides="current_year_disaster_loss_carryover_to_subsequent_year",
)
def current_year_disaster_loss_carryover_to_subsequent_year(context):
    form_ev = embedded("Line 3. (h) Column (d) minus column (f) See instructions.")
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (h) – Subtract the amount in column (f) from the amount in column (d) and enter the result in column (h).",
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_3.field_41", type="money"
    )
    if col_d is None:
        return no_value(evidence=[form_ev, instr_ev])
    col_f = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_42",
        type="money",
        blank="zero",
    )
    return value(max(col_d - col_f, dollars(0)), evidence=[form_ev, instr_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_44",
    type="text",
    mode="user_entry",
)
def current_year_nol_code_row_1(context):
    form_ev = embedded("Line 4. (b) Code See instructions (1).")
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) and Column (c) – See the instructions for line 2. Do not enter Current Year Disaster NOLs on line 4.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    code = fact(
        context,
        "current_year_nol_code_row_1",
        type="text",
        label="Current year NOL (row 1) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), or pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number). Do not enter current year disaster NOLs on line 4 (Part III, line 4, row 1, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_45",
    type="text",
    mode="user_entry",
)
def current_year_nol_type_row_1(context):
    form_ev = embedded("Line 4. (c) Type of N O L See below (1).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) and Column (c) – See the instructions for line 2. Do not enter Current Year Disaster NOLs on line 4.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    nol_type = fact(
        context,
        "current_year_nol_type_row_1",
        type="text",
        label="Current year NOL (row 1) — Type of NOL (GEN, NB, or ESB)",
        description="Type of current year NOL: General (GEN), New Business (NB), or Eligible Small Business (ESB). Do not enter current year disaster NOLs on line 4 (Part III, line 4, row 1, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_46",
    type="money",
    mode="calculated",
    provides="current_year_nol_initial_loss_row_1",
)
def current_year_nol_initial_loss_primary(context):
    form_ev = embedded("Line 4. (d) Initial loss (1).")
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    sec_b_25_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Column (e), line 25 – Enter the current year NOL on line 25.\n\nGo to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4, column (d) and\n\ncolumn (h), for each type of loss that you incurred.",
    )
    line_4_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Line 4 – If you have a current year NOL from more than one source/type, list each loss separately.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
        source_ev = sec_a_ev
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
        source_ev = sec_b_25_ev
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
        source_ev = sec_b_ev
    else:
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, source_ev])
    row_2_loss = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_50",
        type="money",
        blank="zero",
    )
    row_3_loss = field(
        context,
        "ca.source_documents.2025_3805v.page_3.field_54",
        type="money",
        blank="zero",
    )
    remaining_loss = max(abs(current_year_nol) - row_2_loss - row_3_loss, dollars(0))
    return value(remaining_loss, evidence=[form_ev, source_ev, line_4_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_47",
    type="money",
    mode="calculated",
    provides="current_year_nol_carryover_to_subsequent_year_row_1",
)
def current_year_nol_carryover_to_subsequent_year_row_1(context):
    form_ev = embedded(
        "Line 4. (h) Column (d) minus column (f) See instructions (1)."
    )
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_3.field_46", type="money"
    )
    if col_d is None:
        return no_value(evidence=[form_ev, sec_a_ev])
    return value(max(col_d, dollars(0)), evidence=[form_ev, sec_a_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_48",
    type="text",
    mode="user_entry",
)
def current_year_nol_code_row_2(context):
    form_ev = embedded("Line 4. (b) Code See instructions (2).")
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) and Column (c) – See the instructions for line 2. Do not enter Current Year Disaster NOLs on line 4.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    code = fact(
        context,
        "current_year_nol_code_row_2",
        type="text",
        label="Current year NOL (row 2) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), or pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number). Do not enter current year disaster NOLs on line 4 (Part III, line 4, row 2, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_49",
    type="text",
    mode="user_entry",
)
def current_year_nol_type_row_2(context):
    form_ev = embedded("Line 4. (c) Type of N O L See below (2).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) and Column (c) – See the instructions for line 2. Do not enter Current Year Disaster NOLs on line 4.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    nol_type = fact(
        context,
        "current_year_nol_type_row_2",
        type="text",
        label="Current year NOL (row 2) — Type of NOL (GEN, NB, or ESB)",
        description="Type of current year NOL: General (GEN), New Business (NB), or Eligible Small Business (ESB). Do not enter current year disaster NOLs on line 4 (Part III, line 4, row 2, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_50",
    type="money",
    mode="user_entry",
)
def current_year_nol_initial_loss_row_2(context):
    form_ev = embedded("Line 4. (d) Initial loss (2).")
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    line_4_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Line 4 – If you have a current year NOL from more than one source/type, list each loss separately.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    initial_loss = fact(
        context,
        "current_year_nol_initial_loss_row_2",
        type="money",
        label="Current year NOL (row 2) — Initial loss",
        description="Portion of your 2025 current year NOL attributable to a second source or NOL type, entered as a positive amount (Part III, line 4, row 2, column (d)).",
    )
    if initial_loss is None:
        return no_value(evidence=[form_ev, line_4_ev])
    return value(initial_loss, evidence=[form_ev, line_4_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_51",
    type="money",
    mode="calculated",
    provides="current_year_nol_carryover_to_subsequent_year_row_2",
)
def current_year_nol_carryover_to_subsequent_year_row_2(context):
    form_ev = embedded(
        "Line 4. (h) Column (d) minus column (f) See instructions (2)."
    )
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_3.field_50", type="money"
    )
    if col_d is None:
        return no_value(evidence=[form_ev, sec_a_ev])
    return value(max(col_d, dollars(0)), evidence=[form_ev, sec_a_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_52",
    type="text",
    mode="user_entry",
)
def current_year_nol_code_row_3(context):
    form_ev = embedded("Line 4. (b) Code See instructions (3).")
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) and Column (c) – See the instructions for line 2. Do not enter Current Year Disaster NOLs on line 4.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    code = fact(
        context,
        "current_year_nol_code_row_3",
        type="text",
        label="Current year NOL (row 3) — Code",
        description="SIC code (for a new business or eligible small business), agricultural activity code (for farming), or pass-through entity identifying number (FEIN, CA corporation number, or CA SOS file number). Do not enter current year disaster NOLs on line 4 (Part III, line 4, row 3, column (b)).",
    )
    if code is None:
        return no_value(evidence=[form_ev, instr_ev])
    return value(code, evidence=[form_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_53",
    type="text",
    mode="user_entry",
)
def current_year_nol_type_row_3(context):
    form_ev = embedded("Line 4. (c) Type of N O L See below (3).")
    note_ev = embedded(
        "*Type of NOL: General (GEN), New Business (NB), Eligible Small Business (ESB), or Disaster (DIS)."
    )
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    instr_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Column (b) and Column (c) – See the instructions for line 2. Do not enter Current Year Disaster NOLs on line 4.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    nol_type = fact(
        context,
        "current_year_nol_type_row_3",
        type="text",
        label="Current year NOL (row 3) — Type of NOL (GEN, NB, or ESB)",
        description="Type of current year NOL: General (GEN), New Business (NB), or Eligible Small Business (ESB). Do not enter current year disaster NOLs on line 4 (Part III, line 4, row 3, column (c)).",
    )
    if nol_type is None:
        return no_value(evidence=[form_ev, note_ev, instr_ev])
    return value(nol_type, evidence=[form_ev, note_ev, instr_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_54",
    type="money",
    mode="user_entry",
)
def current_year_nol_initial_loss_row_3(context):
    form_ev = embedded("Line 4. (d) Initial loss (3).")
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    sec_b_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0008",
        "Full-Year Nonresidents:\n\nComplete Part I, Section B, column (a) and column (b).\n\nPart-Year Residents:\n\nComplete Part I, Section B, column (a) through column (e).",
    )
    line_4_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0013",
        "Line 4 – If you have a current year NOL from more than one source/type, list each loss separately.",
    )
    residency = choice(
        context,
        "taxpayer_ca_residency_status",
        label="California residency status",
        description="Your California residency status for 2025",
        options={
            "resident": "Resident",
            "part_year_resident": "Part-year resident",
            "nonresident": "Nonresident",
        },
    )
    if residency is None or residency == "resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_1.field_30", type="money"
        )
    elif residency == "part_year_resident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_135", type="money"
        )
    elif residency == "nonresident":
        current_year_nol = field(
            context, "ca.source_documents.2025_3805v.page_2.field_132", type="money"
        )
    else:
        current_year_nol = None
    if current_year_nol is None or current_year_nol >= dollars(0):
        return no_value(evidence=[form_ev, sec_a_ev, sec_b_ev])
    initial_loss = fact(
        context,
        "current_year_nol_initial_loss_row_3",
        type="money",
        label="Current year NOL (row 3) — Initial loss",
        description="Portion of your 2025 current year NOL attributable to a third source or NOL type, entered as a positive amount (Part III, line 4, row 3, column (d)).",
    )
    if initial_loss is None:
        return no_value(evidence=[form_ev, line_4_ev])
    return value(initial_loss, evidence=[form_ev, line_4_ev])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_55",
    type="money",
    mode="calculated",
    provides="current_year_nol_carryover_to_subsequent_year_row_3",
)
def current_year_nol_carryover_to_subsequent_year_row_3(context):
    form_ev = embedded(
        "Line 4. (h) Column (d) minus column (f) See instructions (3)."
    )
    sec_a_ev = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0007",
        "Line 25 – Go to Part III, Current Year NOLs, line 4, to record your 2025 NOL carryover to 2026. Complete line 4,\ncolumn (d) and column (h), for each type of loss that you incurred.",
    )
    col_d = field(
        context, "ca.source_documents.2025_3805v.page_3.field_54", type="money"
    )
    if col_d is None:
        return no_value(evidence=[form_ev, sec_a_ev])
    return value(max(col_d, dollars(0)), evidence=[form_ev, sec_a_ev])

@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_56",
    type="money",
    mode="calculated",
    provides="total_nol_carryover",
)
def total_nol_carryover_line_5(context):
    source = instruction(
        "ca.source_documents.2025_3805v_instructions.section_0014",
        "Line 5 – NOL carryover – Total the carryover amounts from column (h) that are NOT the result of a disaster loss.",
    )
    label = embedded("NOL carryover. Add the carryover amounts in column (h) that are not the result of a disaster loss")
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    total = dollars(0)
    type_1 = field(context, "ca.source_documents.2025_3805v.page_3.field_10", type="text")
    h_1 = field(context, "ca.source_documents.2025_3805v.page_3.field_15", type="money", blank="zero")
    if type_1 not in disaster_types:
        total = total + h_1
    type_2 = field(context, "ca.source_documents.2025_3805v.page_3.field_18", type="text")
    h_2 = field(context, "ca.source_documents.2025_3805v.page_3.field_23", type="money", blank="zero")
    if type_2 not in disaster_types:
        total = total + h_2
    type_3 = field(context, "ca.source_documents.2025_3805v.page_3.field_26", type="text")
    h_3 = field(context, "ca.source_documents.2025_3805v.page_3.field_31", type="money", blank="zero")
    if type_3 not in disaster_types:
        total = total + h_3
    type_4 = field(context, "ca.source_documents.2025_3805v.page_3.field_34", type="text")
    h_4 = field(context, "ca.source_documents.2025_3805v.page_3.field_39", type="money", blank="zero")
    if type_4 not in disaster_types:
        total = total + h_4
    cur_1 = field(context, "ca.source_documents.2025_3805v.page_3.field_47", type="money", blank="zero")
    cur_2 = field(context, "ca.source_documents.2025_3805v.page_3.field_51", type="money", blank="zero")
    cur_3 = field(context, "ca.source_documents.2025_3805v.page_3.field_55", type="money", blank="zero")
    total = total + cur_1 + cur_2 + cur_3
    return value(total, evidence=[label, source])


@field_rule(
    target="ca.source_documents.2025_3805v.page_3.field_57",
    type="money",
    mode="calculated",
    provides="total_disaster_loss_carryover",
)
def total_disaster_loss_carryover_line_6(context):
    label = embedded("Disaster loss carryover. Enter the total loss carryover amounts in column (h) that are the result of disaster losses")
    disaster_types = ("DIS", "dis", "Dis", "DISASTER", "disaster", "Disaster")
    total = field(context, "ca.source_documents.2025_3805v.page_3.field_43", type="money", blank="zero")
    type_1 = field(context, "ca.source_documents.2025_3805v.page_3.field_10", type="text")
    h_1 = field(context, "ca.source_documents.2025_3805v.page_3.field_15", type="money", blank="zero")
    if type_1 in disaster_types:
        total = total + h_1
    type_2 = field(context, "ca.source_documents.2025_3805v.page_3.field_18", type="text")
    h_2 = field(context, "ca.source_documents.2025_3805v.page_3.field_23", type="money", blank="zero")
    if type_2 in disaster_types:
        total = total + h_2
    type_3 = field(context, "ca.source_documents.2025_3805v.page_3.field_26", type="text")
    h_3 = field(context, "ca.source_documents.2025_3805v.page_3.field_31", type="money", blank="zero")
    if type_3 in disaster_types:
        total = total + h_3
    type_4 = field(context, "ca.source_documents.2025_3805v.page_3.field_34", type="text")
    h_4 = field(context, "ca.source_documents.2025_3805v.page_3.field_39", type="money", blank="zero")
    if type_4 in disaster_types:
        total = total + h_4
    return value(total, evidence=[label])
