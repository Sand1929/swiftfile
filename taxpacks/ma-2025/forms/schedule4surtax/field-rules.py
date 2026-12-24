@field_rule(
    target="ma.source_documents.2025_schedule_4_surtax.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name of taxpayer",
    )
    return value(name, evidence=[embedded("NAME OF TAXPAYER")])


@field_rule(
    target="ma.source_documents.2025_schedule_4_surtax.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_identification_number(context):
    tin = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social Security or Employer Identification number",
    )
    return value(
        tin,
        evidence=[embedded("SOCIAL SECURITY/EMPLOYER IDENTIFICATION NUMBER")],
    )


@field_rule(
    target="ma.source_documents.2025_schedule_4_surtax.page_1.field_3",
    type="money",
    mode="copied",
)
def line_1_five_percent_income_after_exemptions(context):
    source = embedded(
        "Line 1. Enter the amount from Form 1, line 19; Form 1-NR/PY, line 23; Form 2, line 21; Form M-990T-62, line 21; or Form 3M, line 1. Not less than zero"
    )
    amount = semantic_value(
        context,
        "return.total_5_percent_income_after_exemptions",
        type="money",
    )
    if amount is None:
        amount = semantic_value(
            context,
            "income_after_exemptions_5_percent",
            type="money",
        )
    if amount is None:
        return no_value(evidence=[source])
    return value(max(amount, dollars(0)), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_4_surtax.page_1.field_4",
    type="money",
    mode="copied",
)
def line_2_interest_dividends_and_capital_gains_after_exemptions(context):
    source = embedded(
        "Line 2. Enter the amount from Form 1, Schedule B line 37; Form 1-NR/PY, Schedule B line 37; Form 2, line 29; Form M-990T-62, line 25; or Form 3M, Schedule B, line 27. Not less than zero"
    )
    amount = semantic_value(
        context,
        "adjusted_gross_interest_dividends_and_capital_gains_after_exemptions",
        type="money",
    )
    if amount is None:
        res_st = choice(
            context,
            "residency_status",
            label="Residency status",
            options={
                "both_nonresident_and_part_year_resident": "Filing as both nonresident and part-year resident",
                "nonresident": "Nonresident",
                "nonresident_composite_return": "Nonresident composite return",
                "part_year_resident": "Part-year resident",
            },
        )
        if res_st in ("nonresident", "nonresident_composite_return"):
            return no_value(evidence=[source])
        # When Schedule B is not attached (interest & dividends <= $1,500), fall back to
        # canonical Part A interest/dividends for residents so Schedule 4% Surtax doesn't silently drop them.
        divs = fact(
            context,
            "ordinary_dividends",
            type="money",
            label="Total ordinary dividends",
            description="Total ordinary dividends when Schedule B is not attached.",
        )
        non_ma_int = fact(
            context,
            "total_interest_income",
            type="money",
            label="Total interest income",
            description="Total taxable interest income when Schedule B is not attached.",
        )
        ma_bank = semantic_value(
            context,
            "massachusetts_bank_interest",
            type="money",
        )
        if ma_bank is None:
            ma_bank = fact(
                context,
                "return.massachusetts_bank_interest",
                type="money",
                label="Interest from Massachusetts banks",
                description="Interest from Massachusetts banks already reported on Form 1, line 5.",
            )
        if divs is None and non_ma_int is None:
            return no_value(evidence=[source])
        net_non_ma_int = max(
            dollars(0),
            (non_ma_int if non_ma_int is not None else dollars(0))
            - (ma_bank if ma_bank is not None else dollars(0)),
        )
        amount = (divs if divs is not None else dollars(0)) + net_non_ma_int
    return value(max(amount, dollars(0)), evidence=[source])


@field_rule(
    target="ma.source_documents.2025_schedule_4_surtax.page_1.field_5",
    type="money",
    mode="copied",
)
def line_3_taxable_long_term_capital_gains(context):
    source = embedded(
        "Line 3. Enter the amount from Form 1, Schedule D, line 21 or Schedule D-IS, sum of part 3, column 1, lines 26 a-h; Form 1-NR/PY, Schedule D, line 21 or Schedule D-IS, sum of part 3, column 1, lines 26 a-h; Form 2, line 37; or Form 3M, Schedule D, line 16; Not less than zero."
    )
    sched_d_amount = semantic_value(
        context,
        "taxable_long_term_capital_gains_amount",
        type="money",
    )
    if sched_d_amount is not None:
        return value(max(sched_d_amount, dollars(0)), evidence=[source])

    part_1_line_24 = semantic_value(
        context,
        "subtotal_subtract_line_23_from_line_22",
        type="money",
    )
    col_a = semantic_value(
        context,
        "taxable_long_term_capital_gains_col_a",
        type="money",
    )
    col_b = semantic_value(
        context,
        "taxable_long_term_capital_gains_col_b",
        type="money",
    )
    col_c = semantic_value(
        context,
        "taxable_long_term_capital_gains_col_c",
        type="money",
    )
    col_d = semantic_value(
        context,
        "taxable_long_term_capital_gains_col_d",
        type="money",
    )
    col_e = semantic_value(
        context,
        "taxable_long_term_capital_gains_col_e",
        type="money",
    )
    col_f = semantic_value(
        context,
        "taxable_long_term_capital_gains_col_f",
        type="money",
    )
    if (
        part_1_line_24 is None
        and col_a is None
        and col_b is None
        and col_c is None
        and col_d is None
        and col_e is None
        and col_f is None
    ):
        return no_value(evidence=[source])

    total = dollars(0)
    if part_1_line_24 is not None:
        total = total + part_1_line_24
    if col_a is not None:
        total = total + col_a
    if col_b is not None:
        total = total + col_b
    if col_c is not None:
        total = total + col_c
    if col_d is not None:
        total = total + col_d
    if col_e is not None:
        total = total + col_e
    if col_f is not None:
        total = total + col_f
    return value(max(total, dollars(0)), evidence=[source])

@field_rule(target='ma.source_documents.2025_schedule_4_surtax.page_1.field_6', type='money', mode='calculated', provides='combined_taxable_income')
def combined_taxable_income_calc(context):
    f3 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_3', type='money')
    f4 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_4', type='money')
    f5 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_5', type='money')
    evidence_list = [embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')]
    if f3 is None and f4 is None and (f5 is None):
        return no_value(evidence=[embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')])
    line_1 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_3', type='money', blank='zero')
    line_2 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_4', type='money', blank='zero')
    line_3 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_5', type='money', blank='zero')
    return value(line_1 + line_2 + line_3, evidence=[embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')])

@field_rule(target='ma.source_documents.2025_schedule_4_surtax.page_1.field_7', type='money', mode='calculated', provides='income_subject_to_surtax')
def income_subject_to_surtax_calc(context):
    line_4 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_6', type='money')
    evidence_list = [embedded('Subtract line 5 from line 4'), embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')]
    if line_4 is None:
        return no_value(evidence=[embedded('Subtract line 5 from line 4'), embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')])
    threshold = dollars(1083150)
    if line_4 < threshold:
        return no_value(evidence=[embedded('Subtract line 5 from line 4'), embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')])
    return value(line_4 - threshold, evidence=[embedded('Subtract line 5 from line 4'), embedded('Combine lines 1 through 3. Note: If less than $1,083,150, the 4% Surtax does not apply. Do not submit this schedule')])

@field_rule(target='ma.source_documents.2025_schedule_4_surtax.page_1.field_8', type='money', mode='calculated', provides='surtax_amount')
def surtax_amount_calc(context):
    line_6 = field(context, 'ma.source_documents.2025_schedule_4_surtax.page_1.field_7', type='money')
    evidence_list = [embedded('Multiply line 6 by .04 (4%) and enter this amount on Form 1, line 28b; Form 1-NR/PY, line 32b;'), embedded('Form 2, line 41b; Form M-990T-62, line 29b; or Form 3M, line 9b.')]
    if line_6 is None:
        return no_value(evidence=[embedded('Multiply line 6 by .04 (4%) and enter this amount on Form 1, line 28b; Form 1-NR/PY, line 32b;'), embedded('Form 2, line 41b; Form M-990T-62, line 29b; or Form 3M, line 9b.')])
    return value(round_dollars(line_6 * 0.04), evidence=[embedded('Multiply line 6 by .04 (4%) and enter this amount on Form 1, line 28b; Form 1-NR/PY, line 32b;'), embedded('Form 2, line 41b; Form M-990T-62, line 29b; or Form 3M, line 9b.')])
