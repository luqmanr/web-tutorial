<template>

  <div class="hero-section">
    <h1>Ini aplikasi Vue Luqman</h1>
    <p>Ini adalah lorem ipsum</p>

    <div class="product-section">
      <h2>
        List Product
        <span v-if="keranjang.length" class="badge bg-warning text-dark ms-2">
          Keranjang: {{ keranjang.length }}
        </span>
      </h2>

      <input v-model="kataKunci" class="form-control cari" placeholder="Cari sepatu...">

      <!-- 1. Sedang memuat -->
      <div v-if="memuat" class="spinner-border text-light"></div>

      <!-- 2. Gagal -->
      <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

      <!-- 3. Sukses -->
      <div v-else class="product-list">
        <ProductCard
          v-for="s in productsTampil"
          :key="s.name"
          :name="s.name"
          :image="s.image"
          :harga="s.harga"
          :stock="s.stock"
          :rating="s.rating"
          :bestSeller="s.bestSeller"
          @beli="masukkanKeranjang"
        ></ProductCard>
      </div>

      <!-- 4. Pencarian tidak menemukan apa pun -->
      <p v-if="!memuat && !pesanError && productsTampil.length === 0" class="text-warning">
        Tidak ada product yang cocok dengan "{{ kataKunci }}".
      </p>
    </div>
  </div>

</template>

<script setup lang="ts">

  import { ref, computed, onMounted } from 'vue';
  import ProductCard from '@/components/ProductCard.vue';

  // ===== state =====
  const products = ref([])        // diisi dari server
  const memuat = ref(true)
  const pesanError = ref('')

  // ===== BONUS 1: pencarian (v-model + computed) =====
  const kataKunci = ref('')

  const productsTampil = computed(() =>
    products.value.filter(s =>
      s.name.toLowerCase().includes(kataKunci.value.toLowerCase())
    )
  )

  // ===== BONUS 2: keranjang (emit → state parent) =====
  const keranjang = ref([])

  function masukkanKeranjang(name) {
    keranjang.value.push(name)
  }

  // ===== ambil data dari server =====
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

.cari {
  max-width: 300px;
  margin: 0 auto 1.5rem;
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
