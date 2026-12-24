@decision_rule(target="va.schedulehci", kind="schedule")
def schedulehci(context):
    consent = instruction(
        "va.source_documents.2025_schedule_hci.section_0001",
        "If you provided consent on your tax return, and would",
    )
    enclose = instruction(
        "va.source_documents.2025_schedule_hci.section_0001",
        "with your individual return.",
    )
    nonresident_vagi = semantic_value(
        context,
        "nonresident_virginia_adjusted_gross_income",
        type="money",
    )
    if nonresident_vagi is not None:
        return outcome(
            "not_applicable",
            reason="Form 763 nonresident filers do not have DMAS/VDSS/VHBE consent and do not use Schedule HCI.",
            evidence=[consent],
        )
    agreed = fact(
        context,
        "authorize_sharing_info_dmas_vdss_vhbe",
        type="boolean",
        label="I/we authorize the sharing of certain information from Form 760 and Schedule HCI with the Dept. of Medical Assistance Services (DMAS), the Dept. of Social Services (VDSS), and the Virginia Health Benefit Exchange (VHBE) to determine eligibility for medical assistance services and/or health coverage as described in the instructions.",
    )
    if agreed:
        return outcome(
            "required",
            reason="Taxpayer consented on the return to share information with DMAS/VDSS/VHBE; enclose Schedule HCI with the return.",
            evidence=[consent, enclose],
        )
    return outcome(
        "not_applicable",
        reason="Taxpayer did not consent on the return to share information with DMAS/VDSS/VHBE.",
        evidence=[consent],
    )
