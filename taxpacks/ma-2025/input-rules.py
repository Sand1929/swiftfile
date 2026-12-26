"""Massachusetts TY2025 statutory intake rules (`input-rules.py`).

Owns MA statutory age-65 cutoff (born before January 2, 1961) and EITC qualifying-child count
(IRC §32(c)(3) / §32(m): under 19, under 24 full-time student, or any age disabled).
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


def _has_valid_ssn(person):
    if not isinstance(person, dict):
        return False
    return person.get("tin_type") == "ssn" and len(str(person.get("tin_normalized") or "")) == 9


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


def _is_eic_qualifying_child(ret, dep):
    tax_year = int(ret.get("tax_year") or 2025)
    if not _has_valid_ssn(ret.get("primary_filer")):
        return False
    if str(ret.get("filing_status") or "") == "married_filing_jointly" and not _has_valid_ssn(
        ret.get("spouse")
    ):
        return False
    rel = str(dep.get("relationship") or "").strip().lower().replace("-", "_").replace(" ", "_")
    if rel and rel not in {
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
    }:
        return False
    dep_tin_norm = dep.get("tin_normalized")
    has_ssn = bool(
        dep.get("tin_formatted")
        and dep.get("tin_type") == "ssn"
        and (dep_tin_norm is None or len(str(dep_tin_norm)) == 9)
    )
    if not has_ssn:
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


@input_rule(target="taxpayer.is_age_65_or_over", type="boolean")
def taxpayer_is_age_65_or_over(ret, federal):
    res = _is_age_65_or_older(ret, "primary_filer")
    if res is None:
        return no_value()
    pf = ret.get("primary_filer")
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(res, provenance=[source("profile", doc_id, "Taxpayer profile")])


@input_rule(target="spouse.is_age_65_or_over", type="boolean")
def spouse_is_age_65_or_over(ret, federal):
    res = _is_age_65_or_older(ret, "spouse")
    if res is None:
        return no_value()
    sp = ret.get("spouse")
    doc_id = str(sp.get("id") if isinstance(sp, dict) else "spouse")
    return value(res, provenance=[source("profile", doc_id, "Spouse profile")])


@input_rule(target="return.earned_income_credit.qualifying_children_count", type="whole_number")
def ma_eic_qualifying_children_count(ret, federal):
    deps = ret.get("dependents") or ()
    return value(sum(1 for dep in deps if _is_eic_qualifying_child(ret, dep)))


@input_rule(target="return.child_and_family_tax_credit.dependents_count", type="whole_number")
def ma_child_and_family_tax_credit_dependents_count(ret, federal):
    """M.G.L. c. 62, § 6(x) / Form 1 Line 46 ($440 per qualified dependent):
    (1) dependent under age 13, (2) dependent age 65 or older, or (3) disabled dependent.
    Healthy dependents ages 13-64 do NOT qualify.
    """
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    cnt = 0
    for dep in deps:
        if bool(dep.get("is_disabled")):
            cnt += 1
            continue
        dob = _coerce_date(dep.get("date_of_birth"))
        if dob is None:
            continue
        if dob > date(tax_year - 13, 12, 31) or dob <= date(tax_year - 64, 1, 1):
            cnt += 1
    return value(cnt)
