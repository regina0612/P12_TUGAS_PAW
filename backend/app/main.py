
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router, kategori_router

app = FastAPI(title="API Inventaris Lab Komputer")

# Konfigurasi CORS agar frontend bisa mengakses backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
app.include_router(kategori_router)


@app.get("/")
def home():
    return {"message": "API INVEN LAB berhasil dijalankan"}
