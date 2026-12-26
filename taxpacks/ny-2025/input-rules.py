"""New York TY2025 statutory intake rules (`input-rules.py`).

Owns:
- NY IT-213 Empire State Child Credit age-band counts (under age 4 vs ages 4-16). Per 2025 NY
  IT-213-I (decoupled from federal CTC), qualifying children may have an SSN, ITIN, or ATIN
  (no federal OBBBA filer-SSN restriction).
- NYC / Yonkers W-2 Box 18/19/20 locality matching.
"""


def _coerce_date(raw):
    if raw is None:
        return None
    if isinstance(raw, str):
        return date(raw)
    return raw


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


def _is_ny_qualifying_child(ret, dep):
    tax_year = int(ret.get("tax_year") or 2025)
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
    dob = _coerce_date(dep.get("date_of_birth"))
    if dob is None or dob <= date(tax_year - 17, 12, 31):
        return False
    if not bool(dep.get("is_disabled")) and not _is_younger_than_filer_or_joint_spouse(ret, dob):
        return False
    dep_tin_norm = dep.get("tin_normalized")
    has_valid_tin = bool(
        dep.get("tin_formatted")
        and dep.get("tin_type") in {"ssn", "itin", "atin"}
        and (dep_tin_norm is None or len(str(dep_tin_norm)) == 9)
    )
    months = dep.get("months_lived_with_taxpayer")
    lived_over_half = (int(months) if months is not None else 0) > 6
    return bool(has_valid_tin and lived_over_half)


def _is_nyc_locality(raw_name):
    norm = " ".join(str(raw_name or "").upper().split())
    if norm.endswith(", NY"):
        norm = norm[:-4].strip()
    elif norm.endswith(" NY"):
        norm = norm[:-3].strip()
    return norm in {
        "NYC",
        "NEW YORK CITY",
        "NEW YORK",
        "NY CITY",
        "MANHATTAN",
        "BROOKLYN",
        "QUEENS",
        "BRONX",
        "STATEN ISLAND",
    }


def _is_yonkers_locality(raw_name):
    norm = " ".join(str(raw_name or "").upper().split())
    return norm.startswith("YONK")


def _sum_w2_local(ret, field_name, is_nyc, require_ny_state, label):
    total = dollars(0)
    tags = []
    for w2 in ret.get("w2s") or ():
        doc_id = str(w2.get("id") or "")
        emp = str(w2.get("employer_name") or "")
        for row in w2.get("state_rows") or ():
            if require_ny_state and str(row.get("state") or "").upper() != "NY":
                continue
            loc = row.get("box20_locality_name")
            matched = _is_nyc_locality(loc) if is_nyc else _is_yonkers_locality(loc)
            if not matched:
                continue
            amt = row.get(field_name)
            if amt is not None and amt != 0 and amt != dollars(0):
                total = total + amt
                tags.append(source("w2", doc_id, f"W-2 ({emp}) {label}", amt))
    if not tags:
        return no_value()
    return value(total, provenance=tags)


@input_rule(target="child_credit_qualifying_children_under_age_4_count", type="whole_number")
def child_credit_qualifying_children_under_age_4_count(ret, federal):
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    cnt = 0
    for dep in deps:
        dob = _coerce_date(dep.get("date_of_birth"))
        if _is_ny_qualifying_child(ret, dep) and dob is not None and dob > date(tax_year - 4, 12, 31):
            cnt += 1
    return value(cnt)


@input_rule(target="child_credit_qualifying_children_age_4_to_16_count", type="whole_number")
def child_credit_qualifying_children_age_4_to_16_count(ret, federal):
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    cnt = 0
    for dep in deps:
        dob = _coerce_date(dep.get("date_of_birth"))
        if (
            _is_ny_qualifying_child(ret, dep)
            and dob is not None
            and date(tax_year - 17, 12, 31) < dob <= date(tax_year - 4, 12, 31)
        ):
            cnt += 1
    return value(cnt)


@input_rule(target="total_nyc_tax_withheld", type="money")
def total_nyc_tax_withheld(ret, federal):
    return _sum_w2_local(ret, "box19_local_income_tax", True, True, "Box 19 NYC Tax Withheld")


@input_rule(target="total_new_york_city_tax_withheld", type="money")
def total_new_york_city_tax_withheld(ret, federal):
    return _sum_w2_local(ret, "box19_local_income_tax", True, True, "Box 19 NYC Tax Withheld")


@input_rule(target="total_yonkers_tax_withheld", type="money")
def total_yonkers_tax_withheld(ret, federal):
    return _sum_w2_local(ret, "box19_local_income_tax", False, True, "Box 19 Yonkers Tax Withheld")


@input_rule(target="gross_wages_and_other_employee_compensation", type="money")
def gross_wages_and_other_employee_compensation(ret, federal):
    return _sum_w2_local(ret, "box18_local_wages", False, False, "W-2 Box 18 Yonkers local wages")
