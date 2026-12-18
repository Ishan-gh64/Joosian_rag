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
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("CREATE EXTENSION IF NOT EXISTS vector")

    op.execute("""
        CREATE TABLE embeddings (
        id BIGSERIAL PRIMARY KEY,
        chunk_id TEXT NOT NULL,
        dense_embedding VECTOR(1024),
        sparse_embedding SPARSEVEC(250002)
        )
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP TABLE embeddings")
