
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base


class Kategori(Base):
    __tablename__ = "kategori"

    id = Column(Integer, primary_key=True, index=True)
    kategori = Column(String, nullable=False, unique=True)
    deskripsi = Column(String, nullable=False)

    items = relationship("Item", back_populates="kategori_relasi")


class Item(Base):
    __tablename__ = "item"

    id = Column(Integer, primary_key=True, index=True)
    kategori = Column(Integer, ForeignKey("kategori.id"), nullable=False)
    kode_alat = Column(String(20), nullable=False, unique=True)
    jumlah = Column(Integer, nullable=False)
    kondisi = Column(String(50), nullable=False)
    judul = Column(String(100), nullable=False)

    kategori_relasi = relationship(
        "Kategori", back_populates="items"
    )
