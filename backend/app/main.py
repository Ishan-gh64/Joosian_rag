from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.app.api import router
from backend.config import config_logger, get_settings
from backend.infra.db import create_pool
from backend.infra.tasks import app as task_app


@asynccontextmanager
async def lifespan(app: FastAPI):
    database_url = app.state.setting.database_url
    app.state.pool = create_pool(database_url)

    async with task_app.open_async():
        yield

    app.state.pool.close()


def create_app(setting) -> FastAPI:
    app = FastAPI(
        title="A RAG agent",
        lifespan=lifespan
    )
    app.state.setting = setting

    app.include_router(router, prefix="/api/v1")

    return app

setting = get_settings()
config_logger()
app = create_app(setting)