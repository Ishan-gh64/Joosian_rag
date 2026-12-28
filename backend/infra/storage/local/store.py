import shutil
from pathlib import Path
from uuid import UUID, uuid4

from backend.domain.entities import DocumentFile

FILE_CHUNK_SIZE = 1024*1024

def get_file_path(storage_path: Path, document_id: UUID) -> Path:
    return storage_path.resolve() / str(document_id) / "original"

def delete_file(storage_path: Path, document_id: UUID) -> None:
    document_dir = get_file_path(storage_path, document_id).parent
    if document_dir.exists():
        shutil.rmtree(document_dir)

async def store_file(storage_path: Path, file: DocumentFile) -> tuple[str,Path]:
    document_id = str(uuid4())

    document_dir = storage_path.resolve() / document_id

    document_dir.mkdir(parents=True, exist_ok=False)

    file_path = document_dir / "original"

    try:
        with file_path.open("wb") as destination:
            while chunk := file.file_content.read(FILE_CHUNK_SIZE):
                destination.write(chunk)
        return document_id, file_path

    except Exception:
        shutil.rmtree(document_dir, ignore_errors=True)
        raise