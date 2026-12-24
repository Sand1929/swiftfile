@field_rule(target='va.source_documents.2025_schedule_a.page_1.field_1', type='text', mode='calculated', provides='schedule_a_taxpayer_ssn')
def schedule_a_taxpayer_ssn(context):
    source = embedded('Social Security Number')
    py_taxpayer_agi = semantic_value(context, 'income.conformity_federal_adjusted_gross_income.federal', type='money')
    py_spouse_agi = semantic_value(context, 'spouse.income.conformity_federal_adjusted_gross_income.federal', type='money')
    py_vagi = semantic_value(context, 'part_year_virginia_adjusted_gross_income', type='money')
    if py_taxpayer_agi is not None or py_spouse_agi is not None or py_vagi is not None:
        ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number', description='Primary taxpayer Social Security Number as shown on Form 760PY.')
    else:
        ssn = fact(context, 'taxpayer_ssn', type='text', label='Your Social Security Number', description='Taxpayer Social Security Number as shown on Form 760 or Form 763.')
    if ssn is None:
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])

@field_rule(target='va.source_documents.2025_schedule_a.page_1.field_2', type='text', mode='user_entry')
def schedule_a_taxpayer_name(context):
    source = embedded('Name(s) as shown on Virginia Return')
    name = fact(context, 'taxpayer_name', type='text', label='Name(s) as shown on Virginia return', description='Name(s) as shown on your Virginia income tax return.')
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])

@field_rule(target='va.source_documents.2025_schedule_a.page_1.field_3', type='choice', mode='user_entry')
def schedule_a_federal_filing_status(context):
    evidence = [embedded('Filing Status Claimed'), embedded('on Federal Return'), embedded('Enter in box to the right: 1=Single 2=Joint 3=Married Filing Separately 4=Head of'), embedded('household (HOH) 5=Qualifying surviving spouse (QSS)')]
    status = choice(context, 'federal_filing_status', label='Filing status claimed on federal return', description='Enter the code for the filing status claimed on your federal income tax return.', options={'1': 'Single', '2': 'Joint', '3': 'Married Filing Separately', '4': 'Head of household (HOH)', '5': 'Qualifying surviving spouse (QSS)'})
    if status is None:
        return no_value(evidence=[embedded('Filing Status Claimed'), embedded('on Federal Return'), embedded('Enter in box to the right: 1=Single 2=Joint 3=Married Filing Separately 4=Head of'), embedded('household (HOH) 5=Qualifying surviving spouse (QSS)')])
    return value(status, evidence=[embedded('Filing Status Claimed'), embedded('on Federal Return'), embedded('Enter in box to the right: 1=Single 2=Joint 3=Married Filing Separately 4=Head of'), embedded('household (HOH) 5=Qualifying surviving spouse (QSS)')])

@field_rule(target='va.source_documents.2025_schedule_a.page_1.field_4', type='money', mode='user_entry')
def schedule_a_medical_and_dental_expenses(context):
    source = embedded('Medical and dental expenses.')
    expenses = fact(context, 'medical_and_dental_expenses', type='money', label='Medical and dental expenses', description='Medical and dental expenses paid, not including expenses reimbursed or paid by others.')
    if expenses is None:
        return no_value(evidence=[source])
    return value(expenses, evidence=[source])

@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_5",
    type="money",
    mode="calculated",
    provides="federal_agi_conformity",
)
def schedule_a_federal_agi_conformity(context):
    form_line_2_a = embedded(
        "Enter federal adjusted gross income from Line 5 of the Conformity Worksheet on Page 2 of this"
    )
    form_line_2_b = embedded(
        "form. Part-year residents use only income attributable to Virginia residency. If negative enter 0."
    )
    ws_line_1_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "1. Federal Adjusted Gross Income (FAGI) from federal return",
    )
    ws_line_2_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "2. Conformity additions to FAGI",
    )
    ws_line_3_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "3. Subtotal. Add Lines 1 and 2",
    )
    ws_line_4_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "4. Conformity subtractions from FAGI",
    )
    ws_line_5_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "5. Conformity FAGI. Subtract Line 4 from Line 3",
    )

    itemized_claimed = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
        description="Indicate whether you claimed itemized deductions on your federal income tax return.",
    )
    if itemized_claimed is not True:
        return no_value(evidence=[form_line_2_a, form_line_2_b])

    py_va_fagi = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.va_resident",
        type="money",
    )
    py_spouse_va_fagi = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.va_resident",
        type="money",
    )
    py_fed_fagi = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    py_spouse_fed_fagi = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    if (
        py_va_fagi is not None
        or py_spouse_va_fagi is not None
        or py_fed_fagi is not None
        or py_spouse_fed_fagi is not None
    ):
        taxpayer_va = py_va_fagi if py_va_fagi is not None else dollars(0)
        spouse_va = py_spouse_va_fagi if py_spouse_va_fagi is not None else dollars(0)
        combined_py_fagi = taxpayer_va + spouse_va
        return value(
            max(dollars(0), combined_py_fagi),
            evidence=[form_line_2_a, form_line_2_b],
        )

    fagi = fact(
        context,
        "federal_adjusted_gross_income",
        type="money",
        label="Federal Adjusted Gross Income (FAGI)",
        description="Adjusted Gross Income from your federal income tax return (not federal taxable income).",
    )
    if fagi is None:
        return no_value(evidence=[form_line_2_a, form_line_2_b, ws_line_1_cite])

    form763_line_3 = semantic_value(
        context,
        "adjusted_gross_income_plus_additions",
        type="money",
    )
    form763_vagi = semantic_value(
        context,
        "nonresident_virginia_adjusted_gross_income",
        type="money",
    )
    is_form_763 = form763_line_3 is not None or form763_vagi is not None

    if is_form_763:
        ws_line_1 = fagi
        conformity_add = fact(
            context,
            "additions.conformity_addition",
            type="money",
            label="Conformity additions to FAGI",
            description="Conformity additions to federal adjusted gross income (Schedule 763 ADJ, Line 2a).",
        )
        conformity_sub = fact(
            context,
            "subtractions.conformity_subtraction",
            type="money",
            label="Conformity subtractions from FAGI",
            description="Conformity subtractions from federal adjusted gross income (Schedule 763 ADJ, Line 6a).",
        )
    else:
        fagi_is_loss = fact(
            context,
            "federal_agi_is_loss",
            type="boolean",
            label="Federal Adjusted Gross Income is a loss",
            description="Indicate whether federal adjusted gross income on Form 760, Line 1 is a loss.",
        )
        ws_line_1 = -abs(fagi) if fagi_is_loss is True else fagi
        conformity_add = fact(
            context,
            "conformity_addition",
            type="money",
            label="Conformity additions to FAGI",
            description="Conformity additions to federal adjusted gross income (Schedule ADJ, Line 2a).",
        )
        conformity_sub = fact(
            context,
            "conformity_subtraction",
            type="money",
            label="Conformity subtractions from FAGI",
            description="Conformity subtractions from federal adjusted gross income (Schedule ADJ, Line 6a).",
        )

    ws_line_2 = conformity_add if conformity_add is not None else dollars(0)
    ws_line_3 = ws_line_1 + ws_line_2
    ws_line_4 = conformity_sub if conformity_sub is not None else dollars(0)
    ws_line_5 = ws_line_3 - ws_line_4
    result = max(dollars(0), ws_line_5)

    return value(
        result,
        evidence=[
            form_line_2_a,
            form_line_2_b,
            ws_line_1_cite,
            ws_line_2_cite,
            ws_line_3_cite,
            ws_line_4_cite,
            ws_line_5_cite,
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_6",
    type="money",
    mode="calculated",
    provides="medical_expense_agi_floor",
)
def schedule_a_medical_expense_agi_floor(context):
    cite = embedded("Multiply Line 2 by 10% (0.10)")

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[cite])

    line_2 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_5",
        type="money",
    )
    if line_2 is None:
        return no_value(evidence=[cite])

    return value(round_dollars(line_2 * 0.10), evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_7",
    type="money",
    mode="calculated",
    provides="net_medical_and_dental_deduction",
)
def schedule_a_net_medical_and_dental_deduction(context):
    form_cite = embedded(
        "Subtract Line 3 from Line 1. If Line 3 is more than Line 1, enter -0-"
    )
    instr_cite = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0004",
        "For Virginia purposes,\nyou are allowed a medical expense deduction only for\nqualified expenses that exceed 10 percent of federal adjusted\ngross income.",
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[form_cite])

    line_1 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_4",
        type="money",
        blank="zero",
    )
    line_3 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_6",
        type="money",
        blank="zero",
    )

    result = max(dollars(0), line_1 - line_3)
    return value(result, evidence=[form_cite, instr_cite])

@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_8", type="boolean", mode="user_entry")
def schedule_a_claim_general_sales_tax_deduction(context):
    claim_sales_tax = fact(
        context,
        "claim_general_sales_tax_deduction",
        type="boolean",
        label="Claim general sales taxes instead of income taxes",
        description="Fill in this oval if you are claiming a deduction for general sales taxes instead of state and local income taxes on Line 5a.",
    )
    return value(
        claim_sales_tax,
        evidence=[
            embedded("5 a State and local income taxes or general sales taxes. If you are claiming a deduction for general"),
            embedded("sales taxes instead of income taxes, fill in this oval..........................................."),
            instruction(
                "va.source_documents.2025_schedule_a_instructions.section_0005",
                "If you are claiming a deduction for general sales\ntaxes instead of income taxes, you must fill in the oval",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_9", type="money", mode="user_entry")
def schedule_a_state_and_local_income_or_sales_taxes(context):
    form_line = embedded(
        "5 a State and local income taxes or general sales taxes. If you are claiming a deduction for general"
    )
    line_5a_inst = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0005",
        "If you are claiming a deduction for general sales\ntaxes instead of income taxes, you must fill in the oval and\nenter the state and local sales taxes paid by you during the\ntaxable year not to exceed the Virginia SALT cap amount.\nIf you are claiming a deduction for state and local income\ntaxes and your total itemized deductions are subject to the\nVirginia limited itemized deduction computation, the state\nand local income tax on Line 5a may not exceed the Virginia\nSALT cap amount. Otherwise, enter the state and local\nincome taxes paid during the taxable year and reported on\nthe federal return.",
    )
    salt_cap_inst = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0003",
        "The\napplicable cap amount is determined under federal law for\nthe taxable year and is generally $20,000 for married filing\nseparately and $40,000 for all other taxpayers for Taxable\nYear 2025 returns.",
    )
    limit_thresholds_inst = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0007",
        "Using your federal filing status, if the amount on Line 1 of\nForms 760, 760PY, or 763 exceeds $399,200 if jointly or\nqualifying surviving spouse; $365,950 if head of household;\n$332,700 if single; or $199,600 if married filing a separate\nreturn, use the Limited Itemized Deduction Worksheet to\ncompute your itemized deduction limitation amount",
    )
    diff_status_inst = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0007",
        "If your filing status is different for federal and Virginia purposes,\nuse the following rules when completing the Limited Itemized\nDeduction Worksheet. Complete Lines 1-11 of the worksheet\nbased upon your federal filing status as though you were a\nVirginia resident for the entire taxable year and skip 12(a).",
    )

    amount = fact(
        context,
        "state_and_local_income_or_sales_taxes",
        type="money",
        label="State and local income taxes or general sales taxes",
        description="State and local income taxes paid during the taxable year and reported on your federal return, or state and local general sales taxes paid if claiming the sales tax deduction.",
    )
    if amount is None:
        return no_value(evidence=[form_line, line_5a_inst])
    if amount <= dollars(0):
        return value(amount, evidence=[form_line, line_5a_inst])

    claim_sales_tax = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_8",
        type="boolean",
    )
    federal_status = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_3",
        type="choice",
    )

    apply_salt_cap = False
    full_year_fagi = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_5",
        type="money",
    )
    if claim_sales_tax:
        apply_salt_cap = True
    else:
        threshold = None
        if federal_status == "2" or federal_status == "5":
            threshold = dollars(399200)
        elif federal_status == "4":
            threshold = dollars(365950)
        elif federal_status == "1":
            threshold = dollars(332700)
        elif federal_status == "3":
            threshold = dollars(199600)

        if threshold is not None:
            status_differs = fact(
                context,
                "virginia_and_federal_filing_status_differ",
                type="boolean",
                label="Filing status differs between federal and Virginia returns",
                description="Indicates whether your filing status is different for federal and Virginia income tax purposes.",
            )
            py_federal_fagi = semantic_value(
                context,
                "income.conformity_federal_adjusted_gross_income.federal",
                type="money",
            )
            py_spouse_federal_fagi = semantic_value(
                context,
                "spouse.income.conformity_federal_adjusted_gross_income.federal",
                type="money",
            )
            is_part_year = py_federal_fagi is not None or py_spouse_federal_fagi is not None

            if status_differs:
                full_year_fagi = fact(
                    context,
                    "full_year_federal_filing_status_conformity_fagi",
                    type="money",
                    label="Full-year Conformity FAGI based on federal filing status",
                    description="Full-year Conformity Federal Adjusted Gross Income computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
                )
            elif is_part_year:
                if py_federal_fagi is not None and py_spouse_federal_fagi is not None:
                    full_year_fagi = py_federal_fagi + py_spouse_federal_fagi
                elif py_federal_fagi is not None:
                    full_year_fagi = py_federal_fagi
                else:
                    full_year_fagi = py_spouse_federal_fagi
            else:
                full_year_fagi = field(
                    context,
                    "va.source_documents.2025_schedule_a.page_1.field_5",
                    type="money",
                )

            if full_year_fagi is not None and full_year_fagi > threshold:
                if status_differs or is_part_year:
                    full_year_ws_line_1 = fact(
                        context,
                        "full_year_federal_filing_status_itemized_deductions",
                        type="money",
                        label="Full-year total itemized deductions (federal filing status)",
                        description="Full-year total itemized deductions (Limited Itemized Deduction Worksheet, Line 1) computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
                    )
                    full_year_ws_line_2 = fact(
                        context,
                        "full_year_federal_filing_status_non_limited_deductions",
                        type="money",
                        label="Full-year non-limited itemized deductions (federal filing status)",
                        description="Full-year medical and dental expenses, investment interest, casualty and theft losses, and gambling losses (Limited Itemized Deduction Worksheet, Line 2) computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
                    )
                    if full_year_ws_line_1 is not None:
                        if full_year_ws_line_2 is not None:
                            ws_line_3 = full_year_ws_line_1 - full_year_ws_line_2
                        else:
                            ws_line_3 = full_year_ws_line_1
                        apply_salt_cap = ws_line_3 > dollars(0)
                    else:
                        apply_salt_cap = True
                else:
                    apply_salt_cap = True

    if apply_salt_cap:
        federal_salt_cap = fact(
            context,
            "federal_salt_cap_amount",
            type="money",
            label="Federal SALT cap amount (from federal Schedule A)",
            description="Applicable federal state and local tax (SALT) deduction limitation for 2025 from federal Schedule A (generally $20,000 if married filing separately or $40,000 for all other filing statuses).",
        )
        if federal_salt_cap is not None:
            salt_cap = federal_salt_cap
        elif federal_status == "3":
            salt_cap = (
                max(
                    dollars(5000),
                    dollars(20000) - round_cents(max(dollars(0), full_year_fagi - dollars(250000)) * 0.30),
                )
                if full_year_fagi is not None
                else dollars(20000)
            )
        else:
            salt_cap = (
                max(
                    dollars(10000),
                    dollars(40000) - round_cents(max(dollars(0), full_year_fagi - dollars(500000)) * 0.30),
                )
                if full_year_fagi is not None
                else dollars(40000)
            )
        return value(
            min(amount, salt_cap),
            evidence=[form_line, line_5a_inst, salt_cap_inst, limit_thresholds_inst, diff_status_inst],
        )

    return value(
        amount,
        evidence=[form_line, line_5a_inst, salt_cap_inst, limit_thresholds_inst, diff_status_inst],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_10", type="money", mode="user_entry")
def schedule_a_state_and_local_real_estate_taxes(context):
    amount = fact(
        context,
        "state_and_local_real_estate_taxes",
        type="money",
        label="State and local real estate taxes",
        description="Actual amount of state and local real estate taxes paid during the taxable year (not subject to the Virginia SALT cap).",
    )
    return value(
        amount,
        evidence=[
            embedded("b State and local real estate taxes...............................................................................5b"),
            instruction(
                "va.source_documents.2025_schedule_a_instructions.section_0006",
                "Taxpayers may claim a deduction for the actual amount\nof real and personal property taxes paid and imposed by\nVirginia or any other taxing jurisdiction. The SALT cap does\nnot apply to this Virginia deduction, but all other restrictions\non this deduction do apply.",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_11", type="money", mode="user_entry")
def schedule_a_state_and_local_personal_property_taxes(context):
    amount = fact(
        context,
        "state_and_local_personal_property_taxes",
        type="money",
        label="State and local personal property taxes",
        description="Actual amount of state and local personal property taxes paid during the taxable year (not subject to the Virginia SALT cap).",
    )
    return value(
        amount,
        evidence=[
            embedded("c State and local personal property taxes......................................................................5c"),
            instruction(
                "va.source_documents.2025_schedule_a_instructions.section_0006",
                "Taxpayers may claim a deduction for the actual amount\nof real and personal property taxes paid and imposed by\nVirginia or any other taxing jurisdiction. The SALT cap does\nnot apply to this Virginia deduction, but all other restrictions\non this deduction do apply.",
            ),
        ],
    )

@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_12", type="text", mode="user_entry")
def schedule_a_other_deductible_taxes_description_row_1(context):
    description = fact(
        context,
        "other_deductible_taxes_description.row_1",
        type="text",
        label="Other deductible taxes (line 1)",
        description="Type and amount of other deductible taxes claimed on Line 6 (first entry).",
    )
    return value(
        description,
        evidence=[embedded("Other deductible taxes. List type and amount.")],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_13", type="text", mode="user_entry")
def schedule_a_other_deductible_taxes_description_row_2(context):
    description = fact(
        context,
        "other_deductible_taxes_description.row_2",
        type="text",
        label="Other deductible taxes (line 2)",
        description="Type and amount of other deductible taxes claimed on Line 6 (second entry).",
    )
    return value(
        description,
        evidence=[embedded("Other deductible taxes. List type and amount.")],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_14", type="boolean", mode="user_entry")
def schedule_a_foreign_income_taxes_claimed(context):
    claimed = fact(
        context,
        "foreign_income_taxes_claimed",
        type="boolean",
        label="Foreign income taxes claimed on Line 6",
        description="Mark if you are claiming a deduction for foreign income taxes on Line 6.",
    )
    return value(
        claimed,
        evidence=[
            embedded("Foreign income taxes"),
            instruction(
                "va.source_documents.2025_schedule_a_instructions.section_0008",
                "If a deduction for foreign income tax is claimed on Line\n6, mark the oval on Line 6, and include the foreign\nincome tax deduction in the reduction amount on Line\n18 as follows:",
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_15", type="money", mode="user_entry")
def schedule_a_other_deductible_taxes(context):
    amount = fact(
        context,
        "other_deductible_taxes",
        type="money",
        label="Other deductible taxes",
        description="Total amount of other deductible taxes claimed on Line 6.",
    )
    return value(
        amount,
        evidence=[embedded("Other deductible taxes. List type and amount.")],
    )


@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_16",
    type="money",
    mode="calculated",
    provides="total_taxes_paid",
)
def schedule_a_total_taxes_paid(context):
    cite = embedded(
        "Add Lines 5a, 5b, 5c, and 6.....................................................................................7"
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[cite])

    line_5a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_5c = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_15",
        type="money",
        blank="zero",
    )

    return value(line_5a + line_5b + line_5c + line_6, evidence=[cite])

@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_17", type="boolean", mode="user_entry")
def schedule_a_mortgage_loan_not_used_for_home(context):
    not_used_for_home = fact(
        context,
        "mortgage_loan_not_used_for_home",
        type="boolean",
        label="Mortgage loan not fully used to buy, build, or improve home",
        description="Fill in this oval if you did not use all of your home mortgage loan(s) to buy, build, or improve your home.",
    )
    return value(
        not_used_for_home,
        evidence=[
            embedded(
                "Home mortgage interest and points. If you didn’t use all of your home mortgage loan(s) to buy,\nbuild, or improve your home fill in this oval......................................................"
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_18", type="money", mode="user_entry")
def schedule_a_home_mortgage_interest_and_points_form_1098(context):
    amount = fact(
        context,
        "home_mortgage_interest_and_points_form_1098",
        type="money",
        label="Home mortgage interest and points reported on Form 1098",
        description="Home mortgage interest and points reported to you on federal Form 1098.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "a Home mortgage interest and points reported to you on federal Form 1098. ........................8a"
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_19", type="money", mode="user_entry")
def schedule_a_home_mortgage_interest_not_form_1098(context):
    amount = fact(
        context,
        "home_mortgage_interest_not_form_1098",
        type="money",
        label="Home mortgage interest not reported on Form 1098",
        description="Home mortgage interest paid that was not reported to you on federal Form 1098.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "b Home mortgage interest not reported to you on federal Form 1098. If paid to the person from"
            ),
            embedded(
                "whom you bought the home, show that person’s name, identifying no., and address."
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_20", type="text", mode="user_entry")
def schedule_a_home_mortgage_seller_identifying_information(context):
    seller_info = fact(
        context,
        "home_mortgage_seller_identifying_information",
        type="text",
        label="Home seller's name, identifying number, and address",
        description="If home mortgage interest not reported on Form 1098 was paid to the person from whom you bought the home, enter that person's name, identifying number, and address.",
    )
    return value(
        seller_info,
        evidence=[
            embedded(
                "whom you bought the home, show that person’s name, identifying no., and address."
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_21", type="money", mode="user_entry")
def schedule_a_points_not_reported_on_form_1098(context):
    amount = fact(
        context,
        "points_not_reported_on_form_1098",
        type="money",
        label="Points not reported on Form 1098",
        description="Deductible home mortgage points not reported to you on federal Form 1098.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "c Points not reported to you on federal Form 1098..........................................................8c"
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_22",
    type="money",
    mode="calculated",
    provides="total_home_mortgage_interest_and_points",
)
def schedule_a_total_home_mortgage_interest_and_points(context):
    cite = embedded(
        "e Add Lines 8a through 8c.........................................................................................8e"
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[cite])

    line_8a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_18",
        type="money",
        blank="zero",
    )
    line_8b = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_19",
        type="money",
        blank="zero",
    )
    line_8c = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_21",
        type="money",
        blank="zero",
    )

    return value(line_8a + line_8b + line_8c, evidence=[cite])

@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_23", type="money", mode="user_entry")
def schedule_a_investment_interest_expense(context):
    amount = fact(
        context,
        "investment_interest_expense",
        type="money",
        label="Investment interest",
        description="Deductible investment interest expense.",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "9\nInvestment interest. ..............................................................................................9"
            ),
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_24",
    type="money",
    mode="calculated",
    provides="total_interest_expense",
)
def schedule_a_total_interest_expense(context):
    cite = embedded(
        "10\nAdd Lines 8e and 9. ..............................................................................................10"
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[cite])

    line_8e = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_23",
        type="money",
        blank="zero",
    )

    return value(line_8e + line_9, evidence=[cite])


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_25", type="money", mode="user_entry")
def schedule_a_gifts_to_charity_by_cash_or_check(context):
    amount = fact(
        context,
        "gifts_to_charity_by_cash_or_check",
        type="money",
        label="Gifts to charity by cash or check",
        description="Charitable contributions made by cash or check (limited as defined under federal law).",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "11\nGifts by cash or check............................................................................................11"
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_26", type="money", mode="user_entry")
def schedule_a_gifts_to_charity_other_than_cash_or_check(context):
    amount = fact(
        context,
        "gifts_to_charity_other_than_cash_or_check",
        type="money",
        label="Gifts to charity other than by cash or check",
        description="Charitable contributions made other than by cash or check (limited as defined under federal law).",
    )
    return value(
        amount,
        evidence=[
            embedded("12\nOther than by cash or check.\n12"),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_27", type="money", mode="user_entry")
def schedule_a_charitable_contributions_carryover_from_prior_year(context):
    amount = fact(
        context,
        "charitable_contributions_carryover_from_prior_year",
        type="money",
        label="Charitable contributions carryover from prior year",
        description="Charitable contributions carryover from prior year (limited as defined under federal law).",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "13\nCarryover from prior year. .......................................................................................13"
            ),
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_28",
    type="money",
    mode="calculated",
    provides="total_charitable_contributions",
)
def schedule_a_total_charitable_contributions(context):
    cite = embedded(
        "14\nAdd Lines 11 through 13.........................................................................................14"
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[cite])

    line_11 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_25",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_26",
        type="money",
        blank="zero",
    )
    line_13 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_27",
        type="money",
        blank="zero",
    )

    return value(line_11 + line_12 + line_13, evidence=[cite])

@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_29", type="money", mode="user_entry")
def schedule_a_casualty_and_theft_losses_federally_declared_disaster(context):
    amount = fact(
        context,
        "casualty_and_theft_losses_federally_declared_disaster",
        type="money",
        label="Casualty and theft losses from a federally declared disaster",
        description="Casualty and theft loss(es) from a federally declared disaster (other than net qualified disaster losses), from Line 18 of federal Form 4684, recomputed using Virginia conformity federal adjusted gross income if conformity adjustments apply.",
    )
    return value(amount, evidence=[
        embedded("15. Casualty & Theft Losses from Form 4684"),
        instruction(
            "va.source_documents.2025_schedule_a.section_0001",
            "Casualty and Theft Loss (Line 15) may require modification due to conformity adjustments.",
        ),
    ])

@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_30", type="money", mode="user_entry")
def schedule_a_gambling_losses(context):
    amount = fact(
        context,
        "gambling_losses",
        type="money",
        label="Gambling losses",
        description="Deductible gambling losses (up to the amount of gambling winnings reported as income).",
    )
    return value(
        amount,
        evidence=[
            embedded(
                "16 a Gambling Losses..................................................................................................16a"
            ),
        ],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_31", type="text", mode="user_entry")
def schedule_a_other_itemized_deductions_description_row_1(context):
    description = fact(
        context,
        "other_itemized_deductions_description.row_1",
        type="text",
        label="Other itemized deductions (line 1)",
        description="Type and amount of other itemized deductions claimed on Line 16b (first entry).",
    )
    return value(
        description,
        evidence=[embedded("b Other. List type and amount. ▶")],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_32", type="text", mode="user_entry")
def schedule_a_other_itemized_deductions_description_row_2(context):
    description = fact(
        context,
        "other_itemized_deductions_description.row_2",
        type="text",
        label="Other itemized deductions (line 2)",
        description="Type and amount of other itemized deductions claimed on Line 16b (second entry).",
    )
    return value(
        description,
        evidence=[embedded("b Other. List type and amount. ▶")],
    )


@field_rule(target="va.source_documents.2025_schedule_a.page_1.field_33", type="money", mode="user_entry")
def schedule_a_other_itemized_deductions(context):
    amount = fact(
        context,
        "other_itemized_deductions",
        type="money",
        label="Other itemized deductions",
        description="Total amount of other itemized deductions claimed on Line 16b.",
    )
    return value(
        amount,
        evidence=[embedded("b Other. List type and amount. ▶")],
    )


@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_34",
    type="money",
    mode="calculated",
    provides="total_other_itemized_deductions",
)
def schedule_a_total_other_itemized_deductions(context):
    cite = embedded(
        "c Add Lines 16a and 16b. .........................................................................................16c"
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[cite])

    line_16a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_16b = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_33",
        type="money",
        blank="zero",
    )

    return value(line_16a + line_16b, evidence=[cite])

@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_35",
    type="money",
    mode="calculated",
    provides="total_itemized_deductions",
)
def schedule_a_total_itemized_deductions(context):
    form_line_17_a = embedded(
        "Add Lines 4, 7, 10, 14, 15, and 16c. Enter here. If Line 1 on Forms 760, 760PY, or 763 is"
    )
    form_line_17_b = embedded(
        "over $399,200 if filing jointly or qualifying surviving spouse, $365,950 if head of household,"
    )
    form_line_17_c = embedded(
        "$332,700 if single, or $199,600 if married filing a separate return, complete the itemized"
    )
    form_line_17_d = embedded(
        "deduction worksheet first. Itemized deductions may be limited. If so, enter amount from Line"
    )
    form_line_17_e = embedded(
        "12a or 12b of the limited itemized deduction worksheet............................................................ 17"
    )
    general_itemized_cite = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0002",
        "You must claim the same type of deductions\n(standard or itemized) on your Virginia return as you claimed\non your federal return. As a result, you may not claim itemized\ndeductions on your Virginia return if you claimed the standard\ndeduction on your federal return.",
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(evidence=[form_line_17_a, general_itemized_cite])

    conformity_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "Also use the amount on Line\n5 of this worksheet instead of Line 1 from Forms 760, 760PY, and 763 when computing Virginia Schedule A, Line 17.",
    )
    instr_thresholds = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0007",
        "Using your federal filing status, if the amount on Line 1 of\nForms 760, 760PY, or 763 exceeds $399,200 if jointly or\nqualifying surviving spouse; $365,950 if head of household;\n$332,700 if single; or $199,600 if married filing a separate\nreturn, use the Limited Itemized Deduction Worksheet to\ncompute your itemized deduction limitation amount to report\non Line 17 of the Virginia Schedule A",
    )
    instr_diff_status = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0007",
        "If your filing status is different for federal and Virginia purposes,\nuse the following rules when completing the Limited Itemized\nDeduction Worksheet. Complete Lines 1-11 of the worksheet\nbased upon your federal filing status as though you were a\nVirginia resident for the entire taxable year and skip 12(a).\nComplete Line 12(b) instead. Enter on Line 12(b) those\nitemized deductions that you may claim on your Virginia\nSchedule A. Note that taxpayers filing Form 760PY (part-\nyear residents) must enter only amounts paid while a Virginia\nresident when completing lines 12-13 on the worksheet.",
    )
    salt_cap_instr = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0003",
        "The\napplicable cap amount is determined under federal law for\nthe taxable year and is generally $20,000 for married filing\nseparately and $40,000 for all other taxpayers for Taxable\nYear 2025 returns.",
    )
    ws_salt_cap_note = instruction(
        "va.source_documents.2025_schedule_a.section_0004",
        "* When completing this worksheet, the amount from Line 5a of Schedule A may not exceed the Virginia SALT cap amount. See instructions.",
    )
    ws_line_1_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "Enter the total amount from Virginia Schedule A, Lines 4, 5a, 5b, 5c, 6, 10, 14, 15, and 16c.",
    )
    ws_line_2_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "2. Enter the total amount from Virginia Schedule A, Lines 4, 9, and 15, plus any gambling losses included on Line 16a",
    )
    ws_line_3_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "3. Subtract Line 2 from Line 1. If the result is zero or less, the limitation does not apply.",
    )
    ws_line_4_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "4. Multiply Line 3 above by 80% (0.80).",
    )
    ws_line_5_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "5. Enter the total from Line 1 of Form 760, Form 760PY, or Form 763 (or amount from Line 5 of the Conformity Worksheet).",
    )
    ws_line_7_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "7. Subtract Line 6 from Line 5. If the result is zero or less, stop here, the limitation does not apply.",
    )
    ws_line_8_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "8. Multiply Line 7 above by 3% (0.03).",
    )
    ws_line_9_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "9. Enter the smaller of Line 4 or Line 8.",
    )
    ws_line_10_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "10. Enter the amount from Line 3 above.",
    )
    ws_line_11_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "11. Divide Line 9 by Line 10. Enter the result to 3 decimal places.",
    )
    ws_line_12a_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "Subtract Line 9 from Line 1 and enter here and on Virginia Schedule A , Line 17.",
    )
    ws_line_12b_1_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "1) Enter the total amount from Virginia Schedule A Lines 4, 5a, 5b, 5c, 6, 10, 14,\n.00\n15, and 16c.",
    )
    ws_line_12b_2_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "2) Multiply the total amount from Virginia Schedule A, Lines 5a, 5b, 5c, 6, 8e, 14,\n.00\nand 16c (minus any gambling losses reported on Line 16a) by Line 11",
    )
    ws_line_12b_3_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "3) Subtract Line 2 from Line 1. Enter here and on Virginia Schedule A, Line 17.",
    )

    line_4 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_5a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_9",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_5c = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_16",
        type="money",
        blank="zero",
    )
    line_8e = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_16a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_16c = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_34",
        type="money",
        blank="zero",
    )

    plain_sum = line_4 + line_7 + line_10 + line_14 + line_15 + line_16c

    federal_status = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_3",
        type="choice",
    )
    ws6 = None
    if federal_status == "2" or federal_status == "5":
        ws6 = dollars(399200)
    elif federal_status == "4":
        ws6 = dollars(365950)
    elif federal_status == "1":
        ws6 = dollars(332700)
    elif federal_status == "3":
        ws6 = dollars(199600)

    if ws6 is None:
        return value(
            plain_sum,
            evidence=[
                form_line_17_a,
                form_line_17_b,
                form_line_17_c,
                form_line_17_d,
                form_line_17_e,
                instr_thresholds,
            ],
        )

    diff_filing_status = fact(
        context,
        "virginia_and_federal_filing_status_differ",
        type="boolean",
        label="Filing status differs between federal and Virginia returns",
        description="Indicates whether your filing status is different for federal and Virginia income tax purposes.",
    )

    taxpayer_full_fagi = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    spouse_full_fagi = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    is_form_760py = taxpayer_full_fagi is not None or spouse_full_fagi is not None

    if diff_filing_status is True:
        ws5 = fact(
            context,
            "full_year_federal_filing_status_conformity_fagi",
            type="money",
            label="Full-year Conformity FAGI based on federal filing status",
            description="Full-year Conformity Federal Adjusted Gross Income computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
        )
    elif is_form_760py:
        if taxpayer_full_fagi is not None and spouse_full_fagi is not None:
            ws5 = taxpayer_full_fagi + spouse_full_fagi
        elif taxpayer_full_fagi is not None:
            ws5 = taxpayer_full_fagi
        else:
            ws5 = spouse_full_fagi
    else:
        ws5 = field(
            context,
            "va.source_documents.2025_schedule_a.page_1.field_5",
            type="money",
        )

    if ws5 is None:
        return value(
            plain_sum,
            evidence=[
                form_line_17_a,
                form_line_17_b,
                form_line_17_c,
                form_line_17_d,
                form_line_17_e,
                conformity_cite,
                ws_line_5_cite,
                instr_thresholds,
                instr_diff_status,
            ],
        )

    ws7 = ws5 - ws6
    if ws7 <= dollars(0):
        return value(
            plain_sum,
            evidence=[
                form_line_17_a,
                form_line_17_b,
                form_line_17_c,
                form_line_17_d,
                form_line_17_e,
                conformity_cite,
                ws_line_5_cite,
                ws_line_7_cite,
                instr_thresholds,
                instr_diff_status,
            ],
        )

    if line_5a > dollars(0):
        federal_salt_cap = fact(
            context,
            "federal_salt_cap_amount",
            type="money",
            label="Federal SALT cap amount (from federal Schedule A)",
            description="Applicable federal state and local tax (SALT) deduction limitation for 2025 from federal Schedule A (generally $20,000 if married filing separately or $40,000 for all other filing statuses).",
        )
        if federal_salt_cap is not None:
            salt_cap = federal_salt_cap
        elif federal_status == "3":
            salt_cap = max(
                dollars(5000),
                dollars(20000) - round_cents(max(dollars(0), ws5 - dollars(250000)) * 0.30),
            )
        else:
            salt_cap = max(
                dollars(10000),
                dollars(40000) - round_cents(max(dollars(0), ws5 - dollars(500000)) * 0.30),
            )
        capped_5a = min(line_5a, salt_cap)
    else:
        capped_5a = line_5a

    va_ws1 = (
        line_4
        + capped_5a
        + line_5b
        + line_5c
        + line_6
        + line_10
        + line_14
        + line_15
        + line_16c
    )
    va_ws2 = line_4 + line_9 + line_15 + line_16a

    use_line_12b = is_form_760py or diff_filing_status is True
    if use_line_12b:
        full_year_ws1 = fact(
            context,
            "full_year_federal_filing_status_itemized_deductions",
            type="money",
            label="Full-year total itemized deductions (federal filing status)",
            description="Full-year total itemized deductions (Limited Itemized Deduction Worksheet, Line 1) computed using your federal filing status as though you were a Virginia resident for the entire taxable year, with Line 5a capped at the Virginia SALT cap.",
        )
        full_year_ws2 = fact(
            context,
            "full_year_federal_filing_status_non_limited_deductions",
            type="money",
            label="Full-year non-limited itemized deductions (federal filing status)",
            description="Full-year medical and dental expenses, investment interest, casualty and theft losses, and gambling losses (Limited Itemized Deduction Worksheet, Line 2) computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
        )
        if full_year_ws1 is not None:
            ws1 = full_year_ws1
            ws2 = full_year_ws2 if full_year_ws2 is not None else dollars(0)
        else:
            ws1 = va_ws1
            ws2 = va_ws2
    else:
        ws1 = va_ws1
        ws2 = va_ws2

    ws3 = ws1 - ws2
    if ws3 <= dollars(0):
        return value(
            plain_sum,
            evidence=[
                form_line_17_a,
                form_line_17_b,
                form_line_17_c,
                form_line_17_d,
                form_line_17_e,
                conformity_cite,
                ws_line_1_cite,
                ws_line_2_cite,
                ws_line_3_cite,
                ws_line_5_cite,
                ws_line_7_cite,
                ws_salt_cap_note,
                salt_cap_instr,
                instr_thresholds,
                instr_diff_status,
            ],
        )

    ws4 = round_dollars(ws3 * 0.80)
    ws8 = round_dollars(ws7 * 0.03)
    ws9 = min(ws4, ws8)

    if use_line_12b:
        ws10 = ws3
        ws11 = round_rate(ws9 / ws10, 3)
        line_12b_1 = va_ws1
        line_12b_subject = (
            capped_5a
            + line_5b
            + line_5c
            + line_6
            + line_8e
            + line_14
            + line_16c
            - line_16a
        )
        line_12b_2 = round_dollars(line_12b_subject * ws11)
        line_12b_3 = line_12b_1 - line_12b_2
        return value(
            line_12b_3,
            evidence=[
                form_line_17_a,
                form_line_17_b,
                form_line_17_c,
                form_line_17_d,
                form_line_17_e,
                conformity_cite,
                ws_line_1_cite,
                ws_line_2_cite,
                ws_line_3_cite,
                ws_line_4_cite,
                ws_line_5_cite,
                ws_line_7_cite,
                ws_line_8_cite,
                ws_line_9_cite,
                ws_line_10_cite,
                ws_line_11_cite,
                ws_line_12b_1_cite,
                ws_line_12b_2_cite,
                ws_line_12b_3_cite,
                ws_salt_cap_note,
                salt_cap_instr,
                instr_thresholds,
                instr_diff_status,
            ],
        )

    line_12a = ws1 - ws9
    return value(
        line_12a,
        evidence=[
            form_line_17_a,
            form_line_17_b,
            form_line_17_c,
            form_line_17_d,
            form_line_17_e,
            conformity_cite,
            ws_line_1_cite,
            ws_line_2_cite,
            ws_line_3_cite,
            ws_line_4_cite,
            ws_line_5_cite,
            ws_line_7_cite,
            ws_line_8_cite,
            ws_line_9_cite,
            ws_line_12a_cite,
            ws_salt_cap_note,
            salt_cap_instr,
            instr_thresholds,
        ],
    )

@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_36",
    type="money",
    mode="calculated",
    provides="state_and_local_and_foreign_income_taxes_itemized_subtraction",
)
def schedule_a_income_taxes_itemized_subtraction(context):
    form_line_18_a = embedded(
        "If your total on Line 17 was limited, enter the amount from Part B, Line 15 of the limited"
    )
    form_line_18_b = embedded(
        "itemized deduction worksheet here. Otherwise, enter the state and local income tax from Line"
    )
    form_line_18_c = embedded(
        "5a and any foreign income tax from Line 6 above. See instructions......................................... 18"
    )
    general_itemized_cite = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0002",
        "You must claim the same type of deductions\n(standard or itemized) on your Virginia return as you claimed\non your federal return. As a result, you may not claim itemized\ndeductions on your Virginia return if you claimed the standard\ndeduction on your federal return.",
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(
            evidence=[
                form_line_18_a,
                form_line_18_b,
                form_line_18_c,
                general_itemized_cite,
            ]
        )

    conformity_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0001",
        "Also use the amount on Line\n5 of this worksheet instead of Line 1 from Forms 760, 760PY, and 763 when computing Virginia Schedule A, Line 17.",
    )
    instr_thresholds = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0007",
        "Using your federal filing status, if the amount on Line 1 of\nForms 760, 760PY, or 763 exceeds $399,200 if jointly or\nqualifying surviving spouse; $365,950 if head of household;\n$332,700 if single; or $199,600 if married filing a separate\nreturn, use the Limited Itemized Deduction Worksheet to\ncompute your itemized deduction limitation amount to report\non Line 17 of the Virginia Schedule A and the proportional\nstate and local income tax modification to report on Line 18\nof the Virginia Schedule A.",
    )
    instr_diff_status = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0007",
        "If your filing status is different for federal and Virginia purposes,\nuse the following rules when completing the Limited Itemized\nDeduction Worksheet. Complete Lines 1-11 of the worksheet\nbased upon your federal filing status as though you were a\nVirginia resident for the entire taxable year and skip 12(a).\nComplete Line 12(b) instead. Enter on Line 12(b) those\nitemized deductions that you may claim on your Virginia\nSchedule A. Note that taxpayers filing Form 760PY (part-\nyear residents) must enter only amounts paid while a Virginia\nresident when completing lines 12-13 on the worksheet. Next,\ncomplete Lines 14-15 of the Limited Itemized Deduction\nWorksheet as instructed on the worksheet.",
    )
    instr_line_18 = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0008",
        "• For most taxpayers, the reduction amount entered\non Line 18 should equal Line 5a; however, there are\nexceptions explained below.\n• If Line 17 is limited based on completion of Part A of\nthe Limited Itemized Deduction Worksheet, then Line\n18 should equal the amount computed in Part B of the\nLimited Itemized Deduction Worksheet.\n• If general sales tax is claimed on Line 5a instead of state\nand local income tax, mark the oval on Line 5a and enter\nzero on Line 18.\n• If a deduction for foreign income tax is claimed on Line\n6, mark the oval on Line 6, and include the foreign\nincome tax deduction in the reduction amount on Line\n18 as follows:\n\n•\nFor taxpayers completing the Limited Itemized\nDeduction Worksheet, this computation is made in\nPart B of the worksheet.\n•\nFor other taxpayers claiming a deduction for state\nand local income taxes paid, enter the sum of Line\n6 and Line 5a on Line 18.\n•\nInclude the foreign income tax deduction on Line\n18 even if no state and local income tax deduction\nis claimed.",
    )
    salt_cap_instr = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0003",
        "The\napplicable cap amount is determined under federal law for\nthe taxable year and is generally $20,000 for married filing\nseparately and $40,000 for all other taxpayers for Taxable\nYear 2025 returns.",
    )
    ws_salt_cap_note = instruction(
        "va.source_documents.2025_schedule_a.section_0004",
        "* When completing this worksheet, the amount from Line 5a of Schedule A may not exceed the Virginia SALT cap amount. See instructions.",
    )
    ws_line_1_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "Enter the total amount from Virginia Schedule A, Lines 4, 5a, 5b, 5c, 6, 10, 14, 15, and 16c.",
    )
    ws_line_2_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "2. Enter the total amount from Virginia Schedule A, Lines 4, 9, and 15, plus any gambling losses included on Line 16a",
    )
    ws_line_3_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "3. Subtract Line 2 from Line 1. If the result is zero or less, the limitation does not apply.",
    )
    ws_line_4_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "4. Multiply Line 3 above by 80% (0.80).",
    )
    ws_line_5_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "5. Enter the total from Line 1 of Form 760, Form 760PY, or Form 763 (or amount from Line 5 of the Conformity Worksheet).",
    )
    ws_line_6_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "6. If federal filing status is married filing jointly or qualifying surviving spouse, enter $399,200; head of household,\n.00\n$365,950; single, $332,700; or married filing separately, $199,600.",
    )
    ws_line_7_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "7. Subtract Line 6 from Line 5. If the result is zero or less, stop here, the limitation does not apply.",
    )
    ws_line_8_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "8. Multiply Line 7 above by 3% (0.03).",
    )
    ws_line_9_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "9. Enter the smaller of Line 4 or Line 8.",
    )
    ws_line_10_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "10. Enter the amount from Line 3 above.",
    )
    ws_line_11_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0003",
        "11. Divide Line 9 by Line 10. Enter the result to 3 decimal places.",
    )
    ws_line_13_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0004",
        "*13. Enter state and local income tax from Virginia Schedule A, Line 5a. Part year residents enter only the amount paid\n.00\nwhile a resident. For foreign income tax, see instructions.",
    )
    ws_line_14_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0004",
        "Multiply Line 13 by Line 11",
    )
    ws_line_15_cite = instruction(
        "va.source_documents.2025_schedule_a.section_0004",
        "Subtract Line 14 from Line 13. Enter here and on Virginia Schedule A, Line 18.",
    )

    claim_sales_tax = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_8",
        type="boolean",
    )
    line_5a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_9",
        type="money",
        blank="zero",
    )
    foreign_claimed = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_14",
        type="boolean",
    )
    line_6 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_15",
        type="money",
        blank="zero",
    )

    unreduced_income_tax = dollars(0) if claim_sales_tax is True else line_5a
    foreign_income_tax = line_6 if foreign_claimed is True else dollars(0)
    unreduced_line_18 = unreduced_income_tax + foreign_income_tax

    federal_status = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_3",
        type="choice",
    )
    ws6 = None
    if federal_status == "2" or federal_status == "5":
        ws6 = dollars(399200)
    elif federal_status == "4":
        ws6 = dollars(365950)
    elif federal_status == "1":
        ws6 = dollars(332700)
    elif federal_status == "3":
        ws6 = dollars(199600)

    if ws6 is None:
        return value(
            unreduced_line_18,
            evidence=[
                form_line_18_a,
                form_line_18_b,
                form_line_18_c,
                instr_line_18,
                instr_thresholds,
                ws_line_6_cite,
            ],
        )

    diff_filing_status = fact(
        context,
        "virginia_and_federal_filing_status_differ",
        type="boolean",
        label="Filing status differs between federal and Virginia returns",
        description="Indicates whether your filing status is different for federal and Virginia income tax purposes.",
    )

    taxpayer_full_fagi = semantic_value(
        context,
        "income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    spouse_full_fagi = semantic_value(
        context,
        "spouse.income.conformity_federal_adjusted_gross_income.federal",
        type="money",
    )
    is_form_760py = taxpayer_full_fagi is not None or spouse_full_fagi is not None

    if diff_filing_status is True:
        ws5 = fact(
            context,
            "full_year_federal_filing_status_conformity_fagi",
            type="money",
            label="Full-year Conformity FAGI based on federal filing status",
            description="Full-year Conformity Federal Adjusted Gross Income computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
        )
    elif is_form_760py:
        if taxpayer_full_fagi is not None and spouse_full_fagi is not None:
            ws5 = taxpayer_full_fagi + spouse_full_fagi
        elif taxpayer_full_fagi is not None:
            ws5 = taxpayer_full_fagi
        else:
            ws5 = spouse_full_fagi
    else:
        ws5 = field(
            context,
            "va.source_documents.2025_schedule_a.page_1.field_5",
            type="money",
        )

    if ws5 is None:
        return value(
            unreduced_line_18,
            evidence=[
                form_line_18_a,
                form_line_18_b,
                form_line_18_c,
                conformity_cite,
                ws_line_5_cite,
                ws_line_6_cite,
                instr_thresholds,
                instr_diff_status,
                instr_line_18,
            ],
        )

    ws7 = ws5 - ws6
    if ws7 <= dollars(0):
        return value(
            unreduced_line_18,
            evidence=[
                form_line_18_a,
                form_line_18_b,
                form_line_18_c,
                conformity_cite,
                ws_line_5_cite,
                ws_line_6_cite,
                ws_line_7_cite,
                instr_thresholds,
                instr_diff_status,
                instr_line_18,
            ],
        )

    if line_5a > dollars(0):
        federal_salt_cap = fact(
            context,
            "federal_salt_cap_amount",
            type="money",
            label="Federal SALT cap amount (from federal Schedule A)",
            description="Applicable federal state and local tax (SALT) deduction limitation for 2025 from federal Schedule A (generally $20,000 if married filing separately or $40,000 for all other filing statuses).",
        )
        if federal_salt_cap is not None:
            salt_cap = federal_salt_cap
        elif federal_status == "3":
            salt_cap = max(
                dollars(5000),
                dollars(20000) - round_cents(max(dollars(0), ws5 - dollars(250000)) * 0.30),
            )
        else:
            salt_cap = max(
                dollars(10000),
                dollars(40000) - round_cents(max(dollars(0), ws5 - dollars(500000)) * 0.30),
            )
        capped_5a = min(line_5a, salt_cap)
    else:
        capped_5a = line_5a

    line_4 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_7",
        type="money",
        blank="zero",
    )
    line_5b = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_10",
        type="money",
        blank="zero",
    )
    line_5c = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_11",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_24",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_15 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_16a = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_16c = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_34",
        type="money",
        blank="zero",
    )

    va_ws1 = (
        line_4
        + capped_5a
        + line_5b
        + line_5c
        + line_6
        + line_10
        + line_14
        + line_15
        + line_16c
    )
    va_ws2 = line_4 + line_9 + line_15 + line_16a

    use_full_year_ws = is_form_760py or diff_filing_status is True
    if use_full_year_ws:
        full_year_ws1 = fact(
            context,
            "full_year_federal_filing_status_itemized_deductions",
            type="money",
            label="Full-year total itemized deductions (federal filing status)",
            description="Full-year total itemized deductions (Limited Itemized Deduction Worksheet, Line 1) computed using your federal filing status as though you were a Virginia resident for the entire taxable year, with Line 5a capped at the Virginia SALT cap.",
        )
        full_year_ws2 = fact(
            context,
            "full_year_federal_filing_status_non_limited_deductions",
            type="money",
            label="Full-year non-limited itemized deductions (federal filing status)",
            description="Full-year medical and dental expenses, investment interest, casualty and theft losses, and gambling losses (Limited Itemized Deduction Worksheet, Line 2) computed using your federal filing status as though you were a Virginia resident for the entire taxable year.",
        )
        if full_year_ws1 is not None:
            ws1 = full_year_ws1
            ws2 = full_year_ws2 if full_year_ws2 is not None else dollars(0)
        else:
            ws1 = va_ws1
            ws2 = va_ws2
    else:
        ws1 = va_ws1
        ws2 = va_ws2

    ws3 = ws1 - ws2
    if ws3 <= dollars(0):
        return value(
            unreduced_line_18,
            evidence=[
                form_line_18_a,
                form_line_18_b,
                form_line_18_c,
                conformity_cite,
                ws_line_1_cite,
                ws_line_2_cite,
                ws_line_3_cite,
                ws_line_5_cite,
                ws_line_6_cite,
                ws_line_7_cite,
                ws_salt_cap_note,
                salt_cap_instr,
                instr_thresholds,
                instr_diff_status,
                instr_line_18,
            ],
        )

    ws4 = round_dollars(ws3 * 0.80)
    ws8 = round_dollars(ws7 * 0.03)
    ws9 = min(ws4, ws8)
    ws10 = ws3
    ws11 = round_rate(ws9 / ws10, 3)

    capped_income_tax = dollars(0) if claim_sales_tax is True else capped_5a
    line_13 = capped_income_tax + foreign_income_tax
    line_14_ws = round_dollars(line_13 * ws11)
    line_15_ws = line_13 - line_14_ws

    return value(
        line_15_ws,
        evidence=[
            form_line_18_a,
            form_line_18_b,
            form_line_18_c,
            conformity_cite,
            ws_line_1_cite,
            ws_line_2_cite,
            ws_line_3_cite,
            ws_line_4_cite,
            ws_line_5_cite,
            ws_line_6_cite,
            ws_line_7_cite,
            ws_line_8_cite,
            ws_line_9_cite,
            ws_line_10_cite,
            ws_line_11_cite,
            ws_line_13_cite,
            ws_line_14_cite,
            ws_line_15_cite,
            ws_salt_cap_note,
            salt_cap_instr,
            instr_thresholds,
            instr_diff_status,
            instr_line_18,
        ],
    )


@field_rule(
    target="va.source_documents.2025_schedule_a.page_1.field_37",
    type="money",
    mode="calculated",
    provides="virginia_itemized_deductions",
)
def schedule_a_virginia_itemized_deductions(context):
    form_line_19_a = embedded(
        "Virginia Itemized Deductions: Subtract Line 18 from Line 17 and enter the result here and on"
    )
    form_line_19_b = embedded(
        "Form 760 Line 10, Form 760PY Line 11, or Form 763 Line 10. If negative enter 0................... 19"
    )
    general_itemized_cite = instruction(
        "va.source_documents.2025_schedule_a_instructions.section_0002",
        "You must claim the same type of deductions\n(standard or itemized) on your Virginia return as you claimed\non your federal return. As a result, you may not claim itemized\ndeductions on your Virginia return if you claimed the standard\ndeduction on your federal return.",
    )

    federal_itemized = fact(
        context,
        "federal_itemized_deductions_claimed",
        type="boolean",
        label="Did you claim itemized deductions on your federal return?",
    )
    if federal_itemized is not True:
        return no_value(
            evidence=[
                form_line_19_a,
                form_line_19_b,
                general_itemized_cite,
            ]
        )

    line_17 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_35",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "va.source_documents.2025_schedule_a.page_1.field_36",
        type="money",
        blank="zero",
    )

    return value(
        max(dollars(0), line_17 - line_18),
        evidence=[form_line_19_a, form_line_19_b],
    )
