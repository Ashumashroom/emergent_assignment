from langgraph.graph import END, START, StateGraph

from ai_engine.agents.competitor_analysis.agent import run_competitor_agent
from ai_engine.agents.demographic_analysis.agent import run_demographic_agent
from ai_engine.agents.financial_analysis.agent import run_financial_agent
from ai_engine.agents.legal_compliance.agent import run_legal_agent
from ai_engine.agents.location_recommendation.agent import run_recommendation_agent
from ai_engine.agents.market_research.agent import run_market_agent
from ai_engine.agents.real_estate.agent import run_real_estate_agent
from ai_engine.agents.risk_analysis.agent import run_risk_agent
from ai_engine.orchestrator.routing import BizIntelState
from ai_engine.orchestrator.supervisor import (
    route_after_parallel_research,
    route_after_recommendation,
)


def build_bizintel_graph():
    builder = StateGraph(BizIntelState)

    # Register specialized agent nodes
    builder.add_node("market_research", run_market_agent)
    builder.add_node("competitor_analysis", run_competitor_agent)
    builder.add_node("demographic_analysis", run_demographic_agent)
    builder.add_node("real_estate", run_real_estate_agent)
    builder.add_node("legal_compliance", run_legal_agent)
    builder.add_node("financial_analysis", run_financial_agent)
    builder.add_node("risk_analysis", run_risk_agent)
    builder.add_node("location_recommendation", run_recommendation_agent)

    # Fan-out core discovery & site-context agents in parallel from START
    parallel_entry_nodes = [
        "market_research",
        "competitor_analysis",
        "demographic_analysis",
        "real_estate",
        "legal_compliance",
    ]
    for node in parallel_entry_nodes:
        builder.add_edge(START, node)
        builder.add_edge(node, "financial_analysis")

    # Conditional routing after research/financials
    builder.add_conditional_edges(
        "financial_analysis",
        route_after_parallel_research,
        {
            "financial_analysis": "risk_analysis",
            "location_recommendation": "location_recommendation",
        },
    )
    builder.add_edge("risk_analysis", "location_recommendation")

    builder.add_conditional_edges(
        "location_recommendation",
        route_after_recommendation,
        {
            "market_research": "market_research",
            "__end__": END,
        },
    )

    return builder.compile()