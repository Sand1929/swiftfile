@decision_rule(target="ma.schedulecms", kind="schedule")
def schedulecms_requirement(context):
    must_submit = instruction("ma.source_documents.2025_schedule_cms_instructions.section_0002", "Every taxpayer that has credits available for use or credits that are being used in the current tax year must submit Schedule CMS with their tax return.")
    list_all = instruction("ma.source_documents.2025_schedule_cms_instructions.section_0002", "Taxpayers must list all credits available on Schedule CMS even if the credits are not being used (either taken or shared) in the current tax year.")
    report_all = instruction("ma.source_documents.2025_schedule_cms_instructions.section_0001", "Taxpayers must complete and submit a Credit Manager Schedule (Schedule CMS) with their tax return to report all credits available for use and the total amount of credits actually used (either taken or shared) in the current tax year.")

    ec_available = semantic_value(context, "energy_credit_available", type="money", blank="zero")
    ec_allowable = semantic_value(context, "energy_credit_allowable", type="money", blank="zero")
    ec_carry = semantic_value(context, "energy_credit_carryover_remaining_total", type="money", blank="zero")
    lp_available = semantic_value(context, "lead_paint_credit_available", type="money", blank="zero")
    lp_allowable = semantic_value(context, "lead_paint_credit_allowable", type="money", blank="zero")
    lp_carry = semantic_value(context, "lead_paint_credit_carryover_remaining_total", type="money", blank="zero")
    sc_allowable = semantic_value(context, "septic_credit_allowable", type="money", blank="zero")
    sc_carry = semantic_value(context, "septic_credit_carryover_total_unused", type="money", blank="zero")
    faf_available = semantic_value(context, "part_3_credit_available_this_year", type="money", blank="zero")
    faf_allowable = semantic_value(context, "part_3_credit_allowable", type="money", blank="zero")
    faf_carry = semantic_value(context, "carryover_credit_remaining_total", type="money", blank="zero")
    edip_total = semantic_value(context, "total_credit_available", type="money", blank="zero")

    s1_rows = semantic_row_count(context, "ma.schedulecms.section_1_rows")
    s2_rows = semantic_row_count(context, "ma.schedulecms.section_2_rows")
    zero = dollars(0)
    computed_credit = (
        s1_rows > 0 or s2_rows > 0
        or ec_available > zero or ec_allowable > zero or ec_carry > zero
        or lp_available > zero or lp_allowable > zero or lp_carry > zero
        or sc_allowable > zero or sc_carry > zero
        or faf_available > zero or faf_allowable > zero or faf_carry > zero
        or edip_total > zero
    )

    if computed_credit:
        return outcome("required", reason="A package credit schedule (EC, LP, SC, FAF or EDIP) computed a Massachusetts credit available, allowable, or carried over, which must be reported on Schedule CMS.", evidence=[must_submit, list_all])

    has_other = fact(context, "return.has_other_massachusetts_credits", type="boolean", label="Do you have any other Massachusetts credits available or being used this year (for example, credits received on a Massachusetts K-1, certificate-tracked credits, refundable credits, or prior-year carryovers) not computed on Schedules EC, LP, SC, FAF or EDIP?")

    if has_other:
        return outcome("required", reason="The taxpayer has other Massachusetts credits available or in use, which must be reported on Schedule CMS.", evidence=[must_submit, report_all])

    return outcome("not_applicable", reason="No credits were computed by package schedules and the taxpayer reported no other Massachusetts credits available or in use.", evidence=[must_submit])
