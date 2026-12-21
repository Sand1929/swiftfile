@decision_rule(target="ca.form5870a", kind="schedule")
def form5870a_decision(context):
    has_distribution = fact(
        context,
        "has_trust_accumulation_distribution",
        type="boolean",
        label="Did you receive an accumulation distribution made by a foreign trust or certain domestic trusts in the current year?",
    )
    if not has_distribution:
        return outcome(
            "not_applicable",
            reason="Taxpayer did not receive an accumulation distribution from a foreign trust or domestic trust.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_5870a_instructions.section_0004",
                    "Use form FTB 5870A to ﬁgure the additional tax under IRC Section 667 or R&TC Sections 17745(b) and (d) on an accumulation distribution made by a foreign trust and certain domestic trusts in the current year.",
                )
            ],
        )

    noncontingent_no_sched_j = fact(
        context,
        "noncontingent_beneficiary_no_schedule_j",
        type="boolean",
        label="Were you a non-contingent beneficiary who received an accumulation distribution without Schedule J (541) because the trust did not file Form 541 or pay California tax?",
    )
    if noncontingent_no_sched_j:
        return outcome(
            "not_applicable",
            reason="Non-contingent beneficiaries who did not receive Schedule J (541) because the trust did not file Form 541 or pay California tax do not use form FTB 5870A.",
            evidence=[
                instruction(
                    "ca.source_documents.2025_5870a_instructions.section_0004",
                    "Do not use form FTB 5870A if you were a non-contingent beneﬁciary and you received an accumulation distribution, but you did not receive Schedule J (541) because the trust did not ﬁle Form 541 or pay the required California tax due.",
                )
            ],
        )

    return outcome(
        "required",
        reason="Taxpayer received an accumulation distribution from a trust subject to tax computation on form FTB 5870A.",
        evidence=[
            instruction(
                "ca.source_documents.2025_5870a_instructions.section_0004",
                "Use form FTB 5870A to ﬁgure the additional tax under IRC Section 667 or R&TC Sections 17745(b) and (d) on an accumulation distribution made by a foreign trust and certain domestic trusts in the current year.",
            )
        ],
    )
