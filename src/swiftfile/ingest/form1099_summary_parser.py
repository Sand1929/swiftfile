"""Coordinate-aware parser for summary Form 1099 PDFs (INT, DIV, G, NEC, R)."""

from __future__ import annotations

import re
import uuid
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation
from typing import Any

from swiftfile.ingest.form1099b_parser import (
    _detect_broker_and_year,
    _extract_page_visual_rows,
    _is_detail_page,
)
from swiftfile.ingest.models import (
    FieldReview,
    FieldSource,
    ParsedDocumentCandidate,
    SupportedDocType,
)

_NUM_DEC = r"(?:[0-9]{1,3}(?:,[0-9]{3})*|[0-9]+)\.[0-9]{2}"
_NUM_OPT_DEC = r"(?:[0-9]{1,3}(?:,[0-9]{3})*|[0-9]+)(?:\.[0-9]{2})?"

_MONEY_RE = re.compile(
    rf"(?<!\w)(?:\(\s*\$?\s*{_NUM_DEC}\s*\)"
    rf"|(?:-|\$?\s*-?)\s*{_NUM_DEC}"
    rf"|\$\s*{_NUM_OPT_DEC})(?!\w)"
)
_DECIMAL_MONEY_RE = re.compile(
    rf"(?<!\w)(?:\(\s*\$?\s*{_NUM_DEC}\s*\)"
    rf"|(?:-|\$?\s*-?)\s*{_NUM_DEC})(?!\w)"
)
_WIDGET_MONEY_RE = re.compile(
    r"(?<!\w)\$?\s*(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\.[0-9]{2})?(?!\w)"
)

_PROSE_EXCLUDES: tuple[str, ...] = (
    "instructions for recipient",
    "shows ",
    "enter on ",
    "report on ",
    "see instructions",
    "if you ",
    "you may ",
    "for more information",
    "this is important tax information",
)

_RE_FORM_TAG: tuple[tuple[SupportedDocType, re.Pattern[str]], ...] = (
    ("1099_div", re.compile(r"\b1099[\-\s]*div\b", re.IGNORECASE)),
    ("1099_int", re.compile(r"\b1099[\-\s]*int\b", re.IGNORECASE)),
    ("1099_g", re.compile(r"\b1099[\-\s]*g\b", re.IGNORECASE)),
    ("1099_nec", re.compile(r"\b1099[\-\s]*nec\b", re.IGNORECASE)),
    ("1099_r", re.compile(r"\b1099[\-\s]*r\b", re.IGNORECASE)),
    ("1099_misc", re.compile(r"\b1099[\-\s]*misc\b", re.IGNORECASE)),
    ("1099_oid", re.compile(r"\b1099[\-\s]*oid\b", re.IGNORECASE)),
    ("1099_sa", re.compile(r"\b1099[\-\s]*sa\b", re.IGNORECASE)),
    ("ssa_1099", re.compile(r"\bssa[\-\s]*1099\b|\bsocial\s+security\s+benefit\s+statement\b", re.IGNORECASE)),
    ("1098_e", re.compile(r"\b1098[\-\s]*e\b|\bstudent\s+loan\s+interest\s+statement\b", re.IGNORECASE)),
    ("1098_t", re.compile(r"\b1098[\-\s]*t\b|\btuition\s+statement\b", re.IGNORECASE)),
    ("1095_a", re.compile(r"\b1095[\-\s]*a\b|\bhealth\s+insurance\s+marketplace\s+statement\b", re.IGNORECASE)),
    (
        "1098",
        re.compile(
            r"\bform\s+1098\b(?!\s*[\-\s]*(?:t|e|c|f|q)\b)|\bmortgage\s+interest\s+statement\b",
            re.IGNORECASE,
        ),
    ),
)

_RE_SECTION_START: tuple[tuple[SupportedDocType | None, re.Pattern[str]], ...] = (
    (
        "1099_div",
        re.compile(
            r"\b1099[\-\s]*div\b.*(?:dividends|distributions|summary)?"
            r"|^\s*dividends\s+and\s+distributions\b",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_int",
        re.compile(
            r"\b1099[\-\s]*int\b.*(?:interest|summary)?"
            r"|^\s*interest\s+income\b",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_g",
        re.compile(
            r"\b1099[\-\s]*g\b|certain\s+government\s+payments",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_nec",
        re.compile(
            r"\b1099[\-\s]*nec\b|nonemployee\s+compensation",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_r",
        re.compile(
            r"\b1099[\-\s]*r\b|distributions\s+from\s+pensions",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_misc",
        re.compile(
            r"\b1099[\-\s]*misc\b|miscellaneous\s+(?:information|income)",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_oid",
        re.compile(
            r"\b1099[\-\s]*oid\b|original\s+issue\s+discount",
            re.IGNORECASE,
        ),
    ),
    (
        "1099_sa",
        re.compile(
            r"\b1099[\-\s]*sa\b|distributions\s+from\s+an\s+hsa",
            re.IGNORECASE,
        ),
    ),
    (
        "ssa_1099",
        re.compile(
            r"\bssa[\-\s]*1099\b|social\s+security\s+benefit\s+statement",
            re.IGNORECASE,
        ),
    ),
    (
        "1098_e",
        re.compile(
            r"\b1098[\-\s]*e\b|student\s+loan\s+interest\s+statement",
            re.IGNORECASE,
        ),
    ),
    (
        "1098_t",
        re.compile(
            r"\b1098[\-\s]*t\b|tuition\s+statement",
            re.IGNORECASE,
        ),
    ),
    (
        "1095_a",
        re.compile(
            r"\b1095[\-\s]*a\b|health\s+insurance\s+marketplace\s+statement",
            re.IGNORECASE,
        ),
    ),
    (
        "1098",
        re.compile(
            r"\bform\s+1098\b(?!\s*[\-\s]*(?:t|e|c|f|q)\b)|mortgage\s+interest\s+statement",
            re.IGNORECASE,
        ),
    ),
    (
        None,
        re.compile(
            r"\b1099[\-\s]*(?:b|da)\b"
            r"|^\s*supplemental\b"
            r"|\bsection\s+1256\b",
            re.IGNORECASE,
        ),
    ),
)

_BoxSpec = tuple[str, tuple[re.Pattern[str], ...]]

_BOX_SPECS: dict[SupportedDocType, tuple[_BoxSpec, ...]] = {
    "1099_div": (
        (
            "box1a_ordinary_dividends",
            (
                re.compile(r"\btotal\s+ordinary\s+dividends\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*1a)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)1a[\.\)\s]+(?:total\s+)?ordinary\s+dividends\b", re.IGNORECASE),
                re.compile(r"\bbox\s*1a\b(?:\s+(?:total\s+)?ordinary\s+dividends\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box1b_qualified_dividends",
            (
                re.compile(r"\btotal\s+qualified\s+dividends\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*1b)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)1b[\.\)\s]+qualified\s+dividends\b", re.IGNORECASE),
                re.compile(r"\bbox\s*1b\b(?:\s+qualified\s+dividends\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box2a_capital_gain_distributions",
            (
                re.compile(r"\b(?:total\s+)?capital\s+gain\s+distr\w*\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*2a)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)2a[\.\)\s]+(?:total\s+)?capital\s+gain(?:\s+distr\w*)?", re.IGNORECASE),
                re.compile(r"\bbox\s*2a\b(?:\s+(?:total\s+)?capital\s+gain(?:\s+distr\w*)?)?", re.IGNORECASE),
            ),
        ),
        (
            "box3_nondividend_distributions",
            (
                re.compile(r"\b(?:total\s+)?nondividend\s+distr\w*\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*3)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)3[\.\)\s]+nondividend\s+distr\w*", re.IGNORECASE),
                re.compile(r"\bbox\s*3\b(?:\s+nondividend\s+distr\w*)?", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"\b(?:total\s+)?federal\s+income\s+tax\s+withheld\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*4)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)4[\.\)\s]+federal\s+income\s+tax\s+withheld\b", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b(?:\s+federal\s+income\s+tax\s+withheld\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box5_section_199a_dividends",
            (
                re.compile(r"\b(?:total\s+)?section\s+199a\s+dividends\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*5)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)5[\.\)\s]+section\s+199a\s+dividends\b", re.IGNORECASE),
                re.compile(r"\bbox\s*5\b(?:\s+section\s+199a\s+dividends\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box7_foreign_tax_paid",
            (
                re.compile(r"\b(?:total\s+)?foreign\s+tax\s+paid\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*7)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)7[\.\)\s]+foreign\s+tax\s+paid\b", re.IGNORECASE),
                re.compile(r"\bbox\s*7\b(?:\s+foreign\s+tax\s+paid\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box12_exempt_interest_dividends",
            (
                re.compile(r"\b(?:total\s+)?exempt[\-\s]+interest\s+dividends\b(?:\s+1099[\-\s]*div)?(?:\s+box\s*12)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)12[\.\)\s]+exempt[\-\s]+interest\s+dividends\b", re.IGNORECASE),
            ),
        ),
    ),
    "1099_int": (
        (
            "box1_interest_income",
            (
                re.compile(r"\btotal\s+interest\s+income\b(?:\s+1099[\-\s]*int)?(?:\s+box\s*1)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)1[\.\)\s]+interest\s+income\b", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b(?:\s+interest\s+income\b)?", re.IGNORECASE),
                re.compile(r"\binterest\s+income\s+1\b", re.IGNORECASE),
            ),
        ),
        (
            "box2_early_withdrawal_penalty",
            (
                re.compile(r"\bearly\s+withdrawal\s+penalty\b(?:\s+1099[\-\s]*int)?(?:\s+box\s*2)?(?:\s+2\b)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)2[\.\)\s]+early\s+withdrawal\s+penalty\b", re.IGNORECASE),
                re.compile(r"\bbox\s*2\b(?:\s+early\s+withdrawal\s+penalty\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box3_us_savings_bonds_interest",
            (
                re.compile(
                    r"(?:3[\.\)\s]+)?interest\s+on\s+u\.?s\.?\s+savings\s+bonds(?:\s+and\s+treasury\s+obligations?)?(?:\s+1099[\-\s]*int)?(?:\s+box\s*3)?(?:\s+3\b)?",
                    re.IGNORECASE,
                ),
                re.compile(r"\bbox\s*3\b(?:\s+interest\s+on\s+u\.?s\.?\s+savings\s+bonds\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"\b(?:total\s+)?federal\s+income\s+tax\s+withheld\b(?:\s+1099[\-\s]*int)?(?:\s+box\s*4)?(?:\s+4\b)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)4[\.\)\s]+federal\s+income\s+tax\s+withheld\b", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b(?:\s+federal\s+income\s+tax\s+withheld\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box6_foreign_tax_paid",
            (
                re.compile(r"\b(?:total\s+)?foreign\s+tax\s+paid\b(?:\s+1099[\-\s]*int)?(?:\s+box\s*6)?(?:\s+6\b)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)6[\.\)\s]+foreign\s+tax\s+paid\b", re.IGNORECASE),
                re.compile(r"\bbox\s*6\b(?:\s+foreign\s+tax\s+paid\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box8_tax_exempt_interest",
            (
                re.compile(r"\b(?:total\s+)?tax[\-\s]+exempt\s+interest\b(?:\s+1099[\-\s]*int)?(?:\s+box\s*8)?(?:\s+8\b)?", re.IGNORECASE),
                re.compile(r"(?:^|\s)8[\.\)\s]+tax[\-\s]+exempt\s+interest\b", re.IGNORECASE),
                re.compile(r"\bbox\s*8\b(?:\s+tax[\-\s]+exempt\s+interest\b)?", re.IGNORECASE),
            ),
        ),
    ),
    "1099_g": (
        (
            "box1_unemployment_compensation",
            (
                re.compile(r"(?:1[\.\)\s]+)?unemployment\s+compensation\b(?:\s+1099[\-\s]*g)?(?:\s+box\s*1)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
        (
            "box2_state_local_income_tax_refunds",
            (
                re.compile(r"(?:2[\.\)\s]+)?state\s+or\s+local\s+income\s+tax\s+refunds\b(?:\s+1099[\-\s]*g)?(?:\s+box\s*2)?", re.IGNORECASE),
                re.compile(r"\bbox\s*2\b", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"(?:4[\.\)\s]+)?federal\s+income\s+tax\s+withheld\b(?:\s+1099[\-\s]*g)?(?:\s+box\s*4)?", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b", re.IGNORECASE),
            ),
        ),
    ),
    "1099_nec": (
        (
            "box1_nonemployee_compensation",
            (
                re.compile(r"(?:1[\.\)\s]+)?nonemployee\s+compensation\b(?:\s+1099[\-\s]*nec)?(?:\s+box\s*1)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"(?:4[\.\)\s]+)?federal\s+income\s+tax\s+withheld\b(?:\s+1099[\-\s]*nec)?(?:\s+box\s*4)?", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b", re.IGNORECASE),
            ),
        ),
    ),
    "1099_r": (
        (
            "box1_gross_distribution",
            (
                re.compile(r"(?:1[\.\)\s]+)?gross\s+distribution\b(?:\s+1099[\-\s]*r)?(?:\s+box\s*1)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
        (
            "box2a_taxable_amount",
            (
                re.compile(r"(?:^|\s)2a[\.\)\s]+taxable\s+amount\b", re.IGNORECASE),
                re.compile(r"\bbox\s*2a\b(?:\s+taxable\s+amount\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"(?:4[\.\)\s]+)?federal\s+income\s+tax\s+(?:withheld\b)?(?:\s+1099[\-\s]*r)?(?:\s+box\s*4)?", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b", re.IGNORECASE),
            ),
        ),
    ),
    "1098": (
        (
            "box1_mortgage_interest_received",
            (
                re.compile(r"(?:1[\.\)\s]+)?mortgage\s+interest\s+received(?:\s+from\s+payer\(?s\)?/?borrower\(?s\)?)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
        (
            "box5_mortgage_insurance_premiums",
            (
                re.compile(r"(?:5[\.\)\s]+)?mortgage\s+insurance\s+premiums\b", re.IGNORECASE),
                re.compile(r"\bbox\s*5\b", re.IGNORECASE),
            ),
        ),
        (
            "box6_points_paid",
            (
                re.compile(r"(?:6[\.\)\s]+)?points\s+paid(?:\s+on\s+purchase\s+of\s+principal\s+residence)?", re.IGNORECASE),
                re.compile(r"\bbox\s*6\b", re.IGNORECASE),
            ),
        ),
        (
            "box10_property_taxes",
            (
                re.compile(r"(?:10[\.\)\s]+)?(?:real\s+estate|property)\s+tax(?:es)?\b", re.IGNORECASE),
                re.compile(r"\bbox\s*10\b[^\n]{0,20}(?:property|real\s+estate)\s+tax", re.IGNORECASE),
            ),
        ),
    ),
    "1099_misc": (
        (
            "box1_rents",
            (
                re.compile(r"(?:^|\s)1[\.\)\s]+rents\b", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b(?:\s+rents\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box2_royalties",
            (
                re.compile(r"(?:^|\s)2[\.\)\s]+royalties\b", re.IGNORECASE),
                re.compile(r"\bbox\s*2\b(?:\s+royalties\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box3_other_income",
            (
                re.compile(r"(?:^|\s)3[\.\)\s]+other\s+income\b", re.IGNORECASE),
                re.compile(r"\bbox\s*3\b(?:\s+other\s+income\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"(?:4[\.\)\s]+)?federal\s+income\s+tax\s+withheld\b", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b", re.IGNORECASE),
            ),
        ),
        (
            "box8_substitute_payments",
            (
                re.compile(r"(?:^|\s)8[\.\)\s]+substitute\s+payments(?:\s+in\s+lieu\s+of\s+dividends\s+or\s+interest)?", re.IGNORECASE),
                re.compile(r"\bbox\s*8\b(?:\s+substitute\s+payments\b)?", re.IGNORECASE),
            ),
        ),
    ),
    "1099_oid": (
        (
            "box1_original_issue_discount",
            (
                re.compile(r"(?:^|\s)1[\.\)\s]+original\s+issue(?:\s+discount(?:\s+for\s+\d{4})?)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b(?:\s+original\s+issue\s+discount\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box2_other_periodic_interest",
            (
                re.compile(r"(?:^|\s)2[\.\)\s]+other\s+periodic\s+interest\b", re.IGNORECASE),
                re.compile(r"\bbox\s*2\b(?:\s+other\s+periodic\s+interest\b)?", re.IGNORECASE),
            ),
        ),
        (
            "box4_federal_income_tax_withheld",
            (
                re.compile(r"(?:4[\.\)\s]+)?federal\s+income\s+tax\s+withheld\b", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b", re.IGNORECASE),
            ),
        ),
        (
            "box8_oid_on_us_treasury",
            (
                re.compile(r"(?:^|\s)8[\.\)\s]+(?:original\s+issue\s+discount|oid)\s+on\s+u\.?s\.?\s+treasury", re.IGNORECASE),
                re.compile(r"\bbox\s*8\b", re.IGNORECASE),
            ),
        ),
        (
            "box11_tax_exempt_oid",
            (
                re.compile(r"(?:^|\s)11[\.\)\s]+tax[\-\s]+exempt\s+oid\b", re.IGNORECASE),
                re.compile(r"\bbox\s*11\b(?:\s+tax[\-\s]+exempt\s+oid\b)?", re.IGNORECASE),
            ),
        ),
    ),
    "1098_e": (
        (
            "box1_student_loan_interest_received",
            (
                re.compile(r"(?:1[\.\)\s]+)?student\s+loan\s+interest\s+received(?:\s+by\s+lender)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
    ),
    "1098_t": (
        (
            "box1_payments_received",
            (
                re.compile(r"(?:1[\.\)\s]+)?payments\s+received(?:\s+for\s+qualified\s+tuition(?:\s+and\s+related\s+expenses)?)?", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
        (
            "box5_scholarships_or_grants",
            (
                re.compile(r"(?:5[\.\)\s]+)?scholarships\s+or\s+grants\b", re.IGNORECASE),
                re.compile(r"\bbox\s*5\b", re.IGNORECASE),
            ),
        ),
    ),
    "1099_sa": (
        (
            "box1_gross_distribution",
            (
                re.compile(r"(?:1[\.\)\s]+)?gross\s+distribution\b", re.IGNORECASE),
                re.compile(r"\bbox\s*1\b", re.IGNORECASE),
            ),
        ),
        (
            "box2_earnings_on_excess_contributions",
            (
                re.compile(r"(?:2[\.\)\s]+)?earnings\s+on\s+excess\s+cont(?:\.|ributions?)", re.IGNORECASE),
                re.compile(r"\bbox\s*2\b", re.IGNORECASE),
            ),
        ),
    ),
    "ssa_1099": (
        (
            "box3_benefits_paid",
            (
                re.compile(r"(?:box\s*3\b[\.\)\s:]*|3[\.\)\s]+)benefits\s+paid(?:\s+in\s+\d{4})?", re.IGNORECASE),
                re.compile(r"\bbox\s*3\b", re.IGNORECASE),
            ),
        ),
        (
            "box4_benefits_repaid",
            (
                re.compile(r"(?:box\s*4\b[\.\)\s:]*|4[\.\)\s]+)benefits\s+repaid(?:\s+to\s+ssa(?:\s+in\s+\d{4})?)?", re.IGNORECASE),
                re.compile(r"\bbox\s*4\b", re.IGNORECASE),
            ),
        ),
        (
            "box5_net_benefits",
            (
                re.compile(r"(?:box\s*5\b[\.\)\s:]*|5[\.\)\s]+)net\s+benefits(?:\s+for\s+\d{4})?", re.IGNORECASE),
                re.compile(r"\bbox\s*5\b", re.IGNORECASE),
            ),
        ),
        (
            "box6_voluntary_federal_tax_withheld",
            (
                re.compile(r"(?:box\s*6\b[\.\)\s:]*|6[\.\)\s]+)voluntary\s+federal\s+income\s+tax\s+withheld\b", re.IGNORECASE),
                re.compile(r"\bbox\s*6\b", re.IGNORECASE),
            ),
        ),
    ),
    "1095_a": (
        (
            "annual_enrollment_premiums",
            (
                re.compile(r"\bannual\s+enrollment\s+premiums?\b", re.IGNORECASE),
            ),
        ),
        (
            "annual_slcsp_premium",
            (
                re.compile(r"\bannual\s+(?:applicable\s+)?slcsp\s+premium\b", re.IGNORECASE),
            ),
        ),
        (
            "annual_advance_ptc",
            (
                re.compile(r"\bannual\s+advance\s+payment\s+of\s+ptc\b", re.IGNORECASE),
            ),
        ),
    ),
}

_SA_CODE_HEADER_RE = re.compile(
    r"(?:^|\s)(?:3[\.\)\s]+|box\s*3\b[\s:\-]*)distribution\s+code\b",
    re.IGNORECASE,
)
_SA_CODE_TOKEN_RE = re.compile(r"^[1-6]$")
_LINE33_1095A_RE = re.compile(r"(?:^|\s)(?:33[\.\)\s]+)?annual\s+totals\b", re.IGNORECASE)

_DIST_CODE_HEADER_RE = re.compile(
    r"(?:^|\s)(?:7[\.\)\s]+|box\s*7\b[\s:\-]*)distribution(?:\s+code(?:\(s\)|s)?)?\b",
    re.IGNORECASE,
)
_DIST_CODE_TOKEN_RE = re.compile(r"^[1-9A-HJ-NP-UW]{1,2}$")
_GRID_BOX_BOUNDARY_RE = re.compile(r"^(?:[1-9]|1[0-7]|[1-3][a-f])$", re.IGNORECASE)

_DEFAULT_PAYLOADS: dict[SupportedDocType, dict[str, Any]] = {
    "1099_div": {
        "box1a_ordinary_dividends": 0,
        "box1b_qualified_dividends": 0,
        "box2a_capital_gain_distributions": 0,
        "box3_nondividend_distributions": 0,
        "box4_federal_income_tax_withheld": 0,
        "box5_section_199a_dividends": 0,
        "box7_foreign_tax_paid": 0,
        "box12_exempt_interest_dividends": 0,
    },
    "1099_int": {
        "box1_interest_income": 0,
        "box2_early_withdrawal_penalty": 0,
        "box3_us_savings_bonds_interest": 0,
        "box4_federal_income_tax_withheld": 0,
        "box6_foreign_tax_paid": 0,
        "box8_tax_exempt_interest": 0,
    },
    "1099_g": {
        "box1_unemployment_compensation": 0,
        "box2_state_local_income_tax_refunds": 0,
        "box4_federal_income_tax_withheld": 0,
    },
    "1099_nec": {
        "box1_nonemployee_compensation": 0,
        "box4_federal_income_tax_withheld": 0,
    },
    "1099_r": {
        "box1_gross_distribution": 0,
        "box2a_taxable_amount": None,
        "box4_federal_income_tax_withheld": 0,
        "box7_distribution_code": None,
        "ira_sep_simple": False,
    },
    "1098": {
        "box1_mortgage_interest_received": 0,
        "box5_mortgage_insurance_premiums": 0,
        "box6_points_paid": 0,
        "box10_property_taxes": 0,
    },
    "1098_e": {
        "box1_student_loan_interest_received": 0,
    },
    "1098_t": {
        "box1_payments_received": 0,
        "box5_scholarships_or_grants": 0,
    },
    "1099_misc": {
        "box1_rents": 0,
        "box2_royalties": 0,
        "box3_other_income": 0,
        "box4_federal_income_tax_withheld": 0,
        "box8_substitute_payments": 0,
    },
    "1099_oid": {
        "box1_original_issue_discount": 0,
        "box2_other_periodic_interest": 0,
        "box4_federal_income_tax_withheld": 0,
        "box8_oid_on_us_treasury": 0,
        "box11_tax_exempt_oid": 0,
    },
    "1099_sa": {
        "box1_gross_distribution": 0,
        "box2_earnings_on_excess_contributions": 0,
        "box3_distribution_code": None,
    },
    "ssa_1099": {
        "box3_benefits_paid": 0,
        "box4_benefits_repaid": 0,
        "box5_net_benefits": 0,
        "box6_voluntary_federal_tax_withheld": 0,
    },
    "1095_a": {
        "annual_enrollment_premiums": 0,
        "annual_slcsp_premium": 0,
        "annual_advance_ptc": 0,
    },
}


@dataclass
class _FormAccumulator:
    values: dict[str, int | str] = field(default_factory=dict)
    sources: dict[str, FieldSource] = field(default_factory=dict)
    priority: dict[str, int] = field(default_factory=dict)  # 3=explicit, 2=inline, 1=grid


def _parse_amount_cents(raw: str) -> int | None:
    s = raw.strip()
    neg = False
    if s.startswith("(") and s.endswith(")"):
        neg = True
        s = s[1:-1].strip()
    s = s.replace("$", "").replace(",", "").strip()
    if s.startswith("-"):
        neg = True
        s = s[1:].strip()
    if not s:
        return None
    try:
        dec = Decimal(s)
    except InvalidOperation:
        return None
    cents = int((dec * Decimal(100)).to_integral_value())
    return -cents if neg else cents


def _extract_payer_name(doc: Any, full_text: str) -> tuple[str, bool]:
    m = re.search(
        r"(?:PAYER['’]S\s+name[^\n:]*)\s*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})",
        full_text,
        re.IGNORECASE,
    )
    if m:
        candidate = m.group(1).strip()
        if not re.match(
            r"^(?:street|city|tin|federal|recipient|account|code|1\s+gross)\b",
            candidate,
            re.IGNORECASE,
        ):
            return candidate, True
    broker, _ = _detect_broker_and_year(doc)
    if broker != "Imported Broker":
        return broker, True
    return "Imported Payer", False


def _is_instruction_page(full_page_text: str) -> bool:
    low = full_page_text.lower()
    # Pages that contain an actual form copy (e.g., Copy B on top + Instructions on bottom)
    # must NOT be skipped as instruction-only pages.
    has_form_copy = any(
        k in low
        for k in (
            "total ordinary dividends",
            "total interest income",
            "copy b",
            "copy 1",
            "copy 2",
            "copy c",
        )
    )
    if has_form_copy:
        return False
    if len(re.findall(r"\bbox\s+[0-9a-z]{1,3}\.\s+(?:shows|reports|includes|enter)\b", low)) >= 2:
        return True
    return "instructions for recipient" in low or "instructions for student" in low


def _match_money_after(raw: str, pattern: re.Pattern[str]) -> int | None:
    match = pattern.search(raw)
    if not match:
        return None
    tail = raw[match.end() : match.end() + 110]
    m_amt = _MONEY_RE.search(tail)
    if not m_amt:
        return None
    return _parse_amount_cents(m_amt.group(0))


def _extract_named_entity(full_text: str, pattern: str, default: str) -> tuple[str, bool]:
    m = re.search(pattern, full_text, re.IGNORECASE)
    if m:
        candidate = m.group(1).strip()
        if not re.match(
            r"^(?:street|city|tin|federal|payer|borrower|recipient|student|account)\b",
            candidate,
            re.IGNORECASE,
        ):
            return candidate, True
    return default, False


def _extract_lender_name(full_text: str) -> tuple[str, bool]:
    return _extract_named_entity(
        full_text,
        r"(?:RECIPIENT['’]S\s*/\s*LENDER['’]S\s+name|LENDER['’]S\s+name)[^\n:]*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})",
        "Mortgage Lender",
    )


def _extract_institution_name(full_text: str) -> tuple[str, bool]:
    return _extract_named_entity(
        full_text,
        r"(?:FILER['’]S\s+name|INSTITUTION['’]S\s+name)[^\n:]*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})",
        "Educational Institution",
    )


def _extract_trustee_name(full_text: str) -> tuple[str, bool]:
    return _extract_named_entity(
        full_text,
        r"(?:TRUSTEE['’]S\s*/\s*PAYER['’]S\s+name|TRUSTEE['’]S\s+name|PAYER['’]S\s+name)[^\n:]*[:\n]+\s*([A-Za-z0-9][^\n]{2,70})",
        "HSA Trustee",
    )


def _extract_marketplace_id(full_text: str) -> tuple[str, bool]:
    m = re.search(
        r"(?:1\s+Marketplace\s+identifier|Marketplace\s+identifier)[^\n:]*[:\n]+\s*([A-Za-z0-9\-]{2,32})",
        full_text,
        re.IGNORECASE,
    )
    if m:
        return m.group(1).strip(), True
    return "", False


def _record(
    acc: _FormAccumulator,
    field_name: str,
    value: int | str,
    source: FieldSource,
    priority: int,
) -> None:
    if field_name in acc.values and acc.priority.get(field_name, 0) >= priority:
        return
    acc.values[field_name] = value
    acc.sources[field_name] = source
    acc.priority[field_name] = priority


def _extract_1099r_box7(
    vis_rows: list[dict[str, Any]],
    row_idx: int,
    page_num: int,
    acc: _FormAccumulator,
) -> None:
    """Extract 1099-R Box 7 distribution code inline or directly below its label."""
    vr = vis_rows[row_idx]
    raw = str(vr["raw_text"]).strip()
    m = _DIST_CODE_HEADER_RE.search(raw)
    if not m:
        return
    tail = raw[m.end() : m.end() + 24].strip(" :.-")
    if tail:
        first_tok = tail.split()[0]
        if _DIST_CODE_TOKEN_RE.fullmatch(first_tok):
            bbox = vr.get("display_bbox_norm") or vr["bbox_norm"]
            _record(acc, "box7_distribution_code", first_tok, FieldSource(page=page_num, bbox=bbox), priority=2)
            return

    spans = _word_spans_on_row(vr)
    matched = [s for s in spans if s[1] > m.start() and s[0] < m.end()]
    if not matched:
        return
    lx0, lx1 = matched[0][2], matched[-1][3]
    _, _, _, ry1 = vr["bbox_norm"]
    cell_x0 = max(0.0, lx0 - 0.015)
    # Stop before IRA/SEP/SIMPLE or Box 8 on the right
    right_stops = [
        s[2]
        for s in spans
        if s[2] > lx0 + 0.05
        and (s[4].lower().startswith("ira") or s[4].strip("().,;:") == "8")
    ]
    cell_x1 = (min(right_stops) - 0.005) if right_stops else min(1.0, lx1 + 0.06)
    for j in range(row_idx + 1, min(len(vis_rows), row_idx + 5)):
        below = vis_rows[j]
        _, by0, _, _ = below["bbox_norm"]
        if by0 - ry1 > 0.048:
            break
        b_spans = _word_spans_on_row(below)
        codes = [
            tok
            for _, _, sx0, sx1, tok in b_spans
            if cell_x0 <= ((sx0 + sx1) / 2.0) <= cell_x1
            and _DIST_CODE_TOKEN_RE.fullmatch(tok)
        ]
        if len(codes) == 1:
            bbox = below.get("display_bbox_norm") or below["bbox_norm"]
            _record(acc, "box7_distribution_code", codes[0], FieldSource(page=page_num, bbox=bbox), priority=1)
            return


def _word_spans_on_row(vr: dict[str, Any]) -> list[tuple[int, int, float, float, str]]:
    """Map character offsets in `vr['raw_text']` to normalized `(x0, x1)` of each word."""
    words: list[tuple[float, float, float, float, str]] = vr["words"]
    eff_w = float(vr["eff_w"]) or 1.0
    spans: list[tuple[int, int, float, float, str]] = []
    pos = 0
    for x0, _, x1, _, text in words:
        end = pos + len(text)
        spans.append((pos, end, x0 / eff_w, x1 / eff_w, text))
        pos = end + 1  # single space join
    return spans


def _detect_side_by_side_split(vis_rows: list[dict[str, Any]]) -> float | None:
    """Detect pages with two different 1099 form sections printed side-by-side (left vs right)."""
    form_keywords: tuple[tuple[str, re.Pattern[str]], ...] = (
        (
            "b",
            re.compile(r"(?:\bform\s+)?\b1099[\-\s]*b\b", re.IGNORECASE),
        ),
        (
            "div",
            re.compile(
                r"(?:\bform\s+)?\b1099[\-\s]*div\b|\bdividends\s+and\s+distributions\b",
                re.IGNORECASE,
            ),
        ),
        (
            "int",
            re.compile(
                r"(?:\bform\s+)?\b1099[\-\s]*int\b|\binterest\s+income\b",
                re.IGNORECASE,
            ),
        ),
        ("oid", re.compile(r"(?:\bform\s+)?\b1099[\-\s]*oid\b", re.IGNORECASE)),
        ("misc", re.compile(r"(?:\bform\s+)?\b1099[\-\s]*misc\b", re.IGNORECASE)),
        ("g", re.compile(r"(?:\bform\s+)?\b1099[\-\s]*g\b", re.IGNORECASE)),
        ("nec", re.compile(r"(?:\bform\s+)?\b1099[\-\s]*nec\b", re.IGNORECASE)),
        ("r", re.compile(r"(?:\bform\s+)?\b1099[\-\s]*r\b", re.IGNORECASE)),
    )
    for vr in vis_rows:
        raw = str(vr["raw_text"])
        if len(raw) > 200 or _DECIMAL_MONEY_RE.search(raw):
            continue
        spans = _word_spans_on_row(vr)
        left_forms: set[str] = set()
        right_forms: list[tuple[float, str]] = []
        for tag, pat in form_keywords:
            for match in pat.finditer(raw):
                matched_words = [s for s in spans if s[1] > match.start() and s[0] < match.end()]
                if not matched_words:
                    continue
                mx0 = matched_words[0][2]
                if mx0 < 0.45:
                    left_forms.add(tag)
                elif mx0 >= 0.48:
                    right_forms.append((mx0, tag))
        if left_forms and right_forms:
            distinct_right = [rx0 for rx0, tag in right_forms if tag not in left_forms]
            if distinct_right:
                split_x = min(distinct_right) - 0.015
                if 0.44 <= split_x <= 0.58:
                    return split_x
    return None


def _split_rows_by_x(
    vis_rows: list[dict[str, Any]], split_x: float, page: Any
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Partition visual rows vertically at `split_x` into independent left and right column streams."""
    w_pg = float(page.rect.width) or 1.0
    h_pg = float(page.rect.height) or 1.0
    left_rows: list[dict[str, Any]] = []
    right_rows: list[dict[str, Any]] = []

    for vr in vis_rows:
        eff_w = float(vr["eff_w"]) or 1.0
        bx0, by0, bx1, by1 = vr["bbox_norm"]
        dbx0, dby0, dbx1, dby1 = vr.get("display_bbox_norm") or (bx0, by0, bx1, by1)
        words: list[tuple[float, float, float, float, str]] = vr["words"]
        lw = [w for w in words if ((w[0] + w[2]) / 2.0) / eff_w < split_x]
        rw = [w for w in words if ((w[0] + w[2]) / 2.0) / eff_w >= split_x]
        for target_list, subset in ((left_rows, lw), (right_rows, rw)):
            if not subset:
                continue
            sx0 = min(w[0] for w in subset) / eff_w
            sx1 = max(w[2] for w in subset) / eff_w
            # Approximate displayed bbox horizontally when unrotated; otherwise keep full row display bbox
            disp_bbox = (
                (max(0.0, min(1.0, sx0)), dby0, max(0.0, min(1.0, sx1)), dby1)
                if getattr(page, "rotation", 0) == 0 and w_pg > 0 and h_pg > 0
                else (dbx0, dby0, dbx1, dby1)
            )
            target_list.append(
                {
                    "raw_text": " ".join(w[4] for w in subset),
                    "words": subset,
                    "bbox_norm": (max(0.0, min(1.0, sx0)), by0, max(0.0, min(1.0, sx1)), by1),
                    "display_bbox_norm": disp_bbox,
                    "eff_w": eff_w,
                }
            )
    return left_rows, right_rows


def _extract_grid_below(
    vis_rows: list[dict[str, Any]],
    row_idx: int,
    row_form: SupportedDocType,
    page_num: int,
    acc: _FormAccumulator,
) -> None:
    """Match IRS box labels on `vis_rows[row_idx]` to dollar amounts printed in cells below."""
    vr = vis_rows[row_idx]
    raw = str(vr["raw_text"]).strip()
    spans = _word_spans_on_row(vr)
    if not spans:
        return
    _, _, _, ry1 = vr["bbox_norm"]

    # Find all matched box labels and their normalized x-intervals on this header row.
    labels_on_row: list[tuple[float, float, str]] = []
    seen_fields: set[str] = set()
    for field_name, patterns in _BOX_SPECS[row_form]:
        for pat in patterns:
            m = pat.search(raw)
            if not m:
                continue
            # Avoid treating "Box 2b Taxable amount not determined" as Box 2a
            if field_name == "box2a_taxable_amount" and re.search(r"\b2b\b", raw[max(0, m.start() - 4) : m.end()], re.IGNORECASE):
                continue
            matched_words = [s for s in spans if s[1] > m.start() and s[0] < m.end()]
            if not matched_words:
                continue
            if field_name not in seen_fields:
                seen_fields.add(field_name)
                labels_on_row.append((matched_words[0][2], matched_words[-1][3], field_name))
            break

    if not labels_on_row:
        return
    labels_on_row.sort(key=lambda item: item[0])

    # Collect x0 anchors of ALL numbered boxes on this row (including boxes we don't extract, like 2, 2b, 3, 6)
    # so each box cell stops cleanly at the next box column boundary.
    all_box_starts: list[float] = sorted(
        {
            s[2]
            for s in spans
            if _GRID_BOX_BOUNDARY_RE.fullmatch(s[4].strip("().,;:"))
        }
        | {lx0 for lx0, _, _ in labels_on_row}
    )

    for lx0, lx1, field_name in labels_on_row:
        cell_x0 = max(0.0, lx0 - 0.025)
        right_boundaries = [bx for bx in all_box_starts if bx > lx0 + 0.04]
        cell_x1 = (
            (right_boundaries[0] - 0.005)
            if right_boundaries
            else min(0.86, max(lx1 + 0.24, lx0 + 0.38))
        )
        if cell_x1 <= cell_x0:
            continue

        # Look downward within ~0.065 page-height units for the cell's dollar amount
        found_amt: tuple[int, tuple[float, float, float, float]] | None = None
        for j in range(row_idx + 1, min(len(vis_rows), row_idx + 8)):
            below = vis_rows[j]
            _, by0, _, _ = below["bbox_norm"]
            if by0 - ry1 > 0.065:
                break
            b_spans = _word_spans_on_row(below)
            # Stop if another box number/label starts inside this horizontal cell
            hit_next_box = any(
                cell_x0 <= ((sx0 + sx1) / 2.0) <= cell_x1
                and _GRID_BOX_BOUNDARY_RE.fullmatch(tok.strip("().,;:"))
                and abs(sx0 - lx0) < 0.03
                for _, _, sx0, sx1, tok in b_spans
            )
            if hit_next_box:
                break

            is_widget = bool(below.get("from_widget"))
            cell_amounts: list[int] = []
            for _, _, sx0, sx1, tok in b_spans:
                cx = (sx0 + sx1) / 2.0
                if cell_x0 <= cx <= cell_x1 and (
                    _DECIMAL_MONEY_RE.fullmatch(tok)
                    or (is_widget and _WIDGET_MONEY_RE.fullmatch(tok))
                ):
                    val = _parse_amount_cents(tok)
                    if val is not None:
                        cell_amounts.append(val)
            if len(cell_amounts) == 1:
                bbox = below.get("display_bbox_norm") or below["bbox_norm"]
                found_amt = (cell_amounts[0], bbox)
                break
            if len(cell_amounts) > 1:
                break

        if found_amt is not None:
            val, bbox = found_amt
            _record(acc, field_name, val, FieldSource(page=page_num, bbox=bbox), priority=1)


def _extract_1099sa_box3(
    vis_rows: list[dict[str, Any]],
    row_idx: int,
    page_num: int,
    acc: _FormAccumulator,
) -> None:
    """Extract 1099-SA Box 3 distribution code (1-6) inline or directly below its label."""
    vr = vis_rows[row_idx]
    raw = str(vr["raw_text"]).strip()
    m = _SA_CODE_HEADER_RE.search(raw)
    if not m:
        return
    tail = raw[m.end() : m.end() + 16].strip(" :.-")
    if tail:
        first_tok = tail.split()[0]
        if _SA_CODE_TOKEN_RE.fullmatch(first_tok):
            bbox = vr.get("display_bbox_norm") or vr["bbox_norm"]
            _record(acc, "box3_distribution_code", first_tok, FieldSource(page=page_num, bbox=bbox), priority=2)
            return
    spans = _word_spans_on_row(vr)
    matched = [s for s in spans if s[1] > m.start() and s[0] < m.end()]
    if not matched:
        return
    lx0, lx1 = matched[0][2], matched[-1][3]
    _, _, _, ry1 = vr["bbox_norm"]
    cell_x0, cell_x1 = max(0.0, lx0 - 0.02), min(1.0, lx1 + 0.08)
    for j in range(row_idx + 1, min(len(vis_rows), row_idx + 5)):
        below = vis_rows[j]
        _, by0, _, _ = below["bbox_norm"]
        if by0 - ry1 > 0.048:
            break
        codes = [
            tok
            for _, _, sx0, sx1, tok in _word_spans_on_row(below)
            if cell_x0 <= ((sx0 + sx1) / 2.0) <= cell_x1 and _SA_CODE_TOKEN_RE.fullmatch(tok)
        ]
        if len(codes) == 1:
            bbox = below.get("display_bbox_norm") or below["bbox_norm"]
            _record(acc, "box3_distribution_code", codes[0], FieldSource(page=page_num, bbox=bbox), priority=1)
            return


def _scan_row_stream(
    vis_rows: list[dict[str, Any]],
    page_num: int,
    target_forms: set[SupportedDocType],
    accum: dict[SupportedDocType, _FormAccumulator],
    *,
    doc_hint: SupportedDocType | None,
    page_forms: set[SupportedDocType],
) -> None:
    active_form: SupportedDocType | None = None
    if doc_hint in _BOX_SPECS:
        active_form = doc_hint
    elif len(page_forms) == 1:
        active_form = next(iter(page_forms))

    for row_idx, vr in enumerate(vis_rows):
        raw_orig = str(vr["raw_text"]).strip()
        raw = re.sub(r"\.{3,}", " ", raw_orig)
        if not raw or len(raw) > 180:
            continue
        low = raw.lower()
        if any(p in low for p in _PROSE_EXCLUDES):
            continue
        # Skip narrative instruction lines ("Box 1. Shows ...") without aborting a page
        # that puts instructions on the top half and the form copy on the bottom half.
        if re.match(r"^\s*box\s+[0-9a-z]{1,3}\.\s+", low):
            continue

        has_money = bool(_MONEY_RE.search(raw))
        if not has_money:
            for sec_form, sec_pat in _RE_SECTION_START:
                if sec_pat.search(raw):
                    active_form = sec_form
                    break
            # Also try below-label IRS box-grid extraction when inside a known form
            if active_form is not None and active_form in target_forms:
                _extract_grid_below(vis_rows, row_idx, active_form, page_num, accum[active_form])
                if active_form == "1099_r":
                    _extract_1099r_box7(vis_rows, row_idx, page_num, accum[active_form])
                elif active_form == "1099_sa":
                    _extract_1099sa_box3(vis_rows, row_idx, page_num, accum[active_form])
            continue

        # Determine which form this amount row belongs to
        explicit_forms = [ft for ft, pat in _RE_FORM_TAG if pat.search(raw)]
        row_form: SupportedDocType | None = None
        is_explicit = False
        if len(explicit_forms) == 1:
            row_form = explicit_forms[0]
            is_explicit = True
        elif len(explicit_forms) > 1:
            continue
        else:
            row_form = active_form

        if row_form is None or row_form not in target_forms:
            continue

        # Reject transaction-detail rows (contain dates like 01/15/2025 or 2025-01-15)
        if re.search(r"\b(?:\d{1,2}/\d{1,2}/\d{2,4}|\d{4}-\d{2}-\d{2})\b", raw):
            continue

        acc = accum[row_form]
        bbox = vr.get("display_bbox_norm") or vr.get("bbox_norm")
        source = FieldSource(page=page_num, bbox=bbox)
        priority = 3 if is_explicit else 2

        # Form 1095-A Part III Line 33: `33 Annual Totals  <A>  <B>  <C>`
        if row_form == "1095_a" and _LINE33_1095A_RE.search(raw):
            amts = [
                c
                for m in _MONEY_RE.finditer(raw)
                if (c := _parse_amount_cents(m.group(0))) is not None
            ]
            if len(amts) >= 3:
                _record(acc, "annual_enrollment_premiums", amts[0], source, priority=priority)
                _record(acc, "annual_slcsp_premium", amts[1], source, priority=priority)
                _record(acc, "annual_advance_ptc", amts[2], source, priority=priority)
                continue

        for field_name, patterns in _BOX_SPECS[row_form]:
            for pat in patterns:
                val = _match_money_after(raw, pat)
                if val is not None:
                    _record(acc, field_name, val, source, priority=priority)
                    break


def detect_unsupported_nonzero_forms(doc: Any) -> tuple[str, ...]:
    """Identify unsupported tax sections (Section 1256 / Form 6781) with non-zero totals."""
    found: list[str] = []
    seen: set[str] = set()
    for pno in range(len(doc)):
        vis_rows = _extract_page_visual_rows(doc[pno])
        if not vis_rows:
            continue
        page_text = "\n".join(str(r["raw_text"]) for r in vis_rows)
        if _is_instruction_page(page_text):
            continue
        has_1256_heading = any(
            len(str(vr["raw_text"])) <= 90
            and "section 1256" in str(vr["raw_text"]).lower()
            and "options" in str(vr["raw_text"]).lower()
            and not _DECIMAL_MONEY_RE.search(str(vr["raw_text"]))
            for vr in vis_rows
        )
        for vr in vis_rows:
            raw = str(vr["raw_text"])
            low = raw.lower()
            if len(raw) > 140 or any(p in low for p in _PROSE_EXCLUDES):
                continue
            amts = [
                c
                for m in _DECIMAL_MONEY_RE.finditer(raw)
                if (c := _parse_amount_cents(m.group(0))) is not None
            ]
            if not any(a != 0 for a in amts):
                continue
            if (
                has_1256_heading
                and re.search(r"\btotals?\b", low)
                and "Section 1256 (Form 6781)" not in seen
            ):
                seen.add("Section 1256 (Form 6781)")
                found.append("Section 1256 (Form 6781)")
    return tuple(found)


def _augment_rows_with_widgets(page: Any, vis_rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Include non-empty AcroForm widget values (fillable IRS PDFs) in the visual row stream."""
    widgets = list(page.widgets() or ())
    if not widgets:
        return vis_rows
    w_pg = float(page.rect.width) or 1.0
    h_pg = float(page.rect.height) or 1.0
    extra: list[dict[str, Any]] = []
    for widget in widgets:
        val = str(widget.field_value or "").strip()
        if not val or val.lower() in ("off", "yes", "no"):
            continue
        rect = widget.rect
        if rect is None or rect.is_empty:
            continue
        x0, y0, x1, y1 = float(rect.x0), float(rect.y0), float(rect.x1), float(rect.y1)
        bbox = (
            max(0.0, min(1.0, x0 / w_pg)),
            max(0.0, min(1.0, y0 / h_pg)),
            max(0.0, min(1.0, x1 / w_pg)),
            max(0.0, min(1.0, y1 / h_pg)),
        )
        words = [(x0, y0, x1, y1, tok) for tok in val.split()]
        extra.append(
            {
                "raw_text": val,
                "words": words,
                "bbox_norm": bbox,
                "display_bbox_norm": bbox,
                "eff_w": w_pg,
                "from_widget": True,
            }
        )
    if not extra:
        return vis_rows
    merged = list(vis_rows) + extra
    merged.sort(key=lambda r: (r["bbox_norm"][1], r["bbox_norm"][0]))
    return merged


def extract_1099_summary_candidates(
    doc: Any,
    *,
    filer_id: str = "filer_1",
    doc_hint: SupportedDocType | None = None,
    consolidated: bool = False,
) -> tuple[ParsedDocumentCandidate, ...]:
    """Extract summary 1099-DIV / 1099-INT / 1099-G / 1099-NEC / 1099-R candidates with source boxes."""
    full_text = "\n".join(doc[i].get_text("text") for i in range(len(doc)))
    payer_name, payer_extracted = _extract_payer_name(doc, full_text)
    _, tax_year = _detect_broker_and_year(doc)
    doc_forms = {ft for ft, pat in _RE_FORM_TAG if pat.search(full_text)}

    target_forms: set[SupportedDocType] = (
        {doc_hint}
        if doc_hint in _BOX_SPECS
        else {
            "1099_div",
            "1099_int",
            "1099_g",
            "1099_nec",
            "1099_r",
            "1099_misc",
            "1099_oid",
            "1099_sa",
            "ssa_1099",
            "1098",
            "1098_e",
            "1098_t",
            "1095_a",
        }
    )
    accum: dict[SupportedDocType, _FormAccumulator] = {ft: _FormAccumulator() for ft in target_forms}

    for pno in range(len(doc)):
        page_num = pno + 1
        page = doc[pno]
        vis_rows = _augment_rows_with_widgets(page, _extract_page_visual_rows(page))
        if not vis_rows:
            continue
        page_text = "\n".join(str(r["raw_text"]) for r in vis_rows)
        if _is_instruction_page(page_text):
            continue
        page_forms = {ft for ft, pat in _RE_FORM_TAG if pat.search(page_text)}
        is_b_detail, _ = _is_detail_page(vis_rows)
        if is_b_detail and not page_forms:
            continue
        if not page_forms and len(doc_forms) == 1:
            page_forms = doc_forms

        split_x = _detect_side_by_side_split(vis_rows)
        if split_x is not None:
            left_rows, right_rows = _split_rows_by_x(vis_rows, split_x, page)
            for col_rows in (left_rows, right_rows):
                col_text = "\n".join(str(r["raw_text"]) for r in col_rows)
                col_forms = {ft for ft, pat in _RE_FORM_TAG if pat.search(col_text)}
                _scan_row_stream(
                    col_rows,
                    page_num,
                    target_forms,
                    accum,
                    doc_hint=doc_hint,
                    page_forms=col_forms,
                )
        else:
            _scan_row_stream(
                vis_rows,
                page_num,
                target_forms,
                accum,
                doc_hint=doc_hint,
                page_forms=page_forms,
            )

    lender_name, lender_extracted = _extract_lender_name(full_text)
    institution_name, inst_extracted = _extract_institution_name(full_text)
    trustee_name, trustee_extracted = _extract_trustee_name(full_text)
    marketplace_id, market_extracted = _extract_marketplace_id(full_text)

    candidates: list[ParsedDocumentCandidate] = []
    for form_type in (
        "1099_div",
        "1099_int",
        "1099_g",
        "1099_nec",
        "1099_r",
        "1099_misc",
        "1099_oid",
        "1099_sa",
        "ssa_1099",
        "1098",
        "1098_e",
        "1098_t",
        "1095_a",
    ):
        if form_type not in accum:
            continue
        acc = accum[form_type]
        if not acc.values:
            continue
        # On consolidated statements, suppress all-zero placeholder forms
        numeric_vals = [v for v in acc.values.values() if isinstance(v, int)]
        if consolidated and numeric_vals and all(v == 0 for v in numeric_vals):
            continue

        prefix = form_type.replace("_", "")
        extracted: list[str] = []
        if form_type in ("1098", "1098_e"):
            default_lender = (
                "Student Loan Lender" if form_type == "1098_e" and not lender_extracted else lender_name
            )
            payload: dict[str, Any] = {
                "id": f"{prefix}_{uuid.uuid4().hex[:8]}",
                "recipient_filer_id": filer_id,
                "lender_name": default_lender,
                **_DEFAULT_PAYLOADS[form_type],
                **acc.values,
            }
            if lender_extracted:
                extracted.append("lender_name")
        elif form_type == "1098_t":
            payload = {
                "id": f"1098t_{uuid.uuid4().hex[:8]}",
                "recipient_filer_id": filer_id,
                "institution_name": institution_name,
                **_DEFAULT_PAYLOADS[form_type],
                **acc.values,
            }
            if inst_extracted:
                extracted.append("institution_name")
        elif form_type == "1099_sa":
            payload = {
                "id": f"1099sa_{uuid.uuid4().hex[:8]}",
                "recipient_filer_id": filer_id,
                "trustee_name": trustee_name,
                **_DEFAULT_PAYLOADS[form_type],
                **acc.values,
            }
            if trustee_extracted:
                extracted.append("trustee_name")
        elif form_type == "ssa_1099":
            payload = {
                "id": f"ssa1099_{uuid.uuid4().hex[:8]}",
                "recipient_filer_id": filer_id,
                **_DEFAULT_PAYLOADS[form_type],
                **acc.values,
            }
        elif form_type == "1095_a":
            payload = {
                "id": f"1095a_{uuid.uuid4().hex[:8]}",
                "recipient_filer_id": filer_id,
                "marketplace_id": marketplace_id,
                **_DEFAULT_PAYLOADS[form_type],
                **acc.values,
            }
            if market_extracted:
                extracted.append("marketplace_id")
        else:
            default_payer = (
                "Government Payer" if form_type == "1099_g" and not payer_extracted else payer_name
            )
            payload = {
                "id": f"{prefix}_{uuid.uuid4().hex[:8]}",
                "recipient_filer_id": filer_id,
                "payer_name": default_payer,
                **_DEFAULT_PAYLOADS[form_type],
                **acc.values,
            }
            if payer_extracted:
                extracted.append("payer_name")
        extracted.extend(acc.values.keys())
        review = {
            k: FieldReview(status="extracted", sources=(src,)) for k, src in acc.sources.items()
        }
        candidates.append(
            ParsedDocumentCandidate(
                doc_type=form_type,
                payload=payload,
                extracted_fields=tuple(extracted),
                warnings=(),
                review=review,
                tax_year=tax_year,
            )
        )

    return tuple(candidates)
