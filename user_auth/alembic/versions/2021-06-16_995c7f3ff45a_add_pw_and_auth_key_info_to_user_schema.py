"""add pw and auth key info to user schema

Revision ID: 995c7f3ff45a
Revises: fad9298ab126
Create Date: 2021-06-16 23:05:06.069806+00:00

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '995c7f3ff45a'
down_revision = 'fad9298ab126'
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table('user') as batch_op:
        batch_op.add_column(
            sa.Column('password', sa.String(), nullable=False, server_default='')
        )
        batch_op.add_column(
            sa.Column('salt', sa.String(), nullable=False, server_default='')
        )
        batch_op.add_column(
            sa.Column('key', sa.String(), nullable=True)
        )
        batch_op.add_column(
            sa.Column('issue_time', sa.DateTime(), nullable=True)
        )


def downgrade():
    with op.batch_alter_table('user') as batch_op:
        batch_op.drop_column('issue_time')
        batch_op.drop_column('key')
        batch_op.drop_column('salt')
        batch_op.drop_column('password')
