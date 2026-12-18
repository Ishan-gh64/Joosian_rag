"""The ingestion service for the project.
Gets the files, parses it, chunks it, and embeds it"""

from .chunk import chunk_text
from .constants import CHUNK_SIZE
from .embed import embed_chunks_text
from .parse import parse_file
from .pipeline import ingest_document

__all__ = [
    "CHUNK_SIZE",
    "chunk_text",
    "embed_chunks_text",
    "ingest_document",
    "parse_file"
]