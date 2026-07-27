"""Matter agent — DIFC/Dubai matters store (pure stdlib JSON).

Stores matters at ``~/.ailawfirm_dubai/matters.json`` and exposes a tiny
command surface:

  - ``add matter <name>`` / ``new matter <name>``  -> upsert {name, note, updated(UTC ISO)}
  - ``list matters`` / ``show matters`` / ``my matters``  -> list names
  - ``status of <x>`` / ``about <x>`` / ``matter <x>``   -> lookup

Never raises on a corrupt or missing file; ``handle()`` always returns a dict
that includes the key ``"agent": "matter_agent"``.
"""

import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

AGENT = "matter_agent"
STATUS = "ok"

# Module-level, mandated by spec — referenced by tests via monkeypatch.
_STORE_PATH = Path(os.path.expanduser("~/.ailawfirm_dubai/matters.json"))

_ADD_RE = re.compile(r"^(?:add|new)\s+matter\s+(.+?)\s*$", re.I)
_LIST_RE = re.compile(r"^(?:list|show|my)\s+matters\s*$", re.I)
_STATUS_RE = re.compile(r"^(?:status|about|matter)\s+(?:of\s+)?(.+?)\s*$", re.I)


def _now_iso():
    return datetime.now(timezone.utc).isoformat()


def _load():
    try:
        path = _STORE_PATH  # resolved at call time so monkeypatch works
        if not path.exists():
            return {}
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError, json.JSONDecodeError):
        return {}


def _save(data):
    try:
        path = _STORE_PATH
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, sort_keys=True)
        return True
    except OSError:
        return False


def handle(payload):
    """Dispatch a matter command; always returns a dict keyed by ``agent``."""
    text = (payload or "").strip() if isinstance(payload, str) else ""
    base = {"agent": AGENT, "status": STATUS}

    m = _ADD_RE.match(text)
    if m:
        store = _load()
        name = m.group(1).strip()
        existing = store.get(name) if isinstance(store.get(name), dict) else {}
        entry = {
            "name": name,
            "note": existing.get("note", ""),
            "updated": _now_iso(),
        }
        store[name] = entry
        _save(store)
        return {**base, "action": "added", "matter": entry}

    m = _LIST_RE.match(text)
    if m:
        store = _load()
        names = sorted(store.keys())
        return {**base, "action": "list", "matters": names}

    m = _STATUS_RE.match(text)
    if m:
        store = _load()
        name = m.group(1).strip()
        matter = store.get(name)
        if not isinstance(matter, dict):
            return {**base, "action": "lookup", "matter_name": name, "matter": None}
        return {**base, "action": "lookup", "matter_name": name, "matter": matter}

    return {**base, "action": "noop", "message": "Unrecognised matter command"}


if __name__ == "__main__":  # pragma: no cover
    import json as _json
    import sys

    print(_json.dumps(handle(sys.argv[1] if len(sys.argv) > 1 else ""), indent=2, default=str))
