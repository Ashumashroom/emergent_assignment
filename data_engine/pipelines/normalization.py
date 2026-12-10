# data_engine/pipelines/normalization.py
from typing import Any
from data_engine.schemas.common import NormalizedSignal


def normalize_competitor_signal(
    region: str,
    raw_places: list[dict[str, Any]],
) -> NormalizedSignal:
    ratings = [p["rating"] for p in raw_places if isinstance(p.get("rating"), (int, float))]
    avg_rating = round(sum(ratings) / len(ratings), 2) if ratings else 0.0

    return NormalizedSignal(
        region=region,
        source="google_places_v1",
        category="competitors",
        metrics={
            "competitor_count": len(raw_places),
            "avg_rating": avg_rating,
            "top_competitors": [p.get("name", "") for p in raw_places[:5]],
        },
        confidence=0.9 if raw_places else 0.4,
    )