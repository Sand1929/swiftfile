@field_rule(target="ca.source_documents.2025_540_s.page_1.field_1", type="text", mode="copied")
def schedule_s_taxpayer_name(context):
    source = embedded("Name(s) as shown on your California tax return")
    name = semantic_value(context, "taxpayer.name", type="text")
    if name is None:
        name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name is None:
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_2", type="text", mode="copied")
def schedule_s_taxpayer_tin(context):
    source = embedded("SSN, ITIN, or FEIN")
    is_form_540 = (
        semantic_value(context, "ca_adjusted_gross_income", type="money") is not None
        or semantic_value(context, "tax_plus_additional_tax", type="money") is not None
        or semantic_value(context, "taxpayer.name", type="text") is not None
    )
    is_form_540nr = (
        semantic_value(context, "adjusted_gross_income_ca_amount", type="money") is not None
        or semantic_value(context, "ca.form540nr.total_tax_before_credits", type="money") is not None
        or semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
    )
    if is_form_540:
        tin = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    elif is_form_540nr:
        tin = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    else:
        tin = fact(context, "taxpayer_tin", type="text", label="SSN, ITIN, or FEIN")
    if tin is None:
        return no_value(evidence=[source])
    return value(tin, evidence=[source])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_3", type="text", mode="user_entry")
def part_1_item_1_income_description(context):
    form_cite = embedded("(a) Income item(s) description")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "In column (a), identify the income item, such as wages earned in another\n"
        "state while a California resident, gain on sale of real estate, ABC Partnership ordinary income, etc.",
    )
    description = fact(
        context,
        "schedule_s.part_1.income_description.item_1",
        type="text",
        label="Double-taxed income item 1 description",
        description="Description of the first income item taxed by both California and the other state.",
    )
    if description is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(description, evidence=[form_cite, instr_cite])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_4", type="money", mode="user_entry")
def part_1_item_1_income_taxable_by_california(context):
    form_cite = embedded("(b) Double-taxed income taxable by California")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "In column (b),\nenter the amount of income from that item taxed by California.",
    )
    amount = fact(
        context,
        "schedule_s.part_1.income_taxable_ca.item_1",
        type="money",
        label="Item 1 double-taxed income taxable by California",
        description="Amount of the first double-taxed income item taxed by California.",
    )
    if amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(amount, evidence=[form_cite, instr_cite])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_5", type="money", mode="user_entry")
def part_1_item_1_income_taxable_by_other_state(context):
    form_cite = embedded("(c) Double-taxed income taxable by other state")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "In column (c), enter the amount of income from that\nitem taxed by the other state.",
    )
    amount = fact(
        context,
        "schedule_s.part_1.income_taxable_other_state.item_1",
        type="money",
        label="Item 1 double-taxed income taxable by other state",
        description="Amount of the first double-taxed income item taxed by the other state.",
    )
    if amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(amount, evidence=[form_cite, instr_cite])

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_6", type="text", mode="user_entry")
def income_description_item_2(context):
    description = fact(
        context,
        "schedule_s.part_1.income_description.item_2",
        type="text",
        label="(a) Income item(s) description",
    )
    return value(description, evidence=[embedded("(a) Income item(s) description")])

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_7", type="money", mode="user_entry")
def income_taxable_ca_item_2(context):
    amount = fact(
        context,
        "schedule_s.part_1.income_taxable_ca.item_2",
        type="money",
        label="(b) Double-taxed income taxable by California",
    )
    return value(amount, evidence=[embedded("(b) Double-taxed income taxable by California")])

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_8", type="money", mode="user_entry")
def income_taxable_other_state_item_2(context):
    amount = fact(
        context,
        "schedule_s.part_1.income_taxable_other_state.item_2",
        type="money",
        label="(c) Double-taxed income taxable by other state",
    )
    return value(amount, evidence=[embedded("(c) Double-taxed income taxable by other state")])

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_9", type="text", mode="user_entry")
def income_description_item_3(context):
    description = fact(
        context,
        "schedule_s.part_1.income_description.item_3",
        type="text",
        label="(a) Income item(s) description",
    )
    return value(description, evidence=[embedded("(a) Income item(s) description")])

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_10", type="money", mode="user_entry")
def income_taxable_ca_item_3(context):
    amount = fact(
        context,
        "schedule_s.part_1.income_taxable_ca.item_3",
        type="money",
        label="(b) Double-taxed income taxable by California",
    )
    return value(amount, evidence=[embedded("(b) Double-taxed income taxable by California")])

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_11", type="money", mode="user_entry")
def income_taxable_other_state_item_3(context):
    form_cite = embedded("(c) Double-taxed income taxable by other state")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "In column (c), enter the amount of income from that\nitem taxed by the other state.",
    )
    amount = fact(
        context,
        "schedule_s.part_1.income_taxable_other_state.item_3",
        type="money",
        label="Item 3 double-taxed income taxable by other state",
        description="Amount of the third double-taxed income item taxed by the other state.",
    )
    if amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(amount, evidence=[form_cite, instr_cite])


@field_rule(
    target="ca.source_documents.2025_540_s.page_1.field_12",
    type="money",
    mode="calculated",
    provides="schedule_s.part_1.total_income_taxable_ca",
)
def part_1_total_double_taxed_income_ca(context):
    form_cite = embedded("1 Total double-taxed income")
    col_cite = embedded("(b) Double-taxed income taxable by California")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "Line 1 – Combine the amounts in column (b) and column (c). Enter the totals on this line and in Part II, line 3, and line\n8, respectively.",
    )
    item_1 = field(context, "ca.source_documents.2025_540_s.page_1.field_4", type="money", blank="zero")
    item_2 = field(context, "ca.source_documents.2025_540_s.page_1.field_7", type="money", blank="zero")
    item_3 = field(context, "ca.source_documents.2025_540_s.page_1.field_10", type="money", blank="zero")
    total = item_1 + item_2 + item_3
    return value(total, evidence=[form_cite, col_cite, instr_cite])


@field_rule(
    target="ca.source_documents.2025_540_s.page_1.field_13",
    type="money",
    mode="calculated",
    provides="schedule_s.part_1.total_income_taxable_other_state",
)
def part_1_total_double_taxed_income_other_state(context):
    form_cite = embedded("1 Total double-taxed income")
    col_cite = embedded("(c) Double-taxed income taxable by other state")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "Line 1 – Combine the amounts in column (b) and column (c). Enter the totals on this line and in Part II, line 3, and line\n8, respectively.",
    )
    item_1 = field(context, "ca.source_documents.2025_540_s.page_1.field_5", type="money", blank="zero")
    item_2 = field(context, "ca.source_documents.2025_540_s.page_1.field_8", type="money", blank="zero")
    item_3 = field(context, "ca.source_documents.2025_540_s.page_1.field_11", type="money", blank="zero")
    total = item_1 + item_2 + item_3
    return value(total, evidence=[form_cite, col_cite, instr_cite])


@field_rule(
    target="ca.source_documents.2025_540_s.page_1.field_14",
    type="money",
    mode="calculated",
    provides="schedule_s.part_2.ca_tax_liability",
)
def part_2_california_tax_liability(context):
    form_cite = embedded("2 California tax liability. See instructions")
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0014",
        "Line 2 – Enter your California tax liability from:\n\n"
        "• Residents – Form 540, line 48 (without other state tax credit and PTE elective tax credit).\n"
        "• Nonresidents – Form 540NR, line 63 (without other state tax credit and PTE elective tax credit).\n"
        "• Estates and Trusts – Form 541, line 25 (without other state tax credit and PTE elective tax credit).",
    )
    # Earlier carryover credits reduce capacity before OSTC and PTE.
    carry = dollars(0)
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    carry = carry + max(used_a, dollars(0))
    code_a = fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a") if used_a > dollars(0) else ""
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    carry = carry + max(used_b, dollars(0))
    code_b = fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b") if used_b > dollars(0) else ""
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    carry = carry + max(used_c, dollars(0))
    code_c = fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c") if used_c > dollars(0) else ""
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    carry = carry + max(used_d, dollars(0))
    code_d = fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d") if used_d > dollars(0) else ""
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    carry = carry + max(used_e, dollars(0))
    code_e = fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e") if used_e > dollars(0) else ""
    form_540_tax = semantic_value(context, "tax_plus_additional_tax", type="money")
    if form_540_tax is not None:
        p540_19 = semantic_value(context, "tax_balance_after_carryover_credit_line_19", type="money")
        p540_18 = semantic_value(context, "tax_balance_after_carryover_credit_line_18", type="money")
        p540_17 = semantic_value(context, "tax_balance_after_carryover_credit_line_17", type="money")
        p540_16 = semantic_value(context, "tax_balance_after_carryover_credit_line_16", type="money")
        p540_15 = semantic_value(context, "tax_balance_after_nonrefundable_renters_credit", type="money")
        p540_14 = semantic_value(context, "tax_balance_after_senior_head_of_household_credit", type="money")
        p540_13 = semantic_value(context, "tax_balance_after_dependent_parent_credit", type="money")
        p540_12 = semantic_value(context, "tax_balance_after_joint_custody_head_of_household_credit", type="money")
        p540_11 = semantic_value(context, "tax_balance_before_section_b_credits", type="money")

        sched_p_balance = None
        if p540_19 is not None:
            sched_p_balance = p540_19
        elif p540_18 is not None:
            sched_p_balance = p540_18
        elif p540_17 is not None:
            sched_p_balance = p540_17
        elif p540_16 is not None:
            sched_p_balance = p540_16
        elif p540_15 is not None:
            sched_p_balance = p540_15
        elif p540_14 is not None:
            sched_p_balance = p540_14
        elif p540_13 is not None:
            sched_p_balance = p540_13
        elif p540_12 is not None:
            sched_p_balance = p540_12
        elif p540_11 is not None:
            sched_p_balance = p540_11

        if sched_p_balance is not None:
            return value(max(sched_p_balance, dollars(0)), evidence=[form_cite, instr_cite])

        child_care_credit = semantic_value(
            context, "form540.child_and_dependent_care_credit", type="money", blank="zero"
        )
        renters_credit = semantic_value(
            context, "nonrefundable_renters_credit", type="money", blank="zero"
        )
        ext_code_1 = fact(
            context,
            "special_credit.code.credit_1_from_external_form",
            type="text",
            label="Special credit 1 code from external form or schedule",
            description="Three-digit credit code from an external California credit form or schedule claimed on Form 540, line 43.",
        )
        ext_amount_1 = fact(
            context,
            "special_credit.amount.credit_1_from_external_form",
            type="money",
            label="Special credit 1 amount from external form or schedule",
            description="Credit amount from an external California credit form or schedule claimed on Form 540, line 43.",
        )
        ext_code_2 = fact(
            context,
            "special_credit.code.credit_2_from_external_form",
            type="text",
            label="Special credit 2 code from external form or schedule",
            description="Three-digit credit code from a second external California credit form or schedule claimed on Form 540, line 44.",
        )
        ext_amount_2 = fact(
            context,
            "special_credit.amount.credit_2_from_external_form",
            type="money",
            label="Special credit 2 amount from external form or schedule",
            description="Credit amount from a second external California credit form or schedule claimed on Form 540, line 44.",
        )
        other_special_credits = carry
        if ext_amount_1 is not None and ext_code_1 not in ("187", "242", code_a, code_b, code_c, code_d, code_e):
            other_special_credits = other_special_credits + ext_amount_1
        if ext_amount_2 is not None and ext_code_2 not in ("187", "242", code_a, code_b, code_c, code_d, code_e):
            other_special_credits = other_special_credits + ext_amount_2

        fs_540 = choice(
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
        jchoh_credit = dollars(0)
        if "170" not in (ext_code_1, ext_code_2) and form_540_tax > dollars(0):
            jchoh_ok = fs_540 == "single"
            if fs_540 == "married_filing_separately":
                lived_apart_540 = fact(context, "lived_apart_from_spouse_all_year", type="boolean", label="Lived apart from spouse/RDP for all of 2025")
                if lived_apart_540:
                    jchoh_ok = True
            if jchoh_ok:
                furn_jchoh = fact(context, "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement", type="boolean", label="Furnished more than one-half of household expenses for a child under a decree of dissolution or separate maintenance")
                if furn_jchoh:
                    days_jchoh = fact(context, "joint_custody_hoh_days_in_home", type="whole_number", label="Number of days the child lived in your home during 2025")
                    if days_jchoh is not None and days_jchoh >= whole_number(146) and days_jchoh <= whole_number(219):
                        jchoh_credit = min(round_dollars(form_540_tax * 0.30), dollars(610))
                        other_special_credits = other_special_credits + jchoh_credit

        if "173" not in (ext_code_1, ext_code_2) and jchoh_credit == dollars(0) and form_540_tax > dollars(0) and fs_540 == "married_filing_separately":
            lived_apart_p = fact(context, "lived_apart_from_spouse_all_year", type="boolean", label="Lived apart from spouse/RDP for all of 2025")
            sep_ok = bool(lived_apart_p)
            if not sep_ok:
                not_member_p = fact(context, "spouse_not_member_of_household_last_six_months", type="boolean", label="Spouse/RDP was not a member of your household during the last six months of 2025")
                sep_ok = bool(not_member_p)
            if sep_ok:
                furn_p = fact(context, "furnished_over_half_dependent_parent_home", type="boolean", label="Furnished over half the household expenses for a dependent parent")
                if furn_p:
                    dep_parent_credit = min(round_dollars(form_540_tax * 0.30), dollars(610))
                    other_special_credits = other_special_credits + dep_parent_credit

        if "163" not in (ext_code_1, ext_code_2):
            ca_agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
            ca_ti_540 = semantic_value(context, "ca_taxable_income", type="money")
            if ca_agi_540 is not None and ca_agi_540 <= dollars(98652) and ca_ti_540 is not None and ca_ti_540 > dollars(0):
                dob_540 = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
                sp_dob_540 = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)") if fs_540 == "married_filing_jointly" else None
                senior_65_ok = (dob_540 is not None and dob_540 <= date("1961-01-01")) or (
                    sp_dob_540 is not None and sp_dob_540 <= date("1961-01-01")
                )
                if senior_65_ok:
                    qual_shoh = fact(context, "qualified_hoh_2023_or_2024_deceased_qualifying_person", type="boolean", label="Qualified as head of household in 2023 or 2024 and the qualifying individual died in 2023 or 2024")
                    if qual_shoh:
                        senior_hoh_credit = min(round_dollars(ca_ti_540 * 0.02), dollars(1860))
                        other_special_credits = other_special_credits + senior_hoh_credit

        if "197" not in (ext_code_1, ext_code_2):
            has_adoption = fact(
                context,
                "has_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Qualifying California child adoption finalized in 2025",
                description="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            )
            if has_adoption:
                adopt_cr = dollars(0)
                c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
                if c1 is not None and c1 > dollars(0):
                    adopt_cr = adopt_cr + min(round_dollars(c1 * 0.50), dollars(2500))
                has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
                if has_c2:
                    c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
                    if c2 is not None and c2 > dollars(0):
                        adopt_cr = adopt_cr + min(round_dollars(c2 * 0.50), dollars(2500))
                has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
                if has_more:
                    c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
                    if c_more is not None and c_more > dollars(0):
                        adopt_cr = adopt_cr + c_more
                other_special_credits = other_special_credits + adopt_cr

        pre_ostc_tax = form_540_tax - child_care_credit - renters_credit - other_special_credits
        return value(max(pre_ostc_tax, dollars(0)), evidence=[form_cite, instr_cite])

    form_540nr_tax = semantic_value(context, "ca.form540nr.total_tax_before_credits", type="money")
    if form_540nr_tax is not None:
        p540nr_19 = semantic_value(context, "ca.schedulep540nr.section_b2_tax_balance_line_19", type="money")
        p540nr_18 = semantic_value(context, "ca.schedulep540nr.section_b2_tax_balance_line_18", type="money")
        p540nr_17 = semantic_value(context, "ca.schedulep540nr.section_b2_tax_balance_line_17", type="money")
        p540nr_16 = semantic_value(context, "ca.schedulep540nr.section_b2_tax_balance_line_16", type="money")
        p540nr_15 = semantic_value(
            context, "ca.schedulep540nr.tax_balance_after_nonrefundable_renters_credit", type="money"
        )
        p540nr_14 = semantic_value(
            context, "ca.schedulep540nr.tax_balance_after_senior_head_of_household_credit", type="money"
        )
        p540nr_13 = semantic_value(
            context, "ca.schedulep540nr.tax_balance_after_dependent_parent_credit", type="money"
        )
        p540nr_12 = semantic_value(
            context, "ca.schedulep540nr.tax_balance_after_joint_custody_head_of_household_credit", type="money"
        )
        p540nr_11 = semantic_value(
            context, "ca.schedulep540nr.tax_balance_before_section_b_credits", type="money"
        )

        sched_p_nr_balance = None
        if p540nr_19 is not None:
            sched_p_nr_balance = p540nr_19
        elif p540nr_18 is not None:
            sched_p_nr_balance = p540nr_18
        elif p540nr_17 is not None:
            sched_p_nr_balance = p540nr_17
        elif p540nr_16 is not None:
            sched_p_nr_balance = p540nr_16
        elif p540nr_15 is not None:
            sched_p_nr_balance = p540nr_15
        elif p540nr_14 is not None:
            sched_p_nr_balance = p540nr_14
        elif p540nr_13 is not None:
            sched_p_nr_balance = p540nr_13
        elif p540nr_12 is not None:
            sched_p_nr_balance = p540nr_12
        elif p540nr_11 is not None:
            sched_p_nr_balance = p540nr_11

        if sched_p_nr_balance is not None:
            return value(max(sched_p_nr_balance, dollars(0)), evidence=[form_cite, instr_cite])

        nr_child_care_credit = semantic_value(
            context, "ca.form540nr.child_and_dependent_care_credit", type="money", blank="zero"
        )
        nr_line_55_credit = semantic_value(
            context, "ca.form540nr.special_credit_amount", type="money", blank="zero"
        )
        nr_renters_credit = semantic_value(
            context, "ca.form540nr.nonrefundable_renters_credit", type="money", blank="zero"
        )
        nr_ext_code_1 = fact(
            context,
            "special_credit.code.credit_1_from_external_form",
            type="text",
            label="Special credit 1 code from external form or schedule",
            description="Three-digit credit code from an external California credit form or schedule claimed on Form 540NR, line 58.",
        )
        nr_ext_amount_1 = fact(
            context,
            "special_credit.amount.credit_1_from_external_form",
            type="money",
            label="Special credit 1 amount from external form or schedule",
            description="Credit amount from an external California credit form or schedule claimed on Form 540NR, line 58.",
        )
        nr_ext_code_2 = fact(
            context,
            "special_credit.code.credit_2_from_external_form",
            type="text",
            label="Special credit 2 code from external form or schedule",
            description="Three-digit credit code from a second external California credit form or schedule claimed on Form 540NR, line 59.",
        )
        nr_ext_amount_2 = fact(
            context,
            "special_credit.amount.credit_2_from_external_form",
            type="money",
            label="Special credit 2 amount from external form or schedule",
            description="Credit amount from a second external California credit form or schedule claimed on Form 540NR, line 59.",
        )
        nr_other_credits = carry
        if nr_ext_amount_1 is not None and nr_ext_code_1 not in ("187", "242", code_a, code_b, code_c, code_d, code_e):
            nr_other_credits = nr_other_credits + nr_ext_amount_1
        if nr_ext_amount_2 is not None and nr_ext_code_2 not in ("187", "242", code_a, code_b, code_c, code_d, code_e):
            nr_other_credits = nr_other_credits + nr_ext_amount_2
        if "197" not in (nr_ext_code_1, nr_ext_code_2):
            nr_has_adopt = fact(
                context,
                "has_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Qualifying California child adoption finalized in 2025",
            )
            if nr_has_adopt:
                nr_adopt = dollars(0)
                c1_nr = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
                if c1_nr is not None and c1_nr > dollars(0):
                    nr_adopt = nr_adopt + min(round_dollars(c1_nr * 0.50), dollars(2500))
                has_c2_nr = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
                if has_c2_nr:
                    c2_nr = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
                    if c2_nr is not None and c2_nr > dollars(0):
                        nr_adopt = nr_adopt + min(round_dollars(c2_nr * 0.50), dollars(2500))
                has_more_nr = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
                if has_more_nr:
                    c_more_nr = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
                    if c_more_nr is not None and c_more_nr > dollars(0):
                        nr_adopt = nr_adopt + c_more_nr
                nr_other_credits = nr_other_credits + nr_adopt

        pre_ostc_nr_tax = (
            form_540nr_tax - nr_child_care_credit - nr_line_55_credit - nr_renters_credit - nr_other_credits
        )
        return value(max(pre_ostc_nr_tax, dollars(0)), evidence=[form_cite, instr_cite])

    form_541_tax = fact(
        context,
        "ca.form541.line_25_tax_liability_without_ostc_and_pte",
        type="money",
        label="Form 541, line 25 tax liability (without OSTC and PTE credit)",
        description="Estates and Trusts: California tax liability from Form 541, line 25, figured without the other state tax credit and PTE elective tax credit.",
    )
    if form_541_tax is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(max(form_541_tax, dollars(0)), evidence=[form_cite, instr_cite])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_15", type="money", mode="copied")
def part_2_double_taxed_income_taxable_by_california(context):
    form_cite = embedded(
        "3 Double-taxed income taxable by California. Enter the amount from Part I, line 1, column (b)"
    )
    instr_cite = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0013",
        "Line 1 – Combine the amounts in column (b) and column (c). Enter the totals on this line and in Part II, line 3, and line\n8, respectively.",
    )
    amount = field(context, "ca.source_documents.2025_540_s.page_1.field_12", type="money")
    if amount is None:
        return no_value(evidence=[form_cite, instr_cite])
    return value(amount, evidence=[form_cite, instr_cite])

@field_rule(
    target="ca.source_documents.2025_540_s.page_1.field_16",
    type="money",
    mode="calculated",
    provides="schedule_s.part_2.ca_agi",
)
def california_adjusted_gross_income(context):
    ca_agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
    ca_agi_540nr = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
    line_label = embedded("4 California adjusted gross income. See instructions")

    if ca_agi_540 is not None:
        g1_capital_gain = semantic_value(context, "capital_gain_1099r", type="money", blank="zero")
        g1_ordinary_taxable = semantic_value(context, "total_taxable_amount", type="money", blank="zero")
        source_540 = instruction(
            "ca.source_documents.2025_540_s_instructions.section_0014",
            "• Residents – Form 540, line 17, and any lump-sum distribution from Schedule G-1, Tax on Lump-Sum\nDistributions.",
        )
        return value(
            ca_agi_540 + g1_capital_gain + g1_ordinary_taxable,
            evidence=[line_label, source_540],
        )

    if ca_agi_540nr is not None:
        g1_capital_gain = semantic_value(context, "capital_gain_1099r", type="money", blank="zero")
        g1_ordinary_taxable = semantic_value(context, "total_taxable_amount", type="money", blank="zero")
        source_540nr = instruction(
            "ca.source_documents.2025_540_s_instructions.section_0014",
            "• Nonresidents – Form 540NR, line 32, and any California source lump-sum distribution from Schedule G-1.",
        )
        ca_source_lump_sum = dollars(0)
        if g1_capital_gain + g1_ordinary_taxable > dollars(0):
            ca_source_lump_sum_input = fact(
                context,
                "schedule_s.part_2.ca_source_lump_sum_distribution_schedule_g1",
                type="money",
                label="California-source lump-sum distribution from Schedule G-1",
                description="California-source portion of any lump-sum distribution reported on Schedule G-1.",
            )
            if ca_source_lump_sum_input is not None:
                ca_source_lump_sum = ca_source_lump_sum_input
        return value(
            ca_agi_540nr + ca_source_lump_sum,
            evidence=[line_label, source_540nr],
        )

    source_541 = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0014",
        "Line 4 – Enter your California adjusted gross income from:",
    )
    form_541_agi = fact(
        context,
        "form_541_california_agi",
        type="money",
        label="Estate or trust California adjusted gross income (Form 541, line 15b instructions)",
    )
    if form_541_agi is None:
        return no_value(evidence=[line_label, source_541])
    return value(form_541_agi, evidence=[line_label, source_541])


@field_rule(
    target="ca.source_documents.2025_540_s.page_1.field_17",
    type="rate",
    mode="calculated",
    provides="schedule_s.part_2.ca_income_ratio",
)
def california_income_ratio(context):
    line_3 = field(context, "ca.source_documents.2025_540_s.page_1.field_15", type="money")
    line_4 = field(context, "ca.source_documents.2025_540_s.page_1.field_16", type="money")
    source = embedded("5 Divide line 3 by line 4. Do not enter more than 1.0000.")
    if line_3 is None or line_4 is None or line_4 <= dollars(0):
        return no_value(evidence=[source])
    ratio = round_rate(line_3 / line_4, 4)
    clamped_ratio = max(min(ratio, 1.0000), 0)
    return value(clamped_ratio, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_540_s.page_1.field_18",
    type="money",
    mode="calculated",
    provides="schedule_s.part_2.ca_tax_prorated",
)
def california_tax_prorated(context):
    line_2 = field(context, "ca.source_documents.2025_540_s.page_1.field_14", type="money")
    line_5 = field(context, "ca.source_documents.2025_540_s.page_1.field_17", type="rate")
    source = embedded("6 Multiply line 2 by line 5.")
    if line_2 is None or line_5 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_2 * line_5), evidence=[source])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_19", type="text", mode="user_entry")
def other_state_abbreviation(context):
    state_abbr = fact(
        context,
        "schedule_s.part_2.other_state_abbreviation",
        type="text",
        label="Other state abbreviation",
        description="Two-letter abbreviation of the other state to which income tax was paid.",
    )
    return value(
        state_abbr,
        evidence=[embedded("7 Income tax liability paid to other state (use state’s abbreviation)")],
    )


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_20", type="money", mode="user_entry")
def other_state_tax_liability(context):
    tax_paid = fact(
        context,
        "schedule_s.part_2.other_state_tax_liability",
        type="money",
        label="Income tax liability paid to other state",
        description="Income tax liability net of all credits paid to the other state.",
    )
    return value(
        tax_paid,
        evidence=[
            embedded("7 Income tax liability paid to other state (use state’s abbreviation)"),
            instruction(
                "ca.source_documents.2025_540_s_instructions.section_0014",
                "Line 7 – Enter the income tax liability net of all credits paid to the other state.",
            ),
        ],
    )

@field_rule(target="ca.source_documents.2025_540_s.page_1.field_21", type="money", mode="copied")
def double_taxed_income_other_state_line_8(context):
    cite = embedded("8 Double-taxed income taxable by other state. Enter the amount from Part I, line 1, column (c)")
    amount = field(context, "ca.source_documents.2025_540_s.page_1.field_13", type="money")
    if amount is None:
        return no_value(evidence=[cite])
    return value(amount, evidence=[cite])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_22", type="money", mode="user_entry")
def other_state_agi_line_9(context):
    amount = fact(
        context,
        "schedule_s.part_2.other_state_agi",
        type="money",
        label="Adjusted gross income taxed by the other state",
        description="Residents and estates/trusts: only those items of total adjusted gross income taxed by the other state. Nonresidents: total adjusted gross income taxed by the other state. Excludes itemized/standard deductions, federal income tax deductions, and personal exemptions.",
    )
    return value(amount, evidence=[
        embedded("9 Adjusted gross income taxable by other state. See instructions."),
        instruction(
            "ca.source_documents.2025_540_s_instructions.section_0014",
            "Line 9 – Adjusted gross income taxed by the other state:",
        ),
    ])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_23", type="rate", mode="calculated",
            provides="schedule_s.part_2.other_state_income_ratio")
def other_state_income_ratio_line_10(context):
    cite = embedded("10 Divide line 8 by line 9. Do not enter more than 1.0000.")
    line_8 = field(context, "ca.source_documents.2025_540_s.page_1.field_21", type="money")
    line_9 = field(context, "ca.source_documents.2025_540_s.page_1.field_22", type="money")
    if line_8 is None or line_9 is None:
        return no_value(evidence=[cite])
    if line_9 <= dollars(0):
        return no_value(evidence=[cite])
    ratio = line_8 / line_9
    hundred = dollars(1) / cents(1)
    ten_thousand = hundred * hundred
    rounded = round_dollars(dollars(1) * ratio * ten_thousand) / dollars(1) / ten_thousand
    rounded = min(rounded, 1)
    rounded = max(rounded, 0)
    return value(rounded, evidence=[cite])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_24", type="money", mode="calculated",
            provides="schedule_s.part_2.other_state_tax_prorated")
def other_state_tax_prorated_line_11(context):
    cite = embedded("11 Multiply line 7 by line 10.")
    line_7 = field(context, "ca.source_documents.2025_540_s.page_1.field_20", type="money")
    line_10 = field(context, "ca.source_documents.2025_540_s.page_1.field_23", type="rate")
    if line_7 is None or line_10 is None:
        return no_value(evidence=[cite])
    return value(round_dollars(line_7 * line_10), evidence=[cite])


@field_rule(target="ca.source_documents.2025_540_s.page_1.field_25", type="money", mode="calculated",
            provides="schedule_s.part_2.other_state_tax_credit")
def other_state_tax_credit_line_12(context):
    cite = embedded("12 Other state tax credit. Enter the smaller of line 6 or line 11. Use credit code 187. See instructions")
    if not election(context, "claim_other_state_tax_credit", label="Do you want to claim the California Other State Tax Credit?"):
        return no_value(evidence=[cite])
    source = instruction(
        "ca.source_documents.2025_540_s_instructions.section_0014",
        "Use credit code 187 when you claim this credit.",
    )
    line_6 = field(context, "ca.source_documents.2025_540_s.page_1.field_18", type="money")
    line_11 = field(context, "ca.source_documents.2025_540_s.page_1.field_24", type="money")
    if line_6 is None or line_11 is None:
        return no_value(evidence=[cite, source])

    state_abbr = field(context, "ca.source_documents.2025_540_s.page_1.field_19", type="text")
    if state_abbr is not None and state_abbr.strip() != "":
        code = state_abbr.strip().upper()
        reverse_credit_states = ("AZ", "GU", "OR", "VA")
        resident_eligible_states = (
            "AL", "AS", "AR", "CO", "CT", "DE", "DC", "GA", "HI", "ID", "IL", "IN", "IA", "KS", "KY",
            "LA", "ME", "MD", "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NH", "NJ", "NM", "NY", "NC",
            "ND", "OH", "OK", "PA", "PR", "RI", "SC", "TN", "UT", "VT", "VI", "WV", "WI",
        )
        form_540_tax = semantic_value(context, "tax_plus_additional_tax", type="money")
        form_540nr_tax = semantic_value(context, "ca.form540nr.total_tax_before_credits", type="money")
        is_nonresident = False
        if form_540_tax is None and form_540nr_tax is not None:
            res_status = choice(
                context,
                "taxpayer_ca_residency_status",
                label="California residency status",
                options={
                    "resident": "Full-year California resident",
                    "part_year_resident": "Part-year California resident",
                    "nonresident": "Nonresident of California",
                },
            )
            if res_status == "nonresident":
                is_nonresident = True
            elif res_status == "part_year_resident":
                # General Info E: follow resident rules for resident-period income and nonresident
                # rules for nonresident-period income.
                is_nonresident = fact(
                    context,
                    "schedule_s.part_year_income_earned_while_nonresident",
                    type="boolean",
                    label="Was the double-taxed income earned during the nonresident portion of the year?",
                ) is True
        if is_nonresident:
            if code not in reverse_credit_states:
                return value(dollars(0), evidence=[cite, source])
        else:
            if code in reverse_credit_states:
                group_nonres = fact(
                    context,
                    "schedule_s.included_in_other_state_group_nonresident_return",
                    type="boolean",
                    label="Included in a group nonresident return filed with the reverse-credit state?",
                )
                dual_va = False
                if code == "VA":
                    dual_va = fact(
                        context,
                        "schedule_s.ca_va_dual_resident",
                        type="boolean",
                        label="Are you a dual resident of both California and Virginia?",
                    ) is True
                if not (group_nonres is True or dual_va):
                    return value(dollars(0), evidence=[cite, source])
            elif code not in resident_eligible_states:
                return value(dollars(0), evidence=[cite, source])

    return value(min(line_6, line_11), evidence=[cite, source])
