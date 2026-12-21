import hashlib
from mimetypes import guess_type
from pathlib import Path
from uuid import UUID

from psycopg import Connection
from psycopg.types.json import Jsonb

from backend.infra.storage.local.constants import STORAGE_PATH


def _hash_file(file: Path) -> str:
    with file.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def store_file_metadata(
        conn: Connection,
        document_id: UUID,
        file_path: Path,
        original_name: str | None
    ) -> UUID:
    file_key = file_path.relative_to(STORAGE_PATH).as_posix()
    mime_type = guess_type(original_name)[0] if original_name else None
    content_hash = _hash_file(file_path)
    metadata = {
        "size_bytes": file_path.stat().st_size,
        "suffix": Path(original_name).suffix.lower() if original_name else None,
    }

    with conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO documents (
                document_id,
                file_key,
                original_name,
                mime_type,
                content_hash,
                metadata
            )
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (content_hash) DO NOTHING
            RETURNING document_id
            """,
            (document_id, file_key, original_name, mime_type, content_hash, Jsonb(metadata))
        )
        row = cur.fetchone()

        if row is None:
            cur.execute(
                "SELECT document_id FROM documents WHERE content_hash = %s",
                (content_hash,)
            )
            row = cur.fetchone()

    if row is None:
        raise RuntimeError(f"Could not store metadata for document {document_id}")

    return row[0]
