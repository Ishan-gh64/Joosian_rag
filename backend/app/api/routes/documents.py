from typing import Annotated

from fastapi import APIRouter, File, UploadFile

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", status_code=202)
async def upload_documents(
    files: Annotated[list[UploadFile], File()]
    ):
    return{
        "filenames": [file.filename for file in files]
    }