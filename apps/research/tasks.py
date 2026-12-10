from celery import shared_task
from ai_engine.orchestrator.workflow import BizIntelWorkflow
from apps.research.models import ResearchProject  # adjust model name if different


@shared_task(bind=True, max_retries=2)
def execute_research_workflow(self, research_id: int) -> dict:
    project = ResearchProject.objects.get(id=research_id)
    project.status = "RUNNING"
    project.save(update_fields=["status"])

    try:
        workflow = BizIntelWorkflow()
        result_state = workflow.run(
            {
                "research_id": project.id,
                "business_idea": project.business_idea,
                "target_industry": project.target_industry,
                "budget": project.budget,
                "target_regions": project.target_regions or [],
            }
        )
        project.results_payload = {
            "agent_outputs": result_state.get("agent_outputs", {}),
            "location_scores": result_state.get("location_scores", {}),
            "final_recommendation": result_state.get("final_recommendation", {}),
            "evidence": result_state.get("evidence", []),
        }
        project.status = "COMPLETED"
        project.save(update_fields=["results_payload", "status"])
        return {"research_id": project.id, "status": "COMPLETED"}
    except Exception as exc:
        project.status = "FAILED"
        project.save(update_fields=["status"])
        raise self.retry(exc=exc, countdown=10)