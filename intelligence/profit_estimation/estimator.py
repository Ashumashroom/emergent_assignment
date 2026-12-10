def estimate_location_profitability(
    budget: float,
    monthly_rent: float,
    monthly_opex: float,
    est_monthly_revenue: float,
) -> dict[str, float | bool]:
    total_monthly_cost = monthly_rent + monthly_opex
    net_monthly_profit = est_monthly_revenue - total_monthly_cost
    annual_net_profit = net_monthly_profit * 12.0
    payback_months = (
        round(budget / net_monthly_profit, 1) if net_monthly_profit > 0 else -1.0
    )
    within_budget = budget >= (total_monthly_cost * 6.0)

    return {
        "monthly_rent": round(monthly_rent, 2),
        "monthly_opex": round(monthly_opex, 2),
        "total_monthly_cost": round(total_monthly_cost, 2),
        "est_monthly_revenue": round(est_monthly_revenue, 2),
        "net_monthly_profit": round(net_monthly_profit, 2),
        "annual_net_profit": round(annual_net_profit, 2),
        "payback_months": payback_months,
        "six_month_runway_covered": within_budget,
    }