"""Deadline agent — DIFC-primary with honest onshore-UAE contrast.

First-match-wins classifier. Computes a determinate DIFC deadline when a
date is present in the payload; otherwise leaves ``start_date``/``deadline``/
``days_remaining`` as ``None``. The article text always surfaces the
onshore-UAE alternative and the case-specific regime caveat.
"""

import re
from datetime import datetime, timedelta, timezone

AGENT = "deadline_agent"
STATUS = "ok"

# (regex, category, period, article) — first match wins.
_RULES = [
    (
        re.compile(r"\b(deed|specialty|under\s*seal)\b", re.I),
        "Deed (DIFC)",
        "12 years",
        "DIFC Law No.6 of 2004 (deed) — onshore UAE differs; verify which regime governs",
    ),
    (
        re.compile(r"\b(tort|negligence|nuisance)\b", re.I),
        "Tort (DIFC)",
        "6 years",
        "DIFC Law No.6 of 2004 — onshore UAE Civil Code Art 298 is 3 years; verify which regime governs",
    ),
    (
        re.compile(r"\b(contract|breach|debt|loan)\b", re.I),
        "Contract (DIFC)",
        "6 years",
        "DIFC Contract Law (DIFC Law No.6 of 2004) — onshore UAE: 15 years civil (Civil Code Art 473) / 5 years commercial; verify which regime governs",
    ),
]

_DEFAULT = (
    "General (DIFC)",
    "6 years",
    "DIFC default 6 years — onshore UAE differs (civil 15 years, Art 473); verify which regime governs",
)

# DD-MM-YYYY, DD/MM/YYYY, YYYY-MM-DD.
_DATE_PATTERNS = [
    (re.compile(r"\b(\d{1,2})-(\d{1,2})-(\d{4})\b"), "%d-%m-%Y"),
    (re.compile(r"\b(\d{1,2})/(\d{1,2})/(\d{4})\b"), "%d/%m/%Y"),
    (re.compile(r"\b(\d{4})-(\d{1,2})-(\d{1,2})\b"), "%Y-%m-%d"),
]

_MONTHS = {
    "january": 1,
    "february": 2,
    "march": 3,
    "april": 4,
    "may": 5,
    "june": 6,
    "july": 7,
    "august": 8,
    "september": 9,
    "october": 10,
    "november": 11,
    "december": 12,
    "jan": 1,
    "feb": 2,
    "mar": 3,
    "apr": 4,
    "jun": 6,
    "jul": 7,
    "aug": 8,
    "sep": 9,
    "sept": 9,
    "oct": 10,
    "nov": 11,
    "dec": 12,
}

# "12 January 2020" or "January 12 2020".
_NAMED_DATE_RE = re.compile(
    r"\b(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})\b|\b([A-Za-z]+)\s+(\d{1,2})\s+(\d{4})\b"
)

NOTE = (
    "DIFC-primary. Whether DIFC (offshore) or onshore UAE law governs is case-specific. "
    "DIFC contract limitation = 6 years (reducible to min 1 year by contract, not extendable; "
    "Hexagon Holdings v DIFC). Onshore UAE: civil 15y (Art 473), commercial 5y, "
    "tort 3y (Art 298). Verify the applicable regime."
)


def _parse_date(text):
    if not text:
        return None
    for pat, fmt in _DATE_PATTERNS:
        m = pat.search(text)
        if m:
            try:
                return datetime.strptime(m.group(0), fmt)
            except ValueError:
                continue
    m = _NAMED_DATE_RE.search(text)
    if m:
        try:
            if m.group(1):
                d, mon_name, y = int(m.group(1)), m.group(2).lower(), int(m.group(3))
            else:
                mon_name, d, y = m.group(4).lower(), int(m.group(5)), int(m.group(6))
            month = _MONTHS.get(mon_name)
            if month and 1 <= d <= 31:
                return datetime(y, month, d)
        except (ValueError, AttributeError):
            return None
    return None


def _classify(text):
    for rx, category, period, article in _RULES:
        if rx.search(text):
            return category, period, article
    return _DEFAULT


def handle(payload):
    """Classify a matter and compute the determinate DIFC deadline if a date is present."""
    text = payload if isinstance(payload, str) else (payload or "")
    category, period, article = _classify(text)
    start = _parse_date(text)
    years = int(period.split()[0])
    if start is not None:
        deadline = start + timedelta(days=years * 365)
        days_remaining = (deadline - datetime.now(timezone.utc)).days
        start_iso = start.date().isoformat()
        deadline_iso = deadline.date().isoformat()
    else:
        start_iso = None
        deadline_iso = None
        days_remaining = None
    return {
        "agent": AGENT,
        "status": STATUS,
        "category": category,
        "period": period,
        "article": article,
        "start_date": start_iso,
        "deadline": deadline_iso,
        "days_remaining": days_remaining,
        "note": NOTE,
    }


if __name__ == "__main__":  # pragma: no cover
    import json
    import sys

    print(json.dumps(handle(sys.argv[1] if len(sys.argv) > 1 else ""), indent=2))
