from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from intelligence.risk_assessment.assessor import assess_regional_risks


class RiskAnalysisAgent(BaseBizIntelAgent):
    name = "risk_analysis"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        outputs = state.get("agent_outputs", {})

        risk_by_region = assess_regional_risks(
            regions=regions,
            financials=outputs.get("financial_analysis", {}).get("by_region", {}),
            competitors=outputs.get("competitor_analysis", {}).get("by_region", {}),
            legal=outputs.get("legal_compliance", {}).get("by_region", {}),
        )

        return {
            "evidence": [
                {"agent": self.name, "source": "risk_engine", "data": risk_by_region}
            ],
            "agent_outputs": {
                self.name: {"by_region": risk_by_region}
            },
        }


def run_risk_agent(state: BizIntelState) -> dict[str, Any]:
    return RiskAnalysisAgent().execute(state)