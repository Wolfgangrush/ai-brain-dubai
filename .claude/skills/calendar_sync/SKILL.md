---
name: calendar_sync
description: Generate Asia/Dubai (UTC+4) ICS calendar events and check statutory/procedural deadlines across DIFC Courts and Dubai Mainland Courts.
allowed-tools: Bash, Read
---

# Calendar Sync — Dubai-DIFC + Mainland Hearings & Deadlines

Manages court hearings, filing deadlines, limitation checks, and consultations for **DIFC** (English, common-law) and **Dubai Mainland** (Arabic, civil-law) matters. All calendar output is locked to timezone **`Asia/Dubai` (UTC+4, no DST)**.

## Key Reference Deadlines (Verify Against Official Rules)

- **DIFC Court of Appeal:** 21 days for appellant's notice (RDC Part 44, RDC 44.10)
- **Mainland Civil Appeal:** 30 days (UAE Federal Decree-Law No. 42 of 2022 on Civil Procedure)
- **DIFC Employment Claim:** 6 months from Termination Date (DIFC Employment Law No. 2 of 2019, Art. 10)
- **Mainland Labour Claim:** 1 year from due date (UAE Federal Labour Law, Federal Decree-Law No. 33 of 2021, Art. 54(6))
- **Limitation benchmarks:**
  - DIFC contract / tort: 6 years (DIFC Contract Law No. 6 of 2004; deeds 12 years)
  - Mainland civil: 15 years (UAE Civil Code, Art. 473); commercial: 5 years (Federal Decree-Law No. 50 of 2022, Art. 94); tort: 3 years (UAE Civil Code, Art. 298)

## Workflow

### Step 1: Parse event details & check ambiguity
Extract from the practitioner's request:
- Event type (hearing, filing deadline, consultation, reminder)
- Legal system (`DIFC` or `MAINLAND`) and court/venue (e.g., `DIFC CFI Courtroom 3`, `Dubai CFI`, `RDC`)
- Start date and ISO 8601 time (`YYYY-MM-DDTHH:MM:SS` in `Asia/Dubai`), plus optional end time
- Matter reference (`matter_id`, e.g., `MAT-2026-014`)

If the date, time, venue, or system is ambiguous, ask for clarification before creating a calendar entry. Never invent hearing dates.

### Step 2: Route through the local engine / MCP tool
For deadline computation or calendar queries, run:
```bash
python3 -m aibrain_dubai ask "<the user's deadline or calendar request, verbatim>"
```
To generate an `.ics` payload, invoke the `dubai_calendar_sync` MCP tool (or `aibrain_dubai.mcp_tools.calendar_sync.dubai_calendar_sync`) with:
- **Lock-screen-safe `summary`:** Use matter codes or generic descriptors (e.g., `Hearing — DIFC CFI — MAT-2026-014`) rather than sensitive client names.
- **`start_time` / `end_time`:** ISO 8601 strings in `Asia/Dubai` (if `end_time` is omitted, confirm intended duration—note that `dubai_calendar_sync` currently defaults `end_time` to `start_time` unless explicitly provided).

### Step 3: Save and confirm
If writing an `.ics` file, save under `~/.aibrain-dubai/calendars/` and display the event summary, `Asia/Dubai` (UTC+4) time, venue, and matter ID.

End with: *"AI can be wrong — always verify court dates, limitation periods, and procedural deadlines against official court notices and current rules before relying on them."*
