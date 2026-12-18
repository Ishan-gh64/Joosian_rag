from fastapi import APIRouter, UploadFile, File

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload", status_code=202)
async def upload_documents(
    files: list[UploadFile] = File(...)
    ):
    return{
        "filenames": [file.filename for file in files]
    }