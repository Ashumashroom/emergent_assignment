from typing import Any


def assess_regional_risks(
    regions: list[str],
    financials: dict[str, Any],
    competitors: dict[str, Any],
    legal: dict[str, Any],
) -> dict[str, Any]:
    results: dict[str, Any] = {}

    for region in regions:
        fin = financials.get(region, {})
        comp = competitors.get(region, {})
        leg = legal.get(region, {})

        runway_risk = 20.0 if fin.get("six_month_runway_covered") else 75.0
        comp_risk = min(100.0, float(comp.get("competitor_count", 5)) * 6.0)
        reg_risk = float(leg.get("regulatory_complexity_score", 40.0))

        composite_risk = round(
            0.45 * runway_risk + 0.30 * comp_risk + 0.25 * reg_risk, 2
        )
        risk_tier = (
            "LOW" if composite_risk < 35 else "MEDIUM" if composite_risk < 65 else "HIGH"
        )

        results[region] = {
            "composite_risk_score": composite_risk,
            "risk_tier": risk_tier,
            "factors": {
                "runway_risk": runway_risk,
                "competition_risk": comp_risk,
                "regulatory_risk": reg_risk,
            },
        }
    return results