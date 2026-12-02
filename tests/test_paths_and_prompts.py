"""Tests for canonical ~/.aibrain-dubai/ paths (F-08) and DIFC court prompts (F-09)."""

from __future__ import annotations

from aibrain_dubai import split_mega_files
from aibrain_dubai.agents import matter_agent, system_switch_agent
from aibrain_dubai.brain import memory, specialists


def test_canonical_aibrain_dubai_paths():
    assert ".aibrain-dubai" in str(matter_agent._STORE_PATH)
    assert ".aibrain_dubai" not in str(matter_agent._STORE_PATH)

    assert ".aibrain-dubai" in str(split_mega_files._KNOWN_NAMES_PATH)
    assert ".brain" not in str(split_mega_files._KNOWN_NAMES_PATH)

    assert ".aibrain-dubai" in str(memory.MEMORY_DIR)
    assert ".aibrain-dubai" in str(memory.SESSIONS_FILE)


def test_matter_agent_roundtrip(tmp_path, monkeypatch):
    store = tmp_path / "matters.json"
    monkeypatch.setattr(matter_agent, "_STORE_PATH", store)

    added = matter_agent.handle("add matter DIFC-2026-001")
    assert added["action"] == "added"

    listed = matter_agent.handle("list matters")
    assert listed["matters"] == ["DIFC-2026-001"]

    lookup = matter_agent.handle("status of DIFC-2026-001")
    assert lookup["matter"]["name"] == "DIFC-2026-001"


def test_no_difc_cassation_in_prompts_or_system_switch():
    assert "DIFC Cassation" not in specialists._CITATION_LOOKUP_PROMPT
    assert "Cassation" not in specialists._COURT_QUERY_PROMPT.split("Mainland")[0]
    assert "Cassation" not in specialists._CALENDAR_QUERY_PROMPT.split("Mainland")[0]

    switched = system_switch_agent.handle("switch to DIFC")
    assert switched["system"] == "DIFC"
    assert "Cassation" not in switched["courts"]
