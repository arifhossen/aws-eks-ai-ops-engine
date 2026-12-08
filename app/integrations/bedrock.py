import json
import logging
import re
from typing import Any
import boto3
from botocore.config import Config
from botocore.exceptions import BotoCoreError, ClientError
from app.core.config import Settings

logger = logging.getLogger(__name__)

class BedrockAnalysisError(RuntimeError):
    pass

_SECRET_PATTERNS = [
    re.compile(r"(?i)(aws_secret_access_key|password|token|api[_-]?key)\s*[:=]\s*[^\s,;]+"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
]

def sanitize_evidence(value: str, max_chars: int) -> str:
    cleaned = value[:max_chars]
    for pattern in _SECRET_PATTERNS:
        cleaned = pattern.sub("[REDACTED]", cleaned)
    return cleaned

class BedrockClient:
    def __init__(self, settings: Settings, client: Any = None):
        self.settings = settings
        if client is not None:
            self.client = client
        else:
            session_kwargs = {"region_name": settings.aws_region}
            if settings.aws_profile:
                session_kwargs["profile_name"] = settings.aws_profile
            session = boto3.Session(**session_kwargs)
            self.client = session.client(
                "bedrock-runtime",
                config=Config(
                    connect_timeout=settings.bedrock_timeout_seconds,
                    read_timeout=settings.bedrock_timeout_seconds,
                    retries={"max_attempts": settings.bedrock_max_attempts, "mode": "standard"},
                ),
            )

    def analyze(self, prompt: str) -> dict[str, Any]:
        if not self.settings.bedrock_model_id:
            raise BedrockAnalysisError("BEDROCK_MODEL_ID is not configured")
        try:
            result = self.client.converse(
                modelId=self.settings.bedrock_model_id,
                messages=[{"role": "user", "content": [{"text": prompt}]}],
                inferenceConfig={
                    "maxTokens": self.settings.bedrock_max_tokens,
                    "temperature": self.settings.bedrock_temperature,
                },
            )
            text = "".join(
                block.get("text", "")
                for block in result["output"]["message"]["content"]
                if "text" in block
            )
            parsed = json.loads(text)
            if not isinstance(parsed, dict):
                raise ValueError("Model response must be a JSON object")
            return parsed
        except (BotoCoreError, ClientError, KeyError, ValueError, TypeError) as exc:
            logger.warning("Bedrock assessment failed: %s", type(exc).__name__)
            raise BedrockAnalysisError from exc
