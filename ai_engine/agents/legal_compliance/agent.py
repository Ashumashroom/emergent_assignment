from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from mcp_servers.web_research.tools import lookup_regulatory_requirements


class LegalComplianceAgent(BaseBizIntelAgent):
    name = "legal_compliance"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        by_region: dict[str, Any] = {}

        for region in regions:
            by_region[region] = lookup_regulatory_requirements(
                region=region,
                industry=state["target_industry"],
            )

        prompt = (
            f"Review licensing, zoning, and compliance hurdles for "
            f"'{state['business_idea']}' ({state['target_industry']}):\n{by_region}"
        )
        summary = getattr(self.llm.invoke(prompt), "content", "")

        return {
            "evidence": [
                {"agent": self.name, "source": "web_research_mcp", "data": by_region}
            ],
            "agent_outputs": {
                self.name: {"summary": summary, "by_region": by_region}
            },
        }


def run_legal_agent(state: BizIntelState) -> dict[str, Any]:
    return LegalComplianceAgent().execute(state)