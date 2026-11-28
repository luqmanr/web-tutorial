<template>

  <div class="hero-section">
    <h1>Ini aplikasi Vue Luqman</h1>
    <p>Ini adalah lorem ipsum</p>

    <div class="product-section">
      <h2>List Product</h2>

      <!-- 1. Sedang memuat -->
      <div v-if="memuat" class="spinner-border text-light"></div>

      <!-- 2. Gagal -->
      <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

      <!-- 3. Sukses -->
      <div v-else class="product-list">
        <ProductCard
          v-for="s in products"
          :key="s.name"
          :name="s.name"
          :image="s.image"
          :harga="s.harga"
          :stock="s.stock"
          :rating="s.rating"
          :bestSeller="s.bestSeller"
        ></ProductCard>
      </div>
    </div>
  </div>

</template>

<script setup lang="ts">

  import { ref, onMounted } from 'vue';
  import ProductCard from '@/components/ProductCard.vue';

  // state — sekarang data akan BERUBAH (diisi dari server), wajib ref
  const products = ref([])        // diisi dari server
  const memuat = ref(true)        // sedang memuat?
  const pesanError = ref('')      // kalau gagal

  onMounted(async () => {
    try {
      const res = await fetch('http://localhost:5000/api/products')
      if (!res.ok) throw new Error('Server menjawab: ' + res.status)
      products.value = await res.json()
    } catch (err) {
      pesanError.value = 'Gagal memuat product. Pastikan Flask jalan. (' + err.message + ')'
    } finally {
      memuat.value = false
    }
  })

</script>

<style>
body {
  font-family: Arial, Helvetica, sans-serif;
}
</style>

<style scoped>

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

.product-list {
  gap: 20px;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
}

/* Responsive: font judul mengecil di layar HP */
@media (max-width: 576px) {
  .hero-section h1 { font-size: 1.6rem; }
}

</style>
