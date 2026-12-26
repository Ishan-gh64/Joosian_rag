from pathlib import Path
from uuid import uuid4

from backend.config.settings import get_settings
from backend.domain.entities import DocumentFile

FILE_CHUNK_SIZE = 1024*1024

async def store_file(file: DocumentFile) -> tuple[str,Path]:
    document_id = str(uuid4())

    settings = get_settings()

    storage_path = Path(settings.storage_path.resolve())

    document_dir = storage_path / document_id

    document_dir.mkdir(parents=True, exist_ok=False)

    file_path = document_dir / "original"

    try:
        with file_path.open("wb") as destination:
            while chunk := file.file_content.read(FILE_CHUNK_SIZE):
                destination.write(chunk)
        return document_id, file_path

    except Exception:
        import shutil

        shutil.rmtree(document_dir, ignore_errors=True)
        raise