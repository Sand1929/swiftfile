@decision_rule(target="ma.scheduledi", kind="schedule")
def schedule_di_dependent_information(context):
    form1_rule = instruction("ma.source_documents.2025_form_1_instructions.section_0002", "Be sure to fill out Schedule DI, Dependent")
    hoh_rule = instruction("ma.source_documents.2025_form_1_instructions.section_0002", "If filing as head of household, enter $6,800")
    nrpy_rule = instruction("ma.source_documents.2025_form_1_nrpy_instructions.section_0001", "Schedule DI, Dependent Information, if you are")

    f1_personal = semantic_value(context, "return.exemptions.personal", type="money", blank="zero")
    f1_dependents = semantic_value(context, "return.exemptions.dependents", type="money", blank="zero")
    f1_eic = semantic_value(context, "return.earned_income_credit", type="money", blank="zero")
    f1_cftc = semantic_value(context, "return.child_and_family_tax_credit", type="money", blank="zero")

    nr_personal = semantic_value(context, "personal_exemption_amount", type="money", blank="zero")
    nr_dependents = semantic_value(context, "dependent_exemption_amount", type="money", blank="zero")
    nr_eic = semantic_value(context, "earned_income_credit", type="money", blank="zero")
    nr_eic_before = semantic_value(context, "earned_income_credit_before_apportionment", type="money", blank="zero")
    nr_cftc = semantic_value(context, "child_and_family_tax_credit", type="money", blank="zero")
    nr_cftc_before = semantic_value(context, "child_and_family_tax_credit_before_apportionment", type="money", blank="zero")

    if f1_personal == dollars(6800):
        return outcome("required", reason="Form 1 filing status is Head of Household, so Schedule DI must be enclosed.", evidence=[hoh_rule, form1_rule])

    if f1_dependents > dollars(0) or f1_cftc > dollars(0):
        return outcome("required", reason="Form 1 claims a dependent exemption or Child and Family Tax Credit, so Schedule DI must be enclosed.", evidence=[form1_rule])

    if f1_eic > dollars(0):
        f1_eic_children = fact(context, "return.earned_income_credit.qualifying_children_count", type="whole_number", label="Number of qualifying children for Earned Income Credit")
        if f1_eic_children is not None and f1_eic_children > 0:
            return outcome("required", reason="Form 1 claims the Earned Income Credit with at least one qualifying child, so Schedule DI must be enclosed.", evidence=[form1_rule])

    if nr_personal == dollars(6800):
        return outcome("required", reason="Form 1-NR/PY filing status is Head of Household, so Schedule DI must be enclosed.", evidence=[hoh_rule, nrpy_rule])

    if nr_dependents > dollars(0) or nr_cftc > dollars(0) or nr_cftc_before > dollars(0):
        return outcome("required", reason="Form 1-NR/PY claims a dependent exemption or Child and Family Tax Credit, so Schedule DI must be enclosed.", evidence=[nrpy_rule])

    if nr_eic > dollars(0) or nr_eic_before > dollars(0):
        nr_eic_children = fact(context, "return.earned_income_credit.qualifying_children_count", type="whole_number", label="Number of qualifying children for Earned Income Credit")
        if nr_eic_children is not None and nr_eic_children > 0:
            return outcome("required", reason="Form 1-NR/PY claims the Earned Income Credit with at least one qualifying child, so Schedule DI must be enclosed.", evidence=[nrpy_rule])

    return outcome("not_applicable", reason="Neither Form 1 nor Form 1-NR/PY files as Head of Household or claims a dependent exemption, Earned Income Credit with a qualifying child, or Child and Family Tax Credit.", evidence=[form1_rule, hoh_rule, nrpy_rule])
