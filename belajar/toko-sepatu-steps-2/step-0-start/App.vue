<template>

  <div class="hero-section">
    <h1>Ini aplikasi Vue Luqman</h1>
    <p>Ini adalah lorem ipsum</p>

    <div class="product-section">
      <h2>List Product</h2>
      <p class="placeholder">Daftar product akan muncul di sini.</p>
    </div>
  </div>

</template>

<script setup lang="ts">
// Titik awal (step 0) — kerangka aplikasi, belum ada logika.
//
// Perhatikan dua hal baru dibanding Bagian 7:
// 1. lang="ts"       → kita boleh menulis TypeScript (tanpa wajib pakai tipenya)
// 2. import '@/...'  → alias ke folder src/ (aturannya ada di vite.config.js)
//
// Saat presentasi, timpa isi file ini dengan App.vue dari folder step:
//   step-1-hero → step-2-cards-dummy → step-4-fetch-data → step-5-search-cart
//   → step-6-dashboard   (Bagian 9 — dashboard ala email)
// (step-3 murni backend — jalankan folder /backend, tidak menyentuh file ini)
//
// Ingin langsung lihat hasil akhir (dashboard)? Salin isi step-6-dashboard/App.vue ke sini.
// Ingin kembali ke landing page Bagian 8? Salin isi step-5-search-cart/App.vue.
</script>

<style>
/* GLOBAL (tanpa 'scoped') — berlaku ke SELURUH aplikasi */
body {
  font-family: Arial, Helvetica, sans-serif;
}
</style>

<style scoped>
/* SCOPED — hanya berlaku untuk komponen ini */
.hero-section {
  background-color: rgb(14, 14, 17);
  color: #fff;
  text-align: center;
  padding: 2rem;
  border-radius: 12px;
  margin-bottom: 2rem;
}

.product-section {
  text-align: center;
}

.placeholder {
  color: #aaa;
}
</style>
