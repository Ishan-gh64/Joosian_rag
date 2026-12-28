"""repair databases created before the initial schema was edited

The initial migration was changed after it had been applied to some databases,
which left them without `documents` and with an old `embeddings` table. This
brings those databases in line and does nothing on up-to-date ones.

Revision ID: b7d2f4a91c3e
Revises: eaca17cb10d4
Create Date: 2026-12-28

"""
from collections.abc import Sequence

from alembic import op
from sqlalchemy import text

# revision identifiers, used by Alembic.
revision: str = 'b7d2f4a91c3e'
down_revision: str | Sequence[str] | None = 'eaca17cb10d4'
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    conn = op.get_bind()
    columns = set(conn.execute(text(
        "SELECT attname FROM pg_attribute "
        "WHERE attrelid = 'embeddings'::regclass AND attnum > 0 AND NOT attisdropped"
    )).scalars())

    if "document_id" in columns and "chunk_text" in columns:
        return

    if conn.execute(text("SELECT EXISTS (SELECT 1 FROM embeddings)")).scalar():
        raise RuntimeError(
            "The old embeddings table contains rows that can't be converted. "
            "Back it up and empty it, then run the migration again."
        )

    op.execute("DROP TABLE embeddings")

    op.execute("""
        CREATE TABLE IF NOT EXISTS documents (
            document_id UUID PRIMARY KEY,
            file_key TEXT NOT NULL,
            original_name TEXT,
            mime_type TEXT,
            content_hash TEXT UNIQUE,
            metadata JSONB DEFAULT '{}',
            created_at TIMESTAMPTZ DEFAULT now()
        )
    """)

    op.execute("""
        CREATE TABLE embeddings (
            chunk_id UUID PRIMARY KEY,
            document_id UUID REFERENCES documents(document_id) ON DELETE CASCADE,
            chunk_text TEXT NOT NULL,
            chunk_index INT NOT NULL,
            start_char INT, end_char INT, token_count INT,
            page_number INT,
            section_path TEXT,
            dense_embedding VECTOR(1024),
            sparse_embedding SPARSEVEC(250002)
        )
    """)


def downgrade() -> None:
    """The initial migration already describes this schema, so nothing to undo."""
