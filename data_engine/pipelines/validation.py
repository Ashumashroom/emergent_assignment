# data_engine/pipelines/validation.py
from data_engine.schemas.common import NormalizedSignal


def validate_signal(signal: NormalizedSignal) -> tuple[bool, list[str]]:
    issues: list[str] = []
    if not signal.region.strip():
        issues.append("Missing region identifier.")
    if signal.category == "competitors":
        count = signal.metrics.get("competitor_count", 0)
        if not isinstance(count, int) or count < 0:
            issues.append("Invalid competitor_count.")
    return (len(issues) == 0, issues)