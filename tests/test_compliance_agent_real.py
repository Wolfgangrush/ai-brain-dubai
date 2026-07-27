"""
Acceptance tests (TDD) — Dubai compliance_agent full (drop the v0.2 soft-stub).

The detection is already real; this locks (a) no 'lands v0.2+' placeholder note,
(b) every returned flag carries a 'concern' field (parity with the other editions),
(c) the real DIFC/UAE/AML detections still fire.
"""

from ailawfirm_dubai.agents import compliance_agent


def test_difc_dpl_flag_with_concern():
    r = compliance_agent.handle("DIFC data protection law — data subject request")
    assert r["flags"], "DIFC DPL query must raise a flag"
    assert all("concern" in f for f in r["flags"]), "every flag must carry a concern"


def test_uae_federal_pdpl_flag():
    r = compliance_agent.handle("UAE federal personal data protection")
    assert any("45 of 2021" in str(f) or "Federal" in str(f) for f in r["flags"])


def test_aml_flag():
    r = compliance_agent.handle("goAML money laundering KYC")
    assert any("AML" in str(f) for f in r["flags"])


def test_no_v2_placeholder_note():
    out = str(compliance_agent.handle("DIFC data protection")).lower()
    assert "v0.2" not in out and "lands v0.2" not in out and "stub" not in out


def test_agent_key_and_flags_shape():
    r = compliance_agent.handle("confidentiality privilege")
    assert r.get("agent") == "compliance_agent"
    assert isinstance(r.get("flags"), list)
