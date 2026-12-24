@decision_rule(target="ny.formit3601", kind="schedule")
def form_it_360_1_requirement(context):
    had_city_change = fact(
        context,
        "had_city_resident_status_change",
        type="boolean",
        label="Did you have a New York City or Yonkers change of resident status during the tax year?",
    )

    if had_city_change:
        return outcome(
            "required",
            reason="You had a New York City or Yonkers change of resident status during the tax year.",
            evidence=[
                instruction(
                    "ny.source_documents.it360_1i_2025.section_0002",
                    "If during the\ntax year you had a New York City or Yonkers change of resident\nstatus, you must complete Form\u202fIT\u2011360.1.",
                )
            ],
        )

    return outcome(
        "not_applicable",
        reason="You did not have a New York City or Yonkers change of resident status during the tax year.",
        evidence=[
            instruction(
                "ny.source_documents.it360_1i_2025.section_0002",
                "If during the\ntax year you had a New York City or Yonkers change of resident\nstatus, you must complete Form\u202fIT\u2011360.1.",
            )
        ],
    )
