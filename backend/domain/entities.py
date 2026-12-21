from typing import BinaryIO, NamedTuple
from uuid import UUID


class ChunkText(NamedTuple):
    chunk_id: UUID
    chunk_index: int
    text: str
    start_char: int
    end_char: int
    token_count: int
    page_number: int | None = None
    section_path: str | None = None

class ChunkEmbeddings(NamedTuple):
    chunk: ChunkText
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]

class Embedding(NamedTuple):
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]

class DocumentFile(NamedTuple):
    file_name: str | None
    file_content: BinaryIO
