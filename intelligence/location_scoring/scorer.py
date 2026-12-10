from typing import Any


def score_and_rank_locations(
    regions: list[str],
    financials: dict[str, Any],
    competitors: dict[str, Any],
    demographics: dict[str, Any],
) -> list[dict[str, Any]]:
    scored: list[dict[str, Any]] = []

    for region in regions:
        fin = financials.get(region, {})
        comp = competitors.get(region, {})
        demo = demographics.get(region, {})

        monthly_profit = float(fin.get("net_monthly_profit", 0.0))
        competitor_count = int(comp.get("competitor_count", 10))
        target_pop_index = float(demo.get("target_affinity_score", 50.0))

        # Normalized component scores (0-100 scale)
        profit_score = max(0.0, min(100.0, 50.0 + (monthly_profit / 500.0)))
        competition_score = max(0.0, min(100.0, 100.0 - (competitor_count * 3.0)))
        demographic_score = max(0.0, min(100.0, target_pop_index))

        total_score = round(
            0.45 * profit_score
            + 0.30 * demographic_score
            + 0.25 * competition_score,
            2,
        )

        scored.append(
            {
                "region": region,
                "total_score": total_score,
                "profit_score": round(profit_score, 2),
                "demographic_score": round(demographic_score, 2),
                "competition_score": round(competition_score, 2),
                "net_monthly_profit": monthly_profit,
            }
        )

    scored.sort(key=lambda item: item["total_score"], reverse=True)
    for idx, item in enumerate(scored, start=1):
        item["rank"] = idx
    return scored