from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from mcp_servers.demographics.tools import fetch_region_demographics


class DemographicAnalysisAgent(BaseBizIntelAgent):
    name = "demographic_analysis"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        by_region: dict[str, Any] = {}

        for region in regions:
            by_region[region] = fetch_region_demographics(
                region=region,
                industry=state["target_industry"],
            )

        prompt = (
            f"Assess target customer fit for '{state['business_idea']}' given "
            f"these regional demographics:\n{by_region}\n"
            "Identify strongest purchasing-power and foot-traffic markets."
        )
        summary = getattr(self.llm.invoke(prompt), "content", "")

        return {
            "evidence": [
                {"agent": self.name, "source": "demographics_mcp", "data": by_region}
            ],
            "agent_outputs": {
                self.name: {"summary": summary, "by_region": by_region}
            },
        }


def run_demographic_agent(state: BizIntelState) -> dict[str, Any]:
    return DemographicAnalysisAgent().execute(state)