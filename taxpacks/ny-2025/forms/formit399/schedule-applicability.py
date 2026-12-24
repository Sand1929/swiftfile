@decision_rule(target="ny.formit399", kind="schedule")
def formit399(context):
    depreciation_solely_from_passthrough = fact(
        context,
        "depreciation_solely_from_passthrough",
        type="boolean",
        label="Are your New York depreciation adjustments solely from your share as a partner, beneficiary, or S corporation shareholder?",
    )
    if depreciation_solely_from_passthrough:
        return outcome(
            "not_applicable",
            reason="Form IT-399 is completed only by the partnership or estate/trust, not by individual partners, beneficiaries, or S corporation shareholders.",
            evidence=[
                instruction(
                    "ny.source_documents.it399_2025_fill_in.section_0001",
                    "Form IT-399 should be completed only by the partnership, and not by each individual partner. This treatment is the same for a beneficiary of an estate or trust that is on a fiscal-year basis.",
                )
            ],
        )

    disposed_of_it399_property = fact(
        context,
        "disposed_of_it399_property",
        type="boolean",
        label="Did you dispose of property (except IRC section 280F property) placed in service inside or outside New York State after December 31, 1980, but before January 1, 1985, or outside New York State after December 31, 1984, but before January 1, 1994?",
    )
    if disposed_of_it399_property:
        return outcome(
            "required",
            reason="You must complete Form IT-399 Part 2 to adjust New York State income for the disposition of eligible property.",
            evidence=[
                instruction(
                    "ny.source_documents.it399_2025_fill_in.section_0004",
                    "If you dispose of property (except for IRC\u202fsection 280F property) that you placed in service inside or outside New York State after December 31, 1980, but before January\u202f1, 1985, or property placed in service outside New York State after December 31, 1984, but before January 1, 1994, you must adjust your New\u202fYork State income by the difference between the total New York depreciation deduction and the total federal ACRS deduction claimed on that property.",
                )
            ],
        )

    has_acrs_property_1981_1984 = fact(
        context,
        "has_acrs_property_1981_1984",
        type="boolean",
        label="Did you claim ACRS depreciation on your federal return for property placed in service inside or outside New York State during tax years 1981 through 1984 (other than IRC section 280F property)?",
    )
    if has_acrs_property_1981_1984:
        return outcome(
            "required",
            reason="You must compute your New York depreciation on Form IT-399 for property placed in service during tax years 1981 through 1984.",
            evidence=[
                instruction(
                    "ny.source_documents.it399_2025_fill_in.section_0001",
                    "You must compute your New York depreciation by using one of the methods provided for in IRC section 167 as it was in effect on December 31, 1980 (for example, straight line or declining balance). You may take the deduction for New York depreciation until the property is fully depreciated or disposed of.",
                )
            ],
        )

    has_acrs_property_outside_ny_1985_1993 = fact(
        context,
        "has_acrs_property_outside_ny_1985_1993",
        type="boolean",
        label="Did you claim ACRS depreciation on your federal return for property placed in service outside New York State during tax years 1985 through 1993 (other than IRC section 280F property)?",
    )
    if has_acrs_property_outside_ny_1985_1993:
        elect_irc_167_depreciation = election(
            context,
            "elect_irc_167_depreciation",
            label="Do you elect to continue using IRC section 167 depreciation for property placed in service outside New York State in tax years 1985 through 1993?",
        )
        if elect_irc_167_depreciation:
            return outcome(
                "required",
                reason="You elected to continue using IRC section 167 depreciation for property placed in service outside New York State between 1985 and 1993, so Form IT-399 is required.",
                evidence=[
                    instruction(
                        "ny.source_documents.it399_2025_fill_in.section_0001",
                        "If you claimed ACRS depreciation on your federal return for property placed in service during tax years 1981 through 1984 and fiscal tax years beginning in 1984 (for other than IRC section\u202f280F property), or on property placed in service outside New York State during tax years 1985 through 1993 and fiscal tax years beginning in 1993 (for other than IRC section\u202f280F property), and you elect to continue using IRC section\u202f167 depreciation, complete Part 1.",
                    )
                ],
            )
        else:
            return outcome(
                "not_applicable",
                reason="You chose to switch to IRC section 168 depreciation, so New York depreciation addition and subtraction adjustments are not required.",
                evidence=[
                    instruction(
                        "ny.source_documents.it399_2025_fill_in.section_0001",
                        "A taxpayer choosing to switch to the IRC\u202fsection 168 depreciation deduction is no longer required to make the New York depreciation addition and subtraction adjustments.",
                    )
                ],
            )

    return outcome(
        "not_applicable",
        reason="You do not have property subject to New York ACRS depreciation adjustments or year-of-disposition adjustments.",
        evidence=[
            instruction(
                "ny.source_documents.it399_2025_fill_in.section_0001",
                "Use this form to compute your New York adjustments for New York depreciation and federal accelerated cost recovery system (ACRS) depreciation for property placed in service inside or outside New\u202fYork State in tax years beginning after December 31, 1980, but before January 1, 1985, and if you elect to continue using Internal Revenue Code (IRC) section\u202f167 depreciation for property placed in service outside New York State in tax years beginning after December 31, 1984, but before January 1, 1994.",
            )
        ],
    )
