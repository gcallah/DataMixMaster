"""Add name column to Tier table.

Revision ID: 9311e45b609b
Revises: 2fb6939bcd6d
Create Date: 2021-10-27 18:03:07.212642+00:00

"""
from alembic import op
from alembic.operations.ops import CreateUniqueConstraintOp, DropConstraintOp
import sqlalchemy as sa

import user_auth.models as mdls


# revision identifiers, used by Alembic.
revision = '9311e45b609b'
down_revision = '2fb6939bcd6d'
branch_labels = None
depends_on = None


TIER_TABLE = 'tier'
COL_NM = 'name'
UQ_CONSTR_NM = 'uq_tier_name'


def upgrade():
    with op.batch_alter_table(TIER_TABLE) as batch_op:
        batch_op.add_column(
            sa.Column(
                COL_NM,
                sa.String(),
                server_default=mdls.DEF_TIER_NM,
                nullable=False
            )
        )
        CreateUniqueConstraintOp.batch_create_unique_constraint(
            batch_op, UQ_CONSTR_NM, [COL_NM]
        )


def downgrade():
    with op.batch_alter_table(TIER_TABLE) as batch_op:
        DropConstraintOp.batch_drop_constraint(
            batch_op, UQ_CONSTR_NM, type_='unique'
        )
        batch_op.drop_column(COL_NM)
