from collections.abc import Iterable

from ...domain.entities import Chunk_text, Chunk_Embeddings
from backend.infra.model import embed_text_batch


def embed_chunks_text(chunks: Iterable[Chunk_text]) -> list[Chunk_Embeddings]:

    texts, chunk_ids = zip(*chunks) if chunks else ([],[])

    embedded_texts = embed_text_batch(texts)

    result: list[Chunk_Embeddings] = [
        Chunk_Embeddings(
            chunk_id= chunk_id,
            dense_embedding= embedding.dense_embedding,
            sparse_embedding= embedding.sparse_embedding
        )
        for chunk_id, embedding in zip(chunk_ids, embedded_texts)
    ]

    return result
