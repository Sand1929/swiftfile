@decision_rule(target="federal.schedule3", kind="schedule")
def schedule3_requirement(context):
    use_rule = instruction("federal.source_documents.i1040gi.section_0001", "Use Schedule 3 if you have nonrefunda-")
    payments_rule = instruction("federal.source_documents.i1040gi.section_0001", "other payments and refundable credits.")
    line_15_rule = instruction("federal.source_documents.i1040gi.section_0001", "Enter the amount on Schedule 3,")

    form_1116_credit = semantic_value(context, "foreign_tax_credit", type="money")
    direct_ftc = dollars(0)
    if form_1116_credit is None:
        other_requirements = fact(
            context,
            "foreign_tax_credit_exception_other_requirements_met",
            type="boolean",
            label="Do you meet the other Form 1116 exception requirements?",
        )
        if other_requirements:
            total_foreign = (
                record(
                    context,
                    "total_foreign_taxes_paid_on_payee_statements",
                    type="money",
                    label="Total foreign taxes paid",
                )
                or dollars(0)
            )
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
            ftc_limit = dollars(600) if status == "married_filing_jointly" else dollars(300)
            if total_foreign > dollars(0) and total_foreign <= ftc_limit:
                tax_line_16 = semantic_value(context, "tax_amount", type="money", blank="zero")
                sched2_line_1a = semantic_value(context, "excess_advance_ptc_repayment", type="money", blank="zero")
                direct_ftc = max(dollars(0), min(total_foreign, tax_line_16 + sched2_line_1a))

    line_1 = form_1116_credit if form_1116_credit is not None else direct_ftc
    line_2 = semantic_value(context, "child_and_dependent_care_credit", type="money", blank="zero")
    line_3 = semantic_value(context, "nonrefundable_education_credits", type="money", blank="zero")
    line_4 = semantic_value(context, "saver_credit", type="money", blank="zero")
    line_5a = semantic_value(context, "residential_clean_energy_credit", type="money", blank="zero")
    line_5b = semantic_value(context, "energy_efficient_home_improvement_credit", type="money", blank="zero")
    line_6d = semantic_value(context, "credit_for_elderly_or_disabled", type="money", blank="zero")

    part1_sched_credits = line_1 + line_2 + line_3 + line_4 + line_5a + line_5b + line_6d
    if part1_sched_credits > dollars(0):
        return outcome("required", reason="Schedule 3 line 8 reports additional nonrefundable credits greater than zero.", evidence=[use_rule])

    part1_other_a = (
        (fact(context, "general_business_credit", type="money", label="General business credit (from Form 3800)") or dollars(0))
        + (fact(context, "prior_year_minimum_tax_credit", type="money", label="Credit for prior year minimum tax (from Form 8801)") or dollars(0))
        + (fact(context, "adoption_credit", type="money", label="Adoption credit (from Form 8839)") or dollars(0))
        + (fact(context, "clean_vehicle_credit", type="money", label="Clean vehicle credit, personal use part (from Form 8936)") or dollars(0))
        + (fact(context, "mortgage_interest_credit", type="money", label="Mortgage interest credit (from Form 8396)") or dollars(0))
    )
    part1_other_b = (
        (fact(context, "district_of_columbia_first_time_homebuyer_credit", type="money", label="District of Columbia first-time homebuyer credit (from Form 8859)") or dollars(0))
        + (fact(context, "qualified_electric_vehicle_credit", type="money", label="Qualified electric vehicle credit (from Form 8834)") or dollars(0))
        + (fact(context, "alternative_fuel_vehicle_refueling_property_credit", type="money", label="Alternative fuel vehicle refueling property credit (from Form 8911)") or dollars(0))
        + (fact(context, "credit_to_holders_of_tax_credit_bonds", type="money", label="Credit to holders of tax credit bonds (from Form 8912)") or dollars(0))
        + (fact(context, "previously_owned_clean_vehicles_credit", type="money", label="Credit for previously owned clean vehicles (from Form 8936)") or dollars(0))
    )
    form_8978 = fact(context, "form_8978_line_14_amount", type="money", label="Amount on Form 8978, line 14 (may be negative)")
    line_6l = dollars(0)
    if form_8978 is not None and form_8978 < dollars(0):
        tax_before_credits = semantic_value(context, "tax_before_credits", type="money", blank="zero")
        if tax_before_credits > dollars(0):
            line_6l = min(tax_before_credits, abs(form_8978))

    if part1_other_a + part1_other_b + line_6l > dollars(0):
        return outcome("required", reason="Schedule 3 line 8 reports additional nonrefundable credits greater than zero.", evidence=[use_rule])

    line_9 = semantic_value(context, "net_ptc", type="money", blank="zero")
    part2_a = (
        line_9
        + (fact(context, "extension_payment", type="money", label="Amount paid with request for extension to file") or dollars(0))
        + (fact(context, "excess_social_security_and_tier_1_rrta_tax_withheld", type="money", label="Excess social security and tier 1 RRTA tax withheld") or dollars(0))
        + (fact(context, "credit_for_federal_tax_on_fuels", type="money", label="Credit for federal tax on fuels. Attach Form 4136") or dollars(0))
        + (fact(context, "form_2439_credit", type="money", label="Form 2439") or dollars(0))
    )
    part2_b = (
        (fact(context, "section_1341_credit", type="money", label="Section 1341 credit for repayment of amounts included in income from earlier years") or dollars(0))
        + (fact(context, "net_elective_payment_election_amount", type="money", label="Net elective payment election amount from Form 3800, Part III, line 6, column (j)") or dollars(0))
        + (fact(context, "deferred_net_965_tax_liability", type="money", label="Deferred amount of net 965 tax liability (see instructions)") or dollars(0))
        + (fact(context, "other_refundable_credits", type="money", label="Other refundable credits (see instructions)") or dollars(0))
    )
    if part2_a + part2_b > dollars(0):
        return outcome("required", reason="Schedule 3 line 15 reports other payments and refundable credits greater than zero.", evidence=[payments_rule, line_15_rule])

    return outcome("not_applicable", reason="Schedule 3 lines 8 and 15 are both zero, so there are no additional credits or payments to report.", evidence=[use_rule, payments_rule])
