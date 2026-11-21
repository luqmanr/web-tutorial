<script setup lang="ts">
import { computed } from 'vue'

const props = defineProps({
    image: String,
    name: String,
    harga: Number,
    stock: Number,
    rating: Number,
    bestSeller: Boolean,
})
const imageUrl = computed(() => {
  const newStr = `../assets/${props.image}`;
  return new URL(newStr, import.meta.url).href
})
</script>

<template>
    <div class="product-card card">
        <img :src="imageUrl" class="product-image">
        <h2 class="product-name">{{ props.name }}</h2>
        <p class="product-price">{{ props.harga }}</p>
        <p class="product-stock">{{ props.stock }}</p>
        <p class="product-rating">{{ props.rating }}</p>
        <p v-if="props.bestSeller" class="product-best-seller">TOP!!</p>
        <p>{{ props.bestSeller }}</p>
    </div>
</template>

<style scoped>

.product-card {
  text-align: center;
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  padding: 16px;
  width: 220px;
  background: white;
  box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
}
.product-image {
  width: 100%;
  height: 100px;
  object-fit:cover;
  border-radius: 6px;
}
.product-name {

}
.product-price {

}
.product-stock {

}
.product-rating {

}
</style>