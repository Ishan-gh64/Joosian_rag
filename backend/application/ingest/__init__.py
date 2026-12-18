"""The ingestion service for the project.
Gets the files, parses it, chunks it, and embeds it"""

from .parse import parse_file
from .chunk import chunk_text
from .embed import embed_chunks_text
from ...domain.entities import Chunk_Embeddings
from .constants import CHUNK_SIZE
from.pipeline import ingest_document

__all__ = [
    "parse_file",
    "chunk_text",
    "embed_chunks_text",
    "Chunk_Embeddings",
    "CHUNK_SIZE",
    "ingest_document"
]