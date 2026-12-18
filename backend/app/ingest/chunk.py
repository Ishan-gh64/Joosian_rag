from chonkie import RecursiveChunker

from .entities import Chunk_text
from .constants import CHUNK_SIZE
from backend.app.model import get_model

def chunk_text(text: str) -> list[Chunk_text]:
    model = get_model()

    tokenizer = model.tokenizer

    chunker = RecursiveChunker(
        tokenizer=tokenizer,
        chunk_size = CHUNK_SIZE
    )

    chunks = chunker.chunk(text)

    return [
        Chunk_text(
            text=chunk.text,
            chunk_id= chunk.id
        )
        for chunk in chunks
    ]