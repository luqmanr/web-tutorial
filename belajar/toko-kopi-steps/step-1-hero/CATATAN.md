# Langkah 1 — Hero Section (CSS Custom)

## Apa yang berubah dari Langkah 0
- `<template>`: ditambah `<header class="hero">` (emoji, judul, tagline, tombol CTA).
- `<style scoped>`: ditambah style hero — murni CSS custom, belum pakai Bootstrap di sini.

## Konsep CSS yang diajarkan
- `display: flex` + `justify-content` / `align-items` → memusatkan konten.
- `min-height: 75vh` → tinggi relatif layar (`vh` = viewport height).
- `linear-gradient(135deg, ...)` → background gradasi diagonal.
- `@media (max-width: 576px)` → responsive: font mengecil di layar HP.
- `scoped` → CSS hanya berlaku untuk komponen ini, tidak bocor ke komponen lain.

## Hasil yang diharapkan
Layar penuh gradasi cokelat, teks di tengah, tombol kuning "Lihat Produk" (satu-satunya class Bootstrap di langkah ini — tombol). Klik tombol scroll ke `#produk` (sementara belum ada isinya — tidak apa-apa).

## Variasi untuk diskusi
- Ganti emoji dengan SVG gratis dari unDraw / Heroicons (simpan di `src/assets/`).
- Overlay foto: `background: linear-gradient(rgba(43,26,18,0.7), rgba(43,26,18,0.7)), url('foto.jpg') center/cover;`
