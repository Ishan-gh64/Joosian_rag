from typing import NamedTuple, BinaryIO


class ChunkEmbeddings(NamedTuple):
    chunk_id: str
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]

class ChunkText(NamedTuple):
    text: str
    chunk_id: str 

class Embedding(NamedTuple):
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]

class DocumentFile(NamedTuple):
    file_name: str | None
    file_content: BinaryIO