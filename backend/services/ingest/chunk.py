from uuid import uuid4

from chonkie import RecursiveChunker

from backend.domain.entities import ChunkText

from .constants import CHUNK_SIZE


def chunk_text(tokenizer, text: str) -> list[ChunkText]:

    chunker = RecursiveChunker(
        tokenizer= tokenizer,
        chunk_size = CHUNK_SIZE
    )

    chunks = chunker.chunk(text)

    return [
        ChunkText(
            chunk_id=uuid4(),
            chunk_index=index,
            text=chunk.text,
            start_char=chunk.start_index,
            end_char=chunk.end_index,
            token_count=chunk.token_count,
        )
        for index, chunk in enumerate(chunks)
    ]
