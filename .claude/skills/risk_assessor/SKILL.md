---
name: risk_assessor
description: Assess litigation, jurisdictional-conflict, limitation/time-bar, procedural, and regulatory compliance risks across DIFC and Dubai Mainland matters.
allowed-tools: Bash, Read
---

# Risk Assessor — Dual-System Dubai Litigation & Regulatory Risk Review

Evaluates procedural, statutory, jurisdictional, and compliance risks for **DIFC** and **Dubai Mainland / UAE Federal** matters.

## Risk Dimensions Assessed

1. **Jurisdictional & Forum Conflict Risk**
   - Potential overlap between **DIFC Courts** and **Dubai Mainland Courts** under **Dubai Decree No. 19 of 2016** / **Dubai Decree No. 29 of 2024** (see `_statute_corpus/conflicts_decree_19_29.md`).
   - Arbitration-clause validity: verify reference to **DIAC** (DIAC Rules 2022), **DIFC Arbitration Law (No. 1 of 2008)**, or **UAE Federal Arbitration Law (No. 6 of 2018)**; flag any legacy/abolished arbitration-centre references (arbitrations transferred to DIAC under Dubai Decree No. 34 of 2021).
2. **Limitation & Appeal Time-Bar Risk**
   - DIFC appeal: **21 days** (RDC 44.10) vs Mainland civil appeal: **30 days** (Federal Decree-Law No. 42 of 2022).
   - DIFC employment: **6 months** (DIFC Employment Law No. 2 of 2019, Art. 10) vs Mainland labour: **1 year** (Federal Decree-Law No. 33 of 2021, Art. 54(6)).
   - DIFC contract/tort: **6 years** vs Mainland commercial **5 years** (Federal Decree-Law No. 50 of 2022, Art. 94), civil **15 years** (Civil Code Art. 473), tort **3 years** (Art. 298).
3. **Procedural & Language Risk**
   - DIFC proceedings run in English under the RDC; Mainland proceedings run in Arabic under Federal Decree-Law No. 42 of 2022 and require certified legal Arabic translations of exhibits/pleadings.
4. **Regulatory, AML & Cross-Border Data Risk**
   - Tranche 2 **goAML** / AML-CTF duties (Federal Decree-Law No. 20 of 2018, AED 55,000 cash threshold).
   - **UAE PDPL (Federal Decree-Law No. 45 of 2021, Art. 22)** and **DIFC Data Protection Law (No. 5 of 2020, Arts. 26-31)** cross-border transfer exposure when case documents are loaded into cloud AI models (Claude or Gemini), which see real names, numbers, and figures unless removed or masked beforehand.

## Workflow

### Step 1: Gather grounding from local engine & statute corpus
Run `python3 -m aibrain_dubai ask "<risk or deadline/court/compliance query>"` and check relevant files in `_statute_corpus/`.

### Step 2: Produce structured risk matrix
For each identified risk, list:
- **Dimension & Severity:** `HIGH` / `MEDIUM` / `LOW`
- **Governing Law / Rule:** exact DIFC or UAE Federal statute/rule
- **Exposure:** concrete consequence (e.g., time-bar, stay/jurisdictional challenge, untranslated exhibit rejection, regulatory breach)
- **Mitigation:** specific verification or protective step

End with: *"AI can be wrong — this risk assessment is an assistive checklist only and must be verified by qualified UAE/DIFC counsel."*
