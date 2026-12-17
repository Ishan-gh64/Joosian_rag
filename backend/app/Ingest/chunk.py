from chonkie import RecursiveChunker

from .common import get_model, Chunk_text

def chunk_text(text: str):
    model = get_model()

    tokenizer = model.tokenizer

    chunker = RecursiveChunker(
        tokenizer=tokenizer,
        chunk_size = 512
    )

    chunks = chunker.chunk(text)

    return [
        Chunk_text(
            text=chunk.text,
            chunk_id= chunk.id
        )
        for chunk in chunks
    ]