@field_rule(target="federal.source_documents.f1040sj.page_1.field_1", type="text", mode="copied")
def name_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on Form 1040, 1040-SR, or 1040-NR")
    cite = embedded("Name(s) shown on return")
    if name is None:
        return no_value(evidence=[cite])
    return value(name, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_2", type="text", mode="copied")
def social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    cite = embedded("Social security number (SSN)")
    if ssn is None:
        return no_value(evidence=[cite])
    return value(ssn, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_3", type="money", mode="copied")
def taxable_income_line_1(context):
    taxable_inc = semantic_value(context, "taxable_income", type="money")
    cite = embedded("Enter the taxable income from your 2025 Form 1040, 1040-SR, or 1040-NR, line 15 .")
    if taxable_inc is None:
        return no_value(evidence=[cite])
    return value(taxable_inc, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_4", type="money", mode="user_entry")
def elected_farm_income_line_2a(context):
    amount = fact(context, "schedulej.elected_farm_income", type="money",
                  label="Elected farm income",
                  description="Amount of your taxable income from farming or fishing that you elect to include on Schedule J, line 2a. Do not enter more than your taxable income on line 1.")
    cite = embedded("Enter your elected farm income. See instructions. Do not enter more than the amount on line 1 .")
    src = instruction("federal.source_documents.i1040sj.section_0009", "Your elected farm income is the amount\nof your taxable income from farming or\nfishing that you elect to include on line 2a.")
    if amount is None:
        return no_value(evidence=[cite, src])
    line_1 = field(context, "federal.source_documents.f1040sj.page_1.field_3", type="money")
    if line_1 is not None:
        amount = min(max(dollars(0), amount), max(dollars(0), line_1))
    return value(amount, evidence=[cite, src])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_5", type="money", mode="user_entry")
def elected_farm_income_net_capital_gain_line_2b(context):
    amount = fact(context, "schedulej.elected_farm_income_excess_net_long_term_capital_gain", type="money",
                  label="Net capital gain included in elected farm income",
                  description="Portion of your elected farm income on line 2a treated as net capital gain (excess of net long-term capital gain over net short-term capital loss).")
    cite = embedded("Excess, if any, of net long-term capital gain over net short-term capital loss .")
    src = instruction("federal.source_documents.i1040sj.section_0010", "Line 2b. Enter on line 2b the portion of\nyour elected farm income on line 2a\ntreated as a net capital gain.")
    if amount is None:
        return no_value(evidence=[cite, src])
    return value(amount, evidence=[cite, src])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_6", type="money", mode="user_entry")
def elected_farm_income_unrecaptured_1250_gain_line_2c(context):
    amount = fact(context, "schedulej.elected_farm_income_unrecaptured_section_1250_gain", type="money",
                  label="Unrecaptured section 1250 gain included in elected farm income",
                  description="The smaller of line 2b or the unrecaptured section 1250 gain attributable to your farming or fishing business.")
    cite = embedded("Unrecaptured section 1250 gain")
    src = instruction("federal.source_documents.i1040sj.section_0010", "Line 2c. Enter on line 2c the smaller of\nline 2b or the unrecaptured section 1250\ngain attributable to your farming or fishing\nbusiness, if any.")
    if amount is None:
        return no_value(evidence=[cite, src])
    return value(amount, evidence=[cite, src])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_7", type="money", mode="calculated",
            provides="schedulej.taxable_income_less_elected_farm_income")
def taxable_income_less_elected_farm_income_line_3(context):
    line_1 = field(context, "federal.source_documents.f1040sj.page_1.field_3", type="money")
    line_2a = field(context, "federal.source_documents.f1040sj.page_1.field_4", type="money", blank="zero")
    cite = embedded("Subtract line 2a from line 1 .")
    if line_1 is None:
        return no_value(evidence=[cite])
    return value(line_1 - line_2a, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_8", type="money", mode="calculated",
            provides="schedulej.tax_on_line_3")
def tax_on_line_3_line_4(context):
    line_3 = field(context, "federal.source_documents.f1040sj.page_1.field_7", type="money")
    cite = embedded("Figure the tax on the amount on line 3 using the 2025 tax rates. See instructions")
    src = instruction("federal.source_documents.i1040sj.section_0011", "Enter the tax on line 4.")
    src_detail = instruction("federal.source_documents.i1040sj.section_0011", "The 2025 Tax Table, Tax Computation\nWorksheet, or Qualified Dividends and\nCapital Gain Tax Worksheet from the 2025\nInstructions for Form 1040")
    if line_3 is None:
        return no_value(evidence=[cite, src])
    if line_3 <= dollars(0):
        return value(dollars(0), evidence=[cite, src])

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
    if status is None:
        return no_value(evidence=[cite, src, src_detail])
    table_status = "married_filing_jointly" if status == "qualifying_surviving_spouse" else status

    line_2b = field(context, "federal.source_documents.f1040sj.page_1.field_5", type="money", blank="zero")
    sched_d_not_req = fact(context, "schedule_d_not_required_indicator", type="boolean", label="Check if: Schedule D not required")
    use_sdtw = False
    if sched_d_not_req:
        cg_raw = max(dollars(0), semantic_value(context, "capital_gain_or_loss", type="money", blank="zero"))
    else:
        sd15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money", blank="zero")
        sd16 = semantic_value(context, "net_capital_gain_or_loss", type="money", blank="zero")
        cg_raw = max(dollars(0), min(sd15, sd16))
        if sd15 > dollars(0) and sd16 > dollars(0):
            line20_no = semantic_value(context, "lines_18_and_19_both_zero_or_blank_not_filing_form_4952_no", type="boolean")
            if line20_no is True:
                use_sdtw = True
    f4952_ind = fact(context, "form_4952_line_4g_amount_indicator", type="boolean", label="Do you file Form 4952 with an amount on line 4g?")
    if f4952_ind:
        use_sdtw = True

    if use_sdtw:
        ext_sdtw = fact(
            context,
            "schedulej.line_4_tax_from_2025_schedule_d_tax_worksheet",
            type="money",
            label="2025 tax on Schedule J line 3 from the 2025 Schedule D Tax Worksheet",
            description="Tax figured using the 2025 Schedule D Tax Worksheet (using Schedule J line 3 as taxable income and reducing capital gain amounts by Schedule J lines 2b and 2c).",
        )
        if ext_sdtw is None:
            return no_value(evidence=[cite, src, src_detail])
        return value(ext_sdtw, evidence=[cite, src, src_detail])

    filed_2555 = fact(context, "form_2555_filed", type="boolean", label="Claimed foreign earned income exclusion or deduction on Form 2555")
    f_2c = dollars(0)
    if filed_2555:
        feie_amt = fact(context, "form_2555_foreign_earned_income_amount", type="money", label="Form 2555 lines 45 and 50 total amount") or dollars(0)
        feie_dis = fact(context, "foreign_earned_income_disallowed_deductions", type="money", label="Deductions related to excluded foreign income") or dollars(0)
        f_2c = max(dollars(0), feie_amt - feie_dis)
    uses_feitw = filed_2555 and f_2c > dollars(0)

    q_1 = line_3 + f_2c if uses_feitw else line_3
    q_2 = fact(context, "qualified_dividends", type="money", label="Qualified dividends") or dollars(0)
    q_3 = max(dollars(0), cg_raw - line_2b)
    if uses_feitw:
        excess = q_2 + q_3 - line_3
        if excess > dollars(0):
            red3 = min(q_3, excess)
            q_3 = q_3 - red3
            q_2 = max(dollars(0), q_2 - (excess - red3))
    q_4 = q_2 + q_3
    uses_qd = q_4 > dollars(0)
    q_5 = max(dollars(0), q_1 - q_4)

    if table_status == "married_filing_jointly":
        q_6 = dollars(96700)
        q_13 = dollars(600050)
    elif table_status == "head_of_household":
        q_6 = dollars(64750)
        q_13 = dollars(566700)
    elif table_status == "married_filing_separately":
        q_6 = dollars(48350)
        q_13 = dollars(300000)
    else:
        q_6 = dollars(48350)
        q_13 = dollars(533400)

    q_7 = min(q_1, q_6)
    q_8 = min(q_5, q_7)
    q_9 = q_7 - q_8
    q_10 = min(q_1, q_4)
    q_12 = q_10 - q_9
    q_14 = min(q_1, q_13)
    q_15 = q_5 + q_9
    q_16 = max(dollars(0), q_14 - q_15)
    q_17 = min(q_12, q_16)
    q_18 = round_cents(q_17 * 0.15)
    q_19 = q_9 + q_17
    q_20 = q_10 - q_19
    q_21 = round_cents(q_20 * 0.20)

    amount_a = q_5 if uses_qd else q_1
    amount_b = q_1
    amount_c = f_2c
    tax_a = dollars(0)
    tax_b = dollars(0)
    tax_c = dollars(0)
    for slot in ["a", "b", "c"]:
        if slot == "a":
            amt = amount_a
        elif slot == "b":
            amt = amount_b
        else:
            amt = amount_c
        if amt <= dollars(0):
            t = dollars(0)
        elif amt < dollars(100000):
            t = lookup(context, "federal.form1040.tax_table", keys=[amt, status], type="money", column="tax")
        else:
            mult = lookup(context, "federal.form1040.tax_computation_worksheet", keys=[table_status, amt], type="rate", column="multiplication_amount")
            sub = lookup(context, "federal.form1040.tax_computation_worksheet", keys=[table_status, amt], type="money", column="subtraction_amount")
            t = round_cents(amt * mult - sub) if (mult is not None and sub is not None) else dollars(0)
        if t is None:
            t = dollars(0)
        if slot == "a":
            tax_a = t
        elif slot == "b":
            tax_b = t
        else:
            tax_c = t

    if uses_qd:
        line_4_tax = min(q_18 + q_21 + tax_a, tax_b)
    else:
        line_4_tax = tax_a
    if uses_feitw:
        return value(max(dollars(0), line_4_tax - tax_c), evidence=[cite, src, src_detail])
    return value(line_4_tax, evidence=[cite, src, src_detail])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_9", type="money", mode="user_entry")
def base_year_2022_taxable_income_line_5(context):
    income = fact(
        context,
        "schedulej.base_year_2022_taxable_income",
        type="money",
        label="If you used Schedule J to figure your tax for: • 2024, enter the amount from your 2024 Schedule J, line 11. • 2023 but not 2024, enter the amount from your 2023 Schedule J, line 15. • 2022 but not 2023 or 2024, enter the amount from your 2022 Schedule J, line 3. Otherwise, enter the taxable income from your 2022 Form 1040, 1040-SR, or 1040-NR, line 15. If zero or less, see instructions.",
    )
    cite = embedded("If you used Schedule J to figure your tax for:")
    if income is None:
        return no_value(evidence=[cite])
    return value(income, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sj.page_1.field_10",
    type="money",
    mode="calculated",
    provides="schedulej.elected_farm_income_divided_by_three",
)
def elected_farm_income_divided_by_three_line_6(context):
    line_2a = field(context, "federal.source_documents.f1040sj.page_1.field_4", type="money")
    cite = embedded("Divide the amount on line 2a by 3.0 .")
    if line_2a is None:
        return no_value(evidence=[cite])
    return value(round_cents(line_2a / 3.0), evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sj.page_1.field_11",
    type="money",
    mode="calculated",
    provides="schedulej.base_year_2022_taxable_income_combined",
)
def base_year_2022_taxable_income_combined_line_7(context):
    line_5 = field(context, "federal.source_documents.f1040sj.page_1.field_9", type="money")
    line_6 = field(context, "federal.source_documents.f1040sj.page_1.field_10", type="money")
    cite = embedded("Combine lines 5 and 6. If zero or less, enter -0-")
    if line_5 is None or line_6 is None:
        return no_value(evidence=[cite])
    combined = line_5 + line_6
    if combined <= dollars(0):
        return value(dollars(0), evidence=[cite])
    return value(combined, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_12", type="money", mode="calculated",
            provides="schedulej.tax_on_line_7")
def tax_on_line_7_line_8(context):
    cite = embedded("Figure the tax on the amount on line 7 using the 2022 tax rates. See instructions")
    zero_rule = instruction("federal.source_documents.i1040sj.section_0016", "If line 7 is zero, enter -0- on line 8.")
    sched = instruction("federal.source_documents.i1040sj.section_0017", "2022 Tax Rate Schedules\u2014Line 8")
    line_7 = field(context, "federal.source_documents.f1040sj.page_1.field_11", type="money")
    if line_7 is None:
        return no_value(evidence=[cite, zero_rule])
    if line_7 <= dollars(0):
        return value(dollars(0), evidence=[cite, zero_rule])
    line_2b = field(context, "federal.source_documents.f1040sj.page_1.field_5", type="money", blank="zero")
    sched_d_rule = instruction("federal.source_documents.i1040sj.section_0016",
                               "If your elected farm income includes\nnet capital gain, you must use the 2022\nSchedule D Tax Worksheet to figure the\ntax on the amount on line 7.")
    if line_2b > dollars(0):
        ext = fact(context, "schedulej.line_8_tax_from_2022_schedule_d_tax_worksheet", type="money",
                   label="2022 tax on Schedule J line 7 from the 2022 Schedule D Tax Worksheet",
                   description="Tax figured with the 2022 Schedule D Tax Worksheet in the 2022 Instructions for Schedule D (external publication), using Schedule J line 7 as taxable income, allocating 1/3 of Schedule J lines 2b and 2c to 2022, and using the 2022 Tax Rate Schedules for worksheet lines 34 and 36. If you filed Form 2555 for 2022, apply it through the 2022 Foreign Earned Income Tax Worksheet and enter that worksheet's line 6.")
        if ext is None:
            return no_value(evidence=[cite, sched_d_rule])
        return value(ext, evidence=[cite, sched_d_rule])
    used_sched_d_ws = fact(context, "schedulej.used_schedule_d_tax_worksheet_2022", type="boolean",
                           label="Did you have to use the 2022 Schedule D Tax Worksheet?",
                           description="Yes if you filed 2022 Schedule D and answered Yes on line 17 and No on line 20 (i.e. 28% rate gain on line 18, unrecaptured section 1250 gain on line 19, or Form 4952 line 4g > 0).")
    if used_sched_d_ws:
        ext = fact(context, "schedulej.line_8_tax_from_2022_schedule_d_tax_worksheet", type="money",
                   label="2022 tax on Schedule J line 7 from the 2022 Schedule D Tax Worksheet",
                   description="Tax figured with the 2022 Schedule D Tax Worksheet in the 2022 Instructions for Schedule D (external publication), using Schedule J line 7 as taxable income, allocating 1/3 of Schedule J lines 2b and 2c to 2022, and using the 2022 Tax Rate Schedules for worksheet lines 34 and 36. If you filed Form 2555 for 2022, apply it through the 2022 Foreign Earned Income Tax Worksheet and enter that worksheet's line 6.")
        if ext is None:
            return no_value(evidence=[cite, sched_d_rule])
        return value(ext, evidence=[cite, sched_d_rule])
    fs = choice(context, "schedulej.filing_status_2022",
                label="Your filing status on your 2022 return",
                description="Filing status shown on your 2022 Form 1040, 1040-SR, or 1040-NR.",
                options={"single": "Single",
                         "married_filing_jointly": "Married filing jointly",
                         "married_filing_separately": "Married filing separately",
                         "head_of_household": "Head of household",
                         "qualifying_surviving_spouse": "Qualifying widow(er)"})
    if fs is None:
        return no_value(evidence=[cite, sched])

    filed_2555 = fact(context, "schedulej.filed_form_2555_2022", type="boolean",
                      label="Did you claim the foreign earned income or housing exclusion on Form 2555 for 2022?")
    has_qdcg = fact(context, "schedulej.had_qualified_dividends_or_capital_gain_2022", type="boolean",
                    label="Did you have qualified dividends or capital gain in 2022?",
                    description="Yes if you entered qualified dividends on your 2022 Form 1040 line 3a, entered capital gain distributions directly on 2022 Form 1040 line 7, or filed 2022 Schedule D and answered Yes on lines 17 and 20.")
    fei = instruction("federal.source_documents.i1040sj.section_0019", "3. Add lines 1 and 2c")
    fei6 = instruction("federal.source_documents.i1040sj.section_0019", "6. Subtract line 5 from line 4. Enter the result. If zero or less, enter -0-. Also include this amount\non your 2025 Schedule J, line 8")
    qw = instruction("federal.source_documents.i1040sj.section_0018", "Tax. Enter the smaller of line 25 or line 26 here and on your 2025 Schedule J, line 8.")
    q_r15 = instruction("federal.source_documents.i1040sj.section_0018", "Multiply line 19 by 15% (0.15)")
    q_r20 = instruction("federal.source_documents.i1040sj.section_0018", "Multiply line 22 by 20% (0.20)")
    c8 = qw
    c15 = qw

    line_2c = dollars(0)
    base_amount = line_7
    if filed_2555:
        f2a = fact(context, "schedulej.form_2555_lines_45_50_2022", type="money",
                   label="2022 Form 2555 lines 45 and 50 total",
                   description="Amount from your (and your spouse's, if filing jointly) 2022 Form 2555, lines 45 and 50.")
        f2b = fact(context, "schedulej.disallowed_deductions_excluded_income_2022", type="money",
                   label="2022 itemized deductions or exclusions not claimed because related to excluded income")
        if f2a is None:
            f2a = dollars(0)
        if f2b is None:
            f2b = dollars(0)
        line_2c = max(f2a - f2b, dollars(0))
        base_amount = line_7 + line_2c

    if has_qdcg:
        q2 = fact(context, "schedulej.qualified_dividends_2022", type="money",
                  label="Qualified dividends from your 2022 Form 1040, line 3a")
        q3 = fact(context, "schedulej.qdcg_worksheet_line_3_2022", type="money",
                  label="2022 capital gain amount for the Qualified Dividends worksheet",
                  description="If you filed 2022 Schedule D, the smaller of its line 15 or 16 (not less than zero); otherwise the amount from your 2022 Form 1040, line 7.")
        q5 = fact(context, "schedulej.form_4952_line_4g_2022", type="money",
                  label="Amount from your 2022 Form 4952, line 4g, if any")
        if q2 is None:
            q2 = dollars(0)
        if q3 is None:
            q3 = dollars(0)
        if q5 is None:
            q5 = dollars(0)
        q4 = q2 + q3
        q6 = max(q4 - q5, dollars(0))
        if filed_2555:
            excess = q6 - line_7
            if excess > dollars(0):
                new_q3 = max(q3 - excess, dollars(0))
                remaining = excess - (q3 - new_q3)
                new_q2 = max(q2 - remaining, dollars(0))
                q4 = new_q2 + new_q3
                q6 = max(q4 - q5, dollars(0))
        q1 = base_amount
        q7 = max(q1 - q6, dollars(0))
        if fs == "single" or fs == "married_filing_separately":
            q8 = dollars(41675)
            c8 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $41,675 if single or married filing separately.")
        elif fs == "head_of_household":
            q8 = dollars(55800)
            c8 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $55,800 if head of household.")
        else:
            q8 = dollars(83350)
            c8 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $83,350 if married filing jointly or qualifying widow(er).")
        q9 = min(q1, q8)
        q10 = min(q7, q9)
        q11 = q9 - q10
        q12 = min(q1, q6)
        q13 = q11
        q14 = q12 - q13
        if fs == "single":
            q15 = dollars(459750)
            c15 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $459,750 if single.")
        elif fs == "married_filing_separately":
            q15 = dollars(258600)
            c15 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $258,600 if married filing separately.")
        elif fs == "head_of_household":
            q15 = dollars(488500)
            c15 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $488,500 if head of household.")
        else:
            q15 = dollars(517200)
            c15 = instruction("federal.source_documents.i1040sj.section_0018", "\u2022 $517,200 if married filing jointly or qualifying widow(er).")
        q16 = min(q1, q15)
        q17 = q7 + q11
        q18 = max(q16 - q17, dollars(0))
        q19 = min(q14, q18)
        q20 = round_cents(q19 * 0.15)
        q21 = q11 + q19
        q22 = q12 - q21
        q23 = round_cents(q22 * 0.20)
        q24 = dollars(0)
        if q7 > dollars(0):
            b24 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, q7], type="money", column="base_amount")
            r24 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, q7], type="rate", column="rate")
            o24 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, q7], type="money", column="amount_over")
            if b24 is None or r24 is None or o24 is None:
                return no_value(evidence=[cite, sched, qw])
            q24 = round_cents(b24 + r24 * (q7 - o24))
        q25 = q20 + q23 + q24
        q26 = dollars(0)
        if q1 > dollars(0):
            b26 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, q1], type="money", column="base_amount")
            r26 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, q1], type="rate", column="rate")
            o26 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, q1], type="money", column="amount_over")
            if b26 is None or r26 is None or o26 is None:
                return no_value(evidence=[cite, sched, qw])
            q26 = round_cents(b26 + r26 * (q1 - o26))
        tax = min(q25, q26)
    else:
        b = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, base_amount], type="money", column="base_amount")
        r = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, base_amount], type="rate", column="rate")
        o = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, base_amount], type="money", column="amount_over")
        if b is None or r is None or o is None:
            return no_value(evidence=[cite, sched])
        tax = round_cents(b + r * (base_amount - o))

    if filed_2555:
        tax5 = dollars(0)
        if line_2c > dollars(0):
            b5 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, line_2c], type="money", column="base_amount")
            r5 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, line_2c], type="rate", column="rate")
            o5 = lookup(context, "federal.schedulej.tax_rate_schedules_2022", keys=[fs, line_2c], type="money", column="amount_over")
            if b5 is None or r5 is None or o5 is None:
                return no_value(evidence=[cite, sched, fei, fei6])
            tax5 = round_cents(b5 + r5 * (line_2c - o5))
        result = max(tax - tax5, dollars(0))
        if has_qdcg:
            return value(result, evidence=[cite, sched, fei, fei6, qw, q_r15, q_r20, c8, c15])
        return value(result, evidence=[cite, sched, fei, fei6])
    if has_qdcg:
        return value(tax, evidence=[cite, sched, qw, q_r15, q_r20, c8, c15])
    return value(tax, evidence=[cite, sched])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_13", type="money", mode="user_entry")
def base_year_2023_taxable_income_line_9(context):
    income = fact(
        context,
        "schedulej.base_year_2023_taxable_income",
        type="money",
        label="If you used Schedule J to figure your tax for: • 2024, enter the amount from your 2024 Schedule J, line 15. • 2023 but not 2024, enter the amount from your 2023 Schedule J, line 3. Otherwise, enter the taxable income from your 2023 Form 1040, 1040-SR, or 1040-NR, line 15. If zero or less, see instructions.",
    )
    cite = embedded("If you used Schedule J to figure your tax for:")
    if income is None:
        return no_value(evidence=[cite])
    return value(income, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_14", type="money", mode="copied")
def elected_farm_income_divided_by_three_line_10(context):
    line_6 = field(context, "federal.source_documents.f1040sj.page_1.field_10", type="money")
    cite = embedded("Enter the amount from line 6")
    if line_6 is None:
        return no_value(evidence=[cite])
    return value(line_6, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sj.page_1.field_15",
    type="money",
    mode="calculated",
    provides="schedulej.base_year_2023_taxable_income_combined",
)
def base_year_2023_taxable_income_combined_line_11(context):
    line_9 = field(context, "federal.source_documents.f1040sj.page_1.field_13", type="money")
    line_10 = field(context, "federal.source_documents.f1040sj.page_1.field_14", type="money")
    cite = embedded("Combine lines 9 and 10. If less than zero, enter as a negative amount")
    if line_9 is None or line_10 is None:
        return no_value(evidence=[cite])
    return value(line_9 + line_10, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_16", type="money", mode="calculated",
            provides="schedulej.tax_on_line_11")
def tax_on_line_11_line_12(context):
    cite = embedded("Figure the tax on the amount on line 11 using the 2023 tax rates. See instructions")
    zero_rule = instruction("federal.source_documents.i1040sj.section_0023", "If line 11 is zero or less, enter -0- on\nline 12.")
    sched = instruction("federal.source_documents.i1040sj.section_0024", "2023 Tax Rate Schedules\u2014Line 12")
    line_11 = field(context, "federal.source_documents.f1040sj.page_1.field_15", type="money")
    if line_11 is None:
        return no_value(evidence=[cite, zero_rule])
    if line_11 <= dollars(0):
        return value(dollars(0), evidence=[cite, zero_rule])
    line_2b = field(context, "federal.source_documents.f1040sj.page_1.field_5", type="money", blank="zero")
    sched_d_rule = instruction("federal.source_documents.i1040sj.section_0023",
                               "If your elected farm income includes\nnet capital gain, you must use the 2023\nSchedule D Tax Worksheet to figure the\ntax on the amount on line 11.")
    if line_2b > dollars(0):
        ext = fact(context, "schedulej.line_12_tax_from_2023_schedule_d_tax_worksheet", type="money",
                   label="2023 tax on Schedule J line 11 from the 2023 Schedule D Tax Worksheet",
                   description="Tax figured with the 2023 Schedule D Tax Worksheet in the 2023 Instructions for Schedule D (external publication), using Schedule J line 11 as taxable income, allocating 1/3 of Schedule J lines 2b and 2c to 2023, and using the 2023 Tax Rate Schedules for worksheet lines 42 and 44. If you filed Form 2555 for 2023, apply it through the 2023 Foreign Earned Income Tax Worksheet and enter that worksheet's line 6.")
        if ext is None:
            return no_value(evidence=[cite, sched_d_rule])
        return value(ext, evidence=[cite, sched_d_rule])
    used_sched_d_ws = fact(context, "schedulej.used_schedule_d_tax_worksheet_2023", type="boolean",
                           label="Did you have to use the 2023 Schedule D Tax Worksheet?",
                           description="Yes if you filed 2023 Schedule D and answered Yes on line 17 and No on line 20 (i.e. 28% rate gain on line 18, unrecaptured section 1250 gain on line 19, or Form 4952 line 4g > 0).")
    if used_sched_d_ws:
        ext = fact(context, "schedulej.line_12_tax_from_2023_schedule_d_tax_worksheet", type="money",
                   label="2023 tax on Schedule J line 11 from the 2023 Schedule D Tax Worksheet",
                   description="Tax figured with the 2023 Schedule D Tax Worksheet in the 2023 Instructions for Schedule D (external publication), using Schedule J line 11 as taxable income, allocating 1/3 of Schedule J lines 2b and 2c to 2023, and using the 2023 Tax Rate Schedules for worksheet lines 42 and 44. If you filed Form 2555 for 2023, apply it through the 2023 Foreign Earned Income Tax Worksheet and enter that worksheet's line 6.")
        if ext is None:
            return no_value(evidence=[cite, sched_d_rule])
        return value(ext, evidence=[cite, sched_d_rule])
    fs = choice(context, "schedulej.filing_status_2023",
                label="Your filing status on your 2023 return",
                description="Filing status shown on your 2023 Form 1040, 1040-SR, or 1040-NR.",
                options={"single": "Single",
                         "married_filing_jointly": "Married filing jointly",
                         "married_filing_separately": "Married filing separately",
                         "head_of_household": "Head of household",
                         "qualifying_surviving_spouse": "Qualifying widow(er)"})
    if fs is None:
        return no_value(evidence=[cite, sched])

    filed_2555 = fact(context, "schedulej.filed_form_2555_2023", type="boolean",
                      label="Did you claim the foreign earned income or housing exclusion on Form 2555 for 2023?")
    has_qdcg = fact(context, "schedulej.had_qualified_dividends_or_capital_gain_2023", type="boolean",
                    label="Did you have qualified dividends or capital gain in 2023?",
                    description="Yes if you entered qualified dividends on your 2023 Form 1040 line 3a, entered capital gain distributions directly on 2023 Form 1040 line 7, or filed 2023 Schedule D and answered Yes on lines 17 and 20.")
    fei = instruction("federal.source_documents.i1040sj.section_0026", "3. Add lines 1 and 2c")
    fei6 = instruction("federal.source_documents.i1040sj.section_0026", "6. Subtract line 5 from line 4. Enter the result. If zero or less, enter -0-. Also include this amount\non your 2025 Schedule J, line 12")
    qw = instruction("federal.source_documents.i1040sj.section_0025", "Tax. Enter the smaller of line 25 or line 26 here and on your 2025 Schedule J, line 12.")
    q_r15 = instruction("federal.source_documents.i1040sj.section_0025", "Multiply line 19 by 15% (0.15)")
    q_r20 = instruction("federal.source_documents.i1040sj.section_0025", "Multiply line 22 by 20% (0.20)")
    c8 = qw
    c15 = qw

    line_2c = dollars(0)
    base_amount = line_11
    if filed_2555:
        f2a = fact(context, "schedulej.form_2555_lines_45_50_2023", type="money",
                   label="2023 Form 2555 lines 45 and 50 total",
                   description="Amount from your (and your spouse's, if filing jointly) 2023 Form 2555, lines 45 and 50.")
        f2b = fact(context, "schedulej.disallowed_deductions_excluded_income_2023", type="money",
                   label="2023 itemized deductions or exclusions not claimed because related to excluded income")
        if f2a is None:
            f2a = dollars(0)
        if f2b is None:
            f2b = dollars(0)
        line_2c = max(f2a - f2b, dollars(0))
        base_amount = line_11 + line_2c

    if has_qdcg:
        q2 = fact(context, "schedulej.qualified_dividends_2023", type="money",
                  label="Qualified dividends from your 2023 Form 1040, line 3a")
        q3 = fact(context, "schedulej.qdcg_worksheet_line_3_2023", type="money",
                  label="2023 capital gain amount for the Qualified Dividends worksheet",
                  description="If you filed 2023 Schedule D, the smaller of its line 15 or 16 (not less than zero); otherwise the amount from your 2023 Form 1040, line 7.")
        q5 = fact(context, "schedulej.form_4952_line_4g_2023", type="money",
                  label="Amount from your 2023 Form 4952, line 4g, if any")
        if q2 is None:
            q2 = dollars(0)
        if q3 is None:
            q3 = dollars(0)
        if q5 is None:
            q5 = dollars(0)
        q4 = q2 + q3
        q6 = max(q4 - q5, dollars(0))
        if filed_2555:
            excess = q6 - line_11
            if excess > dollars(0):
                new_q3 = max(q3 - excess, dollars(0))
                remaining = excess - (q3 - new_q3)
                new_q2 = max(q2 - remaining, dollars(0))
                q4 = new_q2 + new_q3
                q6 = max(q4 - q5, dollars(0))
        q1 = base_amount
        q7 = max(q1 - q6, dollars(0))
        if fs == "single" or fs == "married_filing_separately":
            q8 = dollars(44625)
            c8 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $44,625 if single or married filing separately.")
        elif fs == "head_of_household":
            q8 = dollars(59750)
            c8 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $59,750 if head of household.")
        else:
            q8 = dollars(89250)
            c8 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $89,250 if married filing jointly or qualifying widow(er).")
        q9 = min(q1, q8)
        q10 = min(q7, q9)
        q11 = q9 - q10
        q12 = min(q1, q6)
        q13 = q11
        q14 = q12 - q13
        if fs == "single":
            q15 = dollars(492300)
            c15 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $492,300 if single.")
        elif fs == "married_filing_separately":
            q15 = dollars(276900)
            c15 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $276,900 if married filing separately.")
        elif fs == "head_of_household":
            q15 = dollars(523050)
            c15 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $523,050 if head of household.")
        else:
            q15 = dollars(553850)
            c15 = instruction("federal.source_documents.i1040sj.section_0025", "\u2022 $553,850 if married filing jointly or qualifying widow(er).")
        q16 = min(q1, q15)
        q17 = q7 + q11
        q18 = max(q16 - q17, dollars(0))
        q19 = min(q14, q18)
        q20 = round_cents(q19 * 0.15)
        q21 = q11 + q19
        q22 = q12 - q21
        q23 = round_cents(q22 * 0.20)
        q24 = dollars(0)
        if q7 > dollars(0):
            b24 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, q7], type="money", column="base_tax")
            r24 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, q7], type="rate", column="rate")
            o24 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, q7], type="money", column="amount_over")
            if b24 is None or r24 is None or o24 is None:
                return no_value(evidence=[cite, sched, qw])
            q24 = round_cents(b24 + r24 * (q7 - o24))
        q25 = q20 + q23 + q24
        q26 = dollars(0)
        if q1 > dollars(0):
            b26 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, q1], type="money", column="base_tax")
            r26 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, q1], type="rate", column="rate")
            o26 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, q1], type="money", column="amount_over")
            if b26 is None or r26 is None or o26 is None:
                return no_value(evidence=[cite, sched, qw])
            q26 = round_cents(b26 + r26 * (q1 - o26))
        tax = min(q25, q26)
    else:
        b = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, base_amount], type="money", column="base_tax")
        r = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, base_amount], type="rate", column="rate")
        o = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, base_amount], type="money", column="amount_over")
        if b is None or r is None or o is None:
            return no_value(evidence=[cite, sched])
        tax = round_cents(b + r * (base_amount - o))

    if filed_2555:
        tax5 = dollars(0)
        if line_2c > dollars(0):
            b5 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, line_2c], type="money", column="base_tax")
            r5 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, line_2c], type="rate", column="rate")
            o5 = lookup(context, "federal.schedulej.tax_rate_schedules_2023", keys=[fs, line_2c], type="money", column="amount_over")
            if b5 is None or r5 is None or o5 is None:
                return no_value(evidence=[cite, sched, fei, fei6])
            tax5 = round_cents(b5 + r5 * (line_2c - o5))
        result = max(tax - tax5, dollars(0))
        if has_qdcg:
            return value(result, evidence=[cite, sched, fei, fei6, qw, q_r15, q_r20, c8, c15])
        return value(result, evidence=[cite, sched, fei, fei6])
    if has_qdcg:
        return value(tax, evidence=[cite, sched, qw, q_r15, q_r20, c8, c15])
    return value(tax, evidence=[cite, sched])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_17", type="money", mode="user_entry")
def base_year_2024_taxable_income_line_13(context):
    income = fact(
        context,
        "schedulej.base_year_2024_taxable_income",
        type="money",
        label="If you used Schedule J to figure your tax for 2024, enter the amount from your 2024 Schedule J, line 3. Otherwise, enter the taxable income from your 2024 Form 1040, 1040-SR, or 1040-NR, line 15. If zero or less, see instructions",
    )
    cite = embedded("If you used Schedule J to figure your tax for 2024, enter the amount from your")
    if income is None:
        return no_value(evidence=[cite])
    return value(income, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_1.field_18", type="money", mode="copied")
def elected_farm_income_divided_by_three_line_14(context):
    line_6 = field(context, "federal.source_documents.f1040sj.page_1.field_10", type="money")
    cite = embedded("Enter the amount from line 6")
    if line_6 is None:
        return no_value(evidence=[cite])
    return value(line_6, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sj.page_1.field_19",
    type="money",
    mode="calculated",
    provides="schedulej.base_year_2024_taxable_income_combined",
)
def base_year_2024_taxable_income_combined_line_15(context):
    line_13 = field(context, "federal.source_documents.f1040sj.page_1.field_17", type="money")
    line_14 = field(context, "federal.source_documents.f1040sj.page_1.field_18", type="money")
    cite = embedded("Combine lines 13 and 14. If less than zero, enter as a negative amount")
    if line_13 is None or line_14 is None:
        return no_value(evidence=[cite])
    return value(line_13 + line_14, evidence=[cite])

@field_rule(target="federal.source_documents.f1040sj.page_1.field_20", type="money", mode="calculated",
            provides="schedulej.tax_on_line_15")
def tax_on_line_15_line_16(context):
    cite = embedded("Figure the tax on the amount on line 15 using the 2024 tax rates. See instructions")
    zero_rule = instruction("federal.source_documents.i1040sj.section_0029", "If line 15 is zero or less, enter -0- on\nline 16.")
    sched = instruction("federal.source_documents.i1040sj.section_0030", "2024 Tax Rate Schedules\u2014Line 16")
    line_15 = field(context, "federal.source_documents.f1040sj.page_1.field_19", type="money")
    if line_15 is None:
        return no_value(evidence=[cite, zero_rule])
    if line_15 <= dollars(0):
        return value(dollars(0), evidence=[cite, zero_rule])
    line_2b = field(context, "federal.source_documents.f1040sj.page_1.field_5", type="money", blank="zero")
    sched_d_rule = instruction("federal.source_documents.i1040sj.section_0029",
                               "If your elected farm income includes\nnet capital gain, you must use the 2024\nSchedule D Tax Worksheet to figure the\ntax on the amount on line 15.")
    if line_2b > dollars(0):
        ext = fact(context, "schedulej.line_16_tax_from_2024_schedule_d_tax_worksheet", type="money",
                   label="2024 tax on Schedule J line 15 from the 2024 Schedule D Tax Worksheet",
                   description="Tax figured with the 2024 Schedule D Tax Worksheet in the 2024 Instructions for Schedule D (external publication), using Schedule J line 15 as taxable income, allocating 1/3 of Schedule J lines 2b and 2c to 2024, and using the 2024 Tax Rate Schedules for worksheet lines 44 and 46. If you filed Form 2555 for 2024, apply it through the 2024 Foreign Earned Income Tax Worksheet and enter that worksheet's line 6.")
        if ext is None:
            return no_value(evidence=[cite, sched_d_rule])
        return value(ext, evidence=[cite, sched_d_rule])
    used_sched_d_ws = fact(context, "schedulej.used_schedule_d_tax_worksheet_2024", type="boolean",
                           label="Did you have to use the 2024 Schedule D Tax Worksheet?",
                           description="Yes if you filed 2024 Schedule D and answered Yes on line 17 and No on line 20 (i.e. 28% rate gain on line 18, unrecaptured section 1250 gain on line 19, or Form 4952 line 4g > 0).")
    if used_sched_d_ws:
        ext = fact(context, "schedulej.line_16_tax_from_2024_schedule_d_tax_worksheet", type="money",
                   label="2024 tax on Schedule J line 15 from the 2024 Schedule D Tax Worksheet",
                   description="Tax figured with the 2024 Schedule D Tax Worksheet in the 2024 Instructions for Schedule D (external publication), using Schedule J line 15 as taxable income, allocating 1/3 of Schedule J lines 2b and 2c to 2024, and using the 2024 Tax Rate Schedules for worksheet lines 44 and 46. If you filed Form 2555 for 2024, apply it through the 2024 Foreign Earned Income Tax Worksheet and enter that worksheet's line 6.")
        if ext is None:
            return no_value(evidence=[cite, sched_d_rule])
        return value(ext, evidence=[cite, sched_d_rule])
    fs = choice(context, "schedulej.filing_status_2024",
                label="Your filing status on your 2024 return",
                description="Filing status shown on your 2024 Form 1040, 1040-SR, or 1040-NR.",
                options={"single": "Single",
                         "married_filing_jointly": "Married filing jointly",
                         "married_filing_separately": "Married filing separately",
                         "head_of_household": "Head of household",
                         "qualifying_surviving_spouse": "Qualifying surviving spouse"})
    if fs is None:
        return no_value(evidence=[cite, sched])
    if fs == "married_filing_jointly" or fs == "qualifying_surviving_spouse":
        tk = "married_filing_jointly_or_qualifying_surviving_spouse"
    else:
        tk = fs

    filed_2555 = fact(context, "schedulej.filed_form_2555_2024", type="boolean",
                      label="Did you claim the foreign earned income or housing exclusion on Form 2555 for 2024?")
    has_qdcg = fact(context, "schedulej.had_qualified_dividends_or_capital_gain_2024", type="boolean",
                    label="Did you have qualified dividends or capital gain in 2024?",
                    description="Yes if you entered qualified dividends on your 2024 Form 1040 line 3a, entered capital gain distributions directly on 2024 Form 1040 line 7, or filed 2024 Schedule D and answered Yes on lines 17 and 20.")
    fei = instruction("federal.source_documents.i1040sj.section_0032", "3. Add lines 1 and 2c")
    fei6 = instruction("federal.source_documents.i1040sj.section_0032", "6. Subtract line 5 from line 4. Enter the result. If zero or less, enter -0-. Also include this amount\non your 2025 Schedule J, line 16")
    qw = instruction("federal.source_documents.i1040sj.section_0031", "Tax. Enter the smaller of line 25 or line 26 here and on your 2025 Schedule J, line 16.")
    q_r15 = instruction("federal.source_documents.i1040sj.section_0031", "Multiply line 19 by 15% (0.15)")
    q_r20 = instruction("federal.source_documents.i1040sj.section_0031", "Multiply line 22 by 20% (0.20)")
    c8 = qw
    c15 = qw

    line_2c = dollars(0)
    base_amount = line_15
    if filed_2555:
        f2a = fact(context, "schedulej.form_2555_lines_45_50_2024", type="money",
                   label="2024 Form 2555 lines 45 and 50 total",
                   description="Amount from your (and your spouse's, if filing jointly) 2024 Form 2555, lines 45 and 50.")
        f2b = fact(context, "schedulej.disallowed_deductions_excluded_income_2024", type="money",
                   label="2024 itemized deductions or exclusions not claimed because related to excluded income")
        if f2a is None:
            f2a = dollars(0)
        if f2b is None:
            f2b = dollars(0)
        line_2c = max(f2a - f2b, dollars(0))
        base_amount = line_15 + line_2c

    if has_qdcg:
        q2 = fact(context, "schedulej.qualified_dividends_2024", type="money",
                  label="Qualified dividends from your 2024 Form 1040, line 3a")
        q3 = fact(context, "schedulej.qdcg_worksheet_line_3_2024", type="money",
                  label="2024 capital gain amount for the Qualified Dividends worksheet",
                  description="If you filed 2024 Schedule D, the smaller of its line 15 or 16 (not less than zero); otherwise the amount from your 2024 Form 1040, line 7.")
        q5 = fact(context, "schedulej.form_4952_line_4g_2024", type="money",
                  label="Amount from your 2024 Form 4952, line 4g, if any")
        if q2 is None:
            q2 = dollars(0)
        if q3 is None:
            q3 = dollars(0)
        if q5 is None:
            q5 = dollars(0)
        q4 = q2 + q3
        q6 = max(q4 - q5, dollars(0))
        if filed_2555:
            excess = q6 - line_15
            if excess > dollars(0):
                new_q3 = max(q3 - excess, dollars(0))
                remaining = excess - (q3 - new_q3)
                new_q2 = max(q2 - remaining, dollars(0))
                q4 = new_q2 + new_q3
                q6 = max(q4 - q5, dollars(0))
        q1 = base_amount
        q7 = max(q1 - q6, dollars(0))
        if fs == "single" or fs == "married_filing_separately":
            q8 = dollars(47025)
            c8 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $47,025 if single or married filing separately.")
        elif fs == "head_of_household":
            q8 = dollars(63000)
            c8 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $63,000 if head of household.")
        else:
            q8 = dollars(94050)
            c8 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $94,050 if married filing jointly or qualifying surviving spouse.")
        q9 = min(q1, q8)
        q10 = min(q7, q9)
        q11 = q9 - q10
        q12 = min(q1, q6)
        q13 = q11
        q14 = q12 - q13
        if fs == "single":
            q15 = dollars(518900)
            c15 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $518,900 if single.")
        elif fs == "married_filing_separately":
            q15 = dollars(291850)
            c15 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $291,850 if married filing separately.")
        elif fs == "head_of_household":
            q15 = dollars(551350)
            c15 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $551,350 if head of household.")
        else:
            q15 = dollars(583750)
            c15 = instruction("federal.source_documents.i1040sj.section_0031", "\u2022 $583,750 if married filing jointly or qualifying surviving spouse.")
        q16 = min(q1, q15)
        q17 = q7 + q11
        q18 = max(q16 - q17, dollars(0))
        q19 = min(q14, q18)
        q20 = round_cents(q19 * 0.15)
        q21 = q11 + q19
        q22 = q12 - q21
        q23 = round_cents(q22 * 0.20)
        q24 = dollars(0)
        if q7 > dollars(0):
            b24 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, q7], type="money", column="base_amount")
            r24 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, q7], type="rate", column="rate")
            o24 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, q7], type="money", column="amount_over")
            if b24 is None or r24 is None or o24 is None:
                return no_value(evidence=[cite, sched, qw])
            q24 = round_cents(b24 + r24 * (q7 - o24))
        q25 = q20 + q23 + q24
        q26 = dollars(0)
        if q1 > dollars(0):
            b26 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, q1], type="money", column="base_amount")
            r26 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, q1], type="rate", column="rate")
            o26 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, q1], type="money", column="amount_over")
            if b26 is None or r26 is None or o26 is None:
                return no_value(evidence=[cite, sched, qw])
            q26 = round_cents(b26 + r26 * (q1 - o26))
        tax = min(q25, q26)
    else:
        b = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, base_amount], type="money", column="base_amount")
        r = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, base_amount], type="rate", column="rate")
        o = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, base_amount], type="money", column="amount_over")
        if b is None or r is None or o is None:
            return no_value(evidence=[cite, sched])
        tax = round_cents(b + r * (base_amount - o))

    if filed_2555:
        tax5 = dollars(0)
        if line_2c > dollars(0):
            b5 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, line_2c], type="money", column="base_amount")
            r5 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, line_2c], type="rate", column="rate")
            o5 = lookup(context, "federal.schedulej.tax_rate_schedules_2024", keys=[tk, line_2c], type="money", column="amount_over")
            if b5 is None or r5 is None or o5 is None:
                return no_value(evidence=[cite, sched, fei, fei6])
            tax5 = round_cents(b5 + r5 * (line_2c - o5))
        result = max(tax - tax5, dollars(0))
        if has_qdcg:
            return value(result, evidence=[cite, sched, fei, fei6, qw, q_r15, q_r20, c8, c15])
        return value(result, evidence=[cite, sched, fei, fei6])
    if has_qdcg:
        return value(tax, evidence=[cite, sched, qw, q_r15, q_r20, c8, c15])
    return value(tax, evidence=[cite, sched])

@field_rule(
    target="federal.source_documents.f1040sj.page_1.field_21",
    type="money",
    mode="calculated",
    provides="schedulej.tax_sum",
)
def tax_sum_line_17(context):
    line_4 = field(context, "federal.source_documents.f1040sj.page_1.field_8", type="money")
    line_8 = field(context, "federal.source_documents.f1040sj.page_1.field_12", type="money")
    line_12 = field(context, "federal.source_documents.f1040sj.page_1.field_16", type="money")
    line_16 = field(context, "federal.source_documents.f1040sj.page_1.field_20", type="money")
    cite = embedded("Add lines 4, 8, 12, and 16")
    if line_4 is None or line_8 is None or line_12 is None or line_16 is None:
        return no_value(evidence=[cite])
    return value(line_4 + line_8 + line_12 + line_16, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_2.field_1", type="money", mode="copied")
def amount_from_line_17_line_18(context):
    line_17 = field(context, "federal.source_documents.f1040sj.page_1.field_21", type="money")
    cite = embedded("Amount from line 17")
    if line_17 is None:
        return no_value(evidence=[cite])
    return value(line_17, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_2.field_2", type="money", mode="user_entry")
def base_year_2022_tax_line_19(context):
    tax_2022 = fact(
        context,
        "schedulej.base_year_2022_tax",
        type="money",
        label="If you used Schedule J to figure your tax for: • 2024, enter the amount from your 2024 Schedule J, line 12. • 2023 but not 2024, enter the amount from your 2023 Schedule J, line 16. • 2022 but not 2023 or 2024, enter the amount from your 2022 Schedule J, line 4. Otherwise, enter the tax from your 2022 Form 1040, 1040-SR, or 1040-NR, line 16.",
    )
    cite = embedded("If you used Schedule J to figure your tax for:")
    if tax_2022 is None:
        return no_value(evidence=[cite])
    return value(tax_2022, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_2.field_3", type="money", mode="user_entry")
def base_year_2023_tax_line_20(context):
    tax_2023 = fact(
        context,
        "schedulej.base_year_2023_tax",
        type="money",
        label="If you used Schedule J to figure your tax for: • 2024, enter the amount from your 2024 Schedule J, line 16. • 2023 but not 2024, enter the amount from your 2023 Schedule J, line 4. Otherwise, enter the tax from your 2023 Form 1040, 1040-SR, or 1040-NR, line 16.",
    )
    cite = embedded("If you used Schedule J to figure your tax for:")
    if tax_2023 is None:
        return no_value(evidence=[cite])
    return value(tax_2023, evidence=[cite])


@field_rule(target="federal.source_documents.f1040sj.page_2.field_4", type="money", mode="user_entry")
def base_year_2024_tax_line_21(context):
    tax_2024 = fact(
        context,
        "schedulej.base_year_2024_tax",
        type="money",
        label="If you used Schedule J to figure your tax for 2024, enter the amount from your 2024 Schedule J, line 4. Otherwise, enter the tax from your 2024 Form 1040, 1040-SR, or 1040-NR, line 16*",
    )
    cite = embedded("1040-SR, or 1040-NR, line 16* 21")
    if tax_2024 is None:
        return no_value(evidence=[cite])
    return value(tax_2024, evidence=[cite])

@field_rule(
    target="federal.source_documents.f1040sj.page_2.field_5",
    type="money",
    mode="calculated",
    provides="schedulej.base_years_tax_sum",
)
def base_years_tax_sum_line_22(context):
    line_19 = field(context, "federal.source_documents.f1040sj.page_2.field_2", type="money", blank="zero")
    line_20 = field(context, "federal.source_documents.f1040sj.page_2.field_3", type="money", blank="zero")
    line_21 = field(context, "federal.source_documents.f1040sj.page_2.field_4", type="money", blank="zero")
    cite = embedded("Add lines 19 through 21 .")
    return value(line_19 + line_20 + line_21, evidence=[cite])


@field_rule(
    target="federal.source_documents.f1040sj.page_2.field_6",
    type="money",
    mode="calculated",
    provides="schedulej.tax",
)
def tax_line_23(context):
    line_18 = field(context, "federal.source_documents.f1040sj.page_2.field_1", type="money")
    line_22 = field(context, "federal.source_documents.f1040sj.page_2.field_5", type="money", blank="zero")
    cite = embedded("Tax. Subtract line 22 from line 18. Also include this amount on Form 1040, 1040-SR, or 1040-NR,\nline 16 .")
    if line_18 is None:
        return no_value(evidence=[cite])
    return value(max(dollars(0), line_18 - line_22), evidence=[cite])
