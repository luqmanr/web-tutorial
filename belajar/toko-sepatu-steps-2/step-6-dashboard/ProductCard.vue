<script setup lang="ts">
  // Props = "pintu masuk" data dari parent (App.vue).
  //   required: true → parent WAJIB mengirim
  //   default: ...   → kalau tidak dikirim, pakai nilai default
  defineProps({
    image:      { type: String,  required: true },
    name:       { type: String,  required: true },
    harga:      { type: Number,  required: true },
    stock:      { type: Number,  default: 0 },
    rating:     { type: Number,  default: 0 },
    bestSeller: { type: Boolean, default: false },
    terpilih:   { type: Boolean, default: false },   // BARU (Bagian 9.3): status kartu aktif
  })

  // BARU (Bagian 9.3): 'pilih' didaftarkan di samping 'beli' —
  // diklik di mana pun pada kartu, event ini naik ke parent.
  const emit = defineEmits(['beli', 'pilih'])
</script>

<template>
  <!-- @click di root + :class highlight = kartu jadi "bisa dipilih" -->
  <div class="card product-card shadow-sm"
       :class="{ 'kartu-terpilih': terpilih }"
       @click="emit('pilih')">
    <img :src="image" :alt="name" class="card-img-top">

    <div class="card-body d-flex flex-column">
      <h5 class="card-title">{{ name }}</h5>

      <p v-if="rating" class="card-text mb-1">
        <span class="text-warning">{{ '★'.repeat(rating) }}</span>
        <span class="text-muted small">({{ rating }}/5)</span>
      </p>

      <span v-if="bestSeller" class="badge bg-warning text-dark align-self-start mb-2">
        BEST SELLER
      </span>

      <span class="badge align-self-start mb-2"
            :class="stock > 0 ? 'bg-success' : 'bg-danger'">
        {{ stock > 0 ? 'Stok: ' + stock : 'Habis' }}
      </span>

      <p class="fs-5 fw-bold mt-auto mb-3">
        Rp {{ harga.toLocaleString('id-ID') }}
      </p>

      <button class="btn btn-beli w-100" :disabled="stock === 0"
              @click="emit('beli', name)">
        Beli
      </button>
    </div>
  </div>
</template>

<style scoped>
.product-card {
  width: 15rem;
  cursor: pointer;              /* tanda bisa diklik */
  transition: transform .15s;
}
.product-card:hover { transform: translateY(-4px); }
.kartu-terpilih { outline: 3px solid #ffc107; }

/* CSS custom menimpa gaya Bootstrap → identitas toko */
.btn-beli { background-color: #0e0e11; color: #fff; }
.btn-beli:hover:not(:disabled) { background-color: #3a3a44; color: #fff; }
.btn-beli:disabled { background-color: #6c757d; }
</style>
