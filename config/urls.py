from django.http import JsonResponse
from django.urls import path
from apps.research.scenario import scenario, research

def health(request):
    return JsonResponse({"status": "ok", "service": "BizIntel AI", "research_ready": False})

urlpatterns = [path("api/health/", health), path("api/scenarios/", scenario), path("api/research/", research)]
