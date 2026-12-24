"""initialize database foundation

Revision ID: 5507afb80d45
Revises: 
Create Date: 2026-12-24 16:57:13.487182

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '5507afb80d45'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
     op.execute(
        "CREATE EXTENSION IF NOT EXISTS vector"
    )



def downgrade() -> None:
    # Preserve the shared vector extension.
    # Other database objects may depend on it.
    pass
