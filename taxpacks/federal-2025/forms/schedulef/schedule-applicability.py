@decision_rule(target="federal.schedulef", kind="schedule")
def schedule_f_requirement(context):
    general = instruction(
        "federal.source_documents.i1040sf.section_0005",
        "Use Schedule F (Form 1040) to report farm income and expenses.",
    )

    had_farming = fact(
        context,
        "had_farming_business_income_or_expenses",
        type="boolean",
        label="Did you have any income or expenses from a farming business during 2025 (for example, raising livestock, crops, or produce, or receiving farm program payments or crop insurance)?",
    )
    if not had_farming:
        return outcome(
            "not_applicable",
            reason="No farming business income or expenses in 2025.",
            evidence=[general],
        )

    only_elsewhere = fact(
        context,
        "farm_activity_only_reported_elsewhere",
        type="boolean",
        label="Is your only farm-related activity one reported on Schedule C or Form 4797 instead of Schedule F (agricultural services as your principal business, pet breeding, farm management for a fee, or sales of livestock held for draft, breeding, or dairy purposes)?",
    )
    if only_elsewhere:
        return outcome(
            "not_applicable",
            reason="The only activity is reported on Schedule C or Form 4797, not Schedule F.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sf.section_0006",
                    "Also, use this form to report sales of livestock held for draft, breeding, sport, or dairy purposes.",
                )
            ],
        )

    only_crop_share_rent = fact(
        context,
        "only_crop_share_rent_without_material_participation",
        type="boolean",
        label="Is your only farm income rent based on crop or livestock shares produced by a tenant, with no material participation by you in managing or operating the farm?",
    )
    if only_crop_share_rent:
        return outcome(
            "not_applicable",
            reason="Crop- or livestock-share rent without material participation is reported on Form 4835, not Schedule F.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sf.section_0006",
                    "Form 4835 to report rental income based on crop or livestock shares produced by a tenant if you didn’t materially participate in the management or operation of a farm.",
                )
            ],
        )

    spouse_partnership = fact(
        context,
        "spouse_joint_farm_filed_as_partnership_form_1065",
        type="boolean",
        label="Do you and your spouse jointly own and operate the farm and report it as a partnership on Form 1065 (rather than each filing Schedule F as a qualified joint venture)?",
    )
    if spouse_partnership:
        return outcome(
            "not_applicable",
            reason="The spouse-owned farm is reported on a partnership return (Form 1065) rather than on Schedule F.",
            evidence=[
                instruction(
                    "federal.source_documents.i1040sf.section_0007",
                    "you can file Form 1065 and be treated as a partnership, or you each can file Schedule F (Form 1040) as a qualified joint venture.",
                )
            ],
        )

    return outcome(
        "required",
        reason="You had farming business income or expenses that must be reported on Schedule F.",
        evidence=[general],
    )
