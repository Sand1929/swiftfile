@decision_rule(target="ma.schedule62wh", kind="schedule")
def schedule_62_wh_requirement(context):
    part1 = instruction(
        "ma.source_documents.2025_schedule_62_wh_instructions.section_0001",
        "If you received a Form 1099 showing Massachusetts income tax withheld",
    )
    part2 = instruction(
        "ma.source_documents.2025_schedule_62_wh_instructions.section_0002",
        "If you received a W-2G, 2G, or Massachusetts K-1 showing Massachusetts\nincome tax withheld",
    )
    part3 = instruction(
        "ma.source_documents.2025_schedule_62_wh_instructions.section_0003",
        "If you received a Form NRW showing Massachusetts income tax withheld",
    )

    w1099_1 = fact(
        context,
        "withholding_1099_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    w1099_2 = fact(
        context,
        "withholding_1099_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    w1099_3 = fact(
        context,
        "withholding_1099_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    w1099_4 = fact(
        context,
        "withholding_1099_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    has_1099 = (
        (w1099_1 is not None and w1099_1 > dollars(0))
        or (w1099_2 is not None and w1099_2 > dollars(0))
        or (w1099_3 is not None and w1099_3 > dollars(0))
        or (w1099_4 is not None and w1099_4 > dollars(0))
    )
    if has_1099:
        return outcome(
            "required",
            reason="Massachusetts tax withheld was reported on a Form 1099, LOA, or PWH-WA.",
            evidence=[part1],
        )

    wg_1 = fact(
        context,
        "withholding_w2g_k1_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wg_2 = fact(
        context,
        "withholding_w2g_k1_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wg_3 = fact(
        context,
        "withholding_w2g_k1_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wg_4 = fact(
        context,
        "withholding_w2g_k1_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    has_wg = (
        (wg_1 is not None and wg_1 > dollars(0))
        or (wg_2 is not None and wg_2 > dollars(0))
        or (wg_3 is not None and wg_3 > dollars(0))
        or (wg_4 is not None and wg_4 > dollars(0))
    )
    if has_wg:
        return outcome(
            "required",
            reason="Massachusetts tax withheld was reported on a W-2G, 2G, or Massachusetts K-1.",
            evidence=[part2],
        )

    wn_1 = fact(
        context,
        "withholding_nrw_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wn_2 = fact(
        context,
        "withholding_nrw_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wn_3 = fact(
        context,
        "withholding_nrw_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wn_4 = fact(
        context,
        "withholding_nrw_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    has_nrw = (
        (wn_1 is not None and wn_1 > dollars(0))
        or (wn_2 is not None and wn_2 > dollars(0))
        or (wn_3 is not None and wn_3 > dollars(0))
        or (wn_4 is not None and wn_4 > dollars(0))
    )
    if has_nrw:
        return outcome(
            "required",
            reason="Massachusetts tax withheld was reported on a Form NRW.",
            evidence=[part3],
        )

    wc_1 = fact(
        context,
        "withholding_continuation_tax_withheld_1",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_2 = fact(
        context,
        "withholding_continuation_tax_withheld_2",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_3 = fact(
        context,
        "withholding_continuation_tax_withheld_3",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_4 = fact(
        context,
        "withholding_continuation_tax_withheld_4",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_5 = fact(
        context,
        "withholding_continuation_tax_withheld_5",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_6 = fact(
        context,
        "withholding_continuation_tax_withheld_6",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_7 = fact(
        context,
        "withholding_continuation_tax_withheld_7",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_8 = fact(
        context,
        "withholding_continuation_tax_withheld_8",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_9 = fact(
        context,
        "withholding_continuation_tax_withheld_9",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_10 = fact(
        context,
        "withholding_continuation_tax_withheld_10",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_11 = fact(
        context,
        "withholding_continuation_tax_withheld_11",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_12 = fact(
        context,
        "withholding_continuation_tax_withheld_12",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_13 = fact(
        context,
        "withholding_continuation_tax_withheld_13",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    wc_14 = fact(
        context,
        "withholding_continuation_tax_withheld_14",
        type="money",
        label="Massachusetts personal income tax withheld",
    )
    has_continuation = (
        (wc_1 is not None and wc_1 > dollars(0))
        or (wc_2 is not None and wc_2 > dollars(0))
        or (wc_3 is not None and wc_3 > dollars(0))
        or (wc_4 is not None and wc_4 > dollars(0))
        or (wc_5 is not None and wc_5 > dollars(0))
        or (wc_6 is not None and wc_6 > dollars(0))
        or (wc_7 is not None and wc_7 > dollars(0))
        or (wc_8 is not None and wc_8 > dollars(0))
        or (wc_9 is not None and wc_9 > dollars(0))
        or (wc_10 is not None and wc_10 > dollars(0))
        or (wc_11 is not None and wc_11 > dollars(0))
        or (wc_12 is not None and wc_12 > dollars(0))
        or (wc_13 is not None and wc_13 > dollars(0))
        or (wc_14 is not None and wc_14 > dollars(0))
    )
    if has_continuation:
        return outcome(
            "required",
            reason="Massachusetts tax withheld was reported on the Schedule 62-WH continuation sheet.",
            evidence=[part1, part2, part3],
        )

    return outcome(
        "not_applicable",
        reason="No Massachusetts tax withheld was reported on a Form 1099, LOA, PWH-WA, W-2G, 2G, Massachusetts K-1, or NRW.",
        evidence=[part1, part2, part3],
    )
