from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from mcp_servers.financial.tools import estimate_commercial_lease_and_unit_economics


class RealEstateAgent(BaseBizIntelAgent):
    name = "real_estate"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        by_region: dict[str, Any] = {}

        for region in regions:
            by_region[region] = estimate_commercial_lease_and_unit_economics(
                region=region,
                industry=state["target_industry"],
                budget=state["budget"],
            )

        return {
            "evidence": [
                {"agent": self.name, "source": "financial_mcp", "data": by_region}
            ],
            "agent_outputs": {
                self.name: {"by_region": by_region}
            },
        }


def run_real_estate_agent(state: BizIntelState) -> dict[str, Any]:
    return RealEstateAgent().execute(state)