from fastapi import APIRouter

from app.cache import hash_cache
from app.schemas import PredictRequest, PredictResponse
from app.services.predictor import run_model

router = APIRouter(prefix="/predict", tags=["predict"])


@router.post("", response_model=PredictResponse)
async def predict(body: PredictRequest) -> PredictResponse:
    cache_key, cached = hash_cache.lookup(body.input_data)

    if cached is not None:
        return PredictResponse(result=cached, cache_hit=True, cache_key=cache_key)

    result = run_model(body.input_data)
    hash_cache.store_result(cache_key, result)

    return PredictResponse(result=result, cache_hit=False, cache_key=cache_key)
