# Langkah 3 — Flask: Server Data (belum menyentuh Vue)

## Di mana filenya
Server sudah tersedia di folder **`backend/`** di root proyek (folder step ini hanya catatan):
- `backend/app.py` — endpoint `/api/produk` (baca JSON) dan `/api/produk-csv` (baca CSV, keluarkan JSON).
- `backend/data/produk.json` — 6 produk (termasuk 1 yang stok habis).
- `backend/data/produk.csv` — data yang sama, format CSV.
- `backend/requirements.txt` — dependensi Python.

## Cara menjalankan
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Lalu buka http://localhost:5000/api/produk di browser → harus tampil JSON.

## Konsep yang diajarkan
- **API & endpoint:** "jendela pelayanan" server; `/api/produk` adalah alamatnya.
- **CORS:** browser melarang halaman mengambil data lintas asal (beda port = beda asal) tanpa izin. `CORS(app)` = Flask mengirim header "aku izinkan".
- **CSV → JSON:** backend yang mengonversi; frontend hanya kenal JSON. Di CSV semua nilai berupa string → `int(...)` untuk id/harga/stok.
- Teks yang mengandung koma di CSV harus dibungkus tanda kutip (lihat kolom deskripsi).

## Tips presentasi
- Buka juga `/api/produk-csv` — hasilnya sama persis dengan `/api/produk`.
- Untuk demo error CORS nanti (langkah 4): komentar `CORS(app)` sementara, refresh app Vue, perlihatkan error di console — lalu kembalikan.
