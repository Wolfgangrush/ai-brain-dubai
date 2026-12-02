---
name: transparency_gate
description: Pre-egress and pre-filing transparency gate. Verifies AI model privacy disclosures, statutory currency, citation grounding, dual-system separation, and human-verification caveats before output is relied upon or sent.
allowed-tools: Bash, Read
---

# Transparency Gate — Pre-Filing & Pre-Egress Verification Check

Runs a final quality, privacy, and provenance gate before any AI-assisted draft, note, or analysis is relied upon or shared externally.

## Gate Checks

### 1. Privacy & Data-Egress Truthfulness
- State plainly whether the workflow used a **local model** (Ollama, if configured in `~/.aibrain-dubai/config.json`) or a **cloud AI model** (such as Claude, Gemini, OpenAI, DeepSeek, GLM, or MiniMax).
- Confirm the practitioner understands that **case documents loaded directly into Claude or Gemini are seen by that model**, including real names, numbers, and figures.
- Confirm that any `[Placeholder]` labels in `case-facts.md` are treated strictly as a drafting aid, **not** a privacy control.
- Remind the practitioner to remove or mask client identifiers before loading documents if confidentiality requires it (the separate `pseudonymisation-gateway` repository can be used by hand as an optional manual step).
- If reviewing `brain/llm.py` egress, check `~/.aibrain-dubai/audit/pseudonymisation-*.log` for any unresolved `residue_count > 0` entries.

### 2. Statutory Currency & Citation Grounding
- Confirm current UAE statutes are cited per `_statute_corpus/INDEX.md`:
  - Civil Procedure must cite **Federal Decree-Law No. 42 of 2022**.
  - Commercial Transactions must cite **Federal Decree-Law No. 50 of 2022**.
  - Arbitration references must cite **DIAC** (Dubai Decree No. 34 of 2021), **DIFC Arbitration Law No. 1 of 2008**, or **Federal Law No. 6 of 2018**.
- Confirm all case citations were checked with `dubai_citation_validator` / `python3 -m aibrain_dubai ask "validate ..."` and that **no** case name, holding, or pin-cite was fabricated.

### 3. Dual-System Separation & Verification Caveat
- Confirm the output explicitly states whether **DIFC** (offshore common-law, English) or **Dubai Mainland** (onshore civil-law, Arabic) applies.
- Confirm the output includes the mandatory practitioner caution: *"AI can be wrong — independently verify all legal claims, citations, deadlines, and procedural steps before filing or advising a client."*

## Output Format

Report **`GATE: PASS`** or **`GATE: HOLD`** with one line per check and any items requiring practitioner verification or redaction before release.
