from psycopg_pool import ConnectionPool
from app.ingest.common import Chunk_Embeddings
from pgvector import Vector, SparseVector

VOCAB_SIZE = 250002

def store_chunk_vectors(pool: ConnectionPool, chunks: list[Chunk_Embeddings]):

    records = [
        (
            chunk_id,
            Vector(dense_embedding),
            SparseVector(sparse_embedding, VOCAB_SIZE)
        )
        for chunk_id, dense_embedding, sparse_embedding in chunks
    ]

    with pool.connection() as conn, conn.cursor() as cur:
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