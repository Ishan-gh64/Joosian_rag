from collections.abc import Iterable

import numpy as np

from .common import Chunk_text, Chunk_Embeddings, get_model


def embed_text(chunks: Iterable[Chunk_text]) -> list[Chunk_Embeddings]:
    model = get_model()
    text_list = [chunk.text for chunk in chunks]
    chunk_id_list = [chunk.chunk_id for chunk in chunks]
    
    embedded_text = model.encode(
        list(text_list),
        batch_size=8,
        max_length=512,
        return_dense=True,
        return_sparse=True,
    )

    dense_vecs = embedded_text["dense_vecs"]
    lexical_weights = embedded_text["lexical_weights"]

    if not isinstance(dense_vecs, np.ndarray):
        raise TypeError(f"Expected np.ndarray for dense_vecs, got {type(dense_vecs).__name__}")
    if not isinstance(lexical_weights, list):
        raise TypeError(f"Expected list for lexical_weights, got {type(lexical_weights).__name__}")

    results: list[Chunk_Embeddings] = []

    for dense_vec, sparse_dict, chunk_id in zip(dense_vecs, lexical_weights, chunk_id_list):
        if not isinstance(sparse_dict, dict):
            raise TypeError(f"Expected dict for sparse vector, got {type(sparse_dict).__name__}")
        results.append(
            Chunk_Embeddings(
                chunk_id=chunk_id,
                dense_embedding=dense_vec.tolist(),
                sparse_embedding={int(k): float(v) for k, v in sparse_dict.items()},
            )
        )

    return results


