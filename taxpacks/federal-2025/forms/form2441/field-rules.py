@field_rule(
    target="federal.source_documents.f2441.page_1.field_1",
    type="text",
    mode="user_entry",
)
def taxpayer_name_shown_on_return(context):
    val = fact(
        context,
        "taxpayer_name",
        type="text",
        label="Name(s) shown on return",
    )
    return value(val, evidence=[embedded("Name(s) shown on return")])


@field_rule(
    target="federal.source_documents.f2441.page_1.field_2",
    type="text",
    mode="user_entry",
)
def taxpayer_social_security_number(context):
    val = fact(
        context,
        "taxpayer_ssn",
        type="text",
        label="Your social security number",
    )
    return value(val, evidence=[embedded("Your social security number")])


@field_rule(
    target="federal.source_documents.f2441.page_1.field_3",
    type="boolean",
    mode="user_entry",
)
def married_filing_separately_exception_met(context):
    ev = [
        embedded(
            "A You can’t claim a credit for child and dependent care expenses if your filing status is married filing separately unless you meet the"
        )
    ]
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
    if status != "married_filing_separately":
        return no_value(evidence=ev)
    val = fact(
        context,
        "married_filing_separately_exception_met",
        type="boolean",
        label="A You can’t claim a credit for child and dependent care expenses if your filing status is married filing separately unless you meet the requirements listed in the instructions under Married Persons Filing Separately. If you meet these requirements, check this box",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f2441.page_1.field_4",
    type="boolean",
    mode="user_entry",
)
def student_or_disabled_deemed_income(context):
    val = fact(
        context,
        "student_or_disabled_deemed_income",
        type="boolean",
        label="B If you or your spouse was a student or was disabled during 2025 and you’re entering deemed income of $250 or $500 a month on Form 2441 based on the income rules listed in the instructions under If You or Your Spouse Was a Student or Disabled, check this box",
    )
    return value(
        val,
        evidence=[
            embedded(
                "B If you or your spouse was a student or was disabled during 2025 and you’re entering deemed income of $250 or $500 a month on"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_5",
    type="boolean",
    mode="user_entry",
)
def more_than_three_care_providers(context):
    val = fact(
        context,
        "more_than_three_care_providers",
        type="boolean",
        label="If you have more than three care providers, see the instructions and check this box",
    )
    return value(
        val,
        evidence=[
            embedded(
                "If you have more than three care providers, see the instructions and check this box"
            )
        ],
    )

@field_rule(target="federal.source_documents.f2441.page_1.field_6", type="text", mode="user_entry")
def care_provider_1_name(context):
    val = fact(context, "care_provider_name.provider_1", type="text", label="Care provider 1 name",
               description="Name of the first person or organization that provided the care")
    return value(val, evidence=[embedded("(a) Care provider’s"), instruction("federal.source_documents.i2441.section_0012", "Enter the care provider's name and address.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_7", type="text", mode="user_entry")
def care_provider_1_address(context):
    val = fact(context, "care_provider_address.provider_1", type="text", label="Care provider 1 address",
               description="Number, street, apt. no., city, state, and ZIP code of the first care provider")
    return value(val, evidence=[embedded("(number, street, apt. no., city, state, and ZIP code)"), instruction("federal.source_documents.i2441.section_0012", "Enter the care provider's name and address.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_8", type="text", mode="user_entry")
def care_provider_1_id_number(context):
    val = fact(context, "care_provider_id_number.provider_1", type="text", label="Care provider 1 identifying number (SSN or EIN)")
    return value(val, evidence=[embedded("(c) Identifying number"), instruction("federal.source_documents.i2441.section_0012", "Otherwise, enter the\nprovider's employer identification number (EIN).")])


@field_rule(target="federal.source_documents.f2441.page_1.field_9", type="boolean", mode="choice")
def care_provider_1_household_employee_yes(context):
    ans = choice(context, "care_provider_is_household_employee.provider_1", label="Was care provider 1 your household employee in 2025?",
                 options={"no": "No", "yes": "Yes"})
    return value(boolean(ans == "yes"), evidence=[embedded("household employee in 2025?")])


@field_rule(target="federal.source_documents.f2441.page_1.field_10", type="boolean", mode="choice")
def care_provider_1_household_employee_no(context):
    ans = choice(context, "care_provider_is_household_employee.provider_1", label="Was care provider 1 your household employee in 2025?",
                 options={"no": "No", "yes": "Yes"})
    return value(boolean(ans == "no"), evidence=[embedded("household employee in 2025?")])


@field_rule(target="federal.source_documents.f2441.page_1.field_11", type="money", mode="user_entry")
def care_provider_1_amount_paid(context):
    val = fact(context, "care_provider_amount_paid.provider_1", type="money", label="Amount paid to care provider 1 in 2025",
               description="Total amount actually paid in 2025 to this care provider, including amounts your employer paid to a third party on your behalf")
    return value(val, evidence=[embedded("(e) Amount paid"), instruction("federal.source_documents.i2441.section_0012", "Enter the total amount you actually paid in 2025 to the care\nprovider.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_12", type="text", mode="user_entry")
def care_provider_2_name(context):
    val = fact(context, "care_provider_name.provider_2", type="text", label="Care provider 2 name",
               description="Name of the second person or organization that provided the care")
    return value(val, evidence=[embedded("(a) Care provider’s"), instruction("federal.source_documents.i2441.section_0012", "Enter the care provider's name and address.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_13", type="text", mode="user_entry")
def care_provider_2_address(context):
    val = fact(context, "care_provider_address.provider_2", type="text", label="Care provider 2 address",
               description="Number, street, apt. no., city, state, and ZIP code of the second care provider")
    return value(val, evidence=[embedded("(number, street, apt. no., city, state, and ZIP code)"), instruction("federal.source_documents.i2441.section_0012", "Enter the care provider's name and address.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_14", type="text", mode="user_entry")
def care_provider_2_id_number(context):
    val = fact(context, "care_provider_id_number.provider_2", type="text", label="Care provider 2 identifying number (SSN or EIN)")
    return value(val, evidence=[embedded("(c) Identifying number"), instruction("federal.source_documents.i2441.section_0012", "Otherwise, enter the\nprovider's employer identification number (EIN).")])


@field_rule(target="federal.source_documents.f2441.page_1.field_15", type="boolean", mode="choice")
def care_provider_2_household_employee_yes(context):
    p2_name = field(context, "federal.source_documents.f2441.page_1.field_12", type="text")
    if p2_name is None or p2_name == "":
        return no_value(evidence=[embedded("household employee in 2025?")])
    ans = choice(context, "care_provider_is_household_employee.provider_2", label="Was care provider 2 your household employee in 2025?",
                 options={"no": "No", "yes": "Yes"})
    return value(boolean(ans == "yes"), evidence=[embedded("household employee in 2025?")])


@field_rule(target="federal.source_documents.f2441.page_1.field_16", type="boolean", mode="choice")
def care_provider_2_household_employee_no(context):
    p2_name = field(context, "federal.source_documents.f2441.page_1.field_12", type="text")
    if p2_name is None or p2_name == "":
        return no_value(evidence=[embedded("household employee in 2025?")])
    ans = choice(context, "care_provider_is_household_employee.provider_2", label="Was care provider 2 your household employee in 2025?",
                 options={"no": "No", "yes": "Yes"})
    return value(boolean(ans == "no"), evidence=[embedded("household employee in 2025?")])


@field_rule(target="federal.source_documents.f2441.page_1.field_17", type="money", mode="user_entry")
def care_provider_2_amount_paid(context):
    val = fact(context, "care_provider_amount_paid.provider_2", type="money", label="Amount paid to care provider 2 in 2025",
               description="Total amount actually paid in 2025 to this care provider, including amounts your employer paid to a third party on your behalf")
    return value(val, evidence=[embedded("(e) Amount paid"), instruction("federal.source_documents.i2441.section_0012", "Enter the total amount you actually paid in 2025 to the care\nprovider.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_18", type="text", mode="user_entry")
def care_provider_3_name(context):
    val = fact(context, "care_provider_name.provider_3", type="text", label="Care provider 3 name",
               description="Name of the third person or organization that provided the care")
    return value(val, evidence=[embedded("1 (a) Care provider’s name"), instruction("federal.source_documents.i2441.section_0012", "Enter the care provider's name and address.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_19", type="text", mode="user_entry")
def care_provider_3_address(context):
    val = fact(context, "care_provider_address.provider_3", type="text", label="Care provider 3 address",
               description="Number, street, apt. no., city, state, and ZIP code of the third care provider")
    return value(val, evidence=[embedded("(b) Address (number, street, apt. no., city, state, and ZIP code)"), instruction("federal.source_documents.i2441.section_0012", "Enter the care provider's name and address.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_20", type="text", mode="user_entry")
def care_provider_3_id_number(context):
    val = fact(context, "care_provider_id_number.provider_3", type="text", label="Care provider 3 identifying number (SSN or EIN)")
    return value(val, evidence=[embedded("(c) Identifying number (SSN or EIN)"), instruction("federal.source_documents.i2441.section_0012", "Otherwise, enter the\nprovider's employer identification number (EIN).")])

@field_rule(target="federal.source_documents.f2441.page_1.field_21", type="boolean", mode="choice")
def care_provider_3_household_employee_yes(context):
    p3_name = field(context, "federal.source_documents.f2441.page_1.field_18", type="text")
    if p3_name is None or p3_name == "":
        return no_value(evidence=[embedded("(d) Was the care provider your household employee in 2025?")])
    ans = choice(context, "care_provider_is_household_employee.provider_3", label="Was care provider 3 your household employee in 2025?",
                 options={"no": "No", "yes": "Yes"})
    return value(boolean(ans == "yes"), evidence=[embedded("(d) Was the care provider your household employee in 2025?"), instruction("federal.source_documents.i2441.section_0012", "You must check either the \"Yes\" or \"No\" box in column (d) to\nindicate whether or not the care provider listed in column (a) was\nyour household employee during the year.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_22", type="boolean", mode="choice")
def care_provider_3_household_employee_no(context):
    p3_name = field(context, "federal.source_documents.f2441.page_1.field_18", type="text")
    if p3_name is None or p3_name == "":
        return no_value(evidence=[embedded("(d) Was the care provider your household employee in 2025?")])
    ans = choice(context, "care_provider_is_household_employee.provider_3", label="Was care provider 3 your household employee in 2025?",
                 options={"no": "No", "yes": "Yes"})
    return value(boolean(ans == "no"), evidence=[embedded("(d) Was the care provider your household employee in 2025?"), instruction("federal.source_documents.i2441.section_0012", "You must check either the \"Yes\" or \"No\" box in column (d) to\nindicate whether or not the care provider listed in column (a) was\nyour household employee during the year.")])


@field_rule(target="federal.source_documents.f2441.page_1.field_23", type="money", mode="user_entry")
def care_provider_3_amount_paid(context):
    val = fact(context, "care_provider_amount_paid.provider_3", type="money", label="Amount paid to care provider 3 in 2025",
               description="Total amount actually paid in 2025 to this care provider, including amounts your employer paid to a third party on your behalf")
    return value(val, evidence=[embedded("(e) Amount paid (see instructions)"), instruction("federal.source_documents.i2441.section_0012", "Enter the total amount you actually paid in 2025 to the care\nprovider.")])

@field_rule(
    target="federal.source_documents.f2441.page_1.field_24",
    type="boolean",
    mode="user_entry",
)
def more_than_three_qualifying_persons(context):
    val = fact(
        context,
        "more_than_three_qualifying_persons",
        type="boolean",
        label="2 Information about your qualifying person(s). If you have more than three qualifying persons, see the instructions and check this box",
    )
    return value(
        val,
        evidence=[
            embedded(
                "2 Information about your qualifying person(s). If you have more than three qualifying persons, see the instructions and check this box"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_25",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_1",
        type="text",
        label="2 (a) Qualifying person’s name - First",
    )
    return value(
        val,
        evidence=[
            embedded("(a) Qualifying person’s name"),
            embedded("First"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_26",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_1",
        type="text",
        label="2 (a) Qualifying person’s name - Last",
    )
    return value(
        val,
        evidence=[
            embedded("(a) Qualifying person’s name"),
            embedded("Last"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_27",
    type="text",
    mode="user_entry",
)
def qualifying_person_1_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_1",
        type="text",
        label="2 (b) Qualifying person’s social security number",
    )
    return value(
        val,
        evidence=[
            embedded("(b) Qualifying person’s social security number")
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_28",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_1_is_over_12_and_disabled(context):
    val = fact(
        context,
        "qualifying_person_is_over_12_and_disabled.qualifying_person_1",
        type="boolean",
        label="2 (c) Check here if the qualifying person was over age 12 and was disabled.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "(c) Check here if the qualifying person was over age 12 and was disabled."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_29",
    type="money",
    mode="user_entry",
)
def qualifying_person_1_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_1",
        type="money",
        label="2 (d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "(d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_30",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_2",
        type="text",
        label="2 (a) Qualifying person’s name - First",
    )
    return value(
        val,
        evidence=[
            embedded("(a) Qualifying person’s name"),
            embedded("First"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_31",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_2",
        type="text",
        label="2 (a) Qualifying person’s name - Last",
    )
    return value(
        val,
        evidence=[
            embedded("(a) Qualifying person’s name"),
            embedded("Last"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_32",
    type="text",
    mode="user_entry",
)
def qualifying_person_2_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_2",
        type="text",
        label="2 (b) Qualifying person’s social security number",
    )
    return value(
        val,
        evidence=[
            embedded("(b) Qualifying person’s social security number")
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_33",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_2_is_over_12_and_disabled(context):
    val = fact(
        context,
        "qualifying_person_is_over_12_and_disabled.qualifying_person_2",
        type="boolean",
        label="2 (c) Check here if the qualifying person was over age 12 and was disabled.",
    )
    return value(
        val,
        evidence=[
            embedded(
                "(c) Check here if the qualifying person was over age 12 and was disabled."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_34",
    type="money",
    mode="user_entry",
)
def qualifying_person_2_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_2",
        type="money",
        label="2 (d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)",
    )
    return value(
        val,
        evidence=[
            embedded(
                "(d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)"
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_35",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_first_name(context):
    val = fact(
        context,
        "qualifying_person_first_name.qualifying_person_3",
        type="text",
        label="2 (a) Qualifying person’s name - First",
    )
    return value(
        val,
        evidence=[
            embedded("(a) Qualifying person’s name"),
            embedded("First"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_36",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_last_name(context):
    val = fact(
        context,
        "qualifying_person_last_name.qualifying_person_3",
        type="text",
        label="2 (a) Qualifying person’s name - Last",
    )
    return value(
        val,
        evidence=[
            embedded("(a) Qualifying person’s name"),
            embedded("Last"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_37",
    type="text",
    mode="user_entry",
)
def qualifying_person_3_ssn(context):
    val = fact(
        context,
        "qualifying_person_ssn.qualifying_person_3",
        type="text",
        label="2 (b) Qualifying person’s social security number",
    )
    return value(
        val,
        evidence=[
            embedded("(b) Qualifying person’s"),
            embedded("social security number"),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_38",
    type="boolean",
    mode="user_entry",
)
def qualifying_person_3_is_over_12_and_disabled(context):
    val = fact(
        context,
        "qualifying_person_is_over_12_and_disabled.qualifying_person_3",
        type="boolean",
        label="2 (c) Check here if the qualifying person was over age 12 and was disabled.",
    )
    return value(
        val,
        evidence=[
            embedded("(c) Check here if the"),
            embedded("qualifying person was over"),
            embedded("age 12 and was disabled."),
        ],
    )

@field_rule(target="federal.source_documents.f2441.page_1.field_39", type="money", mode="user_entry")
def qualifying_person_3_qualified_expenses(context):
    val = fact(
        context,
        "qualifying_person_qualified_expenses.qualifying_person_3",
        type="money",
        label="2 (d) Qualified expenses you incurred and paid in 2025 for the person listed in column (a)",
        description="Qualified expenses you incurred and paid in 2025 for the third qualifying person. If you completed Part III, don't include any benefits shown on line 28.",
    )
    return value(
        val,
        evidence=[
            embedded("(d) Qualified expenses"),
            instruction(
                "federal.source_documents.i2441.section_0013",
                "Enter the qualified expenses you incurred and paid in 2025 for\nthe person listed in column (a).",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_40",
    type="money",
    mode="calculated",
    provides="qualified_expenses_or_part_iii_amount",
)
def line_3_qualified_expenses_limited(context):
    form_text = embedded(
        "Add the amounts in column (d) of line 2. Don’t enter more than $3,000 if you had one qualifying person"
    )
    form_text_2 = embedded(
        "or $6,000 if you had two or more persons. If you completed Part III, enter the amount from line 31"
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 > dollars(0) or line_13 > dollars(0):
        line_31 = field(context, "federal.source_documents.f2441.page_2.field_22", type="money")
        if line_31 is not None:
            return value(line_31, evidence=[form_text, form_text_2])
        return value(dollars(0), evidence=[form_text, form_text_2])
    exp_1 = field(context, "federal.source_documents.f2441.page_1.field_29", type="money", blank="zero")
    exp_2 = field(context, "federal.source_documents.f2441.page_1.field_34", type="money", blank="zero")
    exp_3 = field(context, "federal.source_documents.f2441.page_1.field_39", type="money", blank="zero")
    fn_1 = field(context, "federal.source_documents.f2441.page_1.field_25", type="text")
    ln_1 = field(context, "federal.source_documents.f2441.page_1.field_26", type="text")
    ssn_1 = field(context, "federal.source_documents.f2441.page_1.field_27", type="text")
    fn_2 = field(context, "federal.source_documents.f2441.page_1.field_30", type="text")
    ln_2 = field(context, "federal.source_documents.f2441.page_1.field_31", type="text")
    ssn_2 = field(context, "federal.source_documents.f2441.page_1.field_32", type="text")
    fn_3 = field(context, "federal.source_documents.f2441.page_1.field_35", type="text")
    ln_3 = field(context, "federal.source_documents.f2441.page_1.field_36", type="text")
    ssn_3 = field(context, "federal.source_documents.f2441.page_1.field_37", type="text")
    more_than_three = field(context, "federal.source_documents.f2441.page_1.field_24", type="boolean")
    count = 0
    if exp_1 > dollars(0) or (fn_1 is not None and fn_1 != "") or (ln_1 is not None and ln_1 != "") or (ssn_1 is not None and ssn_1 != ""):
        count = count + 1
    if exp_2 > dollars(0) or (fn_2 is not None and fn_2 != "") or (ln_2 is not None and ln_2 != "") or (ssn_2 is not None and ssn_2 != ""):
        count = count + 1
    if exp_3 > dollars(0) or (fn_3 is not None and fn_3 != "") or (ln_3 is not None and ln_3 != "") or (ssn_3 is not None and ssn_3 != ""):
        count = count + 1
    extra_exp = dollars(0)
    if more_than_three == True:
        count = count + 2
        extra_exp = fact(
            context,
            "additional_qualifying_persons_qualified_expenses",
            type="money",
            label="Total qualified expenses for additional qualifying persons listed on attached statement",
        ) or dollars(0)
    if count == 0:
        return no_value(evidence=[form_text, form_text_2])
    total = exp_1 + exp_2 + exp_3 + extra_exp
    if count >= 2:
        limit = dollars(6000)
    else:
        limit = dollars(3000)
    return value(min(total, limit), evidence=[form_text, form_text_2])


@field_rule(target="federal.source_documents.f2441.page_1.field_41", type="money", mode="user_entry")
def line_4_taxpayer_earned_income(context):
    val = fact(
        context,
        "taxpayer_earned_income",
        type="money",
        label="Your earned income for the dependent care credit",
        description="Your earned income figured per the Form 2441 instructions for lines 4 and 5 (wages from Form 1040 line 1z less excluded foreign earned income, net self-employment earnings less the deductible part of SE tax, any elected nontaxable combat pay, and any deemed $250/$500 monthly income if you were a student or disabled).",
    )
    return value(
        val,
        evidence=[
            embedded("Enter your earned income. See instructions"),
            instruction(
                "federal.source_documents.i2441.section_0013",
                "Enter your earned income on line 4 and your\nspouse's earned income on line 5.",
            ),
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_42",
    type="money",
    mode="calculated",
    provides="spouse_earned_income",
)
def line_5_spouse_earned_income(context):
    form_text = embedded("all others, enter the amount from line 4")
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
    if status == "married_filing_jointly":
        spouse = fact(
            context,
            "spouse_earned_income_for_dependent_care_credit",
            type="money",
            label="Spouse's earned income for the dependent care credit",
            description="Your spouse's earned income figured separately per the Form 2441 instructions for lines 4 and 5, including deemed income of $250 ($500 if two or more qualifying persons) for each month your spouse was a student or disabled.",
        )
        return value(
            spouse,
            evidence=[
                form_text,
                instruction(
                    "federal.source_documents.i2441.section_0013",
                    "If filing jointly, figure your and your spouse's earned income\nseparately. Enter your earned income on line 4 and your\nspouse's earned income on line 5.",
                ),
            ],
        )
    line_4 = field(context, "federal.source_documents.f2441.page_1.field_41", type="money")
    if line_4 is None:
        return no_value(evidence=[form_text])
    return value(line_4, evidence=[form_text])


@field_rule(
    target="federal.source_documents.f2441.page_1.field_43",
    type="money",
    mode="calculated",
    provides="smallest_of_qualified_expenses_or_earned_incomes",
)
def line_6_smallest_of_lines_3_4_5(context):
    form_text = embedded("Enter the smallest of line 3, 4, or 5. If zero or less, enter -0-")
    line_3 = field(context, "federal.source_documents.f2441.page_1.field_40", type="money", blank="zero")
    line_4 = field(context, "federal.source_documents.f2441.page_1.field_41", type="money", blank="zero")
    line_5 = field(context, "federal.source_documents.f2441.page_1.field_42", type="money", blank="zero")
    smallest = min(line_3, line_4, line_5)
    return value(max(smallest, dollars(0)), evidence=[form_text])

@field_rule(
    target="federal.source_documents.f2441.page_1.field_44",
    type="money",
    mode="copied",
)
def adjusted_gross_income_copied(context):
    agi = semantic_value(context, "adjusted_gross_income", type="money")
    return value(
        agi,
        evidence=[
            embedded(
                "Enter the amount from Form 1040, 1040-SR, or 1040-NR, line 11a"
            )
        ],
    )

@field_rule(
    target="federal.source_documents.f2441.page_1.field_45",
    type="rate",
    mode="calculated",
    provides="credit_decimal_amount",
)
def credit_decimal_amount(context):
    line_7 = field(
        context,
        "federal.source_documents.f2441.page_1.field_44",
        type="money",
        blank="zero",
    )
    source = embedded(
        "Enter on line 8 the decimal amount shown below that applies to the amount on line 7."
    )
    decimal_rate = lookup(
        context,
        "federal.form2441.line8_decimal",
        keys=[line_7],
        type="rate",
        column="decimal_amount",
    )
    if decimal_rate is None:
        return no_value(evidence=[source])
    return value(decimal_rate, evidence=[source])

@field_rule(
    target="federal.source_documents.f2441.page_1.field_46",
    type="money",
    mode="calculated",
    provides="tentative_credit_before_prior_year_expenses",
)
def tentative_credit_before_prior_year_expenses(context):
    line_6 = field(
        context,
        "federal.source_documents.f2441.page_1.field_43",
        type="money",
        blank="zero",
    )
    line_8 = field(
        context, "federal.source_documents.f2441.page_1.field_45", type="rate"
    )
    source = embedded("Multiply line 6 by the decimal amount on line 8")
    if line_8 is None:
        return no_value(evidence=[source])
    return value(round_cents(line_6 * line_8), evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_1.field_47",
    type="money",
    mode="calculated",
    provides="prior_year_care_expenses_credit_amount",
)
def prior_year_care_expenses_credit_amount(context):
    source = embedded(
        "b If you paid 2024 expenses in 2025, complete Worksheet A in the instructions. Enter the amount"
    )
    source_b = embedded(
        "from line 13 of the worksheet here. Otherwise, enter -0- on line 9b and go to line 9c"
    )
    ws_quote_4 = instruction(
        "federal.source_documents.i2441.section_0016",
        "Enter $3,000 if you had one qualifying person ($6,000 if you had two or more)",
    )
    ws_quote_13 = instruction(
        "federal.source_documents.i2441.section_0016",
        "Multiply line 10 by line 12 and enter the amount here and on Form 2441, line 9b",
    )

    paid_2024_expenses = fact(
        context,
        "paid_2024_child_care_expenses_in_2025",
        type="boolean",
        label="Did you pay 2024 child and dependent care expenses in 2025?",
    )
    if not paid_2024_expenses:
        return value(dollars(0), evidence=[source, source_b])

    line_1 = fact(
        context,
        "form_2441_2024_line_3",
        type="money",
        label="2024 Form 2441, line 3 amount",
    )
    line_2 = record(
        context,
        "qualifying_expenses_2024_paid_in_2025",
        type="money",
        label="2024 qualified expenses paid in 2025",
    )
    if line_1 is None:
        line_1 = dollars(0)
    if line_2 is None:
        line_2 = dollars(0)

    line_3 = line_1 + line_2

    qualifying_persons_count_2024 = fact(
        context,
        "qualifying_persons_count_2024",
        type="whole_number",
        label="Number of qualifying persons in 2024",
    )
    if qualifying_persons_count_2024 is not None and qualifying_persons_count_2024 >= 2:
        line_4 = dollars(6000)
    else:
        line_4 = dollars(3000)

    line_5 = fact(
        context,
        "form_2441_2024_lines_24_and_25",
        type="money",
        label="2024 Form 2441, lines 24 and 25 dependent care benefits",
    )
    if line_5 is None:
        line_5 = dollars(0)

    if line_4 > line_5:
        line_6 = line_4 - line_5
    else:
        line_6 = dollars(0)

    line_7 = fact(
        context,
        "smaller_earned_income_2024",
        type="money",
        label="Smaller of your earned income or spouse's earned income for 2024",
    )
    if line_7 is None:
        line_7 = dollars(0)

    line_8 = min(line_3, line_6, line_7)

    line_9 = fact(
        context,
        "form_2441_2024_line_6",
        type="money",
        label="2024 Form 2441, line 6 amount",
    )
    if line_9 is None:
        line_9 = dollars(0)

    if line_8 <= line_9:
        return value(dollars(0), evidence=[source, source_b, ws_quote_13])

    line_10 = line_8 - line_9

    line_11 = fact(
        context,
        "adjusted_gross_income_2024",
        type="money",
        label="2024 Form 1040, line 11 adjusted gross income",
    )
    if line_11 is None:
        line_11 = dollars(0)

    line_12 = lookup(
        context,
        "federal.form2441.worksheet_a_decimal",
        keys=[line_11],
        type="rate",
        column="decimal_amount",
    )
    if line_12 is None:
        return no_value(evidence=[source, source_b, ws_quote_13])

    line_13 = round_cents(line_10 * line_12)
    return value(
        line_13,
        evidence=[
            source,
            source_b,
            ws_quote_4,
            ws_quote_13,
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_1.field_48",
    type="money",
    mode="calculated",
    provides="total_tentative_child_and_dependent_care_credit",
)
def total_tentative_child_and_dependent_care_credit(context):
    line_9a = field(
        context,
        "federal.source_documents.f2441.page_1.field_46",
        type="money",
        blank="zero",
    )
    line_9b = field(
        context,
        "federal.source_documents.f2441.page_1.field_47",
        type="money",
        blank="zero",
    )
    source = embedded("Add lines 9a and 9b and enter the result")
    return value(line_9a + line_9b, evidence=[source])

@field_rule(
    target="federal.source_documents.f2441.page_1.field_49",
    type="money",
    mode="calculated",
    provides="tax_liability_limit",
)
def line_10_tax_liability_limit(context):
    form_text = embedded(
        "Tax liability limit. Enter the amount from the Credit Limit Worksheet in the instructions"
    )
    ws_1 = instruction(
        "federal.source_documents.i2441.section_0014",
        "Enter the amount from Form 1040, 1040-SR, or\n1040-NR, line 18",
    )
    ws_2 = instruction(
        "federal.source_documents.i2441.section_0014",
        "Enter the amount from Schedule 3 (Form 1040), line 1\n(foreign tax credit) and line 6l (Form 8978, line 14)",
    )
    ws_3 = instruction(
        "federal.source_documents.i2441.section_0014",
        "Subtract line 2 from line 1. Also enter this amount on\nForm 2441, line 10. But if zero or less, stop; you can’t\ntake the credit",
    )
    line_1 = semantic_value(context, "tax_before_credits", type="money")
    if line_1 is None:
        return no_value(evidence=[form_text, ws_1, ws_3])
    ftc = semantic_value(
        context, "schedule3_line1_foreign_tax_credit", type="money", blank="zero"
    )
    f8978 = semantic_value(
        context, "negative_form_8978_adjustment_credit", type="money", blank="zero"
    )
    line_2 = ftc + f8978
    line_3 = line_1 - line_2
    if line_3 < dollars(0):
        line_3 = dollars(0)
    return value(line_3, evidence=[form_text, ws_1, ws_2, ws_3])

@field_rule(
    target="federal.source_documents.f2441.page_1.field_50",
    type="money",
    mode="calculated",
    provides="child_and_dependent_care_credit",
)
def credit_for_child_and_dependent_care_expenses(context):
    source = embedded(
        "Credit for child and dependent care expenses. Enter the smaller of line 9c or line 10 here and"
    )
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
        line_a = field(context, "federal.source_documents.f2441.page_1.field_3", type="boolean")
        # 26 U.S.C. § 21(e)(2): MFS filers cannot claim the credit unless the § 21(e)(4) Line A exception is met.
        if line_a != True:
            return value(dollars(0), evidence=[source])
    line_9c = field(
        context,
        "federal.source_documents.f2441.page_1.field_48",
        type="money",
        blank="zero",
    )
    line_10 = field(
        context,
        "federal.source_documents.f2441.page_1.field_49",
        type="money",
        blank="zero",
    )
    return value(min(line_9c, line_10), evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_1",
    type="money",
    mode="user_entry",
)
def dependent_care_benefits_received(context):
    val = fact(
        context,
        "dependent_care_benefits_received",
        type="money",
        label="12 Enter the total amount of dependent care benefits you received in 2025. Amounts you received as an employee should be shown in box 10 of your Form(s) W-2. Don’t include amounts reported as wages in box 1 of Form(s) W-2. If you were self-employed or a partner, include amounts you received under a dependent care assistance program from your sole proprietorship or partnership",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Enter the total amount of dependent care benefits you received in 2025."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_2.field_2",
    type="money",
    mode="user_entry",
)
def dependent_care_benefits_carried_over_from_prior_year(context):
    val = fact(
        context,
        "dependent_care_benefits_carried_over_from_prior_year",
        type="money",
        label="13 Enter the amount, if any, you carried over from 2024 and used in 2025 during the grace period. See instructions",
    )
    return value(
        val,
        evidence=[
            embedded(
                "Enter the amount, if any, you carried over from 2024 and used in 2025 during the grace period."
            )
        ],
    )


@field_rule(
    target="federal.source_documents.f2441.page_2.field_3",
    type="money",
    mode="user_entry",
)
def dependent_care_benefits_forfeited_or_carried_forward(context):
    ev = [
        embedded(
            "Enter the amount, if any, you forfeited or carried forward to 2026. See instructions ."
        )
    ]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    val = fact(
        context,
        "dependent_care_benefits_forfeited_or_carried_forward",
        type="money",
        label="14 Enter the amount, if any, you forfeited or carried forward to 2026. See instructions (subtracted)",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f2441.page_2.field_4",
    type="money",
    mode="calculated",
    provides="net_dependent_care_benefits",
)
def net_dependent_care_benefits(context):
    source = instruction(
        "federal.source_documents.i2441.section_0015",
        "Add the amounts on lines 12 and 13 and subtract from that total the amount on line 14. Enter the result on line 15.",
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
    line_14 = field(context, "federal.source_documents.f2441.page_2.field_3", type="money", blank="zero")
    return value(line_12 + line_13 - abs(line_14), evidence=[source])

@field_rule(target="federal.source_documents.f2441.page_2.field_5", type="money", mode="user_entry")
def line_16_qualified_expenses_incurred_current_year(context):
    ev = [
        embedded("Enter the total amount of qualified expenses incurred in 2025 for"),
        instruction(
            "federal.source_documents.i2441.section_0015",
            "Enter the total of all qualified expenses incurred in 2025 for the\ncare of your qualifying person(s).",
        ),
    ]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    val = fact(
        context,
        "qualified_expenses_incurred_current_year",
        type="money",
        label="Total qualified care expenses incurred in 2025",
        description="Total of all qualified expenses incurred in 2025 for the care of your qualifying person(s), no matter when they were paid.",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f2441.page_2.field_6",
    type="money",
    mode="calculated",
    provides="smaller_of_net_benefits_or_qualified_expenses",
)
def line_17_smaller_of_line_15_or_16(context):
    ev = [embedded("Enter the smaller of line 15 or 16")]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    line_15 = field(context, "federal.source_documents.f2441.page_2.field_4", type="money", blank="zero")
    line_16 = field(context, "federal.source_documents.f2441.page_2.field_5", type="money", blank="zero")
    return value(min(line_15, line_16), evidence=ev)


@field_rule(target="federal.source_documents.f2441.page_2.field_7", type="money", mode="user_entry")
def line_18_taxpayer_earned_income_part_iii(context):
    ev = [
        embedded("Enter your earned income. See instructions"),
        instruction(
            "federal.source_documents.i2441.section_0015",
            "If filing jointly, figure your and your spouse's earned income\nseparately. Enter your earned income on line 18 and your\nspouse's earned income on line 19.",
        ),
    ]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    val = fact(
        context,
        "taxpayer_earned_income_part_iii",
        type="money",
        label="Your earned income for dependent care benefits (Part III)",
        description="Your earned income figured as for lines 4 and 5 of Form 2441, but not including any dependent care benefits shown on line 12.",
    )
    return value(val, evidence=ev)


@field_rule(
    target="federal.source_documents.f2441.page_2.field_8",
    type="money",
    mode="calculated",
    provides="spouse_earned_income_or_applicable_amount_part_iii",
)
def line_19_spouse_or_applicable_earned_income(context):
    yes_quote = instruction(
        "federal.source_documents.i2441.section_0015",
        "Yes. Enter your earned income (from line 18) on line 19.",
    )
    no_quote = instruction(
        "federal.source_documents.i2441.section_0015",
        "No. Enter your spouse's earned income on line 19.",
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[yes_quote])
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
    need_spouse = False
    if status == "married_filing_jointly":
        need_spouse = True
    elif status == "married_filing_separately":
        line_a = field(context, "federal.source_documents.f2441.page_1.field_3", type="boolean")
        if line_a != True:
            need_spouse = True
    if need_spouse:
        spouse = fact(
            context,
            "spouse_earned_income_part_iii",
            type="money",
            label="Spouse's earned income for dependent care benefits (Part III)",
            description="Your spouse's earned income figured as for lines 4 and 5 of Form 2441 (including deemed income if a student or disabled), but not including dependent care benefits shown on line 12.",
        )
        return value(spouse, evidence=[embedded("If married filing jointly, enter your spouse’s"), no_quote])
    line_18 = field(context, "federal.source_documents.f2441.page_2.field_7", type="money")
    if line_18 is None:
        return no_value(evidence=[yes_quote])
    return value(line_18, evidence=[yes_quote])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_9",
    type="money",
    mode="calculated",
    provides="smallest_of_benefits_or_earned_incomes",
)
def line_20_smallest_of_lines_17_18_19(context):
    src = embedded("Enter the smallest of line 17, 18, or 19. If zero or less, enter -0-")
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[src])
    line_17 = field(context, "federal.source_documents.f2441.page_2.field_6", type="money", blank="zero")
    line_18 = field(context, "federal.source_documents.f2441.page_2.field_7", type="money", blank="zero")
    line_19 = field(context, "federal.source_documents.f2441.page_2.field_8", type="money", blank="zero")
    return value(max(min(line_17, line_18, line_19), dollars(0)), evidence=[src])

@field_rule(
    target="federal.source_documents.f2441.page_2.field_10",
    type="money",
    mode="calculated",
    provides="dependent_care_plan_limit",
)
def line_21_dependent_care_plan_limit(context):
    form_text = embedded("Enter $5,000 ($2,500 if married filing separately and you were")
    form_text_2 = embedded("required to enter your spouse’s earned income on line 19).")
    form_text_3 = embedded("However, don’t enter more than the maximum amount allowed")
    inst = instruction(
        "federal.source_documents.i2441.section_0015",
        "Enter on line 21 the maximum amount that you may exclude for\nthe year under your dependent care plan.",
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[form_text, form_text_2, form_text_3, inst])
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
    statutory = dollars(5000)
    if status == "married_filing_separately":
        line_a = field(context, "federal.source_documents.f2441.page_1.field_3", type="boolean")
        if line_a != True:
            statutory = dollars(2500)
    plan_max = fact(
        context,
        "dependent_care_plan_maximum_exclusion",
        type="money",
        label="Maximum exclusion allowed under your dependent care plan",
        description="The maximum amount your employer's dependent care plan allows you to exclude for 2025. Leave blank if your plan has no lower limit than the statutory amount.",
    )
    if plan_max is None:
        return value(statutory, evidence=[form_text, form_text_2, form_text_3, inst])
    return value(min(statutory, plan_max), evidence=[form_text, form_text_2, form_text_3, inst])


@field_rule(target="federal.source_documents.f2441.page_2.field_11", type="boolean", mode="choice")
def line_22_sole_proprietorship_or_partnership_no(context):
    ev = [embedded("22 Is any amount on line 12 or 13 from your sole proprietorship or partnership?")]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    ans = choice(
        context,
        "any_amount_from_sole_proprietorship_or_partnership",
        label="Is any amount on line 12 or 13 from your sole proprietorship or partnership?",
        options={"no": "No", "yes": "Yes"},
    )
    return value(boolean(ans == "no"), evidence=ev)


@field_rule(target="federal.source_documents.f2441.page_2.field_12", type="boolean", mode="choice")
def line_22_sole_proprietorship_or_partnership_yes(context):
    ev = [embedded("22 Is any amount on line 12 or 13 from your sole proprietorship or partnership?")]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    ans = choice(
        context,
        "any_amount_from_sole_proprietorship_or_partnership",
        label="Is any amount on line 12 or 13 from your sole proprietorship or partnership?",
        options={"no": "No", "yes": "Yes"},
    )
    return value(boolean(ans == "yes"), evidence=ev)


@field_rule(target="federal.source_documents.f2441.page_2.field_13", type="money", mode="user_entry")
def line_22_sole_proprietorship_or_partnership_amount(context):
    src = embedded("Yes. Enter the amount here")
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[src])
    ans = choice(
        context,
        "any_amount_from_sole_proprietorship_or_partnership",
        label="Is any amount on line 12 or 13 from your sole proprietorship or partnership?",
        options={"no": "No", "yes": "Yes"},
    )
    if ans == "no":
        return value(dollars(0), evidence=[src])
    if ans != "yes":
        return no_value(evidence=[src])
    val = fact(
        context,
        "sole_proprietorship_or_partnership_benefits_amount",
        type="money",
        label="Amount on line 12 or 13 from your sole proprietorship or partnership",
        description="Portion of the dependent care benefits on lines 12 and 13 received under a dependent care assistance program from your own sole proprietorship or partnership.",
    )
    return value(val, evidence=[src])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_14",
    type="money",
    mode="calculated",
    provides="benefits_after_sole_proprietorship_or_partnership_amount",
)
def line_23_subtract_line_22_from_line_15(context):
    ev = [embedded("23 Subtract line 22 from line 15"), embedded("No. Enter -0-.")]
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=ev)
    line_15 = field(context, "federal.source_documents.f2441.page_2.field_4", type="money", blank="zero")
    line_22 = field(context, "federal.source_documents.f2441.page_2.field_13", type="money", blank="zero")
    return value(line_15 - line_22, evidence=ev)

@field_rule(
    target="federal.source_documents.f2441.page_2.field_15",
    type="money",
    mode="calculated",
    provides="deductible_dependent_care_benefits",
)
def deductible_dependent_care_benefits(context):
    source = embedded(
        "24 Deductible benefits. Enter the smallest of line 20, 21, or 22. Also, include this amount on the appropriate line(s) of your return. See instructions"
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
    line_20 = field(context, "federal.source_documents.f2441.page_2.field_9", type="money", blank="zero")
    line_21 = field(context, "federal.source_documents.f2441.page_2.field_10", type="money", blank="zero")
    line_22 = field(context, "federal.source_documents.f2441.page_2.field_13", type="money", blank="zero")
    return value(min(line_20, line_21, line_22), evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_16",
    type="money",
    mode="calculated",
    provides="excluded_dependent_care_benefits",
)
def excluded_dependent_care_benefits(context):
    source = embedded(
        "25 Excluded benefits. If you checked “No” on line 22, enter the smaller of line 20 or line 21. Otherwise, subtract line 24 from the smaller of line 20 or line 21. If zero or less, enter -0-"
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
    has_sole_prop = choice(
        context,
        "any_amount_from_sole_proprietorship_or_partnership",
        label="Is any amount on line 12 or 13 from your sole proprietorship or partnership?",
        options={"no": "No", "yes": "Yes"},
    )
    line_20 = field(context, "federal.source_documents.f2441.page_2.field_9", type="money", blank="zero")
    line_21 = field(context, "federal.source_documents.f2441.page_2.field_10", type="money", blank="zero")
    line_24 = field(context, "federal.source_documents.f2441.page_2.field_15", type="money", blank="zero")
    smaller = min(line_20, line_21)
    if has_sole_prop == "no":
        return value(smaller, evidence=[source])
    res = smaller - line_24
    if res < dollars(0):
        return value(dollars(0), evidence=[source])
    return value(res, evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_17",
    type="money",
    mode="calculated",
    provides="taxable_dependent_care_benefits",
)
def taxable_dependent_care_benefits(context):
    source = embedded(
        "26 Taxable benefits. Subtract line 25 from line 23. If zero or less, enter -0-. Also, enter this amount on Form 1040, 1040-SR, or 1040-NR, line 1e"
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
    line_23 = field(context, "federal.source_documents.f2441.page_2.field_14", type="money", blank="zero")
    line_25 = field(context, "federal.source_documents.f2441.page_2.field_16", type="money", blank="zero")
    res = line_23 - line_25
    if res < dollars(0):
        return value(dollars(0), evidence=[source])
    return value(res, evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_18",
    type="money",
    mode="calculated",
    provides="qualifying_person_expense_limit_part_iii",
)
def qualifying_person_expense_limit_part_iii(context):
    source = embedded("27 Enter $3,000 ($6,000 if two or more qualifying persons)")
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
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
        line_a = field(context, "federal.source_documents.f2441.page_1.field_3", type="boolean")
        if line_a != True:
            return no_value(evidence=[source])
    exp1 = field(context, "federal.source_documents.f2441.page_1.field_29", type="money", blank="zero")
    exp2 = field(context, "federal.source_documents.f2441.page_1.field_34", type="money", blank="zero")
    exp3 = field(context, "federal.source_documents.f2441.page_1.field_39", type="money", blank="zero")
    fn1 = field(context, "federal.source_documents.f2441.page_1.field_25", type="text")
    ssn1 = field(context, "federal.source_documents.f2441.page_1.field_27", type="text")
    ln1 = field(context, "federal.source_documents.f2441.page_1.field_26", type="text")
    fn2 = field(context, "federal.source_documents.f2441.page_1.field_30", type="text")
    ln2 = field(context, "federal.source_documents.f2441.page_1.field_31", type="text")
    ssn2 = field(context, "federal.source_documents.f2441.page_1.field_32", type="text")
    fn3 = field(context, "federal.source_documents.f2441.page_1.field_35", type="text")
    ln3 = field(context, "federal.source_documents.f2441.page_1.field_36", type="text")
    ssn3 = field(context, "federal.source_documents.f2441.page_1.field_37", type="text")
    more_than_3 = field(context, "federal.source_documents.f2441.page_1.field_24", type="boolean")

    count = 0
    if exp1 > dollars(0) or (fn1 is not None and fn1 != "") or (ln1 is not None and ln1 != "") or (ssn1 is not None and ssn1 != ""):
        count = count + 1
    if exp2 > dollars(0) or (fn2 is not None and fn2 != "") or (ln2 is not None and ln2 != "") or (ssn2 is not None and ssn2 != ""):
        count = count + 1
    if exp3 > dollars(0) or (fn3 is not None and fn3 != "") or (ln3 is not None and ln3 != "") or (ssn3 is not None and ssn3 != ""):
        count = count + 1
    if more_than_3 is True:
        count = count + 2

    if count == 0:
        return value(dollars(0), evidence=[source])
    if count >= 2:
        return value(dollars(6000), evidence=[source])
    return value(dollars(3000), evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_19",
    type="money",
    mode="calculated",
    provides="total_deductible_and_excluded_benefits",
)
def total_deductible_and_excluded_benefits(context):
    source = embedded("28 Add lines 24 and 25")
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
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
        line_a = field(context, "federal.source_documents.f2441.page_1.field_3", type="boolean")
        if line_a != True:
            return no_value(evidence=[source])
    line_24 = field(context, "federal.source_documents.f2441.page_2.field_15", type="money", blank="zero")
    line_25 = field(context, "federal.source_documents.f2441.page_2.field_16", type="money", blank="zero")
    return value(line_24 + line_25, evidence=[source])

@field_rule(
    target="federal.source_documents.f2441.page_2.field_20",
    type="money",
    mode="calculated",
    provides="remaining_qualifying_expenses_limit",
)
def remaining_qualifying_expenses_limit(context):
    source = embedded(
        "29 Subtract line 28 from line 27. If zero or less, stop. You can’t take the credit. Exception. If you paid 2024 expenses in 2025, see the instructions for line 9b"
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source])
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
        line_a = field(context, "federal.source_documents.f2441.page_1.field_3", type="boolean")
        if line_a != True:
            return no_value(evidence=[source])
    line_27 = field(context, "federal.source_documents.f2441.page_2.field_18", type="money", blank="zero")
    line_28 = field(context, "federal.source_documents.f2441.page_2.field_19", type="money", blank="zero")
    diff = line_27 - line_28
    if diff < dollars(0):
        return value(dollars(0), evidence=[source])
    return value(diff, evidence=[source])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_21",
    type="money",
    mode="calculated",
    provides="total_qualified_expenses_after_dependent_care_benefits",
)
def total_qualified_expenses_after_dependent_care_benefits(context):
    source1 = embedded(
        "Complete line 2 on page 1 of this form. Don’t include in column (d) any benefits shown on line"
    )
    source2 = embedded(
        "28 above. Then, add the amounts in column (d) and enter the total here"
    )
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source1, source2])
    line_29 = field(context, "federal.source_documents.f2441.page_2.field_20", type="money")
    if line_29 is None or line_29 <= dollars(0):
        return no_value(evidence=[source1, source2])
    exp1 = field(context, "federal.source_documents.f2441.page_1.field_29", type="money", blank="zero")
    exp2 = field(context, "federal.source_documents.f2441.page_1.field_34", type="money", blank="zero")
    exp3 = field(context, "federal.source_documents.f2441.page_1.field_39", type="money", blank="zero")
    more_than_three = field(context, "federal.source_documents.f2441.page_1.field_24", type="boolean")
    extra_exp = dollars(0)
    if more_than_three == True:
        extra_exp = fact(
            context,
            "additional_qualifying_persons_qualified_expenses",
            type="money",
            label="Total qualified expenses for additional qualifying persons listed on attached statement",
        ) or dollars(0)
    return value(exp1 + exp2 + exp3 + extra_exp, evidence=[source1, source2])


@field_rule(
    target="federal.source_documents.f2441.page_2.field_22",
    type="money",
    mode="calculated",
    provides="smaller_of_remaining_expense_limit_or_qualified_expenses",
)
def smaller_of_remaining_expense_limit_or_qualified_expenses(context):
    source1 = embedded(
        "Enter the smaller of line 29 or 30. Also, enter this amount on line 3 on page 1 of this form and"
    )
    source2 = embedded("complete lines 4 through 11")
    line_12 = field(context, "federal.source_documents.f2441.page_2.field_1", type="money", blank="zero")
    line_13 = field(context, "federal.source_documents.f2441.page_2.field_2", type="money", blank="zero")
    if line_12 <= dollars(0) and line_13 <= dollars(0):
        return no_value(evidence=[source1, source2])
    line_29 = field(context, "federal.source_documents.f2441.page_2.field_20", type="money")
    if line_29 is None or line_29 <= dollars(0):
        return no_value(evidence=[source1, source2])
    line_30 = field(context, "federal.source_documents.f2441.page_2.field_21", type="money", blank="zero")
    return value(min(line_29, line_30), evidence=[source1, source2])
