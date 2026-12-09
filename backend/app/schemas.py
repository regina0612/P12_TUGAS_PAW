
from pydantic import BaseModel, ConfigDict


class ItemCreate(BaseModel):
    kategori: int
    kode_alat: str
    jumlah: int
    kondisi: str
    judul: str


class ItemUpdate(BaseModel):
    kategori: int
    kode_alat: str
    jumlah: int
    kondisi: str
    judul: str


class ItemResponse(BaseModel):
    id: int
    kategori: int
    kode_alat: str
    jumlah: int
    kondisi: str
    judul: str

    model_config = ConfigDict(from_attributes=True)


class KategoriCreate(BaseModel):
    kategori: str
    deskripsi: str


class KategoriResponse(BaseModel):
    id: int
    kategori: str
    deskripsi: str

    model_config = ConfigDict(from_attributes=True)

class KategoriUpdate(BaseModel):
    kategori: str
    deskripsi: str

# Request untuk saran kategori AI
class SaranKategoriRequest(BaseModel):
    judul: str
    deskripsi: str


# Response hasil saran kategori AI
class SaranKategoriResponse(BaseModel):
    kategori: str
    alasan: str