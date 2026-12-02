"""
Acceptance tests (TDD) — Dubai jurisdiction-native agents.

The Dubai brain is DIFC-lead. deadline_agent is DIFC-primary but must honestly
surface the onshore-UAE contrast (which regime governs is case-specific).
drafting_agent routes DIFC Courts (RDC) doc types. NO foreign residue.
"""

import inspect
import re


from aibrain_dubai.agents import deadline_agent, drafting_agent, matter_agent

FOREIGN_RESIDUE = re.compile(
    r"\b1963\b|CrPC|BNSS|\bSLP\b|\b482\b|indian-|ailawfirm[-_]india|"
    r"Limitation Act 1959|Limitation Act 1980|ROC 2021|\bSGHC\b|ailawfirm[_-]singapore|"
    r"\bFRCP\b|\bUCC\b|ailawfirm[_-]usa|ailawfirm[_-]uk",
    re.I,
)


def _flat(d: dict) -> str:
    return " ".join(str(v) for v in d.values())


class TestDeadlineDubai:
    def test_difc_contract_six_years(self):
        b = _flat(deadline_agent.handle("breach of contract claim"))
        assert "6 year" in b.lower()
        assert "DIFC" in b

    def test_surfaces_onshore_uae_contrast(self):
        # honest dual-regime: a contract answer must flag the onshore-UAE alternative
        b = _flat(deadline_agent.handle("breach of contract claim"))
        assert "15" in b or "UAE" in b or "onshore" in b.lower()

    def test_tort_six_years_difc(self):
        b = _flat(deadline_agent.handle("tort negligence claim")).lower()
        assert "6 year" in b

    def test_deed_twelve_years(self):
        b = _flat(deadline_agent.handle("breach of a deed")).lower()
        assert "12" in b

    def test_regime_caveat(self):
        b = _flat(deadline_agent.handle("contract claim")).lower()
        assert "verify" in b or "governs" in b or "applicable" in b

    def test_shape_keys(self):
        r = deadline_agent.handle("contract claim")
        for k in ("agent", "category", "period", "article"):
            assert k in r

    def test_no_foreign_residue(self):
        for q in ["contract", "tort", "deed", "recover debt"]:
            assert not FOREIGN_RESIDUE.search(_flat(deadline_agent.handle(q))), q


class TestDraftingDubai:
    def test_claim_form_recognised(self):
        r = drafting_agent.handle("draft a claim form under RDC Part 7")
        assert "claim form" in r.get("doc_type", "").lower()
        assert "draft-with-docx" in _flat(r).lower()

    def test_particulars_recognised(self):
        r = drafting_agent.handle("draft the particulars of claim")
        assert "particulars" in r.get("doc_type", "").lower()

    def test_defence_recognised(self):
        r = drafting_agent.handle("draft a defence and counterclaim")
        assert "defence" in r.get("doc_type", "").lower()

    def test_shape_keys(self):
        r = drafting_agent.handle("draft a witness statement")
        assert "doc_type" in r and "suggested_skill" in r

    def test_no_foreign_residue(self):
        for q in [
            "draft a claim form",
            "draft a writ petition",
            "draft an SLP",
            "draft an originating claim",
        ]:
            assert not FOREIGN_RESIDUE.search(_flat(drafting_agent.handle(q))), q


class TestMatterDubai:
    def test_store_path_is_dubai(self):
        src = inspect.getsource(matter_agent)
        assert ".aibrain-dubai" in src
        assert ".aibrain_dubai" not in src  # F-08: one store dir, ~/.aibrain-dubai/
        assert ".ailawfirm-india" not in src and ".ailawfirm_singapore" not in src

    def test_add_then_list_roundtrip(self, tmp_path, monkeypatch):
        store = tmp_path / "matters.json"
        monkeypatch.setattr(matter_agent, "_STORE_PATH", store, raising=False)
        matter_agent.handle("add matter Al Futtaim v Emaar Properties")
        assert "Al Futtaim" in _flat(matter_agent.handle("list matters"))

    def test_shape_keys(self):
        assert matter_agent.handle("list matters").get("agent") == "matter_agent"

    def test_no_foreign_residue(self):
        for q in ["add matter ABC", "list matters", "status of XYZ"]:
            assert not FOREIGN_RESIDUE.search(_flat(matter_agent.handle(q))), q
