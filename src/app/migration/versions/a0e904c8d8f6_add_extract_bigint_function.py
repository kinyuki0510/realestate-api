"""add extract_bigint function

Revision ID: a0e904c8d8f6
Revises: 3cdbd567c690
Create Date: 2026-04-20 11:27:23.516912

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'a0e904c8d8f6'
down_revision: Union[str, Sequence[str], None] = '3cdbd567c690'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("""
        CREATE OR REPLACE FUNCTION extract_bigint(text) RETURNS BIGINT AS $$
            SELECT NULLIF(regexp_replace($1, '[^0-9]', '', 'g'), '')::BIGINT
        $$ LANGUAGE SQL IMMUTABLE;
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP FUNCTION IF EXISTS extract_bigint(text);")