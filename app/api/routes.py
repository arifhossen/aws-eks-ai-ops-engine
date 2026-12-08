from fastapi import APIRouter, HTTPException
from app.core.config import get_settings
from app.models.assessment import AssessmentRequest, AssessmentResponse
from app.services.assessment_service import AssessmentService
from app.integrations.bedrock import BedrockAnalysisError, BedrockClient

router = APIRouter()
service = AssessmentService(bedrock=BedrockClient(get_settings()))

@router.post("/assessments", response_model=AssessmentResponse, tags=["assessments"])
def create_assessment(payload: AssessmentRequest) -> AssessmentResponse:
    try:
        return service.assess(payload)
    except BedrockAnalysisError as exc:
        raise HTTPException(status_code=502, detail="Analysis provider unavailable or returned an invalid response.") from exc
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
