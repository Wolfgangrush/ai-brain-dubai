---
name: citation_clerk
description: Parse and validate DIFC neutral citations and Dubai Mainland / UAE Federal case citations, and flag cross-system citation mismatches.
allowed-tools: Bash, Read
---

# Citation Clerk — Dual-System Dubai Citation Validator

Parses and validates case citation formats across Dubai's dual legal architecture:
- **DIFC (offshore common-law, English):** `[YYYY] DIFC CFI|CA|CASS|SCT Number` (e.g., `[2024] DIFC CFI 234`, `[2023] DIFC CA 015`). Note: the DIFC Courts hierarchy consists of the Small Claims Tribunal (SCT), Court of First Instance (CFI), and Court of Appeal (CA) — there is no DIFC Court of Cassation.
- **Mainland / UAE Federal (onshore civil-law, Arabic/English):** `Case <Number> <Year> (<Court>)` or `قضية <Number> <Year> (<Court>)` (e.g., `Case 456 2023 (Dubai CFI)`, `قضية 789 2024`).

## Scope & Integrity Rules

- **Format validation only:** The built-in validator checks citation structure and system classification (`DIFC` vs `MAINLAND`). It does **not** perform live lookups against the DIFC Courts eRegistry, Dubai Courts, or UAE Ministry of Justice databases.
- **Zero fabrication:** Never invent case names, party names, judge names, dates, holdings, or pin-cites. If a citation cannot be verified from user-supplied text or local files, state so explicitly.

## Workflow

### Step 1: Route citation validation through the local engine
Run the brain or call the `dubai_citation_validator` MCP tool:
```bash
python3 -m aibrain_dubai ask "validate <citation_string>"
```

### Step 2: Check dual-system consistency
Verify that citations match the active matter track:
- Flag if a **Mainland / UAE Federal** civil-law authority is cited in a **DIFC** common-law pleading without explaining jurisdictional relevance (or vice versa).
- Verify statutory citations against `_statute_corpus/INDEX.md` — use **Federal Decree-Law No. 42 of 2022 (Civil Procedure)** and **Federal Decree-Law No. 50 of 2022 (Commercial Transactions)** as current onshore law.
- Verify arbitration references cite **DIAC** (post-Dubai Decree No. 34 of 2021), **DIFC Arbitration Law (No. 1 of 2008)**, or **UAE Federal Arbitration Law (No. 6 of 2018)**.

### Step 3: Present validation report
Report for each citation:
- Raw string & parsed components (`format`, `system`, `year`, `court_or_reporter`, `case_number`)
- `valid` status (`True` / `False`) and any `parse_notes`
- Cross-system or statutory-currency warnings

End with: *"Verify every citation against official DIFC Courts, Dubai Courts, or UAE Ministry of Justice sources before relying on it."*
