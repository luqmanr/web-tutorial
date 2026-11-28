# Langkah 1 — Hero dengan Gambar Background

## Apa yang berubah dari Langkah 0
Hanya CSS `.hero-section`: ditambah `background-image` + `cover / center / no-repeat`, plus `@media` responsive. Tidak ada perubahan template/script.

## Konsep yang diajarkan
- `background-image: url('@/assets/hero-bg.jpg')` — alias `@` juga bekerja di CSS (diatur di `vite.config.js`).
- `background-size: cover` — gambar memenuhi kontainer (dipotong kalau perlu).
- `background-position: center` dan `background-repeat: no-repeat`.
- Folder `src/assets/` vs `public/` (rekap 8.1): gambar desain → assets; foto product → public.
- `@media (max-width: 576px)` — kunci responsive.

## Hasil yang diharapkan
Hero kini memakai foto (gelap, teks putih tetap terbaca); font judul mengecil di layar sempit.

## Tips presentasi
- Komentari `background-image` sebentar → kembali ke warna solid — tunjukkan gambar hanyalah "layer" di atas background-color.
- Ganti `cover` → `contain`, atau hapus `no-repeat` → perlihatkan kenapa properti itu perlu.
- Kecilkan jendela browser / F12 mode device → `@media` bekerja.
