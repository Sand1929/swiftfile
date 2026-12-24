@field_rule(target="federal.source_documents.f1040sd.page_1.field_1", type="text", mode="copied")
def name_shown_on_return(context):
    name = fact(context, "taxpayer_name", type="text", label="Name(s) shown on return")
    evidence = embedded("Name(s) shown on return")
    if name is None:
        return no_value(evidence=[evidence])
    return value(name, evidence=[evidence])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_2", type="text", mode="copied")
def your_social_security_number(context):
    ssn = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    evidence = embedded("Your social security number")
    if ssn is None:
        return no_value(evidence=[evidence])
    return value(ssn, evidence=[evidence])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_3", type="choice", mode="choice")
def disposed_qof_investment_yes(context):
    selected = choice(
        context,
        "disposed_investment_in_qualified_opportunity_fund",
        label="Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    evidence = embedded("Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?")
    if selected is None:
        return no_value(evidence=[evidence])
    return value(selected, evidence=[evidence])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_4", type="choice", mode="choice")
def disposed_qof_investment_no(context):
    selected = choice(
        context,
        "disposed_investment_in_qualified_opportunity_fund",
        label="Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?",
        options={"no": "No", "yes": "Yes"},
    )
    evidence = embedded("Did you dispose of any investment(s) in a qualified opportunity fund during the tax year?")
    if selected is None:
        return no_value(evidence=[evidence])
    return value(selected, evidence=[evidence])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_5', type='money', mode='user_entry')
def line_1a_short_term_basis_reported_proceeds(context):
    amount = fact(context, 'short_term_totals_basis_reported_proceeds', type='money', label='Short-term basis-reported proceeds (no adjustments)', description='Total proceeds from short-term transactions reported on Form 1099-B or Form 1099-DA where basis was reported to the IRS and no adjustments are needed. Leave blank if you report all these transactions on Form 8949.')
    evidence = [embedded('Totals for all short-term transactions reported on'), instruction('federal.source_documents.i1040sd.section_0054', 'You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:')]
    if amount is None:
        return no_value(evidence=[embedded('Totals for all short-term transactions reported on'), instruction('federal.source_documents.i1040sd.section_0054', 'You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:')])
    return value(amount, evidence=[embedded('Totals for all short-term transactions reported on'), instruction('federal.source_documents.i1040sd.section_0054', 'You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:')])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_6', type='money', mode='user_entry')
def line_1a_short_term_basis_reported_cost(context):
    amount = fact(context, 'short_term_totals_basis_reported_cost_basis', type='money', label='Short-term basis-reported cost (no adjustments)', description='Total cost or other basis for short-term transactions reported on Form 1099-B or Form 1099-DA where basis was reported to the IRS and no adjustments are needed.')
    evidence = [embedded('Totals for all short-term transactions reported on'), instruction('federal.source_documents.i1040sd.section_0054', 'You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:')]
    if amount is None:
        return no_value(evidence=[embedded('Totals for all short-term transactions reported on'), instruction('federal.source_documents.i1040sd.section_0054', 'You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:')])
    return value(amount, evidence=[embedded('Totals for all short-term transactions reported on'), instruction('federal.source_documents.i1040sd.section_0054', 'You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:')])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_7', type='money', mode='informational')
def line_1a_adjustments_not_used(context):
    return no_value(evidence=[embedded('leave this line blank and go to line 1b')])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_8', type='money', mode='calculated', provides='short_term_totals_basis_reported_gain_or_loss')
def line_1a_short_term_basis_reported_gain_or_loss(context):
    proceeds = field(context, 'federal.source_documents.f1040sd.page_1.field_5', type='money')
    cost = field(context, 'federal.source_documents.f1040sd.page_1.field_6', type='money')
    evidence = [embedded('Subtract column (e)'), instruction('federal.source_documents.i1040sd.section_0054', 'Subtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Enter the gain or loss in\ncolumn (h).')]
    if proceeds is None and cost is None:
        return no_value(evidence=[embedded('Subtract column (e)'), instruction('federal.source_documents.i1040sd.section_0054', 'Subtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Enter the gain or loss in\ncolumn (h).')])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c, evidence=[embedded('Subtract column (e)'), instruction('federal.source_documents.i1040sd.section_0054', 'Subtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Enter the gain or loss in\ncolumn (h).')])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_9', type='money', mode='calculated', provides='short_term_totals_box_a_or_g_proceeds')
def line_1b_box_a_or_g_proceeds(context):
    ev = embedded('with Box A or Box G checked')
    st_p = semantic_value(context, 'short_term_total_proceeds_sales_price', type='money')
    st_c = semantic_value(context, 'short_term_total_cost_or_other_basis', type='money')
    st_a = semantic_value(context, 'short_term_total_adjustment_amount', type='money')
    direct_p = fact(context, 'form8949_box_a_or_g_proceeds', type='money', label='Additional Form 8949 Part I (Box A or G) total proceeds')
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, 'short_term_applicable_box', label='Box checked on Form 8949, Part I', options={'A': 'Box A', 'B': 'Box B', 'C': 'Box C', 'G': 'Box G', 'H': 'Box H', 'I': 'Box I'})
        if (box in ('A', 'G') or box is None) and st_p is not None:
            from_8949 = st_p
    if from_8949 is None and direct_p is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_p if direct_p is not None else dollars(0)), evidence=[ev])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_10', type='money', mode='calculated', provides='short_term_totals_box_a_or_g_cost_basis')
def line_1b_box_a_or_g_cost_basis(context):
    ev = embedded('with Box A or Box G checked')
    st_p = semantic_value(context, 'short_term_total_proceeds_sales_price', type='money')
    st_c = semantic_value(context, 'short_term_total_cost_or_other_basis', type='money')
    st_a = semantic_value(context, 'short_term_total_adjustment_amount', type='money')
    direct_c = fact(context, 'form8949_box_a_or_g_cost_basis', type='money', label='Additional Form 8949 Part I (Box A or G) total cost or other basis')
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, 'short_term_applicable_box', label='Box checked on Form 8949, Part I', options={'A': 'Box A', 'B': 'Box B', 'C': 'Box C', 'G': 'Box G', 'H': 'Box H', 'I': 'Box I'})
        if (box in ('A', 'G') or box is None) and st_c is not None:
            from_8949 = st_c
    if from_8949 is None and direct_c is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_c if direct_c is not None else dollars(0)), evidence=[ev])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_11', type='money', mode='calculated', provides='short_term_totals_box_a_or_g_adjustments')
def line_1b_box_a_or_g_adjustments(context):
    ev = embedded('with Box A or Box G checked')
    st_p = semantic_value(context, 'short_term_total_proceeds_sales_price', type='money')
    st_c = semantic_value(context, 'short_term_total_cost_or_other_basis', type='money')
    st_a = semantic_value(context, 'short_term_total_adjustment_amount', type='money')
    direct_a = fact(context, 'form8949_box_a_or_g_adjustments', type='money', label='Additional Form 8949 Part I (Box A or G) total adjustments')
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, 'short_term_applicable_box', label='Box checked on Form 8949, Part I', options={'A': 'Box A', 'B': 'Box B', 'C': 'Box C', 'G': 'Box G', 'H': 'Box H', 'I': 'Box I'})
        if (box in ('A', 'G') or box is None) and st_a is not None:
            from_8949 = st_a
    if from_8949 is None and direct_a is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_a if direct_a is not None else dollars(0)), evidence=[ev])

@field_rule(target='federal.source_documents.f1040sd.page_1.field_12', type='money', mode='calculated', provides='short_term_totals_box_a_or_g_gain_or_loss')
def line_1b_box_a_or_g_gain_or_loss(context):
    proceeds = field(context, 'federal.source_documents.f1040sd.page_1.field_9', type='money')
    cost = field(context, 'federal.source_documents.f1040sd.page_1.field_10', type='money')
    adj_raw = field(context, 'federal.source_documents.f1040sd.page_1.field_11', type='money')
    adjustments = field(context, 'federal.source_documents.f1040sd.page_1.field_11', type='money', blank='zero')
    evidence = [embedded('combine the result'), instruction('federal.source_documents.i1040sd.section_0055', 'First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).')]
    if proceeds is None and cost is None and adj_raw is None:
        return no_value(evidence=[embedded('combine the result'), instruction('federal.source_documents.i1040sd.section_0055', 'First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).')])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c + adjustments, evidence=[embedded('combine the result'), instruction('federal.source_documents.i1040sd.section_0055', 'First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).')])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_13", type="money", mode="calculated", provides="short_term_totals_box_b_or_h_proceeds")
def line_2_box_b_or_h_proceeds(context):
    ev = embedded("with Box B or Box H checked")
    st_p = semantic_value(context, "short_term_total_proceeds_sales_price", type="money")
    st_c = semantic_value(context, "short_term_total_cost_or_other_basis", type="money")
    st_a = semantic_value(context, "short_term_total_adjustment_amount", type="money")
    direct_p = fact(context, "form8949_box_b_or_h_proceeds", type="money", label="Additional Form 8949 Part I (Box B or H) total proceeds")
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "short_term_applicable_box", label="Box checked on Form 8949, Part I", options={"A": "Box A", "B": "Box B", "C": "Box C", "G": "Box G", "H": "Box H", "I": "Box I"})
        if box in ("B", "H") and st_p is not None:
            from_8949 = st_p
    if from_8949 is None and direct_p is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_p if direct_p is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_14", type="money", mode="calculated", provides="short_term_totals_box_b_or_h_cost_basis")
def line_2_box_b_or_h_cost_basis(context):
    ev = embedded("with Box B or Box H checked")
    st_p = semantic_value(context, "short_term_total_proceeds_sales_price", type="money")
    st_c = semantic_value(context, "short_term_total_cost_or_other_basis", type="money")
    st_a = semantic_value(context, "short_term_total_adjustment_amount", type="money")
    direct_c = fact(context, "form8949_box_b_or_h_cost_basis", type="money", label="Additional Form 8949 Part I (Box B or H) total cost or other basis")
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "short_term_applicable_box", label="Box checked on Form 8949, Part I", options={"A": "Box A", "B": "Box B", "C": "Box C", "G": "Box G", "H": "Box H", "I": "Box I"})
        if box in ("B", "H") and st_c is not None:
            from_8949 = st_c
    if from_8949 is None and direct_c is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_c if direct_c is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_15", type="money", mode="calculated", provides="short_term_totals_box_b_or_h_adjustments")
def line_2_box_b_or_h_adjustments(context):
    ev = embedded("with Box B or Box H checked")
    st_p = semantic_value(context, "short_term_total_proceeds_sales_price", type="money")
    st_c = semantic_value(context, "short_term_total_cost_or_other_basis", type="money")
    st_a = semantic_value(context, "short_term_total_adjustment_amount", type="money")
    direct_a = fact(context, "form8949_box_b_or_h_adjustments", type="money", label="Additional Form 8949 Part I (Box B or H) total adjustments")
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "short_term_applicable_box", label="Box checked on Form 8949, Part I", options={"A": "Box A", "B": "Box B", "C": "Box C", "G": "Box G", "H": "Box H", "I": "Box I"})
        if box in ("B", "H") and st_a is not None:
            from_8949 = st_a
    if from_8949 is None and direct_a is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_a if direct_a is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_16", type="money", mode="calculated", provides="short_term_totals_box_b_or_h_gain_or_loss")
def line_2_box_b_or_h_gain_or_loss(context):
    proceeds = field(context, "federal.source_documents.f1040sd.page_1.field_13", type="money")
    cost = field(context, "federal.source_documents.f1040sd.page_1.field_14", type="money")
    adj_raw = field(context, "federal.source_documents.f1040sd.page_1.field_15", type="money")
    adjustments = field(context, "federal.source_documents.f1040sd.page_1.field_15", type="money", blank="zero")
    ev1 = embedded("combine the result")
    ev2 = instruction("federal.source_documents.i1040sd.section_0055", "First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).")
    if proceeds is None and cost is None and adj_raw is None:
        return no_value(evidence=[ev1, ev2])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c + adjustments, evidence=[ev1, ev2])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_17", type="money", mode="calculated", provides="short_term_totals_box_c_or_i_proceeds")
def line_3_box_c_or_i_proceeds(context):
    ev = embedded("with Box C or Box I checked")
    st_p = semantic_value(context, "short_term_total_proceeds_sales_price", type="money")
    st_c = semantic_value(context, "short_term_total_cost_or_other_basis", type="money")
    st_a = semantic_value(context, "short_term_total_adjustment_amount", type="money")
    direct_p = fact(context, "form8949_box_c_or_i_proceeds", type="money", label="Additional Form 8949 Part I (Box C or I) total proceeds")
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "short_term_applicable_box", label="Box checked on Form 8949, Part I", options={"A": "Box A", "B": "Box B", "C": "Box C", "G": "Box G", "H": "Box H", "I": "Box I"})
        if box in ("C", "I") and st_p is not None:
            from_8949 = st_p
    if from_8949 is None and direct_p is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_p if direct_p is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_18", type="money", mode="calculated", provides="short_term_totals_box_c_or_i_cost_basis")
def line_3_box_c_or_i_cost_basis(context):
    ev = embedded("with Box C or Box I checked")
    st_p = semantic_value(context, "short_term_total_proceeds_sales_price", type="money")
    st_c = semantic_value(context, "short_term_total_cost_or_other_basis", type="money")
    st_a = semantic_value(context, "short_term_total_adjustment_amount", type="money")
    direct_c = fact(context, "form8949_box_c_or_i_cost_basis", type="money", label="Additional Form 8949 Part I (Box C or I) total cost or other basis")
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "short_term_applicable_box", label="Box checked on Form 8949, Part I", options={"A": "Box A", "B": "Box B", "C": "Box C", "G": "Box G", "H": "Box H", "I": "Box I"})
        if box in ("C", "I") and st_c is not None:
            from_8949 = st_c
    if from_8949 is None and direct_c is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_c if direct_c is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_19", type="money", mode="calculated", provides="short_term_totals_box_c_or_i_adjustments")
def line_3_box_c_or_i_adjustments(context):
    ev = embedded("with Box C or Box I checked")
    st_p = semantic_value(context, "short_term_total_proceeds_sales_price", type="money")
    st_c = semantic_value(context, "short_term_total_cost_or_other_basis", type="money")
    st_a = semantic_value(context, "short_term_total_adjustment_amount", type="money")
    direct_a = fact(context, "form8949_box_c_or_i_adjustments", type="money", label="Additional Form 8949 Part I (Box C or I) total adjustments")
    has_8949 = not ((st_p is None or st_p == dollars(0)) and (st_c is None or st_c == dollars(0)) and (st_a is None or st_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "short_term_applicable_box", label="Box checked on Form 8949, Part I", options={"A": "Box A", "B": "Box B", "C": "Box C", "G": "Box G", "H": "Box H", "I": "Box I"})
        if box in ("C", "I") and st_a is not None:
            from_8949 = st_a
    if from_8949 is None and direct_a is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_a if direct_a is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_20", type="money", mode="calculated", provides="short_term_totals_box_c_or_i_gain_or_loss")
def line_3_box_c_or_i_gain_or_loss(context):
    proceeds = field(context, "federal.source_documents.f1040sd.page_1.field_17", type="money")
    cost = field(context, "federal.source_documents.f1040sd.page_1.field_18", type="money")
    adj_raw = field(context, "federal.source_documents.f1040sd.page_1.field_19", type="money")
    adjustments = field(context, "federal.source_documents.f1040sd.page_1.field_19", type="money", blank="zero")
    ev1 = embedded("combine the result")
    ev2 = instruction("federal.source_documents.i1040sd.section_0055", "First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).")
    if proceeds is None and cost is None and adj_raw is None:
        return no_value(evidence=[ev1, ev2])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c + adjustments, evidence=[ev1, ev2])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_21", type="money", mode="user_entry")
def line_4_short_term_gain_or_loss_other_forms(context):
    amount = fact(context, "short_term_gain_or_loss_from_other_forms", type="money", label="Short-term gain or (loss) from Forms 6252, 4684, 6781, and 8824", description="Short-term gain from Form 6252 and short-term gain or (loss) from Forms 4684, 6781, and 8824. Enter a loss as a negative amount.")
    ev = embedded("Short-term gain from Form 6252 and short-term gain or (loss) from Forms 4684, 6781, and 8824")
    if amount is None:
        return no_value(evidence=[ev])
    return value(amount, evidence=[ev])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_22", type="money", mode="user_entry")
def net_short_term_gain_or_loss_from_schedule_k_1(context):
    val = fact(
        context,
        "net_short_term_gain_or_loss_from_schedule_k_1",
        type="money",
        label="Net short-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1",
    )
    evidence = embedded("Net short-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1")
    if val is None:
        return no_value(evidence=[evidence])
    return value(val, evidence=[evidence])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_23", type="money", mode="user_entry")
def short_term_capital_loss_carryover(context):
    val = fact(
        context,
        "short_term_capital_loss_carryover",
        type="money",
        label="Short-term capital loss carryover. Enter the amount, if any, from line 8 of your Capital Loss Carryover Worksheet in the instructions (subtracted)",
    )
    evidence = embedded("Carryover Worksheet in the instructions")
    if val is None:
        return no_value(evidence=[evidence])
    return value(val, evidence=[evidence])


@field_rule(
    target="federal.source_documents.f1040sd.page_1.field_24",
    type="money",
    mode="calculated",
    provides="net_short_term_capital_gain_or_loss",
)
def net_short_term_capital_gain_or_loss(context):
    line_1a = field(context, "federal.source_documents.f1040sd.page_1.field_8", type="money")
    line_1b = field(context, "federal.source_documents.f1040sd.page_1.field_12", type="money")
    line_2 = field(context, "federal.source_documents.f1040sd.page_1.field_16", type="money")
    line_3 = field(context, "federal.source_documents.f1040sd.page_1.field_20", type="money")
    line_4 = field(context, "federal.source_documents.f1040sd.page_1.field_21", type="money")
    line_5 = field(context, "federal.source_documents.f1040sd.page_1.field_22", type="money")
    line_6 = field(context, "federal.source_documents.f1040sd.page_1.field_23", type="money")
    evidence = embedded("Net short-term capital gain or (loss). Combine lines 1a through 6 in column (h). If you have any")
    if (
        line_1a is None
        and line_1b is None
        and line_2 is None
        and line_3 is None
        and line_4 is None
        and line_5 is None
        and line_6 is None
    ):
        return no_value(evidence=[evidence])
    val_1a = field(context, "federal.source_documents.f1040sd.page_1.field_8", type="money", blank="zero")
    val_1b = field(context, "federal.source_documents.f1040sd.page_1.field_12", type="money", blank="zero")
    val_2 = field(context, "federal.source_documents.f1040sd.page_1.field_16", type="money", blank="zero")
    val_3 = field(context, "federal.source_documents.f1040sd.page_1.field_20", type="money", blank="zero")
    val_4 = field(context, "federal.source_documents.f1040sd.page_1.field_21", type="money", blank="zero")
    val_5 = field(context, "federal.source_documents.f1040sd.page_1.field_22", type="money", blank="zero")
    val_6 = field(context, "federal.source_documents.f1040sd.page_1.field_23", type="money", blank="zero")
    return value(val_1a + val_1b + val_2 + val_3 + val_4 + val_5 - abs(val_6), evidence=[evidence])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_25", type="money", mode="user_entry")
def line_8a_long_term_basis_reported_proceeds(context):
    amount = fact(context, "long_term_totals_basis_reported_proceeds", type="money", label="Long-term basis-reported proceeds (no adjustments)", description="Total proceeds from long-term transactions reported on Form 1099-B or Form 1099-DA where basis was reported to the IRS and no adjustments are needed. Leave blank if you report all these transactions on Form 8949.")
    ev1 = embedded("leave this line blank and go to line 8b")
    ev2 = instruction("federal.source_documents.i1040sd.section_0054", "You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:")
    if amount is None:
        return no_value(evidence=[ev1, ev2])
    return value(amount, evidence=[ev1, ev2])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_26", type="money", mode="user_entry")
def line_8a_long_term_basis_reported_cost(context):
    amount = fact(context, "long_term_totals_basis_reported_cost_basis", type="money", label="Long-term basis-reported cost (no adjustments)", description="Total cost or other basis for long-term transactions reported on Form 1099-B or Form 1099-DA where basis was reported to the IRS and no adjustments are needed.")
    ev1 = embedded("leave this line blank and go to line 8b")
    ev2 = instruction("federal.source_documents.i1040sd.section_0054", "You can report on line 1a (for short-term\ntransactions) or line 8a (for long-term\ntransactions) the aggregate totals from\nany transactions (except sales of\ncollectibles) for which:")
    if amount is None:
        return no_value(evidence=[ev1, ev2])
    return value(amount, evidence=[ev1, ev2])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_27", type="money", mode="informational")
def line_8a_adjustments_not_used(context):
    return no_value(evidence=[embedded("leave this line blank and go to line 8b")])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_28", type="money", mode="calculated", provides="long_term_totals_basis_reported_gain_or_loss")
def line_8a_long_term_basis_reported_gain_or_loss(context):
    proceeds = field(context, "federal.source_documents.f1040sd.page_1.field_25", type="money")
    cost = field(context, "federal.source_documents.f1040sd.page_1.field_26", type="money")
    ev = instruction("federal.source_documents.i1040sd.section_0054", "Subtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Enter the gain or loss in\ncolumn (h).")
    if proceeds is None and cost is None:
        return no_value(evidence=[ev])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c, evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_29", type="money", mode="calculated", provides="long_term_totals_box_d_or_j_proceeds")
def line_8b_box_d_or_j_proceeds(context):
    ev = embedded("with Box D or Box J checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_p = fact(context, "form8949_box_d_or_j_proceeds", type="money", label="Additional Form 8949 Part II (Box D or J) total proceeds")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if (box in ("D", "J") or box is None) and lt_p is not None:
            from_8949 = lt_p
    if from_8949 is None and direct_p is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_p if direct_p is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_30", type="money", mode="calculated", provides="long_term_totals_box_d_or_j_cost_basis")
def line_8b_box_d_or_j_cost_basis(context):
    ev = embedded("with Box D or Box J checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_c = fact(context, "form8949_box_d_or_j_cost_basis", type="money", label="Additional Form 8949 Part II (Box D or J) total cost or other basis")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if (box in ("D", "J") or box is None) and lt_c is not None:
            from_8949 = lt_c
    if from_8949 is None and direct_c is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_c if direct_c is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_31", type="money", mode="calculated", provides="long_term_totals_box_d_or_j_adjustments")
def line_8b_box_d_or_j_adjustments(context):
    ev = embedded("with Box D or Box J checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_a = fact(context, "form8949_box_d_or_j_adjustments", type="money", label="Additional Form 8949 Part II (Box D or J) total adjustments")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if (box in ("D", "J") or box is None) and lt_a is not None:
            from_8949 = lt_a
    if from_8949 is None and direct_a is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_a if direct_a is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_32", type="money", mode="calculated", provides="long_term_totals_box_d_or_j_gain_or_loss")
def line_8b_box_d_or_j_gain_or_loss(context):
    proceeds = field(context, "federal.source_documents.f1040sd.page_1.field_29", type="money")
    cost = field(context, "federal.source_documents.f1040sd.page_1.field_30", type="money")
    adj_raw = field(context, "federal.source_documents.f1040sd.page_1.field_31", type="money")
    adjustments = field(context, "federal.source_documents.f1040sd.page_1.field_31", type="money", blank="zero")
    ev1 = embedded("with Box D or Box J checked")
    ev2 = instruction("federal.source_documents.i1040sd.section_0055", "First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).")
    if proceeds is None and cost is None and adj_raw is None:
        return no_value(evidence=[ev1, ev2])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c + adjustments, evidence=[ev1, ev2])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_33", type="money", mode="calculated", provides="long_term_totals_box_e_or_k_proceeds")
def line_9_box_e_or_k_proceeds(context):
    ev = embedded("with Box E or Box K checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_p = fact(context, "form8949_box_e_or_k_proceeds", type="money", label="Additional Form 8949 Part II (Box E or K) total proceeds")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if box in ("E", "K") and lt_p is not None:
            from_8949 = lt_p
    if from_8949 is None and direct_p is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_p if direct_p is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_34", type="money", mode="calculated", provides="long_term_totals_box_e_or_k_cost_basis")
def line_9_box_e_or_k_cost_basis(context):
    ev = embedded("with Box E or Box K checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_c = fact(context, "form8949_box_e_or_k_cost_basis", type="money", label="Additional Form 8949 Part II (Box E or K) total cost or other basis")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if box in ("E", "K") and lt_c is not None:
            from_8949 = lt_c
    if from_8949 is None and direct_c is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_c if direct_c is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_35", type="money", mode="calculated", provides="long_term_totals_box_e_or_k_adjustments")
def line_9_box_e_or_k_adjustments(context):
    ev = embedded("with Box E or Box K checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_a = fact(context, "form8949_box_e_or_k_adjustments", type="money", label="Additional Form 8949 Part II (Box E or K) total adjustments")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if box in ("E", "K") and lt_a is not None:
            from_8949 = lt_a
    if from_8949 is None and direct_a is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_a if direct_a is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_36", type="money", mode="calculated", provides="long_term_totals_box_e_or_k_gain_or_loss")
def line_9_box_e_or_k_gain_or_loss(context):
    proceeds = field(context, "federal.source_documents.f1040sd.page_1.field_33", type="money")
    cost = field(context, "federal.source_documents.f1040sd.page_1.field_34", type="money")
    adj_raw = field(context, "federal.source_documents.f1040sd.page_1.field_35", type="money")
    adjustments = field(context, "federal.source_documents.f1040sd.page_1.field_35", type="money", blank="zero")
    ev1 = embedded("with Box E or Box K checked")
    ev2 = instruction("federal.source_documents.i1040sd.section_0055", "First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).")
    if proceeds is None and cost is None and adj_raw is None:
        return no_value(evidence=[ev1, ev2])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c + adjustments, evidence=[ev1, ev2])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_37", type="money", mode="calculated", provides="long_term_totals_box_f_or_l_proceeds")
def line_10_box_f_or_l_proceeds(context):
    ev = embedded("with Box F or Box L checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_p = fact(context, "form8949_box_f_or_l_proceeds", type="money", label="Additional Form 8949 Part II (Box F or L) total proceeds")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if box in ("F", "L") and lt_p is not None:
            from_8949 = lt_p
    if from_8949 is None and direct_p is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_p if direct_p is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_38", type="money", mode="calculated", provides="long_term_totals_box_f_or_l_cost_basis")
def line_10_box_f_or_l_cost_basis(context):
    ev = embedded("with Box F or Box L checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_c = fact(context, "form8949_box_f_or_l_cost_basis", type="money", label="Additional Form 8949 Part II (Box F or L) total cost or other basis")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if box in ("F", "L") and lt_c is not None:
            from_8949 = lt_c
    if from_8949 is None and direct_c is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_c if direct_c is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_39", type="money", mode="calculated", provides="long_term_totals_box_f_or_l_adjustments")
def line_10_box_f_or_l_adjustments(context):
    ev = embedded("with Box F or Box L checked")
    lt_p = semantic_value(context, "long_term_total_proceeds_sales_price", type="money")
    lt_c = semantic_value(context, "long_term_total_cost_or_other_basis", type="money")
    lt_a = semantic_value(context, "long_term_total_adjustment_amount", type="money")
    direct_a = fact(context, "form8949_box_f_or_l_adjustments", type="money", label="Additional Form 8949 Part II (Box F or L) total adjustments")
    has_8949 = not ((lt_p is None or lt_p == dollars(0)) and (lt_c is None or lt_c == dollars(0)) and (lt_a is None or lt_a == dollars(0)))
    from_8949 = None
    if has_8949:
        box = choice(context, "long_term_applicable_box", label="Box checked on Form 8949, Part II", options={"D": "Box D", "E": "Box E", "F": "Box F", "J": "Box J", "K": "Box K", "L": "Box L"})
        if box in ("F", "L") and lt_a is not None:
            from_8949 = lt_a
    if from_8949 is None and direct_a is None:
        return no_value(evidence=[ev])
    return value((from_8949 if from_8949 is not None else dollars(0)) + (direct_a if direct_a is not None else dollars(0)), evidence=[ev])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_40", type="money", mode="calculated", provides="long_term_totals_box_f_or_l_gain_or_loss")
def line_10_box_f_or_l_gain_or_loss(context):
    proceeds = field(context, "federal.source_documents.f1040sd.page_1.field_37", type="money")
    cost = field(context, "federal.source_documents.f1040sd.page_1.field_38", type="money")
    adj_raw = field(context, "federal.source_documents.f1040sd.page_1.field_39", type="money")
    adjustments = field(context, "federal.source_documents.f1040sd.page_1.field_39", type="money", blank="zero")
    ev1 = embedded("with Box F or Box L checked")
    ev2 = instruction("federal.source_documents.i1040sd.section_0055", "First,\nsubtract the cost or other basis in column\n(e) from the proceeds (sales price) in\ncolumn (d). Then combine the result with\nany adjustments in column (g).")
    if proceeds is None and cost is None and adj_raw is None:
        return no_value(evidence=[ev1, ev2])
    p = proceeds if proceeds is not None else dollars(0)
    c = cost if cost is not None else dollars(0)
    return value(p - c + adjustments, evidence=[ev1, ev2])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_41", type="money", mode="user_entry")
def line_11_long_term_gain_or_loss_other_forms(context):
    amount = fact(context, "long_term_gain_or_loss_from_other_forms", type="money", label="Long-term gain or (loss) from Forms 4797, 2439, 6252, 4684, 6781, and 8824", description="Gain from Form 4797, Part I; long-term gain from Forms 2439 (box 1a) and 6252; and long-term gain or (loss) from Forms 4684, 6781, and 8824. Enter a loss as a negative amount.")
    ev1 = embedded("Gain from Form 4797, Part I; long-term gain from Forms 2439 and 6252; and long-term gain or (loss)")
    ev2 = instruction("federal.source_documents.i1040sd.section_0028", "Include on Schedule D, line 11, the\namount from box 1a of Form 2439.")
    if amount is None:
        return no_value(evidence=[ev1, ev2])
    return value(amount, evidence=[ev1, ev2])

@field_rule(target="federal.source_documents.f1040sd.page_1.field_42", type="money", mode="user_entry")
def net_long_term_gain_or_loss_from_schedule_k_1(context):
    val = fact(
        context,
        "net_long_term_gain_or_loss_from_schedule_k_1",
        type="money",
        label="Net long-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1",
    )
    evidence = embedded("Net long-term gain or (loss) from partnerships, S corporations, estates, and trusts from Schedule(s) K-1")
    if val is None:
        return no_value(evidence=[evidence])
    return value(val, evidence=[evidence])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_43", type="money", mode="user_entry")
def capital_gain_distributions(context):
    val = fact(
        context,
        "capital_gain_distributions",
        type="money",
        label="Capital gain distributions. See the instructions",
    )
    evidence = embedded("Capital gain distributions. See the instructions")
    if val is None:
        return no_value(evidence=[evidence])
    return value(val, evidence=[evidence])


@field_rule(target="federal.source_documents.f1040sd.page_1.field_44", type="money", mode="user_entry")
def long_term_capital_loss_carryover(context):
    val = fact(
        context,
        "long_term_capital_loss_carryover",
        type="money",
        label="Long-term capital loss carryover. Enter the amount, if any, from line 13 of your Capital Loss Carryover Worksheet in the instructions (subtracted)",
    )
    evidence = embedded("Carryover Worksheet in the instructions")
    if val is None:
        return no_value(evidence=[evidence])
    return value(val, evidence=[evidence])


@field_rule(
    target="federal.source_documents.f1040sd.page_1.field_45",
    type="money",
    mode="calculated",
    provides="net_long_term_capital_gain_or_loss",
)
def net_long_term_capital_gain_or_loss(context):
    line_8a = field(context, "federal.source_documents.f1040sd.page_1.field_28", type="money")
    line_8b = field(context, "federal.source_documents.f1040sd.page_1.field_32", type="money")
    line_9 = field(context, "federal.source_documents.f1040sd.page_1.field_36", type="money")
    line_10 = field(context, "federal.source_documents.f1040sd.page_1.field_40", type="money")
    line_11 = field(context, "federal.source_documents.f1040sd.page_1.field_41", type="money")
    line_12 = field(context, "federal.source_documents.f1040sd.page_1.field_42", type="money")
    line_13 = field(context, "federal.source_documents.f1040sd.page_1.field_43", type="money")
    line_14 = field(context, "federal.source_documents.f1040sd.page_1.field_44", type="money")
    evidence = embedded("Net long-term capital gain or (loss). Combine lines 8a through 14 in column (h). Then, go to Part III")
    if (
        line_8a is None
        and line_8b is None
        and line_9 is None
        and line_10 is None
        and line_11 is None
        and line_12 is None
        and line_13 is None
        and line_14 is None
    ):
        return no_value(evidence=[evidence])
    val_8a = field(context, "federal.source_documents.f1040sd.page_1.field_28", type="money", blank="zero")
    val_8b = field(context, "federal.source_documents.f1040sd.page_1.field_32", type="money", blank="zero")
    val_9 = field(context, "federal.source_documents.f1040sd.page_1.field_36", type="money", blank="zero")
    val_10 = field(context, "federal.source_documents.f1040sd.page_1.field_40", type="money", blank="zero")
    val_11 = field(context, "federal.source_documents.f1040sd.page_1.field_41", type="money", blank="zero")
    val_12 = field(context, "federal.source_documents.f1040sd.page_1.field_42", type="money", blank="zero")
    val_13 = field(context, "federal.source_documents.f1040sd.page_1.field_43", type="money", blank="zero")
    val_14 = field(context, "federal.source_documents.f1040sd.page_1.field_44", type="money", blank="zero")
    return value(val_8a + val_8b + val_9 + val_10 + val_11 + val_12 + val_13 - abs(val_14), evidence=[evidence])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_1",
    type="money",
    mode="calculated",
    provides="net_capital_gain_or_loss",
)
def net_capital_gain_or_loss(context):
    line_7 = field(context, "federal.source_documents.f1040sd.page_1.field_24", type="money")
    line_15 = field(context, "federal.source_documents.f1040sd.page_1.field_45", type="money")
    evidence = embedded("Combine lines 7 and 15 and enter the result")
    if line_7 is None and line_15 is None:
        return no_value(evidence=[evidence])
    val_7 = field(context, "federal.source_documents.f1040sd.page_1.field_24", type="money", blank="zero")
    val_15 = field(context, "federal.source_documents.f1040sd.page_1.field_45", type="money", blank="zero")
    return value(val_7 + val_15, evidence=[evidence])

@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_2",
    type="boolean",
    mode="calculated",
    provides="lines_15_and_16_both_gains_yes",
)
def line_17_both_gains_yes(context):
    line_16 = field(context, "federal.source_documents.f1040sd.page_2.field_1", type="money")
    line_15 = field(context, "federal.source_documents.f1040sd.page_1.field_45", type="money", blank="zero")
    question = embedded("Are lines 15 and 16 both gains?")
    yes_text = embedded("Yes. Go to line 18.")
    if line_16 is None:
        return no_value(evidence=[question])
    if line_16 <= dollars(0):
        return no_value(evidence=[question])
    return value(boolean(line_15 > dollars(0)), evidence=[question, yes_text])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_3",
    type="boolean",
    mode="calculated",
    provides="lines_15_and_16_both_gains_no",
)
def line_17_both_gains_no(context):
    line_16 = field(context, "federal.source_documents.f1040sd.page_2.field_1", type="money")
    line_15 = field(context, "federal.source_documents.f1040sd.page_1.field_45", type="money", blank="zero")
    question = embedded("Are lines 15 and 16 both gains?")
    no_text = embedded("No. Skip lines 18 through 21, and go to line 22.")
    if line_16 is None:
        return no_value(evidence=[question])
    if line_16 <= dollars(0):
        return no_value(evidence=[question])
    return value(boolean(not (line_15 > dollars(0))), evidence=[question, no_text])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_4",
    type="money",
    mode="user_entry",
)
def line_18_rate_gain_28_percent(context):
    gate = instruction(
        "federal.source_documents.i1040sd.section_0057",
        "the 28% Rate Gain Worksheet in these\ninstructions if either of the following\napplies for 2025.",
    )
    label_text = embedded("amount, if any, from line 7 of that worksheet")
    line_17_yes = field(context, "federal.source_documents.f1040sd.page_2.field_2", type="boolean")
    if line_17_yes is None or not line_17_yes:
        return no_value(evidence=[gate])
    amount = fact(
        context,
        "rate_gain_28_percent_worksheet_amount",
        type="money",
        label="28% Rate Gain Worksheet, line 7",
        description="Amount from line 7 of the 28% Rate Gain Worksheet in the Schedule D instructions (collectibles gain and section 1202 exclusion gain); never less than zero.",
    )
    if amount is None:
        return no_value(evidence=[gate, label_text])
    return value(max(dollars(0), amount), evidence=[gate, label_text])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_5",
    type="money",
    mode="user_entry",
)
def line_19_unrecaptured_section_1250_gain(context):
    gate = instruction(
        "federal.source_documents.i1040sd.section_0059",
        "the Unrecaptured Section 1250 Gain\nWorksheet in these instructions if any of\nthe following apply for 2025.",
    )
    label_text = embedded("instructions), enter the amount, if any, from line 18 of that worksheet")
    line_17_yes = field(context, "federal.source_documents.f1040sd.page_2.field_2", type="boolean")
    if line_17_yes is None or not line_17_yes:
        return no_value(evidence=[gate])
    amount = fact(
        context,
        "unrecaptured_section_1250_gain_worksheet_amount",
        type="money",
        label="Unrecaptured Section 1250 Gain Worksheet, line 18",
        description="Amount from line 18 of the Unrecaptured Section 1250 Gain Worksheet in the Schedule D instructions; never less than zero.",
    )
    if amount is None:
        return no_value(evidence=[gate, label_text])
    return value(max(dollars(0), amount), evidence=[gate, label_text])

@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_6",
    type="boolean",
    mode="calculated",
    provides="lines_18_and_19_both_zero_or_blank_not_filing_form_4952_yes",
)
def line_20_qdcgt_worksheet_yes(context):
    question = embedded("Are lines 18 and 19 both zero or blank and you are not filing Form 4952?")
    yes_text = embedded("Yes. Complete the Qualified Dividends and Capital Gain Tax Worksheet in the instructions")
    line_17_yes = field(context, "federal.source_documents.f1040sd.page_2.field_2", type="boolean")
    if line_17_yes is None or not line_17_yes:
        return no_value(evidence=[question, yes_text])
    line_18 = field(context, "federal.source_documents.f1040sd.page_2.field_4", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f1040sd.page_2.field_5", type="money", blank="zero")
    if line_18 != dollars(0) or line_19 != dollars(0):
        return value(boolean(False), evidence=[question, yes_text])
    filing_4952 = fact(context, "filing_form_4952", type="boolean", label="Are you filing Form 4952?")
    if filing_4952 is None:
        filing_4952 = fact(context, "form_4952_line_4g_amount_indicator", type="boolean", label="Is there an amount on Form 4952, line 4g?")
    return value(boolean(not filing_4952), evidence=[question, yes_text])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_7",
    type="boolean",
    mode="calculated",
    provides="lines_18_and_19_both_zero_or_blank_not_filing_form_4952_no",
)
def line_20_qdcgt_worksheet_no(context):
    question = embedded("Are lines 18 and 19 both zero or blank and you are not filing Form 4952?")
    no_text = embedded("No. Complete the Schedule D Tax Worksheet in the instructions. Don\u2019t complete lines 21")
    line_17_yes = field(context, "federal.source_documents.f1040sd.page_2.field_2", type="boolean")
    if line_17_yes is None or not line_17_yes:
        return no_value(evidence=[question, no_text])
    line_18 = field(context, "federal.source_documents.f1040sd.page_2.field_4", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f1040sd.page_2.field_5", type="money", blank="zero")
    if line_18 != dollars(0) or line_19 != dollars(0):
        return value(boolean(True), evidence=[question, no_text])
    filing_4952 = fact(context, "filing_form_4952", type="boolean", label="Are you filing Form 4952?")
    if filing_4952 is None:
        filing_4952 = fact(context, "form_4952_line_4g_amount_indicator", type="boolean", label="Is there an amount on Form 4952, line 4g?")
    return value(boolean(bool(filing_4952)), evidence=[question, no_text])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_8",
    type="money",
    mode="calculated",
    provides="allowable_capital_loss",
)
def line_21_allowable_capital_loss(context):
    intro = embedded("If line 16 is a loss, enter here and on Form 1040, 1040-SR, or 1040-NR, line 7a, the smaller of:")
    limits = embedded("\u2022 ($3,000), or if married filing separately, ($1,500) }")
    note = embedded("Note: When figuring which amount is smaller, treat both amounts as positive numbers.")
    line_16 = field(context, "federal.source_documents.f1040sd.page_2.field_1", type="money")
    if line_16 is None or line_16 >= dollars(0):
        return no_value(evidence=[intro])
    status = choice(
        context,
        "filing_status",
        label="Filing status",
        options={
            "head_of_household": "Head of household",
            "married_filing_jointly": "Married filing jointly",
            "married_filing_separately": "Married filing separately",
            "qualifying_surviving_spouse": "Qualifying surviving spouse",
            "single": "Single",
        },
    )
    if status == "married_filing_separately":
        limit = dollars(1500)
    else:
        limit = dollars(3000)
    result = max(line_16, dollars(0) - limit)
    return value(result, evidence=[intro, limits, note])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_9",
    type="boolean",
    mode="calculated",
    provides="has_qualified_dividends_yes",
)
def line_22_qualified_dividends_yes(context):
    question = embedded("Do you have qualified dividends on Form 1040, 1040-SR, or 1040-NR, line 3a?")
    yes_text = embedded("Yes. Complete the Qualified Dividends and Capital Gain Tax Worksheet in the instructions")
    skip = embedded("for Form 1040, line 16. Don\u2019t complete lines 21 and 22 below.")
    line_16 = field(context, "federal.source_documents.f1040sd.page_2.field_1", type="money")
    if line_16 is None:
        return no_value(evidence=[question, yes_text])
    line_17_yes = field(context, "federal.source_documents.f1040sd.page_2.field_2", type="boolean")
    if line_17_yes is True:
        return no_value(evidence=[question, skip])
    qd = fact(
        context,
        "qualified_dividends",
        type="money",
        label="Qualified dividends",
        description="Qualified dividends reported on Form 1040, 1040-SR, or 1040-NR, line 3a.",
    )
    has_qd = qd is not None and qd > dollars(0)
    return value(boolean(has_qd), evidence=[question, yes_text])


@field_rule(
    target="federal.source_documents.f1040sd.page_2.field_10",
    type="boolean",
    mode="calculated",
    provides="has_qualified_dividends_no",
)
def line_22_qualified_dividends_no(context):
    question = embedded("Do you have qualified dividends on Form 1040, 1040-SR, or 1040-NR, line 3a?")
    no_text = embedded("No. Complete the rest of Form 1040, 1040-SR, or 1040-NR.")
    skip = embedded("for Form 1040, line 16. Don\u2019t complete lines 21 and 22 below.")
    line_16 = field(context, "federal.source_documents.f1040sd.page_2.field_1", type="money")
    if line_16 is None:
        return no_value(evidence=[question, no_text])
    line_17_yes = field(context, "federal.source_documents.f1040sd.page_2.field_2", type="boolean")
    if line_17_yes is True:
        return no_value(evidence=[question, skip])
    qd = fact(
        context,
        "qualified_dividends",
        type="money",
        label="Qualified dividends",
        description="Qualified dividends reported on Form 1040, 1040-SR, or 1040-NR, line 3a.",
    )
    has_qd = qd is not None and qd > dollars(0)
    return value(boolean(not has_qd), evidence=[question, no_text])
