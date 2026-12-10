from typing import Annotated, Any, TypedDict
import operator


def merge_dicts(left: dict[str, Any], right: dict[str, Any]) -> dict[str, Any]:
    merged = dict(left or {})
    merged.update(right or {})
    return merged


class BizIntelState(TypedDict):
    research_id: str
    business_idea: str
    target_industry: str
    budget: float
    target_regions: list[str]

    # Evidence & structured outputs collected by agents/tools
    evidence: Annotated[list[dict[str, Any]], operator.add]
    agent_outputs: Annotated[dict[str, Any], merge_dicts]

    # Deterministic decision engine outputs
    location_scores: Annotated[dict[str, Any], merge_dicts]
    final_recommendation: dict[str, Any]

    # Control / quality loop
    errors: Annotated[list[str], operator.add]
    needs_refinement: bool
    iteration: int