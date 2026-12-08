
"""tambah kolom judul pada item

Revision ID: 4410526974ad
Revises: 4af9f1832a7b
Create Date: 2026-12-08 19:13:10.427536

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = '4410526974ad'
down_revision: Union[str, Sequence[str], None] = '4af9f1832a7b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Menambahkan kolom judul sementara boleh NULL
    op.add_column(
        'item',
        sa.Column('judul', sa.String(length=100), nullable=True)
    )

    # Mengisi judul untuk data lama menggunakan kode_alat
    op.execute("UPDATE item SET judul = kode_alat WHERE judul IS NULL")

    # Mengubah kolom judul menjadi NOT NULL
    op.alter_column(
        'item',
        'judul',
        existing_type=sa.String(length=100),
        nullable=False
    )


def downgrade() -> None:
    op.drop_column('item', 'judul')
