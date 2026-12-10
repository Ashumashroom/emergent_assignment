import os
from django.http import JsonResponse
from django.urls import path
from apps.research.scenario import scenario, research
from apps.research.map_views import map_research, chat, geocode

def health(request):
    return JsonResponse({"status": "ok", "service": "BizIntel AI", "research_ready": bool(os.getenv("GROQ_API_KEY") and os.getenv("TAVILY_API_KEY"))})

urlpatterns = [path("api/health/", health), path("api/scenarios/", scenario), path("api/research/", research),
    path('api/map-research/', map_research), path('api/chat/', chat), path('api/geocode/', geocode)]
