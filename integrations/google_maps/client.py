import os
from typing import Any
import httpx


class GooglePlacesClient:
    SEARCH_TEXT_URL = "https://places.googleapis.com/v1/places:searchText"

    def __init__(self, api_key: str | None = None, timeout: float = 15.0) -> None:
        self.api_key = api_key or os.getenv("GOOGLE_MAPS_API_KEY", "")
        self.timeout = timeout

    def search_competitors(
        self,
        query: str,
        max_results: int = 10,
    ) -> list[dict[str, Any]]:
        if not self.api_key:
            return []

        headers = {
            "Content-Type": "application/json",
            "X-Goog-Api-Key": self.api_key,
            "X-Goog-FieldMask": (
                "places.id,places.displayName,places.formattedAddress,"
                "places.rating,places.userRatingCount,places.businessStatus"
            ),
        }
        payload = {
            "textQuery": query,
            "maxResultCount": max_results,
        }

        with httpx.Client(timeout=self.timeout) as client:
            resp = client.post(self.SEARCH_TEXT_URL, headers=headers, json=payload)
            resp.raise_for_status()
            data = resp.json()

        places = []
        for item in data.get("places", []):
            places.append(
                {
                    "place_id": item.get("id"),
                    "name": (item.get("displayName") or {}).get("text", ""),
                    "address": item.get("formattedAddress", ""),
                    "rating": item.get("rating"),
                    "user_rating_count": item.get("userRatingCount", 0),
                    "business_status": item.get("businessStatus", "UNKNOWN"),
                }
            )
        return places