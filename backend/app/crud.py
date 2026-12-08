from sqlalchemy.orm import Session
from app import models, schemas

# Menampilkan semua item
def get_all_items(db: Session):
    return db.query(models.Item).all()


# Menampilkan item berdasarkan ID
def get_item_by_id(db: Session, item_id: int):
    return db.query(models.Item).filter(
        models.Item.id == item_id
    ).first()


# Menambahkan item baru
def create_item(db: Session, item: schemas.ItemCreate):
    db_item = models.Item(
        kategori=item.kategori,
        kode_alat=item.kode_alat,
        jumlah=item.jumlah,
        kondisi=item.kondisi,
        judul=item.judul
    )

    db.add(db_item)
    db.commit()
    db.refresh(db_item)

    return db_item


# Mengubah data item
def update_item(
    db: Session,
    item_id: int,
    item: schemas.ItemUpdate
):
    db_item = get_item_by_id(db, item_id)

    if db_item is None:
        return None

    db_item.kategori = item.kategori
    db_item.kode_alat = item.kode_alat
    db_item.jumlah = item.jumlah
    db_item.kondisi = item.kondisi
    db_item.judul = item.judul

    db.commit()
    db.refresh(db_item)

    return db_item


# Menghapus item
def delete_item(db: Session, item_id: int):
    db_item = get_item_by_id(db, item_id)

    if db_item is None:
        return None

    db.delete(db_item)
    db.commit()

    return db_item


# =========================
# CRUD KATEGORI
# =========================

# Menampilkan semua kategori
def get_all_kategori(db: Session):
    return db.query(models.Kategori).all()


# Menampilkan kategori berdasarkan ID
def get_kategori_by_id(db: Session, kategori_id: int):
    return db.query(models.Kategori).filter(
        models.Kategori.id == kategori_id
    ).first()


# Menambahkan kategori baru
def create_kategori(db: Session, kategori: schemas.KategoriCreate):
    db_kategori = models.Kategori(
        kategori=kategori.kategori,
        deskripsi=kategori.deskripsi
    )

    db.add(db_kategori)
    db.commit()
    db.refresh(db_kategori)

    return db_kategori


# Mengubah data kategori
def update_kategori(
    db: Session,
    kategori_id: int,
    kategori: schemas.KategoriUpdate
):
    db_kategori = get_kategori_by_id(db, kategori_id)

    if db_kategori is None:
        return None

    db_kategori.kategori = kategori.kategori
    db_kategori.deskripsi = kategori.deskripsi

    db.commit()
    db.refresh(db_kategori)

    return db_kategori


# Menghapus kategori
def delete_kategori(db: Session, kategori_id: int):
    db_kategori = get_kategori_by_id(db, kategori_id)

    if db_kategori is None:
        return None

    db.delete(db_kategori)
    db.commit()

    return db_kategori
