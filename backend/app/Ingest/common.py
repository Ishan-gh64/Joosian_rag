from typing import NamedTuple
from functools import lru_cache

from FlagEmbedding import BGEM3FlagModel

@lru_cache
def get_model():

    model = BGEM3FlagModel(
        "./models/embeddings/bge-m3",
        use_fp16=False,
        devices=["cpu"],
    )

    return model

class Embeddings(NamedTuple):

    dense_embedding: list[float]
    sparse_embedding: dict[int, float]