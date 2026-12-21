from collections.abc import Callable, Iterable, Sequence

from backend.domain.entities import ChunkEmbeddings, ChunkText, Embedding


def embed_chunks_text(embed_text_batch: Callable[[Iterable[str]], list[Embedding]], chunks: Sequence[ChunkText]) -> list[ChunkEmbeddings]:

    if not chunks:
        return []

    embedded_texts = embed_text_batch([chunk.text for chunk in chunks])

    return [
        ChunkEmbeddings(
            chunk=chunk,
            dense_embedding=embedding.dense_embedding,
            sparse_embedding=embedding.sparse_embedding
        )
        for chunk, embedding in zip(chunks, embedded_texts, strict=True)
    ]
