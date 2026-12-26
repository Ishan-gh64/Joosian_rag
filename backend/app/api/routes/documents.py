from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile
from procrastinate import App

from backend.app.dependencies.settings import get_settings
from backend.app.dependencies.tasks import get_task_app
from backend.application.upload.upload_document import upload_document
from backend.config.settings import Settings
from backend.domain.entities import DocumentFile

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", status_code=202)
async def upload_documents(
    files: Annotated[list[UploadFile], File()],
    task_app: Annotated[App, Depends(get_task_app)],
    settings: Annotated[Settings, Depends(get_settings)]
    ):

    results = []

    for f in files:
        doc = DocumentFile(file_name=f.filename, file_content=f.file)
        document_id, job_id = await upload_document(task_app, settings.storage_path, doc)

        results.append({"document_id": document_id, "job_id": job_id})

    return {"documents": results}   