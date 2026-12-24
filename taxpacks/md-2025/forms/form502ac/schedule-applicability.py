@decision_rule(target="md.form502ac", kind="schedule")
def form502ac(context):
    current_fagi_plus_additions = fact(
        context,
        "artwork_contribution_subtraction.current_year_fagi_plus_additions",
        type="money",
        label="1. Federal adjusted gross income plus Maryland additions",
    )
    current_artwork_sales = fact(
        context,
        "artwork_contribution_subtraction.current_year_artwork_sale_gross_income",
        type="money",
        label="3. Gross income from the sale of artwork produced by the taxpayer.",
    )

    qualifying_guideline = instruction(
        "md.source_documents.2025_form_502ac.section_0004",
        "50% or more of your income (for this year or last year) comes from the sale of your own artwork, and,",
    )

    current_qualifies = (
        current_fagi_plus_additions is not None
        and current_artwork_sales is not None
        and current_artwork_sales > dollars(0)
        and current_artwork_sales + current_artwork_sales >= current_fagi_plus_additions
    )

    if not current_qualifies:
        prior_fagi_plus_additions = fact(
            context,
            "artwork_contribution_subtraction.prior_year_fagi_plus_additions",
            type="money",
            label="4. Federal adjusted gross income plus Maryland additions",
        )
        prior_artwork_sales = fact(
            context,
            "artwork_contribution_subtraction.prior_year_artwork_sale_gross_income",
            type="money",
            label="6. Gross income from the sale of artwork produced by the taxpayer.",
        )
        prior_qualifies = (
            prior_fagi_plus_additions is not None
            and prior_artwork_sales is not None
            and prior_artwork_sales > dollars(0)
            and prior_artwork_sales + prior_artwork_sales >= prior_fagi_plus_additions
        )

        if not prior_qualifies:
            return outcome(
                "not_applicable",
                reason="Taxpayer does not qualify because less than 50% of income comes from the sale of artwork for both the current and prior year.",
                evidence=[
                    qualifying_guideline,
                    instruction(
                        "md.source_documents.2025_form_502ac.section_0009",
                        "Note: If line 5 is greater than line 6 and line 2 is greater than line 3, you do not qualify for this subtraction.",
                    ),
                ],
            )

    disqualification_museum = instruction(
        "md.source_documents.2025_form_502ac.section_0002",
        "If the answer to any of these questions is no, you may not claim this subtraction.",
    )

    museum_located_in_md = choice(
        context,
        "museum.is_located_in_maryland",
        label="7. Is the museum located in the state of Maryland? Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if museum_located_in_md != "yes":
        return outcome(
            "not_applicable",
            reason="The museum is not located in the state of Maryland.",
            evidence=[disqualification_museum],
        )

    museum_open_to_public = choice(
        context,
        "museum.is_open_to_general_public",
        label="8. Is the museum open to the general public? Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if museum_open_to_public != "yes":
        return outcome(
            "not_applicable",
            reason="The museum is not open to the general public.",
            evidence=[disqualification_museum],
        )

    museum_accepted = choice(
        context,
        "museum.has_accepted_donated_artwork",
        label="9. Has the museum accepted the donated artwork? If yes, attach a certificate of acceptance from the museum. Yes",
        options={
            "no": "No",
            "yes": "Yes",
        },
    )
    if museum_accepted != "yes":
        return outcome(
            "not_applicable",
            reason="The museum has not accepted the donated artwork.",
            evidence=[disqualification_museum],
        )

    return outcome(
        "required",
        reason="Taxpayer qualifies for the subtraction for contribution of artwork and must attach Form 502AC.",
        evidence=[
            instruction(
                "md.source_documents.2025_form_502ac.section_0005",
                "You must attach to your Maryland return a completed Form 502AC, verification by an independent appraiser of the fair market value of the artwork and written acceptance from the museum.",
            ),
            qualifying_guideline,
        ],
    )
