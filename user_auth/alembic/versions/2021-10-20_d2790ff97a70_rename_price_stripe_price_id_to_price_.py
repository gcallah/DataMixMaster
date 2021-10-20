"""Rename price.stripe_price_id to price.payment_provider_id

Revision ID: d2790ff97a70
Revises: c809272a30b5
Create Date: 2021-10-20 20:21:28.458536+00:00

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'd2790ff97a70'
down_revision = 'c809272a30b5'
branch_labels = None
depends_on = None

PRICE_TABLE = 'price'
OLD_COL_NM = 'stripe_price_id'
NEW_COL_NM = 'payment_provider_id'


def upgrade():
    with op.batch_alter_table(PRICE_TABLE) as batch_op:
        batch_op.alter_column(
            OLD_COL_NM,
            new_column_name=NEW_COL_NM
        )


def downgrade():
    with op.batch_alter_table(PRICE_TABLE) as batch_op:
        batch_op.alter_column(
            NEW_COL_NM,
            new_column_name=OLD_COL_NM
        )
