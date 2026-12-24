@decision_rule(target="ny.formit1121", kind="schedule")
def form_it1121(context):
    is_qualifying_resident = fact(
        context,
        "is_qualifying_resident_for_it1121",
        type="boolean",
        label="Are you a New York State full-year or part-year resident, a New York State resident estate or trust, or a part-year resident trust?",
    )
    if not is_qualifying_resident:
        return outcome(
            "not_applicable",
            reason="Form IT-112.1 is only available to New York State full-year or part-year residents, resident estates or trusts, and part-year resident trusts.",
            evidence=[
                instruction(
                    "ny.source_documents.it112_1_2025_fill_in.section_0001",
                    "New York State full-year or part-year residents, New York State resident estates or trusts, and part-year resident trusts should use this form to claim a credit against the New York State separate tax on lump-sum distributions for any income tax imposed by another state, a political subdivision of that state, the District of Columbia, or a province of Canada on the ordinary income part of a lump-sum distribution derived from a business, trade, profession, or occupation carried on within that other jurisdiction.",
                )
            ],
        )

    claim_credit = election(
        context,
        "claim_resident_credit_lump_sum",
        label="Do you elect to claim the resident credit against New York State separate tax on lump-sum distributions?",
    )
    if not claim_credit:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not elect to claim the resident credit against separate tax on lump-sum distributions.",
            evidence=[
                instruction(
                    "ny.source_documents.it112_1_2025_fill_in.section_0001",
                    "New York State full-year or part-year residents, New York State resident estates or trusts, and part-year resident trusts should use this form to claim a credit against the New York State separate tax on lump-sum distributions for any income tax imposed by another state, a political subdivision of that state, the District of Columbia, or a province of Canada on the ordinary income part of a lump-sum distribution derived from a business, trade, profession, or occupation carried on within that other jurisdiction.",
                )
            ],
        )

    elect_capital_gain_method_only = election(
        context,
        "elect_capital_gain_method_it230",
        label="Do you elect the capital gain method of reporting the lump-sum distribution on Part 2 of Form IT-230 to compute the credit only on the capital gain part?",
    )
    if elect_capital_gain_method_only:
        return outcome(
            "not_applicable",
            reason="To compute the resident credit on the capital gain part under the capital gain method, use Form IT-112-R or Form IT-112-C instead of Form IT-112.1.",
            evidence=[
                instruction(
                    "ny.source_documents.it112_1_2025_fill_in.section_0001",
                    "If you elect the capital gain method of reporting the lump-sum distribution on Part 2 of Form IT-230, Separate Tax on Lump-Sum Distributions, use Form IT-112-R, New York State Resident Credit, or Form IT-112-C, New York State Resident Credit for Taxes Paid to a Province of Canada, to compute the resident credit on the capital gain part.",
                )
            ],
        )

    paid_to_canadian_province = fact(
        context,
        "lump_sum_tax_paid_to_canadian_province",
        type="boolean",
        label="Was the separate tax on lump-sum distributions paid to a province of Canada?",
    )
    if paid_to_canadian_province:
        return outcome(
            "required",
            reason="Form IT-112.1 must be submitted to claim the resident credit for taxes paid to a province of Canada against New York State separate tax on lump-sum distributions.",
            evidence=[
                instruction(
                    "ny.source_documents.it112_1_2025_fill_in.section_0003",
                    "Submit this form, a copy of federal Form 1116, and a copy of federal Form 4972 with Form IT‑201, IT‑203, or IT‑205. Failure to do so will delay any refund to which you may be entitled or, if you owe taxes, could result in late filing penalties.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form IT-112.1 must be submitted to claim the resident credit against New York State separate tax on lump-sum distributions.",
        evidence=[
            instruction(
                "ny.source_documents.it112_1_2025_fill_in.section_0002",
                "Submit this form and a copy of federal Form 4972 with Form IT‑201, IT‑203, or IT‑205. Failure to do so will delay any refund to which you may be entitled or, if you owe taxes, could result in late filing penalties.",
            )
        ],
    )
