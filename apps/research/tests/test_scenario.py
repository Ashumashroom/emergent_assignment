from django.test import TestCase
from rest_framework.test import APIClient

class ScenarioTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.payload = dict(business_idea="Cafe", target_industry="Food", budget="600000", currency="INR", target_regions=["Delhi"], monthly_rent="20000", monthly_opex="80000", monthly_revenue="150000")

    def test_profitable_scenario(self):
        response = self.client.post("/api/scenarios/", self.payload, format="json")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["financials"]["monthly_profit"], 50000)
        self.assertEqual(response.data["financials"]["payback_months"], 12)
        self.assertEqual(len(response.data["sections"]), 8)
        self.assertEqual(response.data["ranked_locations"], [])

    def test_loss_and_zero_profit(self):
        for revenue, runway in [("50000", 12), ("100000", None)]:
            response = self.client.post("/api/scenarios/", dict(self.payload, monthly_revenue=revenue), format="json")
            self.assertIsNone(response.data["financials"]["payback_months"])
            self.assertEqual(response.data["financials"]["loss_runway_months"], runway)

    def test_invalid_inputs(self):
        for patch in [dict(budget=-1), dict(target_regions=[]), dict(currency="BAD"), dict(monthly_rent="NaN"), dict(target_regions=["x"]*9)]:
            self.assertEqual(self.client.post("/api/scenarios/", dict(self.payload, **patch), format="json").status_code, 400)


    def test_research_disabled_in_production(self):
        with self.settings(DEBUG=False):
            response = self.client.post("/api/research/", self.payload, format="json")
        self.assertEqual(response.status_code, 503)

    def test_research_requires_key(self):
        from unittest.mock import patch
        with self.settings(DEBUG=True), patch.dict("os.environ", {"GEMINI_API_KEY": ""}):
            response = self.client.post("/api/research/", self.payload, format="json")
        self.assertEqual(response.status_code, 503)

    def test_orchestrator_runs_eight_specialists(self):
        from unittest.mock import patch
        from ai_engine.orchestrator.research import run_research
        with patch("ai_engine.orchestrator.research.generate", return_value={"status": "sources_returned", "summary": "Evidence", "sources": []}) as generate:
            result = run_research(self.payload)
        self.assertEqual(generate.call_count, 8)
        self.assertEqual(len(result["agents"]), 8)

    def test_provider_failure_is_partial(self):
        from unittest.mock import patch
        from ai_engine.orchestrator.research import run_research, ResearchError
        with patch("ai_engine.orchestrator.research.generate", side_effect=ResearchError("Unavailable")):
            result = run_research(self.payload)
        self.assertEqual(result["status"], "partial")
        self.assertTrue(all(a["status"] == "failed" for a in result["agents"].values()))
