"""Add col to user table: pay_prov_session_id

Revision ID: 2fb6939bcd6d
Revises: db00731cd24e
Create Date: 2021-10-25 19:24:19.021060+00:00

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '2fb6939bcd6d'
down_revision = 'db00731cd24e'
branch_labels = None
depends_on = None

USER_TABLE = 'user'
PAY_PROV_SESSION_ID = 'pay_prov_session_id'


def upgrade():
    op.add_column(USER_TABLE, sa.Column(PAY_PROV_SESSION_ID, sa.String(), nullable=True))


def downgrade():
    op.drop_column(USER_TABLE, PAY_PROV_SESSION_ID)
