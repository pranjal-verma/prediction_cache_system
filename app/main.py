from fastapi import FastAPI

from app.config import settings
from app.routers import health, predict

app = FastAPI(
    title=settings.app_name,
    description="Prediction caching API (hash-based for now)",
    version="0.1.0",
)

app.include_router(health.router)
app.include_router(predict.router)
