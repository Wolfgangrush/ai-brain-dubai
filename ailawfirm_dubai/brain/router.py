"""
Brain router — dispatches an intent to the matching agent.

v0.1: import-and-call pattern. v0.2+: dynamic agent registry.

After the local agent returns, ``think()`` calls the specialist-prompt layer
to layer an AI-backed answer on top of the structured engine result when a
host LLM is reachable. The structured result stays as authoritative grounding;
the AI answer is purely additive and is silently dropped on any failure
(offline-safe).

PROVENANCE: structural (no domain claims here).
"""

import importlib
from ailawfirm_dubai.brain.intents import Intent, AGENT_FOR_INTENT


def route(intent: Intent, payload: str) -> dict:
    """Dispatch an intent to the matching agent's handle() function."""
    agent_module_name = AGENT_FOR_INTENT.get(intent, "matter_agent")
    full_module = f"ailawfirm_dubai.agents.{agent_module_name}"
    try:
        mod = importlib.import_module(full_module)
        handler = getattr(mod, "handle", None)
        if handler is None:
            return {
                "ok": False,
                "intent": intent.value,
                "agent": agent_module_name,
                "error": f"agent module {full_module} has no handle() function",
            }
        result = handler(payload)
        return {
            "ok": True,
            "intent": intent.value,
            "agent": agent_module_name,
            "result": result,
        }
    except ImportError as e:
        return {
            "ok": False,
            "intent": intent.value,
            "agent": agent_module_name,
            "error": f"agent module import failed: {e}",
        }


def think(text: str) -> dict:
    """Convenience: classify + route in one call, then layer AI answer."""
    from ailawfirm_dubai.brain.classifier import classify
    from ailawfirm_dubai.brain import specialists

    intent = classify(text)
    response = route(intent, text)

    # AI-backed answer — additive only. Failures fall through silently; the
    # structured engine result stays authoritative.
    try:
        grounding = response.get("result") if isinstance(response, dict) else None
        if grounding is None:
            grounding = {}
        ai_answer = specialists.answer(intent.value, text, grounding)
        if ai_answer and isinstance(response, dict):
            response["answer"] = ai_answer
    except Exception:
        # Specialist layer must never break the structured response.
        pass

    return response
