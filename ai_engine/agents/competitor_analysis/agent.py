from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from mcp_servers.maps.tools import search_nearby_competitors


class CompetitorAnalysisAgent(BaseBizIntelAgent):
    name = "competitor_analysis"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        by_region: dict[str, Any] = {}

        for region in regions:
            comp_data = search_nearby_competitors(
                region=region,
                industry=state["target_industry"],
                radius_km=5.0,
            )
            by_region[region] = comp_data

        prompt = (
            f"Evaluate competitive saturation for '{state['business_idea']}' "
            f"({state['target_industry']}) across regions:\n{by_region}\n"
            "Highlight saturation risk and differentiation opportunities."
        )
        summary = getattr(self.llm.invoke(prompt), "content", "")

        return {
            "evidence": [
                {"agent": self.name, "source": "maps_mcp", "data": by_region}
            ],
            "agent_outputs": {
                self.name: {"summary": summary, "by_region": by_region}
            },
        }


def run_competitor_agent(state: BizIntelState) -> dict[str, Any]:
    return CompetitorAnalysisAgent().execute(state)