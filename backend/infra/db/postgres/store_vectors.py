from psycopg import Connection
from backend.application.ingest import Chunk_Embeddings
from pgvector import Vector, SparseVector

from backend.infra.model import TOKENIZER_VOCAB_SIZE

def store_chunk_vectors(conn: Connection, chunks: list[Chunk_Embeddings]):

    records = [
        (
            chunk_id,
            Vector(dense_embedding),
            SparseVector(sparse_embedding, TOKENIZER_VOCAB_SIZE)
        )
        for chunk_id, dense_embedding, sparse_embedding in chunks
    ]

    with conn.cursor() as cur:
        cur.executemany(
            """
            INSERT INTO embeddings (
                chunk_id,
                dense_embedding,
                sparse_embedding
            )
            VALUES (%s, %s, %s)
        """,
        records
        )