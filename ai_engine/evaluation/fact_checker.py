from typing import Any


def verify_evidence_coverage(
    evidence: list[dict[str, Any]],
    required_agents: list[str],
) -> dict[str, Any]:
    present_agents = {item.get("agent") for item in (evidence or []) if item.get("agent")}
    missing = [agent for agent in required_agents if agent not in present_agents]
    coverage_ratio = (
        round((len(required_agents) - len(missing)) / len(required_agents), 2)
        if required_agents
        else 1.0
    )
    return {
        "present_agents": sorted(present_agents),
        "missing_agents": missing,
        "coverage_ratio": coverage_ratio,
        "is_complete": len(missing) == 0,
    }