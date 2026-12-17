import json
from typing import NamedTuple
from functools import lru_cache

from FlagEmbedding import BGEM3FlagModel

from .constants import ENCODING, TOKENIZER_INFO_PATH

@lru_cache
def get_model():

    model = BGEM3FlagModel(
        "./models/embeddings/bge-m3",
        use_fp16=False,
        devices=["cpu"],
    )

    return model

class Chunk_Embeddings(NamedTuple):
    chunk_id: str
    dense_embedding: list[float]
    sparse_embedding: dict[int, float]

class Chunk_text(NamedTuple):
    text: str
    chunk_id: str 