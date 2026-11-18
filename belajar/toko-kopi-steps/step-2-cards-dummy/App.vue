<script setup>
import KartuProduk from './components/KartuProduk.vue'

// Data dummy — array biasa, TANPA ref, karena tidak akan berubah.
// (ref hanya untuk data reaktif yang berubah — ingat Bagian 7.3)
const produkDummy = [
  {
    id: 1,
    nama: 'Kopi Gayo',
    deskripsi: 'Body tebal, aroma rempah.',
    harga: 45000,
    stok: 12,
    gambar: 'https://placehold.co/400x300/7f5539/ffffff?text=Kopi+Gayo'
  },
  {
    id: 2,
    nama: 'Kopi Robusta Lampung',
    deskripsi: 'Kafein tinggi, pahit mantap.',
    harga: 32000,
    stok: 0,
    gambar: 'https://placehold.co/400x300/9c6644/ffffff?text=Robusta'
  }
]
</script>

<template>
  <header class="hero">
    <div class="hero-emoji">☕</div>
    <h1 class="hero-title">Kopi Kita</h1>
    <p class="hero-sub">Kopi pilihan petani lokal, harga bersahabat.</p>
    <a href="#produk" class="btn btn-warning btn-lg">Lihat Produk</a>
  </header>

  <main class="container py-5" id="produk">
    <h2 class="mb-4">Produk Kami</h2>

    <!-- Grid responsif: 1 kolom (HP), 2 (tablet), 3 (desktop) -->
    <div class="row row-cols-1 row-cols-sm-2 row-cols-md-3 g-4">
      <div v-for="item in produkDummy" :key="item.id" class="col">
        <!-- sementara: hasil emit kita log saja (buka Console F12) -->
        <KartuProduk :produk="item" @beli="console.log(item)" />
      </div>
    </div>
  </main>
</template>

<style scoped>
/* ===== HERO (dari langkah 1) ===== */
.hero {
  min-height: 75vh;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  text-align: center;
  padding: 3rem 1.5rem;
  background: linear-gradient(135deg, #2b1a12, #7f5539);
  color: #ffffff;
}
.hero-emoji  { font-size: 4rem; }
.hero-title  { font-size: 3rem; font-weight: 800; }
.hero-sub    { font-size: 1.25rem; opacity: 0.85; margin-bottom: 1.5rem; }

@media (max-width: 576px) {
  .hero-title { font-size: 2rem; }
}
</style>
