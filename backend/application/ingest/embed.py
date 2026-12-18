from collections.abc import Iterable

from backend.domain.entities import ChunkEmbeddings, ChunkText
from backend.infra.model import embed_text_batch


def embed_chunks_text(chunks: Iterable[ChunkText]) -> list[ChunkEmbeddings]:

    texts, chunk_ids = zip(*chunks) if chunks else ([],[])

    embedded_texts = embed_text_batch(texts)

    result: list[ChunkEmbeddings] = [
        ChunkEmbeddings(
            chunk_id= chunk_id,
            dense_embedding= embedding.dense_embedding,
            sparse_embedding= embedding.sparse_embedding
        )
        for chunk_id, embedding in zip(chunk_ids, embedded_texts)
    ]

    return result
