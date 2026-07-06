from fastapi import FastAPI

from app.api.health import router as health_router
from app.core.config import settings
from app.api.auth import router as auth_router

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)

app.include_router(health_router)
app.include_router(auth_router)


@app.get("/")
async def root():
    return {"message": "Welcome to TrustChain API 🚀"}