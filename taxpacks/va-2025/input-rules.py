"""Virginia TY2025 statutory intake rules (`input-rules.py`).

Owns VA Form 760PY (Part-Year Resident) prorated age-65+ exemptions and dependent exemption counts.
"""


def _coerce_date(raw):
    if raw is None:
        return None
    if isinstance(raw, str):
        return date(raw)
    return raw


def _age_65_count(ret, person_key):
    tax_year = int(ret.get("tax_year") or 2025)
    person = ret.get(person_key)
    if not isinstance(person, dict):
        return None
    dob = _coerce_date(person.get("date_of_birth"))
    if dob is None:
        return None
    return 1 if dob <= date(tax_year - 64, 1, 1) else 0


@input_rule(target="prorated_exemptions.age_65_or_over_count.taxpayer", type="whole_number")
def va_prorated_age_65_taxpayer(ret, federal):
    cnt = _age_65_count(ret, "primary_filer")
    if cnt is None:
        return no_value()
    pf = ret.get("primary_filer")
    doc_id = str(pf.get("id") if isinstance(pf, dict) else "profile")
    return value(cnt, provenance=[source("profile", doc_id, "Taxpayer profile")])


@input_rule(target="prorated_exemptions.age_65_or_over_count.spouse", type="whole_number")
def va_prorated_age_65_spouse(ret, federal):
    if str(ret.get("filing_status") or "") != "married_filing_jointly":
        return no_value()
    cnt = _age_65_count(ret, "spouse")
    if cnt is None:
        return no_value()
    sp = ret.get("spouse")
    doc_id = str(sp.get("id") if isinstance(sp, dict) else "spouse")
    return value(cnt, provenance=[source("profile", doc_id, "Spouse profile")])


@input_rule(target="prorated_exemptions.dependents_count.taxpayer", type="whole_number")
def va_prorated_dependents_taxpayer(ret, federal):
    deps = ret.get("dependents") or ()
    return value(len(deps))
