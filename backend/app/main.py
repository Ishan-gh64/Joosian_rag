from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.app.api.router import router
from backend.config.logger import config_logger
from backend.config.settings import get_settings
from backend.infra.db.postgres.connection import create_pool
from backend.infra.model.embedding import get_model
from backend.infra.tasks.broker import create_task_app


@asynccontextmanager
async def lifespan(app: FastAPI):
    database_url = app.state.settings.database_url
    app.state.pool = create_pool(database_url)
    app.state.model = get_model()
    app.state.task_app = create_task_app(database_url)

    async with app.state.task_app.open_async():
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