from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from intelligence.profit_estimation.estimator import estimate_location_profitability


class FinancialAnalysisAgent(BaseBizIntelAgent):
    name = "financial_analysis"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        regions = state["target_regions"] or ["Default Metro"]
        estimates = {}

        for region in regions:
            real_estate_info = (
                state.get("agent_outputs", {})
                .get("real_estate", {})
                .get("by_region", {})
                .get(region, {})
            )
            monthly_rent = float(real_estate_info.get("avg_monthly_rent", 2500.0))
            est_monthly_revenue = float(
                real_estate_info.get("est_monthly_revenue", 18000.0)
            )
            monthly_opex = float(real_estate_info.get("est_monthly_opex", 6500.0))

            estimates[region] = estimate_location_profitability(
                budget=state["budget"],
                monthly_rent=monthly_rent,
                monthly_opex=monthly_opex,
                est_monthly_revenue=est_monthly_revenue,
            )

        return {
            "evidence": [
                {
                    "agent": self.name,
                    "source": "profit_estimation_engine",
                    "data": estimates,
                }
            ],
            "agent_outputs": {
                self.name: {"by_region": estimates},
            },
        }


def run_financial_agent(state: BizIntelState) -> dict[str, Any]:
    return FinancialAnalysisAgent().execute(state)