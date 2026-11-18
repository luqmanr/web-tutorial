# Langkah 2 — Komponen KartuProduk + Data Dummy

## Apa yang berubah dari Langkah 1
- `src/App.vue`: import `KartuProduk`, tambah `<main>` berisi grid + `v-for` dari `produkDummy`.
- Komponen `src/components/KartuProduk.vue` — file-nya **sudah tersedia** di proyek. Untuk mendemokan "membuat komponen dari nol": hapus file itu, lalu buat ulang dengan isi dari `step-2-cards-dummy/components/KartuProduk.vue`.

## Konsep yang diajarkan
- **Component:** 1 file `.vue` = 1 komponen; resepnya *import → pakai sebagai tag* (Bagian 7.5).
- **Props satu object:** `:produk="item"` — variasi dari props terpisah di Bagian 7.
- **`v-for` + `:key`** → render daftar; **`row-cols-*`** → grid responsif Bootstrap (1 kolom HP, 2 tablet, 3 desktop).
- **Array dummy TANPA `ref`** — karena tidak akan berubah. `ref` hanya untuk data reaktif (Bagian 7.3).
- **`emit('beli', produk)`** → buka Console (F12), klik "Beli", lihat object produk tercetak.
- **Ternary di badge** → stok 0 otomatis jadi merah "Habis".
- `toLocaleString('id-ID')` → `45000` tampil sebagai `45.000`.

## Hasil yang diharapkan
Hero + 2 kartu: satu berbadge hijau "Stok: 12", satu merah "Habis".

## Tips presentasi
Tambahkan 1 object baru di `produkDummy` → kartu baru muncul otomatis. Ini "wow moment" reaktivitas.
