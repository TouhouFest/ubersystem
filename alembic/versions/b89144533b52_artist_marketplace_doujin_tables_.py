"""Artist Marketplace doujin tables extension

Revision ID: b89144533b52
Revises: 3e480aa800f4
Create Date: 2026-12-02 01:41:37.617763

"""


# revision identifiers, used by Alembic.
revision = 'b89144533b52'
down_revision = '3e480aa800f4'
branch_labels = None
depends_on = None

from alembic import op
import sqlalchemy as sa


def upgrade():
    op.add_column('artist_marketplace_application', sa.Column('table_number', sa.Unicode(), server_default='', nullable=True))
    op.add_column('artist_marketplace_application', sa.Column('selling_nsfw', sa.Boolean(), nullable=False))
    op.add_column('artist_marketplace_application', sa.Column('categories', sa.Unicode(), server_default='', nullable=False))
    op.add_column('artist_marketplace_application', sa.Column('categories_text', sa.Unicode(), server_default='', nullable=True))
    op.add_column('artist_marketplace_application', sa.Column('description', sa.Unicode(), server_default='', nullable=False))
    op.add_column('artist_marketplace_application', sa.Column('shift_preference', sa.Unicode(), server_default='', nullable=True))
    op.add_column('artist_marketplace_application', sa.Column('allocated_shift', sa.Integer(), nullable=True))
    op.add_column('artist_marketplace_application', sa.Column('has_english_attestation', sa.Boolean(), nullable=False))
    op.add_column('artist_marketplace_application', sa.Column('no_ai_attestation', sa.Boolean(), nullable=False))
    op.alter_column('artist_marketplace_application', 'tax_number',
               existing_type=sa.VARCHAR(),
               nullable=True,
               existing_server_default=sa.text("''::character varying"))


def downgrade():
    op.alter_column('artist_marketplace_application', 'tax_number',
               existing_type=sa.VARCHAR(),
               nullable=False,
               existing_server_default=sa.text("''::character varying"))
    op.drop_column('artist_marketplace_application', 'no_ai_attestation')
    op.drop_column('artist_marketplace_application', 'has_english_attestation')
    op.drop_column('artist_marketplace_application', 'allocated_shift')
    op.drop_column('artist_marketplace_application', 'shift_preference')
    op.drop_column('artist_marketplace_application', 'description')
    op.drop_column('artist_marketplace_application', 'categories_text')
    op.drop_column('artist_marketplace_application', 'categories')
    op.drop_column('artist_marketplace_application', 'selling_nsfw')
    op.drop_column('artist_marketplace_application', 'table_number')
