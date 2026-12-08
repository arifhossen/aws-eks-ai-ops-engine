from fastapi import FastAPI
from app.api.routes import router
from app.core.config import get_settings
from app.core.logging import configure_logging

settings = get_settings()
configure_logging(settings.log_level)

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Advisory AI operations analysis for existing EKS/GitOps platforms.",
)
app.include_router(router, prefix=settings.api_prefix)

@app.get("/healthz", tags=["health"])
def healthz() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/readyz", tags=["health"])
def readyz() -> dict[str, str]:
    # Configuration-only check; intentionally avoids a live AWS dependency.
    settings = get_settings()
    return {
        "status": "ready" if settings.bedrock_model_id else "not_configured",
        "bedrock_model_configured": str(bool(settings.bedrock_model_id)).lower(),
    }
