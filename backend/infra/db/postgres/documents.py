from uuid import UUID

from psycopg import Connection


def delete_document_record(conn: Connection, document_id: UUID) -> bool:
    """Delete a document and, by cascade, its embeddings. Returns False if it didn't exist."""
    result = conn.execute("DELETE FROM documents WHERE document_id = %s", (document_id,))
    return result.rowcount > 0


def needs_ingestion(conn: Connection, document_id: UUID) -> bool:
    """True if the document still exists and has no embeddings yet."""
    row = conn.execute(
        """
        SELECT 1 FROM documents d
        WHERE d.document_id = %s
          AND NOT EXISTS (SELECT 1 FROM embeddings e WHERE e.document_id = d.document_id)
        """,
        (document_id,)
    ).fetchone()
    return row is not None
