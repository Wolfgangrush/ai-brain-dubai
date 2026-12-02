"""Tests for deadline_agent date arithmetic, leap years, and UAE/DIFC limitation rules."""

from __future__ import annotations

from datetime import datetime, timezone

from aibrain_dubai.agents.deadline_agent import _add_years, handle


def test_date_arithmetic_no_typeerror_across_formats():
    for query in (
        "contract breach on 12-01-2020",
        "contract breach on 12/01/2020",
        "contract breach on 2020-01-12",
        "contract breach on 12 January 2020",
        "contract breach on Jan 12 2020",
    ):
        r = handle(query)
        assert r["agent"] == "deadline_agent"
        assert r["start_date"] == "2020-01-12"
        assert r["deadline"] == "2026-01-12"
        assert isinstance(r["days_remaining"], int)


def test_leap_year_calendar_anniversary():
    r_contract = handle("contract breach on 2020-01-12")
    assert r_contract["deadline"] == "2026-01-12"

    r_deed = handle("deed claim on 2020-01-12")
    assert r_deed["period"] == "12 years"
    assert r_deed["deadline"] == "2032-01-12"

    r_leap_day = handle("contract breach on 2020-02-29")
    assert r_leap_day["start_date"] == "2020-02-29"
    assert r_leap_day["deadline"] == "2026-02-28"

    assert _add_years(datetime(2020, 2, 29, tzinfo=timezone.utc), 4) == datetime(
        2024, 2, 29, tzinfo=timezone.utc
    )


def test_difc_employment_six_months():
    r = handle("DIFC employment termination on 2026-01-15")
    assert r["category"] == "Employment (DIFC)"
    assert r["period"] == "6 months"
    assert "2019" in r["article"] and "10" in r["article"]
    assert r["start_date"] == "2026-01-15"
    assert r["deadline"] == "2026-07-15"


def test_difc_employment_month_end_clamping():
    r = handle("employment dismissal on 2025-08-31")
    assert r["period"] == "6 months"
    assert r["deadline"] == "2026-02-28"


def test_onshore_labour_one_year():
    r = handle("onshore UAE labour claim on 2025-03-01")
    assert r["category"] == "Labour (Onshore UAE)"
    assert r["period"] == "1 year"
    assert "33 of 2021" in r["article"]
    assert r["deadline"] == "2026-03-01"

    assert handle("labour claim")["period"] == "1 year"
    assert handle("mainland employment claim")["period"] == "1 year"


def test_difc_appeal_twenty_one_days():
    r = handle("limitation for DIFC appeal filed 12 Jan 2026")
    assert r["category"] == "Appeal (DIFC)"
    assert r["period"] == "21 days"
    assert "44" in r["article"]
    assert r["start_date"] == "2026-01-12"
    assert r["deadline"] == "2026-02-02"


def test_onshore_appeal_thirty_days():
    r = handle("onshore Dubai Court appeal judgment 2026-03-01")
    assert r["category"] == "Appeal (Onshore UAE)"
    assert r["period"] == "30 days"
    assert "42 of 2022" in r["article"]
    assert r["start_date"] == "2026-03-01"
    assert r["deadline"] == "2026-03-31"


def test_no_date_leaves_date_fields_none():
    r = handle("tort negligence")
    assert r["period"] == "6 years"
    assert r["start_date"] is None
    assert r["deadline"] is None
    assert r["days_remaining"] is None
