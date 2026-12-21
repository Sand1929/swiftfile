@decision_rule(target="ca.form568", kind="filing")
def form_568_filing_requirement(context):
    if fact(
        context,
        "llc_taxed_as_corporation",
        type="boolean",
        label="Did the LLC elect to be taxed as a corporation for federal tax purposes (or is it an SMLLC treated as a corporation prior to January 1, 1997 without electing otherwise)?",
    ):
        return outcome(
            "not_required",
            reason="The LLC elected to be taxed as a corporation for federal tax purposes or is a pre-1997 corporate-treated SMLLC that did not elect to change that California tax treatment.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0009",
                    "The LLC elected to be taxed as a corporation for federal tax purposes.",
                ),
                instruction(
                    "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0009",
                    "The LLC is a single member limited liability company (SMLLC) that was treated as an association taxable as a corporation prior to January 1, 1997, for California tax purposes, and did not elect to change that tax treatment in the current taxable year.",
                ),
            ],
        )

    if fact(
        context,
        "llc_ptp_treated_as_corporation_irc_7704",
        type="boolean",
        label="Is the LLC a publicly traded partnership treated as a corporation under IRC Section 7704?",
    ):
        return outcome(
            "not_required",
            reason="The LLC is a publicly traded partnership treated as a corporation under IRC Section 7704 and must file Form 100 instead of Form 568.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0009",
                    "Certain publicly traded partnerships treated as corporations under IRC Section 7704 must ﬁle Form 100.",
                ),
            ],
        )

    has_ca_nexus = (
        fact(
            context,
            "llc_doing_business_in_california",
            type="boolean",
            label="Is the LLC doing business in California?",
        )
        or fact(
            context,
            "llc_articles_accepted_by_sos",
            type="boolean",
            label="Does the LLC have articles of organization accepted by the California Secretary of State (SOS)?",
        )
        or fact(
            context,
            "llc_certificate_of_registration_issued",
            type="boolean",
            label="Does the LLC have a certificate of registration issued by the California Secretary of State (SOS)?",
        )
    )

    if not has_ca_nexus:
        return outcome(
            "not_required",
            reason="The LLC is not doing business in California, is not organized in California, and is not registered with the California SOS.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                    "Form 568 must be ﬁled by every LLC that is not taxable as a corporation if any of the following apply:",
                ),
                instruction(
                    "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0009",
                    "Nonregistered foreign (i.e., not organized in California) LLCs (excluding disregarded entities/single member LLCs) that are not doing business, but are deriving income from California or ﬁling to report an election on behalf of a California resident, ﬁle Form 565 instead of Form 568.",
                ),
                instruction(
                    "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0009",
                    "A single-member, nonregistered foreign (i.e., not organized in California) LLC classiﬁed as disregarded which is not doing business in California, need not ﬁle Form 565 or Form 568.",
                ),
            ],
        )

    if not fact(
        context,
        "llc_doing_business_in_california",
        type="boolean",
        label="Is the LLC doing business in California?",
    ):
        if fact(
            context,
            "llc_exempt_final_return_cancellation",
            type="boolean",
            label="Did the LLC file a timely final Form 568 for the preceding taxable year and cancel with the SOS within 12 months (R&TC Section 17947)?",
        ):
            return outcome(
                "not_required",
                reason="LLC qualifies for the R&TC Section 17947 final-return cancellation exemption and is not doing business in California.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                        "Form 568 must be ﬁled by every LLC that is not taxable as a corporation if any of the following apply:",
                    )
                ],
            )

    if fact(
        context,
        "llc_tax_year_15_days_or_less",
        type="boolean",
        label="Is the LLC's 2025 taxable year 15 days or less?",
    ):
        if not fact(
            context,
            "llc_conducted_business_in_ca_during_15_day_period",
            type="boolean",
            label="Did the LLC conduct business in California during that 15-day period?",
        ):
            return outcome(
                "not_required",
                reason="The LLC's taxable year is 15 days or less and the LLC did not conduct business in California during that 15-day period.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                        "An LLC is not required to ﬁle a tax return and is not subject to the annual tax and LLC fee if both the following are true:",
                    ),
                    instruction(
                        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                        "The LLC’s taxable year is 15 days or less.",
                    ),
                    instruction(
                        "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                        "The LLC did not conduct business in the state during the 15 day period.",
                    ),
                ],
            )

    return outcome(
        "must_file",
        reason="The LLC is doing business in California, organized in California, or registered with the California SOS, is not taxable as a corporation, and does not qualify for the 15-day filing exception.",
        evidence=[
            instruction(
                "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                "Form 568 must be ﬁled by every LLC that is not taxable as a corporation if any of the following apply:",
            ),
            instruction(
                "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                "The LLC is doing business in California.",
            ),
            instruction(
                "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                "The LLC is organized in California.",
            ),
            instruction(
                "ca.source_documents.2025_limited_liability_company_tax_booklet_california_forms_instructions_568_ftb_ca_gov.section_0007",
                "The LLC is organized in another state or foreign country, but registered with the California SOS.",
            ),
        ],
    )
