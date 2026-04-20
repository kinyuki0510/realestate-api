"""udf

Revision ID: cc22dd2afc96
Revises: 71bc5a87d092
Create Date: 2026-04-20 11:56:49.467921

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'cc22dd2afc96'
down_revision: Union[str, Sequence[str], None] = '71bc5a87d092'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.execute("""
        CREATE OR REPLACE FUNCTION extract_int(text) RETURNS INTEGER AS $$
            SELECT NULLIF(regexp_replace($1, '[^0-9]', '', 'g'), '')::INTEGER
        $$ LANGUAGE SQL IMMUTABLE;
    """)
    
    op.execute("""
        CREATE OR REPLACE FUNCTION extract_bigint(text) RETURNS BIGINT AS $$
            SELECT NULLIF(regexp_replace($1, '[^0-9]', '', 'g'), '')::BIGINT
        $$ LANGUAGE SQL IMMUTABLE;
    """)


def downgrade() -> None:
    """Downgrade schema."""
    op.execute("DROP FUNCTION IF EXISTS extract_int(text);")
    op.execute("DROP FUNCTION IF EXISTS extract_bigint(text);")
