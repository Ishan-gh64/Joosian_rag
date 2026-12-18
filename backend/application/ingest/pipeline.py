from pathlib import Path

from psycopg import Connection

from backend.infra.db import store_chunk_vectors

from .chunk import chunk_text
from .embed import embed_chunks_text
from .parse import parse_file


def ingest_document(conn: Connection, file_path: Path):
    parsed_text = parse_file(file_path)
    file_chunks = chunk_text(parsed_text)
    embedded_chunks = embed_chunks_text(file_chunks)
    store_chunk_vectors(conn, embedded_chunks)