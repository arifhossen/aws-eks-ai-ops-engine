from typing import Literal
from pydantic import BaseModel, Field

class EvidenceItem(BaseModel):
    source: str = Field(min_length=1, max_length=80)
    content: str = Field(min_length=1, max_length=12000)

class AssessmentRequest(BaseModel):
    assessment_type: Literal["incident", "change", "deployment"]
    subject: str = Field(min_length=1, max_length=240)
    context: str = Field(default="", max_length=2000)
    evidence: list[EvidenceItem] = Field(min_length=1, max_length=100)

class AssessmentResponse(BaseModel):
    assessment_id: str
    assessment_type: str
    summary: str
    likely_causes: list[str]
    evidence_observations: list[str]
    recommended_validation: list[str]
    confidence: Literal["low", "medium", "high"]
    limitations: list[str]
    advisory_only: bool = True
