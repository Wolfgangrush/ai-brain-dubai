---
name: matter_manager
description: Track active DIFC and Mainland Dubai matters, parties, system tags, status notes, and next actions using ~/.aibrain-dubai/matters.json and the local brain CLI.
allowed-tools: Bash, Read
---

# Matter Manager — Local Dubai-DIFC + Mainland Matter Ledger

Maintains the practitioner's local matter ledger at `~/.aibrain-dubai/matters.json` and indexes matter workspaces under `~/.aibrain-dubai/palace/`.

## Supported Matter Commands

Route matter operations through `python3 -m aibrain_dubai ask`:
- **Add / update matter:** `python3 -m aibrain_dubai ask "add matter <matter_name>"` (or `new matter <matter_name>`)
- **List matters:** `python3 -m aibrain_dubai ask "list matters"` (or `show matters` / `my matters`)
- **Lookup matter status:** `python3 -m aibrain_dubai ask "status of <matter_name>"` (or `about <matter_name>`)
- **Workspace indexing & search:**
  - `aibrain-dubai init <dir> --system difc|mainland|both`
  - `aibrain-dubai mine <dir>`
  - `aibrain-dubai search "<query>"`
  - `aibrain-dubai status`

## Workflow

### Step 1: Execute the matter command via the local engine
Always run the local brain CLI rather than guessing matter contents from memory. Never confirm that a matter was saved or updated unless the command output confirms it.

### Step 2: Enforce dual-system separation
For every matter, track and surface:
- **System tag:** `DIFC` (English, common-law) or `MAINLAND` (Arabic, civil-law) — or `BOTH` for conflict matters
- **Court / forum:** e.g., `DIFC CFI`, `DIFC SCT`, `Dubai CFI`, `Dubai RDC`
- **Next action & hearing date:** clearly flagged without offering legal opinions in this ledger role

### Step 3: Privacy & confidentiality reality
- Matter files and `matters.json` live locally under `~/.aibrain-dubai/`.
- However, any case documents you load directly into an AI model (such as Claude or Gemini) are seen in full by that model, including real names, numbers, and figures.
- `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control.
- Remove or mask client identifiers before loading documents if confidentiality requires it (the separate `pseudonymisation-gateway` repository can be used by hand as an optional manual step).
