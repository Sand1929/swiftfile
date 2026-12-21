@decision_rule(target="ca.form3801", kind="schedule")
def form3801_passive_activity_loss_limitations(context):
    rre_inc_1 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_income.activity_1", type="money", label="Rental real estate activity 1 net income")
    rre_inc_2 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_income.activity_2", type="money", label="Rental real estate activity 2 net income")
    rre_inc_3 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_income.activity_3", type="money", label="Rental real estate activity 3 net income")
    rre_inc_4 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_income.activity_4", type="money", label="Rental real estate activity 4 net income")
    rre_inc_5 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_income.activity_5", type="money", label="Rental real estate activity 5 net income")
    rre_net_income = (
        (rre_inc_1 if rre_inc_1 is not None else dollars(0))
        + (rre_inc_2 if rre_inc_2 is not None else dollars(0))
        + (rre_inc_3 if rre_inc_3 is not None else dollars(0))
        + (rre_inc_4 if rre_inc_4 is not None else dollars(0))
        + (rre_inc_5 if rre_inc_5 is not None else dollars(0))
    )

    rre_loss_1 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_loss.activity_1", type="money", label="Rental real estate activity 1 net loss")
    rre_loss_2 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_loss.activity_2", type="money", label="Rental real estate activity 2 net loss")
    rre_loss_3 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_loss.activity_3", type="money", label="Rental real estate activity 3 net loss")
    rre_loss_4 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_loss.activity_4", type="money", label="Rental real estate activity 4 net loss")
    rre_loss_5 = fact(context, "rental_real_estate_active_participation_activity_current_year_net_loss.activity_5", type="money", label="Rental real estate activity 5 net loss")
    rre_net_loss = (
        (rre_loss_1 if rre_loss_1 is not None else dollars(0))
        + (rre_loss_2 if rre_loss_2 is not None else dollars(0))
        + (rre_loss_3 if rre_loss_3 is not None else dollars(0))
        + (rre_loss_4 if rre_loss_4 is not None else dollars(0))
        + (rre_loss_5 if rre_loss_5 is not None else dollars(0))
    )

    rre_prior_1 = fact(context, "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_1", type="money", label="Rental real estate activity 1 prior year unallowed loss")
    rre_prior_2 = fact(context, "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_2", type="money", label="Rental real estate activity 2 prior year unallowed loss")
    rre_prior_3 = fact(context, "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_3", type="money", label="Rental real estate activity 3 prior year unallowed loss")
    rre_prior_4 = fact(context, "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_4", type="money", label="Rental real estate activity 4 prior year unallowed loss")
    rre_prior_5 = fact(context, "rental_real_estate_active_participation_activity_prior_year_unallowed_loss.activity_5", type="money", label="Rental real estate activity 5 prior year unallowed loss")
    rre_prior_unallowed = (
        (rre_prior_1 if rre_prior_1 is not None else dollars(0))
        + (rre_prior_2 if rre_prior_2 is not None else dollars(0))
        + (rre_prior_3 if rre_prior_3 is not None else dollars(0))
        + (rre_prior_4 if rre_prior_4 is not None else dollars(0))
        + (rre_prior_5 if rre_prior_5 is not None else dollars(0))
    )

    other_inc_1 = fact(context, "other_passive_activity_current_year_net_income.activity_1", type="money", label="Other passive activity 1 net income")
    other_inc_2 = fact(context, "other_passive_activity_current_year_net_income.activity_2", type="money", label="Other passive activity 2 net income")
    other_inc_3 = fact(context, "other_passive_activity_current_year_net_income.activity_3", type="money", label="Other passive activity 3 net income")
    other_inc_4 = fact(context, "other_passive_activity_current_year_net_income.activity_4", type="money", label="Other passive activity 4 net income")
    other_inc_5 = fact(context, "other_passive_activity_current_year_net_income.activity_5", type="money", label="Other passive activity 5 net income")
    other_net_income = (
        (other_inc_1 if other_inc_1 is not None else dollars(0))
        + (other_inc_2 if other_inc_2 is not None else dollars(0))
        + (other_inc_3 if other_inc_3 is not None else dollars(0))
        + (other_inc_4 if other_inc_4 is not None else dollars(0))
        + (other_inc_5 if other_inc_5 is not None else dollars(0))
    )

    other_loss_1 = fact(context, "other_passive_activity_current_year_net_loss.activity_1", type="money", label="Other passive activity 1 net loss")
    other_loss_2 = fact(context, "other_passive_activity_current_year_net_loss.activity_2", type="money", label="Other passive activity 2 net loss")
    other_loss_3 = fact(context, "other_passive_activity_current_year_net_loss.activity_3", type="money", label="Other passive activity 3 net loss")
    other_loss_4 = fact(context, "other_passive_activity_current_year_net_loss.activity_4", type="money", label="Other passive activity 4 net loss")
    other_loss_5 = fact(context, "other_passive_activity_current_year_net_loss.activity_5", type="money", label="Other passive activity 5 net loss")
    other_net_loss = (
        (other_loss_1 if other_loss_1 is not None else dollars(0))
        + (other_loss_2 if other_loss_2 is not None else dollars(0))
        + (other_loss_3 if other_loss_3 is not None else dollars(0))
        + (other_loss_4 if other_loss_4 is not None else dollars(0))
        + (other_loss_5 if other_loss_5 is not None else dollars(0))
    )

    other_prior_1 = fact(context, "other_passive_activity_prior_year_unallowed_loss.activity_1", type="money", label="Other passive activity 1 prior year unallowed loss")
    other_prior_2 = fact(context, "other_passive_activity_prior_year_unallowed_loss.activity_2", type="money", label="Other passive activity 2 prior year unallowed loss")
    other_prior_3 = fact(context, "other_passive_activity_prior_year_unallowed_loss.activity_3", type="money", label="Other passive activity 3 prior year unallowed loss")
    other_prior_4 = fact(context, "other_passive_activity_prior_year_unallowed_loss.activity_4", type="money", label="Other passive activity 4 prior year unallowed loss")
    other_prior_5 = fact(context, "other_passive_activity_prior_year_unallowed_loss.activity_5", type="money", label="Other passive activity 5 prior year unallowed loss")
    other_prior_unallowed = (
        (other_prior_1 if other_prior_1 is not None else dollars(0))
        + (other_prior_2 if other_prior_2 is not None else dollars(0))
        + (other_prior_3 if other_prior_3 is not None else dollars(0))
        + (other_prior_4 if other_prior_4 is not None else dollars(0))
        + (other_prior_5 if other_prior_5 is not None else dollars(0))
    )

    who_must_file = instruction(
        "ca.source_documents.2025_3801_instructions.section_0014",
        "Form FTB 3801 is ﬁled by individuals, estates, trusts, and S corporations that have losses (including prior year unallowed losses) from passive activities.",
    )

    has_passive_losses = (
        rre_net_loss > dollars(0)
        or rre_prior_unallowed > dollars(0)
        or other_net_loss > dollars(0)
        or other_prior_unallowed > dollars(0)
    )
    if not has_passive_losses:
        return outcome(
            "not_applicable",
            reason="No current year or prior year unallowed losses from passive activities.",
            evidence=[who_must_file],
        )

    other_activities = instruction(
        "ca.source_documents.2025_3801_instructions.section_0014",
        "You have no other passive activities.",
    )
    if other_net_income != dollars(0) or other_net_loss != dollars(0) or other_prior_unallowed != dollars(0):
        return outcome(
            "required",
            reason="You have passive losses and other passive activities besides rental real estate, so the exception does not apply.",
            evidence=[who_must_file, other_activities],
        )

    rre_combined = rre_net_income - rre_net_loss - rre_prior_unallowed

    exception = instruction(
        "ca.source_documents.2025_3801_instructions.section_0014",
        "Exception. You do not have to ﬁle form FTB 3801 if you meet both of the following conditions:",
    )
    fully_deductible = instruction(
        "ca.source_documents.2025_3801_instructions.section_0014",
        "You have a net loss from rental real estate activities that is fully deductible under the special allowance for rental real estate.",
    )

    special_allowance = dollars(0)
    if rre_combined < dollars(0):
        status = choice(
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
        eligible = status is not None
        phaseout_limit = dollars(150000)
        max_allowance = dollars(25000)
        if status == "married_filing_separately":
            lived_apart = fact(
                context,
                "lived_apart_from_spouse_all_year",
                type="boolean",
                label="Lived apart from spouse/RDP at all times during 2025",
            )
            if lived_apart:
                phaseout_limit = dollars(75000)
                max_allowance = dollars(12500)
            else:
                eligible = False
        if eligible:
            magi = fact(
                context,
                "federal_modified_adjusted_gross_income",
                type="money",
                label="Federal modified adjusted gross income (federal Form 8582, line 6)",
            )
            if magi is not None:
                is_military_outside_ca = fact(
                    context,
                    "military_personnel_domiciled_outside_california",
                    type="boolean",
                    label="Military personnel domiciled outside California",
                )
                if is_military_outside_ca:
                    military_pay = fact(
                        context,
                        "military_pay_included_in_federal_agi",
                        type="money",
                        label="Military pay included in federal AGI",
                    )
                    if military_pay is not None:
                        magi = magi - military_pay
                magi = max(dollars(0), magi)
                if magi < phaseout_limit:
                    allowable_portion = min(round_dollars((phaseout_limit - magi) * 0.50), max_allowance)
                    special_allowance = min(abs(rre_combined), allowable_portion)

    if rre_combined < dollars(0) and special_allowance >= dollars(0) - rre_combined:
        return outcome(
            "optional",
            reason="Your only passive activity is rental real estate with a net loss fully deductible under the special allowance, so filing is not required.",
            evidence=[exception, fully_deductible, other_activities],
        )

    return outcome(
        "required",
        reason="You have passive activity losses that are not fully deductible under the rental real estate special allowance.",
        evidence=[who_must_file, exception, fully_deductible],
    )
