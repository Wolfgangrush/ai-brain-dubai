---
name: audit_clerk
description: Inspect and maintain the local compliance and session audit trail for Dubai-DIFC and Mainland practice. Reviews pseudonymisation egress logs (~/.aibrain-dubai/audit/) and retrospective session history (~/.aibrain-dubai/memory/sessions.jsonl).
allowed-tools: Bash, Read, Glob
---

# Audit Clerk — Dubai-DIFC + Mainland Compliance Audit Trail

Maintains and inspects the firm's local audit trail across **DIFC** (offshore common-law, English) and **Dubai Mainland / UAE Federal** (onshore civil-law, Arabic) matters.

## Local Audit Sources

- **Session history:** `~/.aibrain-dubai/memory/sessions.jsonl` (readable via `python3 -m aibrain_dubai recap`)
- **LLM egress audit logs:** `~/.aibrain-dubai/audit/pseudonymisation-YYYY-MM.log` (JSONL records with UTC timestamp, model, `base_url_host`, `masked_counts`, `residue_count`, `residue_hashes`, and `residue_lengths` — raw residue names are not written to these logs)
- **Practice configuration:** `~/.aibrain-dubai/config.json`

## Workflow

### Step 1: Determine audit scope
Identify whether the Legal Consultant is asking to:
1. Review recent brain interactions (`python3 -m aibrain_dubai recap -n 10`)
2. Inspect cloud/local LLM egress logs under `~/.aibrain-dubai/audit/`
3. Verify matter-level compliance records (system tag `DIFC` vs `MAINLAND`, verification notes, or cross-border disclosure checks)

### Step 2: Inspect local logs (read-only by default)
```bash
python3 -m aibrain_dubai recap -n 10
ls -la ~/.aibrain-dubai/audit/ 2>/dev/null || echo "No audit directory yet"
tail -n 20 ~/.aibrain-dubai/audit/pseudonymisation-*.log 2>/dev/null || true
```
Never invent timestamps, log entries, or compliance clearances that are not present in the files.

### Step 3: Report findings & data-handling posture
Summarise:
- **System context:** `DIFC`, `MAINLAND`, or `BOTH`
- **Sessions & egress records found:** counts, timestamps, models/hosts contacted, and any nonzero `residue_count` entries
- **Privacy & cross-border reminder:**
  - Case documents loaded directly into an AI model (such as Claude or Gemini) are seen in full by that model, including real names, numbers, and figures.
  - `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control.
  - If confidentiality requires it, remove or mask client identifiers before loading documents (you may use `pseudonymisation-gateway` by hand as an optional manual step).
  - Under **UAE PDPL (Federal Decree-Law No. 45 of 2021, Article 22)** and **DIFC Data Protection Law (DIFC Law No. 5 of 2020, Articles 26-31)**, cross-border transfer obligations remain the practitioner's responsibility.

End with: *"AI can be wrong — always verify audit records and compliance obligations before relying on them."*
