<template>

  <div class="hero-section">
    <h1>Ini aplikasi Vue Luqman</h1>
    <p>Ini adalah lorem ipsum</p>

    <div class="product-section">
      <h2>List Product</h2>
      <div class="product-list">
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

  import { ref } from 'vue';
  import ProductCard from '@/components/ProductCard.vue';

  // Data dummy — belum dari server.
  // Perhatikan: item kedua TIDAK punya stock / rating / bestSeller.
  // Komponen mengisi field yang hilang dengan nilai default-nya
  // (lihat defineProps di ProductCard.vue).
  const products = ref([
    {
      image: "sepatu_1.jpg",
      name: "Nike 1",
      harga: 25000,
      // stock: 5,
      // rating: 4,
      bestSeller: true
    },
    {
      image: "sepatu_2.jpg",
      name: "Adidas 1",
      harga: 200000,
    },
  ])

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
  flex-wrap: wrap;         /* product banyak? turun baris, bukan meluber ke samping */
  justify-content: center; /* barisan kartu rapi di tengah */
}

/* Responsive: font judul mengecil di layar HP */
@media (max-width: 576px) {
  .hero-section h1 { font-size: 1.6rem; }
}

</style>
