---
name: drafting_assistant
description: Classify and structure legal drafting requests across DIFC Courts (RDC) and Dubai Mainland (UAE Federal civil-law) tracks, pairing drafts with /draft-with-docx.
allowed-tools: Bash, Read, Write, Edit
---

# Drafting Assistant — Dual-System Dubai Legal Drafting

Structures and outlines legal instruments and pleadings across **DIFC** (common-law, English, Rules of the DIFC Courts) and **Dubai Mainland / UAE Federal** (civil-law, Arabic/bilingual, Federal Decree-Law No. 42 of 2022). Note: pre-bundled drafting templates (`_drafting_data/`) are not shipped in this repository; drafts are built from statutory digests in `_statute_corpus/`, RDC/procedural requirements, and the practitioner's matter facts.

## Supported Document Tracks

- **DIFC Track (RDC-based, English):** Claim Form (RDC Part 7/8), Particulars of Claim, Defence / Counterclaim, Reply, Application Notice, Witness Statement, Skeleton Argument, Contracts & Opinions (DIFC Contract Law No. 6 of 2004, Employment Law No. 2 of 2019, Companies Law No. 5 of 2018).
- **Mainland Track (Civil-Law, Arabic):** Statement of Claim, Defence, Hearings Memorandum (`مذكرة الجلسة`), Opposition (`المعارضة`), Expert (`Khabir`) Request, Execution Filing, Contracts (UAE Civil Code, Commercial Code Federal Decree-Law No. 50 of 2022, Labour Law Federal Decree-Law No. 33 of 2021).
- **Arbitration Clauses:** Reference **DIAC** (DIAC Rules 2022, following Dubai Decree No. 34 of 2021), **DIFC Arbitration Law (No. 1 of 2008)**, or **UAE Federal Arbitration Law (No. 6 of 2018)**.

## Workflow

### Step 1: Lock the legal system
Confirm whether the instrument is governed by **DIFC** or **MAINLAND** law before drafting. Never blend common-law and civil-law doctrines silently.

### Step 2: Route through the local drafting classifier
```bash
python3 -m aibrain_dubai ask "<drafting request>"
```
Inspect relevant statute summaries in `_statute_corpus/` (24 digests: 15 DIFC + 9 Mainland) for the required statutory limbs.

### Step 3: Draft & pair with .docx
1. Do **not** fabricate case citations, dates, amounts, or party details. Mark missing facts clearly (e.g., `[VERIFY: ...]`).
2. Pair every `.md` draft with a `.docx` file in the same `drafts/` directory per `/draft-with-docx`.

### Step 4: Privacy & verification disclosure
- Case documents loaded directly into an AI model (such as Claude or Gemini) are seen by the model with real names, numbers, and figures.
- `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control.
- Remove or mask client identifiers before loading documents if confidentiality requires it (the separate `pseudonymisation-gateway` repository can be used by hand as an optional manual step).

End with: *"AI can be wrong — every draft, statutory limb, and citation must be independently verified by a qualified practitioner before filing or sending."*
