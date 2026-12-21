@decision_rule(target="ca.form3540", kind="schedule")
def credit_carryover_and_recapture_summary(context):
    credit_recapture_required = fact(
        context,
        "credit_recapture_required",
        type="boolean",
        label="Are you required to report a credit recapture on Part II of form FTB 3540?",
    )
    if credit_recapture_required:
        return outcome(
            "required",
            reason="Form FTB 3540 is required to report credit recapture on Part II.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3540_instructions.section_0002",
                    "However, complete this form if you are required to report a\ncredit recapture on Part II, Credit Recapture.",
                )
            ],
        )

    if credit_recapture_required is not False:
        if (
            fact(context, "credit_recapture_total_claimed_environmental_tax", type="money", label="Environmental tax credit recapture") is not None
            or fact(context, "credit_recapture_total_claimed_farmworker_housing", type="money", label="Farmworker housing credit recapture") is not None
        ):
            return outcome(
                "required",
                reason="Form FTB 3540 is required because Part II credit recapture amounts are populated.",
                evidence=[
                    instruction(
                        "ca.source_documents.2025_3540_instructions.section_0002",
                        "However, complete this form if you are required to report a\ncredit recapture on Part II, Credit Recapture.",
                    )
                ],
            )

    has_carryover = fact(
        context,
        "has_repealed_credit_carryover",
        type="boolean",
        label="Do you have credit carryover available from prior years for repealed credits?",
    )
    if has_carryover is None:
        has_carryover = (
            fact(context, "credit_carryover_available_prior_years_a", type="money", label="Credit carryover available from prior years (row a)") is not None
            or fact(context, "credit_carryover_available_prior_years_b", type="money", label="Credit carryover available from prior years (row b)") is not None
            or fact(context, "credit_carryover_available_prior_years_c", type="money", label="Credit carryover available from prior years (row c)") is not None
            or fact(context, "credit_carryover_available_prior_years_d", type="money", label="Credit carryover available from prior years (row d)") is not None
            or fact(context, "credit_carryover_available_prior_years_e", type="money", label="Credit carryover available from prior years (row e)") is not None
        )
    if not has_carryover:
        return outcome(
            "not_applicable",
            reason="Form FTB 3540 is not applicable because no credit carryovers are available from a prior year and there is no credit recapture to report.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3540_instructions.section_0002",
                    "You may claim these\ncredits only if carryovers are available from a prior year.",
                )
            ],
        )

    only_excluded_credits = fact(
        context,
        "has_only_excluded_carryover_credits",
        type="boolean",
        label="Are your credit carryovers only from Enterprise Zone, LAMBRA, MEA, or Targeted Tax Area?",
    )
    if only_excluded_credits:
        return outcome(
            "not_applicable",
            reason="Form FTB 3540 cannot be used to claim Enterprise Zone, LAMBRA, MEA, or Targeted Tax Area credit carryovers.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3540_instructions.section_0002",
                    "Do not use form FTB 3540 to claim the following carryover credits:",
                )
            ],
        )

    files_schedule_p = fact(
        context,
        "files_schedule_p",
        type="boolean",
        label="Do you file Schedule P (100, 100W, 540, 540NR, or 541), Alternative Minimum Tax and Credit Limitations?",
    )
    if files_schedule_p:
        return outcome(
            "not_applicable",
            reason="You do not need to complete form FTB 3540 if you file Schedule P without Part II credit recapture.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_3540_instructions.section_0002",
                    "You do not need to complete this form if you file Schedule P (100,\n100W, 540, 540NR, or 541), Alternative Minimum Tax and Credit\nLimitations.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Form FTB 3540 is required to figure prior year credit carryover of repealed credits.",
        evidence=[
            instruction(
                "ca.source_documents.2025_3540_instructions.section_0002",
                "Use form FTB 3540, Credit Carryover and Recapture Summary, Part I,\nCredit Carryover, to figure a prior year credit carryover of one or more\nrepealed credits that no longer have separate credit forms.",
            )
        ],
    )
