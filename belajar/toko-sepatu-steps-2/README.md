# Toko Sepatu — Proyek Pendamping Tutorial (Bagian 8 & 9)

Ini adalah **proyek Vite + Vue 3 yang siap dijalankan**, sekaligus kumpulan file **langkah demi langkah (step 0–6)** untuk presentasi/tutoring sesuai `tutorial.md` Bagian 8 (landing + Flask) dan Bagian 9 (dashboard ala email). Tidak perlu `npm create vite` — semua scaffold sudah disiapkan, termasuk alias `@` di `vite.config.js`, gambar hero (`src/assets/hero-bg.jpg`), dan foto product (`public/sepatu_*.jpg`).

## Menjalankan (urutannya penting!)

```bash
# Terminal 1 — frontend (Vue), dari folder proyek ini
npm install               # SEKALI SAJA — wajib, sebelum npm run dev!
npm run dev               # buka http://localhost:5173 (atau port berikutnya)

# Terminal 2 — backend (mulai dipakai di step 3)
cd backend
pip install -r requirements.txt   # sekali saja
python app.py                     # http://localhost:5000/api/products
```

> Muncul **`'vite' is not recognized`**? → `npm install` belum dijalankan di folder ini.
> Muncul **`Port 5173 is in use, trying another one...`**? → tidak masalah; Vite pindah port sendiri dan fetch ke Flask tetap aman (port frontend bebas, yang penting Flask di 5000).

## Struktur

```
toko-sepatu-steps/
├── README.md
├── tutorial.md                  ← materi lengkap Bagian 1–9
├── package.json                 ┐
├── vite.config.js               │  proyek Vite + Vue 3
│   (alias '@' → src/)           │  (Bootstrap CDN sudah di-link
├── index.html                   │   di index.html)
├── public/                      │  foto product — dilayani apa adanya
│   └── sepatu_1..6.jpg          │  (mis. /sepatu_1.jpg)
├── src/                         │
│   ├── main.js                  │
│   ├── assets/hero-bg.jpg       │  gambar background hero
│   ├── App.vue                  ←  posisi awal = STEP 0
│   └── components/
│       └── ProductCard.vue      ←  komponen card (dipakai mulai step 2,
│                                    versi +emit 'pilih' ada di step-6-dashboard/)
├── backend/                     ←  server Flask (dipakai mulai step 3)
│   ├── app.py                   ←  /api/products dan /api/products-csv
│   ├── requirements.txt
│   └── data/ (products.json, products.csv)
├── step-0-start/         (App.vue + CATATAN.md)
├── step-1-hero/          (App.vue + CATATAN.md)
├── step-2-cards-dummy/   (App.vue + components/ProductCard.vue + CATATAN.md)
├── step-3-flask-backend/ (CATATAN.md — file backend sudah di /backend)
├── step-4-fetch-data/    (App.vue + CATATAN.md)
├── step-5-search-cart/   (App.vue + CATATAN.md)
└── step-6-dashboard/     (App.vue + components/ProductCard.vue + CATATAN.md — Bagian 9)
```

## Cara pakai saat presentasi

Intinya: **satu-satunya file yang kamu timpa adalah `src/App.vue`** (plus menjalankan backend di step 3, dan menimpa `ProductCard.vue` di step 6):

| Langkah | Aksi | Konsep (tutorial) |
|---|---|---|
| 0 | posisi awal — `src/App.vue` sudah berisi kerangka | 8.1 struktur proyek, global vs scoped style |
| 1 | timpa `src/App.vue` dengan `step-1-hero/App.vue` | 8.2 hero + background image + `@media` |
| 2 | timpa `src/App.vue` dengan `step-2-cards-dummy/App.vue` — `ProductCard.vue` sudah tersedia di `src/components/` | 8.3 component, props + default, `v-for`, emit |
| 3 | jalankan backend (terminal 2) — tidak ada perubahan di sisi Vue | 8.4 API, CORS, CSV→JSON |
| 4 | timpa `src/App.vue` dengan `step-4-fetch-data/App.vue` | 8.5 fetch, async/await, loading/error state |
| 5 | timpa `src/App.vue` dengan `step-5-search-cart/App.vue` | 8.6 `v-model`, computed, keranjang |
| 6 | timpa `src/App.vue` dengan `step-6-dashboard/App.vue` **dan** `src/components/ProductCard.vue` dengan `step-6-dashboard/ProductCard.vue` | 9.1–9.3 grid, nav-tabs, master–detail |

Tiap folder step punya `CATATAN.md`: daftar perubahan + poin ngajar + tips demo — bacakan dulu, baru tempel kodenya.

> **Ingin langsung lihat hasil akhir (dashboard ala email)?** Salin `step-6-dashboard/App.vue` + `step-6-dashboard/ProductCard.vue` ke `src/` (masing-masing ke tempatnya) dan jalankan backend-nya.
> **Ingin kembali ke landing page Bagian 8?** Salin `step-5-search-cart/App.vue` dan `step-2-cards-dummy/components/ProductCard.vue` ke tempat asalnya.

## Kalau macet

| Gejala | Solusi |
|---|---|
| `'vite' is not recognized as an internal or external command` | `npm install` belum dijalankan di folder proyek ini — jalankan dulu (sekali saja) |
| `npm error code ENOENT ... package.json` | kamu menjalankan npm di folder yang salah — pastikan di dalam folder proyek ini (yang ada `package.json`-nya), bukan di dalam `step-*/` atau `backend/` |
| `Port 5173 is in use, trying another one...` | tidak fatal — Vite otomatis pilih port lain (5174 dst.); atau matikan dev server lama (Ctrl+C). Di Windows/MSYS bisa juga: `taskkill //F //IM node.exe` — hati-hati, ini mematikan SEMUA proses Node |
| Console: `blocked by CORS policy` | pastikan `flask-cors` terpasang & `CORS(app)` aktif, restart Flask |
| `fetch failed` / connection refused | Flask belum jalan — `cd backend && python app.py` |
| Cards kosong tapi tidak error | bandingkan nama field (`name`, `image`, ...) dengan `backend/data/products.json` |
| Tabs kategori cuma "Semua" | data belum datang dari Flask — cek terminal 2 dan `/api/products` di browser |
| Klik kartu tidak memilih | pastikan `ProductCard.vue` versi step-6 (punya `emit('pilih')`), bukan versi lama |
| Dua kartu berbingkai kuning sekaligus | `name` di data tidak unik — buat unik atau ganti `:key`/perbandingan ke field `id` |
| Gambar product tidak muncul | pastikan file `sepatu_N.jpg` ada di folder `public/` dan field `image` berisi nama file yang sama |
| Gambar hero tidak muncul | gambar hero hanya dipakai di step 0–5 (landing); di step 6 layout sudah jadi dashboard |
| Mac: port 5000 dipakai AirPlay | ganti `port=5001` di `app.py` + URL fetch di `App.vue` |

## Tips presentasi

- **Langkah 0:** demo global vs scoped — tambah `color: red` di blok `<style>` global → semua teks merah; hapus lagi.
- **Langkah 1:** kecilkan jendela browser (atau F12 → mode device) → perlihatkan `@media` bekerja. Ganti `cover` → `contain` sebentar untuk melihat bedanya.
- **Langkah 2:** buka Console (F12), klik tombol "Beli" → perlihatkan emit bekerja. Tambah 1 object di `products` → kartu baru muncul otomatis. Untuk demo "membuat komponen dari nol": hapus `src/components/ProductCard.vue`, lalu buat ulang dengan isi dari `step-2-cards-dummy/components/ProductCard.vue`.
- **Langkah 3:** buka `/api/products` langsung di browser → "ini API pertama kita". Demo error CORS: komentar `CORS(app)` sebentar.
- **Langkah 4:** matikan Flask (Ctrl+C) lalu refresh browser → demo tampilan error state; nyalakan lagi → product kembali.
- **Langkah 5:** ketik di kolom pencarian → cards terfilter live tanpa tombol apa pun (computed). Klik "Beli" → badge keranjang bertambah (emit → state → reactivity).
- **Langkah 6 (Bagian 9):** sebelum menempel kode, jalankan dulu `grid-playground.html` dari tutorial 6.3 bila ada waktu. Setelah dashboard jadi: ganti `col-lg-8` → `col-lg-6` live; kecilkan jendela < 992px → galeri & detail menumpuk; klik Nike 1 lalu pindah tab → panel kanan tetap menampilkan Nike 1 (state vs filter — mirip email client).
