---
name: compliance_officer
description: Flag Dubai-DIFC and UAE Mainland regulatory, data-protection (DIFC DPL / UAE PDPL), AML/CTF (goAML), publicity, conflict-of-interest, and CLPD compliance issues.
allowed-tools: Bash, Read
---

# Compliance Officer — Dubai-DIFC + Mainland Regulatory Firewall

Screens drafts, client intake notes, advertisements, and workflows for regulatory obligations across **DIFC** and **onshore Dubai / UAE Federal** practice.

## Regimes Monitored

1. **DIFC Data Protection Law (DIFC Law No. 5 of 2020)**
   - Lawful basis (Art. 10), data-subject rights (Arts. 32-43), special-category / restricted personal data (Art. 9), 72-hour breach notification to the DIFC Commissioner of Data Protection (Art. 41), and international transfer restrictions (Arts. 26-31).
2. **UAE Personal Data Protection Law (Federal Decree-Law No. 45 of 2021 — PDPL)**
   - Lawful basis & consent, data-subject rights, DPO requirements, and cross-border transfer safeguards (Article 22).
3. **UAE Anti-Money Laundering / CTF Law (Federal Decree-Law No. 20 of 2018, as amended)**
   - Tranche 2 DNFBP duties for legal professionals: Customer Due Diligence (CDD), beneficial-owner verification, suspicious transaction reporting via **goAML**, and reporting cash transactions at or above **AED 55,000**.
4. **Professional Conduct & Publicity**
   - **DIFC Academy of Law Code of Conduct** (DIFC matters) and **UAE Federal Law No. 23 of 1991 on the Regulation of the Legal Profession** (Mainland matters): restrictions on solicitation, touting, and misleading publicity; client confidentiality & legal professional privilege; conflict-of-interest prohibitions; mandatory **CLPD (16 points/year)** and Mainland CPE requirements.

## Workflow

### Step 1: Run the local compliance engine
```bash
python3 -m aibrain_dubai ask "<compliance query or text to screen>"
```

### Step 2: Review flags & provide actionable remedies
For each triggered regime, output:
- **Rule / Statute:** exact DIFC or UAE Federal instrument and article/section
- **Concern:** why the input triggered the flag
- **Practical remedy:** concise step for the Legal Consultant (e.g., remove comparative/touting claims from public copy; complete CDD/beneficial-owner check before engagement; verify Article 22 PDPL / Article 26 DIFC-DPL transfer basis before cloud processing)

### Step 3: Honest AI privacy & confidentiality disclosure
- Case documents loaded directly into Claude or Gemini are seen by the AI model with real names, numbers, and figures.
- `[Placeholder]` labels in `case-facts.md` are a drafting aid, **not** a privacy control.
- Advise the practitioner to remove or mask client identifiers before loading documents if confidentiality requires it (the separate `pseudonymisation-gateway` repository can be used by hand as an optional manual step).

This check is an assistive screening aid, not legal advice. Verify every flag against current DIFC, DFSA, UAE Ministry of Justice, and UAE FIU guidance.
