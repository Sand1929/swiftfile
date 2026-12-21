@decision_rule(target="federal.schedulee", kind="schedule")
def schedule_e_requirement(context):
    has_partnership_or_s_corp = fact(
        context,
        "has_partnership_or_s_corp_income",
        type="boolean",
        label="Are you a member of a partnership or joint venture, or a shareholder in an S corporation, with reportable income or loss?",
    )
    if has_partnership_or_s_corp:
        return outcome(
            "required",
            reason="Schedule E is required to report your share of income or loss from a partnership or S corporation.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0036",
                    "If you are a member of a partnership or joint venture or a shareholder in an S corporation, use Part II to report your share of the partnership or S corporation income (even if not received) or loss.",
                )
            ],
        )

    has_estate_or_trust = fact(
        context,
        "has_estate_or_trust_income",
        type="boolean",
        label="Are you a beneficiary of an estate or trust with reportable income or loss?",
    )
    if has_estate_or_trust:
        return outcome(
            "required",
            reason="Schedule E is required to report your share of income or loss as a beneficiary of an estate or trust.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0043",
                    "If you are a beneficiary of an estate or trust, use Part III to report your part of the income (even if not received) or loss.",
                )
            ],
        )

    has_remic = fact(
        context,
        "has_remic_residual_interest",
        type="boolean",
        label="Are you the holder of a residual interest in a real estate mortgage investment conduit (REMIC)?",
    )
    if has_remic:
        return outcome(
            "required",
            reason="Schedule E is required to report your share of taxable income or loss from a residual interest in a REMIC.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0044",
                    "If you are the holder of a residual interest in a REMIC, use Part IV to report your total share of the REMIC’s taxable income or loss for each quarter included in your tax year.",
                )
            ],
        )

    has_farm_rental = fact(
        context,
        "has_farm_rental_income_form_4835",
        type="boolean",
        label="Do you have net farm rental income or loss from Form 4835?",
    )
    if has_farm_rental:
        return outcome(
            "required",
            reason="Schedule E is required to report net farm rental income or loss.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0005",
                    "Use Schedule E (Form 1040) to report income or loss from rental real estate, royalties, partnerships, S corporations, estates, trusts, and residual interests in REMICs.",
                )
            ],
        )

    has_royalties = fact(
        context,
        "has_royalty_income",
        type="boolean",
        label="Did you receive royalty income from oil, gas, or mineral properties, copyrights, patents, or name, image, and likeness (NIL) rights?",
    )
    all_royalties_business = False
    if has_royalties:
        all_royalties_business = fact(
            context,
            "all_royalties_from_trade_or_business",
            type="boolean",
            label="Is all your royalty income from a business as a self-employed writer, inventor, artist, etc.?",
        )
        if not all_royalties_business:
            return outcome(
                "required",
                reason="Schedule E is required to report royalty income.",
                evidence=[
                    instruction(
                        "federal.source_documents.i1040se.section_0024",
                        "Report on line 4 royalties from oil, gas, or mineral properties (not including operating interests); copyrights; name, image, and likeness (NIL) rights (such as licensing and merchandising agreements); and patents.",
                    )
                ],
            )

    has_rental = fact(
        context,
        "has_rental_real_estate",
        type="boolean",
        label="Did you receive income or incur expenses from rental real estate (including personal property leased with real estate)?",
    )
    services_exception = False
    dealer_exception = False
    fewer_15_days_exception = False

    if has_rental:
        has_reportable_rental = fact(
            context,
            "has_reportable_rental_real_estate_not_excluded",
            type="boolean",
            label="Do you have any rental real estate activity that is NOT excluded from Schedule E (i.e., not a rental where you provided significant services, not real estate held for sale as a dealer, and not a personal home rented fewer than 15 days)?",
        )
        if has_reportable_rental is False:
            return outcome(
                "not_applicable",
                reason="All rental real estate activities are excluded from Schedule E under the significant-services, real-estate-dealer, or fewer-than-15-days personal home exceptions.",
                evidence=[
                    instruction(
                        "federal.source_documents.i1040se.section_0023",
                        "Generally, rental real estate activity is reported on Schedule E even if it is also a trade or business activity; however, if you provided significant services to the renter, such as maid service, report the rental activity on Schedule C, not on Schedule E.",
                    )
                ],
            )
        services_exception = fact(
            context,
            "rental_provided_significant_services",
            type="boolean",
            label="Did you provide significant services to the renter, such as maid service, for all your rental real estate activities?",
        )
        if not services_exception:
            dealer_exception = fact(
                context,
                "rental_held_for_sale_as_dealer",
                type="boolean",
                label="Did you hold all your rental real estate properties for sale to customers in the ordinary course of your business as a real estate dealer?",
            )
            if not dealer_exception:
                fewer_15_days_exception = fact(
                    context,
                    "rental_home_rented_fewer_than_15_days",
                    type="boolean",
                    label="Did you use the dwelling unit as a home and rent it out for fewer than 15 days during 2025 (with no other rental real estate)?",
                )
                if not fewer_15_days_exception:
                    return outcome(
                        "required",
                        reason="Schedule E is required to report income and expenses from rental real estate.",
                        evidence=[
                            instruction(
                                "federal.source_documents.i1040se.section_0005",
                                "Use Schedule E (Form 1040) to report income or loss from rental real estate, royalties, partnerships, S corporations, estates, trusts, and residual interests in REMICs.",
                            )
                        ],
                    )

    if has_rental and services_exception:
        return outcome(
            "not_applicable",
            reason="Rental real estate activities where significant services are provided to the renter are reported on Schedule C, not Schedule E.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0023",
                    "Generally, rental real estate activity is reported on Schedule E even if it is also a trade or business activity; however, if you provided significant services to the renter, such as maid service, report the rental activity on Schedule C, not on Schedule E.",
                )
            ],
        )

    if has_rental and dealer_exception:
        return outcome(
            "not_applicable",
            reason="Rentals of real estate held for sale to customers in the ordinary course of business as a real estate dealer are reported on Schedule C, not Schedule E.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0023",
                    "Do not use Schedule E to report income and expenses from rentals of real estate you held for sale to customers in the ordinary course of your business as a real estate dealer. Instead, use Schedule C for those rentals.",
                )
            ],
        )

    if has_rental and fewer_15_days_exception:
        return outcome(
            "not_applicable",
            reason="A dwelling unit used as a home and rented out for fewer than 15 days is not reported on Schedule E.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0022",
                    "If you did use the unit as a home and rented the unit out for fewer than 15 days in 2025, do not report the rental income and do not deduct any rental expenses.",
                )
            ],
        )

    if has_royalties and all_royalties_business:
        return outcome(
            "not_applicable",
            reason="Royalty income from business as a self-employed writer, inventor, or artist is reported on Schedule C, not Schedule E.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040se.section_0024",
                    "If you are in business as a self-employed writer, inventor, artist, etc., report your royalty income and expenses on Schedule C, not on Schedule E.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="Schedule E is not applicable because you have no supplemental income or loss to report.",
        evidence=[
            instruction(
                "federal.source_documents.i1040se.section_0005",
                "Use Schedule E (Form 1040) to report income or loss from rental real estate, royalties, partnerships, S corporations, estates, trusts, and residual interests in REMICs.",
            )
        ],
    )
