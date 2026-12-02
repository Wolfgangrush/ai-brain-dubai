"""Deadline agent — DIFC-primary with honest onshore-UAE contrast.

First-match-wins classifier. Computes a determinate DIFC deadline when a
date is present in the payload; otherwise leaves ``start_date``/``deadline``/
``days_remaining`` as ``None``. The article text always surfaces the
onshore-UAE alternative and the case-specific regime caveat.
"""

import calendar
import re
from datetime import datetime, timedelta, timezone

AGENT = "deadline_agent"
STATUS = "ok"

# (regex, category, period, article) — first match wins.
_RULES = [
    (
        re.compile(
            r"^(?=.*\b(?:mainland|onshore|dubai\s+court|uae\s+federal|federal\s+decree|civil\s+procedure)\b)"
            r"(?=.*\b(?:appeal|cassation|appellant)\b)",
            re.I | re.S,
        ),
        "Appeal (Onshore UAE)",
        "30 days",
        "UAE Federal Decree-Law No. 42 of 2022 (Civil Procedure) — 30 days for civil appeals (DIFC RDC Part 44 is 21 days); verify applicable court and judgment type",
    ),
    (
        re.compile(r"\b(appeal|appellant|rdc\s*44)\b", re.I),
        "Appeal (DIFC)",
        "21 days",
        "DIFC RDC Part 44 (RDC 44.10) — 21 days for appellant's notice (onshore UAE appeal under Federal Decree-Law No. 42 of 2022 is 30 days); verify which regime governs",
    ),
    (
        re.compile(
            r"^(?=.*\b(?:mainland|onshore|mohre|uae\s+labour|federal\s+labour|fdl\s*33)\b)"
            r"(?=.*\b(?:employ\w*|labour|labor|termination|gratuity|dismissal|wage\w*)\b)",
            re.I | re.S,
        ),
        "Labour (Onshore UAE)",
        "1 year",
        "UAE Federal Labour Law (Federal Decree-Law No. 33 of 2021) Article 54(6) — 1 year from due date (DIFC Employment Law No. 2 of 2019 Art 10 is 6 months); verify which regime governs",
    ),
    (
        re.compile(r"^(?!.*\bdifc\b).*\blabour\b", re.I | re.S),
        "Labour (Onshore UAE)",
        "1 year",
        "UAE Federal Labour Law (Federal Decree-Law No. 33 of 2021) Article 54(6) — 1 year from due date (DIFC Employment Law No. 2 of 2019 Art 10 is 6 months); verify which regime governs",
    ),
    (
        re.compile(r"\b(employ\w*|labour|labor|termination|gratuity|dismissal)\b", re.I),
        "Employment (DIFC)",
        "6 months",
        "DIFC Employment Law No. 2 of 2019 Article 10 — 6 months from Termination Date (onshore UAE Federal Decree-Law No. 33 of 2021 Art 54(6) is 1 year); verify which regime governs",
    ),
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
    "DIFC general default 6 years (employment is 6 months under DIFC Employment Law Art 10; appeals 21 days under RDC 44.10; onshore UAE differs: labour 1 year, appeal 30 days, civil 15 years Art 473); verify which regime governs",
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
    "Hexagon Holdings v DIFC); DIFC employment = 6 months (Employment Law No. 2 of 2019 Art 10); "
    "DIFC appeal = 21 days (RDC 44.10). Onshore UAE: civil 15y (Art 473), commercial 5y, "
    "tort 3y (Art 298), labour 1y (FDL 33/2021 Art 54(6)), appeal 30d (FDL 42/2022). "
    "Verify the applicable regime."
)


def _parse_date(text):
    if not text:
        return None
    for pat, fmt in _DATE_PATTERNS:
        m = pat.search(text)
        if m:
            try:
                return datetime.strptime(m.group(0), fmt).replace(tzinfo=timezone.utc)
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
                return datetime(y, month, d, tzinfo=timezone.utc)
        except (ValueError, AttributeError):
            return None
    return None


def _add_years(dt, years):
    target_year = dt.year + years
    try:
        return dt.replace(year=target_year)
    except ValueError:
        return dt.replace(year=target_year, day=28)


def _add_months(dt, months):
    total_months = dt.month - 1 + months
    target_year = dt.year + total_months // 12
    target_month = total_months % 12 + 1
    max_day = calendar.monthrange(target_year, target_month)[1]
    return dt.replace(year=target_year, month=target_month, day=min(dt.day, max_day))


def _compute_deadline(start, period):
    parts = period.split()
    qty = int(parts[0])
    unit = parts[1].lower() if len(parts) > 1 else "years"
    if unit.startswith("year"):
        return _add_years(start, qty)
    if unit.startswith("month"):
        return _add_months(start, qty)
    if unit.startswith("day"):
        return start + timedelta(days=qty)
    return _add_years(start, qty)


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
    if start is not None:
        if start.tzinfo is None:
            start = start.replace(tzinfo=timezone.utc)
        deadline = _compute_deadline(start, period)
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
