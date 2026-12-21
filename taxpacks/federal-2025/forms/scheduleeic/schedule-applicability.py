@decision_rule(target="federal.scheduleeic", kind="schedule")
def schedule_eic_requirement(context):
    opt_out = fact(context, "elect_not_to_claim_eic_indicator", type="boolean", label="If you do not want to claim the EIC, check here")
    if opt_out:
        return outcome("not_applicable", reason="Taxpayer checked line 27c and is not claiming the EIC.", evidence=[instruction("federal.source_documents.i1040gi.section_0001", "Check the box on line 27c if you do not want to claim the\nearned income credit")])
    eic = semantic_value(context, "earned_income_credit", type="money")
    if eic is None or eic <= dollars(0):
        return outcome("not_applicable", reason="No earned income credit is claimed on line 27a.", evidence=[instruction("federal.source_documents.i1040gi.section_0003", "If line 2 is zero, You can’t take the credit.")])
    has_child = fact(context, "eic_has_qualifying_child", type="boolean", label="Do you have at least one child who is your qualifying child for the EIC?")
    if has_child:
        return outcome("required", reason="Taxpayer has at least one EIC qualifying child (with or without a valid SSN), so Schedule EIC must be attached.", evidence=[instruction("federal.source_documents.i1040gi.section_0001", "If you have at least one child who meets the conditions to\nbe your qualifying child for purposes of claiming the EIC, com-\nplete and attach Schedule EIC, even if that child doesn’t have a\nvalid SSN.")])
    return outcome("not_applicable", reason="Taxpayer has no EIC qualifying child, so Schedule EIC is not needed.", evidence=[instruction("federal.source_documents.i1040gi.section_0003", "If you have a qualifying child, complete and attach Schedule EIC.")])
