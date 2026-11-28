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
// STEP 1 — hero dengan gambar background.
// Belum ada logika; yang berubah hanya CSS .hero-section di bawah.
// Pastikan file hero-bg.jpg ada di src/assets/ (sudah disertakan di bundle ini).
</script>

<style>
/* GLOBAL — berlaku ke seluruh aplikasi */
body {
  font-family: Arial, Helvetica, sans-serif;
}
</style>

<style scoped>
/* SCOPED — hanya untuk komponen ini */
.hero-section {
  background-color: rgb(14, 14, 17);
  color: #fff;
  text-align: center;
  padding: 2rem;
  border-radius: 12px;
  margin-bottom: 2rem;

  /* Pengaturan Gambar Background */
  background-image: url('@/assets/hero-bg.jpg'); /* Atau path relatif: url('../assets/hero-bg.jpg') */
  background-size: cover;       /* Memastikan gambar menutupi seluruh kontainer */
  background-position: center;  /* Posisikan gambar tepat di tengah */
  background-repeat: no-repeat; /* Mencegah gambar diulang/tiled */
}

.product-section {
  text-align: center;
}

.placeholder {
  color: #ccc;
}

/* Responsive: font judul mengecil di layar HP */
@media (max-width: 576px) {
  .hero-section h1 { font-size: 1.6rem; }
}
</style>
