from typing import Any
from ai_engine.evaluation.fact_checker import verify_evidence_coverage
from ai_engine.orchestrator.routing import BizIntelState

CORE_AGENTS = [
    "market_research",
    "competitor_analysis",
    "demographic_analysis",
    "real_estate",
    "legal_compliance",
    "financial_analysis",
    "risk_analysis",
]


def evaluate_workflow_state(state: BizIntelState) -> dict[str, Any]:
    check = verify_evidence_coverage(state.get("evidence", []), CORE_AGENTS)
    needs_refinement = (not check["is_complete"]) and (state.get("iteration", 0) < 1)

    return {
        "evaluation": check,
        "needs_refinement": needs_refinement,
        "iteration": state.get("iteration", 0) + 1,
    }