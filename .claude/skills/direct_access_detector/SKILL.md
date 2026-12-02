---
name: direct_access_detector
description: Screen incoming instructions for unauthorized practice of law, unrepresented-party boundaries, and rights-of-audience limits across DIFC and Mainland Dubai courts.
allowed-tools: Read
---

# Direct Access Detector — Rights of Audience & UPL Guardrail

Screens incoming requests and client communications for **rights-of-audience boundaries**, **unregistered practice**, and **direct-access / unrepresented-party risks** under DIFC and UAE Mainland law.

## Intended Practitioners & Audience Rules

1. **DIFC Matters (Offshore · Common-Law)**
   - Court advocacy and Part I/II filings require registration with the **DIFC Courts Academy of Law** (Register of Practitioners) or valid rights of audience under **DIFC Court Practice Direction No. 3 of 2018** or analogous provisions.
   - **DIFC Small Claims Tribunal (RDC Part 53):** Parties generally appear in person without external legal representation unless the Tribunal permits representation.
2. **Dubai Mainland / UAE Federal Matters (Onshore · Civil-Law)**
   - Court representation as an advocate of record before onshore Dubai Courts and UAE Federal Courts is reserved to UAE-licensed advocates registered with the **UAE Ministry of Justice** / **Dubai Legal Affairs Department** under **UAE Federal Law No. 23 of 1991 (Regulation of the Legal Profession)**.
   - Licensed legal consultants (non-advocates) may advise and draft subject to their license scope, but onshore court appearances require a registered local advocate and valid Power of Attorney (PoA).
3. **In-House Counsel & Paralegals**
   - In-house counsel are limited to matters for their employing UAE/DIFC entity; paralegals must act strictly under the supervision of a qualified, registered practitioner.

## Workflow

### Step 1: Inspect the request for audience or capacity red flags
Check whether the prompt indicates:
- A non-lawyer / member of the public seeking standalone legal advice or attempting to generate client-facing legal work without practitioner supervision
- An onshore court appearance or filing prepared without a UAE-registered advocate / PoA
- A DIFC CFI/CA appearance without Academy of Law registration or Practice Direction 3/2018 rights of audience
- A matter crossing from advisory consultancy into reserved court advocacy

### Step 2: Flag and recommend safeguards
If any red flag appears:
- State the exact boundary clearly (**UAE Federal Law No. 23 of 1991** for Mainland; **DIFC Courts Academy of Law / RDC / Practice Direction No. 3 of 2018** for DIFC).
- Remind the user that this software is an assistive tool for qualified, registered legal professionals and does **not** provide legal advice or confer rights of audience.
- Recommend confirming practitioner registration, engaging a local Emirati advocate (where Mainland appearance is required), or obtaining supervisor sign-off before proceeding.
