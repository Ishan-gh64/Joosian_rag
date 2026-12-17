"""The ingestion service for the project.
Gets the files, parses it, chunks it, and embeds it"""

from .parse import parse_file
from .chunk import chunk_text
from .embed import embed_text
from .common import Chunk_Embeddings

__all__ = [
    "parse_file",
    "chunk_text",
    "embed_text",
    "Chunk_Embeddings"
]