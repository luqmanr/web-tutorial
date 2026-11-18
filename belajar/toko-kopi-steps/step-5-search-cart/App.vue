<script setup>
import { ref, computed, onMounted } from 'vue'
import KartuProduk from './components/KartuProduk.vue'

// ===== STATE =====
const produk = ref([])       // diisi dari server
const memuat = ref(true)     // sedang memuat?
const pesanError = ref('')   // kalau gagal
const kataKunci = ref('')    // isi kolom pencarian
const keranjang = ref([])    // produk yang sudah di-"Beli"

// ===== COMPUTED: terfilter ulang otomatis saat kataKunci berubah =====
const produkTampil = computed(() =>
  produk.value.filter(p =>
    p.nama.toLowerCase().includes(kataKunci.value.toLowerCase())
  )
)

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

// ===== METHODS =====
function masukkanKeranjang(p) {
  keranjang.value.push(p)
}
</script>

<template>
  <header class="hero">
    <div class="hero-emoji">☕</div>
    <h1 class="hero-title">Kopi Kita</h1>
    <p class="hero-sub">Kopi pilihan petani lokal, harga bersahabat.</p>
    <a href="#produk" class="btn btn-warning btn-lg">Lihat Produk</a>
  </header>

  <main class="container py-5" id="produk">
    <h2 class="mb-4">
      Produk Kami
      <span v-if="keranjang.length" class="badge bg-warning text-dark">
        Keranjang: {{ keranjang.length }}
      </span>
    </h2>

    <!-- 1. Sedang memuat -->
    <div v-if="memuat" class="text-center py-5">
      <div class="spinner-border text-warning"></div>
      <p class="mt-2">Memuat produk dari server...</p>
    </div>

    <!-- 2. Gagal -->
    <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

    <!-- 3. Sukses -->
    <div v-else>
      <!-- Pencarian: terfilter live tanpa tombol apa pun -->
      <input v-model="kataKunci" class="form-control mb-4" placeholder="Cari kopi...">

      <!-- Hasil kosong -->
      <div v-if="produkTampil.length === 0" class="alert alert-info">
        Tidak ada produk yang cocok dengan pencarian.
      </div>

      <!-- Grid produk -->
      <div v-else class="row row-cols-1 row-cols-sm-2 row-cols-md-3 g-4">
        <div v-for="item in produkTampil" :key="item.id" class="col">
          <KartuProduk :produk="item" @beli="masukkanKeranjang" />
        </div>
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
