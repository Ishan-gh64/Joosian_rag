from chonkie import RecursiveChunker

from backend.domain.entities import ChunkText
from backend.infra.model import get_model

from .constants import CHUNK_SIZE


def chunk_text(text: str) -> list[ChunkText]:
    model = get_model()

    tokenizer = model.tokenizer

    chunker = RecursiveChunker(
        tokenizer=tokenizer,
        chunk_size = CHUNK_SIZE
    )

    chunks = chunker.chunk(text)

    return [
        ChunkText(
            text=chunk.text,
            chunk_id= chunk.id
        )
        for chunk in chunks
    ]