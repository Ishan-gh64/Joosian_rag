"""The ingestion service for the project.
Gets the files, parses it, chunks it, and embeds it"""

from .parse import parse_file
from .chunk import chunk_text
from .embed import embed_text

__all__ = [
    "parse_file",
    "chunk_text",
    "embed_text"
]