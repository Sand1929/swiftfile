@decision_rule(target="ny.formit196", kind="schedule")
def formit196(context):
    deduction = choice(
        context,
        "deduction_type",
        label="Mark an X in the appropriate box: Standard",
        options={
            "standard": "Standard",
            "itemized": "Itemized",
        },
    )

    if deduction == "itemized":
        return outcome(
            "required",
            reason="You chose the itemized deduction, so you must submit Form IT-196 with your return.",
            evidence=[
                instruction(
                    "ny.source_documents.it196i_2025.section_0033",
                    "If you choose the itemized deduction, you must submit Form IT-196 with your return.",
                ),
            ],
        )

    # When deduction_type is omitted, Form IT-201/IT-203 auto-selects itemized if itemized facts exceed standard
    if deduction is None:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            options={
                "single": "Single",
                "married_filing_jointly": "Married filing joint return",
                "married_filing_separately": "Married filing separate return",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse",
            },
        )
        std_ded = dollars(16050) if status in ("married_filing_jointly", "qualifying_surviving_spouse") else (
            dollars(11200) if status == "head_of_household" else dollars(8000)
        )
        raw_itemized = dollars(0)
        m1098 = fact(context, "home_mortgage_interest_and_points_reported_form_1098", type="money", label="Home mortgage interest and points reported to you on federal Form 1098")
        if m1098 is not None and m1098 > dollars(0):
            raw_itemized = raw_itemized + m1098
        m_other = fact(context, "home_mortgage_interest_not_reported_form_1098", type="money", label="Home mortgage interest not reported to you on federal Form 1098")
        if m_other is not None and m_other > dollars(0):
            raw_itemized = raw_itemized + m_other
        re_tax = fact(context, "state_and_local_real_estate_taxes", type="money", label="State and local real estate taxes")
        if re_tax is not None and re_tax > dollars(0):
            raw_itemized = raw_itemized + re_tax
        pp_tax = fact(context, "state_and_local_personal_property_taxes", type="money", label="State and local personal property taxes")
        if pp_tax is not None and pp_tax > dollars(0):
            raw_itemized = raw_itemized + pp_tax
        oth_tax = fact(context, "other_taxes", type="money", label="Other taxes")
        if oth_tax is not None and oth_tax > dollars(0):
            raw_itemized = raw_itemized + oth_tax
        gift_cash = fact(context, "gifts_to_charity_cash_or_check", type="money", label="Gifts by cash or check")
        if gift_cash is not None and gift_cash > dollars(0):
            raw_itemized = raw_itemized + gift_cash
        gift_noncash = fact(context, "gifts_to_charity_noncash", type="money", label="Other than by cash or check")
        if gift_noncash is not None and gift_noncash > dollars(0):
            raw_itemized = raw_itemized + gift_noncash
        gift_carry = fact(context, "charitable_contributions_prior_year_carryover", type="money", label="Carryover from prior year")
        if gift_carry is not None and gift_carry > dollars(0):
            raw_itemized = raw_itemized + gift_carry
        med = fact(context, "medical_and_dental_expenses", type="money", label="Medical and dental expenses")
        if med is not None and med > dollars(0):
            raw_itemized = raw_itemized + med
        if raw_itemized > std_ded:
            return outcome(
                "required",
                reason="Your itemized deduction inputs exceed the New York standard deduction, so Form IT-196 is required.",
                evidence=[
                    instruction(
                        "ny.source_documents.it196i_2025.section_0033",
                        "If you choose the itemized deduction, you must submit Form IT-196 with your return.",
                    ),
                ],
            )

    return outcome(
        "not_applicable",
        reason="You did not choose the itemized deduction.",
        evidence=[
            instruction(
                "ny.source_documents.it196i_2025.section_0033",
                "If you choose the itemized deduction, you must submit Form IT-196 with your return.",
            ),
        ],
    )
