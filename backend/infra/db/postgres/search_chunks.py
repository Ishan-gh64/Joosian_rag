from uuid import UUID

from psycopg import Connection
from psycopg.rows import class_row

from backend.domain.entities import ChunkText


def get_chunk_text(conn: Connection, chunk_ids: list[UUID]) -> list[ChunkText]:

    with conn.cursor(row_factory=class_row(ChunkText)) as cur:
        return cur.execute(
            """
            SELECT chunk_id, chunk_index, chunk_text AS text,
                   start_char, end_char, token_count,
                   page_number, section_path
            FROM embeddings
            WHERE chunk_id = ANY(%s)
            ORDER BY array_position(%s, chunk_id)
            """,
            (chunk_ids, chunk_ids),
        ).fetchall()