"""add extract_int function

Revision ID: f965c63f3b69
Revises: 0e6b36df5d35
Create Date: 2026-04-11 12:31:40.630994

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'f965c63f3b69'
down_revision: Union[str, Sequence[str], None] = '0e6b36df5d35'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("""
        CREATE OR REPLACE FUNCTION extract_int(text) RETURNS INTEGER AS $$
            SELECT NULLIF(regexp_replace($1, '[^0-9]', '', 'g'), '')::INTEGER
        $$ LANGUAGE SQL IMMUTABLE;
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP FUNCTION IF EXISTS extract_int(text);")
