
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas, crud
import os
import httpx
from dotenv import load_dotenv

load_dotenv()

LLM_BASE_URL = os.getenv("LLM_BASE_URL")
LLM_MODEL = os.getenv("LLM_MODEL")
LLM_API_KEY = os.getenv("LLM_API_KEY")

# ROUTER ITEM
router = APIRouter(
    prefix="/item",
    tags=["Item"]
)


# GET: Menampilkan semua item
@router.get("/", response_model=list[schemas.ItemResponse])
def get_items(db: Session = Depends(get_db)):
    return crud.get_all_items(db)


# GET: Menampilkan item berdasarkan ID
@router.get("/{item_id}", response_model=schemas.ItemResponse)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.get_item_by_id(db, item_id)

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item tidak ditemukan"
        )

    return item

# POST: Menambahkan item
@router.post("/", response_model=schemas.ItemResponse, status_code=201)
def create_item(data: schemas.ItemCreate, db: Session = Depends(get_db)):
    kategori = db.query(models.Kategori).filter(
        models.Kategori.id == data.kategori
    ).first()

    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan"
        )

    return crud.create_item(db, data)


# PUT: Mengubah item
@router.put("/{item_id}", response_model=schemas.ItemResponse)
def update_item(
    item_id: int,
    data: schemas.ItemUpdate,
    db: Session = Depends(get_db)
):
    item = crud.get_item_by_id(db, item_id)

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item tidak ditemukan"
        )

    kategori = db.query(models.Kategori).filter(
        models.Kategori.id == data.kategori
    ).first()

    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan"
        )

    return crud.update_item(db, item_id, data)


# DELETE: Menghapus item
@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = crud.delete_item(db, item_id)

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Item tidak ditemukan"
        )

    return {"message": "Item berhasil dihapus"}

kategori_router = APIRouter(
    prefix="/kategori",
    tags=["Kategori"]
)


# GET: Menampilkan semua kategori
@kategori_router.get("/", response_model=list[schemas.KategoriResponse])
def get_kategori(db: Session = Depends(get_db)):
    return crud.get_all_kategori(db)


# GET: Menampilkan kategori berdasarkan ID
@kategori_router.get("/{kategori_id}", response_model=schemas.KategoriResponse)
def get_kategori_by_id(kategori_id: int, db: Session = Depends(get_db)):
    kategori = crud.get_kategori_by_id(db, kategori_id)

    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan"
        )

    return kategori


# POST: Menambahkan kategori
@kategori_router.post("/", response_model=schemas.KategoriResponse, status_code=201)
def create_kategori(data: schemas.KategoriCreate, db: Session = Depends(get_db)):
    return crud.create_kategori(db, data)


# PUT: Mengubah kategori
@kategori_router.put("/{kategori_id}", response_model=schemas.KategoriResponse)
def update_kategori(
    kategori_id: int,
    data: schemas.KategoriUpdate,
    db: Session = Depends(get_db)
):
    kategori = crud.get_kategori_by_id(db, kategori_id)

    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan"
        )

    return crud.update_kategori(db, kategori_id, data)


# DELETE: Menghapus kategori
@kategori_router.delete("/{kategori_id}")
def delete_kategori(kategori_id: int, db: Session = Depends(get_db)):
    kategori = crud.delete_kategori(db, kategori_id)

    if kategori is None:
        raise HTTPException(
            status_code=404,
            detail="Kategori tidak ditemukan"
        )

    return {"message": "Kategori berhasil dihapus"}

#endpoint post
@router.post(
    "/saran-kategori",
    response_model=schemas.SaranKategoriResponse
)
async def saran_kategori(data: schemas.SaranKategoriRequest):

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                f"{LLM_BASE_URL.rstrip('/')}/chat/completions",
                headers={
                    "Authorization": f"Bearer {LLM_API_KEY}"
                },
                json={
                    "model": LLM_MODEL,
                    "messages": [
                        {
                            "role": "system",
                            "content": (
                                "Kamu adalah asisten inventaris "
                                "laboratorium. Tugasmu memberikan "
                                "saran kategori barang berdasarkan "
                                "nama dan deskripsi barang. "
                                "Jawab hanya dalam format JSON "
                                "dengan atribut kategori dan alasan."
                            )
                        },
                        {
                            "role": "user",
                            "content": (
                                f"Nama barang: {data.judul}. "
                                f"Deskripsi: {data.deskripsi}"
                            )
                        }
                    ],
                    "response_format": {
                        "type": "json_object"
                    }
                }
            )

            response.raise_for_status()

            hasil = response.json()["choices"][0]["message"]["content"]

            return schemas.SaranKategoriResponse.model_validate_json(
                hasil
            )

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Gagal memproses saran kategori dari AI"
        )