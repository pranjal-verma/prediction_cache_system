from typing import Any

from pydantic import BaseModel, Field


class PredictRequest(BaseModel):
    input_data: dict[str, Any] = Field(..., description="Model input payload")


class PredictResponse(BaseModel):
    result: Any
    cache_hit: bool
    cache_key: str
