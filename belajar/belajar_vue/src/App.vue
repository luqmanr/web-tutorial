<template>

  <div class="hero-section">
    <h1>Ini aplikasi Vue Luqman</h1>
    <p>Ini adalah lorem ipsum</p>

    <div v-if="isLoading">Loading...</div>

    <div v-else class="product-section">
      <h2 class="text-center mb-4">List Product</h2>
      <div class="container">
        <div class="row g-4 justify-content-center">
          <div
            class="col-md-6 d-flex justify-content-center"
            v-for="product in products"
            :key="product.id || product.name"
          >
            <ProductCard
              class="w-100"
              :name="product.name"
              :image="product.image"
              :harga="product.price"
              :stock="product.stock"
              :rating="product.rating"
              :bestSeller="product.bestSeller"
            />
          </div>
        </div>
      </div>
    </div>
  </div>

</template>

<script setup lang="ts">

  import { ref, onMounted } from 'vue';

  import ProductCard from '@/components/ProductCard.vue';

  const products = ref([])
  const isLoading = ref(true)

  onMounted(async () => {
    const response = await fetch("http://localhost:7001/api/products")
    const data = await response.json()
    products.value = data
    isLoading.value = false
  })

</script>

<style>
body {
  font-family: Arial, Helvetica, sans-serif;
  color: red;
}
</style>

<style scoped>

.hero-section {
  background-color: rgb(14, 14, 17);
  text-align: center;
  /* color: white; */
  padding: 2rem;
  border-radius: 12px;
  text-align: center;
  margin-bottom: 2rem;

  /* Pengaturan Gambar Background */
  background-image: url('@/assets/hero-bg.jpg'); /* Atau path relatif: url('../assets/hero-bg.jpg') */
  background-size: cover;       /* Memastikan gambar menutupi seluruh kontainer */
  background-position: center;  /* Posisikan gambar tepat di tengah */
  background-repeat: no-repeat; /* Mencegah gambar diulang/tiled */
}
.product-section {
  text-align: center;
  justify-items: center;
}
.product-list {
  gap: 20px;
  display: flex;
}

</style>