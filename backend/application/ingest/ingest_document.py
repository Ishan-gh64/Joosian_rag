from collections.abc import Callable, Iterable
from pathlib import Path
from uuid import UUID

from psycopg import Connection

from backend.domain.entities import Embedding
from backend.infra.db.postgres.documents import needs_ingestion
from backend.infra.db.postgres.store_vectors import store_chunk_vectors
from backend.services.ingest.chunk import chunk_text
from backend.services.ingest.embed import embed_chunks_text
from backend.services.ingest.parse import parse_file


def ingest_document(
        conn: Connection,
        tokenizer,
        embed_text_batch: Callable[[Iterable[str]], list[Embedding]],
        document_id: UUID,
        file_path: Path
    ):
    if not needs_ingestion(conn, document_id):
        return

    parsed_text = parse_file(file_path)
    file_chunks = chunk_text(tokenizer, parsed_text)
    embedded_chunks = embed_chunks_text(embed_text_batch, file_chunks)
    store_chunk_vectors(conn, document_id, embedded_chunks)
