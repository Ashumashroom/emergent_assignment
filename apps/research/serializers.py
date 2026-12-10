from rest_framework import serializers
from apps.research.models import ResearchProject


class ResearchProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = ResearchProject
        fields = [
            "id",
            "business_idea",
            "target_industry",
            "budget",
            "target_regions",
            "status",
            "results_payload",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "status", "results_payload", "created_at", "updated_at"]