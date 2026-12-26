from pathlib import Path

from procrastinate import App

from backend.domain.entities import DocumentFile
from backend.infra.storage.local.store import store_file
from backend.infra.tasks.client import defer_task
from backend.infra.tasks.constants import TASK_NAME, TASK_QUEUE


async def upload_document(task_app: App, storage_path: Path, file: DocumentFile) -> tuple[str, int]:
    """Store the file and queue it for ingestion. Returns the document and job ids."""
    document_id, file_path = await store_file(storage_path, file)

    job_id = await defer_task(
        task_app,
        TASK_NAME,
        TASK_QUEUE,
        document_id=document_id,
        file_path=str(file_path)
    )

    return document_id, job_id
