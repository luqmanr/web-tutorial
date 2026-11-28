# Langkah 0 — Titik Awal (Kerangka App.vue)

## Posisi sekarang
`src/App.vue` di proyek ini **sudah** berisi kerangka awal (hero-section + product-section), dan `index.html` sudah memuat Bootstrap CDN. Jadi cukup `npm install && npm run dev`.

## Apa yang diperlihatkan ke peserta
- Struktur proyek: `index.html` → `src/main.js` → `src/App.vue` (rantai render, ingat Bagian 7.2).
- Kerangka App.vue: `.hero-section` membungkus `.product-section` — bentuk ini dipertahankan sampai step 5 (Bagian 8); di step-6 (Bagian 9) layout berubah total menjadi dashboard ala email.
- Dua blok style: `<style>` global vs `<style scoped>`.
- `lang="ts"`: kita menulis TypeScript tanpa anotasi — sama seperti JS biasa (pintu terbuka, dipakai serius di step 4).
- Hot reload: simpan file → browser berubah seketika.

## Hasil yang diharapkan
Browser (http://localhost:5173) menampilkan hero gelap "Ini aplikasi Vue Luqman" + teks abu-abu "Daftar product akan muncul di sini." — tanpa error.

## Tips presentasi
Demo global vs scoped: tambahkan `color: red;` di dalam `body { ... }` blok global → SEMUA teks jadi merah. Hapus lagi, lalu coba taruh `color: red;` di `.hero-section` (scoped) — hanya hero yang berubah.
