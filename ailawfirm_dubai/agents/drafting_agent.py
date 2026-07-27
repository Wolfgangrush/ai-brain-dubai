"""Drafting agent — DIFC Courts (RDC) router.

Routes a drafting request to the correct DIFC Courts (Rules of the DIFC
Courts, "RDC") document type and points the caller at ``draft-with-docx``.
Foreign-law concepts (e.g. originating claim forms / writs from other
jurisdictions) deliberately fall through to the default.
"""

import re

AGENT = "drafting_agent"
STATUS = "ok"

# (regex, doc_type) — first match wins.
_RULES = [
    (
        re.compile(r"\b(claim\s*form|rdc\s*part\s*7|rdc\s*part\s*8|part\s*7|part\s*8)\b", re.I),
        "Claim Form (RDC Part 7/8)",
    ),
    (
        re.compile(r"\bparticulars\s*of\s*claim\b", re.I),
        "Particulars of Claim",
    ),
    (
        re.compile(r"\b(defence|counterclaim)\b", re.I),
        "Defence / Counterclaim",
    ),
    (
        re.compile(r"\breply\b", re.I),
        "Reply",
    ),
    (
        re.compile(r"\b(application\s*notice|jurisdiction)\b", re.I),
        "Application Notice",
    ),
    (
        re.compile(r"\bwitness\s*statement\b", re.I),
        "Witness Statement",
    ),
    (
        re.compile(r"\bskeleton\s*argument\b", re.I),
        "Skeleton Argument",
    ),
]

DEFAULT_DOC_TYPE = "General statement of case (confirm doc type)"

NEXT_STEP = (
    "Invoke draft-with-docx with the case folder; "
    "confirm the current DIFC Courts Rules (RDC) and Practice Directions."
)

NOTE = (
    "DIFC Courts (RDC) routing only. Confirm the doc-type against the current "
    "DIFC Courts Rules (RDC) and Practice Directions before issuing."
)

SUGGESTED_SKILL = "draft-with-docx"


def handle(payload):
    """Return the RDC doc_type routing and the draft-with-docx next step."""
    text = payload if isinstance(payload, str) else ""
    doc_type = DEFAULT_DOC_TYPE
    for rx, name in _RULES:
        if rx.search(text):
            doc_type = name
            break
    return {
        "agent": AGENT,
        "status": STATUS,
        "doc_type": doc_type,
        "suggested_skill": SUGGESTED_SKILL,
        "next_step": NEXT_STEP,
        "note": NOTE,
    }


if __name__ == "__main__":  # pragma: no cover
    import json
    import sys

    print(json.dumps(handle(sys.argv[1] if len(sys.argv) > 1 else ""), indent=2))
