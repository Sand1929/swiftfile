@decision_rule(target="ny.formit6sny", kind="schedule")
def form_it_6_sny(context):
    has_startup_ny_mctd_earnings = fact(
        context,
        "has_startup_ny_mctd_earnings",
        type="boolean",
        label="Do you have net earnings from self-employment attributable to an approved START-UP NY business located within the MCTD?",
    )

    if not has_startup_ny_mctd_earnings:
        return outcome(
            "not_applicable",
            reason="Taxpayer does not have net earnings from self-employment attributable to an approved START-UP NY business located within the MCTD.",
            evidence=[
                instruction(
                    "ny.source_documents.it6sny_2025_fill_in.section_0001",
                    "Self-employed individuals (including partners) do not pay MCTMT on net earnings from self-employment attributable to an approved START-UP NY business located within the MCTD for up to 10 consecutive years.",
                )
            ],
        )

    startup_ny_business_suspended = fact(
        context,
        "startup_ny_business_suspended",
        type="boolean",
        label="Was your business suspended from the START-UP NY program during the tax year?",
    )

    if startup_ny_business_suspended:
        return outcome(
            "not_applicable",
            reason="Taxpayer is not eligible for START-UP NY tax benefits because the business was suspended from the START-UP NY program.",
            evidence=[
                instruction(
                    "ny.source_documents.it6sny_2025_fill_in.section_0001",
                    "You are not eligible for any START-UP NY tax benefits during any tax years that your business is suspended from the START-UP NY program.",
                )
            ],
        )

    earnings_zone_1 = fact(
        context,
        "net_earnings_subject_to_mctmt_zone_1",
        type="money",
        label="1 Net earnings subject to MCTMT in Zone 1 (see instructions)",
    )
    earnings_zone_2 = fact(
        context,
        "net_earnings_subject_to_mctmt_zone_2",
        type="money",
        label="6 Net earnings subject to MCTMT in Zone 2 (see instructions)",
    )

    mctmt_threshold_citation = instruction(
        "ny.source_documents.it6sny_2025_fill_in.section_0001",
        "You must still report annual MCTMT information if your total net earnings from self-employment allocated to Zone 1 or Zone 2 (both inside and outside the tax-free NY area) exceed $50,000 for the tax year.",
    )
    threshold = dollars(50000)

    zone_1_exceeds = earnings_zone_1 is not None and earnings_zone_1 > threshold
    zone_2_exceeds = earnings_zone_2 is not None and earnings_zone_2 > threshold

    if zone_1_exceeds or zone_2_exceeds:
        return outcome(
            "required",
            reason="Taxpayer has net earnings from an approved START-UP NY business in the MCTD and total net earnings allocated to Zone 1 or Zone 2 exceed $50,000.",
            evidence=[
                instruction(
                    "ny.source_documents.it6sny_2025_fill_in.section_0001",
                    "Self-employed individuals (including partners) do not pay MCTMT on net earnings from self-employment attributable to an approved START-UP NY business located within the MCTD for up to 10 consecutive years.",
                ),
                mctmt_threshold_citation,
            ],
        )

    return outcome(
        "not_applicable",
        reason="Total net earnings from self-employment allocated to Zone 1 or Zone 2 do not exceed $50,000.",
        evidence=[mctmt_threshold_citation],
    )
