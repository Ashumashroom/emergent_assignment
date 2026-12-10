from rest_framework import permissions, status, viewsets
from rest_framework.response import Response
from apps.research.models import ResearchProject
from apps.research.serializers import ResearchProjectSerializer
from apps.research.tasks import execute_research_workflow


class ResearchProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ResearchProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ResearchProject.objects.filter(user=self.request.user).order_by(
            "-created_at"
        )

    def perform_create(self, serializer):
        project = serializer.save(user=self.request.user)
        execute_research_workflow.delay(project.id)