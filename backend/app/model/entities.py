from typing import NamedTuple

class Embedding(NamedTuple):
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]