from typing import Any
from ai_engine.agents.base import BaseBizIntelAgent
from ai_engine.orchestrator.routing import BizIntelState
from mcp_servers.market_data.tools import fetch_market_overview


class MarketResearchAgent(BaseBizIntelAgent):
    name = "market_research"

    def execute(self, state: BizIntelState) -> dict[str, Any]:
        market_data = fetch_market_overview(
            industry=state["target_industry"],
            regions=state["target_regions"],
        )
        prompt = (
            f"Analyze market demand for '{state['business_idea']}' in industry "
            f"'{state['target_industry']}' across regions {state['target_regions']}.\n"
            f"Empirical market data: {market_data}\n"
            "Summarize growth drivers, demand signals, and key caveats concisely."
        )
        response = self.llm.invoke(prompt)
        summary = getattr(response, "content", str(response))

        return {
            "evidence": [
                {
                    "agent": self.name,
                    "source": "market_data_mcp",
                    "data": market_data,
                }
            ],
            "agent_outputs": {
                self.name: {
                    "summary": summary,
                    "metrics": market_data,
                }
            },
        }


def run_market_agent(state: BizIntelState) -> dict[str, Any]:
    return MarketResearchAgent().execute(state)