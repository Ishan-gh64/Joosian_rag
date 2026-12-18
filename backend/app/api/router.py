from fastapi import APIRouter

from .routes import documents, health

router = APIRouter()

@router.get("/")
async def info():
    return {
        "name": "agentrag",
        "description": "A practice project to understand and implement the details of RAG and Agents."
    }

router.include_router(documents.router)
router.include_router(health.router)