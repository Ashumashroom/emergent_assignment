 # mcp_servers/market_data/server.py
from mcp_servers.base.server import create_mcp_server
from mcp_servers.market_data.tools import fetch_market_overview

mcp = create_mcp_server("bizintel-market-data")


@mcp.tool()
def market_overview(industry: str, regions: list[str]) -> dict:
    """Return industry growth and demand indicators across target regions."""
    return fetch_market_overview(industry=industry, regions=regions)


if __name__ == "__main__":
    mcp.run()