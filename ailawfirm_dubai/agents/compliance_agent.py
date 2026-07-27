"""
compliance_agent — Dubai-DIFC dual-system compliance firewall (v0.1).

Detects compliance keywords and returns structured flags for:
- DIFC Data Protection Law (No. 5 of 2020) — GDPR-aligned
- UAE Federal DPP (Decree-Law No. 45 of 2021)
- UAE AML (Decree-Law No. 20 of 2018) — goAML mandatory
- CLPD — 16 points/year mandatory
- Publicity/solicitation restrictions
- Conflict of interest + confidentiality rules

PROVENANCE: CITED:13-difc-data-protection-law.md, 14-uae-personal-data-protection-law.md,
24-anti-money-laundering-aml-uae.md, 10-bar-rule-publicity-solicitation.md,
26-mandatory-cpe-clpd-requirements.md.
"""

from ailawfirm_dubai.core.ontology import DubaiBarRule


def handle(payload: str) -> dict:
    p = payload.lower()
    flags = []

    if any(k in p for k in ["dpl", "difc data", "data subject", "dp law"]):
        flags.append(
            {
                "rule": "DIFC Data Protection Law (No. 5 of 2020) — GDPR-aligned",
                "research_ref": "13-difc-data-protection-law.md",
                "concern": "DIFC personal data processing requires a GDPR-aligned lawful basis, data-subject rights, controller/ processor registration, and 72-hour breach notification to the DIFC Commissioner of Data Protection.",
            }
        )

    if any(
        k in p
        for k in [
            "uae dpp",
            "federal data",
            "uae personal data",
            "federal personal data",
            "uae federal",
            "pdpl",
            "federal decree",
        ]
    ):
        flags.append(
            {
                "rule": "UAE Federal Decree-Law No. 45 of 2021 — Personal Data Protection",
                "research_ref": "14-uae-personal-data-protection-law.md",
                "concern": "UAE-wide personal-data handling requires explicit consent (with limited exceptions), cross-border transfer safeguards, and appointment of a Data Protection Officer where statutory thresholds are met.",
            }
        )

    if any(k in p for k in ["goaml", "aml", "money laundering", "kyc"]):
        flags.append(
            {
                "rule": "UAE Federal AML Law + goAML mandatory reporting",
                "research_ref": "24-anti-money-laundering-aml-uae.md",
                "concern": "Suspicious transactions and cash movements above the AED 55,000 threshold must be reported via the goAML portal; Customer Due Diligence (CDD) and beneficial-owner verification are mandatory before engagement.",
            }
        )

    if any(k in p for k in ["clpd", "license renewal", "cpe"]):
        flags.append(
            {
                "rule": DubaiBarRule.CLPD_REQUIREMENT.value,
                "research_ref": "26-mandatory-cpe-clpd-requirements.md",
                "concern": "Practitioners must accrue 16 CLPD (Continuing Legal Professional Development) credit hours per licensing year to remain eligible for Dubai legal-license renewal.",
            }
        )

    if any(k in p for k in ["publicity", "solicit", "advertis", "touting"]):
        flags.append(
            {
                "rule": DubaiBarRule.PUBLICITY_RESTRICTION.value,
                "research_ref": "10-bar-rule-publicity-solicitation.md",
                "concern": "Active solicitation, touting, or self-advertising for legal work is prohibited under the Dubai Bar Rules and may trigger disciplinary sanction by the Ruler's Court.",
            }
        )

    if any(k in p for k in ["conflict of interest", "conflicting"]):
        flags.append(
            {
                "rule": DubaiBarRule.CONFLICT_OF_INTEREST.value,
                "research_ref": "11-bar-rule-conflict-of-interest.md",
                "concern": "Concurrent or successive representation presenting a material conflict of interest is prohibited absent fully informed written consent from every affected client.",
            }
        )

    if any(k in p for k in ["confidential", "privilege"]):
        flags.append(
            {
                "rule": DubaiBarRule.CONFIDENTIALITY.value,
                "research_ref": "12-bar-rule-confidentiality.md",
                "concern": "All client communications and confidential information disclosed during the engagement are protected by legal professional privilege and must not be revealed without consent or lawful compulsion.",
            }
        )

    return {
        "agent": "compliance_agent",
        "status": "Dubai dual-system compliance firewall (DIFC DPL No.5/2020 · UAE PDPL 45/2021 · AML/goAML)",
        "flags": flags,
    }
