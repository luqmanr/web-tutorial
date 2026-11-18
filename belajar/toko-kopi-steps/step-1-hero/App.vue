<script setup>
// Langkah 1: baru template + CSS custom, belum ada logika JavaScript.
</script>

<template>
  <header class="hero">
    <div class="hero-emoji">☕</div>
    <h1 class="hero-title">Kopi Kita</h1>
    <p class="hero-sub">Kopi pilihan petani lokal, harga bersahabat.</p>
    <a href="#produk" class="btn btn-warning btn-lg">Lihat Produk</a>
  </header>
</template>

<style scoped>
.hero {
  min-height: 75vh;
  display: flex;
  flex-direction: column;
  justify-content: center;   /* pusat vertikal */
  align-items: center;       /* pusat horizontal */
  text-align: center;
  padding: 3rem 1.5rem;
  background: linear-gradient(135deg, #2b1a12, #7f5539);
  color: #ffffff;
}
.hero-emoji  { font-size: 4rem; }
.hero-title  { font-size: 3rem; font-weight: 800; }
.hero-sub    { font-size: 1.25rem; opacity: 0.85; margin-bottom: 1.5rem; }

/* Responsive: layar kecil → font mengecil */
@media (max-width: 576px) {
  .hero-title { font-size: 2rem; }
}
</style>
