from contextlib import asynccontextmanager
import logging
import sys

from fastapi import FastAPI
from starlette.concurrency import run_in_threadpool
import uvicorn

from app.api.routes import router
from app.api.vision_routes import router as vision_router
from app.clients.openai_client import close_http_client
from app.modules.virtual_tryon.jobs import tryon_jobs
from app.config import settings
from app.api.chatbot_internal_routes import router as chatbot_internal_router
from app.api.comparison_internal_routes import router as comparison_internal_router
from app.modules.vision.vision_service import warmup_predictor

logger = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(_: FastAPI):
    try:
        await run_in_threadpool(warmup_predictor)
    except Exception as exc:
        logger.warning("Could not preload ResNet50 vision model: %s", exc)
    yield
    await tryon_jobs.close()
    await close_http_client()


app = FastAPI(title="JourniTrip AI", lifespan=lifespan)
app.include_router(router, prefix="/api")
app.include_router(chatbot_internal_router)
app.include_router(comparison_internal_router)
app.include_router(vision_router)


@app.get("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("main:app", host=settings.AI_HOST, port=settings.AI_PORT, reload="--reload" in sys.argv)
