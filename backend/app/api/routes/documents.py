from typing import Annotated

from fastapi import APIRouter, File, UploadFile

from backend.application.tasks import defer_task
from backend.domain.entities import DocumentFile
from backend.infra.storage import store_file
from backend.infra.tasks import TASK_NAME, TASK_QUEUE

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", status_code=202)
async def upload_documents(
    files: Annotated[list[UploadFile], File()]
    ):

    results = []

    for f in files:
        doc = DocumentFile(file_name=f.filename, file_content=f.file)
        document_id, file_path = await store_file(doc)

        job_id = defer_task(TASK_NAME, TASK_QUEUE, document_id=str(document_id), file_path=str(file_path))

        results.append({"document_id": document_id, "job_id": job_id})

    return {"documents": results}   