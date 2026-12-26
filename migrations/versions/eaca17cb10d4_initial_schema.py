"""initial schema

Revision ID: eaca17cb10d4
Revises: 
Create Date: 2026-12-17 22:46:53.402139

"""
from collections.abc import Sequence

from alembic import op

# revision identifiers, used by Alembic.
revision: str = 'eaca17cb10d4'
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = ('app',)
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")

    op.execute("""
        CREATE TABLE documents (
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
    """Downgrade schema."""
    op.execute("DROP TABLE embeddings")
    op.execute("DROP TABLE documents")
