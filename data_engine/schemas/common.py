from typing import Any
from pydantic import BaseModel, Field


class NormalizedSignal(BaseModel):
    region: str
    source: str
    category: str
    metrics: dict[str, Any] = Field(default_factory=dict)
    confidence: float = Field(default=0.8, ge=0.0, le=1.0)