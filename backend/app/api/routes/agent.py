from typing import Annotated

from fastapi import APIRouter, Depends
from psycopg import Connection

from backend.app.dependencies.conn import get_connection
from backend.app.dependencies.settings import get_settings
from backend.application.llm.queries import answer_questions
from backend.config.settings import Settings

router = APIRouter(prefix="/ask", tags=["Agent"])

@router.get("/")
async def process_query(
    query: str,
    conn: Annotated[Connection, Depends(get_connection)],
    settings: Annotated[Settings, Depends(get_settings)]
):

    answer = await answer_questions(conn, model=settings.llm_model, query=query)

    return {"answer": answer}