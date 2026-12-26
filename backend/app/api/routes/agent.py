from collections.abc import Callable
from typing import Annotated

from fastapi import APIRouter, Depends
from psycopg import Connection

from backend.app.dependencies.conn import get_connection
from backend.app.dependencies.model import get_embed_text
from backend.app.dependencies.settings import get_settings
from backend.application.llm.queries import answer_questions
from backend.config.settings import Settings
from backend.domain.entities import Embedding

router = APIRouter(prefix="/ask", tags=["Agent"])

@router.get("/")
async def process_query(
    query: str,
    conn: Annotated[Connection, Depends(get_connection)],
    embed_text: Annotated[Callable[[str], Embedding], Depends(get_embed_text)],
    settings: Annotated[Settings, Depends(get_settings)]
):

    answer = await answer_questions(conn, embed_text, model=settings.llm_model, query=query)

    return {"answer": answer}