@decision_rule(target="ny.formit1099r", kind="schedule")
def form_it_1099_r(context):
    received_1099_r_withholding = fact(
        context,
        "received_1099_r_withholding",
        type="boolean",
        label="Did you receive 1099-R statements that show New York State, New York City, or Yonkers withholding?",
    )
    if received_1099_r_withholding:
        return outcome(
            "required",
            reason="You must complete Form IT-1099-R because you received 1099-R statements that show New York State, New York City, or Yonkers withholding.",
            evidence=[
                instruction(
                    "ny.source_documents.it1099r_2025_fill_in.section_0003",
                    "You must complete Form IT-1099-R if you:\n• are required to file a New York State income tax return, and\n• received 1099-R statements that show New York State, New York\nCity, or Yonkers withholding.",
                )
            ],
        )
    return outcome(
        "not_applicable",
        reason="Form IT-1099-R is not applicable because you did not receive 1099-R statements that show New York State, New York City, or Yonkers withholding.",
        evidence=[
            instruction(
                "ny.source_documents.it1099r_2025_fill_in.section_0003",
                "You must complete Form IT-1099-R if you:\n• are required to file a New York State income tax return, and\n• received 1099-R statements that show New York State, New York\nCity, or Yonkers withholding.",
            )
        ],
    )
