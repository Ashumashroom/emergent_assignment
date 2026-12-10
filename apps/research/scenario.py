from decimal import Decimal
from rest_framework import serializers
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

class ScenarioInput(serializers.Serializer):
    business_idea = serializers.CharField(max_length=2000)
    target_industry = serializers.CharField(max_length=120)
    budget = serializers.DecimalField(max_digits=12, decimal_places=2, min_value=Decimal("0.01"))
    currency = serializers.ChoiceField(choices=["INR", "USD", "EUR", "GBP"])
    target_regions = serializers.ListField(child=serializers.CharField(max_length=200), min_length=1, max_length=8)
    monthly_rent = serializers.DecimalField(max_digits=12, decimal_places=2, min_value=0)
    monthly_opex = serializers.DecimalField(max_digits=12, decimal_places=2, min_value=0)
    monthly_revenue = serializers.DecimalField(max_digits=12, decimal_places=2, min_value=0)

@api_view(["POST"])
@permission_classes([AllowAny])
def scenario(request):
    serializer = ScenarioInput(data=request.data)
    serializer.is_valid(raise_exception=True)
    data = serializer.validated_data
    cost = data["monthly_rent"] + data["monthly_opex"]
    profit = data["monthly_revenue"] - cost
    budget = data["budget"]
    money = lambda value: float(value.quantize(Decimal("0.01")))
    sections = [
        ("Market research", "Market demand and growth require sourced research."),
        ("Competitor analysis", "Competitor counts and listings have not been verified."),
        ("Demographic analysis", "Population, income and customer fit data are not connected."),
        ("Real estate", "Rent is your assumption; obtain local property quotations."),
        ("Financial feasibility", "Calculated from your assumptions; costs exclude unentered expenses and taxes."),
        ("Legal & compliance", "Local licensing and zoning requirements need verification."),
        ("Risk analysis", "Demand, cost overruns and regulatory uncertainty remain unresolved."),
        ("Location recommendation", "No location is ranked until comparable evidence is available."),
    ]
    return Response({
        "mode": "assumption_based_scenario", "business_idea": data["business_idea"],
        "currency": data["currency"], "regions": list(dict.fromkeys(data["target_regions"])),
        "notice": "Planning scenario, not AI research. No external sources have been queried.",
        "financials": {"monthly_cost": money(cost), "monthly_profit": money(profit),
            "annual_profit": money(profit * 12),
            "payback_months": money(budget / profit) if profit > 0 else None,
            "loss_runway_months": money(budget / -profit) if profit < 0 else None,
            "break_even_monthly_revenue": money(cost),
            "six_month_costs_covered": budget >= cost * 6},
        "sections": [{"name": name, "status": "calculated" if i == 4 else "needs_evidence", "summary": summary} for i, (name, summary) in enumerate(sections)],
        "ranked_locations": [], "sources": [],
    })


@api_view(["POST"])
@permission_classes([AllowAny])
def research(request):
    import os
    from django.conf import settings
    from ai_engine.orchestrator.research import run_research
    # Paid provider execution is local-only until user authentication is implemented.
    if not settings.DEBUG:
        return Response({"detail": "Live research is disabled in production until authentication is configured."}, status=503)
    if not os.environ.get("GEMINI_API_KEY"):
        return Response({"detail": "Set GEMINI_API_KEY in the backend environment, then restart the server."}, status=503)
    serializer = ScenarioInput(data=request.data)
    serializer.is_valid(raise_exception=True)
    return Response(run_research(serializer.validated_data))
