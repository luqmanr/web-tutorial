# Toko Kopi — Proyek Pendamping Tutorial (Bagian 8)

Ini adalah **proyek Vite + Vue 3 yang siap dijalankan**, sekaligus kumpulan file **langkah demi langkah (step 0–5)** untuk presentasi/tutoring sesuai Bagian 8 `tutorial.md`. Tidak perlu `npm create vite` — semua scaffold sudah disiapkan.

## Menjalankan (butuh 2 terminal)

```bash
# Terminal 1 — frontend (Vue), dari folder proyek ini
npm install               # sekali saja
npm run dev               # buka http://localhost:5173

# Terminal 2 — backend (mulai step 3)
cd backend
pip install -r requirements.txt   # sekali saja
python app.py                     # http://localhost:5000/api/produk
```

## Struktur

```
toko-kopi-steps/
├── README.md
├── tutorial.md                  ← materi lengkap Bagian 1–8
├── package.json                 ┐
├── vite.config.js               │  proyek Vite + Vue 3
├── index.html                   │  (Bootstrap CDN sudah di-link)
├── src/                         │
│   ├── main.js                  │
│   ├── App.vue                  ←  posisi awal = STEP 0
│   └── components/
│       └── KartuProduk.vue      ←  komponen card (dipakai mulai step 2)
├── backend/                     ←  server Flask (dipakai mulai step 3)
│   ├── app.py
│   ├── requirements.txt
│   └── data/ (produk.json, produk.csv)
├── step-0-start/CATATAN.md
├── step-1-hero/        (App.vue + CATATAN.md)
├── step-2-cards-dummy/ (App.vue + components/KartuProduk.vue + CATATAN.md)
├── step-3-flask-backend/ (CATATAN.md — file backend sudah di /backend)
├── step-4-fetch-data/  (App.vue + CATATAN.md)
└── step-5-search-cart/ (App.vue + CATATAN.md)
```

## Cara pakai saat presentasi

Intinya: **satu-satunya file yang kamu timpa adalah `src/App.vue`** (plus menjalankan backend di step 3):

| Langkah | Aksi | Konsep (tutorial) |
|---|---|---|
| 0 | posisi awal — `src/App.vue` sudah berisi titik awal | 8.1 struktur proyek |
| 1 | timpa `src/App.vue` dengan `step-1-hero/App.vue` | 8.2 hero + CSS custom |
| 2 | timpa `src/App.vue` dengan `step-2-cards-dummy/App.vue` — `KartuProduk.vue` sudah tersedia di `src/components/` | 8.3 component, props, `v-for`, emit |
| 3 | jalankan backend (terminal 2) — tidak ada perubahan di sisi Vue | 8.4 API, CORS, CSV→JSON |
| 4 | timpa `src/App.vue` dengan `step-4-fetch-data/App.vue` | 8.5 fetch, async/await, loading/error state |
| 5 | timpa `src/App.vue` dengan `step-5-search-cart/App.vue` | 8.6 `v-model`, computed, keranjang |

Tiap folder step punya `CATATAN.md`: daftar perubahan + poin ngajar + tips demo — bacakan dulu, baru tempel kodenya.

> **Ingin langsung lihat hasil akhir?** Salin isi `step-5-search-cart/App.vue` ke `src/App.vue` dan jalankan backend-nya.

## Kalau macet

| Gejala | Solusi |
|---|---|
| `npm error code ENOENT ... package.json` | kamu menjalankan npm di folder yang salah — pastikan di dalam folder proyek ini (yang ada `package.json`-nya), bukan di dalam `step-*/` |
| Console: `blocked by CORS policy` | pastikan `flask-cors` terpasang & `CORS(app)` aktif, restart Flask |
| `fetch failed` / connection refused | Flask belum jalan — `cd backend && python app.py` |
| Cards kosong tapi tidak error | bandingkan nama field (`nama`, `gambar`, ...) dengan `backend/data/produk.json` |
| Mac: port 5000 dipakai AirPlay | ganti `port=5001` di `app.py` + URL fetch di `App.vue` |

## Tips presentasi

- **Langkah 2:** buka Console (F12), klik tombol "Beli" → perlihatkan emit bekerja. Tambah 1 object di `produkDummy` → kartu baru muncul otomatis. Untuk demo "membuat komponen dari nol": hapus `src/components/KartuProduk.vue`, lalu buat ulang dengan isi dari `step-2-cards-dummy/components/KartuProduk.vue`.
- **Langkah 3:** buka `/api/produk` langsung di browser → "ini API pertama kita". Demo error CORS: komentar `CORS(app)` sebentar.
- **Langkah 4:** matikan Flask (Ctrl+C) lalu refresh browser → demo tampilan error state; nyalakan lagi → produk kembali.
- **Langkah 5:** ketik di kolom pencarian → cards terfilter live tanpa tombol apa pun (computed). Klik "Beli" → badge keranjang bertambah (emit → state → reactivity).
