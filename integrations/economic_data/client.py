from typing import Any
import httpx


class WorldBankClient:
    BASE_URL = "https://api.worldbank.org/v2"

    def __init__(self, timeout: float = 15.0) -> None:
        self.timeout = timeout

    def get_latest_indicator(
        self,
        country_code: str,
        indicator_code: str,
    ) -> dict[str, Any]:
        url = f"{self.BASE_URL}/country/{country_code}/indicator/{indicator_code}"
        params = {"format": "json", "per_page": 10}

        with httpx.Client(timeout=self.timeout) as client:
            resp = client.get(url, params=params)
            resp.raise_for_status()
            payload = resp.json()

        if not isinstance(payload, list) or len(payload) < 2:
            return {"country": country_code, "indicator": indicator_code, "value": None}

        for entry in payload[1] or []:
            if entry.get("value") is not None:
                return {
                    "country": country_code,
                    "indicator": indicator_code,
                    "year": entry.get("date"),
                    "value": entry.get("value"),
                }

        return {"country": country_code, "indicator": indicator_code, "value": None}