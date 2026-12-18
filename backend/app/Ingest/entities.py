from typing import NamedTuple

class Chunk_Embeddings(NamedTuple):
    chunk_id: str
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]

class Chunk_text(NamedTuple):
    text: str
    chunk_id: str 