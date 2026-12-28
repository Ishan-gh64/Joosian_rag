from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile
from procrastinate import App
from psycopg import Connection

from backend.app.dependencies.conn import get_connection
from backend.app.dependencies.settings import get_settings
from backend.app.dependencies.tasks import get_task_app
from backend.application.delete.delete_document import delete_document
from backend.application.upload.upload_document import upload_document
from backend.config.settings import Settings
from backend.domain.entities import DocumentFile

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", status_code=202)
async def upload_documents(
    files: Annotated[list[UploadFile], File()],
    task_app: Annotated[App, Depends(get_task_app)],
    conn: Annotated[Connection, Depends(get_connection)],
    settings: Annotated[Settings, Depends(get_settings)]
    ):

    results = []

    for f in files:
        doc = DocumentFile(file_name=f.filename, file_content=f.file)
        document_id, job_id = await upload_document(task_app, conn, settings.storage_path, doc)

        results.append({"document_id": document_id, "job_id": job_id})

    return {"documents": results}

@router.delete("/{document_id}", status_code=204)
def remove_document(
    document_id: UUID,
    conn: Annotated[Connection, Depends(get_connection)],
    settings: Annotated[Settings, Depends(get_settings)]
    ) -> None:

    if not delete_document(conn, settings.storage_path, document_id):
        raise HTTPException(status_code=404, detail="Document not found")
