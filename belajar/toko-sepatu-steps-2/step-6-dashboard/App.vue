<template>

  <div class="row g-0 dashboard">

    <!-- ===== SIDEBAR (kiri) — col-auto = lebar mengikuti isi ===== -->
    <div class="col-auto sidebar">
      <div class="p-3">
        <h5 class="mb-4">👟 Toko Sepatu</h5>
        <ul class="nav flex-column">
          <li class="nav-item"><a class="nav-link text-white aktif" href="#">📦 Product</a></li>
          <li class="nav-item"><a class="nav-link text-white-50" href="#">🧾 Pesanan</a></li>
          <li class="nav-item">
            <a class="nav-link text-white-50" href="#">🛒 Keranjang
              <span v-if="keranjang.length" class="badge bg-warning text-dark ms-1">
                {{ keranjang.length }}
              </span>
            </a>
          </li>
          <li class="nav-item"><a class="nav-link text-white-50" href="#">⚙️ Pengaturan</a></li>
        </ul>
      </div>
    </div>

    <!-- ===== AREA UTAMA — col = ambil sisa ruang ===== -->
    <div class="col">

      <!-- TOPBAR: tabs kategori -->
      <div class="topbar p-2 px-3">
        <ul class="nav nav-tabs">
          <li v-for="k in daftarKategori" :key="k" class="nav-item">
            <button class="nav-link" :class="{ active: kategoriAktif === k }"
                    @click="kategoriAktif = k">
              {{ k }}
            </button>
          </li>
        </ul>
      </div>

      <!-- ISI: galeri kiri (col-lg-8) + detail kanan (col-lg-4) -->
      <div class="row g-3 p-3">

        <!-- GALERI -->
        <div class="col-lg-8">
          <div v-if="memuat" class="text-center py-5">
            <div class="spinner-border"></div>
          </div>

          <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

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
              :terpilih="produkTerpilih && produkTerpilih.name === s.name"
              @beli="masukkanKeranjang"
              @pilih="pilihProduk(s)"
            ></ProductCard>
          </div>

          <p v-if="!memuat && !pesanError && productsTampil.length === 0" class="text-muted">
            Tidak ada product di kategori ini.
          </p>
        </div>

        <!-- DETAIL / INSPECTOR — dua wajah: kosong vs terisi -->
        <div class="col-lg-4">

          <!-- WAJAH 1: belum ada yang dipilih -->
          <div v-if="!produkTerpilih" class="card text-center h-100 p-5">
            <div class="card-body d-flex flex-column justify-content-center">
              <p class="fs-1 mb-3">🔍</p>
              <p class="text-muted mb-0">
                Klik salah satu product di sebelah kiri<br>untuk meng-inspect detailnya.
              </p>
            </div>
          </div>

          <!-- WAJAH 2: ada yang dipilih -->
          <div v-else class="card h-100">
            <img :src="produkTerpilih.image" :alt="produkTerpilih.name"
                 class="card-img-top detail-img">

            <div class="card-body">
              <span class="badge bg-dark mb-2">{{ produkTerpilih.name.split(' ')[0] }}</span>
              <h3 class="card-title">{{ produkTerpilih.name }}</h3>

              <p class="card-text mb-2">
                <span class="text-warning">{{ '★'.repeat(produkTerpilih.rating || 0) }}</span>
                <span class="text-muted small">({{ produkTerpilih.rating }}/5)</span>
              </p>

              <span class="badge me-1"
                    :class="produkTerpilih.stock > 0 ? 'bg-success' : 'bg-danger'">
                {{ produkTerpilih.stock > 0 ? 'Stok: ' + produkTerpilih.stock : 'Habis' }}
              </span>
              <span v-if="produkTerpilih.bestSeller" class="badge bg-warning text-dark">BEST SELLER</span>

              <p class="fs-4 fw-bold mt-3">
                Rp {{ produkTerpilih.harga.toLocaleString('id-ID') }}
              </p>

              <button class="btn btn-outline-secondary w-100" @click="produkTerpilih = null">
                Tutup Detail
              </button>
            </div>
          </div>

        </div>

      </div>
    </div>
  </div>

</template>

<script setup lang="ts">

  import { ref, computed, onMounted } from 'vue';
  import ProductCard from '@/components/ProductCard.vue';

  // ===== state data (dari step 4 — tidak berubah) =====
  const products = ref([])        // diisi dari server
  const memuat = ref(true)
  const pesanError = ref('')

  // ===== keranjang (dari step 5 — tidak berubah) =====
  const keranjang = ref([])

  function masukkanKeranjang(name) {
    keranjang.value.push(name)
  }

  // ===== BARU (Bagian 9.2): tabs kategori =====
  const kategoriAktif = ref('Semua')

  const daftarKategori = computed(() => {
    const brands = products.value.map(s => s.name.split(' ')[0])
    //        → ['Nike', 'Adidas', 'Nike', ...] → 'Semua' + merk unik
    return ['Semua', ...new Set(brands)]
  })

  // computed lama (pencarian kataKunci) diganti tugasnya: filter per tab kategori
  const productsTampil = computed(() =>
    kategoriAktif.value === 'Semua'
      ? products.value
      : products.value.filter(s => s.name.split(' ')[0] === kategoriAktif.value)
  )

  // ===== BARU (Bagian 9.3): inspector / master–detail =====
  const produkTerpilih = ref(null)   // belum ada yang dipilih

  function pilihProduk(s) {
    produkTerpilih.value = s         // simpan OBJECT product utuhnya
  }

  // ===== ambil data dari server (dari step 4 — tidak berubah) =====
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
/* GLOBAL — berlaku ke seluruh aplikasi */
body {
  font-family: Arial, Helvetica, sans-serif;
}
</style>

<style scoped>
/* ===== SIDEBAR ===== */
.sidebar {
  background-color: #0e0e11;
  width: 220px;
  min-height: 100vh;   /* memanjang sampai bawah layar */
}

.sidebar .nav-link.aktif { color: #ffc107; }

/* ===== TOPBAR ===== */
.topbar {
  background-color: #fff;
  border-bottom: 1px solid #dee2e6;
}

/* ===== GALERI ===== */
.product-list {
  gap: 20px;
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-start;   /* di kolom sempit, rata kiri lebih rapi */
}

/* ===== DETAIL / INSPECTOR ===== */
.detail-img {
  height: 220px;
  object-fit: cover;   /* foto dipotong rapi di tengah, tidak gepeng */
}

</style>
