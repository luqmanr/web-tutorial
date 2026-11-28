<script setup lang="ts">
  // Props = "pintu masuk" data dari parent (App.vue).
  // Dua macam di sini:
  //   required: true → parent WAJIB mengirim
  //   default: ...   → kalau tidak dikirim, pakai nilai default
  defineProps({
    image:      { type: String,  required: true },
    name:       { type: String,  required: true },
    harga:      { type: Number,  required: true },
    stock:      { type: Number,  default: 0 },
    rating:     { type: Number,  default: 0 },
    bestSeller: { type: Boolean, default: false },
  })

  // Daftarkan event yang bisa dipancarkan ke parent (rekap Bagian 7.5)
  const emit = defineEmits(['beli'])
</script>

<template>
  <div class="card product-card shadow-sm">
    <!-- :src = gambar diambil dari data! (v-bind, rekap Bagian 5.3d) -->
    <img :src="image" :alt="name" class="card-img-top">

    <div class="card-body d-flex flex-column">
      <h5 class="card-title">{{ name }}</h5>

      <!-- rating: '★'.repeat(rating) = ulang karakter ★ sebanyak rating kali -->
      <p v-if="rating" class="card-text mb-1">
        <span class="text-warning">{{ '★'.repeat(rating) }}</span>
        <span class="text-muted small">({{ rating }}/5)</span>
      </p>

      <!-- badge best seller — hanya muncul kalau true (v-if) -->
      <span v-if="bestSeller" class="badge bg-warning text-dark align-self-start mb-2">
        BEST SELLER
      </span>

      <!-- stok: ternary → habis otomatis merah -->
      <span class="badge align-self-start mb-2"
            :class="stock > 0 ? 'bg-success' : 'bg-danger'">
        {{ stock > 0 ? 'Stok: ' + stock : 'Habis' }}
      </span>

      <p class="fs-5 fw-bold mt-auto mb-3">
        Rp {{ harga.toLocaleString('id-ID') }}
      </p>

      <!-- :disabled = tombol mati saat stok habis (binding atribut) -->
      <button class="btn btn-beli w-100" :disabled="stock === 0"
              @click="emit('beli', name)">
        Beli
      </button>
    </div>
  </div>
</template>

<style scoped>
/* CSS custom menimpa gaya Bootstrap → identitas toko */
.product-card { width: 15rem; }
.btn-beli { background-color: #0e0e11; color: #fff; }
.btn-beli:hover:not(:disabled) { background-color: #3a3a44; color: #fff; }
.btn-beli:disabled { background-color: #6c757d; }
</style>
