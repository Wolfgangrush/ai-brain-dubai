"""Tests for retrospective session memory (F-02, F-08)."""

from __future__ import annotations

import json
import os

from aibrain_dubai.brain import memory


def test_log_interaction_sanitizes_query_and_summary(tmp_path, monkeypatch):
    mem_dir = tmp_path / "memory"
    sessions_file = mem_dir / "sessions.jsonl"
    monkeypatch.setattr(memory, "MEMORY_DIR", mem_dir)
    monkeypatch.setattr(memory, "SESSIONS_FILE", sessions_file)

    memory.log_interaction(
        "Draft for my client John Smith, Emirates ID 784-1990-1234567-1",
        {
            "intent": "drafting_need",
            "agent": "drafting_agent",
            "ok": True,
            "result": {"extracted": "Mr. John Smith"},
        },
    )

    assert sessions_file.exists()
    raw_text = sessions_file.read_text(encoding="utf-8")
    records = [json.loads(line) for line in raw_text.splitlines() if line.strip()]
    assert len(records) == 1
    assert "John Smith" not in raw_text
    assert "784-1990-1234567-1" not in raw_text
    assert "[PERSON_" in records[0]["query"]
    assert "[EMIRATES_ID_" in records[0]["query"]
    assert "[PERSON_" in records[0]["summary"]


def test_log_interaction_enforces_0600_permissions(tmp_path, monkeypatch):
    mem_dir = tmp_path / "memory"
    mem_dir.mkdir(parents=True, exist_ok=True)
    sessions_file = mem_dir / "sessions.jsonl"
    sessions_file.write_text("", encoding="utf-8")
    if os.name == "posix":
        os.chmod(sessions_file, 0o644)

    monkeypatch.setattr(memory, "MEMORY_DIR", mem_dir)
    monkeypatch.setattr(memory, "SESSIONS_FILE", sessions_file)

    memory.log_interaction(
        "general limitation question", {"intent": "deadline_check", "agent": "deadline_agent"}
    )

    if os.name == "posix":
        assert (os.stat(sessions_file).st_mode & 0o777) == 0o600


def test_load_recent_count_and_recap(tmp_path, monkeypatch):
    mem_dir = tmp_path / "memory"
    sessions_file = mem_dir / "sessions.jsonl"
    monkeypatch.setattr(memory, "MEMORY_DIR", mem_dir)
    monkeypatch.setattr(memory, "SESSIONS_FILE", sessions_file)

    memory.log_interaction(
        "first query",
        {"intent": "court_query", "agent": "court_agent", "result": {"summary": "DIFC CFI"}},
    )
    memory.log_interaction(
        "second query",
        {
            "intent": "deadline_check",
            "agent": "deadline_agent",
            "result": {"category": "Appeal (DIFC)"},
        },
    )

    assert memory.count() == 2
    recent = memory.load_recent(5)
    assert len(recent) == 2
    text = memory.recap(2)
    assert "court_query -> court_agent" in text
    assert "deadline_check -> deadline_agent" in text
