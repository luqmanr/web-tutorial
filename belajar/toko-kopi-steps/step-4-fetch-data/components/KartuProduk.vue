<script setup>
// props = "pintu masuk" data dari parent — kali ini SATU object utuh
defineProps({
  produk: {
    type: Object,
    required: true
  }
})

// daftarkan event yang bisa dipancarkan ke parent
const emit = defineEmits(['beli'])
</script>

<template>
  <div class="card h-100 shadow-sm">
    <!-- :src = gambar diambil dari data (v-bind, Bagian 5.3d) -->
    <img :src="produk.gambar" :alt="produk.nama" class="card-img-top">

    <div class="card-body d-flex flex-column">
      <h5 class="card-title">{{ produk.nama }}</h5>
      <p class="card-text text-muted small">{{ produk.deskripsi }}</p>

      <span class="badge align-self-start mb-2"
            :class="produk.stok > 0 ? 'bg-success' : 'bg-danger'">
        {{ produk.stok > 0 ? 'Stok: ' + produk.stok : 'Habis' }}
      </span>

      <p class="fs-5 fw-bold mt-auto mb-3">
        Rp {{ produk.harga.toLocaleString('id-ID') }}
      </p>

      <button class="btn btn-kopi" @click="emit('beli', produk)">Beli</button>
    </div>
  </div>
</template>

<style scoped>
/* CSS custom "menimpa" gaya Bootstrap → tombol warna kopi */
.btn-kopi { background-color: #7f5539; color: #fff; }
.btn-kopi:hover { background-color: #432818; color: #fff; }
</style>
