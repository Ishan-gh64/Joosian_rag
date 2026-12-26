from fastapi import APIRouter

from .routes import agent, documents, health, jobs

router = APIRouter()

router.include_router(agent.router)
router.include_router(documents.router)
router.include_router(health.router)
router.include_router(jobs.router)