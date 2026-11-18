<script setup>
import { ref, onMounted } from 'vue'
import KartuProduk from './components/KartuProduk.vue'

// ===== STATE =====
const produk = ref([])       // diisi dari server (bukan dummy lagi)
const memuat = ref(true)     // sedang memuat?
const pesanError = ref('')   // kalau gagal

// ===== LIFECYCLE: ambil data saat aplikasi siap =====
onMounted(async () => {
  try {
    const res = await fetch('http://localhost:5000/api/produk')
    if (!res.ok) throw new Error('Server menjawab: ' + res.status)
    produk.value = await res.json()
  } catch (err) {
    pesanError.value = 'Gagal memuat produk. Pastikan Flask jalan. (' + err.message + ')'
  } finally {
    memuat.value = false
  }
})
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

    <!-- 1. Sedang memuat -->
    <div v-if="memuat" class="text-center py-5">
      <div class="spinner-border text-warning"></div>
      <p class="mt-2">Memuat produk dari server...</p>
    </div>

    <!-- 2. Gagal -->
    <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

    <!-- 3. Sukses -->
    <div v-else class="row row-cols-1 row-cols-sm-2 row-cols-md-3 g-4">
      <div v-for="item in produk" :key="item.id" class="col">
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
