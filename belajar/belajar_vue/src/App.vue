<template>

  <div class="container">

    <div class="row align-items-center">
      <div class="border col-12 col-md-6 text-center text-md-start">
        <h1>{{ resp }}</h1>
      </div>
    </div>

    <div class="row g-4">
      <!-- 1. Column wrapper handles the grid width and gutter spacing -->
      <div 
        v-for="product in products" 
        :key="product.id" 
        class="col-6 col-md-3">
        
        <!-- 2. Inner card sits inside the column's padded area -->
        <div class="card shadow-sm h-100">
          <img :src="getImageUrl(product.image)" class="card-img-top" alt="Product Image">

          <div class="card-body">
            <h5 class="card-title">{{ product.name }}</h5>
            <p class="card-text">Harga: Rp {{ product.price.toLocaleString() }}</p>
          </div>
        </div>

      </div>
    </div>
      
  </div>

</template>

<script setup lang="ts">

  import { ref, onMounted } from 'vue';

  const resp = ref();

  onMounted(async () => {
    const response = await fetch("http://localhost:5000")
    const data = await response.text()
    console.log(data)
    resp.value = data
  })

</script>

<style>
</style>