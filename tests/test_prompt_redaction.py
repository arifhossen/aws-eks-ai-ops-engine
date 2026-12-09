from app.core.config import Settings
from app.models.assessment import AssessmentRequest
from app.services.assessment_service import AssessmentService


class FakeBedrock:
    def analyze(self, prompt):
        self.prompt = prompt
        return {"summary": "ok", "likely_causes": [], "evidence_observations": [],
                "recommended_validation": [], "confidence": "low", "limitations": []}


def test_redacts_every_request_field():
    bedrock = FakeBedrock()
    request = AssessmentRequest(
        assessment_type="incident",
        subject="password=subject-secret",
        context="token=context-secret",
        evidence=[{"source": "api_key=source-secret", "content": "password=content-secret"}],
    )
    AssessmentService(bedrock, Settings(_env_file=None)).assess(request)
    for secret in ("subject-secret", "context-secret", "source-secret", "content-secret"):
        assert secret not in bedrock.prompt
