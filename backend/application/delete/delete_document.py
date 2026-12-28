from pathlib import Path
from uuid import UUID

from psycopg import Connection

from backend.infra.db.postgres.documents import delete_document_record
from backend.infra.storage.local.store import delete_file


def delete_document(conn: Connection, storage_path: Path, document_id: UUID) -> bool:
    """Delete a document, its embeddings and its file. Returns False if it didn't exist."""
    # Commit before touching the disk, so a failed delete never leaves a record without a file.
    with conn.transaction():
        deleted = delete_document_record(conn, document_id)

    if deleted:
        delete_file(storage_path, document_id)

    return deleted
