# Langkah 2 — Komponen ProductCard + Data Dummy

## Apa yang berubah dari Langkah 1
- `src/App.vue`: import `ProductCard` (lewat `@/components/...`), state `products` berisi 2 item dummy, `.product-list` diisi `v-for`.
- Komponen `src/components/ProductCard.vue` — filenya **sudah tersedia** di proyek. Untuk demo "membuat komponen dari nol": hapus file itu, lalu buat ulang dengan isi dari `step-2-cards-dummy/components/ProductCard.vue`.

## Konsep yang diajarkan
- **Component:** 1 file `.vue` = 1 komponen; resep *import → pakai sebagai tag* (Bagian 7.5).
- **Props per-field + default:** `image/name/harga` wajib (`required: true`); `stock/rating/bestSeller` punya `default`. Item "Adidas 1" sengaja tidak punya field itu → badge merah "Habis", tombol mati, bintang hilang. **Data tidak lengkap ≠ crash.**
- **`v-for` + `:key`** → render daftar (key pakai `s.name` karena unik di data ini).
- **`ref()`** untuk `products` — nanti diisi ulang dari server.
- **`emit('beli', name)`** → buka Console (F12), klik "Beli", lihat nama tercetak.
- Kecil-kecil tapi keren: `'★'.repeat(rating)` dan `harga.toLocaleString('id-ID')` (25000 → 25.000).
- **Flexbox:** `.product-list` = `display: flex; gap; flex-wrap; justify-content: center`.

## Hasil yang diharapkan
Hero + 2 kartu: "Nike 1" (badge BEST SELLER, badge hijau "Stok: 5", tombol aktif) dan "Adidas 1" (badge merah "Habis", tombol mati). Foto dibaca dari folder `public/`.

## Tips presentasi
Tambah 1 object baru di `products` → kartu baru muncul otomatis (wow moment reaktivitas). Hapus `bestSeller: true` dari Nike 1 → badge BEST SELLER hilang.
