"""create posts table

Revision ID: 8c6e0d8eec75
Revises: 
Create Date: 2026-01-21 18:25:30.940117

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '8c6e0d8eec75'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table("posts",sa.column('id',sa.Integer(), nullable=False, primary_key=True),
                    sa.column('title', sa.String(), nullable=False))
    pass


def downgrade() -> None:
    op.drop_table("posts")
    pass
