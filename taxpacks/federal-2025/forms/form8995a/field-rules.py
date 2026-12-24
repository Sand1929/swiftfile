@field_rule(
    target="federal.source_documents.f8995a.page_1.field_1",
    type="text",
    mode="user_entry"
)
def name_shown_on_return(context):
    val = fact(context, "taxpayer_name", type="text", label="Name")
    return value(val, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_2",
    type="text",
    mode="user_entry"
)
def taxpayer_identification_number(context):
    val = fact(context, "taxpayer_ssn", type="text", label="Your social security number")
    return value(val, evidence=[embedded("Your taxpayer identification number")])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_3",
    type="text",
    mode="user_entry"
)
def trade_a_name(context):
    val = fact(
        context,
        "trade_business_name.trade_a",
        type="text",
        label="1 (a) Trade, business, or aggregation name",
    )
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_4",
    type="boolean",
    mode="user_entry"
)
def trade_a_is_specified_service(context):
    val = fact(
        context,
        "is_specified_service_trade_or_business.trade_a",
        type="boolean",
        label="1 (b) Check if specified service",
    )
    return value(val, evidence=[embedded("(b) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_5",
    type="boolean",
    mode="user_entry"
)
def trade_a_is_aggregation(context):
    val = fact(
        context,
        "is_aggregation.trade_a",
        type="boolean",
        label="1 (c) Check if aggregation",
    )
    return value(val, evidence=[embedded("(c) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_6",
    type="text",
    mode="user_entry"
)
def trade_a_taxpayer_id(context):
    if field(context, "federal.source_documents.f8995a.page_1.field_5", type="boolean") is True:
        return no_value(evidence=[embedded('(d) Taxpayer')])
    val = fact(
        context,
        "trade_business_taxpayer_id.trade_a",
        type="text",
        label="1 (d) Taxpayer identification number",
    )
    return value(val, evidence=[embedded("(d) Taxpayer")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_7",
    type="boolean",
    mode="user_entry"
)
def trade_a_is_patron(context):
    val = fact(
        context,
        "is_patron.trade_a",
        type="boolean",
        label="1 (e) Check if patron",
    )
    return value(val, evidence=[embedded("(e) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_8",
    type="text",
    mode="user_entry"
)
def trade_b_name(context):
    val = fact(
        context,
        "trade_business_name.trade_business_b",
        type="text",
        label="1 (a) Trade, business, or aggregation name",
    )
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_9",
    type="boolean",
    mode="user_entry"
)
def trade_b_is_specified_service(context):
    val = fact(
        context,
        "is_specified_service_trade_or_business.trade_business_b",
        type="boolean",
        label="1 (b) Check if specified service",
    )
    return value(val, evidence=[embedded("(b) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_10",
    type="boolean",
    mode="user_entry"
)
def trade_b_is_aggregation(context):
    val = fact(
        context,
        "is_aggregation.trade_business_b",
        type="boolean",
        label="1 (c) Check if aggregation",
    )
    return value(val, evidence=[embedded("(c) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_11",
    type="text",
    mode="user_entry"
)
def trade_b_taxpayer_id(context):
    if field(context, "federal.source_documents.f8995a.page_1.field_10", type="boolean") is True:
        return no_value(evidence=[embedded('(d) Taxpayer')])
    val = fact(
        context,
        "trade_business_taxpayer_id.trade_business_b",
        type="text",
        label="1 (d) Taxpayer identification number",
    )
    return value(val, evidence=[embedded("(d) Taxpayer")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_12",
    type="boolean",
    mode="user_entry"
)
def trade_b_is_patron(context):
    val = fact(
        context,
        "is_patron.trade_business_b",
        type="boolean",
        label="1 (e) Check if patron",
    )
    return value(val, evidence=[embedded("(e) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_13",
    type="text",
    mode="user_entry"
)
def trade_c_name(context):
    val = fact(
        context,
        "trade_business_name.trade_business_c",
        type="text",
        label="1 (a) Trade, business, or aggregation name",
    )
    return value(val, evidence=[embedded("(a) Trade, business, or aggregation name")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_14",
    type="boolean",
    mode="user_entry"
)
def trade_c_is_specified_service(context):
    val = fact(
        context,
        "is_specified_service_trade_or_business.trade_business_c",
        type="boolean",
        label="1 (b) Check if specified service",
    )
    return value(val, evidence=[embedded("(b) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_15",
    type="boolean",
    mode="user_entry"
)
def trade_c_is_aggregation(context):
    val = fact(
        context,
        "is_aggregation.trade_business_c",
        type="boolean",
        label="1 (c) Check if aggregation",
    )
    return value(val, evidence=[embedded("(c) Check if")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_16",
    type="text",
    mode="user_entry"
)
def trade_c_taxpayer_id(context):
    if field(context, "federal.source_documents.f8995a.page_1.field_15", type="boolean") is True:
        return no_value(evidence=[embedded('(d) Taxpayer')])
    val = fact(
        context,
        "trade_business_taxpayer_id.trade_business_c",
        type="text",
        label="1 (d) Taxpayer identification number",
    )
    return value(val, evidence=[embedded("(d) Taxpayer")])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_17",
    type="boolean",
    mode="user_entry"
)
def trade_c_is_patron(context):
    val = fact(
        context,
        "is_patron.trade_business_c",
        type="boolean",
        label="1 (e) Check if patron",
    )
    return value(val, evidence=[embedded("(e) Check if")])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_18",
    type="money",
    mode="user_entry",
)
def trade_a_qualified_business_income(context):
    _sstb_pct = 1
    if field(context, "federal.source_documents.f8995a.page_1.field_4", type="boolean") is True:
        _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
        _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
        _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
        _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
        if _ti >= _thr + _rng:
            return value(dollars(0), evidence=[embedded('Qualified business income from the trade, business, or aggregation.')])
        if _ti > _thr:
            _sstb_pct = 1 - ((_ti - _thr) / _rng)
    val = fact(
        context,
        "qualified_business_income.trade_or_business_a",
        type="money",
        label="Qualified business income from the trade, business, or aggregation. See instructions",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified business income from the trade, business, or aggregation.")])
    if _sstb_pct < 1:
        val = round_cents(val * _sstb_pct)
    return value(
        val,
        evidence=[
            embedded(
                "Qualified business income from the trade, business, or aggregation."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_19",
    type="money",
    mode="user_entry",
)
def trade_b_qualified_business_income(context):
    _sstb_pct = 1
    if field(context, "federal.source_documents.f8995a.page_1.field_9", type="boolean") is True:
        _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
        _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
        _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
        _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
        if _ti >= _thr + _rng:
            return value(dollars(0), evidence=[embedded('Qualified business income from the trade, business, or aggregation.')])
        if _ti > _thr:
            _sstb_pct = 1 - ((_ti - _thr) / _rng)
    val = fact(
        context,
        "qualified_business_income.trade_or_business_b",
        type="money",
        label="Qualified business income from the trade, business, or aggregation. See instructions",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified business income from the trade, business, or aggregation.")])
    if _sstb_pct < 1:
        val = round_cents(val * _sstb_pct)
    return value(
        val,
        evidence=[
            embedded(
                "Qualified business income from the trade, business, or aggregation."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_20",
    type="money",
    mode="user_entry",
)
def trade_c_qualified_business_income(context):
    _sstb_pct = 1
    if field(context, "federal.source_documents.f8995a.page_1.field_14", type="boolean") is True:
        _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
        _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
        _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
        _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
        if _ti >= _thr + _rng:
            return value(dollars(0), evidence=[embedded('Qualified business income from the trade, business, or aggregation.')])
        if _ti > _thr:
            _sstb_pct = 1 - ((_ti - _thr) / _rng)
    val = fact(
        context,
        "qualified_business_income.trade_or_business_c",
        type="money",
        label="Qualified business income from the trade, business, or aggregation. See instructions",
    )
    if val is None:
        return no_value(evidence=[embedded("Qualified business income from the trade, business, or aggregation.")])
    if _sstb_pct < 1:
        val = round_cents(val * _sstb_pct)
    return value(
        val,
        evidence=[
            embedded(
                "Qualified business income from the trade, business, or aggregation."
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_21",
    type="money",
    mode="calculated",
    provides="qualified_business_income_20_percent",
)
def trade_a_qualified_business_income_20_percent(context):
    line_2 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_18",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 2 by 20% (0.20).")
    return value(round_cents(line_2 * 0.20), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_22",
    type="money",
    mode="calculated",
    provides="qualified_business_income_20_percent_b",
)
def trade_b_qualified_business_income_20_percent(context):
    line_2 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_19",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 2 by 20% (0.20).")
    return value(round_cents(line_2 * 0.20), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_23",
    type="money",
    mode="calculated",
    provides="qualified_business_income_20_percent_c",
)
def trade_c_qualified_business_income_20_percent(context):
    line_2 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_20",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 2 by 20% (0.20).")
    return value(round_cents(line_2 * 0.20), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_24",
    type="money",
    mode="user_entry",
)
def trade_a_allocable_share_w2_wages(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    _l2 = field(context, "federal.source_documents.f8995a.page_1.field_18", type="money")
    if _l2 is None:
        return no_value(evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    if _l2 <= dollars(0):
        return value(dollars(0), evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    val = fact(
        context,
        "allocable_share_w2_wages.trade_or_business_a",
        type="money",
        label="Allocable share of W-2 wages from the trade, business, or aggregation",
    )
    if val is None:
        return no_value(evidence=[embedded("Allocable share of W-2 wages from the trade, business, or")])
    if field(context, "federal.source_documents.f8995a.page_1.field_4", type="boolean") is True and _ti < _thr + _rng:
        val = round_cents(val * (1 - ((_ti - _thr) / _rng)))
    return value(
        val,
        evidence=[
            embedded("Allocable share of W-2 wages from the trade, business, or")
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_25",
    type="money",
    mode="user_entry",
)
def trade_b_allocable_share_w2_wages(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    _l2 = field(context, "federal.source_documents.f8995a.page_1.field_19", type="money")
    if _l2 is None:
        return no_value(evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    if _l2 <= dollars(0):
        return value(dollars(0), evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    val = fact(
        context,
        "allocable_share_w2_wages.trade_or_business_b",
        type="money",
        label="Allocable share of W-2 wages from the trade, business, or aggregation",
    )
    if val is None:
        return no_value(evidence=[embedded("Allocable share of W-2 wages from the trade, business, or")])
    if field(context, "federal.source_documents.f8995a.page_1.field_9", type="boolean") is True and _ti < _thr + _rng:
        val = round_cents(val * (1 - ((_ti - _thr) / _rng)))
    return value(
        val,
        evidence=[
            embedded("Allocable share of W-2 wages from the trade, business, or")
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_26",
    type="money",
    mode="user_entry",
)
def trade_c_allocable_share_w2_wages(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    _l2 = field(context, "federal.source_documents.f8995a.page_1.field_20", type="money")
    if _l2 is None:
        return no_value(evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    if _l2 <= dollars(0):
        return value(dollars(0), evidence=[embedded('Allocable share of W-2 wages from the trade, business, or')])
    val = fact(
        context,
        "allocable_share_w2_wages.trade_or_business_c",
        type="money",
        label="Allocable share of W-2 wages from the trade, business, or aggregation",
    )
    if val is None:
        return no_value(evidence=[embedded("Allocable share of W-2 wages from the trade, business, or")])
    if field(context, "federal.source_documents.f8995a.page_1.field_14", type="boolean") is True and _ti < _thr + _rng:
        val = round_cents(val * (1 - ((_ti - _thr) / _rng)))
    return value(
        val,
        evidence=[
            embedded("Allocable share of W-2 wages from the trade, business, or")
        ],
    )

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_27",
    type="money",
    mode="calculated",
    provides="w2_wages_50_percent",
)
def trade_a_w2_wages_50_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 4 by 50% (0.50)')])
    line_4 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_24",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 4 by 50% (0.50)")
    return value(round_cents(line_4 * 0.50), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_28",
    type="money",
    mode="calculated",
    provides="w2_wages_50_percent_b",
)
def trade_b_w2_wages_50_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 4 by 50% (0.50)')])
    line_4 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_25",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 4 by 50% (0.50)")
    return value(round_cents(line_4 * 0.50), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_29",
    type="money",
    mode="calculated",
    provides="w2_wages_50_percent_c",
)
def trade_c_w2_wages_50_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 4 by 50% (0.50)')])
    line_4 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_26",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 4 by 50% (0.50)")
    return value(round_cents(line_4 * 0.50), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_30",
    type="money",
    mode="calculated",
    provides="w2_wages_25_percent",
)
def trade_a_w2_wages_25_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 4 by 25% (0.25)')])
    line_4 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_24",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 4 by 25% (0.25)")
    return value(round_cents(line_4 * 0.25), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_31",
    type="money",
    mode="calculated",
    provides="w2_wages_25_percent_b",
)
def trade_b_w2_wages_25_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 4 by 25% (0.25)')])
    line_4 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_25",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 4 by 25% (0.25)")
    return value(round_cents(line_4 * 0.25), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_32",
    type="money",
    mode="calculated",
    provides="w2_wages_25_percent_c",
)
def trade_c_w2_wages_25_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 4 by 25% (0.25)')])
    line_4 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_26",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 4 by 25% (0.25)")
    return value(round_cents(line_4 * 0.25), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_33",
    type="money",
    mode="user_entry"
)
def trade_a_allocable_share_ubia(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
    if _ti <= _thr:
        return no_value(evidence=[embedded('acquisition (UBIA) of all qualified property')])
    _l2 = field(context, "federal.source_documents.f8995a.page_1.field_18", type="money")
    if _l2 is None:
        return no_value(evidence=[embedded('acquisition (UBIA) of all qualified property')])
    if _l2 <= dollars(0):
        return value(dollars(0), evidence=[embedded('acquisition (UBIA) of all qualified property')])
    val = fact(
        context,
        "allocable_share_ubia.trade_a",
        type="money",
        label="Allocable share of the unadjusted basis immediately after acquisition (UBIA) of all qualified property",
    )
    if val is None:
        return no_value(evidence=[embedded("acquisition (UBIA) of all qualified property")])
    if field(context, "federal.source_documents.f8995a.page_1.field_4", type="boolean") is True and _ti < _thr + _rng:
        val = round_cents(val * (1 - ((_ti - _thr) / _rng)))
    return value(
        val,
        evidence=[
            embedded("acquisition (UBIA) of all qualified property")
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_34",
    type="money",
    mode="user_entry"
)
def trade_b_allocable_share_ubia(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
    if _ti <= _thr:
        return no_value(evidence=[embedded('acquisition (UBIA) of all qualified property')])
    _l2 = field(context, "federal.source_documents.f8995a.page_1.field_19", type="money")
    if _l2 is None:
        return no_value(evidence=[embedded('acquisition (UBIA) of all qualified property')])
    if _l2 <= dollars(0):
        return value(dollars(0), evidence=[embedded('acquisition (UBIA) of all qualified property')])
    val = fact(
        context,
        "allocable_share_ubia.trade_b",
        type="money",
        label="Allocable share of the unadjusted basis immediately after acquisition (UBIA) of all qualified property",
    )
    if val is None:
        return no_value(evidence=[embedded("acquisition (UBIA) of all qualified property")])
    if field(context, "federal.source_documents.f8995a.page_1.field_9", type="boolean") is True and _ti < _thr + _rng:
        val = round_cents(val * (1 - ((_ti - _thr) / _rng)))
    return value(
        val,
        evidence=[
            embedded("acquisition (UBIA) of all qualified property")
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_35",
    type="money",
    mode="user_entry"
)
def trade_c_allocable_share_ubia(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _rng = dollars(100000) if _st == "married_filing_jointly" else dollars(50000)
    if _ti <= _thr:
        return no_value(evidence=[embedded('acquisition (UBIA) of all qualified property')])
    _l2 = field(context, "federal.source_documents.f8995a.page_1.field_20", type="money")
    if _l2 is None:
        return no_value(evidence=[embedded('acquisition (UBIA) of all qualified property')])
    if _l2 <= dollars(0):
        return value(dollars(0), evidence=[embedded('acquisition (UBIA) of all qualified property')])
    val = fact(
        context,
        "allocable_share_ubia.trade_c",
        type="money",
        label="Allocable share of the unadjusted basis immediately after acquisition (UBIA) of all qualified property",
    )
    if val is None:
        return no_value(evidence=[embedded("acquisition (UBIA) of all qualified property")])
    if field(context, "federal.source_documents.f8995a.page_1.field_14", type="boolean") is True and _ti < _thr + _rng:
        val = round_cents(val * (1 - ((_ti - _thr) / _rng)))
    return value(
        val,
        evidence=[
            embedded("acquisition (UBIA) of all qualified property")
        ],
    )

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_36",
    type="money",
    mode="calculated",
    provides="ubia_2_point_5_percent",
)
def trade_a_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 7 by 2.5% (0.025)')])
    line_7 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_33",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 7 by 2.5% (0.025)")
    return value(round_cents(line_7 * 0.025), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_37",
    type="money",
    mode="calculated",
    provides="ubia_2_point_5_percent_b",
)
def trade_b_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 7 by 2.5% (0.025)')])
    line_7 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_34",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 7 by 2.5% (0.025)")
    return value(round_cents(line_7 * 0.025), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_38",
    type="money",
    mode="calculated",
    provides="ubia_2_point_5_percent_c",
)
def trade_c_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Multiply line 7 by 2.5% (0.025)')])
    line_7 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_35",
        type="money",
        blank="zero",
    )
    src = embedded("Multiply line 7 by 2.5% (0.025)")
    return value(round_cents(line_7 * 0.025), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_39",
    type="money",
    mode="calculated",
    provides="w2_wages_25_percent_plus_ubia_2_point_5_percent",
)
def trade_a_w2_wages_25_percent_plus_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Add lines 6 and 8')])
    line_6 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_30",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_36",
        type="money",
        blank="zero",
    )
    src = embedded("Add lines 6 and 8")
    return value(line_6 + line_8, evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_40",
    type="money",
    mode="calculated",
    provides="w2_wages_25_percent_plus_ubia_2_point_5_percent_b",
)
def trade_b_w2_wages_25_percent_plus_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Add lines 6 and 8')])
    line_6 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_31",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_37",
        type="money",
        blank="zero",
    )
    src = embedded("Add lines 6 and 8")
    return value(line_6 + line_8, evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_41",
    type="money",
    mode="calculated",
    provides="w2_wages_25_percent_plus_ubia_2_point_5_percent_c",
)
def trade_c_w2_wages_25_percent_plus_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Add lines 6 and 8')])
    line_6 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_32",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_38",
        type="money",
        blank="zero",
    )
    src = embedded("Add lines 6 and 8")
    return value(line_6 + line_8, evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_42",
    type="money",
    mode="calculated",
    provides="greater_of_w2_wages_50_percent_or_w2_wages_25_percent_plus_ubia_2_point_5_percent",
)
def trade_a_greater_of_w2_wages_50_percent_or_w2_wages_25_percent_plus_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Enter the greater of line 5 or line 9')])
    line_5 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_27",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_39",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the greater of line 5 or line 9")
    return value(max(line_5, line_9), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_43",
    type="money",
    mode="calculated",
    provides="greater_of_w2_wages_50_percent_or_w2_wages_25_percent_plus_ubia_2_point_5_percent_b",
)
def trade_b_greater_of_w2_wages_50_percent_or_w2_wages_25_percent_plus_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Enter the greater of line 5 or line 9')])
    line_5 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_28",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_40",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the greater of line 5 or line 9")
    return value(max(line_5, line_9), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_44",
    type="money",
    mode="calculated",
    provides="greater_of_w2_wages_50_percent_or_w2_wages_25_percent_plus_ubia_2_point_5_percent_c",
)
def trade_c_greater_of_w2_wages_50_percent_or_w2_wages_25_percent_plus_ubia_2_point_5_percent(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('Enter the greater of line 5 or line 9')])
    line_5 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_29",
        type="money",
        blank="zero",
    )
    line_9 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_41",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the greater of line 5 or line 9")
    return value(max(line_5, line_9), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_45",
    type="money",
    mode="calculated",
    provides="w2_wage_and_ubia_limitation",
)
def trade_a_w2_wage_and_ubia_limitation(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('smaller of line 3 or line 10')])
    line_3 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_21",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_42",
        type="money",
        blank="zero",
    )
    src = embedded("smaller of line 3 or line 10")
    return value(min(line_3, line_10), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_46",
    type="money",
    mode="calculated",
    provides="w2_wage_and_ubia_limitation_b",
)
def trade_b_w2_wage_and_ubia_limitation(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('smaller of line 3 or line 10')])
    line_3 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_22",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_43",
        type="money",
        blank="zero",
    )
    src = embedded("smaller of line 3 or line 10")
    return value(min(line_3, line_10), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_47",
    type="money",
    mode="calculated",
    provides="w2_wage_and_ubia_limitation_c",
)
def trade_c_w2_wage_and_ubia_limitation(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        return no_value(evidence=[embedded('smaller of line 3 or line 10')])
    line_3 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_23",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_44",
        type="money",
        blank="zero",
    )
    src = embedded("smaller of line 3 or line 10")
    return value(min(line_3, line_10), evidence=[src])

@field_rule(target="federal.source_documents.f8995a.page_1.field_48", type="money", mode="copied")
def trade_a_phased_in_reduction(context):
    ev = [embedded("Phased-in reduction. Enter the amount from line 26, if any")]
    val = field(context, "federal.source_documents.f8995a.page_2.field_33", type="money")
    if val is None:
        return no_value(evidence=ev)
    return value(val, evidence=ev)


@field_rule(target="federal.source_documents.f8995a.page_1.field_49", type="money", mode="copied")
def trade_b_phased_in_reduction(context):
    ev = [embedded("Phased-in reduction. Enter the amount from line 26, if any")]
    val = field(context, "federal.source_documents.f8995a.page_2.field_34", type="money")
    if val is None:
        return no_value(evidence=ev)
    return value(val, evidence=ev)


@field_rule(target="federal.source_documents.f8995a.page_1.field_50", type="money", mode="copied")
def trade_c_phased_in_reduction(context):
    ev = [embedded("Phased-in reduction. Enter the amount from line 26, if any")]
    val = field(context, "federal.source_documents.f8995a.page_2.field_35", type="money")
    if val is None:
        return no_value(evidence=ev)
    return value(val, evidence=ev)

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_51",
    type="money",
    mode="calculated",
    provides="qbi_deduction_before_patron_reduction",
)
def trade_a_qbi_deduction_before_patron_reduction(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        _l3 = field(context, "federal.source_documents.f8995a.page_1.field_21", type="money")
        if _l3 is None:
            return no_value(evidence=[embedded("Enter the greater of line 11 or line 12")])
        return value(_l3, evidence=[embedded("Enter the greater of line 11 or line 12")])
    line_11 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_45",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_48",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the greater of line 11 or line 12")
    return value(max(line_11, line_12), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_52",
    type="money",
    mode="calculated",
    provides="qbi_deduction_before_patron_reduction_b",
)
def trade_b_qbi_deduction_before_patron_reduction(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        _l3 = field(context, "federal.source_documents.f8995a.page_1.field_22", type="money")
        if _l3 is None:
            return no_value(evidence=[embedded("Enter the greater of line 11 or line 12")])
        return value(_l3, evidence=[embedded("Enter the greater of line 11 or line 12")])
    line_11 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_46",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_49",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the greater of line 11 or line 12")
    return value(max(line_11, line_12), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_53",
    type="money",
    mode="calculated",
    provides="qbi_deduction_before_patron_reduction_c",
)
def trade_c_qbi_deduction_before_patron_reduction(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    if _ti <= _thr:
        _l3 = field(context, "federal.source_documents.f8995a.page_1.field_23", type="money")
        if _l3 is None:
            return no_value(evidence=[embedded("Enter the greater of line 11 or line 12")])
        return value(_l3, evidence=[embedded("Enter the greater of line 11 or line 12")])
    line_11 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_47",
        type="money",
        blank="zero",
    )
    line_12 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_50",
        type="money",
        blank="zero",
    )
    src = embedded("Enter the greater of line 11 or line 12")
    return value(max(line_11, line_12), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_54",
    type="money",
    mode="user_entry",
)
def trade_a_patron_reduction(context):
    src = embedded("Enter the amount from Schedule D (Form 8995-A), line 6, if any")
    is_patron = field(
        context,
        "federal.source_documents.f8995a.page_1.field_7",
        type="boolean",
    )
    if not is_patron:
        return value(dollars(0), evidence=[src])
    val = fact(
        context,
        "patron_reduction.trade_a",
        type="money",
        label="Patron reduction for trade or business A",
        description="Amount from Schedule D (Form 8995-A), line 6, for trade or business A",
    )
    return value(val, evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_55",
    type="money",
    mode="user_entry",
)
def trade_b_patron_reduction(context):
    src = embedded("Enter the amount from Schedule D (Form 8995-A), line 6, if any")
    is_patron = field(
        context,
        "federal.source_documents.f8995a.page_1.field_12",
        type="boolean",
    )
    if not is_patron:
        return value(dollars(0), evidence=[src])
    val = fact(
        context,
        "patron_reduction.trade_b",
        type="money",
        label="Patron reduction for trade or business B",
        description="Amount from Schedule D (Form 8995-A), line 6, for trade or business B",
    )
    return value(val, evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_56",
    type="money",
    mode="user_entry",
)
def trade_c_patron_reduction(context):
    src = embedded("Enter the amount from Schedule D (Form 8995-A), line 6, if any")
    is_patron = field(
        context,
        "federal.source_documents.f8995a.page_1.field_17",
        type="boolean",
    )
    if not is_patron:
        return value(dollars(0), evidence=[src])
    val = fact(
        context,
        "patron_reduction.trade_c",
        type="money",
        label="Patron reduction for trade or business C",
        description="Amount from Schedule D (Form 8995-A), line 6, for trade or business C",
    )
    return value(val, evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_57",
    type="money",
    mode="calculated",
    provides="qualified_business_income_component_a",
)
def trade_a_qualified_business_income_component(context):
    line_13 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_51",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_54",
        type="money",
        blank="zero",
    )
    source = embedded("Qualified business income component. Subtract line 14 from line 13")
    instr = instruction(
        "federal.source_documents.i8995a.section_0015",
        "If zero or less, enter zero.",
    )
    result = max(dollars(0), line_13 - line_14)
    return value(result, evidence=[source, instr])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_58",
    type="money",
    mode="calculated",
    provides="qualified_business_income_component_b",
)
def trade_b_qualified_business_income_component(context):
    line_13 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_52",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_55",
        type="money",
        blank="zero",
    )
    source = embedded("Qualified business income component. Subtract line 14 from line 13")
    instr = instruction(
        "federal.source_documents.i8995a.section_0015",
        "If zero or less, enter zero.",
    )
    result = max(dollars(0), line_13 - line_14)
    return value(result, evidence=[source, instr])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_59",
    type="money",
    mode="calculated",
    provides="qualified_business_income_component_c",
)
def trade_c_qualified_business_income_component(context):
    line_13 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_53",
        type="money",
        blank="zero",
    )
    line_14 = field(
        context,
        "federal.source_documents.f8995a.page_1.field_56",
        type="money",
        blank="zero",
    )
    source = embedded("Qualified business income component. Subtract line 14 from line 13")
    instr = instruction(
        "federal.source_documents.i8995a.section_0015",
        "If zero or less, enter zero.",
    )
    result = max(dollars(0), line_13 - line_14)
    return value(result, evidence=[source, instr])

@field_rule(
    target="federal.source_documents.f8995a.page_1.field_60",
    type="money",
    mode="calculated",
    provides="total_qualified_business_income_component",
)
def total_qualified_business_income_component(context):
    line_15a = field(
        context,
        "federal.source_documents.f8995a.page_1.field_57",
        type="money",
        blank="zero",
    )
    line_15b = field(
        context,
        "federal.source_documents.f8995a.page_1.field_58",
        type="money",
        blank="zero",
    )
    line_15c = field(
        context,
        "federal.source_documents.f8995a.page_1.field_59",
        type="money",
        blank="zero",
    )
    source = instruction(
        "federal.source_documents.i8995a.section_0015",
        "Line 16. Add all amounts reported on line 15.",
    )
    return value(line_15a + line_15b + line_15c, evidence=[source])


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_61",
    type="text",
    mode="informational",
)
def total_qbi_component_info_column_b(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_1.field_62",
    type="text",
    mode="informational",
)
def total_qbi_component_info_column_c(context):
    return None

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_1",
    type="money",
    mode="copied",
)
def trade_a_enter_amounts_from_line_3(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('17 Enter the amounts from line 3 17')])
    _l3 = field(context, "federal.source_documents.f8995a.page_1.field_21", type="money")
    _l10 = field(context, "federal.source_documents.f8995a.page_1.field_42", type="money")
    if _l3 is None or _l10 is None or _l10 >= _l3:
        return no_value(evidence=[embedded('17 Enter the amounts from line 3 17')])
    val = field(
        context,
        "federal.source_documents.f8995a.page_1.field_21",
        type="money",
    )
    return value(
        val,
        evidence=[
            embedded("17 Enter the amounts from line 3 17")
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_2",
    type="money",
    mode="copied",
)
def trade_b_enter_amounts_from_line_3(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('17 Enter the amounts from line 3 17')])
    _l3 = field(context, "federal.source_documents.f8995a.page_1.field_22", type="money")
    _l10 = field(context, "federal.source_documents.f8995a.page_1.field_43", type="money")
    if _l3 is None or _l10 is None or _l10 >= _l3:
        return no_value(evidence=[embedded('17 Enter the amounts from line 3 17')])
    val = field(
        context,
        "federal.source_documents.f8995a.page_1.field_22",
        type="money",
    )
    return value(
        val,
        evidence=[
            embedded("17 Enter the amounts from line 3 17")
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_3",
    type="money",
    mode="copied",
)
def trade_c_enter_amounts_from_line_3(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('17 Enter the amounts from line 3 17')])
    _l3 = field(context, "federal.source_documents.f8995a.page_1.field_23", type="money")
    _l10 = field(context, "federal.source_documents.f8995a.page_1.field_44", type="money")
    if _l3 is None or _l10 is None or _l10 >= _l3:
        return no_value(evidence=[embedded('17 Enter the amounts from line 3 17')])
    val = field(
        context,
        "federal.source_documents.f8995a.page_1.field_23",
        type="money",
    )
    return value(
        val,
        evidence=[
            embedded("17 Enter the amounts from line 3 17")
        ],
    )

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_4",
    type="money",
    mode="copied"
)
def trade_a_enter_amounts_from_line_10(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('18 Enter the amounts from line 10 18')])
    _l3 = field(context, "federal.source_documents.f8995a.page_1.field_21", type="money")
    _l10 = field(context, "federal.source_documents.f8995a.page_1.field_42", type="money")
    if _l3 is None or _l10 is None or _l10 >= _l3:
        return no_value(evidence=[embedded('18 Enter the amounts from line 10 18')])
    val = field(
        context,
        "federal.source_documents.f8995a.page_1.field_42",
        type="money"
    )
    return value(
        val,
        evidence=[
            embedded("18 Enter the amounts from line 10 18")
        ]
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_5",
    type="money",
    mode="copied"
)
def trade_b_enter_amounts_from_line_10(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('18 Enter the amounts from line 10 18')])
    _l3 = field(context, "federal.source_documents.f8995a.page_1.field_22", type="money")
    _l10 = field(context, "federal.source_documents.f8995a.page_1.field_43", type="money")
    if _l3 is None or _l10 is None or _l10 >= _l3:
        return no_value(evidence=[embedded('18 Enter the amounts from line 10 18')])
    val = field(
        context,
        "federal.source_documents.f8995a.page_1.field_43",
        type="money"
    )
    return value(
        val,
        evidence=[
            embedded("18 Enter the amounts from line 10 18")
        ]
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_6",
    type="money",
    mode="copied"
)
def trade_c_enter_amounts_from_line_10(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('18 Enter the amounts from line 10 18')])
    _l3 = field(context, "federal.source_documents.f8995a.page_1.field_23", type="money")
    _l10 = field(context, "federal.source_documents.f8995a.page_1.field_44", type="money")
    if _l3 is None or _l10 is None or _l10 >= _l3:
        return no_value(evidence=[embedded('18 Enter the amounts from line 10 18')])
    val = field(
        context,
        "federal.source_documents.f8995a.page_1.field_44",
        type="money"
    )
    return value(
        val,
        evidence=[
            embedded("18 Enter the amounts from line 10 18")
        ]
    )

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_7",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_excess_qbi",
)
def trade_a_phased_in_reduction_excess_qbi(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_1", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_4", type="money") is None:
        return no_value(evidence=[embedded('19 Subtract line 18 from line 17 19')])
    line_17 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_4",
        type="money",
        blank="zero",
    )
    src = embedded("19 Subtract line 18 from line 17 19")
    return value(max(dollars(0), line_17 - line_18), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_8",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_excess_qbi_b",
)
def trade_b_phased_in_reduction_excess_qbi(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_2", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_5", type="money") is None:
        return no_value(evidence=[embedded('19 Subtract line 18 from line 17 19')])
    line_17 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_5",
        type="money",
        blank="zero",
    )
    src = embedded("19 Subtract line 18 from line 17 19")
    return value(max(dollars(0), line_17 - line_18), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_9",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_excess_qbi_c",
)
def trade_c_phased_in_reduction_excess_qbi(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_3", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_6", type="money") is None:
        return no_value(evidence=[embedded('19 Subtract line 18 from line 17 19')])
    line_17 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_18 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_6",
        type="money",
        blank="zero",
    )
    src = embedded("19 Subtract line 18 from line 17 19")
    return value(max(dollars(0), line_17 - line_18), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_10",
    type="money",
    mode="calculated",
    provides="f8995a_taxable_income_before_qbi_deduction_line_20",
)
def line_20_taxable_income_before_qbi_deduction(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('Taxable income before qualified business income deduction')])
    _c17a = field(context, "federal.source_documents.f8995a.page_2.field_1", type="money")
    _c17b = field(context, "federal.source_documents.f8995a.page_2.field_2", type="money")
    _c17c = field(context, "federal.source_documents.f8995a.page_2.field_3", type="money")
    if _c17a is None and _c17b is None and _c17c is None:
        return no_value(evidence=[embedded('Taxable income before qualified business income deduction')])
    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    deduction = semantic_value(
        context, "standard_deduction_or_itemized_deductions", type="money", blank="zero"
    )
    schedule_1a = semantic_value(
        context, "federal.schedule1a.line_38", type="money", blank="zero"
    )
    src = instruction(
        "federal.source_documents.i8995a.section_0009",
        "Form 1040 or 1040-SR filers: Form 1040 or 1040-SR, line 11a,\nminus lines 12e and 13b.",
    )
    line_src = instruction(
        "federal.source_documents.i8995a.section_0016",
        "Line 20. See Taxable income before QBI deduction, earlier.",
    )
    return value(
        max(dollars(0), agi - deduction - schedule_1a),
        evidence=[embedded("Taxable income before qualified business income deduction"), src, line_src],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_11",
    type="text",
    mode="informational",
)
def line_20_info_column_b(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_12",
    type="text",
    mode="informational",
)
def line_20_info_column_c(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_13",
    type="text",
    mode="informational",
)
def line_20_info_column_d(context):
    return None

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_14",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_threshold"
)
def phased_in_reduction_threshold(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('Threshold. Enter $197,300 ($394,600 if')])
    _c17a = field(context, "federal.source_documents.f8995a.page_2.field_1", type="money")
    _c17b = field(context, "federal.source_documents.f8995a.page_2.field_2", type="money")
    _c17c = field(context, "federal.source_documents.f8995a.page_2.field_3", type="money")
    if _c17a is None and _c17b is None and _c17c is None:
        return no_value(evidence=[embedded('Threshold. Enter $197,300 ($394,600 if')])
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
    src = embedded("Threshold. Enter $197,300 ($394,600 if")
    if status == "married_filing_jointly":
        return value(dollars(394600), evidence=[src])
    return value(dollars(197300), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_15",
    type="text",
    mode="informational"
)
def phased_in_reduction_threshold_info_column_b(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_16",
    type="text",
    mode="informational"
)
def phased_in_reduction_threshold_info_column_c(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_17",
    type="text",
    mode="informational"
)
def phased_in_reduction_threshold_info_column_d(context):
    return None

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_18",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_taxable_income_excess_over_threshold",
)
def phased_in_reduction_taxable_income_excess_over_threshold(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('Subtract line 21 from line 20')])
    _c17a = field(context, "federal.source_documents.f8995a.page_2.field_1", type="money")
    _c17b = field(context, "federal.source_documents.f8995a.page_2.field_2", type="money")
    _c17c = field(context, "federal.source_documents.f8995a.page_2.field_3", type="money")
    if _c17a is None and _c17b is None and _c17c is None:
        return no_value(evidence=[embedded('Subtract line 21 from line 20')])
    line_20 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_10",
        type="money",
        blank="zero",
    )
    line_21 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_14",
        type="money",
        blank="zero",
    )
    src = embedded("Subtract line 21 from line 20")
    return value(max(dollars(0), line_20 - line_21), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_19",
    type="money",
    mode="informational",
)
def phased_in_reduction_excess_taxable_income_info_column_b(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_20",
    type="money",
    mode="informational",
)
def phased_in_reduction_excess_taxable_income_info_column_c(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_21",
    type="money",
    mode="informational",
)
def phased_in_reduction_excess_taxable_income_info_column_d(context):
    return None

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_22",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_phase_in_range",
)
def phased_in_reduction_phase_in_range(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('Phase-in range. Enter $50,000 ($100,000 if')])
    _c17a = field(context, "federal.source_documents.f8995a.page_2.field_1", type="money")
    _c17b = field(context, "federal.source_documents.f8995a.page_2.field_2", type="money")
    _c17c = field(context, "federal.source_documents.f8995a.page_2.field_3", type="money")
    if _c17a is None and _c17b is None and _c17c is None:
        return no_value(evidence=[embedded('Phase-in range. Enter $50,000 ($100,000 if')])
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
    src = embedded("Phase-in range. Enter $50,000 ($100,000 if")
    if status == "married_filing_jointly":
        return value(dollars(100000), evidence=[src])
    return value(dollars(50000), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_23",
    type="money",
    mode="informational",
)
def phased_in_reduction_phase_in_range_info_column_b(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_24",
    type="money",
    mode="informational",
)
def phased_in_reduction_phase_in_range_info_column_c(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_25",
    type="money",
    mode="informational",
)
def phased_in_reduction_phase_in_range_info_column_d(context):
    return None

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_26",
    type="rate",
    mode="calculated",
    provides="phased_in_reduction_phase_in_percentage",
)
def phased_in_reduction_phase_in_percentage(context):
    _ti = field(context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero")
    _st = choice(context, "filing_status", label="Filing status", options={"head_of_household": "Head of household", "married_filing_jointly": "Married filing jointly", "married_filing_separately": "Married filing separately", "qualifying_surviving_spouse": "Qualifying surviving spouse", "single": "Single"})
    _thr = dollars(394600) if _st == "married_filing_jointly" else dollars(197300)
    _top = dollars(494600) if _st == "married_filing_jointly" else dollars(247300)
    if _ti <= _thr or _ti >= _top:
        return no_value(evidence=[embedded('Phase-in percentage. Divide line 22 by line 23')])
    _c17a = field(context, "federal.source_documents.f8995a.page_2.field_1", type="money")
    _c17b = field(context, "federal.source_documents.f8995a.page_2.field_2", type="money")
    _c17c = field(context, "federal.source_documents.f8995a.page_2.field_3", type="money")
    if _c17a is None and _c17b is None and _c17c is None:
        return no_value(evidence=[embedded('Phase-in percentage. Divide line 22 by line 23')])
    line_22 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_18",
        type="money",
        blank="zero",
    )
    line_23 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_22",
        type="money",
    )
    src = embedded("Phase-in percentage. Divide line 22 by line 23")
    if line_23 is None or line_23 == 0 or line_22 == 0:
        return value(0, evidence=[src])
    return value(line_22 / line_23, evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_27",
    type="text",
    mode="informational",
)
def phased_in_reduction_phase_in_percentage_info_column_b(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_28",
    type="text",
    mode="informational",
)
def phased_in_reduction_phase_in_percentage_info_column_c(context):
    return None


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_29",
    type="text",
    mode="informational",
)
def phased_in_reduction_phase_in_percentage_info_column_d(context):
    return None

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_30",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_total",
)
def trade_a_phased_in_reduction_total(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_7", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_26", type="rate") is None:
        return no_value(evidence=[embedded('Total phase-in reduction. Multiply line 19 by line 24')])
    line_19 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_7",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_26",
        type="rate",
    )
    src = embedded("Total phase-in reduction. Multiply line 19 by line 24")
    rate_val = 0 if line_24 is None else line_24
    return value(round_cents(line_19 * rate_val), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_31",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_total_b",
)
def trade_b_phased_in_reduction_total(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_8", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_26", type="rate") is None:
        return no_value(evidence=[embedded('Total phase-in reduction. Multiply line 19 by line 24')])
    line_19 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_8",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_26",
        type="rate",
    )
    src = embedded("Total phase-in reduction. Multiply line 19 by line 24")
    rate_val = 0 if line_24 is None else line_24
    return value(round_cents(line_19 * rate_val), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_32",
    type="money",
    mode="calculated",
    provides="phased_in_reduction_total_c",
)
def trade_c_phased_in_reduction_total(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_9", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_26", type="rate") is None:
        return no_value(evidence=[embedded('Total phase-in reduction. Multiply line 19 by line 24')])
    line_19 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_9",
        type="money",
        blank="zero",
    )
    line_24 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_26",
        type="rate",
    )
    src = embedded("Total phase-in reduction. Multiply line 19 by line 24")
    rate_val = 0 if line_24 is None else line_24
    return value(round_cents(line_19 * rate_val), evidence=[src])

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_33",
    type="money",
    mode="calculated",
    provides="qbi_after_phased_in_reduction",
)
def trade_a_qbi_after_phased_in_reduction_line_26(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_1", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_30", type="money") is None:
        return no_value(evidence=[embedded('Qualified business income after phase-in reduction. Subtract line 25 from line 17. Enter this amount here and on line 12, for the corresponding trade or business')])
    line_17 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_1",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_30",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Qualified business income after phase-in reduction. Subtract line 25 from line 17. Enter this amount here and on line 12, for the corresponding trade or business"
    )
    return value(line_17 - line_25, evidence=[source])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_34",
    type="money",
    mode="calculated",
    provides="qbi_after_phased_in_reduction_b",
)
def trade_b_qbi_after_phased_in_reduction_line_26(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_2", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_31", type="money") is None:
        return no_value(evidence=[embedded('Qualified business income after phase-in reduction. Subtract line 25 from line 17. Enter this amount here and on line 12, for the corresponding trade or business')])
    line_17 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_2",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_31",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Qualified business income after phase-in reduction. Subtract line 25 from line 17. Enter this amount here and on line 12, for the corresponding trade or business"
    )
    return value(line_17 - line_25, evidence=[source])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_35",
    type="money",
    mode="calculated",
    provides="qbi_after_phased_in_reduction_c",
)
def trade_c_qbi_after_phased_in_reduction_line_26(context):
    if field(context, "federal.source_documents.f8995a.page_2.field_3", type="money") is None or field(context, "federal.source_documents.f8995a.page_2.field_32", type="money") is None:
        return no_value(evidence=[embedded('Qualified business income after phase-in reduction. Subtract line 25 from line 17. Enter this amount here and on line 12, for the corresponding trade or business')])
    line_17 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_3",
        type="money",
        blank="zero",
    )
    line_25 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_32",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Qualified business income after phase-in reduction. Subtract line 25 from line 17. Enter this amount here and on line 12, for the corresponding trade or business"
    )
    return value(line_17 - line_25, evidence=[source])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_36",
    type="money",
    mode="copied",
)
def total_qbi_component_from_line_16(context):
    val = field(
        context, "federal.source_documents.f8995a.page_1.field_60", type="money"
    )
    return value(
        val,
        evidence=[
            embedded(
                "Total qualified business income component from all qualified trades,"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_37",
    type="money",
    mode="user_entry",
)
def qualified_reit_dividends_and_ptp_income_or_loss(context):
    val = fact(
        context,
        "qualified_reit_dividends_and_ptp_income_or_loss",
        type="money",
        label="Qualified REIT dividends and publicly traded partnership (PTP) income or (loss). See instructions",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Qualified REIT dividends and publicly traded partnership (PTP) income or"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_38",
    type="money",
    mode="user_entry",
)
def prior_year_reit_ptp_loss_carryforward(context):
    val = fact(
        context,
        "prior_year_qualified_reit_dividends_and_ptp_loss_carryforward",
        type="money",
        label="Qualified REIT dividends and PTP loss carryforward from prior years",
        description="Enter as a positive amount; the form subtracts it.",
    )
    if val is None:
        return no_value(
            evidence=[
                embedded(
                    "Qualified REIT dividends and PTP (loss) carryforward from prior years ."
                )
            ]
        )
    return value(
        abs(val),
        evidence=[
            embedded(
                "Qualified REIT dividends and PTP (loss) carryforward from prior years ."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_39",
    type="money",
    mode="calculated",
    provides="f8995a_total_qualified_reit_dividends_and_ptp_income",
)
def total_qualified_reit_dividends_and_ptp_income_line_30(context):
    line_28 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_37",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_38",
        type="money",
        blank="zero",
    )
    src1 = embedded(
        "Total qualified REIT dividends and PTP income. Combine lines 28 and 29. If"
    )
    src2 = embedded("less than zero, enter -0- .")
    return value(max(dollars(0), line_28 - line_29), evidence=[src1, src2])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_40",
    type="money",
    mode="calculated",
    provides="f8995a_reit_and_ptp_component",
)
def reit_and_ptp_component_line_31(context):
    line_30 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_39",
        type="money",
        blank="zero",
    )
    src = embedded("REIT and PTP component. Multiply line 30 by 20% (0.20) .")
    return value(round_cents(line_30 * 0.20), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_41",
    type="money",
    mode="calculated",
    provides="qbi_deduction_before_income_limitation",
)
def qbi_deduction_before_income_limitation_line_32(context):
    line_27 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_36",
        type="money",
        blank="zero",
    )
    line_31 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_40",
        type="money",
        blank="zero",
    )
    src = embedded(
        "Qualified business income deduction before the income limitation. Add lines 27 and 31 ."
    )
    return value(line_27 + line_31, evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_42",
    type="money",
    mode="calculated",
    provides="f8995a_taxable_income_before_qbi_deduction",
)
def line_33_taxable_income_before_qbi_deduction(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money", blank="zero")
    deduction = semantic_value(
        context, "standard_deduction_or_itemized_deductions", type="money", blank="zero"
    )
    schedule_1a = semantic_value(
        context, "federal.schedule1a.line_38", type="money", blank="zero"
    )
    src = instruction(
        "federal.source_documents.i8995a.section_0009",
        "Form 1040 or 1040-SR filers: Form 1040 or 1040-SR, line 11a,\nminus lines 12e and 13b.",
    )
    return value(
        max(dollars(0), agi - deduction - schedule_1a),
        evidence=[
            embedded("Taxable income before qualified business income deduction"),
            src,
        ],
    )

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_43",
    type="money",
    mode="calculated",
    provides="f8995a_net_capital_gain_plus_qualified_dividends",
)
def line_34_net_capital_gain_plus_qualified_dividends(context):
    src_form = embedded("Enter your net capital gain, if any, increased by any qualified dividends (see")
    src_line = instruction(
        "federal.source_documents.i8995a.section_0017",
        "Line 34. Enter the amount from your tax return as follows.",
    )
    src_sched_d = instruction(
        "federal.source_documents.i8995a.section_0017",
        "Schedule D (Form 1040), line 15 or 16, unless line 15 or 16 is zero or",
    )
    src_7a = instruction(
        "federal.source_documents.i8995a.section_0017",
        "reported on Form 1040, 1040-SR, or 1040-NR, line 7a. If you file",
    )
    qualified_dividends = fact(
        context,
        "qualified_dividends",
        type="money",
        label="Qualified dividends",
        description="Qualified dividends reported on Form 1040 or 1040-SR, line 3a",
    )
    qd = dollars(0) if qualified_dividends is None else qualified_dividends
    line_15 = semantic_value(context, "net_long_term_capital_gain_or_loss", type="money")
    line_16 = semantic_value(context, "net_capital_gain_or_loss", type="money")
    if line_15 is not None or line_16 is not None:
        l15 = dollars(0) if line_15 is None else line_15
        l16 = dollars(0) if line_16 is None else line_16
        if l15 > 0 and l16 > 0:
            net_gain = min(l15, l16)
        else:
            net_gain = dollars(0)
        return value(qd + net_gain, evidence=[src_form, src_line, src_sched_d])
    line_7a = semantic_value(context, "capital_gain_or_loss", type="money", blank="zero")
    net_gain = max(dollars(0), line_7a)
    return value(qd + net_gain, evidence=[src_form, src_line, src_7a])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_44",
    type="money",
    mode="calculated",
    provides="taxable_income_less_net_capital_gain_form8995a",
)
def line_35_taxable_income_less_net_capital_gain(context):
    line_33 = field(
        context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero"
    )
    line_34 = field(
        context, "federal.source_documents.f8995a.page_2.field_43", type="money", blank="zero"
    )
    src = embedded("Subtract line 34 from line 33. If zero or less, enter -0-")
    return value(max(dollars(0), line_33 - line_34), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_45",
    type="money",
    mode="calculated",
    provides="qbi_income_limitation",
)
def line_36_income_limitation(context):
    line_35 = field(
        context, "federal.source_documents.f8995a.page_2.field_44", type="money", blank="zero"
    )
    src = embedded("Income limitation. Multiply line 35 by 20% (0.20)")
    return value(round_cents(line_35 * 0.20), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_46",
    type="money",
    mode="calculated",
    provides="qbi_deduction_before_dpad",
)
def line_37_qbi_deduction_before_dpad(context):
    line_32 = field(
        context, "federal.source_documents.f8995a.page_2.field_41", type="money", blank="zero"
    )
    line_36 = field(
        context, "federal.source_documents.f8995a.page_2.field_45", type="money", blank="zero"
    )
    src = embedded("under section 199A(g). Enter the smaller of line 32 or line 36")
    return value(min(line_32, line_36), evidence=[src])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_47",
    type="money",
    mode="user_entry",
)
def line_38_dpad_from_cooperative(context):
    src1 = embedded(
        "DPAD under section 199A(g) allocated from an agricultural or horticultural cooperative. Don\u2019t enter"
    )
    src2 = embedded("more than line 33 minus line 37")
    entered = fact(
        context,
        "dpad_under_section_199a_g_allocated_from_coop",
        type="money",
        label="DPAD allocated from an agricultural or horticultural cooperative",
        description="Domestic production activities deduction under section 199A(g) allocated to you by a cooperative",
    )
    if entered is None:
        return no_value(evidence=[src1, src2])
    line_33 = field(
        context, "federal.source_documents.f8995a.page_2.field_42", type="money", blank="zero"
    )
    line_37 = field(
        context, "federal.source_documents.f8995a.page_2.field_46", type="money", blank="zero"
    )
    cap = max(dollars(0), line_33 - line_37)
    return value(min(entered, cap), evidence=[src1, src2])

@field_rule(
    target="federal.source_documents.f8995a.page_2.field_48",
    type="money",
    mode="calculated",
    provides="total_qualified_business_income_deduction",
)
def total_qualified_business_income_deduction(context):
    line_37 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_46",
        type="money",
        blank="zero",
    )
    line_38 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_47",
        type="money",
        blank="zero",
    )
    source = embedded("Total qualified business income deduction. Add lines 37 and 38")
    return value(line_37 + line_38, evidence=[source])


@field_rule(
    target="federal.source_documents.f8995a.page_2.field_49",
    type="money",
    mode="calculated",
    provides="f8995a_total_qualified_reit_dividends_and_ptp_loss_carryforward",
)
def total_qualified_reit_dividends_and_ptp_loss_carryforward(context):
    line_28 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_37",
        type="money",
        blank="zero",
    )
    line_29 = field(
        context,
        "federal.source_documents.f8995a.page_2.field_38",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Total qualified REIT dividends and PTP (loss) carryforward. Combine lines 28 and 29. If zero or"
    )
    instr = instruction(
        "federal.source_documents.i8995a.section_0017",
        "If the sum of lines 28 and 29 result in a loss (negative number), the loss must be carried forward to next year.",
    )
    net = line_28 - line_29
    if net < dollars(0):
        return value(abs(net), evidence=[source, instr])
    return value(dollars(0), evidence=[source, instr])
