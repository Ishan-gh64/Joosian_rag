from uuid import UUID

from pgvector import SparseVector, Vector
from psycopg import Connection

from backend.infra.model.constants import TOKENIZER_VOCAB_SIZE


def dense_search(conn: Connection, dense_embedding: list[float], top_k: int) -> dict[UUID, int]:
    result = conn.execute("""
        SELECT 
            chunk_id
        FROM embeddings
        ORDER BY dense_embedding <=> %s
        LIMIT %s;
    """,
    (Vector(dense_embedding), top_k,)
    ).fetchall()

    return {
        chunk_id: rank
        for rank, (chunk_id,) in enumerate(result)
    }

def sparse_search(conn: Connection, sparse_embedding: dict[int, float], top_k: int) -> dict[UUID, int]:

    result = conn.execute("""
        SELECT
            chunk_id
        FROM embeddings
        ORDER BY sparse_embedding <#> %s
        LIMIT %s;
    """,
    (SparseVector(sparse_embedding, TOKENIZER_VOCAB_SIZE), top_k,)
    ).fetchall()

    return {
        chunk_id: rank
        for rank, (chunk_id,) in enumerate(result)
    }