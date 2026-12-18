from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.infra import create_pool
from app.config import get_settings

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

    return app

setting = get_settings()
app = create_app(setting)