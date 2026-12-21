@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_1",
    type="text",
    mode="copied",
)
def child_name_as_shown_on_return(context):
    source = embedded("Child’s name as shown on return")
    form540_taxable_income = semantic_value(context, "ca_taxable_income", type="money")
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    form540nr_name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    form540_name = semantic_value(context, "taxpayer.name", type="text")
    if (
        form540_taxable_income is None and form540nr_taxable_income is not None
    ) or form540nr_name is not None:
        if form540nr_name is not None and form540nr_name != "":
            return value(form540nr_name, evidence=[source])
        first_name = fact(
            context, "taxpayer_first_name", type="text", label="Your first name"
        )
        middle_initial = fact(
            context, "ca.form540nr.taxpayer.middle_initial", type="text", label="Initial"
        )
        last_name = fact(
            context, "taxpayer_last_name", type="text", label="Last name"
        )
        suffix = fact(
            context, "ca.form540nr.taxpayer.suffix", type="text", label="Suffix"
        )
    else:
        if form540_name is not None and form540_name != "":
            return value(form540_name, evidence=[source])
        first_name = fact(
            context, "taxpayer_first_name", type="text", label="Your first name"
        )
        middle_initial = fact(
            context, "taxpayer.middle_initial", type="text", label="Initial"
        )
        last_name = fact(
            context, "taxpayer_last_name", type="text", label="Last name"
        )
        suffix = fact(
            context, "taxpayer.suffix", type="text", label="Suffix"
        )
    full_name = ""
    for part in (first_name, middle_initial, last_name, suffix):
        if part is not None and part != "":
            if full_name == "":
                full_name = part
            else:
                full_name = full_name + " " + part
    if full_name == "":
        return no_value(evidence=[source])
    return value(full_name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_2",
    type="text",
    mode="copied",
)
def child_ssn_or_itin(context):
    source = embedded("Child’s SSN or ITIN")
    form540_taxable_income = semantic_value(context, "ca_taxable_income", type="money")
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    if form540_taxable_income is None and form540nr_taxable_income is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    else:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    if ssn is None or ssn == "":
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_3",
    type="text",
    mode="user_entry",
)
def parent_full_name(context):
    name = fact(
        context,
        "parent_name",
        type="text",
        label="Parent's name (first, initial, and last)",
        description=(
            "Name of the same parent identified at the top of federal Form 8615, "
            "or if no federal Form 8615 was filed, the parent determined under the "
            "FTB 3800 parent identification rules."
        ),
    )
    ev_form = embedded(
        "Parent’s name (first, initial, and last). (Caution: See instructions before completing.)"
    )
    ev_instr = instruction(
        "ca.source_documents.2025_3800_instructions.section_0004",
        "enter the name and SSN or ITIN of the same parent who was identiﬁed at the top of federal Form 8615.",
    )
    if name is None or name == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(name, evidence=[ev_form, ev_instr])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_4",
    type="text",
    mode="user_entry",
)
def parent_ssn_or_itin(context):
    ssn = fact(
        context,
        "parent_ssn",
        type="text",
        label="Parent's SSN or ITIN",
        description=(
            "Social Security Number (SSN) or Individual Taxpayer Identification "
            "Number (ITIN) of the parent identified above."
        ),
    )
    ev_form = embedded("Parent’s SSN or ITIN")
    ev_instr = instruction(
        "ca.source_documents.2025_3800_instructions.section_0004",
        "enter the name and SSN or ITIN of the same parent who was identiﬁed at the top of federal Form 8615.",
    )
    if ssn is None or ssn == "":
        return no_value(evidence=[ev_form, ev_instr])
    return value(ssn, evidence=[ev_form, ev_instr])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_5",
    type="choice",
    mode="choice",
)
def parent_filing_status_single(context):
    status = choice(
        context,
        "parent_filing_status",
        label="Parent’s filing status",
        options={
            "single": "Single",
            "married_rdp_filing_jointly": "Married/RDP filing jointly",
            "married_rdp_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse_rdp": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "single":
        return value("single", evidence=[embedded("Single")])
    return no_value(evidence=[embedded("Single")])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_6",
    type="choice",
    mode="choice",
)
def parent_filing_status_married_rdp_filing_jointly(context):
    status = choice(
        context,
        "parent_filing_status",
        label="Parent’s filing status",
        options={
            "single": "Single",
            "married_rdp_filing_jointly": "Married/RDP filing jointly",
            "married_rdp_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse_rdp": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "married_rdp_filing_jointly":
        return value("married_rdp_filing_jointly", evidence=[embedded("Married/RDP filing jointly")])
    return no_value(evidence=[embedded("Married/RDP filing jointly")])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_7",
    type="choice",
    mode="choice",
)
def parent_filing_status_married_rdp_filing_separately(context):
    status = choice(
        context,
        "parent_filing_status",
        label="Parent’s filing status",
        options={
            "single": "Single",
            "married_rdp_filing_jointly": "Married/RDP filing jointly",
            "married_rdp_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse_rdp": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "married_rdp_filing_separately":
        return value("married_rdp_filing_separately", evidence=[embedded("Married/RDP filing separately")])
    return no_value(evidence=[embedded("Married/RDP filing separately")])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_8",
    type="choice",
    mode="choice",
)
def parent_filing_status_head_of_household(context):
    status = choice(
        context,
        "parent_filing_status",
        label="Parent’s filing status",
        options={
            "single": "Single",
            "married_rdp_filing_jointly": "Married/RDP filing jointly",
            "married_rdp_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse_rdp": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "head_of_household":
        return value("head_of_household", evidence=[embedded("Head of household")])
    return no_value(evidence=[embedded("Head of household")])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_9",
    type="choice",
    mode="choice",
)
def parent_filing_status_qualifying_surviving_spouse_rdp(context):
    status = choice(
        context,
        "parent_filing_status",
        label="Parent’s filing status",
        options={
            "single": "Single",
            "married_rdp_filing_jointly": "Married/RDP filing jointly",
            "married_rdp_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse_rdp": "Qualifying surviving spouse/RDP",
        },
    )
    if status == "qualifying_surviving_spouse_rdp":
        return value("qualifying_surviving_spouse_rdp", evidence=[embedded("Qualifying surviving spouse/RDP")])
    return no_value(evidence=[embedded("Qualifying surviving spouse/RDP")])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_10",
    type="money",
    mode="calculated",
    provides="child_unearned_income",
)
def child_unearned_income(context):
    line_1_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0005",
        "Line 1 – Enter the child's unearned income.",
    )
    worksheet_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0005",
        "1. Enter the amount of the child's adjusted gross income from Form 540, line 17 or Form 540NR, line 17, whichever\napplies\n2. Enter the child's earned income (wages, tips, and other payments received for personal services performed)\n3. Subtract line 2 from line 1. Enter the result here and on form FTB 3800, line 1",
    )
    had_earned_income = fact(
        context,
        "child_had_earned_income",
        type="boolean",
        label="Did the child have earned income?",
        description="Whether the child had earned income such as wages, tips, or other payments received for personal services performed.",
    )
    if had_earned_income is None:
        return no_value(evidence=[worksheet_source])
    if had_earned_income:
        agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
        if agi is None:
            agi = semantic_value(
                context,
                "ca.form540nr.adjusted_gross_income_all_sources",
                type="money",
            )
        if agi is None:
            return no_value(evidence=[worksheet_source])
        earned_income = fact(
            context,
            "child_earned_income",
            type="money",
            label="Child's earned income",
            description="Wages, tips, and other payments received by the child for personal services performed.",
        )
        if earned_income is None:
            return no_value(evidence=[worksheet_source])
        return value(agi - earned_income, evidence=[worksheet_source])
    unearned_income = fact(
        context,
        "child_california_unearned_income",
        type="money",
        label="Child's unearned income taxable by California (from federal Form 8615, adjusted for California)",
        description="Child's unearned income taxable by California, such as taxable interest, ordinary dividends, and capital gains (in most cases from federal Form 8615, adjusted for California law).",
    )
    if unearned_income is None:
        return no_value(evidence=[line_1_source])
    return value(unearned_income, evidence=[line_1_source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_11",
    type="money",
    mode="calculated",
    provides="child_deduction_amount",
)
def child_deduction_amount(context):
    form_source = embedded(
        "2 If the child did not itemize deductions on Form 540 or Form 540NR, enter $2,700. If the child itemized"
    )
    itemized_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0005",
        "Line 2 – If the child itemized deductions, enter the greater of:\n\n• $2,700, or\n• $1,350 plus the portion of the amount on Form 540 or Form 540NR, line 18, that is directly connected with the\nproduction of the unearned income shown on form FTB 3800, line 1.",
    )
    form540_deductions = semantic_value(context, "deductions", type="money")
    if form540_deductions is not None:
        return_line_18 = form540_deductions
        schedule_ca_itemized = semantic_value(
            context,
            "itemized_deductions_after_agi_limitation",
            type="money",
        )
    else:
        return_line_18 = semantic_value(
            context,
            "ca.form540nr.itemized_or_standard_deduction",
            type="money",
        )
        schedule_ca_itemized = semantic_value(
            context,
            "schedule_ca_540nr_itemized_deductions_after_agi_limitation",
            type="money",
        )
    itemized = (
        return_line_18 is not None
        and schedule_ca_itemized is not None
        and schedule_ca_itemized > dollars(0)
        and schedule_ca_itemized >= return_line_18
    )
    if not itemized:
        return value(dollars(2700), evidence=[form_source])
    direct_deductions = fact(
        context,
        "child_itemized_deductions_direct_unearned_income",
        type="money",
        label="Itemized deductions directly connected with unearned income",
        description="Portion of the child's Form 540 or Form 540NR, line 18 itemized deductions directly connected with the production of the unearned income on form FTB 3800, line 1.",
    )
    if direct_deductions is None:
        direct_deductions = dollars(0)
    return value(
        max(dollars(2700), dollars(1350) + direct_deductions),
        evidence=[itemized_source],
    )


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_12",
    type="money",
    mode="calculated",
    provides="child_unearned_income_less_deductions",
)
def child_unearned_income_less_deductions(context):
    line_1 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_10",
        type="money",
    )
    line_2 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_11",
        type="money",
    )
    source = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_1 is None or line_2 is None:
        return no_value(evidence=[source])
    return value(line_1 - line_2, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_13",
    type="money",
    mode="copied",
)
def child_taxable_income(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    stop_source = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    source = embedded(
        "4 Enter the child’s taxable income from Form 540, line 19 or total taxable income from Form 540NR, line 19"
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[stop_source])
    taxable_income = semantic_value(context, "ca_taxable_income", type="money")
    if taxable_income is None:
        taxable_income = semantic_value(
            context,
            "ca.form540nr.total_taxable_income",
            type="money",
        )
    if taxable_income is None:
        return no_value(evidence=[source])
    return value(taxable_income, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_14",
    type="money",
    mode="calculated",
    provides="child_net_unearned_income",
)
def child_net_unearned_income(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_4 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_13",
        type="money",
    )
    stop_source = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    source = embedded(
        "Line 5. Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[stop_source])
    if line_4 is None:
        return no_value(evidence=[source])
    return value(min(line_3, line_4), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_15",
    type="money",
    mode="user_entry",
)
def parent_taxable_income(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    line_5_stop = embedded(
        "Line 5. Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    source = embedded(
        "Part II, Line 6. Enter the parent's taxable income from Form 540, line 19; or total taxable income from Form 540NR, line 19. If zero or less, enter 0. See instructions."
    )
    income = fact(
        context,
        "parent_taxable_income",
        type="money",
        label="Parent’s taxable income from Form 540, line 19 or Form 540NR, line 19",
        description="Taxable income from Form 540, line 19, or total taxable income from Form 540NR, line 19 of the parent whose name is shown at the top of form FTB 3800. If zero or less, enter 0.",
    )
    if income is None:
        return no_value(evidence=[source])
    if income <= dollars(0):
        return value(dollars(0), evidence=[source])
    return value(income, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_16",
    type="money",
    mode="user_entry",
)
def other_children_net_unearned_income(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    line_5_stop = embedded(
        "Line 5. Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    source = embedded(
        "Line 7. Enter the total net unearned income, if any, from form(s) F T B 3800, line 5, of all other children of the parent identified above. Do not include the amount from line 5 above."
    )
    amount = fact(
        context,
        "other_children_net_unearned_income",
        type="money",
        label="Total net unearned income from form(s) FTB 3800, line 5, of all other children of the parent",
        description="Total net unearned income, if any, from line 5 of form(s) FTB 3800 of all other children of the parent identified above. Do not include the amount from line 5 of this form.",
    )
    if amount is None:
        return no_value(evidence=[source])
    return value(amount, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_17",
    type="money",
    mode="calculated",
    provides="parent_taxable_income_plus_all_children_net_unearned_income",
)
def parent_taxable_income_plus_all_children_net_unearned_income(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    line_5_stop = embedded(
        "Line 5. Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_6 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_15",
        type="money",
        blank="zero",
    )
    line_7 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_16",
        type="money",
        blank="zero",
    )
    source = embedded("Line 8. Add line 5 through line 7.")
    return value(line_5 + line_6 + line_7, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_18",
    type="money",
    mode="calculated",
    provides="tax_on_parent_taxable_income_plus_all_children_net_unearned_income",
)
def tax_on_parent_taxable_income_plus_all_children_net_unearned_income(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    line_5_stop = embedded(
        "Line 5. Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_9_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0006",
        "Line 9 – Use the California tax table or tax rate schedules in the 2025 instructions for Form 540 to ﬁnd the tax for the\namount on line 8, based on the parent's ﬁling status.",
    )
    nr_worksheet_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0006",
        "Form 540NR Filers: To ﬁgure a revised California adjusted gross income and a tentative tax based on the parent's\ntax rate, complete the following worksheet.\n\n1. Enter the child's portion of the net unearned income that must be included in the child's CA adjusted gross income\n2. Enter parent's CA adjusted gross income from Form 540NR, Line 32. If the parents have other children for whom\nform FTB 3800 was completed, add the other children's CA sourced net unearned income to the parent's CA\nadjusted gross income.\n3. Add line A and line B\n\n4. Enter the child's net unearned income (form FTB 3800, line 5)\n5. Enter parent's adjusted gross income from all sources from Form 540NR, line 17. If the parents have other\nchildren for whom form FTB 3800 was completed, add the other children's net unearned income to the parent's\nadjusted gross income from all sources.\n6. Add line D and line E\n7. Divide line C by line F (not to exceed 1.0)\n8. Enter the parent's total itemized deductions or standard deduction from Form 540NR, line 18\n9. Multiply line H by line G\n10. Subtract line I from line C\n11. Subtract line H from line F\n12. Find the tax on the amount on line K for the parent's ﬁling status (use the tax table or tax rate schedules in the\n2025 instructions for Form 540NR)\n13. Divide line L by line K\n14. Multiply line J by line M. Enter the result on form FTB 3800, line 9. If zero or less, enter -0-",
    )
    form540_taxable_income = semantic_value(
        context, "ca_taxable_income", type="money"
    )
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    is_540nr = (
        form540_taxable_income is None and form540nr_taxable_income is not None
    )
    if is_540nr:
        active_source = nr_worksheet_source
    else:
        active_source = line_9_source
    status_single = field(
        context, "ca.source_documents.2025_3800.page_1.field_5", type="choice"
    )
    status_mfj = field(
        context, "ca.source_documents.2025_3800.page_1.field_6", type="choice"
    )
    status_mfs = field(
        context, "ca.source_documents.2025_3800.page_1.field_7", type="choice"
    )
    status_hoh = field(
        context, "ca.source_documents.2025_3800.page_1.field_8", type="choice"
    )
    status_qss = field(
        context, "ca.source_documents.2025_3800.page_1.field_9", type="choice"
    )
    if status_single is not None:
        parent_status = status_single
    elif status_mfj is not None:
        parent_status = status_mfj
    elif status_mfs is not None:
        parent_status = status_mfs
    elif status_hoh is not None:
        parent_status = status_hoh
    elif status_qss is not None:
        parent_status = status_qss
    else:
        return no_value(evidence=[active_source])
    line_j = dollars(0)
    line_k = dollars(0)
    if is_540nr:
        line_a = fact(
            context,
            "child_540nr_ca_net_unearned_income",
            type="money",
            label="Child’s California-sourced net unearned income",
            description="The portion of the child's net unearned income (form FTB 3800, line 5) that must be included in the child's California adjusted gross income.",
        )
        parent_540nr_ca_agi = fact(
            context,
            "parent_540nr_ca_agi",
            type="money",
            label="Parent’s California AGI from Form 540NR, line 32",
            description="Parent's California adjusted gross income from the parent's Form 540NR, line 32.",
        )
        line_7 = field(
            context,
            "ca.source_documents.2025_3800.page_1.field_16",
            type="money",
            blank="zero",
        )
        other_children_ca_unearned = dollars(0)
        if line_7 > dollars(0):
            other_children_ca_input = fact(
                context,
                "other_children_540nr_ca_net_unearned_income",
                type="money",
                label="Other children’s California-sourced net unearned income",
                description="Total California-sourced net unearned income of other children of the parent for whom form FTB 3800 was completed.",
            )
            if other_children_ca_input is not None:
                other_children_ca_unearned = other_children_ca_input
        parent_540nr_total_agi = fact(
            context,
            "parent_540nr_total_agi",
            type="money",
            label="Parent’s adjusted gross income from all sources from Form 540NR, line 17",
            description="Parent's adjusted gross income from all sources from the parent's Form 540NR, line 17.",
        )
        line_h = fact(
            context,
            "parent_540nr_deductions",
            type="money",
            label="Parent’s total itemized deductions or standard deduction from Form 540NR, line 18",
            description="Parent's total itemized deductions or standard deduction from the parent's Form 540NR, line 18.",
        )
        if (
            line_a is None
            or parent_540nr_ca_agi is None
            or parent_540nr_total_agi is None
            or line_h is None
        ):
            return no_value(evidence=[nr_worksheet_source])
        line_b = parent_540nr_ca_agi + other_children_ca_unearned
        line_c = line_a + line_b
        line_d = line_5
        line_e = parent_540nr_total_agi + line_7
        line_f = line_d + line_e
        if line_f <= dollars(0) or line_c <= dollars(0):
            line_g = 0
        else:
            line_g = min(line_c / line_f, 1)
        line_i = line_h * line_g
        line_j = line_c - line_i
        line_k = line_f - line_h
        taxable_amount = line_k
    else:
        line_8 = field(
            context,
            "ca.source_documents.2025_3800.page_1.field_17",
            type="money",
        )
        if line_8 is None:
            return no_value(evidence=[line_9_source])
        taxable_amount = line_8
    rounded_amount = round_dollars(taxable_amount)
    if rounded_amount <= dollars(50):
        computed_tax = dollars(0)
    else:
        if rounded_amount <= dollars(99950):
            eval_amount = (
                ((rounded_amount - dollars(51)) // dollars(100)) * dollars(100)
                + dollars(100)
            )
        elif rounded_amount <= dollars(100000):
            eval_amount = dollars(99975.50)
        else:
            eval_amount = taxable_amount
        if parent_status in ("single", "married_rdp_filing_separately"):
            if eval_amount <= dollars(11079):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(26264):
                raw_tax = dollars(110.79) + (eval_amount - dollars(11079)) * 0.02
            elif eval_amount <= dollars(41452):
                raw_tax = dollars(414.49) + (eval_amount - dollars(26264)) * 0.04
            elif eval_amount <= dollars(57542):
                raw_tax = dollars(1022.01) + (eval_amount - dollars(41452)) * 0.06
            elif eval_amount <= dollars(72724):
                raw_tax = dollars(1987.41) + (eval_amount - dollars(57542)) * 0.08
            elif eval_amount <= dollars(371479):
                raw_tax = dollars(3201.97) + (eval_amount - dollars(72724)) * 0.093
            elif eval_amount <= dollars(445771):
                raw_tax = dollars(30986.19) + (eval_amount - dollars(371479)) * 0.103
            elif eval_amount <= dollars(742953):
                raw_tax = dollars(38638.27) + (eval_amount - dollars(445771)) * 0.113
            else:
                raw_tax = dollars(72219.84) + (eval_amount - dollars(742953)) * 0.123
        elif parent_status in (
            "married_rdp_filing_jointly",
            "qualifying_surviving_spouse_rdp",
        ):
            if eval_amount <= dollars(22158):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(52528):
                raw_tax = dollars(221.58) + (eval_amount - dollars(22158)) * 0.02
            elif eval_amount <= dollars(82904):
                raw_tax = dollars(828.98) + (eval_amount - dollars(52528)) * 0.04
            elif eval_amount <= dollars(115084):
                raw_tax = dollars(2044.02) + (eval_amount - dollars(82904)) * 0.06
            elif eval_amount <= dollars(145448):
                raw_tax = dollars(3974.82) + (eval_amount - dollars(115084)) * 0.08
            elif eval_amount <= dollars(742958):
                raw_tax = dollars(6403.94) + (eval_amount - dollars(145448)) * 0.093
            elif eval_amount <= dollars(891542):
                raw_tax = dollars(61972.37) + (eval_amount - dollars(742958)) * 0.103
            elif eval_amount <= dollars(1485906):
                raw_tax = dollars(77276.52) + (eval_amount - dollars(891542)) * 0.113
            else:
                raw_tax = dollars(144439.65) + (eval_amount - dollars(1485906)) * 0.123
        elif parent_status == "head_of_household":
            if eval_amount <= dollars(22173):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(52530):
                raw_tax = dollars(221.73) + (eval_amount - dollars(22173)) * 0.02
            elif eval_amount <= dollars(67716):
                raw_tax = dollars(828.87) + (eval_amount - dollars(52530)) * 0.04
            elif eval_amount <= dollars(83805):
                raw_tax = dollars(1436.31) + (eval_amount - dollars(67716)) * 0.06
            elif eval_amount <= dollars(98990):
                raw_tax = dollars(2401.65) + (eval_amount - dollars(83805)) * 0.08
            elif eval_amount <= dollars(505208):
                raw_tax = dollars(3616.45) + (eval_amount - dollars(98990)) * 0.093
            elif eval_amount <= dollars(606251):
                raw_tax = dollars(41394.72) + (eval_amount - dollars(505208)) * 0.103
            elif eval_amount <= dollars(1010417):
                raw_tax = dollars(51802.15) + (eval_amount - dollars(606251)) * 0.113
            else:
                raw_tax = dollars(97472.91) + (eval_amount - dollars(1010417)) * 0.123
        else:
            return no_value(evidence=[active_source])
        computed_tax = max(round_dollars(raw_tax), dollars(0))
    if is_540nr:
        if line_k <= dollars(0) or computed_tax <= dollars(0):
            return value(dollars(0), evidence=[nr_worksheet_source])
        line_m = computed_tax / line_k
        return value(
            max(round_dollars(line_j * line_m), dollars(0)),
            evidence=[nr_worksheet_source],
        )
    return value(max(computed_tax, dollars(0)), evidence=[line_9_source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_19",
    type="money",
    mode="calculated",
    provides="parent_tax",
)
def parent_tax(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "Line 3. Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    line_5_stop = embedded(
        "Line 5. Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete the rest of this form but attach it to the child's return."
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    form_source = embedded(
        "Line 10. Enter the parent's tax from Form 540, line 31. See instructions for Form 540N R filers. Do not include any tax from form F T B 3803."
    )
    line_10_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0006",
        "Line 10 – Enter the tax shown on the tax return of the parent identiﬁed at the top of form FTB 3800 from Form 540,\nline 31.",
    )
    nr_line_10_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0006",
        "Form 540NR Filers: If the parent's tax amount on Form 540NR, line 37 does not include an amount from form FTB\n3803, then enter the parent's tax amount from Form 540NR, line 37.",
    )
    nr_worksheet_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0006",
        "If the parent's tax amount on Form 540NR, line 37 includes an amount from form FTB 3803, revise the parent's tax by\ncompleting the following worksheet.\n\n1. Enter the tax from the parent's Form 540NR, line 31\n2. Enter the tax from form FTB 3803\n3. Subtract line B from line A\n4. Enter the amount from the parent's Form 540NR, line 19\n5. Divide line C by line D\n6. Enter the amount from the parent's Form 540NR, line 35\n7. Multiply line F by line E. Enter the result on form FTB 3800, line 10",
    )
    form540_taxable_income = semantic_value(
        context, "ca_taxable_income", type="money"
    )
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    is_540nr = (
        form540_taxable_income is None and form540nr_taxable_income is not None
    )
    if not is_540nr:
        parent_540_tax = fact(
            context,
            "parent_form_540_line_31_tax",
            type="money",
            label="Parent’s tax from parent’s Form 540, line 31 (excluding any tax from form FTB 3803)",
            description="Tax shown on the parent's Form 540, line 31, excluding any tax from form FTB 3803. If the parent filed a joint return, enter the tax shown on that return.",
        )
        if parent_540_tax is None:
            return no_value(evidence=[form_source, line_10_source])
        return value(parent_540_tax, evidence=[form_source, line_10_source])
    includes_ftb_3803 = fact(
        context,
        "parent_540nr_line_37_includes_ftb_3803",
        type="boolean",
        label="Does the parent’s Form 540NR, line 37 tax include an amount from form FTB 3803?",
        description="Whether the parent's tax amount on Form 540NR, line 37 includes an amount from form FTB 3803.",
    )
    if includes_ftb_3803 is None:
        return no_value(evidence=[nr_line_10_source])
    if not includes_ftb_3803:
        parent_540nr_line_37 = fact(
            context,
            "parent_form_540nr_line_37_tax",
            type="money",
            label="Parent’s tax from parent’s Form 540NR, line 37",
            description="Parent's tax amount from the parent's Form 540NR, line 37 (when it does not include any tax from form FTB 3803).",
        )
        if parent_540nr_line_37 is None:
            return no_value(evidence=[nr_line_10_source])
        return value(parent_540nr_line_37, evidence=[nr_line_10_source])
    line_a = fact(
        context,
        "parent_form_540nr_line_31_tax",
        type="money",
        label="Parent’s tax from parent’s Form 540NR, line 31",
        description="Tax from the parent's Form 540NR, line 31.",
    )
    line_b = fact(
        context,
        "parent_ftb_3803_tax",
        type="money",
        label="Parent’s tax from form FTB 3803",
        description="Tax from the parent's form FTB 3803 included on the parent's Form 540NR.",
    )
    line_6 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_15",
        type="money",
    )
    if line_6 is not None and line_6 > dollars(0):
        line_d = line_6
    else:
        line_d = fact(
            context,
            "parent_form_540nr_line_19",
            type="money",
            label="Parent’s total taxable income from parent’s Form 540NR, line 19",
            description="Total taxable income from the parent's Form 540NR, line 19.",
        )
    line_f = fact(
        context,
        "parent_form_540nr_line_35",
        type="money",
        label="Parent’s California taxable income from parent’s Form 540NR, line 35",
        description="California taxable income from the parent's Form 540NR, line 35.",
    )
    if line_a is None or line_b is None or line_d is None or line_f is None:
        return no_value(evidence=[nr_worksheet_source])
    if line_d <= dollars(0):
        return value(dollars(0), evidence=[nr_worksheet_source])
    line_c = line_a - line_b
    line_e = line_c / line_d
    return value(round_dollars(line_f * line_e), evidence=[nr_worksheet_source])

@field_rule(target="ca.source_documents.2025_3800.page_1.field_20", type="money", mode="calculated",
            provides="tentative_tax_on_all_children_net_unearned_income")
def tentative_tax_all_children_line_11(context):
    source = embedded("11 Subtract line 10 from line 9. If you did not enter an amount on line 7, then enter the amount from")
    line_3_stop = embedded("3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach")
    line_5_stop = embedded("5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete")
    line_3 = field(context, "ca.source_documents.2025_3800.page_1.field_12", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    line_5 = field(context, "ca.source_documents.2025_3800.page_1.field_14", type="money")
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_9 = field(context, "ca.source_documents.2025_3800.page_1.field_18", type="money")
    if line_9 is None:
        return no_value(evidence=[source])
    line_10 = field(context, "ca.source_documents.2025_3800.page_1.field_19", type="money")
    if line_10 is None:
        return no_value(evidence=[source])
    return value(max(dollars(0), line_9 - line_10), evidence=[source])


@field_rule(target="ca.source_documents.2025_3800.page_1.field_21", type="money", mode="calculated",
            provides="child_and_other_children_net_unearned_income")
def child_and_other_children_net_unearned_line_12a(context):
    source = embedded("12 a Add line 5 and line 7")
    skip = embedded("line 11 on line 13 and skip line 12a and line 12b")
    line_3_stop = embedded("3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach")
    line_5_stop = embedded("5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete")
    line_3 = field(context, "ca.source_documents.2025_3800.page_1.field_12", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    line_5 = field(context, "ca.source_documents.2025_3800.page_1.field_14", type="money")
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_7 = field(context, "ca.source_documents.2025_3800.page_1.field_16", type="money", blank="zero")
    if line_7 <= dollars(0):
        return no_value(evidence=[skip])
    return value(line_5 + line_7, evidence=[source])


@field_rule(target="ca.source_documents.2025_3800.page_1.field_22", type="rate", mode="calculated",
            provides="child_share_of_net_unearned_income_decimal")
def child_share_decimal_line_12b(context):
    source = embedded("b Divide line 5 by line 12a. Enter the result as a decimal (rounded to four places)")
    ten_source = embedded("11 Subtract line 10 from line 9. If you did not enter an amount on line 7, then enter the amount from")
    skip = embedded("line 11 on line 13 and skip line 12a and line 12b")
    line_3_stop = embedded("3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach")
    line_5_stop = embedded("5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete")
    line_3 = field(context, "ca.source_documents.2025_3800.page_1.field_12", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    line_5 = field(context, "ca.source_documents.2025_3800.page_1.field_14", type="money")
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_7 = field(context, "ca.source_documents.2025_3800.page_1.field_16", type="money", blank="zero")
    if line_7 <= dollars(0):
        return no_value(evidence=[skip])
    line_12a = field(context, "ca.source_documents.2025_3800.page_1.field_21", type="money")
    if line_12a is None or line_12a <= dollars(0):
        return no_value(evidence=[skip, source])
    ratio = line_5 / line_12a
    if ratio >= 1:
        return value(ratio - ratio + 1, evidence=[source])
    remaining = ratio
    acc = ratio - ratio
    for _ in (1, 1, 1, 1):
        remaining = remaining * 10
        digit = 0
        for d in range(1, 10):
            if remaining >= d:
                digit = d
        remaining = remaining - digit
        acc = acc * 10 + digit
    if remaining * 10 >= 5:
        acc = acc + 1
    result = acc / 10 / 10 / 10 / 10
    return value(result, evidence=[source, ten_source])


@field_rule(target="ca.source_documents.2025_3800.page_1.field_23", type="money", mode="calculated",
            provides="child_allocated_tentative_tax")
def child_allocated_tentative_tax_line_13(context):
    source = embedded("13 Multiply line 11 by the decimal amount on line 12b")
    skip = embedded("line 11 on line 13 and skip line 12a and line 12b")
    line_3_stop = embedded("3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach")
    line_5_stop = embedded("5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete")
    line_3 = field(context, "ca.source_documents.2025_3800.page_1.field_12", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    line_5 = field(context, "ca.source_documents.2025_3800.page_1.field_14", type="money")
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_11 = field(context, "ca.source_documents.2025_3800.page_1.field_20", type="money")
    if line_11 is None:
        return no_value(evidence=[source])
    line_7 = field(context, "ca.source_documents.2025_3800.page_1.field_16", type="money", blank="zero")
    if line_7 <= dollars(0):
        return value(line_11, evidence=[skip])
    line_12b = field(context, "ca.source_documents.2025_3800.page_1.field_22", type="rate")
    if line_12b is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_11 * line_12b), evidence=[source])


@field_rule(target="ca.source_documents.2025_3800.page_1.field_24", type="money", mode="calculated",
            provides="child_taxable_income_less_net_unearned_income")
def child_taxable_income_less_net_unearned_line_14(context):
    source = embedded("14 Subtract line 5 from line 4")
    line_3_stop = embedded("3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach")
    line_5_stop = embedded("5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete")
    line_3 = field(context, "ca.source_documents.2025_3800.page_1.field_12", type="money")
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    line_5 = field(context, "ca.source_documents.2025_3800.page_1.field_14", type="money")
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_4 = field(context, "ca.source_documents.2025_3800.page_1.field_13", type="money")
    if line_4 is None:
        return no_value(evidence=[source])
    return value(line_4 - line_5, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_25",
    type="money",
    mode="calculated",
    provides="tax_on_child_taxable_income_less_net_unearned_income",
)
def tax_on_child_taxable_income_less_net_unearned_line_15(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach"
    )
    line_5_stop = embedded(
        "5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete"
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_15_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0007",
        "Line 15 – Use the California tax table or tax rate schedules in the 2025 instructions for Form 540 to ﬁnd the tax for the\namount on line 14 based on the child's ﬁling status.",
    )
    nr_worksheet_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0007",
        "Form 540NR Filers: To ﬁgure a revised California adjusted gross income for the child and the child's tax, complete\nthe following worksheet.\n\n1. Enter the child's CA adjusted gross income from Form 540NR, line 32\n2. Enter the portion of the child's net unearned income that must be included in the child's CA adjusted gross income\n3. Subtract line B from line A\n4. Enter the child's adjusted gross income from all sources from Form 540NR, line 17\n5. Enter the child's net unearned income (form FTB 3800, line 5)\n6. Subtract line E from line D\n7. Divide line C by line F (not to exceed 1.0)\n8. Enter the child's total itemized deductions or standard deduction from Form 540NR, line 18\n9. Multiply line H by line G\n10. Subtract line I from line C\n11. Subtract line H from line F\n12. Find the tax on the amount on line K for the child's ﬁling status (use the tax table or tax rate schedules in the 2025\ninstructions for Form 540NR)\n13. Divide line L by line K\n14. Multiply line J by line M. Enter the result on form FTB 3800, line 15",
    )
    zero_source = embedded(
        "If the amounts on line 4 and line 5 above are the same, enter 0 on line 15 and go to line 16."
    )
    line_14 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_24",
        type="money",
    )
    if line_14 is None:
        return no_value(evidence=[line_15_source])
    if line_14 <= dollars(0):
        return value(dollars(0), evidence=[zero_source])
    form540_taxable_income = semantic_value(
        context, "ca_taxable_income", type="money"
    )
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    is_540nr = (
        form540_taxable_income is None and form540nr_taxable_income is not None
    )
    if is_540nr:
        active_source = nr_worksheet_source
        child_status = choice(
            context,
            "filing_status",
            label="Child’s filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        active_source = line_15_source
        child_status = choice(
            context,
            "filing_status",
            label="Child’s filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    if child_status is None:
        return no_value(evidence=[active_source])
    line_j = dollars(0)
    line_k = dollars(0)
    if is_540nr:
        line_a = semantic_value(
            context, "adjusted_gross_income_ca_amount", type="money"
        )
        line_b = fact(
            context,
            "child_540nr_ca_net_unearned_income",
            type="money",
            label="Child’s California-sourced net unearned income",
            description="The portion of the child's net unearned income (form FTB 3800, line 5) that must be included in the child's California adjusted gross income.",
        )
        line_d = semantic_value(
            context,
            "ca.form540nr.adjusted_gross_income_all_sources",
            type="money",
        )
        line_h = semantic_value(
            context,
            "ca.form540nr.itemized_or_standard_deduction",
            type="money",
        )
        if (
            line_a is None
            or line_b is None
            or line_d is None
            or line_h is None
        ):
            return no_value(evidence=[nr_worksheet_source])
        line_c = line_a - line_b
        line_e = line_5
        line_f = line_d - line_e
        if line_f <= dollars(0) or line_c <= dollars(0):
            line_g = 0
        else:
            line_g = min(line_c / line_f, 1)
        line_i = line_h * line_g
        line_j = line_c - line_i
        line_k = line_f - line_h
        taxable_amount = line_k
    else:
        taxable_amount = line_14
    rounded_amount = round_dollars(taxable_amount)
    if rounded_amount <= dollars(50):
        computed_tax = dollars(0)
    else:
        if rounded_amount <= dollars(99950):
            eval_amount = (
                ((rounded_amount - dollars(51)) // dollars(100)) * dollars(100)
                + dollars(100)
            )
        elif rounded_amount <= dollars(100000):
            eval_amount = dollars(99975.50)
        else:
            eval_amount = taxable_amount
        if child_status in ("single", "married_filing_separately"):
            if eval_amount <= dollars(11079):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(26264):
                raw_tax = dollars(110.79) + (eval_amount - dollars(11079)) * 0.02
            elif eval_amount <= dollars(41452):
                raw_tax = dollars(414.49) + (eval_amount - dollars(26264)) * 0.04
            elif eval_amount <= dollars(57542):
                raw_tax = dollars(1022.01) + (eval_amount - dollars(41452)) * 0.06
            elif eval_amount <= dollars(72724):
                raw_tax = dollars(1987.41) + (eval_amount - dollars(57542)) * 0.08
            elif eval_amount <= dollars(371479):
                raw_tax = dollars(3201.97) + (eval_amount - dollars(72724)) * 0.093
            elif eval_amount <= dollars(445771):
                raw_tax = dollars(30986.19) + (eval_amount - dollars(371479)) * 0.103
            elif eval_amount <= dollars(742953):
                raw_tax = dollars(38638.27) + (eval_amount - dollars(445771)) * 0.113
            else:
                raw_tax = dollars(72219.84) + (eval_amount - dollars(742953)) * 0.123
        elif child_status in (
            "married_filing_jointly",
            "qualifying_surviving_spouse",
        ):
            if eval_amount <= dollars(22158):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(52528):
                raw_tax = dollars(221.58) + (eval_amount - dollars(22158)) * 0.02
            elif eval_amount <= dollars(82904):
                raw_tax = dollars(828.98) + (eval_amount - dollars(52528)) * 0.04
            elif eval_amount <= dollars(115084):
                raw_tax = dollars(2044.02) + (eval_amount - dollars(82904)) * 0.06
            elif eval_amount <= dollars(145448):
                raw_tax = dollars(3974.82) + (eval_amount - dollars(115084)) * 0.08
            elif eval_amount <= dollars(742958):
                raw_tax = dollars(6403.94) + (eval_amount - dollars(145448)) * 0.093
            elif eval_amount <= dollars(891542):
                raw_tax = dollars(61972.37) + (eval_amount - dollars(742958)) * 0.103
            elif eval_amount <= dollars(1485906):
                raw_tax = dollars(77276.52) + (eval_amount - dollars(891542)) * 0.113
            else:
                raw_tax = dollars(144439.65) + (eval_amount - dollars(1485906)) * 0.123
        elif child_status == "head_of_household":
            if eval_amount <= dollars(22173):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(52530):
                raw_tax = dollars(221.73) + (eval_amount - dollars(22173)) * 0.02
            elif eval_amount <= dollars(67716):
                raw_tax = dollars(828.87) + (eval_amount - dollars(52530)) * 0.04
            elif eval_amount <= dollars(83805):
                raw_tax = dollars(1436.31) + (eval_amount - dollars(67716)) * 0.06
            elif eval_amount <= dollars(98990):
                raw_tax = dollars(2401.65) + (eval_amount - dollars(83805)) * 0.08
            elif eval_amount <= dollars(505208):
                raw_tax = dollars(3616.45) + (eval_amount - dollars(98990)) * 0.093
            elif eval_amount <= dollars(606251):
                raw_tax = dollars(41394.72) + (eval_amount - dollars(505208)) * 0.103
            elif eval_amount <= dollars(1010417):
                raw_tax = dollars(51802.15) + (eval_amount - dollars(606251)) * 0.113
            else:
                raw_tax = dollars(97472.91) + (eval_amount - dollars(1010417)) * 0.123
        else:
            return no_value(evidence=[active_source])
        computed_tax = max(round_dollars(raw_tax), dollars(0))
    if is_540nr:
        if line_k <= dollars(0) or computed_tax <= dollars(0) or line_j <= dollars(0):
            return value(dollars(0), evidence=[nr_worksheet_source])
        line_m = computed_tax / line_k
        return value(
            max(round_dollars(line_j * line_m), dollars(0)),
            evidence=[nr_worksheet_source],
        )
    return value(max(computed_tax, dollars(0)), evidence=[line_15_source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_26",
    type="money",
    mode="calculated",
    provides="child_tentative_tax_plus_tax_on_remaining_income",
)
def child_tentative_tax_plus_tax_on_remaining_income_line_16(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach"
    )
    line_5_stop = embedded(
        "5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete"
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    source = embedded("16 Add line 13 and line 15")
    line_13 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_23",
        type="money",
    )
    line_15 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_25",
        type="money",
    )
    if line_13 is None or line_15 is None:
        return no_value(evidence=[source])
    return value(line_13 + line_15, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_27",
    type="money",
    mode="calculated",
    provides="tax_on_child_taxable_income_at_child_rate",
)
def tax_on_child_taxable_income_at_child_rate_line_17(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach"
    )
    line_5_stop = embedded(
        "5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete"
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    line_17_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0007",
        "Line 17 – Use the California tax table or tax rate schedules found in the 2025 instructions for Form 540 to ﬁnd the tax\nfor the amount on line 4, based on the child's ﬁling status.",
    )
    nr_worksheet_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0007",
        "Form 540NR Filers:\n\n1. Enter the amount from form FTB 3800, line 4\n2. Find the tax for the amount on line A, by using the tax table or tax rate schedules in the 2025 instructions for Form\n540NR based on the child's ﬁling status\n3. Divide line B by line A\n4. Enter the amount from the child's Form 540NR, line 35\n5. Multiply line D by line C. Enter the result on form FTB 3800, line 17",
    )
    form540_taxable_income = semantic_value(
        context, "ca_taxable_income", type="money"
    )
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    is_540nr = (
        form540_taxable_income is None and form540nr_taxable_income is not None
    )
    if is_540nr:
        active_source = nr_worksheet_source
        child_status = choice(
            context,
            "filing_status",
            label="Child’s filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    else:
        active_source = line_17_source
        child_status = choice(
            context,
            "filing_status",
            label="Child’s filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
    line_4 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_13",
        type="money",
    )
    if line_4 is None or child_status is None:
        return no_value(evidence=[active_source])
    rounded_amount = round_dollars(line_4)
    if rounded_amount <= dollars(50):
        computed_tax = dollars(0)
    else:
        if rounded_amount <= dollars(99950):
            eval_amount = (
                ((rounded_amount - dollars(51)) // dollars(100)) * dollars(100)
                + dollars(100)
            )
        elif rounded_amount <= dollars(100000):
            eval_amount = dollars(99975.50)
        else:
            eval_amount = line_4
        if child_status in ("single", "married_filing_separately"):
            if eval_amount <= dollars(11079):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(26264):
                raw_tax = dollars(110.79) + (eval_amount - dollars(11079)) * 0.02
            elif eval_amount <= dollars(41452):
                raw_tax = dollars(414.49) + (eval_amount - dollars(26264)) * 0.04
            elif eval_amount <= dollars(57542):
                raw_tax = dollars(1022.01) + (eval_amount - dollars(41452)) * 0.06
            elif eval_amount <= dollars(72724):
                raw_tax = dollars(1987.41) + (eval_amount - dollars(57542)) * 0.08
            elif eval_amount <= dollars(371479):
                raw_tax = dollars(3201.97) + (eval_amount - dollars(72724)) * 0.093
            elif eval_amount <= dollars(445771):
                raw_tax = dollars(30986.19) + (eval_amount - dollars(371479)) * 0.103
            elif eval_amount <= dollars(742953):
                raw_tax = dollars(38638.27) + (eval_amount - dollars(445771)) * 0.113
            else:
                raw_tax = dollars(72219.84) + (eval_amount - dollars(742953)) * 0.123
        elif child_status in (
            "married_filing_jointly",
            "qualifying_surviving_spouse",
        ):
            if eval_amount <= dollars(22158):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(52528):
                raw_tax = dollars(221.58) + (eval_amount - dollars(22158)) * 0.02
            elif eval_amount <= dollars(82904):
                raw_tax = dollars(828.98) + (eval_amount - dollars(52528)) * 0.04
            elif eval_amount <= dollars(115084):
                raw_tax = dollars(2044.02) + (eval_amount - dollars(82904)) * 0.06
            elif eval_amount <= dollars(145448):
                raw_tax = dollars(3974.82) + (eval_amount - dollars(115084)) * 0.08
            elif eval_amount <= dollars(742958):
                raw_tax = dollars(6403.94) + (eval_amount - dollars(145448)) * 0.093
            elif eval_amount <= dollars(891542):
                raw_tax = dollars(61972.37) + (eval_amount - dollars(742958)) * 0.103
            elif eval_amount <= dollars(1485906):
                raw_tax = dollars(77276.52) + (eval_amount - dollars(891542)) * 0.113
            else:
                raw_tax = dollars(144439.65) + (eval_amount - dollars(1485906)) * 0.123
        elif child_status == "head_of_household":
            if eval_amount <= dollars(22173):
                raw_tax = eval_amount * 0.01
            elif eval_amount <= dollars(52530):
                raw_tax = dollars(221.73) + (eval_amount - dollars(22173)) * 0.02
            elif eval_amount <= dollars(67716):
                raw_tax = dollars(828.87) + (eval_amount - dollars(52530)) * 0.04
            elif eval_amount <= dollars(83805):
                raw_tax = dollars(1436.31) + (eval_amount - dollars(67716)) * 0.06
            elif eval_amount <= dollars(98990):
                raw_tax = dollars(2401.65) + (eval_amount - dollars(83805)) * 0.08
            elif eval_amount <= dollars(505208):
                raw_tax = dollars(3616.45) + (eval_amount - dollars(98990)) * 0.093
            elif eval_amount <= dollars(606251):
                raw_tax = dollars(41394.72) + (eval_amount - dollars(505208)) * 0.103
            elif eval_amount <= dollars(1010417):
                raw_tax = dollars(51802.15) + (eval_amount - dollars(606251)) * 0.113
            else:
                raw_tax = dollars(97472.91) + (eval_amount - dollars(1010417)) * 0.123
        else:
            return no_value(evidence=[active_source])
        computed_tax = max(round_dollars(raw_tax), dollars(0))
    if is_540nr:
        line_d = semantic_value(
            context, "california_taxable_income", type="money"
        )
        if line_d is None:
            return no_value(evidence=[nr_worksheet_source])
        if line_4 <= dollars(0) or computed_tax <= dollars(0) or line_d <= dollars(0):
            return value(dollars(0), evidence=[nr_worksheet_source])
        line_c = computed_tax / line_4
        return value(
            max(round_dollars(line_d * line_c), dollars(0)),
            evidence=[nr_worksheet_source],
        )
    return value(max(computed_tax, dollars(0)), evidence=[line_17_source])


@field_rule(
    target="ca.source_documents.2025_3800.page_1.field_28",
    type="money",
    mode="calculated",
    provides="child_tax",
)
def child_tax_line_18(context):
    child_fs = choice(
        context,
        "filing_status",
        label="Child's filing status",
        options={
            "single": "Single",
            "married_filing_jointly": "Married/RDP filing jointly",
            "married_filing_separately": "Married/RDP filing separately",
            "head_of_household": "Head of household",
            "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
        },
    )
    if child_fs == "married_filing_jointly":
        joint_ev = instruction("ca.source_documents.2025_3800_instructions.section_0003", "The child does not ﬁle a joint return for 2025.")
        return no_value(evidence=[joint_ev])
    if fact(context, "child_parent_alive_end_of_year", type="boolean", label="Was at least one of the child's parents alive at the end of 2025?") is False:
        parent_ev = instruction("ca.source_documents.2025_3800_instructions.section_0003", "At least one of the child's parents was alive at the end of 2025.")
        return no_value(evidence=[parent_ev])
    dob = fact(context, "taxpayer_date_of_birth", type="date", label="Child's date of birth")
    if dob is not None and (dob < date("2002-01-02") or (
        dob < date("2007-01-02") and not fact(context, "child_full_time_student", type="boolean", label="Full-time student")
    )):
        age = instruction("ca.source_documents.2025_3800_instructions.section_0003", "The child is age 18 and under or a full-time student under age 24 at the end of 2025.")
        return no_value(evidence=[age])
    if (dob is None or dob <= date("2008-01-01")) and fact(
        context,
        "child_earned_income_more_than_half_of_support",
        type="boolean",
        label="Was the child's earned income more than half of the child's support?",
    ):
        support_ev = instruction("ca.source_documents.2025_3800_instructions.section_0003", "The child was age 18 at the end of 2025 and did not have earned income that was more than half of the child's support.")
        return no_value(evidence=[support_ev])
    line_3 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_12",
        type="money",
    )
    line_5 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_14",
        type="money",
    )
    line_3_stop = embedded(
        "3 Subtract line 2 from line 1. If zero or less, stop here; do not complete the rest of this form but attach"
    )
    line_5_stop = embedded(
        "5 Net unearned income. Enter the smaller of line 3 or line 4. If zero or less, stop here; do not complete"
    )
    if line_3 is None or line_3 <= dollars(0):
        return no_value(evidence=[line_3_stop])
    if line_5 is None or line_5 <= dollars(0):
        return no_value(evidence=[line_5_stop])
    form_source = embedded(
        "18 Compare the amounts on line 16 and line 17. Enter the larger of the two amounts here and on the child’s"
    )
    line_18_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0007",
        "Line 18 – Compare the amounts on line 16 and line 17 and enter the larger of the two amounts on line 18 and on the\nchild's Form 540, line 31. Be sure to check the box labeled \"FTB 3800\" on Form 540, line 31 of the child's tax return.",
    )
    nr_line_18_source = instruction(
        "ca.source_documents.2025_3800_instructions.section_0007",
        "Form 540NR Filers: Divide the child's Form 540NR, line 35 by the child's Form 540NR, line 19 to determine the\nchild's percentage. Divide the larger of line 16 or line 17 by the percentage. Enter the amount on line 18 and on the\nchild's Form 540NR, line 31. Be sure to check the box labeled \"FTB 3800\" on the child's Form 540NR.",
    )
    form540_taxable_income = semantic_value(
        context, "ca_taxable_income", type="money"
    )
    form540nr_taxable_income = semantic_value(
        context, "ca.form540nr.total_taxable_income", type="money"
    )
    is_540nr = (
        form540_taxable_income is None and form540nr_taxable_income is not None
    )
    line_16 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_26",
        type="money",
    )
    line_17 = field(
        context,
        "ca.source_documents.2025_3800.page_1.field_27",
        type="money",
    )
    if line_16 is None or line_17 is None:
        if is_540nr:
            return no_value(evidence=[nr_line_18_source])
        return no_value(evidence=[form_source, line_18_source])
    larger = max(line_16, line_17)
    if not is_540nr:
        return value(larger, evidence=[form_source, line_18_source])
    line_35 = semantic_value(
        context, "california_taxable_income", type="money"
    )
    if line_35 is None or form540nr_taxable_income <= dollars(0):
        return no_value(evidence=[nr_line_18_source])
    if line_35 <= dollars(0) or larger <= dollars(0):
        return value(dollars(0), evidence=[nr_line_18_source])
    pct = line_35 / form540nr_taxable_income
    if pct <= 0:
        return value(dollars(0), evidence=[nr_line_18_source])
    return value(round_dollars(larger / pct), evidence=[nr_line_18_source])
