"""Maryland TY2025 statutory intake rules (`input-rules.py`).

Owns:
- Maryland statutory age-65 exemption cutoff (born before January 2, 1961)
- MD Form 502CR Refundable Child Tax Credit (under age 6, OR over age 5 and under age 17 with a
  disability — adult disabled dependents 17+ do NOT qualify)
- MD Form 502 EITC qualifying-child indicator (IRC §32 age/residency/relationship; MD allows ITIN)
"""


def _coerce_date(raw):
    if raw is None:
        return None
    if isinstance(raw, str):
        return date(raw)
    return raw


def _is_age_65_or_older(ret, person_key):
    tax_year = int(ret.get("tax_year") or 2025)
    person = ret.get(person_key)
    if not isinstance(person, dict):
        return None
    dob = _coerce_date(person.get("date_of_birth"))
    if dob is None:
        return None
    return bool(dob <= date(tax_year - 64, 1, 1))


def _is_qualifying_relationship(relationship):
    rel = str(relationship or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not rel:
        return True
    return rel in {
        "child",
        "son",
        "daughter",
        "stepchild",
        "stepson",
        "stepdaughter",
        "foster_child",
        "foster_son",
        "foster_daughter",
        "adopted_child",
        "adopted_son",
        "adopted_daughter",
        "sibling",
        "brother",
        "sister",
        "stepbrother",
        "stepsister",
        "half_brother",
        "half_sister",
        "grandchild",
        "grandson",
        "granddaughter",
        "great_grandchild",
        "niece",
        "nephew",
        "descendant",
    }


def _is_younger_than_filer_or_joint_spouse(ret, child_dob):
    pf = ret.get("primary_filer")
    pf_dob = _coerce_date(pf.get("date_of_birth")) if isinstance(pf, dict) else None
    if pf_dob is not None and child_dob > pf_dob:
        return True
    if str(ret.get("filing_status") or "") == "married_filing_jointly":
        sp = ret.get("spouse")
        sp_dob = _coerce_date(sp.get("date_of_birth")) if isinstance(sp, dict) else None
        if sp_dob is not None and child_dob > sp_dob:
            return True
    return pf_dob is None


def _is_md_eic_qualifying_child(ret, dep):
    """MD Tax-General §10-704 EITC qualifying child: IRC §32 age (<19, <24 student, or any age
    disabled), relationship, and >6 months residency; Maryland permits SSN or ITIN.
    """
    tax_year = int(ret.get("tax_year") or 2025)
    if not _is_qualifying_relationship(dep.get("relationship")):
        return False
    dep_tin_norm = dep.get("tin_normalized")
    has_tin = bool(
        dep.get("tin_formatted")
        and dep.get("tin_type") in {"ssn", "itin", "atin"}
        and (dep_tin_norm is None or len(str(dep_tin_norm)) == 9)
    )
    if not has_tin:
        return False
    months = dep.get("months_lived_with_taxpayer")
    if (int(months) if months is not None else 0) <= 6:
        return False
    if bool(dep.get("is_disabled")):
        return True
    dob = _coerce_date(dep.get("date_of_birth"))
    if dob is None or not _is_younger_than_filer_or_joint_spouse(ret, dob):
        return False
    if dob > date(tax_year - 19, 12, 31):
        return True
    return bool(dep.get("is_student")) and dob > date(tax_year - 24, 12, 31)


@input_rule(target="exemption_personal_taxpayer", type="boolean")
def exemption_personal_taxpayer(ret, federal):
    """MD personal exemption for taxpayer: True unless taxpayer can be claimed as a dependent."""
    pf = ret.get("primary_filer")
    if not isinstance(pf, dict):
        return no_value()
    doc_id = str(pf.get("id") or "profile")
    return value(
        not bool(pf.get("can_be_claimed_as_dependent")),
        provenance=[source("profile", doc_id, "Taxpayer profile")],
    )


@input_rule(target="exemption_personal_spouse", type="boolean")
def exemption_personal_spouse(ret, federal):
    """MD personal exemption for spouse: True only on MFJ when spouse cannot be claimed as dependent."""
    if str(ret.get("filing_status") or "") != "married_filing_jointly":
        return value(False)
    sp = ret.get("spouse")
    if not isinstance(sp, dict):
        return value(False)
    doc_id = str(sp.get("id") or "spouse")
    return value(
        not bool(sp.get("can_be_claimed_as_dependent")),
        provenance=[source("profile", doc_id, "Spouse profile")],
    )


@input_rule(target="exemption_age_65_or_over_taxpayer", type="boolean")
def exemption_age_65_or_over_taxpayer(ret, federal):
    res = _is_age_65_or_older(ret, "primary_filer")
    if res is None:
        return no_value()
    pf = ret.get("primary_filer")
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(res, provenance=[source("profile", doc_id, "Taxpayer profile")])


@input_rule(target="exemption_age_65_or_over_spouse", type="boolean")
def exemption_age_65_or_over_spouse(ret, federal):
    res = _is_age_65_or_older(ret, "spouse")
    if res is None:
        return no_value()
    sp = ret.get("spouse")
    doc_id = str(sp.get("id") if isinstance(sp, dict) else "spouse")
    return value(res, provenance=[source("profile", doc_id, "Spouse profile")])


@input_rule(target="child_tax_credit_qualifying_children_count", type="whole_number")
def md_child_tax_credit_qualifying_children_count(ret, federal):
    """MD Form 502CR Refundable Child Tax Credit Worksheet (21C):
    (1) qualifying child under age 6 on Dec 31, OR (2) over age 5 and under age 17 with a disability.
    Requires > 6 months residency with taxpayer (and younger than filer/MFJ spouse unless disabled).
    """
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    cnt = 0
    for dep in deps:
        if not _is_qualifying_relationship(dep.get("relationship")):
            continue
        months = dep.get("months_lived_with_taxpayer")
        if (int(months) if months is not None else 0) <= 6:
            continue
        dob = _coerce_date(dep.get("date_of_birth"))
        if dob is None or dob <= date(tax_year - 17, 12, 31):
            continue
        if not bool(dep.get("is_disabled")) and not _is_younger_than_filer_or_joint_spouse(ret, dob):
            continue
        if dob > date(tax_year - 6, 12, 31) or bool(dep.get("is_disabled")):
            cnt += 1
    return value(cnt)


@input_rule(target="claiming_eic_with_qualifying_child", type="boolean")
def claiming_eic_with_qualifying_child(ret, federal):
    deps = ret.get("dependents") or ()
    return value(any(_is_md_eic_qualifying_child(ret, dep) for dep in deps))


def _dep_is_age_65_or_over_slot(ret, idx):
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    if idx >= len(deps):
        return no_value()
    dep = deps[idx]
    dob = _coerce_date(dep.get("date_of_birth"))
    if dob is None:
        return no_value()
    dep_id = str(dep.get("id") or f"dependent_{idx + 1}")
    label = f"Dependent {dep.get('first_name') or ''} {dep.get('last_name') or ''}".strip()
    return value(
        bool(dob <= date(tax_year - 64, 1, 1)),
        provenance=[source("dependent", dep_id, label)],
    )


@input_rule(target="dependent_is_age_65_or_over.dependent_1", type="boolean")
def dependent_is_age_65_or_over_1(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 0)


@input_rule(target="dependent_is_age_65_or_over.dependent_2", type="boolean")
def dependent_is_age_65_or_over_2(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 1)


@input_rule(target="dependent_is_age_65_or_over.dependent_3", type="boolean")
def dependent_is_age_65_or_over_3(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 2)


@input_rule(target="dependent_is_age_65_or_over.dependent_4", type="boolean")
def dependent_is_age_65_or_over_4(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 3)


@input_rule(target="dependent_is_age_65_or_over.dependent_5", type="boolean")
def dependent_is_age_65_or_over_5(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 4)


@input_rule(target="dependent_is_age_65_or_over.dependent_6", type="boolean")
def dependent_is_age_65_or_over_6(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 5)


@input_rule(target="dependent_is_age_65_or_over.dependent_7", type="boolean")
def dependent_is_age_65_or_over_7(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 6)


@input_rule(target="dependent_is_age_65_or_over.dependent_8", type="boolean")
def dependent_is_age_65_or_over_8(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 7)


@input_rule(target="dependent_is_age_65_or_over.dependent_9", type="boolean")
def dependent_is_age_65_or_over_9(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 8)


@input_rule(target="dependent_is_age_65_or_over.dependent_10", type="boolean")
def dependent_is_age_65_or_over_10(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 9)


@input_rule(target="dependent_is_age_65_or_over.dependent_11", type="boolean")
def dependent_is_age_65_or_over_11(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 10)


@input_rule(target="dependent_is_age_65_or_over.dependent_12", type="boolean")
def dependent_is_age_65_or_over_12(ret, federal):
    return _dep_is_age_65_or_over_slot(ret, 11)
