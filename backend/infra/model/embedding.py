from collections.abc import Iterable
from functools import lru_cache

import numpy as np
from FlagEmbedding import BGEM3FlagModel

from backend.domain.entities import Embedding

from .constants import BATCH_SIZE, MODEL_PATH


@lru_cache
def get_model():

    model = BGEM3FlagModel(
        MODEL_PATH,
        use_fp16=False,
        devices=["cpu"],
    )

    return model

def embed_text(model: BGEM3FlagModel, text: str) -> Embedding:
    """Embed a single text string into dense and sparse vectors."""
    return embed_text_batch(model, [text])[0]


def embed_text_batch(model: BGEM3FlagModel, text_list: Iterable[str]) -> list[Embedding]:
    """Embed an iterable of text strings into dense and sparse vectors."""
    texts = list(text_list)
    if not texts:
        return []

    embedded_texts = model.encode(
        texts,
        batch_size=BATCH_SIZE,
        return_dense=True,
        return_sparse=True,
    )

    dense_vecs = embedded_texts["dense_vecs"]
    lexical_weights = embedded_texts["lexical_weights"]

    if not isinstance(dense_vecs, np.ndarray):
        raise TypeError(f"Expected np.ndarray for dense_vecs, got {type(dense_vecs).__name__}")
    if not isinstance(lexical_weights, list):
        raise TypeError(f"Expected list for lexical_weights, got {type(lexical_weights).__name__}")

    results: list[Embedding] = []

    for dense_vec, sparse_dict in zip(dense_vecs, lexical_weights):
        if not isinstance(sparse_dict, dict):
            raise TypeError(f"Expected dict for sparse vector, got {type(sparse_dict).__name__}")
        results.append(
            Embedding(
                dense_embedding=dense_vec.tolist(),
                sparse_embedding={int(k): float(v) for k, v in sparse_dict.items()},
            )
        )

    return results