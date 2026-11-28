# Langkah 3 — Flask: Server Data (belum menyentuh Vue)

## Di mana filenya
Server sudah tersedia di folder **`backend/`** di root proyek (folder step ini hanya catatan):
- `backend/app.py` — endpoint `/api/products` (baca JSON) dan `/api/products-csv` (baca CSV, keluarkan JSON).
- `backend/data/products.json` — 6 product (termasuk "Nike 2" yang stok habis).
- `backend/data/products.csv` — data yang sama, format CSV.
- `backend/requirements.txt` — dependensi Python.

## Cara menjalankan
```bash
cd backend
pip install -r requirements.txt
python app.py
```
Lalu buka http://localhost:5000/api/products di browser → harus tampil JSON.

## Konsep yang diajarkan
- **API & endpoint:** "jendela pelayanan" server; `/api/products` adalah alamatnya.
- **CORS:** browser melarang halaman mengambil data lintas asal (beda port = beda asal) tanpa izin. `CORS(app)` = Flask mengirim header "aku izinkan".
- **CSV → JSON:** backend yang mengonversi; frontend hanya kenal JSON. Di CSV semua nilai string → `int(...)` untuk harga/stock/rating, dan `== "true"` untuk bestSeller (CSV tidak punya tipe boolean!).
- Field `image` hanya nama file — browser memintanya dari server Vue (folder `public/`), bukan dari Flask.

## Tips presentasi
- Buka juga `/api/products-csv` — hasilnya sama persis dengan `/api/products`.
- Untuk demo error CORS nanti (langkah 4): komentar `CORS(app)` sementara, refresh app Vue, perlihatkan error di console — lalu kembalikan.
