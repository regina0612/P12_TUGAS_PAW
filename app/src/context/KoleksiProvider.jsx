
import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

// Alamat API FastAPI
const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

// Mengubah format data dari backend agar sesuai dengan frontend
function ubahKeFrontend(item, daftarKategori) {
  const kategori = daftarKategori.find(
    (k) => Number(k.id) === Number(item.kategori)
  )

  return {
    id: String(item.id),
    judul: item.judul,
    kategori: kategori ? kategori.kategori : String(item.kategori),
    kodeAlat: item.kode_alat,
    jumlah: item.jumlah,
    kondisi: item.kondisi
  }
}

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [kategori, setKategori] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  // Mengambil data item dan kategori dari API
  useEffect(() => {
    async function muat() {
      try {
        setLoading(true)
        setError(null)

        const [resItem, resKategori] = await Promise.all([
          fetch(`${API_URL}/item/`),
          fetch(`${API_URL}/kategori/`)
        ])

        if (!resItem.ok) {
          throw new Error('Gagal mengambil data inventaris')
        }

        if (!resKategori.ok) {
          throw new Error('Gagal mengambil data kategori')
        }

        const dataItem = await resItem.json()
        const dataKategori = await resKategori.json()

        setKategori(dataKategori)

        const itemFrontend = dataItem.map((item) =>
          ubahKeFrontend(item, dataKategori)
        )

        setItems(itemFrontend)
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }

    muat()
  }, [])

  // Menambahkan item melalui API
  const tambah = async (itembaru) => {
    try {
      setError(null)

      // Mencari ID kategori berdasarkan nama kategori
      const kategoriDipilih = kategori.find(
        (k) => k.kategori === itembaru.kategori
      )

      if (!kategoriDipilih) {
        throw new Error('Kategori tidak ditemukan di database')
      }

      const res = await fetch(`${API_URL}/item/`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          judul: itembaru.judul,
          kategori: kategoriDipilih.id,
          kode_alat: itembaru.kodeAlat,
          jumlah: Number(itembaru.jumlah),
          kondisi: itembaru.kondisi
        })
      })

      if (!res.ok) {
        throw new Error('Gagal menambahkan inventaris')
      }

      const data = await res.json()
      const itemBaru = ubahKeFrontend(data, kategori)

      setItems((koleksiLama) => [...koleksiLama, itemBaru])

      return itemBaru
    } catch (err) {
      setError(err.message)
      throw err
    }
  }

  // Menghapus item melalui API
  const hapus = async (id) => {
    try {
      setError(null)

      const res = await fetch(`${API_URL}/item/${id}`, {
        method: 'DELETE'
      })

      if (!res.ok) {
        throw new Error('Gagal menghapus inventaris')
      }

      setItems((koleksiLama) =>
        koleksiLama.filter((item) => Number(item.id) !== Number(id))
      )
    } catch (err) {
      setError(err.message)
      throw err
    }
  }

  return (
    <KoleksiContext.Provider
      value={{
        items,
        loading,
        error,
        tambah,
        hapus
      }}
    >
      {children}
    </KoleksiContext.Provider>
  )
}
