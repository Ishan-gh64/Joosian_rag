from fastapi import APIRouter

from .routes import documents, health, jobs

router = APIRouter()

router.include_router(documents.router)
router.include_router(health.router)
router.include_router(jobs.router)