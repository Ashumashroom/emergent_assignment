from typing import Any
from integrations.economic_data.client import WorldBankClient
from integrations.google_maps.client import GooglePlacesClient


class ExternalApiCollector:
    def __init__(self) -> None:
        self.places_client = GooglePlacesClient()
        self.world_bank_client = WorldBankClient()

    def collect_competitors(self, region: str, industry: str) -> list[dict[str, Any]]:
        return self.places_client.search_competitors(query=f"{industry} in {region}")

    def collect_macro_indicators(self, country_code: str = "IN") -> dict[str, Any]:
        # NY.GDP.PCAP.CD = GDP per capita (current US$), SP.POP.TOTL = Total population
        gdp_per_capita = self.world_bank_client.get_latest_indicator(
            country_code, "NY.GDP.PCAP.CD"
        )
        population = self.world_bank_client.get_latest_indicator(
            country_code, "SP.POP.TOTL"
        )
        return {
            "gdp_per_capita": gdp_per_capita,
            "population": population,
        }