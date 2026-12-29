"""California TY2025 statutory intake rules (`input-rules.py`).

Owns CA FTB Form 3514 (CalEITC) Part III Lines 9a/9b qualifying-child student-under-24 and
permanently-disabled determinations.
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


def _student_under_24_slot(ret, idx):
    """FTB Form 3514 Line 9a: skip (blank) if child is under 19 and younger than filer/MFJ spouse."""
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    if idx >= len(deps):
        return no_value()
    dep = deps[idx]
    dob = _coerce_date(dep.get("date_of_birth"))
    if dob is None:
        return no_value()
    younger = _is_younger_than_filer_or_joint_spouse(ret, dob)
    if dob > date(tax_year - 19, 12, 31) and younger:
        return no_value()
    is_yes = bool(dep.get("is_student")) and dob > date(tax_year - 24, 12, 31) and younger
    dep_id = str(dep.get("id") or f"dependent_{idx + 1}")
    label = f"Dependent {dep.get('first_name') or ''} {dep.get('last_name') or ''}".strip()
    return value("yes" if is_yes else "no", provenance=[source("dependent", dep_id, label)])


def _permanently_disabled_slot(ret, idx):
    """FTB Form 3514 Line 9b: skip (blank) if Line 8 skipped (< 19) or Line 9a is 'yes'."""
    tax_year = int(ret.get("tax_year") or 2025)
    deps = ret.get("dependents") or ()
    if idx >= len(deps):
        return no_value()
    dep = deps[idx]
    dob = _coerce_date(dep.get("date_of_birth"))
    if dob is not None:
        younger = _is_younger_than_filer_or_joint_spouse(ret, dob)
        if dob > date(tax_year - 19, 12, 31) and younger:
            return no_value()
        if bool(dep.get("is_student")) and dob > date(tax_year - 24, 12, 31) and younger:
            return no_value()
    dep_id = str(dep.get("id") or f"dependent_{idx + 1}")
    label = f"Dependent {dep.get('first_name') or ''} {dep.get('last_name') or ''}".strip()
    return value(
        "yes" if bool(dep.get("is_disabled")) else "no",
        provenance=[source("dependent", dep_id, label)],
    )


@input_rule(target="qualifying_child_1_student_under_24", type="choice")
def qualifying_child_1_student_under_24(ret, federal):
    return _student_under_24_slot(ret, 0)


@input_rule(target="qualifying_child_2_student_under_24", type="choice")
def qualifying_child_2_student_under_24(ret, federal):
    return _student_under_24_slot(ret, 1)


@input_rule(target="qualifying_child_3_student_under_24", type="choice")
def qualifying_child_3_student_under_24(ret, federal):
    return _student_under_24_slot(ret, 2)


@input_rule(target="qualifying_child_1_permanently_disabled", type="choice")
def qualifying_child_1_permanently_disabled(ret, federal):
    return _permanently_disabled_slot(ret, 0)


@input_rule(target="qualifying_child_2_permanently_disabled", type="choice")
def qualifying_child_2_permanently_disabled(ret, federal):
    return _permanently_disabled_slot(ret, 1)


@input_rule(target="qualifying_child_3_permanently_disabled", type="choice")
def qualifying_child_3_permanently_disabled(ret, federal):
    return _permanently_disabled_slot(ret, 2)


@input_rule(target="zero_use_tax_reason", type="choice")
def derive_ca_zero_use_tax_reason(ret, federal):
    """Default CA Form 540 Line 91 zero-use-tax confirmation when user reports no unpaid purchases."""
    mf = ret.get("manual_facts") or {}
    has_unpaid = mf.get("ca.use_tax.has_reportable_unpaid_purchases")
    if has_unpaid is None:
        has_unpaid = mf.get("use_tax.has_reportable_unpaid_purchases")
    if has_unpaid is False:
        return value(
            "no_use_tax_owed",
            provenance=[source("profile", "ca_use_tax", "CA Use Tax confirmation")],
        )
    return no_value()
