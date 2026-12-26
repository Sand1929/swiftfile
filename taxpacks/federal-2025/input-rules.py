"""Federal TY2025 statutory intake rules (`input-rules.py`).

Owns federal statutory predicates derived from `TaxReturnInput`:
- IRC §24(c) / §152(c)(2) / OBBBA 2025 Child Tax Credit qualifying-child eligibility (< 17)
- IRC §32(c)(3) / §32(m) Earned Income Credit qualifying-child eligibility (< 19, < 24 student,
  or any age permanently & totally disabled; valid SSN on child, primary filer, and MFJ spouse)
- IRS Pub 501 age-65 cutoff (born before January 2, 1961 -> dob <= 1961-01-01)
"""


def _coerce_date(raw):
    if raw is None:
        return None
    if isinstance(raw, str):
        return date(raw)
    return raw


def _has_valid_ssn(person):
    if not isinstance(person, dict):
        return False
    return person.get("tin_type") == "ssn" and len(str(person.get("tin_normalized") or "")) == 9


def _filer_or_joint_spouse_has_valid_ssn(ret):
    """Under IRC §24(h)(7) / OBBBA 2025, primary filer must have a valid SSN — or on a
    Married Filing Jointly return, either spouse's valid SSN qualifies. On MFS returns
    the spouse's SSN does NOT qualify an ITIN primary filer.
    """
    if _has_valid_ssn(ret.get("primary_filer")):
        return True
    if str(ret.get("filing_status") or "") == "married_filing_jointly":
        return _has_valid_ssn(ret.get("spouse"))
    return False


def _eic_filers_have_valid_ssns(ret):
    """Under IRC §32(m), primary filer MUST have a valid SSN, and on MFJ returns BOTH spouses
    must have valid SSNs.
    """
    if not _has_valid_ssn(ret.get("primary_filer")):
        return False
    if str(ret.get("filing_status") or "") == "married_filing_jointly":
        return _has_valid_ssn(ret.get("spouse"))
    return True


def _is_qualifying_child_relationship(relationship):
    raw = str(relationship or "").strip().lower().replace("-", "_").replace(" ", "_")
    if not raw:
        return True
    return raw in {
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


def _dep_has_valid_ssn(dep):
    dep_tin_norm = dep.get("tin_normalized")
    return bool(
        dep.get("tin_formatted")
        and dep.get("tin_type") == "ssn"
        and (dep_tin_norm is None or len(str(dep_tin_norm)) == 9)
    )


def _is_younger_than_filer_or_joint_spouse(ret, child_dob):
    """IRC §152(c)(3)(A): a non-disabled qualifying child must be younger than the taxpayer
    (or younger than either spouse on a joint return).
    """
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


def _is_ctc_dependent(ret, dep):
    tax_year = int(ret.get("tax_year") or 2025)
    if not _filer_or_joint_spouse_has_valid_ssn(ret):
        return False
    if not _is_qualifying_child_relationship(dep.get("relationship")):
        return False
    dob = _coerce_date(dep.get("date_of_birth"))
    if dob is None or dob <= date(tax_year - 17, 12, 31):
        return False
    if not bool(dep.get("is_disabled")) and not _is_younger_than_filer_or_joint_spouse(ret, dob):
        return False
    months = dep.get("months_lived_with_taxpayer")
    lived_over_half = (int(months) if months is not None else 0) > 6
    return bool(_dep_has_valid_ssn(dep) and lived_over_half)


def _is_eic_qualifying_child(ret, dep):
    """IRC §32(c)(3) qualifying child: under 19, under 24 if full-time student, or any age if
    permanently and totally disabled; lived with taxpayer > 6 months; valid SSN on child & filers;
    younger than taxpayer (or MFJ spouse) unless permanently disabled.
    """
    tax_year = int(ret.get("tax_year") or 2025)
    if not _eic_filers_have_valid_ssns(ret):
        return False
    if not _is_qualifying_child_relationship(dep.get("relationship")):
        return False
    if not _dep_has_valid_ssn(dep):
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


def _is_age_65_or_older(ret, person_key):
    tax_year = int(ret.get("tax_year") or 2025)
    person = ret.get(person_key)
    if not isinstance(person, dict):
        return None
    dob = _coerce_date(person.get("date_of_birth"))
    if dob is None:
        return None
    return bool(dob <= date(tax_year - 64, 1, 1))


def _is_age_25_to_64(ret, person_key):
    """IRC §32(c)(1)(A)(ii)(II) / IRS Pub 501 Jan 1 birthday rule:
    at least 25 (born before Jan 2, tax_year - 24 -> dob <= Date(tax_year - 24, 1, 1))
    and under 65 (born after Jan 1, tax_year - 64 -> dob > Date(tax_year - 64, 1, 1)).
    """
    tax_year = int(ret.get("tax_year") or 2025)
    person = ret.get(person_key)
    if not isinstance(person, dict):
        return False
    dob = _coerce_date(person.get("date_of_birth"))
    if dob is None:
        return False
    return bool(date(tax_year - 64, 1, 1) < dob <= date(tax_year - 24, 1, 1))


def _dependent_credit_slot(ret, idx):
    deps = ret.get("dependents") or ()
    if idx >= len(deps):
        return no_value()
    dep = deps[idx]
    choice_val = (
        "child_tax_credit" if _is_ctc_dependent(ret, dep) else "credit_for_other_dependents"
    )
    dep_id = str(dep.get("id") or f"dependent_{idx + 1}")
    label = f"Dependent {dep.get('first_name') or ''} {dep.get('last_name') or ''}".strip()
    return value(choice_val, provenance=[source("dependent", dep_id, label)])


@input_rule(target="taxpayer_or_spouse_has_valid_ssn_for_ctc", type="boolean")
def taxpayer_or_spouse_has_valid_ssn_for_ctc(ret, federal):
    pf = ret.get("primary_filer")
    if pf is None:
        return no_value()
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(
        _filer_or_joint_spouse_has_valid_ssn(ret),
        provenance=[source("profile", doc_id, "Taxpayer profile")],
    )


@input_rule(target="qualifying_children_under_17_count", type="whole_number")
def qualifying_children_under_17_count(ret, federal):
    deps = ret.get("dependents") or ()
    return value(sum(1 for dep in deps if _is_ctc_dependent(ret, dep)))


@input_rule(target="other_dependents_count", type="whole_number")
def other_dependents_count(ret, federal):
    deps = ret.get("dependents") or ()
    return value(sum(1 for dep in deps if not _is_ctc_dependent(ret, dep)))


@input_rule(target="eic_has_qualifying_child", type="boolean")
def eic_has_qualifying_child(ret, federal):
    deps = ret.get("dependents") or ()
    return value(any(_is_eic_qualifying_child(ret, dep) for dep in deps))


@input_rule(target="eic_valid_ssn_taxpayer_and_spouse", type="boolean")
def eic_valid_ssn_taxpayer_and_spouse(ret, federal):
    pf = ret.get("primary_filer")
    if pf is None:
        return no_value()
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(
        _eic_filers_have_valid_ssns(ret),
        provenance=[source("profile", doc_id, "Taxpayer profile")],
    )


@input_rule(target="eic_taxpayer_or_spouse_age_25_to_64", type="boolean")
def eic_taxpayer_or_spouse_age_25_to_64(ret, federal):
    pf = ret.get("primary_filer")
    if pf is None:
        return no_value()
    if _is_age_25_to_64(ret, "primary_filer"):
        return value(True)
    if str(ret.get("filing_status") or "") == "married_filing_jointly" and _is_age_25_to_64(
        ret, "spouse"
    ):
        return value(True)
    return value(False)


@input_rule(target="eic_qualifying_children_with_valid_ssn_count", type="whole_number")
def eic_qualifying_children_with_valid_ssn_count(ret, federal):
    deps = ret.get("dependents") or ()
    return value(sum(1 for dep in deps if _is_eic_qualifying_child(ret, dep)))


@input_rule(target="taxpayer_born_before_january_2_1961_indicator", type="boolean")
def taxpayer_born_before_january_2_1961_indicator(ret, federal):
    res = _is_age_65_or_older(ret, "primary_filer")
    if res is None:
        return no_value()
    pf = ret.get("primary_filer")
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(res, provenance=[source("profile", doc_id, "Taxpayer profile")])


@input_rule(target="taxpayer_born_before_cutoff", type="boolean")
def taxpayer_born_before_cutoff(ret, federal):
    res = _is_age_65_or_older(ret, "primary_filer")
    if res is None:
        return no_value()
    pf = ret.get("primary_filer")
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(res, provenance=[source("profile", doc_id, "Taxpayer profile")])


@input_rule(target="spouse_born_before_january_2_1961_indicator", type="boolean")
def spouse_born_before_january_2_1961_indicator(ret, federal):
    if str(ret.get("filing_status") or "") != "married_filing_jointly":
        return no_value()
    res = _is_age_65_or_older(ret, "spouse")
    if res is None:
        return no_value()
    sp = ret.get("spouse")
    doc_id = str(sp.get("id") if isinstance(sp, dict) else "spouse")
    return value(res, provenance=[source("profile", doc_id, "Spouse profile")])


@input_rule(target="spouse_born_before_cutoff", type="boolean")
def spouse_born_before_cutoff(ret, federal):
    if str(ret.get("filing_status") or "") != "married_filing_jointly":
        return no_value()
    res = _is_age_65_or_older(ret, "spouse")
    if res is None:
        return no_value()
    sp = ret.get("spouse")
    doc_id = str(sp.get("id") if isinstance(sp, dict) else "spouse")
    return value(res, provenance=[source("profile", doc_id, "Spouse profile")])


@input_rule(target="dependent_credit.dependent_1", type="choice")
def dependent_credit_1(ret, federal):
    return _dependent_credit_slot(ret, 0)


@input_rule(target="dependent_credit.dependent_2", type="choice")
def dependent_credit_2(ret, federal):
    return _dependent_credit_slot(ret, 1)


@input_rule(target="dependent_credit.dependent_3", type="choice")
def dependent_credit_3(ret, federal):
    return _dependent_credit_slot(ret, 2)


@input_rule(target="dependent_credit.dependent_4", type="choice")
def dependent_credit_4(ret, federal):
    return _dependent_credit_slot(ret, 3)
