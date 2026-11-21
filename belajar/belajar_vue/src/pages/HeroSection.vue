<script setup>
import { ref } from 'vue'

const isClaimed = ref(false)
const voucherCode = ref('DISCOUNT2026')

function claimVoucher() {
  isClaimed.value = true
}
</script>

<template>
  <div class="hero-container">
    <h1>Selamat Datang di Toko Keren! 🚀</h1>
    <p>Dapatkan produk-produk terbaik dengan harga terjangkau.</p>

    <button 
      @click="claimVoucher" 
      :disabled="isClaimed"
      :class="{ 'btn-disabled': isClaimed }"
    >
      {{ isClaimed ? 'Voucher Terklaim! ✅' : 'Klaim Voucher Promo 🎉' }}
    </button>

    <!-- Banner Promo (v-if) -->
    <div v-if="isClaimed" class="promo-box">
      <p>Kode Promo Anda: <strong>{{ voucherCode }}</strong></p>
      <small>*Gunakan saat checkout untuk diskon 20%</small>
    </div>
  </div>
</template>

<style scoped>
.hero-container {
  padding: 2rem;
  background-color: #f0f4f8;
  border-radius: 12px;
  text-align: center;
  margin-bottom: 2rem;
}

button {
  padding: 10px 20px;
  background-color: #42b883;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-weight: bold;
}

button.btn-disabled {
  background-color: #a0aec0;
  cursor: not-allowed;
}

.promo-box {
  margin-top: 15px;
  padding: 12px;
  background-color: #e6fffa;
  border: 1px dashed #38b2ac;
  border-radius: 8px;
}

.hero-container {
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
</style>