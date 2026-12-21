@field_rule(
    target="federal.source_documents.f8949.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_page_1(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(name, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_1(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social security number or taxpayer identification number")
        ],
    )

@field_rule(
    target="federal.source_documents.f8949.page_1.field_3",
    type="choice",
    mode="choice",
)
def short_term_applicable_box_a(context):
    box = choice(
        context,
        "short_term_applicable_box",
        label="Applicable short-term transaction box",
        options={
            "A": "Box A",
            "B": "Box B",
            "C": "Box C",
            "G": "Box G",
            "H": "Box H",
            "I": "Box I",
        },
    )
    ev = embedded(
        "(A) Short-term transactions reported on Form(s) 1099-B showing basis"
        " was reported to the IRS (see Note above)"
    )
    if box == "A":
        return value("A", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_4",
    type="choice",
    mode="choice",
)
def short_term_applicable_box_b(context):
    box = choice(
        context,
        "short_term_applicable_box",
        label="Applicable short-term transaction box",
        options={
            "A": "Box A",
            "B": "Box B",
            "C": "Box C",
            "G": "Box G",
            "H": "Box H",
            "I": "Box I",
        },
    )
    ev = embedded(
        "(B) Short-term transactions reported on Form(s) 1099-B showing basis"
        " was not reported to the IRS"
    )
    if box == "B":
        return value("B", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_5",
    type="choice",
    mode="choice",
)
def short_term_applicable_box_c(context):
    box = choice(
        context,
        "short_term_applicable_box",
        label="Applicable short-term transaction box",
        options={
            "A": "Box A",
            "B": "Box B",
            "C": "Box C",
            "G": "Box G",
            "H": "Box H",
            "I": "Box I",
        },
    )
    ev = embedded(
        "(C) Short-term transactions, other than digital asset transactions,"
        " not reported to you on Form 1099-B or Form 1099-DA"
    )
    if box == "C":
        return value("C", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_6",
    type="choice",
    mode="choice",
)
def short_term_applicable_box_g(context):
    box = choice(
        context,
        "short_term_applicable_box",
        label="Applicable short-term transaction box",
        options={
            "A": "Box A",
            "B": "Box B",
            "C": "Box C",
            "G": "Box G",
            "H": "Box H",
            "I": "Box I",
        },
    )
    ev = embedded(
        "(G) Short-term transactions reported on Form(s) 1099-DA showing basis"
        " was reported to the IRS (see Note above)"
    )
    if box == "G":
        return value("G", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_7",
    type="choice",
    mode="choice",
)
def short_term_applicable_box_h(context):
    box = choice(
        context,
        "short_term_applicable_box",
        label="Applicable short-term transaction box",
        options={
            "A": "Box A",
            "B": "Box B",
            "C": "Box C",
            "G": "Box G",
            "H": "Box H",
            "I": "Box I",
        },
    )
    ev = embedded(
        "(H) Short-term transactions reported on Form(s) 1099-DA showing basis"
        " was not reported to the IRS"
    )
    if box == "H":
        return value("H", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_8",
    type="choice",
    mode="choice",
)
def short_term_applicable_box_i(context):
    box = choice(
        context,
        "short_term_applicable_box",
        label="Applicable short-term transaction box",
        options={
            "A": "Box A",
            "B": "Box B",
            "C": "Box C",
            "G": "Box G",
            "H": "Box H",
            "I": "Box I",
        },
    )
    ev = embedded(
        "(I) Short-term digital asset transactions not reported to you on Form"
        " 1099-DA or Form 1099-B"
    )
    if box == "I":
        return value("I", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(
    target="federal.source_documents.f8949.page_1.field_9",
    type="text",
    mode="user_entry",
)
def description_of_property_row_1(context):
    desc = fact(
        context,
        "description_of_property.occurrence_1",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(
        desc,
        evidence=[
            embedded("(a)\nDescription of property\n(Example: 100 sh. XYZ Co.)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_10",
    type="text",
    mode="user_entry",
)
def date_acquired_row_1(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_1",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(
        acquired,
        evidence=[embedded("(b)\nDate acquired\n(Mo., day, yr.)")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_11",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_1(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_1",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(
        sold,
        evidence=[embedded("(c)\nDate sold or\ndisposed of\n(Mo., day, yr.)")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_12",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_1(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_1",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(
        proceeds,
        evidence=[
            embedded("(d)\nProceeds\n(sales price)\n(see instructions)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_13",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_1(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_1",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(
        cost,
        evidence=[
            embedded(
                "(e)\nCost or other basis\nSee the Note below\nand see Column"
                " (e)\nin the separate\ninstructions."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_14",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_1(context):
    code = fact(
        context,
        "adjustment_code.occurrence_1",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(
        code,
        evidence=[embedded("(f)\nCode(s) from\ninstructions.")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_15",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_1(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_1",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(
        amt,
        evidence=[embedded("(g)\nAmount of\nadjustment")],
    )


@field_rule(target="federal.source_documents.f8949.page_1.field_16", type="money", mode="calculated", provides="short_term_gain_or_loss_row_1")
def short_term_gain_or_loss_row_1(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_12", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_13", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_15", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_17",
    type="text",
    mode="user_entry",
)
def description_of_property_row_2(context):
    desc = fact(
        context,
        "description_of_property.occurrence_2",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(
        desc,
        evidence=[embedded("Description of property")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_18",
    type="text",
    mode="user_entry",
)
def date_acquired_row_2(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_2",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(
        acquired,
        evidence=[embedded("Date acquired")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_19",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_2(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_2",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(
        sold,
        evidence=[embedded("Date sold or")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_20",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_2(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_2",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(
        proceeds,
        evidence=[embedded("Proceeds")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_21",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_2(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_2",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(
        cost,
        evidence=[embedded("Cost or other basis")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_22",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_2(context):
    code = fact(
        context,
        "adjustment_code.occurrence_2",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(
        code,
        evidence=[embedded("Code(s) from")],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_23",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_2(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_2",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(
        amt,
        evidence=[embedded("Amount of")],
    )

@field_rule(target="federal.source_documents.f8949.page_1.field_24", type="money", mode="calculated", provides="short_term_gain_or_loss_row_2")
def short_term_gain_or_loss_row_2(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_20", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_21", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_23", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_25",
    type="text",
    mode="user_entry",
)
def description_of_property_row_3(context):
    desc = fact(
        context,
        "description_of_property.occurrence_3",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_26",
    type="text",
    mode="user_entry",
)
def date_acquired_row_3(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_3",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_27",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_3(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_3",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_28",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_3(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_3",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_29",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_3(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_3",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_30",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_3(context):
    code = fact(
        context,
        "adjustment_code.occurrence_3",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_31",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_3(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_3",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_32", type="money", mode="calculated", provides="short_term_gain_or_loss_row_3")
def short_term_gain_or_loss_row_3(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_28", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_29", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_31", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_33",
    type="text",
    mode="user_entry",
)
def description_of_property_row_4(context):
    desc = fact(
        context,
        "description_of_property.occurrence_4",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_34",
    type="text",
    mode="user_entry",
)
def date_acquired_row_4(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_4",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_35",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_4(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_4",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_36",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_4(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_4",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_37",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_4(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_4",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_38",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_4(context):
    code = fact(
        context,
        "adjustment_code.occurrence_4",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])

@field_rule(
    target="federal.source_documents.f8949.page_1.field_39",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_4(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_4",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_40", type="money", mode="calculated", provides="short_term_gain_or_loss_row_4")
def short_term_gain_or_loss_row_4(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_36", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_37", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_39", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_41",
    type="text",
    mode="user_entry",
)
def description_of_property_row_5(context):
    desc = fact(
        context,
        "description_of_property.occurrence_5",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_42",
    type="text",
    mode="user_entry",
)
def date_acquired_row_5(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_5",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_43",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_5(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_5",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_44",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_5(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_5",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_45",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_5(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_5",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_46",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_5(context):
    code = fact(
        context,
        "adjustment_code.occurrence_5",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_47",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_5(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_5",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_48", type="money", mode="calculated", provides="short_term_gain_or_loss_row_5")
def short_term_gain_or_loss_row_5(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_44", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_45", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_47", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_49",
    type="text",
    mode="user_entry",
)
def description_of_property_row_6(context):
    desc = fact(
        context,
        "description_of_property.occurrence_6",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_50",
    type="text",
    mode="user_entry",
)
def date_acquired_row_6(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_6",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_51",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_6(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_6",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_52",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_6(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_6",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_53",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_6(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_6",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="federal.source_documents.f8949.page_1.field_54",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_6(context):
    code = fact(
        context,
        "adjustment_code.occurrence_6",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("(f)\nCode(s) from\ninstructions.")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_55",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_6(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_6",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("(g)\nAmount of\nadjustment")])


@field_rule(target="federal.source_documents.f8949.page_1.field_56", type="money", mode="calculated", provides="short_term_gain_or_loss_row_6")
def short_term_gain_or_loss_row_6(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_52", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_53", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_55", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_57",
    type="text",
    mode="user_entry",
)
def description_of_property_row_7(context):
    desc = fact(
        context,
        "description_of_property.occurrence_7",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_58",
    type="text",
    mode="user_entry",
)
def date_acquired_row_7(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_7",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_59",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_7(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_7",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_60",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_7(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_7",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_61",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_7(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_7",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_62",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_7(context):
    code = fact(
        context,
        "adjustment_code.occurrence_7",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_63",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_7(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_7",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_64", type="money", mode="calculated", provides="short_term_gain_or_loss_row_7")
def short_term_gain_or_loss_row_7(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_60", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_61", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_63", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_65",
    type="text",
    mode="user_entry",
)
def description_of_property_row_8(context):
    desc = fact(
        context,
        "description_of_property.occurrence_8",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_66",
    type="text",
    mode="user_entry",
)
def date_acquired_row_8(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_8",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_67",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_8(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_8",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_68",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_8(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_8",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])

@field_rule(
    target="federal.source_documents.f8949.page_1.field_69",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_8(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_8",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_70",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_8(context):
    code = fact(
        context,
        "adjustment_code.occurrence_8",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_71",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_8(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_8",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_72", type="money", mode="calculated", provides="short_term_gain_or_loss_row_8")
def short_term_gain_or_loss_row_8(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_68", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_69", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_71", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_73",
    type="text",
    mode="user_entry",
)
def description_of_property_row_9(context):
    desc = fact(
        context,
        "description_of_property.occurrence_9",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_74",
    type="text",
    mode="user_entry",
)
def date_acquired_row_9(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_9",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_75",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_9(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_9",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_76",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_9(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_9",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_77",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_9(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_9",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_78",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_9(context):
    code = fact(
        context,
        "adjustment_code.occurrence_9",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_79",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_9(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_9",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_80", type="money", mode="calculated", provides="short_term_gain_or_loss_row_9")
def short_term_gain_or_loss_row_9(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_76", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_77", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_79", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_81",
    type="text",
    mode="user_entry",
)
def description_of_property_row_10(context):
    desc = fact(
        context,
        "description_of_property.occurrence_10",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_82",
    type="text",
    mode="user_entry",
)
def date_acquired_row_10(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_10",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_83",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_10(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_10",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])

@field_rule(
    target="federal.source_documents.f8949.page_1.field_84",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_10(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_10",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_85",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_10(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_10",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_86",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_10(context):
    code = fact(
        context,
        "adjustment_code.occurrence_10",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_87",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_10(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_10",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_88", type="money", mode="calculated", provides="short_term_gain_or_loss_row_10")
def short_term_gain_or_loss_row_10(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_84", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_85", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_87", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_1.field_89",
    type="text",
    mode="user_entry",
)
def description_of_property_row_11(context):
    desc = fact(
        context,
        "description_of_property.occurrence_11",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_90",
    type="text",
    mode="user_entry",
)
def date_acquired_row_11(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_11",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_91",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_row_11(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_11",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_92",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_row_11(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_11",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_93",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_row_11(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_11",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_94",
    type="text",
    mode="user_entry",
)
def adjustment_code_row_11(context):
    code = fact(
        context,
        "adjustment_code.occurrence_11",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_1.field_95",
    type="money",
    mode="user_entry",
)
def adjustment_amount_row_11(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_11",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_1.field_96", type="money", mode="calculated", provides="short_term_gain_or_loss_row_11")
def short_term_gain_or_loss_row_11(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_1.field_92", type="money")
    basis = field(context, "federal.source_documents.f8949.page_1.field_93", type="money")
    adj = field(context, "federal.source_documents.f8949.page_1.field_95", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)

@field_rule(
    target="federal.source_documents.f8949.page_1.field_97",
    type="money",
    mode="calculated",
    provides="short_term_total_proceeds_sales_price",
)
def short_term_total_proceeds_sales_price(context):
    f12 = field(
        context,
        "federal.source_documents.f8949.page_1.field_12",
        type="money",
        blank="zero",
    )
    f20 = field(
        context,
        "federal.source_documents.f8949.page_1.field_20",
        type="money",
        blank="zero",
    )
    f28 = field(
        context,
        "federal.source_documents.f8949.page_1.field_28",
        type="money",
        blank="zero",
    )
    f36 = field(
        context,
        "federal.source_documents.f8949.page_1.field_36",
        type="money",
        blank="zero",
    )
    f44 = field(
        context,
        "federal.source_documents.f8949.page_1.field_44",
        type="money",
        blank="zero",
    )
    f52 = field(
        context,
        "federal.source_documents.f8949.page_1.field_52",
        type="money",
        blank="zero",
    )
    f60 = field(
        context,
        "federal.source_documents.f8949.page_1.field_60",
        type="money",
        blank="zero",
    )
    f68 = field(
        context,
        "federal.source_documents.f8949.page_1.field_68",
        type="money",
        blank="zero",
    )
    f76 = field(
        context,
        "federal.source_documents.f8949.page_1.field_76",
        type="money",
        blank="zero",
    )
    f84 = field(
        context,
        "federal.source_documents.f8949.page_1.field_84",
        type="money",
        blank="zero",
    )
    f92 = field(
        context,
        "federal.source_documents.f8949.page_1.field_92",
        type="money",
        blank="zero",
    )
    total = f12 + f20 + f28 + f36 + f44 + f52 + f60 + f68 + f76 + f84 + f92
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_98",
    type="money",
    mode="calculated",
    provides="short_term_total_cost_or_other_basis",
)
def short_term_total_cost_or_other_basis(context):
    f13 = field(
        context,
        "federal.source_documents.f8949.page_1.field_13",
        type="money",
        blank="zero",
    )
    f21 = field(
        context,
        "federal.source_documents.f8949.page_1.field_21",
        type="money",
        blank="zero",
    )
    f29 = field(
        context,
        "federal.source_documents.f8949.page_1.field_29",
        type="money",
        blank="zero",
    )
    f37 = field(
        context,
        "federal.source_documents.f8949.page_1.field_37",
        type="money",
        blank="zero",
    )
    f45 = field(
        context,
        "federal.source_documents.f8949.page_1.field_45",
        type="money",
        blank="zero",
    )
    f53 = field(
        context,
        "federal.source_documents.f8949.page_1.field_53",
        type="money",
        blank="zero",
    )
    f61 = field(
        context,
        "federal.source_documents.f8949.page_1.field_61",
        type="money",
        blank="zero",
    )
    f69 = field(
        context,
        "federal.source_documents.f8949.page_1.field_69",
        type="money",
        blank="zero",
    )
    f77 = field(
        context,
        "federal.source_documents.f8949.page_1.field_77",
        type="money",
        blank="zero",
    )
    f85 = field(
        context,
        "federal.source_documents.f8949.page_1.field_85",
        type="money",
        blank="zero",
    )
    f93 = field(
        context,
        "federal.source_documents.f8949.page_1.field_93",
        type="money",
        blank="zero",
    )
    total = f13 + f21 + f29 + f37 + f45 + f53 + f61 + f69 + f77 + f85 + f93
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_99",
    type="text",
    mode="informational",
)
def short_term_totals_column_f_informational(context):
    return None


@field_rule(
    target="federal.source_documents.f8949.page_1.field_100",
    type="money",
    mode="calculated",
    provides="short_term_total_adjustment_amount",
)
def short_term_total_adjustment_amount(context):
    f15 = field(
        context,
        "federal.source_documents.f8949.page_1.field_15",
        type="money",
        blank="zero",
    )
    f23 = field(
        context,
        "federal.source_documents.f8949.page_1.field_23",
        type="money",
        blank="zero",
    )
    f31 = field(
        context,
        "federal.source_documents.f8949.page_1.field_31",
        type="money",
        blank="zero",
    )
    f39 = field(
        context,
        "federal.source_documents.f8949.page_1.field_39",
        type="money",
        blank="zero",
    )
    f47 = field(
        context,
        "federal.source_documents.f8949.page_1.field_47",
        type="money",
        blank="zero",
    )
    f55 = field(
        context,
        "federal.source_documents.f8949.page_1.field_55",
        type="money",
        blank="zero",
    )
    f63 = field(
        context,
        "federal.source_documents.f8949.page_1.field_63",
        type="money",
        blank="zero",
    )
    f71 = field(
        context,
        "federal.source_documents.f8949.page_1.field_71",
        type="money",
        blank="zero",
    )
    f79 = field(
        context,
        "federal.source_documents.f8949.page_1.field_79",
        type="money",
        blank="zero",
    )
    f87 = field(
        context,
        "federal.source_documents.f8949.page_1.field_87",
        type="money",
        blank="zero",
    )
    f95 = field(
        context,
        "federal.source_documents.f8949.page_1.field_95",
        type="money",
        blank="zero",
    )
    total = f15 + f23 + f31 + f39 + f47 + f55 + f63 + f71 + f79 + f87 + f95
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_1.field_101",
    type="money",
    mode="calculated",
    provides="short_term_total_gain_or_loss",
)
def short_term_total_gain_or_loss(context):
    f16 = field(
        context,
        "federal.source_documents.f8949.page_1.field_16",
        type="money",
        blank="zero",
    )
    f24 = field(
        context,
        "federal.source_documents.f8949.page_1.field_24",
        type="money",
        blank="zero",
    )
    f32 = field(
        context,
        "federal.source_documents.f8949.page_1.field_32",
        type="money",
        blank="zero",
    )
    f40 = field(
        context,
        "federal.source_documents.f8949.page_1.field_40",
        type="money",
        blank="zero",
    )
    f48 = field(
        context,
        "federal.source_documents.f8949.page_1.field_48",
        type="money",
        blank="zero",
    )
    f56 = field(
        context,
        "federal.source_documents.f8949.page_1.field_56",
        type="money",
        blank="zero",
    )
    f64 = field(
        context,
        "federal.source_documents.f8949.page_1.field_64",
        type="money",
        blank="zero",
    )
    f72 = field(
        context,
        "federal.source_documents.f8949.page_1.field_72",
        type="money",
        blank="zero",
    )
    f80 = field(
        context,
        "federal.source_documents.f8949.page_1.field_80",
        type="money",
        blank="zero",
    )
    f88 = field(
        context,
        "federal.source_documents.f8949.page_1.field_88",
        type="money",
        blank="zero",
    )
    f96 = field(
        context,
        "federal.source_documents.f8949.page_1.field_96",
        type="money",
        blank="zero",
    )
    total = f16 + f24 + f32 + f40 + f48 + f56 + f64 + f72 + f80 + f88 + f96
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )

@field_rule(
    target="federal.source_documents.f8949.page_2.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_page_2(context):
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label=(
            "Name(s) shown on return. Name and SSN or taxpayer identification"
            " no. not required if shown on other side"
        ),
    )
    return value(
        name,
        evidence=[
            embedded(
                "Name(s) shown on return. Name and SSN or taxpayer"
                " identification no. not required if shown on other side"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_2.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_ssn_page_2(context):
    ssn = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Social security number or taxpayer identification number",
    )
    return value(
        ssn,
        evidence=[
            embedded("Social security number or taxpayer identification number")
        ],
    )

@field_rule(
    target="federal.source_documents.f8949.page_2.field_3",
    type="choice",
    mode="choice",
)
def long_term_applicable_box_d(context):
    box = choice(
        context,
        "long_term_applicable_box",
        label="Applicable long-term transaction box",
        options={
            "D": "Box D",
            "E": "Box E",
            "F": "Box F",
            "J": "Box J",
            "K": "Box K",
            "L": "Box L",
        },
    )
    ev = embedded(
        "(D) Long-term transactions reported on Form(s) 1099-B showing basis"
        " was reported to the IRS (see Note above)"
    )
    if box == "D":
        return value("D", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_4",
    type="choice",
    mode="choice",
)
def long_term_applicable_box_e(context):
    box = choice(
        context,
        "long_term_applicable_box",
        label="Applicable long-term transaction box",
        options={
            "D": "Box D",
            "E": "Box E",
            "F": "Box F",
            "J": "Box J",
            "K": "Box K",
            "L": "Box L",
        },
    )
    ev = embedded(
        "(E) Long-term transactions reported on Form(s) 1099-B showing basis"
        " was not reported to the IRS"
    )
    if box == "E":
        return value("E", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_5",
    type="choice",
    mode="choice",
)
def long_term_applicable_box_f(context):
    box = choice(
        context,
        "long_term_applicable_box",
        label="Applicable long-term transaction box",
        options={
            "D": "Box D",
            "E": "Box E",
            "F": "Box F",
            "J": "Box J",
            "K": "Box K",
            "L": "Box L",
        },
    )
    ev = embedded(
        "(F) Long-term transactions, other than digital asset transactions,"
        " not reported to you on Form 1099-B or Form 1099-DA"
    )
    if box == "F":
        return value("F", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_6",
    type="choice",
    mode="choice",
)
def long_term_applicable_box_j(context):
    box = choice(
        context,
        "long_term_applicable_box",
        label="Applicable long-term transaction box",
        options={
            "D": "Box D",
            "E": "Box E",
            "F": "Box F",
            "J": "Box J",
            "K": "Box K",
            "L": "Box L",
        },
    )
    ev = embedded(
        "(J) Long-term transactions reported on Form(s) 1099-DA showing basis"
        " was reported to the IRS (see Note above)"
    )
    if box == "J":
        return value("J", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_7",
    type="choice",
    mode="choice",
)
def long_term_applicable_box_k(context):
    box = choice(
        context,
        "long_term_applicable_box",
        label="Applicable long-term transaction box",
        options={
            "D": "Box D",
            "E": "Box E",
            "F": "Box F",
            "J": "Box J",
            "K": "Box K",
            "L": "Box L",
        },
    )
    ev = embedded(
        "(K) Long-term transactions reported on Form(s) 1099-DA showing basis"
        " was not reported to the IRS"
    )
    if box == "K":
        return value("K", evidence=[ev])
    return no_value(evidence=[ev])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_8",
    type="choice",
    mode="choice",
)
def long_term_applicable_box_l(context):
    box = choice(
        context,
        "long_term_applicable_box",
        label="Applicable long-term transaction box",
        options={
            "D": "Box D",
            "E": "Box E",
            "F": "Box F",
            "J": "Box J",
            "K": "Box K",
            "L": "Box L",
        },
    )
    ev = embedded(
        "(L) Long-term digital asset transactions not reported to you on Form"
        " 1099-DA or Form 1099-B"
    )
    if box == "L":
        return value("L", evidence=[ev])
    return no_value(evidence=[ev])

@field_rule(
    target="federal.source_documents.f8949.page_2.field_9",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_1(context):
    desc = fact(
        context,
        "description_of_property.occurrence_12",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_10",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_1(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_12",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_11",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_1(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_12",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_12",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_1(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_12",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_13",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_1(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_12",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_14",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_1(context):
    code = fact(
        context,
        "adjustment_code.occurrence_12",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_15",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_1(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_12",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_2.field_16", type="money", mode="calculated", provides="long_term_gain_or_loss_row_1")
def long_term_gain_or_loss_row_1(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_12", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_13", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_15", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_17",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_2(context):
    desc = fact(
        context,
        "description_of_property.occurrence_13",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_18",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_2(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_13",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_19",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_2(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_13",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_20",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_2(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_13",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_21",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_2(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_13",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_22",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_2(context):
    code = fact(
        context,
        "adjustment_code.occurrence_13",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_23",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_2(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_13",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])

@field_rule(target="federal.source_documents.f8949.page_2.field_24", type="money", mode="calculated", provides="long_term_gain_or_loss_row_2")
def long_term_gain_or_loss_row_2(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_20", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_21", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_23", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_25",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_3(context):
    desc = fact(
        context,
        "description_of_property.occurrence_14",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_26",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_3(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_14",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_27",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_3(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_14",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_28",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_3(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_14",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_29",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_3(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_14",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_30",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_3(context):
    code = fact(
        context,
        "adjustment_code.occurrence_14",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_31",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_3(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_14",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of")])


@field_rule(target="federal.source_documents.f8949.page_2.field_32", type="money", mode="calculated", provides="long_term_gain_or_loss_row_3")
def long_term_gain_or_loss_row_3(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_28", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_29", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_31", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_33",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_4(context):
    desc = fact(
        context,
        "description_of_property.occurrence_15",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_34",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_4(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_15",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_35",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_4(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_15",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_36",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_4(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_15",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_37",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_4(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_15",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_38",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_4(context):
    code = fact(
        context,
        "adjustment_code.occurrence_15",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from")])

@field_rule(
    target="federal.source_documents.f8949.page_2.field_39",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_4(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_15",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_40", type="money", mode="calculated", provides="long_term_gain_or_loss_row_4")
def long_term_gain_or_loss_row_4(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_36", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_37", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_39", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_41",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_5(context):
    desc = fact(
        context,
        "description_of_property.occurrence_16",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_42",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_5(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_16",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_43",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_5(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_16",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_44",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_5(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_16",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_45",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_5(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_16",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_46",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_5(context):
    code = fact(
        context,
        "adjustment_code.occurrence_16",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_47",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_5(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_16",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_48", type="money", mode="calculated", provides="long_term_gain_or_loss_row_5")
def long_term_gain_or_loss_row_5(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_44", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_45", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_47", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_49",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_6(context):
    desc = fact(
        context,
        "description_of_property.occurrence_17",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_50",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_6(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_17",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_51",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_6(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_17",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_52",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_6(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_17",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_53",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_6(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_17",
        type="money",
        label=(
            "1 (e) Cost or other basis See the Note below and see Column (e) in"
            " the separate instructions."
        ),
    )
    return value(cost, evidence=[embedded("Cost or other basis")])

@field_rule(
    target="federal.source_documents.f8949.page_2.field_54",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_6(context):
    code = fact(
        context,
        "adjustment_code.occurrence_17",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_55",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_6(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_17",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_56", type="money", mode="calculated", provides="long_term_gain_or_loss_row_6")
def long_term_gain_or_loss_row_6(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_52", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_53", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_55", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_57",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_7(context):
    desc = fact(
        context,
        "description_of_property.occurrence_18",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_58",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_7(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_18",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_59",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_7(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_18",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_60",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_7(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_18",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_61",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_7(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_18",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_62",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_7(context):
    code = fact(
        context,
        "adjustment_code.occurrence_18",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_63",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_7(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_18",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_64", type="money", mode="calculated", provides="long_term_gain_or_loss_row_7")
def long_term_gain_or_loss_row_7(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_60", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_61", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_63", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_65",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_8(context):
    desc = fact(
        context,
        "description_of_property.occurrence_19",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_66",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_8(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_19",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_67",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_8(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_19",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_68",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_8(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_19",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])

@field_rule(
    target="federal.source_documents.f8949.page_2.field_69",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_8(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_19",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_70",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_8(context):
    code = fact(
        context,
        "adjustment_code.occurrence_19",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_71",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_8(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_19",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_72", type="money", mode="calculated", provides="long_term_gain_or_loss_row_8")
def long_term_gain_or_loss_row_8(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_68", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_69", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_71", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_73",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_9(context):
    desc = fact(
        context,
        "description_of_property.occurrence_20",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_74",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_9(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_20",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_75",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_9(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_20",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_76",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_9(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_20",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_77",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_9(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_20",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_78",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_9(context):
    code = fact(
        context,
        "adjustment_code.occurrence_20",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_79",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_9(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_20",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_80", type="money", mode="calculated", provides="long_term_gain_or_loss_row_9")
def long_term_gain_or_loss_row_9(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_76", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_77", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_79", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_81",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_10(context):
    desc = fact(
        context,
        "description_of_property.occurrence_21",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_82",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_10(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_21",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_83",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_10(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_21",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])

@field_rule(
    target="federal.source_documents.f8949.page_2.field_84",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_10(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_21",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_85",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_10(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_21",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_86",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_10(context):
    code = fact(
        context,
        "adjustment_code.occurrence_21",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_87",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_10(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_21",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_88", type="money", mode="calculated", provides="long_term_gain_or_loss_row_10")
def long_term_gain_or_loss_row_10(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_84", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_85", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_87", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)


@field_rule(
    target="federal.source_documents.f8949.page_2.field_89",
    type="text",
    mode="user_entry",
)
def description_of_property_page_2_row_11(context):
    desc = fact(
        context,
        "description_of_property.occurrence_22",
        type="text",
        label="1 (a) Description of property (Example: 100 sh. XYZ Co.)",
    )
    return value(desc, evidence=[embedded("Description of property")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_90",
    type="text",
    mode="user_entry",
)
def date_acquired_page_2_row_11(context):
    acquired = fact(
        context,
        "date_acquired.occurrence_22",
        type="text",
        label="1 (b) Date acquired (Mo., day, yr.)",
    )
    return value(acquired, evidence=[embedded("Date acquired")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_91",
    type="date",
    mode="user_entry",
)
def date_sold_or_disposed_page_2_row_11(context):
    sold = fact(
        context,
        "date_sold_or_disposed.occurrence_22",
        type="date",
        label="1 (c) Date sold or disposed of (Mo., day, yr.)",
    )
    return value(sold, evidence=[embedded("Date sold or disposed of")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_92",
    type="money",
    mode="user_entry",
)
def proceeds_sales_price_page_2_row_11(context):
    proceeds = fact(
        context,
        "proceeds_sales_price.occurrence_22",
        type="money",
        label="1 (d) Proceeds (sales price) (see instructions)",
    )
    return value(proceeds, evidence=[embedded("Proceeds (sales price)")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_93",
    type="money",
    mode="user_entry",
)
def cost_or_other_basis_page_2_row_11(context):
    cost = fact(
        context,
        "cost_or_other_basis.occurrence_22",
        type="money",
        label="1 (e) Cost or other basis See the Note below and see Column (e) in the separate instructions.",
    )
    return value(cost, evidence=[embedded("Cost or other basis")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_94",
    type="text",
    mode="user_entry",
)
def adjustment_code_page_2_row_11(context):
    code = fact(
        context,
        "adjustment_code.occurrence_22",
        type="text",
        label="1 (f) Code(s) from instructions.",
    )
    return value(code, evidence=[embedded("Code(s) from instructions")])


@field_rule(
    target="federal.source_documents.f8949.page_2.field_95",
    type="money",
    mode="user_entry",
)
def adjustment_amount_page_2_row_11(context):
    amt = fact(
        context,
        "adjustment_amount.occurrence_22",
        type="money",
        label="1 (g) Amount of adjustment",
    )
    return value(amt, evidence=[embedded("Amount of adjustment")])


@field_rule(target="federal.source_documents.f8949.page_2.field_96", type="money", mode="calculated", provides="long_term_gain_or_loss_row_11")
def long_term_gain_or_loss_row_11(context):
    ev = [embedded("(h)\nGain or (loss).\nSubtract column (e)\nfrom column (d) and\ncombine the result\nwith column (g)")]
    proceeds = field(context, "federal.source_documents.f8949.page_2.field_92", type="money")
    basis = field(context, "federal.source_documents.f8949.page_2.field_93", type="money")
    adj = field(context, "federal.source_documents.f8949.page_2.field_95", type="money")
    if proceeds is None and basis is None and adj is None:
        return no_value(evidence=ev)
    p = proceeds if proceeds is not None else dollars(0)
    b = basis if basis is not None else dollars(0)
    a = adj if adj is not None else dollars(0)
    return value(p - b + a, evidence=ev)

@field_rule(
    target="federal.source_documents.f8949.page_2.field_97",
    type="money",
    mode="calculated",
    provides="long_term_total_proceeds_sales_price",
)
def long_term_total_proceeds_sales_price(context):
    f12 = field(
        context,
        "federal.source_documents.f8949.page_2.field_12",
        type="money",
        blank="zero",
    )
    f20 = field(
        context,
        "federal.source_documents.f8949.page_2.field_20",
        type="money",
        blank="zero",
    )
    f28 = field(
        context,
        "federal.source_documents.f8949.page_2.field_28",
        type="money",
        blank="zero",
    )
    f36 = field(
        context,
        "federal.source_documents.f8949.page_2.field_36",
        type="money",
        blank="zero",
    )
    f44 = field(
        context,
        "federal.source_documents.f8949.page_2.field_44",
        type="money",
        blank="zero",
    )
    f52 = field(
        context,
        "federal.source_documents.f8949.page_2.field_52",
        type="money",
        blank="zero",
    )
    f60 = field(
        context,
        "federal.source_documents.f8949.page_2.field_60",
        type="money",
        blank="zero",
    )
    f68 = field(
        context,
        "federal.source_documents.f8949.page_2.field_68",
        type="money",
        blank="zero",
    )
    f76 = field(
        context,
        "federal.source_documents.f8949.page_2.field_76",
        type="money",
        blank="zero",
    )
    f84 = field(
        context,
        "federal.source_documents.f8949.page_2.field_84",
        type="money",
        blank="zero",
    )
    f92 = field(
        context,
        "federal.source_documents.f8949.page_2.field_92",
        type="money",
        blank="zero",
    )
    total = f12 + f20 + f28 + f36 + f44 + f52 + f60 + f68 + f76 + f84 + f92
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_2.field_98",
    type="money",
    mode="calculated",
    provides="long_term_total_cost_or_other_basis",
)
def long_term_total_cost_or_other_basis(context):
    f13 = field(
        context,
        "federal.source_documents.f8949.page_2.field_13",
        type="money",
        blank="zero",
    )
    f21 = field(
        context,
        "federal.source_documents.f8949.page_2.field_21",
        type="money",
        blank="zero",
    )
    f29 = field(
        context,
        "federal.source_documents.f8949.page_2.field_29",
        type="money",
        blank="zero",
    )
    f37 = field(
        context,
        "federal.source_documents.f8949.page_2.field_37",
        type="money",
        blank="zero",
    )
    f45 = field(
        context,
        "federal.source_documents.f8949.page_2.field_45",
        type="money",
        blank="zero",
    )
    f53 = field(
        context,
        "federal.source_documents.f8949.page_2.field_53",
        type="money",
        blank="zero",
    )
    f61 = field(
        context,
        "federal.source_documents.f8949.page_2.field_61",
        type="money",
        blank="zero",
    )
    f69 = field(
        context,
        "federal.source_documents.f8949.page_2.field_69",
        type="money",
        blank="zero",
    )
    f77 = field(
        context,
        "federal.source_documents.f8949.page_2.field_77",
        type="money",
        blank="zero",
    )
    f85 = field(
        context,
        "federal.source_documents.f8949.page_2.field_85",
        type="money",
        blank="zero",
    )
    f93 = field(
        context,
        "federal.source_documents.f8949.page_2.field_93",
        type="money",
        blank="zero",
    )
    total = f13 + f21 + f29 + f37 + f45 + f53 + f61 + f69 + f77 + f85 + f93
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_2.field_99",
    type="text",
    mode="informational",
)
def long_term_totals_column_f_informational(context):
    return None


@field_rule(
    target="federal.source_documents.f8949.page_2.field_100",
    type="money",
    mode="calculated",
    provides="long_term_total_adjustment_amount",
)
def long_term_total_adjustment_amount(context):
    f15 = field(
        context,
        "federal.source_documents.f8949.page_2.field_15",
        type="money",
        blank="zero",
    )
    f23 = field(
        context,
        "federal.source_documents.f8949.page_2.field_23",
        type="money",
        blank="zero",
    )
    f31 = field(
        context,
        "federal.source_documents.f8949.page_2.field_31",
        type="money",
        blank="zero",
    )
    f39 = field(
        context,
        "federal.source_documents.f8949.page_2.field_39",
        type="money",
        blank="zero",
    )
    f47 = field(
        context,
        "federal.source_documents.f8949.page_2.field_47",
        type="money",
        blank="zero",
    )
    f55 = field(
        context,
        "federal.source_documents.f8949.page_2.field_55",
        type="money",
        blank="zero",
    )
    f63 = field(
        context,
        "federal.source_documents.f8949.page_2.field_63",
        type="money",
        blank="zero",
    )
    f71 = field(
        context,
        "federal.source_documents.f8949.page_2.field_71",
        type="money",
        blank="zero",
    )
    f79 = field(
        context,
        "federal.source_documents.f8949.page_2.field_79",
        type="money",
        blank="zero",
    )
    f87 = field(
        context,
        "federal.source_documents.f8949.page_2.field_87",
        type="money",
        blank="zero",
    )
    f95 = field(
        context,
        "federal.source_documents.f8949.page_2.field_95",
        type="money",
        blank="zero",
    )
    total = f15 + f23 + f31 + f39 + f47 + f55 + f63 + f71 + f79 + f87 + f95
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )


@field_rule(
    target="federal.source_documents.f8949.page_2.field_101",
    type="money",
    mode="calculated",
    provides="long_term_total_gain_or_loss",
)
def long_term_total_gain_or_loss(context):
    f16 = field(
        context,
        "federal.source_documents.f8949.page_2.field_16",
        type="money",
        blank="zero",
    )
    f24 = field(
        context,
        "federal.source_documents.f8949.page_2.field_24",
        type="money",
        blank="zero",
    )
    f32 = field(
        context,
        "federal.source_documents.f8949.page_2.field_32",
        type="money",
        blank="zero",
    )
    f40 = field(
        context,
        "federal.source_documents.f8949.page_2.field_40",
        type="money",
        blank="zero",
    )
    f48 = field(
        context,
        "federal.source_documents.f8949.page_2.field_48",
        type="money",
        blank="zero",
    )
    f56 = field(
        context,
        "federal.source_documents.f8949.page_2.field_56",
        type="money",
        blank="zero",
    )
    f64 = field(
        context,
        "federal.source_documents.f8949.page_2.field_64",
        type="money",
        blank="zero",
    )
    f72 = field(
        context,
        "federal.source_documents.f8949.page_2.field_72",
        type="money",
        blank="zero",
    )
    f80 = field(
        context,
        "federal.source_documents.f8949.page_2.field_80",
        type="money",
        blank="zero",
    )
    f88 = field(
        context,
        "federal.source_documents.f8949.page_2.field_88",
        type="money",
        blank="zero",
    )
    f96 = field(
        context,
        "federal.source_documents.f8949.page_2.field_96",
        type="money",
        blank="zero",
    )
    total = f16 + f24 + f32 + f40 + f48 + f56 + f64 + f72 + f80 + f88 + f96
    return value(
        total,
        evidence=[
            embedded("Totals. Add the amounts in columns (d), (e), (g), and (h)")
        ],
    )
