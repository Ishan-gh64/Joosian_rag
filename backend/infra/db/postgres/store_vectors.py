from uuid import UUID

from pgvector import SparseVector, Vector
from psycopg import Connection

from backend.domain.entities import ChunkEmbeddings
from backend.infra.model.constants import TOKENIZER_VOCAB_SIZE


def store_chunk_vectors(conn: Connection, document_id: UUID, chunks: list[ChunkEmbeddings]):

    records = [
        (
            chunk.chunk_id,
            document_id,
            chunk.text,
            chunk.chunk_index,
            chunk.start_char,
            chunk.end_char,
            chunk.token_count,
            chunk.page_number,
            chunk.section_path,
            Vector(dense_embedding),
            SparseVector(sparse_embedding, TOKENIZER_VOCAB_SIZE)
        )
        for chunk, dense_embedding, sparse_embedding in chunks
    ]

    if not records:
        raise RuntimeError(f"No embeddings to store for document {document_id}")

    with conn.cursor() as cur:
        cur.executemany(
            """
            INSERT INTO embeddings (
                chunk_id,
                document_id,
                chunk_text,
                chunk_index,
                start_char,
                end_char,
                token_count,
                page_number,
                section_path,
                dense_embedding,
                sparse_embedding
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """,
            records
        )