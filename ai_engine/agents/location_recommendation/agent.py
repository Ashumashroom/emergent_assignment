from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from intelligence.location_scoring.scorer import score_and_rank_locations


class LocationRecommendationAgent(BaseBizIntelAgent):
    name = "location_recommendation"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        financials = (
            state.get("agent_outputs", {})
            .get("financial_analysis", {})
            .get("by_region", {})
        )
        competitors = (
            state.get("agent_outputs", {})
            .get("competitor_analysis", {})
            .get("by_region", {})
        )
        demographics = (
            state.get("agent_outputs", {})
            .get("demographic_analysis", {})
            .get("by_region", {})
        )

        ranked = score_and_rank_locations(
            regions=regions,
            financials=financials,
            competitors=competitors,
            demographics=demographics,
        )

        prompt = (
            f"Business idea: {state['business_idea']} ({state['target_industry']}), "
            f"Budget: ${state['budget']:,.2f}.\n"
            f"Ranked locations from deterministic scoring engine: {ranked}\n"
            "Write a concise executive rationale explaining why the #1 location wins "
            "and what trade-offs exist for the runner-up."
        )
        response = self.llm.invoke(prompt)
        rationale = getattr(response, "content", str(response))

        recommendation = {
            "ranked_locations": ranked,
            "best_location": ranked[0] if ranked else None,
            "rationale": rationale,
        }

        return {
            "location_scores": {"ranked": ranked},
            "final_recommendation": recommendation,
        }


def run_recommendation_agent(state: BizIntelState) -> dict[str, Any]:
    return LocationRecommendationAgent().execute(state)