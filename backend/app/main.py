from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.app.api import router
from backend.config import config_logger, get_settings
from backend.infra.db import create_pool
from backend.infra.model import get_model
from backend.infra.tasks import app as task_app


@asynccontextmanager
async def lifespan(app: FastAPI):
    database_url = app.state.settings.database_url
    app.state.pool = create_pool(database_url)
    app.state.model = get_model()

    async with task_app.open_async():
        yield

    app.state.pool.close()


def create_app(setting, router) -> FastAPI:
    app = FastAPI(
        title="A RAG agent",
        lifespan=lifespan
    )
    app.state.settings = setting

    app.include_router(router, prefix="/api/v1")

    @app.get("/")
    async def info():
        return {
            "name": "agentrag",
            "description": "A practice project to understand and implement the details of RAG and Agents."
        }

    return app

setting = get_settings()
config_logger()
app = create_app(setting, router)