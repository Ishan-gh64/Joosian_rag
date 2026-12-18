from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.app.infra import create_pool
from backend.app.config import get_settings, config_logger
from backend.app.api import router

@asynccontextmanager
async def lifespan(app: FastAPI):
    database_url = app.state.setting.database_url
    app.state.pool = create_pool(database_url)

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