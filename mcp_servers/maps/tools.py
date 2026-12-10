from typing import Any


def search_nearby_competitors(
    region: str,
    industry: str,
    radius_km: float = 5.0,
) -> dict[str, Any]:
    # Hook integrations/google_maps or integrations/mapbox here
    return {
        "region": region,
        "industry": industry,
        "radius_km": radius_km,
        "competitor_count": 7,
        "avg_rating": 4.2,
        "top_competitors": [f"{region} {industry.title()} Hub"],
    }