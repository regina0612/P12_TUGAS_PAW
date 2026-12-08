
"""sesuaikan kolom kategori dan item

Revision ID: 4af9f1832a7b
Revises: 9b91aa761317
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '4af9f1832a7b'
down_revision: Union[str, Sequence[str], None] = '9b91aa761317'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Lepaskan constraint lama
    op.drop_constraint(
        'item_kategori_id_fkey',
        'item',
        type_='foreignkey'
    )

    op.drop_constraint(
        'kategori_nama_kategori_key',
        'kategori',
        type_='unique'
    )

    # Ubah nama kolom tanpa menghapus data
    op.alter_column(
        'kategori',
        'nama_kategori',
        new_column_name='kategori',
        existing_type=sa.String(length=50),
        existing_nullable=False
    )

    op.alter_column(
        'item',
        'kategori_id',
        new_column_name='kategori',
        existing_type=sa.Integer(),
        existing_nullable=False
    )

    # Isi deskripsi yang NULL sebelum menjadikannya NOT NULL
    op.execute(
        "UPDATE kategori SET deskripsi = '' WHERE deskripsi IS NULL"
    )

    op.alter_column(
        'kategori',
        'deskripsi',
        existing_type=sa.String(length=255),
        nullable=False
    )

    # Buat constraint baru
    op.create_unique_constraint(
        'kategori_kategori_key',
        'kategori',
        ['kategori']
    )

    op.create_foreign_key(
        'item_kategori_fkey',
        'item',
        'kategori',
        ['kategori'],
        ['id']
    )


def downgrade() -> None:
    # Lepaskan constraint baru
    op.drop_constraint(
        'item_kategori_fkey',
        'item',
        type_='foreignkey'
    )

    op.drop_constraint(
        'kategori_kategori_key',
        'kategori',
        type_='unique'
    )

    # Kembalikan nama kolom
    op.alter_column(
        'kategori',
        'kategori',
        new_column_name='nama_kategori',
        existing_type=sa.String(),
        existing_nullable=False
    )

    op.alter_column(
        'item',
        'kategori',
        new_column_name='kategori_id',
        existing_type=sa.Integer(),
        existing_nullable=False
    )

    op.alter_column(
        'kategori',
        'deskripsi',
        existing_type=sa.String(length=255),
        nullable=True
    )

    # Kembalikan constraint lama
    op.create_unique_constraint(
        'kategori_nama_kategori_key',
        'kategori',
        ['nama_kategori']
    )

    op.create_foreign_key(
        'item_kategori_id_fkey',
        'item',
        'kategori',
        ['kategori_id'],
        ['id']
    )
