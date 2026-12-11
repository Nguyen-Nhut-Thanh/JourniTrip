from fastapi import APIRouter
from app.api.tryon_routes import router as tryon_router
from app.api.health_routes import router as health_router

router = APIRouter()

router.include_router(tryon_router)
router.include_router(health_router)
