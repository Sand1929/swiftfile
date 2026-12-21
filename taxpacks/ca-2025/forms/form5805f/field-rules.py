@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_1",
    type="text",
    mode="copied",
)
def taxpayer_name_on_return(context):
    source = embedded("Name(s) as shown on return")
    form_540nr_tax = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if form_540nr_tax is not None:
        primary_name = semantic_value(context, "ca.form540nr.taxpayer.name", type="text")
        status = choice(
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
        spouse_name = text("")
        if status == "married_filing_jointly":
            spouse_first = fact(
                context,
                "spouse_first_name",
                type="text",
                label="Spouse's/RDP's first name",
            )
            spouse_middle = fact(
                context,
                "ca.form540nr.spouse.middle_initial",
                type="text",
                label="Spouse's/RDP's middle initial",
            )
            spouse_last = fact(
                context,
                "spouse_last_name",
                type="text",
                label="Spouse's/RDP's last name",
            )
            spouse_suffix = fact(
                context,
                "ca.form540nr.spouse.suffix",
                type="text",
                label="Spouse's/RDP's suffix",
            )
            if spouse_first is not None and spouse_first != text(""):
                spouse_name = spouse_first
            if spouse_middle is not None and spouse_middle != text(""):
                spouse_name = (
                    spouse_name + text(" ") + spouse_middle
                    if spouse_name != text("")
                    else spouse_middle
                )
            if spouse_last is not None and spouse_last != text(""):
                spouse_name = (
                    spouse_name + text(" ") + spouse_last
                    if spouse_name != text("")
                    else spouse_last
                )
            if spouse_suffix is not None and spouse_suffix != text(""):
                spouse_name = (
                    spouse_name + text(" ") + spouse_suffix
                    if spouse_name != text("")
                    else spouse_suffix
                )
        if primary_name is not None and primary_name != text(""):
            if spouse_name != text(""):
                return value(primary_name + text(" & ") + spouse_name, evidence=[source])
            return value(primary_name, evidence=[source])
        if spouse_name != text(""):
            return value(spouse_name, evidence=[source])
        return no_value(evidence=[source])

    form_540_tax = semantic_value(context, "tax_less_credits", type="money")
    if form_540_tax is not None:
        primary_name = semantic_value(context, "taxpayer.name", type="text")
        status = choice(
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
        spouse_name = text("")
        if status == "married_filing_jointly":
            spouse_first = fact(
                context,
                "spouse_first_name",
                type="text",
                label="Spouse's/RDP's first name",
            )
            spouse_middle = fact(
                context,
                "spouse.middle_initial",
                type="text",
                label="Spouse's/RDP's middle initial",
            )
            spouse_last = fact(
                context,
                "spouse_last_name",
                type="text",
                label="Spouse's/RDP's last name",
            )
            spouse_suffix = fact(
                context,
                "spouse.suffix",
                type="text",
                label="Spouse's/RDP's suffix",
            )
            if spouse_first is not None and spouse_first != text(""):
                spouse_name = spouse_first
            if spouse_middle is not None and spouse_middle != text(""):
                spouse_name = (
                    spouse_name + text(" ") + spouse_middle
                    if spouse_name != text("")
                    else spouse_middle
                )
            if spouse_last is not None and spouse_last != text(""):
                spouse_name = (
                    spouse_name + text(" ") + spouse_last
                    if spouse_name != text("")
                    else spouse_last
                )
            if spouse_suffix is not None and spouse_suffix != text(""):
                spouse_name = (
                    spouse_name + text(" ") + spouse_suffix
                    if spouse_name != text("")
                    else spouse_suffix
                )
        if primary_name is not None and primary_name != text(""):
            if spouse_name != text(""):
                return value(primary_name + text(" & ") + spouse_name, evidence=[source])
            return value(primary_name, evidence=[source])
        if spouse_name != text(""):
            return value(spouse_name, evidence=[source])
        return no_value(evidence=[source])

    name = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) as shown on return",
    )
    if name is None or name == text(""):
        return no_value(evidence=[source])
    return value(name, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_2",
    type="text",
    mode="copied",
)
def taxpayer_ssn_or_itin(context):
    source = embedded("Your SSN or ITIN")
    form_540nr_tax = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if form_540nr_tax is not None:
        ssn = fact(
            context,
            "taxpayer_ssn",
            type="text",
            label="Your SSN or ITIN",
        )
    else:
        form_540_tax = semantic_value(context, "tax_less_credits", type="money")
        if form_540_tax is not None:
            ssn = fact(
                context,
                "taxpayer_ssn",
                type="text",
                label="Your SSN or ITIN",
            )
        else:
            ssn = fact(
                context,
                "taxpayer_ssn",
                type="text",
                label="Your SSN or ITIN",
            )
    if ssn is None or ssn == text(""):
        return no_value(evidence=[source])
    return value(ssn, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_3",
    type="money",
    mode="calculated",
    provides="current_year_tax_after_credits",
)
def current_year_tax_after_credits(context):
    source_540 = embedded(
        "1 2025 tax after credits from Form 540, line 48, line 61, line 62, and any IRC Section 453A interest from line 63;"
    )
    source_540nr_541 = embedded(
        "Form 540NR, line 63, line 71, line 72, and any IRC Section 453A interest from line 73; or Form 541, line 28"
    )
    form_540nr_tax = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if form_540nr_tax is not None:
        is_amended = fact(context, "ca.form540nr.is_amended_return", type="boolean", label="Amended return")
        if is_amended:
            after_due = fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?")
            if after_due:
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    orig_tax = fact(context, "ca.form5805f.original_2025_tax_after_credits", type="money", label="Original 2025 return tax after credits (line 1)")
                    if orig_tax is None:
                        return no_value(evidence=[source_540, source_540nr_541])
                    return value(orig_tax, evidence=[source_540, source_540nr_541])
        amt = semantic_value(
            context,
            "ca.form540nr.alternative_minimum_tax",
            type="money",
            blank="zero",
        )
        bhst = semantic_value(
            context,
            "ca.form540nr.behavioral_health_services_tax",
            type="money",
            blank="zero",
        )
        line_73 = semantic_value(
            context,
            "ca.form540nr.other_taxes_and_credit_recapture",
            type="money",
            blank="zero",
        )
        if line_73 > dollars(0):
            irc_453a = fact(
                context,
                "ca.form5805.irc_section_453a_interest",
                type="money",
                label="IRC Section 453A interest from Form 540, line 63 or Form 540NR, line 73",
            )
            if irc_453a is not None and irc_453a > dollars(0):
                interest = min(irc_453a, line_73)
            else:
                interest = dollars(0)
        else:
            interest = dollars(0)
        return value(
            form_540nr_tax + amt + bhst + interest,
            evidence=[source_540, source_540nr_541],
        )

    form_540_tax = semantic_value(context, "tax_less_credits", type="money")
    if form_540_tax is not None:
        is_amended = fact(context, "is_amended_return", type="boolean", label="Amended return")
        if is_amended:
            after_due = fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?")
            if after_due:
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    orig_tax = fact(context, "ca.form5805f.original_2025_tax_after_credits", type="money", label="Original 2025 return tax after credits (line 1)")
                    if orig_tax is None:
                        return no_value(evidence=[source_540, source_540nr_541])
                    return value(orig_tax, evidence=[source_540, source_540nr_541])
        amt = semantic_value(
            context,
            "form540.alternative_minimum_tax",
            type="money",
            blank="zero",
        )
        bhst = semantic_value(
            context,
            "behavioral_health_services_tax",
            type="money",
            blank="zero",
        )
        line_63 = semantic_value(
            context,
            "other_taxes_and_credit_recapture",
            type="money",
            blank="zero",
        )
        if line_63 > dollars(0):
            irc_453a = fact(
                context,
                "ca.form5805.irc_section_453a_interest",
                type="money",
                label="IRC Section 453A interest from Form 540, line 63 or Form 540NR, line 73",
            )
            if irc_453a is not None and irc_453a > dollars(0):
                interest = min(irc_453a, line_63)
            else:
                interest = dollars(0)
        else:
            interest = dollars(0)
        return value(
            form_540_tax + amt + bhst + interest,
            evidence=[source_540, source_540nr_541],
        )

    form_541_tax = fact(
        context,
        "ca.form5805.form_541_line_28_tax",
        type="money",
        label="2025 Form 541, line 28 tax liability",
        description="2025 tax after credits from Form 541, line 28.",
    )
    if form_541_tax is None:
        return no_value(evidence=[source_540, source_540nr_541])
    return value(form_541_tax, evidence=[source_540, source_540nr_541])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_4",
    type="money",
    mode="copied",
)
def current_year_lump_sum_and_accumulation_tax(context):
    source_1 = embedded(
        "2 2025 tax on lump-sum distributions and accumulation distribution of trusts from Form 540,"
    )
    source_2 = embedded("line 34; Form 540NR, line 41; or Form 541, line 21b")
    form_540nr_tax = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if form_540nr_tax is not None:
        is_amended = fact(context, "ca.form540nr.is_amended_return", type="boolean", label="Amended return")
        if is_amended:
            after_due = fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?")
            if after_due:
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    orig_l2 = fact(context, "ca.form5805f.original_2025_lump_sum_and_accumulation_tax", type="money", label="Original 2025 return tax on lump-sum distributions and accumulation distribution of trusts (line 2)")
                    return value(orig_l2 if orig_l2 is not None else dollars(0), evidence=[source_1, source_2])
        amount = semantic_value(
            context,
            "ca.form540nr.other_taxes",
            type="money",
            blank="zero",
        )
        return value(amount, evidence=[source_1, source_2])

    form_540_tax = semantic_value(context, "tax_less_credits", type="money")
    if form_540_tax is not None:
        is_amended = fact(context, "is_amended_return", type="boolean", label="Amended return")
        if is_amended:
            after_due = fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?")
            if after_due:
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    orig_l2 = fact(context, "ca.form5805f.original_2025_lump_sum_and_accumulation_tax", type="money", label="Original 2025 return tax on lump-sum distributions and accumulation distribution of trusts (line 2)")
                    return value(orig_l2 if orig_l2 is not None else dollars(0), evidence=[source_1, source_2])
        amount = semantic_value(
            context,
            "additional_tax",
            type="money",
            blank="zero",
        )
        return value(amount, evidence=[source_1, source_2])

    form_541_tax = fact(
        context,
        "ca.form5805f.form541_line_21b",
        type="money",
        label="Tax on lump-sum distributions and accumulation distribution of trusts included on Form 541, line 21b",
    )
    if form_541_tax is None:
        return value(dollars(0), evidence=[source_1, source_2])
    return value(form_541_tax, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_5",
    type="money",
    mode="calculated",
    provides="net_current_year_tax",
)
def net_current_year_tax(context):
    line_1 = field(context, "ca.source_documents.2025_5805_f.page_1.field_3", type="money")
    line_2 = field(
        context,
        "ca.source_documents.2025_5805_f.page_1.field_4",
        type="money",
        blank="zero",
    )
    source = embedded("3 Subtract line 2 from line 1")
    if line_1 is None:
        return no_value(evidence=[source])
    return value(line_1 - line_2, evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_6",
    type="money",
    mode="calculated",
    provides="percentage_of_current_year_tax",
)
def percentage_of_current_year_tax(context):
    source = embedded("4 Multiply line 3 by 662/3% (.6667)")
    line_3 = field(context, "ca.source_documents.2025_5805_f.page_1.field_5", type="money")
    if line_3 is None:
        return no_value(evidence=[source])
    return value(round_dollars(line_3 * 0.6667), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_7",
    type="money",
    mode="calculated",
    provides="current_year_withholding_taxes",
)
def current_year_withholding_taxes(context):
    source_1 = embedded(
        "5 2025 withholding taxes from Form 540, line 71 and line 73; Form 540NR, line 81"
    )
    source_2 = embedded("and line 83; or Form 541, line 29 and line 31")
    nr_tax_after_credits = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if nr_tax_after_credits is not None:
        is_amended = fact(context, "ca.form540nr.is_amended_return", type="boolean", label="Amended return")
        if is_amended:
            after_due = fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?")
            if after_due:
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    orig_wh = fact(context, "ca.form5805f.original_2025_withholding_taxes", type="money", label="Original 2025 return withholding taxes (line 5)")
                    return value(orig_wh if orig_wh is not None else dollars(0), evidence=[source_1, source_2])
        nr_line_81 = fact(
            context,
            "ca.form540nr.ca_income_tax_withheld",
            type="money",
            label="California income tax withheld",
            description="2025 California income tax withheld from Form 540NR, line 81.",
        )
        nr_line_83 = fact(
            context,
            "ca.form540nr.withholding_form_592b_593",
            type="money",
            label="Withholding (Form 592-B and/or Form 593)",
            description="2025 withholding from Form 592-B and/or Form 593 on Form 540NR, line 83.",
        )
        w1 = nr_line_81 if nr_line_81 is not None else dollars(0)
        w2 = nr_line_83 if nr_line_83 is not None else dollars(0)
        return value(w1 + w2, evidence=[source_1, source_2])

    f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
    if f540_tax_less_credits is not None:
        is_amended = fact(context, "is_amended_return", type="boolean", label="Amended return")
        if is_amended:
            after_due = fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?")
            if after_due:
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    orig_wh = fact(context, "ca.form5805f.original_2025_withholding_taxes", type="money", label="Original 2025 return withholding taxes (line 5)")
                    return value(orig_wh if orig_wh is not None else dollars(0), evidence=[source_1, source_2])
        f540_line_71 = fact(
            context,
            "ca_income_tax_withheld",
            type="money",
            label="California income tax withheld",
            description="2025 California income tax withheld from Form 540, line 71.",
        )
        f540_line_73 = fact(
            context,
            "withholding_form_592b_or_593",
            type="money",
            label="Withholding (Form 592-B and/or Form 593)",
            description="2025 withholding from Form 592-B and/or Form 593 on Form 540, line 73.",
        )
        w1 = f540_line_71 if f540_line_71 is not None else dollars(0)
        w2 = f540_line_73 if f540_line_73 is not None else dollars(0)
        return value(w1 + w2, evidence=[source_1, source_2])

    f541_line_29 = fact(
        context,
        "ca.form541.line_29_california_income_tax_withheld",
        type="money",
        label="2025 Form 541, line 29 California income tax withheld",
        description="2025 California income tax withheld from Form 541, line 29.",
    )
    f541_line_31 = fact(
        context,
        "ca.form541.line_31_withholding_form_592b_or_593",
        type="money",
        label="2025 Form 541, line 31 withholding (Form 592-B and/or Form 593)",
        description="2025 withholding from Form 592-B and/or Form 593 on Form 541, line 31.",
    )
    w1 = f541_line_29 if f541_line_29 is not None else dollars(0)
    w2 = f541_line_31 if f541_line_31 is not None else dollars(0)
    return value(w1 + w2, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_8",
    type="money",
    mode="calculated",
    provides="current_year_tax_less_withholding",
)
def current_year_tax_less_withholding(context):
    source = embedded(
        "6 Subtract line 5 from line 3. If less than $500 ($250 if married/RDP filing separately), STOP. You do not owe a penalty"
    )
    line_3 = field(context, "ca.source_documents.2025_5805_f.page_1.field_5", type="money")
    line_5 = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_7", type="money", blank="zero"
    )
    if line_3 is None:
        return no_value(evidence=[source])
    return value(line_3 - line_5, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_9",
    type="money",
    mode="user_entry",
)
def prior_year_tax_after_credits(context):
    source_1 = embedded(
        "7 2024 tax after credits from Form 540, line 48, line 61, line 62, and any IRC Section 453A interest from line 63;"
    )
    source_2 = embedded(
        "Form 540NR, line 63, line 71, line 72, and any IRC Section 453A interest from line 73; or Form 541, line 28."
    )
    source_3 = embedded(
        "(If you did not file a return for 2024 or if your 2024 taxable year was less than 12 months, do not complete line 7"
    )
    source_4 = embedded("through line 9. Instead, enter the amount from line 4 on line 10.)")
    stop_source = embedded(
        "6 Subtract line 5 from line 3. If less than $500 ($250 if married/RDP filing separately), STOP. You do not owe a penalty"
    )
    line_6 = field(context, "ca.source_documents.2025_5805_f.page_1.field_8", type="money")
    if line_6 is None:
        return no_value(evidence=[stop_source, source_1, source_2, source_3, source_4])

    nr_tax_after_credits = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if nr_tax_after_credits is not None:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Your California filing status on Form 540NR.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
    else:
        f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
        if f540_tax_less_credits is not None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                description="Your California filing status on Form 540.",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
            threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
        else:
            threshold = dollars(500)

    if line_6 < threshold:
        return no_value(evidence=[stop_source, source_1, source_2, source_3, source_4])

    filed_full_year = fact(
        context,
        "ca.form5805f.filed_full_year_2024_return",
        type="boolean",
        label="Filed a 2024 California tax return covering a full 12-month taxable year",
        description="Whether you filed a 2024 California tax return for a full 12-month taxable year.",
    )
    if not filed_full_year:
        return no_value(evidence=[stop_source, source_3, source_4])

    amount = fact(
        context,
        "prior_year_tax_after_credits",
        type="money",
        label="2024 tax after credits",
        description="2024 tax after credits from Form 540 (lines 48, 61, 62, and any IRC Section 453A interest from line 63), Form 540NR (lines 63, 71, 72, and any IRC Section 453A interest from line 73), or Form 541 (line 28).",
    )
    if amount is None:
        return no_value(evidence=[stop_source, source_1, source_2])
    return value(amount, evidence=[stop_source, source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_10",
    type="money",
    mode="user_entry",
)
def prior_year_tax_on_lump_sum_distributions(context):
    source_1 = embedded(
        "8 2024 tax on lump-sum distributions and accumulation distribution of trusts from Form 540, line 34; Form 540NR,"
    )
    source_2 = embedded("line 41; or Form 541, line 21b")
    skip_source_1 = embedded(
        "(If you did not file a return for 2024 or if your 2024 taxable year was less than 12 months, do not complete line 7"
    )
    skip_source_2 = embedded("through line 9. Instead, enter the amount from line 4 on line 10.)")
    stop_source = embedded(
        "6 Subtract line 5 from line 3. If less than $500 ($250 if married/RDP filing separately), STOP. You do not owe a penalty"
    )
    line_6 = field(context, "ca.source_documents.2025_5805_f.page_1.field_8", type="money")
    if line_6 is None:
        return no_value(evidence=[stop_source, source_1, source_2, skip_source_1, skip_source_2])

    nr_tax_after_credits = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if nr_tax_after_credits is not None:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Your California filing status on Form 540NR.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
    else:
        f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
        if f540_tax_less_credits is not None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                description="Your California filing status on Form 540.",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
            threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
        else:
            threshold = dollars(500)

    if line_6 < threshold:
        return no_value(evidence=[stop_source, source_1, source_2, skip_source_1, skip_source_2])

    filed_full_year = fact(
        context,
        "ca.form5805f.filed_full_year_2024_return",
        type="boolean",
        label="Filed a 2024 California tax return covering a full 12-month taxable year",
        description="Whether you filed a 2024 California tax return for a full 12-month taxable year.",
    )
    if not filed_full_year:
        return no_value(evidence=[stop_source, skip_source_1, skip_source_2])

    amount = fact(
        context,
        "prior_year_tax_on_lump_sum_distributions",
        type="money",
        label="2024 tax on lump-sum distributions and accumulation distribution of trusts",
        description="2024 tax on lump-sum distributions and accumulation distribution of trusts from Form 540 (line 34), Form 540NR (line 41), or Form 541 (line 21b).",
    )
    if amount is None:
        return no_value(evidence=[stop_source, source_1, source_2])
    return value(amount, evidence=[stop_source, source_1, source_2])

@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_11",
    type="money",
    mode="calculated",
    provides="net_prior_year_tax",
)
def net_prior_year_tax(context):
    source_1 = embedded(
        "Subtract line 8 from line 7. If less than $500 ($250 if married/RDP filing separately), STOP."
    )
    source_2 = embedded("You do not owe a penalty")
    line_7 = field(context, "ca.source_documents.2025_5805_f.page_1.field_9", type="money")
    if line_7 is None:
        return no_value(evidence=[source_1, source_2])
    line_8 = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_10", type="money", blank="zero"
    )
    return value(line_7 - line_8, evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_12",
    type="money",
    mode="calculated",
    provides="required_annual_payment",
)
def required_annual_payment(context):
    source_1 = embedded(
        "Enter the smaller of line 4 or line 9. (If your California AGI is equal to or greater than $1,000,000/$500,000 for"
    )
    source_2 = embedded("married filing a separate return, use line 4.)")
    stop_line_6 = embedded(
        "6 Subtract line 5 from line 3. If less than $500 ($250 if married/RDP filing separately), STOP. You do not owe a penalty"
    )
    stop_line_9 = embedded(
        "Subtract line 8 from line 7. If less than $500 ($250 if married/RDP filing separately), STOP."
    )
    skip_1 = embedded(
        "(If you did not file a return for 2024 or if your 2024 taxable year was less than 12 months, do not complete line 7"
    )
    skip_2 = embedded("through line 9. Instead, enter the amount from line 4 on line 10.)")

    line_6 = field(context, "ca.source_documents.2025_5805_f.page_1.field_8", type="money")
    if line_6 is None:
        return no_value(evidence=[stop_line_6, source_1, source_2])

    nr_tax_after_credits = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    f540_tax_less_credits = None
    if nr_tax_after_credits is not None:
        status = choice(
            context,
            "filing_status",
            label="Filing status",
            description="Your California filing status on Form 540NR.",
            options={
                "single": "Single",
                "married_filing_jointly": "Married/RDP filing jointly",
                "married_filing_separately": "Married/RDP filing separately",
                "head_of_household": "Head of household",
                "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
            },
        )
        is_mfs = status == "married_filing_separately"
    else:
        f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
        if f540_tax_less_credits is not None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                description="Your California filing status on Form 540.",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
            is_mfs = status == "married_filing_separately"
        else:
            is_mfs = False

    stop_threshold = dollars(250) if is_mfs else dollars(500)
    if line_6 < stop_threshold:
        return no_value(evidence=[stop_line_6, source_1, source_2])

    line_9 = field(context, "ca.source_documents.2025_5805_f.page_1.field_11", type="money")
    if line_9 is not None and line_9 < stop_threshold:
        return no_value(evidence=[stop_line_9, source_1, source_2])

    line_4 = field(context, "ca.source_documents.2025_5805_f.page_1.field_6", type="money")
    if line_4 is None:
        return no_value(evidence=[source_1, source_2])

    if line_9 is None:
        return value(line_4, evidence=[skip_1, skip_2, source_1, source_2])

    if line_4 <= line_9:
        return value(line_4, evidence=[source_1, source_2])

    agi_threshold = dollars(500000) if is_mfs else dollars(1000000)
    if nr_tax_after_credits is not None:
        use_orig_agi = False
        if fact(context, "ca.form540nr.is_amended_return", type="boolean", label="Amended return"):
            if fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?"):
                replaces_sep = False
                if status == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    use_orig_agi = True
        if use_orig_agi:
            ca_agi = fact(context, "ca.form5805f.original_2025_ca_agi", type="money", label="Original 2025 return California adjusted gross income (AGI)")
        else:
            ca_agi = semantic_value(context, "adjusted_gross_income_ca_amount", type="money")
            if ca_agi is None:
                ca_agi = semantic_value(
                    context, "ca.form540nr.adjusted_gross_income_all_sources", type="money"
                )
    elif f540_tax_less_credits is not None:
        use_orig_agi = False
        if fact(context, "is_amended_return", type="boolean", label="Amended return"):
            if fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?"):
                replaces_sep = False
                if status == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    use_orig_agi = True
        if use_orig_agi:
            ca_agi = fact(context, "ca.form5805f.original_2025_ca_agi", type="money", label="Original 2025 return California adjusted gross income (AGI)")
        else:
            ca_agi = semantic_value(context, "ca_adjusted_gross_income", type="money")
    else:
        ca_agi = fact(
            context,
            "ca.form541.california_agi",
            type="money",
            label="2025 Form 541 California adjusted gross income (AGI)",
            description="2025 California adjusted gross income (AGI) from Form 541.",
        )

    if ca_agi is not None and ca_agi >= agi_threshold:
        return value(line_4, evidence=[source_1, source_2])
    return value(min(line_4, line_9), evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_13",
    type="money",
    mode="calculated",
    provides="current_year_withholding_and_timely_estimated_tax",
)
def current_year_withholding_and_timely_estimated_tax(context):
    source = embedded(
        "Line 11. 2025 withholding taxes and estimated tax payments made on or before January 15, 2026, from Form 540, line 71, line 72, and line 73; Form 540NR, line 81, line 82, and line 83; or Form 541, line 29, line 31, and line 32."
    )
    line_10 = field(context, "ca.source_documents.2025_5805_f.page_1.field_12", type="money")
    if line_10 is None:
        return no_value(evidence=[source])

    line_5 = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_7", type="money", blank="zero"
    )
    nr_tax_after_credits = semantic_value(context, "ca.form540nr.tax_after_credits", type="money")
    if nr_tax_after_credits is not None:
        use_orig_est = False
        if fact(context, "ca.form540nr.is_amended_return", type="boolean", label="Amended return"):
            if fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?"):
                fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                replaces_sep = False
                if fs == "married_filing_jointly":
                    replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                if not replaces_sep:
                    use_orig_est = True
        if use_orig_est:
            orig_est = fact(context, "ca.form5805f.original_2025_timely_estimated_payments", type="money", label="Original 2025 return timely estimated tax payments made on or before the estimate due date")
            timely_estimated = max(dollars(0), orig_est) if orig_est is not None else dollars(0)
        else:
            total_estimated = semantic_value(
                context,
                "ca.form540nr.ca_estimated_tax_and_other_payments",
                type="money",
                blank="zero",
            )
            if total_estimated <= dollars(0):
                timely_estimated = dollars(0)
            else:
                est_input = fact(
                    context,
                    "ca.form5805f.estimated_payments_by_jan_15_2026",
                    type="money",
                    label="2025 estimated tax payments made on or before January 15, 2026",
                    description="2025 estimated tax payments (from Form 540, line 72; Form 540NR, line 82; or Form 541, line 32) made on or before January 15, 2026.",
                )
                if est_input is None:
                    timely_estimated = dollars(0)
                else:
                    timely_estimated = max(dollars(0), min(est_input, total_estimated))
    else:
        f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
        if f540_tax_less_credits is not None:
            use_orig_est = False
            if fact(context, "is_amended_return", type="boolean", label="Amended return"):
                if fact(context, "ca.form5805f.amended_filed_after_due_date", type="boolean", label="Was this amended return filed after the due date of the original return?"):
                    fs = choice(context, "filing_status", label="Filing status", options={"single": "Single", "married_filing_jointly": "Married/RDP filing jointly", "married_filing_separately": "Married/RDP filing separately", "head_of_household": "Head of household", "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP"})
                    replaces_sep = False
                    if fs == "married_filing_jointly":
                        replaces_sep = bool(fact(context, "ca.form5805f.amended_joint_replacing_timely_separate", type="boolean", label="Is this amended joint return replacing separate returns that were both timely filed by the original due date?"))
                    if not replaces_sep:
                        use_orig_est = True
            if use_orig_est:
                orig_est = fact(context, "ca.form5805f.original_2025_timely_estimated_payments", type="money", label="Original 2025 return timely estimated tax payments made on or before the estimate due date")
                timely_estimated = max(dollars(0), orig_est) if orig_est is not None else dollars(0)
            else:
                total_estimated = semantic_value(
                    context, "estimated_tax_and_other_payments", type="money", blank="zero"
                )
                if total_estimated <= dollars(0):
                    timely_estimated = dollars(0)
                else:
                    est_input = fact(
                        context,
                        "ca.form5805f.estimated_payments_by_jan_15_2026",
                        type="money",
                        label="2025 estimated tax payments made on or before January 15, 2026",
                        description="2025 estimated tax payments (from Form 540, line 72; Form 540NR, line 82; or Form 541, line 32) made on or before January 15, 2026.",
                    )
                    if est_input is None:
                        timely_estimated = dollars(0)
                    else:
                        timely_estimated = max(dollars(0), min(est_input, total_estimated))
        else:
            est_input = fact(
                context,
                "ca.form5805f.estimated_payments_by_jan_15_2026",
                type="money",
                label="2025 estimated tax payments made on or before January 15, 2026",
                description="2025 estimated tax payments (from Form 540, line 72; Form 540NR, line 82; or Form 541, line 32) made on or before January 15, 2026.",
            )
            if est_input is None:
                timely_estimated = dollars(0)
            else:
                timely_estimated = max(dollars(0), est_input)

    return value(line_5 + timely_estimated, evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_14",
    type="money",
    mode="calculated",
    provides="underpayment_amount",
)
def underpayment_amount(context):
    source_1 = embedded(
        "Underpayment. Subtract line 11 from line 10. If zero or less, you do not owe a penalty. Be sure to check the box"
    )
    source_2 = embedded("on Form 540, line 113; Form 540NR, line 123; or Form 541, line 45")
    if not fact(context, "is_farmer_or_fisherman", type="boolean", label="Qualifying farmer or fisherman"):
        return no_value(evidence=[source_1, source_2])
    line_10 = field(context, "ca.source_documents.2025_5805_f.page_1.field_12", type="money")
    if line_10 is None:
        return no_value(evidence=[source_1, source_2])
    line_11 = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_13", type="money", blank="zero"
    )
    return value(max(dollars(0), line_10 - line_11), evidence=[source_1, source_2])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_15",
    type="date",
    mode="user_entry",
)
def underpayment_payment_or_due_date(context):
    source = embedded(
        "Enter the date (mm/dd/yyyy) the amount on line 12 was paid or April 15, 2026, whichever is earlier"
    )
    line_12_source = embedded(
        "Underpayment. Subtract line 11 from line 10. If zero or less, you do not owe a penalty. Be sure to check the box"
    )
    exc_1_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0006",
        "1. You ﬁle your 2025 tax return and pay the full amount of tax due by March 2, 2026.",
    )
    exc_2_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0006",
        "2. The tax for 2024, after credits, was less than $500 ($250 if married/registered domestic partner (RDP) ﬁlling\nseparately) calculated as follows:",
    )
    exc_4_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0006",
        "4. You had no tax liability for 2024 and your 2024 tax return was for a full 12 months (or would have been if you were\nrequired to ﬁle). You do not need to have had income in each month.",
    )

    line_12 = field(context, "ca.source_documents.2025_5805_f.page_1.field_14", type="money")
    if line_12 is None or line_12 <= dollars(0):
        return no_value(evidence=[line_12_source, source])

    filed_and_paid_march_2 = fact(
        context,
        "ca.form5805f.filed_and_paid_by_march_2_2026",
        type="boolean",
        label="Filed 2025 tax return and paid full tax due by March 2, 2026",
        description="Whether you filed your 2025 California tax return and paid the full amount of tax due by March 2, 2026.",
    )
    if filed_and_paid_march_2:
        return no_value(evidence=[exc_1_source, source])

    line_9 = field(context, "ca.source_documents.2025_5805_f.page_1.field_11", type="money")
    if line_9 is not None:
        nr_tax_after_credits = semantic_value(
            context, "ca.form540nr.tax_after_credits", type="money"
        )
        if nr_tax_after_credits is not None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                description="Your California filing status on Form 540NR.",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
            threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
        else:
            f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
            if f540_tax_less_credits is not None:
                status = choice(
                    context,
                    "filing_status",
                    label="Filing status",
                    description="Your California filing status on Form 540.",
                    options={
                        "single": "Single",
                        "married_filing_jointly": "Married/RDP filing jointly",
                        "married_filing_separately": "Married/RDP filing separately",
                        "head_of_household": "Head of household",
                        "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    },
                )
                threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
            else:
                threshold = dollars(500)

        prior_withholding = fact(
            context,
            "ca.form5805f.prior_year_withholding",
            type="money",
            label="2024 California withholding taxes",
            description="2024 California withholding taxes from 2024 Form 540 (lines 71 and 73), Form 540NR (lines 81 and 83), or Form 541 (lines 29 and 31).",
        )
        prior_wh = prior_withholding if prior_withholding is not None else dollars(0)
        if line_9 - prior_wh < threshold:
            return no_value(evidence=[exc_2_source, source])
    else:
        no_prior_liability = fact(
            context,
            "ca.form5805f.no_prior_year_tax_liability_full_year",
            type="boolean",
            label="Had no 2024 tax liability and a full 12-month 2024 taxable year",
            description="Whether you had no California tax liability for 2024 and your 2024 taxable year was a full 12 months (whether or not you were required to file a return).",
        )
        if no_prior_liability:
            return no_value(evidence=[exc_4_source, source])

    paid_date = fact(
        context,
        "underpayment_payment_or_due_date",
        type="date",
        label="Date the line 12 underpayment was paid",
        description="Date the amount on line 12 was paid. Leave blank if not paid by the return due date.",
    )
    if semantic_value(context, "ca.form540nr.tax_after_credits", type="money") is not None:
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year ending month")
    elif semantic_value(context, "tax_less_credits", type="money") is not None:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year ending month")
    else:
        fy_end = None
    if fy_end in ("1", "01", "Jan", "January", "jan", "january", "JAN", "JANUARY"):
        due_date = date("2026-05-15")
    elif fy_end in ("2", "02", "Feb", "February", "feb", "february", "FEB", "FEBRUARY"):
        due_date = date("2026-06-15")
    elif fy_end in ("3", "03", "Mar", "March", "mar", "march", "MAR", "MARCH"):
        due_date = date("2026-07-15")
    elif fy_end in ("4", "04", "Apr", "April", "apr", "april", "APR", "APRIL"):
        due_date = date("2026-08-17")
    elif fy_end in ("5", "05", "May", "may", "MAY"):
        due_date = date("2026-09-15")
    elif fy_end in ("6", "06", "Jun", "June", "jun", "june", "JUN", "JUNE"):
        due_date = date("2026-10-15")
    elif fy_end in ("7", "07", "Jul", "July", "jul", "july", "JUL", "JULY"):
        due_date = date("2026-11-16")
    elif fy_end in ("8", "08", "Aug", "August", "aug", "august", "AUG", "AUGUST"):
        due_date = date("2026-12-15")
    elif fy_end in ("9", "09", "Sep", "Sept", "September", "sep", "sept", "september", "SEP", "SEPT", "SEPTEMBER"):
        due_date = date("2027-01-15")
    elif fy_end in ("10", "Oct", "October", "oct", "october", "OCT", "OCTOBER"):
        due_date = date("2027-02-16")
    elif fy_end in ("11", "Nov", "November", "nov", "november", "NOV", "NOVEMBER"):
        due_date = date("2027-03-15")
    else:
        due_date = date("2026-04-15")
    if paid_date is None:
        return value(due_date, evidence=[source])
    return value(min(paid_date, due_date), evidence=[source])

@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_16",
    type="whole_number",
    mode="calculated",
    provides="underpayment_days_subject_to_penalty",
)
def underpayment_days_subject_to_penalty(context):
    source = embedded(
        "Number of days after January 15, 2026, to and including the date on line 13"
    )
    line_13 = field(context, "ca.source_documents.2025_5805_f.page_1.field_15", type="date")
    if line_13 is None:
        return no_value(evidence=[source])
    if semantic_value(context, "ca.form540nr.tax_after_credits", type="money") is not None:
        fy_end = fact(context, "ca.form540nr.fiscal_year_end_month", type="text", label="Fiscal year ending month")
    elif semantic_value(context, "tax_less_credits", type="money") is not None:
        fy_end = fact(context, "fiscal_year_end_month", type="text", label="Fiscal year ending month")
    else:
        fy_end = None
    if fy_end in ("1", "01", "Jan", "January", "jan", "january", "JAN", "JANUARY"):
        start_date = date("2026-02-17")
    elif fy_end in ("2", "02", "Feb", "February", "feb", "february", "FEB", "FEBRUARY"):
        start_date = date("2026-03-16")
    elif fy_end in ("3", "03", "Mar", "March", "mar", "march", "MAR", "MARCH"):
        start_date = date("2026-04-15")
    elif fy_end in ("4", "04", "Apr", "April", "apr", "april", "APR", "APRIL"):
        start_date = date("2026-05-15")
    elif fy_end in ("5", "05", "May", "may", "MAY"):
        start_date = date("2026-06-15")
    elif fy_end in ("6", "06", "Jun", "June", "jun", "june", "JUN", "JUNE"):
        start_date = date("2026-07-15")
    elif fy_end in ("7", "07", "Jul", "July", "jul", "july", "JUL", "JULY"):
        start_date = date("2026-08-17")
    elif fy_end in ("8", "08", "Aug", "August", "aug", "august", "AUG", "AUGUST"):
        start_date = date("2026-09-15")
    elif fy_end in ("9", "09", "Sep", "Sept", "September", "sep", "sept", "september", "SEP", "SEPT", "SEPTEMBER"):
        start_date = date("2026-10-15")
    elif fy_end in ("10", "Oct", "October", "oct", "october", "OCT", "OCTOBER"):
        start_date = date("2026-11-16")
    elif fy_end in ("11", "Nov", "November", "nov", "november", "NOV", "NOVEMBER"):
        start_date = date("2026-12-15")
    else:
        start_date = date("2026-01-15")
    if line_13 <= start_date:
        return value(whole_number(0), evidence=[source])
    return value(whole_number((line_13 - start_date).days), evidence=[source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_17",
    type="money",
    mode="calculated",
    provides="underpayment_penalty",
)
def underpayment_penalty(context):
    source_1 = embedded("Penalty:")
    if not fact(context, "is_farmer_or_fisherman", type="boolean", label="Qualifying farmer or fisherman"):
        return no_value(evidence=[source_1])
    source_2 = embedded("Number of days on line 14")
    source_3 = embedded("365")
    source_4 = embedded("x .07 x underpayment on line 12. Enter the result here.")
    line_12_source = embedded(
        "Underpayment. Subtract line 11 from line 10. If zero or less, you do not owe a penalty. Be sure to check the box"
    )
    exc_1_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0006",
        "You do not owe a penalty for 2025 if any of the following apply:\n\n1. You ﬁle your 2025 tax return and pay the full amount of tax due by March 2, 2026.",
    )
    exc_2_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0006",
        "2. The tax for 2024, after credits, was less than $500 ($250 if married/registered domestic partner (RDP) ﬁlling\nseparately) calculated as follows:",
    )
    exc_4_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0006",
        "4. You had no tax liability for 2024 and your 2024 tax return was for a full 12 months (or would have been if you were\nrequired to ﬁle). You do not need to have had income in each month.",
    )

    line_12 = field(context, "ca.source_documents.2025_5805_f.page_1.field_14", type="money")
    if line_12 is None or line_12 <= dollars(0):
        return no_value(evidence=[line_12_source, source_1, source_2, source_3, source_4])

    filed_and_paid_march_2 = fact(
        context,
        "ca.form5805f.filed_and_paid_by_march_2_2026",
        type="boolean",
        label="Filed 2025 tax return and paid full tax due by March 2, 2026",
        description="Whether you filed your 2025 California tax return and paid the full amount of tax due by March 2, 2026.",
    )
    if filed_and_paid_march_2:
        return value(dollars(0), evidence=[exc_1_source, source_1, source_2, source_3, source_4])

    line_9 = field(context, "ca.source_documents.2025_5805_f.page_1.field_11", type="money")
    if line_9 is not None:
        nr_tax_after_credits = semantic_value(
            context, "ca.form540nr.tax_after_credits", type="money"
        )
        if nr_tax_after_credits is not None:
            status = choice(
                context,
                "filing_status",
                label="Filing status",
                description="Your California filing status on Form 540NR.",
                options={
                    "single": "Single",
                    "married_filing_jointly": "Married/RDP filing jointly",
                    "married_filing_separately": "Married/RDP filing separately",
                    "head_of_household": "Head of household",
                    "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                },
            )
            threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
        else:
            f540_tax_less_credits = semantic_value(context, "tax_less_credits", type="money")
            if f540_tax_less_credits is not None:
                status = choice(
                    context,
                    "filing_status",
                    label="Filing status",
                    description="Your California filing status on Form 540.",
                    options={
                        "single": "Single",
                        "married_filing_jointly": "Married/RDP filing jointly",
                        "married_filing_separately": "Married/RDP filing separately",
                        "head_of_household": "Head of household",
                        "qualifying_surviving_spouse": "Qualifying surviving spouse/RDP",
                    },
                )
                threshold = dollars(250) if status == "married_filing_separately" else dollars(500)
            else:
                threshold = dollars(500)

        prior_withholding = fact(
            context,
            "ca.form5805f.prior_year_withholding",
            type="money",
            label="2024 California withholding taxes",
            description="2024 California withholding taxes from 2024 Form 540 (lines 71 and 73), Form 540NR (lines 81 and 83), or Form 541 (lines 29 and 31).",
        )
        prior_wh = prior_withholding if prior_withholding is not None else dollars(0)
        if line_9 - prior_wh < threshold:
            return value(
                dollars(0), evidence=[exc_2_source, source_1, source_2, source_3, source_4]
            )
    else:
        no_prior_liability = fact(
            context,
            "ca.form5805f.no_prior_year_tax_liability_full_year",
            type="boolean",
            label="Had no 2024 tax liability and a full 12-month 2024 taxable year",
            description="Whether you had no California tax liability for 2024 and your 2024 taxable year was a full 12 months (whether or not you were required to file a return).",
        )
        if no_prior_liability:
            return value(
                dollars(0), evidence=[exc_4_source, source_1, source_2, source_3, source_4]
            )

    line_14 = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_16", type="whole_number"
    )
    if line_14 is None:
        return no_value(evidence=[source_1, source_2, source_3, source_4])

    penalty = round_dollars(line_12 * (line_14 / 365) * 0.07)
    return value(penalty, evidence=[source_1, source_2, source_3, source_4])

@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_18",
    type="boolean",
    mode="user_entry",
)
def penalty_waiver_requested(context):
    source_1 = embedded(
        "To request a waiver, check the box on this line and provide an explanation below. Be sure to check the box on Form 540,"
    )
    source_2 = embedded(
        "line 113; Form 540NR, line 123; or Form 541, line 45. See General Information E"
    )
    instr_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0007",
        "Check the box on line 16.",
    )
    line_15 = field(context, "ca.source_documents.2025_5805_f.page_1.field_17", type="money")
    if line_15 is None or line_15 <= dollars(0):
        return no_value(evidence=[source_1, source_2, instr_source])

    requested = fact(
        context,
        "penalty_waiver_requested",
        type="boolean",
        label="Request a waiver of the underpayment penalty",
        description="Check if you are requesting a waiver of all or part of the underpayment of estimated tax penalty under General Information E.",
    )
    if requested is None:
        return no_value(evidence=[source_1, source_2, instr_source])
    return value(requested, evidence=[source_1, source_2, instr_source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_19",
    type="money",
    mode="calculated",
    provides="penalty_after_waiver",
)
def penalty_after_waiver(context):
    source = embedded(
        "To request a waiver, check the box on this line and provide an explanation below."
    )
    instr_calc = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0007",
        "Complete form FTB 5805F through line 15 without regard to the waiver. Write the amount you want waived in\nparentheses on the dotted line next to line 16. Subtract this amount from the total penalty you ﬁgured without\nregard to the waiver, and enter the result on line 16.",
    )
    instr_box = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0007",
        "Check the box on line 16.",
    )

    line_15 = field(context, "ca.source_documents.2025_5805_f.page_1.field_17", type="money")
    if line_15 is None or line_15 <= dollars(0):
        return no_value(evidence=[source, instr_calc, instr_box])

    waiver_requested = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_18", type="boolean"
    )
    if not waiver_requested:
        return no_value(evidence=[source, instr_calc, instr_box])

    waiver_amount = fact(
        context,
        "ca.form5805f.penalty_waiver_amount",
        type="money",
        label="Amount of penalty requested to be waived",
        description="The amount of the line 15 underpayment penalty you are requesting to be waived.",
    )
    if waiver_amount is None:
        return no_value(evidence=[source, instr_calc, instr_box])

    waiver = max(dollars(0), waiver_amount)
    result = max(dollars(0), line_15 - waiver)
    return value(result, evidence=[source, instr_calc, instr_box])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_20",
    type="text",
    mode="user_entry",
)
def penalty_waiver_explanation_line_1(context):
    source = embedded("provide an explanation below.")
    instr_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0007",
        "Below line 16, explain why you are requesting a waiver of the estimate penalty.",
    )
    waiver_requested = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_18", type="boolean"
    )
    if not waiver_requested:
        return no_value(evidence=[source, instr_source])

    explanation = fact(
        context,
        "penalty_waiver_explanation.line_1",
        type="text",
        label="Explanation for penalty waiver (line 1)",
        description="First line explaining why you are requesting a waiver of the underpayment of estimated tax penalty.",
    )
    if explanation is None:
        return no_value(evidence=[source, instr_source])
    return value(explanation, evidence=[source, instr_source])


@field_rule(
    target="ca.source_documents.2025_5805_f.page_1.field_21",
    type="text",
    mode="user_entry",
)
def penalty_waiver_explanation_line_2(context):
    source_1 = embedded(
        "16 To request a waiver, check the box on this line and provide an explanation below. Be sure to check the box on Form 540,"
    )
    source_2 = embedded(
        "line 113; Form 540NR, line 123; or Form 541, line 45. See General Information E"
    )
    instr_source = instruction(
        "ca.source_documents.2025_5805_f_instructions.section_0007",
        "Below line 16, explain why you are requesting a waiver of the estimate penalty.",
    )
    waiver_requested = field(
        context, "ca.source_documents.2025_5805_f.page_1.field_18", type="boolean"
    )
    if not waiver_requested:
        return no_value(evidence=[source_1, source_2, instr_source])

    explanation = fact(
        context,
        "penalty_waiver_explanation.line_2",
        type="text",
        label="Explanation for penalty waiver (line 2)",
        description="Second line explaining why you are requesting a waiver of the underpayment of estimated tax penalty.",
    )
    if explanation is None:
        return no_value(evidence=[source_1, source_2, instr_source])
    return value(explanation, evidence=[source_1, source_2, instr_source])
