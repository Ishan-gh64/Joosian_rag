from asyncio import to_thread
from collections.abc import Callable

from psycopg import Connection

from backend.application.retreive.retreive import retreive_chunk_ids
from backend.domain.entities import ChunkText, Embedding
from backend.infra.agent.ask import get_reply
from backend.infra.db.postgres.search_chunks import get_chunk_text

TOP_K = 3

def _find_relevant_chunks(
        conn: Connection,
        embed_text: Callable[[str], Embedding],
        query: str
    ) -> list[ChunkText]:
    chunk_ids = retreive_chunk_ids(conn, embed_text, query=query, top_k=TOP_K)
    return get_chunk_text(conn, chunk_ids=chunk_ids)

async def answer_questions(
        conn: Connection,
        embed_text: Callable[[str], Embedding],
        model: str,
        query: str
    ) -> str:
    chunk_texts = await to_thread(_find_relevant_chunks, conn, embed_text, query)

    result = await get_reply(
        query=query,
        relevant_texts= [
            chunk.text
            for chunk in chunk_texts
        ], 
        model=model)

    return result