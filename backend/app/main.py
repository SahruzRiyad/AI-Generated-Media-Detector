from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import detect, health, stats
from app.core.config import settings

app = FastAPI(title="AI-Generated Media Detector", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(detect.router, prefix="/api")
app.include_router(stats.router, prefix="/api")
