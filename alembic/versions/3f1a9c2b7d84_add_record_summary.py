"""add_record_summary.

Revision ID: 3f1a9c2b7d84
Revises: def5cf9aedc9
Create Date: 2026-12-16 10:00:00.000000

"""

from __future__ import annotations

from collections.abc import Sequence

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision: str = "3f1a9c2b7d84"
down_revision: str | Sequence[str] | None = "def5cf9aedc9"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Add a nullable one-line summary to records.

    Records registered earlier keep a null summary.

    """
    op.add_column("records", sa.Column("summary", sa.Text(), nullable=True))


def downgrade() -> None:
    """Remove the summary column."""
    op.drop_column("records", "summary")
