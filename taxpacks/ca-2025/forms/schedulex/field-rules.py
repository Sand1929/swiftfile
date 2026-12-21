@field_rule(target="ca.source_documents.2025_540_x.page_1.field_1", type="text", mode="calculated", provides="ca.schedulex.taxpayer_name")
def amended_return_taxpayer_name(context):
    source = embedded("Name(s) as shown on amended tax return")

    nr_name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    nr_agi = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    nr_exempt = semantic_value(context, "ca.form540nr.personal_exemption_count", type="whole_number")
    if nr_name is not None or nr_agi is not None or nr_exempt is not None:
        primary = nr_name if nr_name is not None else ""
        sp_first = fact(context, "spouse_first_name", type="text", label="Spouse's/RDP's first name")
        sp_mi = fact(context, "ca.form540nr.spouse.middle_initial", type="text", label="Spouse's/RDP's middle initial")
        sp_last = fact(context, "spouse_last_name", type="text", label="Spouse's/RDP's last name")
        sp_suffix = fact(context, "ca.form540nr.spouse.suffix", type="text", label="Spouse's/RDP's suffix")
        spouse_name = ""
        for part in (sp_first, sp_mi, sp_last, sp_suffix):
            if part is not None and part != "":
                if spouse_name == "":
                    spouse_name = part
                else:
                    spouse_name = spouse_name + " " + part
        if primary != "" and spouse_name != "":
            return value(primary + " and " + spouse_name, evidence=[source])
        if primary != "":
            return value(primary, evidence=[source])
        if spouse_name != "":
            return value(spouse_name, evidence=[source])
        return no_value(evidence=[source])

    ez_name = semantic_value(context, "side_2_taxpayer_name", type="text")
    ez_income = semantic_value(context, "total_income", type="money")
    ez_ssn = semantic_value(context, "side_2_taxpayer_ssn_or_itin", type="text")
    if ez_name is not None or ez_income is not None or ez_ssn is not None:
        primary = ez_name if ez_name is not None else ""
        sp_first = fact(context, "first_name.spouse", type="text", label="Spouse's/RDP's first name")
        sp_mi = fact(context, "middle_initial.spouse", type="text", label="Spouse's/RDP's middle initial")
        sp_last = fact(context, "last_name.spouse", type="text", label="Spouse's/RDP's last name")
        sp_suffix = fact(context, "name_suffix.spouse", type="text", label="Spouse's/RDP's suffix")
        spouse_name = ""
        for part in (sp_first, sp_mi, sp_last, sp_suffix):
            if part is not None and part != "":
                if spouse_name == "":
                    spouse_name = part
                else:
                    spouse_name = spouse_name + " " + part
        if primary != "" and spouse_name != "":
            return value(primary + " and " + spouse_name, evidence=[source])
        if primary != "":
            return value(primary, evidence=[source])
        if spouse_name != "":
            return value(spouse_name, evidence=[source])
        return no_value(evidence=[source])

    tp_first = fact(context, "taxpayer_first_name", type="text", label="Your first name")
    tp_mi = fact(context, "taxpayer.middle_initial", type="text", label="Initial")
    tp_last = fact(context, "taxpayer_last_name", type="text", label="Last name")
    tp_suffix = fact(context, "taxpayer.suffix", type="text", label="Suffix")
    primary = ""
    for part in (tp_first, tp_mi, tp_last, tp_suffix):
        if part is not None and part != "":
            if primary == "":
                primary = part
            else:
                primary = primary + " " + part

    sp_first = fact(context, "spouse_first_name", type="text", label="Spouse's/RDP's first name")
    sp_mi = fact(context, "spouse.middle_initial", type="text", label="Spouse's/RDP's middle initial")
    sp_last = fact(context, "spouse_last_name", type="text", label="Spouse's/RDP's last name")
    sp_suffix = fact(context, "spouse.suffix", type="text", label="Spouse's/RDP's suffix")
    spouse_name = ""
    for part in (sp_first, sp_mi, sp_last, sp_suffix):
        if part is not None and part != "":
            if spouse_name == "":
                spouse_name = part
            else:
                spouse_name = spouse_name + " " + part

    if primary != "" and spouse_name != "":
        return value(primary + " and " + spouse_name, evidence=[source])
    if primary != "":
        return value(primary, evidence=[source])
    if spouse_name != "":
        return value(spouse_name, evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_2", type="text", mode="copied")
def amended_return_taxpayer_ssn_or_itin(context):
    source = embedded("Your SSN or ITIN")

    ez_ssn = semantic_value(context, "side_2_taxpayer_ssn_or_itin", type="text")
    if ez_ssn is not None and ez_ssn != "":
        return value(ez_ssn, evidence=[source])

    ez_name = semantic_value(context, "side_2_taxpayer_name", type="text")
    ez_income = semantic_value(context, "total_income", type="money")
    if ez_ssn is not None or ez_name is not None or ez_income is not None:
        ez_ssn_fact = fact(context, "ssn_or_itin.occurrence_1", type="text", label="Your SSN or ITIN")
        if ez_ssn_fact is not None and ez_ssn_fact != "":
            return value(ez_ssn_fact, evidence=[source])
        return no_value(evidence=[source])

    nr_name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    nr_agi = semantic_value(context, "ca.form540nr.adjusted_gross_income_all_sources", type="money")
    nr_exempt = semantic_value(context, "ca.form540nr.personal_exemption_count", type="whole_number")
    if nr_name is not None or nr_agi is not None or nr_exempt is not None:
        nr_ssn = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
        if nr_ssn is not None and nr_ssn != "":
            return value(nr_ssn, evidence=[source])
        return no_value(evidence=[source])

    ssn = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    if ssn is not None and ssn != "":
        return value(ssn, evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_3", type="money", mode="copied")
def amount_owed_on_amended_return(context):
    form_540_owe = semantic_value(context, "amount_you_owe", type="money")
    form_540_2ez_owe = semantic_value(context, "amount_you_owe_540_2ez", type="money")
    form_540nr_owe = semantic_value(context, "ca.form540nr.amount_you_owe", type="money")
    form_source = embedded("1 Enter the amount you owe, as shown on the amended tax return")
    inst_source = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "Enter the amount you owe from your amended tax return.",
    )
    if form_540_owe is not None:
        return value(form_540_owe, evidence=[form_source, inst_source])
    if form_540_2ez_owe is not None:
        return value(form_540_2ez_owe, evidence=[form_source, inst_source])
    if form_540nr_owe is not None:
        return value(form_540nr_owe, evidence=[form_source, inst_source])
    return no_value(evidence=[form_source, inst_source])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_4", type="money", mode="user_entry")
def overpaid_tax_original_or_adjusted(context):
    overpaid = fact(
        context,
        "ca.schedulex.overpaid_tax_original_or_adjusted",
        type="money",
        label="Overpaid tax from original return or as previously adjusted by FTB",
        description=(
            "Overpaid tax (refund plus amount applied to estimated tax, if any) shown on your "
            "original tax return or as previously adjusted by the FTB. Do not include interest "
            "received on any refund."
        ),
    )
    form_source = embedded("2 Overpaid tax, if any, as shown on original tax return or as previously adjusted")
    inst_source = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "Enter the overpaid tax (refund + amount applied to your estimated tax, if any) from your original tax return.",
    )
    if overpaid is None:
        return no_value(evidence=[form_source, inst_source])
    return value(overpaid, evidence=[form_source, inst_source])


@field_rule(
    target="ca.source_documents.2025_540_x.page_1.field_5",
    type="money",
    mode="calculated",
    provides="ca.schedulex.sum_amount_owed_and_overpaid_tax",
)
def sum_amount_owed_and_overpaid_tax(context):
    line_1 = field(context, "ca.source_documents.2025_540_x.page_1.field_3", type="money", blank="zero")
    line_2 = field(context, "ca.source_documents.2025_540_x.page_1.field_4", type="money", blank="zero")
    return value(line_1 + line_2, evidence=[embedded("3 Add line 1 and line 2")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_6", type="money", mode="copied")
def schedule_x_line_4_refund_amended(context):
    label_ev = embedded("4 Enter the refund, as shown on the amended tax return. See instructions")
    source = instruction("ca.source_documents.2025_540_x_instructions.section_0005",
                         "Enter the refund from your amended tax return.")
    refund_540 = semantic_value(context, "refund_or_no_amount_due", type="money")
    if refund_540 is not None:
        return value(refund_540, evidence=[label_ev, source])
    refund_2ez = semantic_value(context, "refund_or_no_amount_due_540_2ez", type="money")
    if refund_2ez is not None:
        return value(refund_2ez, evidence=[label_ev, source])
    refund_nr = semantic_value(context, "ca.form540nr.refund_or_no_amount_due", type="money")
    if refund_nr is not None:
        return value(refund_nr, evidence=[label_ev, source])
    return no_value(evidence=[label_ev, source])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_7", type="money", mode="user_entry")
def schedule_x_line_5_tax_paid_original(context):
    amount = fact(context, "ca.schedulex.tax_paid_original_and_additional", type="money",
                  label="Tax paid with original return plus later tax payments",
                  description="Amount actually paid with your original return, plus any additional tax paid after it was filed. Do not include payments of interest or penalties.")
    return value(amount, evidence=[
        embedded("5 Tax paid with original tax return plus additional tax paid after it was filed."),
        instruction("ca.source_documents.2025_540_x_instructions.section_0005",
                    "Enter the amount actually paid with your original tax return."),
    ])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_8", type="money", mode="calculated",
            provides="ca.schedulex.sum_refund_and_tax_paid")
def schedule_x_line_6_add_lines_4_and_5(context):
    line_4 = field(context, "ca.source_documents.2025_540_x.page_1.field_6", type="money", blank="zero")
    line_5 = field(context, "ca.source_documents.2025_540_x.page_1.field_7", type="money", blank="zero")
    return value(line_4 + line_5, evidence=[embedded("6 Add line 4 and line 5")])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_9", type="money", mode="calculated",
            provides="ca.schedulex.amount_you_owe")
def schedule_x_line_7_amount_you_owe(context):
    line_3 = field(context, "ca.source_documents.2025_540_x.page_1.field_5", type="money", blank="zero")
    line_6 = field(context, "ca.source_documents.2025_540_x.page_1.field_8", type="money", blank="zero")
    ev = embedded("7 AMOUNT YOU OWE. If line 3 is more than line 6, subtract line 6 from line 3. See instructions")
    if line_3 > line_6:
        return value(line_3 - line_6, evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_10", type="money", mode="user_entry")
def schedule_x_line_8a_penalties(context):
    label_ev = embedded("See instructions: Penalties 8a Interest 8b")
    inst_ev = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "If you are including penalties with your payment, enter the amount of penalties on line 8a.",
    )
    penalties = fact(
        context,
        "ca.schedulex.penalties",
        type="money",
        label="Penalties included with payment",
        description="Amount of penalties you are including with your payment. Attach a statement describing each type of penalty, the IRC or R&TC section if possible, and how you computed it.",
    )
    if penalties is None:
        return no_value(evidence=[label_ev, inst_ev])
    return value(penalties, evidence=[label_ev, inst_ev])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_11", type="money", mode="user_entry")
def schedule_x_line_8b_interest(context):
    label_ev = embedded("See instructions: Penalties 8a Interest 8b")
    inst_ev = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "If you owe additional tax (line 7) and are including interest with your payment, enter the interest on line 8b.",
    )
    line_7 = field(context, "ca.source_documents.2025_540_x.page_1.field_9", type="money", blank="zero")
    if line_7 > dollars(0):
        interest = fact(
            context,
            "ca.schedulex.interest",
            type="money",
            label="Interest included with payment",
            description="Amount of interest you are including with your payment of additional tax owed on line 7.",
        )
        if interest is None:
            return no_value(evidence=[label_ev, inst_ev])
        return value(interest, evidence=[label_ev, inst_ev])
    return no_value(evidence=[label_ev, inst_ev])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_12", type="money", mode="calculated",
            provides="ca.schedulex.total_penalties_and_interest")
def schedule_x_line_8c_total_penalties_and_interest(context):
    line_8a = field(context, "ca.source_documents.2025_540_x.page_1.field_10", type="money", blank="zero")
    line_8b = field(context, "ca.source_documents.2025_540_x.page_1.field_11", type="money", blank="zero")
    label_ev = embedded("Line 8 C. Total Penalties and Interest. Enter the total of line 8 A and line 8 B.")
    inst_ev = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "Enter the total of line 8a and line 8b.",
    )
    return value(line_8a + line_8b, evidence=[label_ev, inst_ev])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_13", type="money", mode="calculated",
            provides="ca.schedulex.refund_subtotal")
def schedule_x_line_9_refund_subtotal(context):
    line_3 = field(context, "ca.source_documents.2025_540_x.page_1.field_5", type="money", blank="zero")
    line_6 = field(context, "ca.source_documents.2025_540_x.page_1.field_8", type="money", blank="zero")
    ev = embedded("9 Refund subtotal. If line 6 is more than line 3, subtract line 3 from line 6.")
    if line_6 > line_3:
        return value(line_6 - line_3, evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(target="ca.source_documents.2025_540_x.page_1.field_14", type="money", mode="user_entry")
def schedule_x_line_10_applied_to_estimated_tax(context):
    label_ev = embedded("10 Amount of line 9 you want applied to your 2026 estimated tax. See instructions.")
    inst_ev = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "Enter on line 10 the amount from line 9 you want applied to your estimated tax for 2026.",
    )
    line_9 = field(context, "ca.source_documents.2025_540_x.page_1.field_13", type="money", blank="zero")
    if line_9 > dollars(0):
        applied = fact(
            context,
            "ca.schedulex.applied_to_estimated_tax",
            type="money",
            label="Amount of line 9 applied to 2026 estimated tax",
            description="Amount of your refund subtotal on line 9 that you want applied to your 2026 California estimated tax.",
        )
        if applied is None:
            return no_value(evidence=[label_ev, inst_ev])
        return value(min(applied, line_9), evidence=[label_ev, inst_ev])
    return no_value(evidence=[label_ev, inst_ev])

@field_rule(
    target="ca.source_documents.2025_540_x.page_1.field_15",
    type="money",
    mode="calculated",
    provides="ca.schedulex.refund",
)
def refund(context):
    line_9 = field(context, "ca.source_documents.2025_540_x.page_1.field_13", type="money")
    line_10 = field(context, "ca.source_documents.2025_540_x.page_1.field_14", type="money", blank="zero")
    source = embedded("11 REFUND. See instructions.")
    instr = instruction(
        "ca.source_documents.2025_540_x_instructions.section_0005",
        "If you are entitled to a refund greater than the amount claimed or allowed on your original tax return, your Schedule X should show only the additional amount due to you.",
    )
    if line_9 is None:
        return no_value(evidence=[source, instr])
    refund_amount = line_9 - line_10
    if refund_amount < 0:
        refund_amount = dollars(0)
    return value(refund_amount, evidence=[source, instr])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_16", type="boolean", mode="user_entry")
def reason_protective_claim_for_refund(context):
    val = fact(
        context,
        "ca.schedulex.reason_protective_claim_for_refund",
        type="boolean",
        label="Protective claim for refund. See instructions.",
    )
    if val is None:
        return no_value(evidence=[embedded("Protective claim for refund.")])
    return value(val, evidence=[embedded("Protective claim for refund.")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_17", type="boolean", mode="user_entry")
def reason_reservation_source_income_adjustments(context):
    val = fact(
        context,
        "ca.schedulex.reason_reservation_source_income_adjustments",
        type="boolean",
        label="Reservation source income adjustments",
    )
    if val is None:
        return no_value(evidence=[embedded("Reservation source income adjustments")])
    return value(val, evidence=[embedded("Reservation source income adjustments")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_18", type="boolean", mode="user_entry")
def reason_pass_through_entity_adjustments(context):
    val = fact(
        context,
        "ca.schedulex.reason_pass_through_entity_adjustments",
        type="boolean",
        label="Pass-through entity adjustments",
    )
    if val is None:
        return no_value(evidence=[embedded("Pass-through entity adjustments")])
    return value(val, evidence=[embedded("Pass-through entity adjustments")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_19", type="boolean", mode="user_entry")
def reason_federal_audit_and_or_adjustments(context):
    val = fact(
        context,
        "ca.schedulex.reason_federal_audit_and_or_adjustments",
        type="boolean",
        label="Federal audit and/or adjustments",
    )
    if val is None:
        return no_value(evidence=[embedded("Federal audit and/or adjustments")])
    return value(val, evidence=[embedded("Federal audit and/or adjustments")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_20", type="boolean", mode="user_entry")
def reason_ftb_audit_contact(context):
    val = fact(
        context,
        "ca.schedulex.reason_ftb_audit_contact",
        type="boolean",
        label="FTB audit contact",
    )
    if val is None:
        return no_value(evidence=[embedded("FTB audit contact")])
    return value(val, evidence=[embedded("FTB audit contact")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_21", type="boolean", mode="user_entry")
def reason_error_on_original_return(context):
    val = fact(
        context,
        "ca.schedulex.reason_error_on_original_return",
        type="boolean",
        label="Error on original return",
    )
    if val is None:
        return no_value(evidence=[embedded("Error on original return")])
    return value(val, evidence=[embedded("Error on original return")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_22", type="boolean", mode="user_entry")
def reason_credit_adjustment(context):
    val = fact(
        context,
        "ca.schedulex.reason_credit_adjustment",
        type="boolean",
        label="Credit adjustment",
    )
    if val is None:
        return no_value(evidence=[embedded("Credit adjustment")])
    return value(val, evidence=[embedded("Credit adjustment")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_23", type="boolean", mode="user_entry")
def reason_earned_income_tax_credit_young_child_tax_credit_foster_youth_tax_credit(context):
    val = fact(
        context,
        "ca.schedulex.reason_earned_income_tax_credit_young_child_tax_credit_foster_youth_tax_credit",
        type="boolean",
        label="Earned income tax credit / Young child tax credit / Foster youth tax credit",
    )
    if val is None:
        return no_value(evidence=[embedded("Earned income tax credit/")])
    return value(val, evidence=[embedded("Earned income tax credit/")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_24", type="boolean", mode="user_entry")
def reason_disaster_loss(context):
    val = fact(
        context,
        "ca.schedulex.reason_disaster_loss",
        type="boolean",
        label="Disaster loss",
    )
    if val is None:
        return no_value(evidence=[embedded("Disaster loss")])
    return value(val, evidence=[embedded("Disaster loss")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_25", type="boolean", mode="user_entry")
def reason_military_hr_100(context):
    val = fact(
        context,
        "ca.schedulex.reason_military_hr_100",
        type="boolean",
        label="Military HR 100",
    )
    if val is None:
        return no_value(evidence=[embedded("Military HR 100")])
    return value(val, evidence=[embedded("Military HR 100")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_26", type="boolean", mode="user_entry")
def reason_informal_claim(context):
    val = fact(
        context,
        "ca.schedulex.reason_informal_claim",
        type="boolean",
        label="Informal claim",
    )
    if val is None:
        return no_value(evidence=[embedded("Informal claim")])
    return value(val, evidence=[embedded("Informal claim")])

@field_rule(target="ca.source_documents.2025_540_x.page_1.field_27", type="boolean", mode="user_entry")
def reason_other(context):
    val = fact(
        context,
        "ca.schedulex.reason_other",
        type="boolean",
        label="Other. See instructions.",
    )
    if val is None:
        return no_value(evidence=[embedded("Other. See instructions.")])
    return value(val, evidence=[embedded("Other. See instructions.")])

@field_rule(
    target="ca.source_documents.2025_540_x.page_1.field_28",
    type="text",
    mode="user_entry",
)
def explanation_of_reasons_for_amending(context):
    val = fact(
        context,
        "ca.schedulex.explanation_of_reasons_for_amending",
        type="text",
        label="Provide further explanation of reason(s) for amending below. If needed, attach a separate sheet that includes your name and SSN or ITIN. See instructions.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "2 Provide further explanation of reason(s) for amending below. If needed, attach a separate sheet that includes your name and SSN or ITIN."
                )
            ]
        )
    return value(
        val,
        evidence=[
            embedded(
                "2 Provide further explanation of reason(s) for amending below. If needed, attach a separate sheet that includes your name and SSN or ITIN."
            )
        ],
    )
