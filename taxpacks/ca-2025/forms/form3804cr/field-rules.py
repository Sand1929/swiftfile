@field_rule(target="ca.source_documents.2025_3804_cr.page_1.field_1", type="text", mode="copied")
def ftb3804cr_taxpayer_name(context):
    ev = [
        embedded("Name(s) as shown on your California tax return (SMLLCs see instructions)"),
        instruction("ca.source_documents.2025_3804_cr_instructions.section_0008", "enter the name and ID of the owner of\nthe disregarded SMLLC."),
    ]
    name_540 = semantic_value(context, "taxpayer.name", type="text")
    if name_540 is not None and name_540 != "":
        fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
        if fs == "married_filing_jointly":
            sf = fact(context, "spouse_first_name", type="text", label="Spouse's/RDP's first name")
            sm = fact(context, "spouse.middle_initial", type="text", label="Spouse's/RDP's middle initial")
            sl = fact(context, "spouse_last_name", type="text", label="Spouse's/RDP's last name")
            sx = fact(context, "spouse.suffix", type="text", label="Spouse's/RDP's suffix")
            sp_name = ""
            if sf is not None and sf != "":
                sp_name = sf
            if sm is not None and sm != "":
                sp_name = (sp_name + " " + sm) if sp_name != "" else sm
            if sl is not None and sl != "":
                sp_name = (sp_name + " " + sl) if sp_name != "" else sl
            if sx is not None and sx != "":
                sp_name = (sp_name + " " + sx) if sp_name != "" else sx
            if sp_name != "":
                return value(name_540 + " and " + sp_name, evidence=ev)
        return value(name_540, evidence=ev)
    name_540nr = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
    if name_540nr is not None and name_540nr != "":
        fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
        if fs == "married_filing_jointly":
            sf = fact(context, "spouse_first_name", type="text", label="Spouse's/RDP's first name")
            sm = fact(context, "ca.form540nr.spouse.middle_initial", type="text", label="Spouse's/RDP's middle initial")
            sl = fact(context, "spouse_last_name", type="text", label="Spouse's/RDP's last name")
            sx = fact(context, "ca.form540nr.spouse.suffix", type="text", label="Spouse's/RDP's suffix")
            sp_name = ""
            if sf is not None and sf != "":
                sp_name = sf
            if sm is not None and sm != "":
                sp_name = (sp_name + " " + sm) if sp_name != "" else sm
            if sl is not None and sl != "":
                sp_name = (sp_name + " " + sl) if sp_name != "" else sl
            if sx is not None and sx != "":
                sp_name = (sp_name + " " + sx) if sp_name != "" else sx
            if sp_name != "":
                return value(name_540nr + " and " + sp_name, evidence=ev)
        return value(name_540nr, evidence=ev)
    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on your California tax return",
        description="If the qualified taxpayer is a disregarded SMLLC owned by an individual, fiduciary, estate, or trust subject to personal income tax, enter the owner's name.",
    )
    if name is None or name == "":
        return no_value(evidence=ev)
    return value(name, evidence=ev)


@field_rule(target="ca.source_documents.2025_3804_cr.page_1.field_2", type="choice", mode="choice")
def ftb3804cr_taxpayer_id_type_ssn_or_itin(context):
    id_type = choice(
        context,
        "taxpayer_id_type",
        label="Type of taxpayer identification number",
        description="Choose whether the identification number entered is an SSN or ITIN, or a FEIN.",
        options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"},
    )
    source = embedded("SSN or ITIN")
    if id_type == "ssn_or_itin":
        return value("ssn_or_itin", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3804_cr.page_1.field_3", type="choice", mode="choice")
def ftb3804cr_taxpayer_id_type_fein(context):
    id_type = choice(
        context,
        "taxpayer_id_type",
        label="Type of taxpayer identification number",
        description="Choose whether the identification number entered is an SSN or ITIN, or a FEIN.",
        options={"ssn_or_itin": "SSN or ITIN", "fein": "FEIN"},
    )
    source = embedded("FEIN")
    if id_type == "fein":
        return value("fein", evidence=[source])
    return no_value(evidence=[source])


@field_rule(target="ca.source_documents.2025_3804_cr.page_1.field_4", type="text", mode="user_entry")
def ftb3804cr_taxpayer_id_number(context):
    ev = [
        embedded("S S N or I T I N, F E I N (9 digits)."),
        instruction("ca.source_documents.2025_3804_cr_instructions.section_0008", "enter the name and ID of the owner of\nthe disregarded SMLLC."),
    ]
    if (
        semantic_value(context, "taxpayer.name", type="text") is not None
        or semantic_value(context, "tax_plus_additional_tax", type="money") is not None
    ):
        tin = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    elif (
        semantic_value(context, "ca.form540nr.taxpayer.name", type="text") is not None
        or semantic_value(context, "ca.form540nr.total_tax_before_credits", type="money") is not None
    ):
        tin = fact(context, "taxpayer_ssn", type="text", label="Your SSN or ITIN")
    else:
        tin = fact(
            context,
            "taxpayer_id",
            type="text",
            label="SSN or ITIN / FEIN",
            description="Your SSN, ITIN, or FEIN as shown on your California tax return. For a disregarded SMLLC, enter the owner's ID.",
        )
    if tin is None or tin == "":
        return no_value(evidence=ev)
    return value(tin, evidence=ev)

@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_5",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1a(context):
    val = fact(
        context,
        "electing_pte_name_a",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_6",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1a(context):
    val = fact(
        context,
        "electing_pte_id_a",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_7",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1a(context):
    val = fact(
        context,
        "pte_elective_tax_credit_a",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_8",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1b(context):
    val = fact(
        context,
        "electing_pte_name_b",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_9",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1b(context):
    val = fact(
        context,
        "electing_pte_id_b",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_10",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1b(context):
    val = fact(
        context,
        "pte_elective_tax_credit_b",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_11",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1c(context):
    val = fact(
        context,
        "electing_pte_name_c",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_12",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1c(context):
    val = fact(
        context,
        "electing_pte_id_c",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_13",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1c(context):
    val = fact(
        context,
        "pte_elective_tax_credit_c",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_14",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1d(context):
    val = fact(
        context,
        "electing_pte_name_d",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_15",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1d(context):
    val = fact(
        context,
        "electing_pte_id_d",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_16",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1d(context):
    val = fact(
        context,
        "pte_elective_tax_credit_d",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_17",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1e(context):
    val = fact(
        context,
        "electing_pte_name_e",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_18",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1e(context):
    val = fact(
        context,
        "electing_pte_id_e",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_19",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1e(context):
    val = fact(
        context,
        "pte_elective_tax_credit_e",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_20",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1f(context):
    val = fact(
        context,
        "electing_pte_name_f",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_21",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1f(context):
    val = fact(
        context,
        "electing_pte_id_f",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_22",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1f(context):
    val = fact(
        context,
        "pte_elective_tax_credit_f",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_23",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1g(context):
    val = fact(
        context,
        "electing_pte_name_g",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_24",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1g(context):
    val = fact(
        context,
        "electing_pte_id_g",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_25",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1g(context):
    val = fact(
        context,
        "pte_elective_tax_credit_g",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_26",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1h(context):
    val = fact(
        context,
        "electing_pte_name_h",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_27",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1h(context):
    val = fact(
        context,
        "electing_pte_id_h",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_28",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1h(context):
    val = fact(
        context,
        "pte_elective_tax_credit_h",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_29",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1i(context):
    val = fact(
        context,
        "electing_pte_name_i",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_30",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1i(context):
    val = fact(
        context,
        "electing_pte_id_i",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_31",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1i(context):
    val = fact(
        context,
        "pte_elective_tax_credit_i",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_32",
    type="text",
    mode="user_entry",
)
def electing_pte_name_line_1j(context):
    val = fact(
        context,
        "electing_pte_name_j",
        type="text",
        label="(a) Electing qualified pass-through entity (PTE) name",
    )
    return value(
        val,
        evidence=[
            embedded("Electing qualified pass-through entity (PTE) name")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_33",
    type="text",
    mode="user_entry",
)
def electing_pte_id_line_1j(context):
    val = fact(
        context,
        "electing_pte_id_j",
        type="text",
        label="(b) Entity identification number",
    )
    return value(
        val,
        evidence=[
            embedded("Entity identification number")
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_34",
    type="money",
    mode="user_entry",
)
def pte_elective_tax_credit_line_1j(context):
    val = fact(
        context,
        "pte_elective_tax_credit_j",
        type="money",
        label="(c) PTE elective tax credit(s)",
    )
    return value(
        val,
        evidence=[
            embedded("PTE elective tax credit(s)")
        ],
    )

@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_35",
    type="money",
    mode="calculated",
    provides="total_pte_elective_tax_credit",
)
def total_pte_elective_tax_credit_part_i_line_2(context):
    c_a = field(context, "ca.source_documents.2025_3804_cr.page_1.field_7", type="money", blank="zero")
    c_b = field(context, "ca.source_documents.2025_3804_cr.page_1.field_10", type="money", blank="zero")
    c_c = field(context, "ca.source_documents.2025_3804_cr.page_1.field_13", type="money", blank="zero")
    c_d = field(context, "ca.source_documents.2025_3804_cr.page_1.field_16", type="money", blank="zero")
    c_e = field(context, "ca.source_documents.2025_3804_cr.page_1.field_19", type="money", blank="zero")
    c_f = field(context, "ca.source_documents.2025_3804_cr.page_1.field_22", type="money", blank="zero")
    c_g = field(context, "ca.source_documents.2025_3804_cr.page_1.field_25", type="money", blank="zero")
    c_h = field(context, "ca.source_documents.2025_3804_cr.page_1.field_28", type="money", blank="zero")
    c_i = field(context, "ca.source_documents.2025_3804_cr.page_1.field_31", type="money", blank="zero")
    c_j = field(context, "ca.source_documents.2025_3804_cr.page_1.field_34", type="money", blank="zero")
    total = c_a + c_b + c_c + c_d + c_e + c_f + c_g + c_h + c_i + c_j
    return value(
        total,
        evidence=[
            embedded("Total PTE elective tax credit amount. Add the amounts in column (c) and enter total here"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_36",
    type="money",
    mode="calculated",
    provides="total_credit_from_electing_qualified_ptes",
)
def total_credit_from_electing_qualified_ptes_part_ii_line_1(context):
    part_i_line_2 = field(context, "ca.source_documents.2025_3804_cr.page_1.field_35", type="money", blank="zero")
    row_1j = field(context, "ca.source_documents.2025_3804_cr.page_1.field_34", type="money")
    total = part_i_line_2
    if row_1j is not None:
        additional_total = fact(
            context,
            "additional_forms_3804_cr_pte_elective_tax_credit",
            type="money",
            label="Additional PTE elective tax credit total from additional forms FTB 3804-CR, Part I, line 2",
            description="If you used additional forms FTB 3804-CR to report more than 10 electing qualified PTEs, enter the total of Part I, line 2 from all additional forms FTB 3804-CR.",
        )
        if additional_total is not None:
            total = total + additional_total
    return value(
        total,
        evidence=[
            embedded("1 Total credit from electing qualified PTEs. See instructions"),
            instruction(
                "ca.source_documents.2025_3804_cr_instructions.section_0010",
                "Enter the total credit reported by the electing qualified PTEs from all\nform(s) FTB 3804-CR, Part I, line 2.",
            ),
            instruction(
                "ca.source_documents.2025_3804_cr_instructions.section_0009",
                "When completing the table, if additional space is necessary, use\nadditional forms FTB 3804-CR to report all PTE elective tax credit\namount(s) and their respective information.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_37",
    type="money",
    mode="user_entry",
)
def credit_carryover_prior_year_part_ii_line_2(context):
    carryover = fact(
        context,
        "credit_carryover_prior_year",
        type="money",
        label="Credit carryover from prior year",
        description="Carryover amount from the PTE elective tax credit from the prior year.",
    )
    return value(
        carryover,
        evidence=[
            embedded("2 Credit carryover from prior year"),
            instruction(
                "ca.source_documents.2025_3804_cr_instructions.section_0010",
                "Enter the carryover amount from the PTE elective tax credit from the\nprior year.",
            ),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_38",
    type="money",
    mode="calculated",
    provides="total_available_credit",
)
def total_available_credit_part_ii_line_3(context):
    line_1 = field(context, "ca.source_documents.2025_3804_cr.page_1.field_36", type="money", blank="zero")
    line_2 = field(context, "ca.source_documents.2025_3804_cr.page_1.field_37", type="money", blank="zero")
    return value(
        line_1 + line_2,
        evidence=[
            embedded("3 Total available credit. Add line 1 and line 2"),
        ],
    )


@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_39",
    type="money",
    mode="calculated",
    provides="credit_claimed_current_year",
)
def credit_claimed_current_year_part_ii_line_4(context):
    line_3 = field(context, "ca.source_documents.2025_3804_cr.page_1.field_38", type="money", blank="zero")
    form_cite = embedded("4 Enter the amount of the credit claimed on the current year tax return. See instructions")
    line_4_instr = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0010",
        "This amount may be less than the amount on line 3 if your credit\nis limited by your tax liability. For more information, see General\nInformation E, Limitations and refer to the credit instructions in your\ntax booklet. Use credit code 242 when you claim this credit.",
    )
    smllc_instr = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0006",
        "If a taxpayer owns an interest in a SMLLC that is a disregarded entity\nfor tax purposes, the credit amount received from the disregarded\nentity that can be utilized is limited to the difference between the\ntaxpayer’s regular tax figured with the income of the disregarded\nentity, and the taxpayer’s regular tax figured without the income of the\ndisregarded entity.",
    )
    sched_p_instr = instruction(
        "ca.source_documents.2025_3804_cr_instructions.section_0006",
        "This credit can reduce regular tax below TMT (individuals and\nfiduciaries). For more information, get Schedule P (540, 540NR, or 541).",
    )
    if line_3 <= dollars(0):
        return value(dollars(0), evidence=[form_cite, line_4_instr])

    max_utilizable_credit = line_3
    has_smllc_credit = fact(
        context,
        "pte_credit_includes_disregarded_smllc",
        type="boolean",
        label="Was any portion of the PTE elective tax credit on line 3 received through a disregarded SMLLC?",
        description="Indicate whether any portion of the PTE elective tax credit on Part II, line 3 was received through a disregarded single member LLC (SMLLC) owned by the taxpayer.",
    )
    if has_smllc_credit:
        smllc_credit_raw = fact(
            context,
            "pte_credit_from_disregarded_smllc",
            type="money",
            label="Portion of line 3 credit received from a disregarded SMLLC",
            description="Enter the portion of the PTE elective tax credit on Part II, line 3 received through a disregarded SMLLC.",
        )
        regular_tax_with_smllc = fact(
            context,
            "regular_tax_with_disregarded_smllc_income",
            type="money",
            label="Regular tax figured with the income of the disregarded SMLLC",
            description="Enter your California regular tax figured with the income of the disregarded SMLLC (see Form 568, Limited Liability Company Tax Booklet).",
        )
        regular_tax_without_smllc = fact(
            context,
            "regular_tax_without_disregarded_smllc_income",
            type="money",
            label="Regular tax figured without the income of the disregarded SMLLC",
            description="Enter your California regular tax figured without the income of the disregarded SMLLC (see Form 568, Limited Liability Company Tax Booklet).",
        )
        if smllc_credit_raw is not None:
            smllc_credit = max(dollars(0), min(line_3, smllc_credit_raw))
            tax_with = regular_tax_with_smllc if regular_tax_with_smllc is not None else dollars(0)
            tax_without = regular_tax_without_smllc if regular_tax_without_smllc is not None else dollars(0)
            smllc_tax_limit = max(dollars(0), tax_with - tax_without)
            max_utilizable_credit = (line_3 - smllc_credit) + min(smllc_credit, smllc_tax_limit)

    used_540 = semantic_value(
        context,
        "pass_through_entity_elective_tax_credit_used",
        type="money",
    )
    if used_540 is not None:
        return value(
            max(dollars(0), min(max_utilizable_credit, used_540)),
            evidence=[form_cite, line_4_instr, smllc_instr, sched_p_instr],
        )

    used_nr = semantic_value(
        context,
        "ca.schedulep540nr.pass_through_entity_elective_tax_credit_used",
        type="money",
    )
    if used_nr is not None:
        return value(
            max(dollars(0), min(max_utilizable_credit, used_nr)),
            evidence=[form_cite, line_4_instr, smllc_instr, sched_p_instr],
        )

    # Earlier carryover credits reduce capacity before OSTC and PTE.
    carry = dollars(0)
    used_a = semantic_value(context, "ftb3540_credit_carryover_used_a", type="money", blank="zero")
    carry = carry + max(used_a, dollars(0))
    code_a = fact(context, "repealed_credit_code_a", type="text", label="Repealed credit code a") if used_a > dollars(0) else ""
    used_b = semantic_value(context, "ftb3540_credit_carryover_used_b", type="money", blank="zero")
    carry = carry + max(used_b, dollars(0))
    code_b = fact(context, "repealed_credit_code_b", type="text", label="Repealed credit code b") if used_b > dollars(0) else ""
    used_c = semantic_value(context, "ftb3540_credit_carryover_used_c", type="money", blank="zero")
    carry = carry + max(used_c, dollars(0))
    code_c = fact(context, "repealed_credit_code_c", type="text", label="Repealed credit code c") if used_c > dollars(0) else ""
    used_d = semantic_value(context, "ftb3540_credit_carryover_used_d", type="money", blank="zero")
    carry = carry + max(used_d, dollars(0))
    code_d = fact(context, "repealed_credit_code_d", type="text", label="Repealed credit code d") if used_d > dollars(0) else ""
    used_e = semantic_value(context, "ftb3540_credit_carryover_used_e", type="money", blank="zero")
    carry = carry + max(used_e, dollars(0))
    code_e = fact(context, "repealed_credit_code_e", type="text", label="Repealed credit code e") if used_e > dollars(0) else ""
    tax_540 = semantic_value(context, "tax_plus_additional_tax", type="money")
    tax_nr = semantic_value(context, "ca.form540nr.total_tax_before_credits", type="money")

    if tax_540 is not None or tax_nr is not None:
        other_state_tax_credit = semantic_value(
            context,
            "schedule_s.part_2.other_state_tax_credit",
            type="money",
            blank="zero",
        )

        if tax_540 is not None:
            care_credit_540 = semantic_value(
                context,
                "form540.child_and_dependent_care_credit",
                type="money",
                blank="zero",
            )
            sched_p_credits_540 = semantic_value(
                context,
                "credits_from_schedule_p",
                type="money",
                blank="zero",
            )
            renters_credit_540 = semantic_value(
                context,
                "nonrefundable_renters_credit",
                type="money",
                blank="zero",
            )
            fs_540 = choice(
                context,
                "filing_status",
                label="Filing status",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
            builtin_540 = dollars(0)
            has_builtin_slot = False
            jchoh_540 = dollars(0)
            if tax_540 > dollars(0):
                jchoh_status_ok = fs_540 == "single"
                if fs_540 == "married_filing_separately":
                    lived_apart_540 = fact(context, "lived_apart_from_spouse_all_year", type="boolean", label="Lived apart from spouse/RDP for all of 2025")
                    if lived_apart_540:
                        jchoh_status_ok = True
                if jchoh_status_ok:
                    furn_jchoh = fact(context, "joint_custody_hoh_furnished_over_half_expenses_under_custody_agreement", type="boolean", label="Furnished more than one-half of household expenses for a child under a decree of dissolution or separate maintenance")
                    if furn_jchoh:
                        days_jchoh = fact(context, "joint_custody_hoh_days_in_home", type="whole_number", label="Number of days the child lived in your home during 2025")
                        if days_jchoh is not None and days_jchoh >= whole_number(146) and days_jchoh <= whole_number(219):
                            jchoh_540 = min(round_dollars(tax_540 * 0.30), dollars(610))
                            if jchoh_540 > dollars(0):
                                builtin_540 = builtin_540 + jchoh_540
                                has_builtin_slot = True
                if jchoh_540 == dollars(0) and fs_540 == "married_filing_separately":
                    lived_apart_p = fact(context, "lived_apart_from_spouse_all_year", type="boolean", label="Lived apart from spouse/RDP for all of 2025")
                    sep_ok = bool(lived_apart_p)
                    if not sep_ok:
                        not_member_p = fact(context, "spouse_not_member_of_household_last_six_months", type="boolean", label="Spouse/RDP was not a member of your household during the last six months of 2025")
                        sep_ok = bool(not_member_p)
                    if sep_ok:
                        furn_p = fact(context, "furnished_over_half_dependent_parent_home", type="boolean", label="Furnished over half the household expenses for a dependent parent")
                        if furn_p:
                            dep_p_540 = min(round_dollars(tax_540 * 0.30), dollars(610))
                            if dep_p_540 > dollars(0):
                                builtin_540 = builtin_540 + dep_p_540
                                has_builtin_slot = True
            ca_agi_540 = semantic_value(context, "ca_adjusted_gross_income", type="money")
            ca_ti_540 = semantic_value(context, "ca_taxable_income", type="money")
            if ca_agi_540 is not None and ca_agi_540 <= dollars(98652) and ca_ti_540 is not None and ca_ti_540 > dollars(0):
                dob_540 = fact(context, "taxpayer_date_of_birth", type="date", label="Your DOB (mm/dd/yyyy)")
                sp_dob_540 = fact(context, "spouse_date_of_birth", type="date", label="Spouse's/RDP's DOB (mm/dd/yyyy)") if fs_540 == "married_filing_jointly" else None
                senior_65_ok_3804 = (dob_540 is not None and dob_540 <= date("1961-01-01")) or (
                    sp_dob_540 is not None and sp_dob_540 <= date("1961-01-01")
                )
                if senior_65_ok_3804:
                    qual_shoh = fact(context, "qualified_hoh_2023_or_2024_deceased_qualifying_person", type="boolean", label="Qualified as head of household in 2023 or 2024 and the qualifying individual died in 2023 or 2024")
                    if qual_shoh:
                        shoh_540 = min(round_dollars(ca_ti_540 * 0.02), dollars(1860))
                        if shoh_540 > dollars(0):
                            builtin_540 = builtin_540 + shoh_540
                            has_builtin_slot = True
            has_adopt_540 = fact(context, "has_qualifying_ca_child_adoption_2025", type="boolean", label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?")
            if has_adopt_540:
                adopt_cr = dollars(0)
                c1 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
                if c1 is not None and c1 > dollars(0):
                    adopt_cr = adopt_cr + min(round_dollars(c1 * 0.50), dollars(2500))
                has_c2 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
                if has_c2:
                    c2 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
                    if c2 is not None and c2 > dollars(0):
                        adopt_cr = adopt_cr + min(round_dollars(c2 * 0.50), dollars(2500))
                has_more = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
                if has_more:
                    c_more = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
                    if c_more is not None and c_more > dollars(0):
                        adopt_cr = adopt_cr + c_more
                if adopt_cr > dollars(0):
                    builtin_540 = builtin_540 + adopt_cr
                    has_builtin_slot = True

            ext_other_credits = carry
            if other_state_tax_credit <= dollars(0) and not has_builtin_slot:
                ext_code_1 = fact(
                    context,
                    "special_credit.code.credit_1_from_external_form",
                    type="text",
                    label="Special credit 1 code from external form or schedule",
                    description="Credit code for the first special credit from an external form or schedule claimed on Form 540, line 43 or Form 540NR, line 58.",
                )
                if ext_code_1 is not None and ext_code_1 != "" and ext_code_1 not in ("187", "242", code_a, code_b, code_c, code_d, code_e):
                    ext_amount_1 = fact(
                        context,
                        "special_credit.amount.credit_1_from_external_form",
                        type="money",
                        label="Special credit 1 amount from external form or schedule",
                        description="Credit amount for the first special credit from an external form or schedule claimed on Form 540, line 43 or Form 540NR, line 58.",
                    )
                    if ext_amount_1 is not None and ext_amount_1 > dollars(0):
                        ext_other_credits = ext_other_credits + ext_amount_1

            other_credits_540 = (
                care_credit_540
                + sched_p_credits_540
                + renters_credit_540
                + other_state_tax_credit
                + builtin_540
                + ext_other_credits
            )
            remaining_tax_540 = max(dollars(0), tax_540 - other_credits_540)
            return value(
                max(dollars(0), min(max_utilizable_credit, remaining_tax_540)),
                evidence=[form_cite, line_4_instr, smllc_instr],
            )

        ext_other_credits = carry
        if other_state_tax_credit <= dollars(0):
            ext_code_1 = fact(
                context,
                "special_credit.code.credit_1_from_external_form",
                type="text",
                label="Special credit 1 code from external form or schedule",
                description="Credit code for the first special credit from an external form or schedule claimed on Form 540, line 43 or Form 540NR, line 58.",
            )
            if ext_code_1 is not None and ext_code_1 != "" and ext_code_1 not in ("187", "242", code_a, code_b, code_c, code_d, code_e):
                ext_amount_1 = fact(
                    context,
                    "special_credit.amount.credit_1_from_external_form",
                    type="money",
                    label="Special credit 1 amount from external form or schedule",
                    description="Credit amount for the first special credit from an external form or schedule claimed on Form 540, line 43 or Form 540NR, line 58.",
                )
                if ext_amount_1 is not None and ext_amount_1 > dollars(0):
                    ext_other_credits = ext_other_credits + ext_amount_1

        care_credit_nr = semantic_value(
            context,
            "ca.form540nr.child_and_dependent_care_credit",
            type="money",
            blank="zero",
        )
        prorated_special_nr = semantic_value(
            context,
            "ca.form540nr.special_credit_amount",
            type="money",
            blank="zero",
        )
        sched_p_credits_nr = semantic_value(
            context,
            "ca.form540nr.credits_from_schedule_p",
            type="money",
            blank="zero",
        )
        renters_credit_nr = semantic_value(
            context,
            "ca.form540nr.nonrefundable_renters_credit",
            type="money",
            blank="zero",
        )
        adopt_nr_3804 = dollars(0)
        if sched_p_credits_nr <= dollars(0):
            has_adopt_nr_3804 = fact(
                context,
                "has_qualifying_ca_child_adoption_2025",
                type="boolean",
                label="Was an adoption decree or order entered in 2025 for a U.S. citizen or legal resident minor child in the custody of a California public agency or political subdivision?",
            )
            if has_adopt_nr_3804:
                c1_nr_3804 = fact(context, "child_adoption_qualifying_costs.child_1", type="money", label="Qualifying adoption costs for adopted child 1")
                if c1_nr_3804 is not None and c1_nr_3804 > dollars(0):
                    adopt_nr_3804 = adopt_nr_3804 + min(round_dollars(c1_nr_3804 * 0.50), dollars(2500))
                has_c2_nr_3804 = fact(context, "has_second_qualifying_ca_child_adoption_2025", type="boolean", label="Did you have a second qualifying child adoption finalized in 2025?")
                if has_c2_nr_3804:
                    c2_nr_3804 = fact(context, "child_adoption_qualifying_costs.child_2", type="money", label="Qualifying adoption costs for adopted child 2")
                    if c2_nr_3804 is not None and c2_nr_3804 > dollars(0):
                        adopt_nr_3804 = adopt_nr_3804 + min(round_dollars(c2_nr_3804 * 0.50), dollars(2500))
                has_more_nr_3804 = fact(context, "has_additional_qualifying_ca_child_adoptions_2025", type="boolean", label="Did you have additional qualifying child adoptions finalized in 2025?")
                if has_more_nr_3804:
                    c_more_nr_3804 = fact(context, "child_adoption_additional_children_credit", type="money", label="Child adoption costs credit for additional qualifying children")
                    if c_more_nr_3804 is not None and c_more_nr_3804 > dollars(0):
                        adopt_nr_3804 = adopt_nr_3804 + c_more_nr_3804
        other_credits_nr = (
            care_credit_nr
            + prorated_special_nr
            + sched_p_credits_nr
            + renters_credit_nr
            + other_state_tax_credit
            + adopt_nr_3804
            + ext_other_credits
        )
        remaining_tax_nr = max(dollars(0), tax_nr - other_credits_nr)
        return value(
            max(dollars(0), min(max_utilizable_credit, remaining_tax_nr)),
            evidence=[form_cite, line_4_instr, smllc_instr],
        )

    # Line 3 is available credit, not credit used. Without the return's tax
    # liability, do not consume carryover on an incomplete return.
    return no_value(evidence=[form_cite, line_4_instr, smllc_instr])

@field_rule(
    target="ca.source_documents.2025_3804_cr.page_1.field_40",
    type="money",
    mode="calculated",
    provides="credit_carryover_to_future_years",
)
def credit_carryover_available_future_years_part_2(context):
    line_3 = field(
        context,
        "ca.source_documents.2025_3804_cr.page_1.field_38",
        type="money",
        blank="zero",
    )
    line_4 = field(
        context,
        "ca.source_documents.2025_3804_cr.page_1.field_39",
        type="money",
        blank="zero",
    )
    carryover = max(dollars(0), line_3 - line_4)
    return value(
        carryover,
        evidence=[
            embedded("5 Credit carryover available for future years. Subtract line 4 from line 3.")
        ],
    )
