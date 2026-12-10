from typing import Any
from ai_engine.orchestrator.graph import build_bizintel_graph
from ai_engine.orchestrator.routing import BizIntelState


class BizIntelWorkflow:
    def __init__(self) -> None:
        self._graph = build_bizintel_graph()

    def run(self, payload: dict[str, Any]) -> BizIntelState:
        initial_state: BizIntelState = {
            "research_id": str(payload["research_id"]),
            "business_idea": payload["business_idea"],
            "target_industry": payload["target_industry"],
            "budget": float(payload["budget"]),
            "target_regions": list(payload.get("target_regions") or []),
            "evidence": [],
            "agent_outputs": {},
            "location_scores": {},
            "final_recommendation": {},
            "errors": [],
            "needs_refinement": False,
            "iteration": 0,
        }
        return self._graph.invoke(initial_state)