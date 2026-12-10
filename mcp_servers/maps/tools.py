
from typing import Any
from data_engine.collectors.api_collector import ExternalApiCollector
from data_engine.pipelines.normalization import normalize_competitor_signal
from data_engine.pipelines.validation import validate_signal


def search_nearby_competitors(
    region: str,
    industry: str,
    radius_km: float = 5.0,
) -> dict[str, Any]:
    collector = ExternalApiCollector()
    raw_places = collector.collect_competitors(region=region, industry=industry)

    if raw_places:
        signal = normalize_competitor_signal(region=region, raw_places=raw_places)
        is_valid, issues = validate_signal(signal)
        if is_valid:
            return {
                "region": region,
                "industry": industry,
                "radius_km": radius_km,
                "data_mode": "live_api",
                **signal.metrics,
            }

    return {
        "region": region,
        "industry": industry,
        "radius_km": radius_km,
        "data_mode": "fallback_estimate",
        "competitor_count": 6,
        "avg_rating": 4.1,
        "top_competitors": [],
    }