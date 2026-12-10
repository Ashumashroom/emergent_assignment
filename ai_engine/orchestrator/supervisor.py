from typing import Literal
from ai_engine.orchestrator.routing import BizIntelState


def route_after_parallel_research(
    state: BizIntelState,
) -> Literal["financial_analysis", "location_recommendation"]:
    """Proceed to financial modeling once core research branches finish."""
    if state.get("budget", 0) > 0:
        return "financial_analysis"
    return "location_recommendation"


def route_after_recommendation(
    state: BizIntelState,
) -> Literal["market_research", "__end__"]:
    """Allow at most one refinement pass if critical data was missing."""
    if state.get("needs_refinement") and state.get("iteration", 0) < 1:
        return "market_research"
    return "__end__"