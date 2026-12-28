from asyncio import to_thread
from pathlib import Path
from uuid import UUID

from procrastinate import App
from psycopg import Connection

from backend.domain.entities import DocumentFile
from backend.infra.db.postgres.store_metadata import store_file_metadata
from backend.infra.storage.local.store import delete_file, get_file_path, store_file
from backend.infra.tasks.client import defer_task
from backend.infra.tasks.constants import TASK_NAME, TASK_QUEUE


def _store_metadata(
        conn: Connection,
        storage_path: Path,
        document_id: UUID,
        file_path: Path,
        original_name: str | None
    ) -> UUID:
    # Commit here: the worker must be able to see the document as soon as the job is queued.
    with conn.transaction():
        return store_file_metadata(
            conn, str(storage_path.resolve()), document_id, file_path, original_name
        )


async def upload_document(
        task_app: App,
        conn: Connection,
        storage_path: Path,
        file: DocumentFile
    ) -> tuple[str, int]:
    """Store the file and queue it for ingestion. Returns the document and job ids.

    Uploading content that is already stored returns the existing document's id.
    """
    new_id, file_path = await store_file(storage_path, file)

    try:
        stored_id = await to_thread(
            _store_metadata, conn, storage_path, UUID(new_id), file_path, file.file_name
        )
    except Exception:
        delete_file(storage_path, UUID(new_id))
        raise

    if stored_id != UUID(new_id):
        delete_file(storage_path, UUID(new_id))

    # Duplicates are queued too: it retries a failed ingestion, and is a no-op otherwise.
    job_id = await defer_task(
        task_app,
        TASK_NAME,
        TASK_QUEUE,
        document_id=str(stored_id),
        file_path=str(get_file_path(storage_path, stored_id))
    )

    return str(stored_id), job_id
