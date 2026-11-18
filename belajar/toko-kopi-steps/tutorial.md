# Materi Belajar Vue.js untuk Pemula

Materi ini disusun bertahap: **JavaScript → HTML → DOM → Interaksi JS & DOM → Vue.js → Bootstrap → Vite & Components → Proyek Flask + Vue**. Konsepnya dibangun satu per satu supaya kamu paham *kenapa* Vue.js itu ada, bukan sekadar *cara pakainya*.

**Peta perjalanan:**

| Bagian | Topik | Estimasi |
|--------|-------|----------|
| 1 | Konsep dasar JavaScript | ±20 menit |
| 2 | HTML dasar | ±10 menit |
| 3 | Apa itu DOM? | ±10 menit |
| 4 | Interaksi JavaScript dengan DOM (cara manual) | ±20 menit |
| 5 | Vue.js — data yang reactive (via CDN) | ±30 menit |
| 6 | Bootstrap — tampilan tanpa ngoding CSS | ±20 menit |
| 7 | App.vue, Component & Composition API (Vite) | ±60 menit |
| 8 | Proyek "Kopi Kita" — Flask + Vue | ±90 menit |

Target pembaca: **pemula JavaScript** — tidak perlu pengalaman framework apa pun. Cukup komputer, browser, dan rasa penasaran. ☕

---

## Bagian 1: Konsep Dasar JavaScript

Vue.js dibangun di atas JavaScript, jadi wajib paham konsep dasarnya dulu.

### 1.1 Variabel

```javascript
let nama = "Budi";      // bisa diubah
const umur = 25;        // tidak bisa diubah

nama = "Andi";          // ✅ boleh
// umur = 30;           // ❌ error, karena const
```

### 1.2 Tipe Data

```javascript
let teks = "Halo";          // string
let angka = 10;             // number
let benar = true;           // boolean
let kosong = null;          // null (kosong sengaja)
```

### 1.3 Function

```javascript
// Cara 1: deklarasi biasa
function sapa(nama) {
  return "Halo, " + nama;
}

// Cara 2: arrow function (sering dipakai di Vue)
const sapa2 = (nama) => {
  return `Halo, ${nama}`;
};

console.log(sapa("Budi"));   // "Halo, Budi"
console.log(sapa2("Andi"));  // "Halo, Andi"
```

> **Catatan:** `${nama}` di dalam tanda backtick (`` ` ``) disebut **template literal** — cara modern menggabungkan string.

### 1.4 Array

```javascript
let buah = ["Apel", "Mangga", "Jeruk"];

console.log(buah[0]);        // "Apel"
buah.push("Pisang");          // tambah di akhir
console.log(buah.length);     // 4

// Loop array
buah.forEach((item) => {
  console.log(item);
});
```

### 1.5 Object

```javascript
let mahasiswa = {
  nama: "Sinta",
  jurusan: "Informatika",
  semester: 4
};

console.log(mahasiswa.nama);     // "Sinta"
mahasiswa.semester = 5;          // ubah nilai
```

> **Konsep ini penting:** Nanti di Vue, semua data yang tampil di layar disimpan dalam bentuk object seperti ini.

---

## Bagian 2: HTML Dasar

HTML adalah kerangka halaman web. Struktur minimalnya:

```html
<!DOCTYPE html>
<html>
<head>
  <title>Halaman Pertamaku</title>
</head>
<body>
  <h1>Selamat Datang</h1>
  <p id="pesan">Ini paragraf.</p>
  <button class="tombol">Klik Aku</button>
  <ul>
    <li>Item 1</li>
    <li>Item 2</li>
  </ul>
</body>
</html>
```

**Poin penting:**
- `id` → penanda **unik** untuk satu elemen (satu halaman hanya boleh satu `id` sama)
- `class` → penanda yang bisa dipakai berulang, biasanya untuk styling

---

## Bagian 3: Apa Itu DOM?

**DOM (Document Object Model)** adalah representasi halaman HTML dalam bentuk "pohon" yang bisa dibaca dan dimanipulasi oleh JavaScript.

Saat browser membaca HTML-mu, dia mengubahnya jadi struktur seperti ini:

```
document
└── html
    ├── head
    │   └── title
    └── body
        ├── h1
        ├── p (id="pesan")
        └── button
```

**Analogi sederhana:** HTML itu seperti *cetakan kue* mentah, DOM itu *kuenya* yang sudah jadi di browser — dan JavaScript bisa memotong, menambah, atau menghias kue itu kapan saja.

---

## Bagian 4: Interaksi JavaScript dengan DOM (Cara Manual)

Di sinilah letak "sihirnya". JavaScript bisa **mengubah halaman tanpa reload**.

### 4.1 Mengambil dan mengubah elemen

```html
<p id="pesan">Teks awal</p>

<script>
  // 1. Ambil elemen dari DOM
  let elemen = document.getElementById("pesan");

  // 2. Ubah isinya
  elemen.innerText = "Teks sudah berubah!";
</script>
```

### 4.2 Menangani event (klik, ketik, dll)

```html
<button id="tombol">Klik Aku</button>
<p id="hasil">Belum diklik</p>

<script>
  let tombol = document.getElementById("tombol");
  let hasil = document.getElementById("hasil");
  let hitung = 0;

  tombol.addEventListener("click", function () {
    hitung++;
    hasil.innerText = "Diklik " + hitung + " kali";
  });
</script>
```

### 4.3 Membuat daftar dari data

```html
<ul id="daftar"></ul>

<script>
  let buah = ["Apel", "Mangga", "Jeruk"];
  let daftar = document.getElementById("daftar");

  buah.forEach(function (item) {
    let li = document.createElement("li");  // bikin elemen <li> baru
    li.innerText = item;
    daftar.appendChild(li);                  // masukkan ke <ul>
  });
</script>
```

### 4.4 Contoh Lengkap: Counter + Input

```html
<!DOCTYPE html>
<html>
<body>
  <input id="namaInput" type="text" placeholder="Tulis namamu">
  <button id="tombol">Sapa</button>
  <p id="sapaan"></p>

  <script>
    let input = document.getElementById("namaInput");
    let tombol = document.getElementById("tombol");
    let sapaan = document.getElementById("sapaan");

    tombol.addEventListener("click", function () {
      sapaan.innerText = "Halo, " + input.value + "!";
    });
  </script>
</body>
</html>
```

### 😩 Masalahnya dengan cara manual

Perhatikan pola di atas:

1. Kita harus **cari manual** setiap elemen (`getElementById`)
2. Kita harus **update manual** setiap perubahan data
3. Kalau aplikasi membesar, kode jadi berantakan — data ada di satu tempat, tampilan di tempat lain, dan kita yang harus menyinkronkan keduanya manual

**Lahir pertanyaan:** *Bagaimana kalau data berubah, tampilan otomatis ikut berubah?*

👉 **Itulah masalah yang diselesaikan Vue.js.**

---
## Bagian 5: Vue.js — Data yang Reactive

### 5.1 Konsep inti Vue

> **Vue menghubungkan DATA dengan TAMPILAN secara otomatis.**
> Kamu cukup ubah datanya — Vue yang mengurus DOM-nya.

```
┌─────────┐     otomatis     ┌──────────┐
│  DATA   │ ───────────────▶ │ TAMPILAN │
│ (state) │ ◀─────────────── │  (DOM)   │
└─────────┘     interaksi    └──────────┘
```

### 5.2 Program Pertama Vue

```html
<!DOCTYPE html>
<html>
<head>
  <!-- Import Vue lewat CDN (paling gampang untuk belajar) -->
  <script src="https://unpkg.com/vue@3/dist/vue.global.js"></script>
</head>
<body>
  <!-- Area yang dikontrol Vue -->
  <div id="app">
    <h1>{{ pesan }}</h1>
    <p>Halo, {{ nama }}!</p>
    <input v-model="nama" placeholder="Tulis namamu">
  </div>

  <script>
    Vue.createApp({
      data() {
        return {
          pesan: "Belajar Vue.js",
          nama: ""
        };
      }
    }).mount("#app");
  </script>
</body>
</html>
```

**Apa yang terjadi di sini:**

| Kode | Artinya |
|------|---------|
| `Vue.createApp({...})` | Membuat aplikasi Vue |
| `.mount("#app")` | Vue mengontrol semua di dalam `<div id="app">` |
| `data()` | Tempat menyimpan semua data |
| `{{ pesan }}` | Menampilkan data di HTML (interpolasi) |
| `v-model="nama"` | Input dan data `nama` **terhubung dua arah** — ketik di input, data berubah; data berubah, tampilan ikut berubah |

Coba ketik di input-nya. Perhatikan: **tanpa `getElementById`, tanpa `addEventListener`, tanpa update manual.** Vue yang bekerja di belakang layar. 🎉

### 5.3 Directive — "Perintah Khusus" Vue

Directive adalah atribut yang dimulai dengan `v-`. Ini senjata utamamu:

#### a) `v-on` / `@` — Menangani event

```html
<div id="app">
  <p>Jumlah klik: {{ hitung }}</p>
  <button @click="hitung++">Tambah</button>
  <button @click="reset">Reset</button>
</div>

<script>
  Vue.createApp({
    data() {
      return { hitung: 0 };
    },
    methods: {
      reset() {
        this.hitung = 0;   // akses data pakai "this"
      }
    }
  }).mount("#app");
</script>
```

Bandingkan dengan versi vanilla di Bagian 4.2 — jauh lebih ringkas!

#### b) `v-if` — Menampilkan/menyembunyikan

```html
<p v-if="nilai >= 75">Lulus 🎉</p>
<p v-else>Tidak lulus, coba lagi</p>
```

#### c) `v-for` — Menampilkan daftar

```html
<div id="app">
  <ul>
    <li v-for="item in buah">{{ item }}</li>
  </ul>
</div>

<script>
  Vue.createApp({
    data() {
      return {
        buah: ["Apel", "Mangga", "Jeruk"]
      };
    }
  }).mount("#app");
</script>
```

Bandingkan dengan versi vanilla di 4.3 (yang butuh `createElement` + `appendChild`) — satu baris selesai!

#### d) `v-bind` / `:` — Mengikat atribut HTML

```html
<!-- Mengubah gambar dari data -->
<img :src="urlGambar" :alt="deskripsi">

<!-- Mengubah class secara dinamis -->
<div :class="{ aktif: sedangAktif }">Kotak</div>
```

### 5.4 `computed` — Nilai yang Dihitung Otomatis

```html
<div id="app">
  <input v-model.number="harga" type="number">
  <input v-model.number="jumlah" type="number">
  <p>Total: Rp {{ total }}</p>
</div>

<script>
  Vue.createApp({
    data() {
      return {
        harga: 10000,
        jumlah: 2
      };
    },
    computed: {
      total() {
        return this.harga * this.jumlah;
      }
    }
  }).mount("#app");
</script>
```

`total` otomatis dihitung ulang setiap `harga` atau `jumlah` berubah. Tidak perlu event apa-apa.

### 5.5 Mini Project: To-Do List (Versi Vue)

```html
<!DOCTYPE html>
<html>
<head>
  <script src="https://unpkg.com/vue@3/dist/vue.global.js"></script>
</head>
<body>
  <div id="app">
    <h1>To-Do List</h1>
    <input v-model="tugasBaru" @keyup.enter="tambahTugas"
           placeholder="Tulis tugas, tekan Enter">
    <button @click="tambahTugas">Tambah</button>

    <ul>
      <li v-for="(tugas, index) in daftarTugas" :key="index">
        <span :style="{ textDecoration: tugas.selesai ? 'line-through' : 'none' }">
          {{ tugas.teks }}
        </span>
        <button @click="tandaiSelesai(index)">✓</button>
        <button @click="hapusTugas(index)">✕</button>
      </li>
    </ul>

    <p v-if="daftarTugas.length === 0">Belum ada tugas 🎉</p>
    <p>Sisa tugas: {{ sisaTugas }}</p>
  </div>

  <script>
    Vue.createApp({
      data() {
        return {
          tugasBaru: "",
          daftarTugas: [
            { teks: "Belajar Vue", selesai: false },
            { teks: "Buat proyek", selesai: false }
          ]
        };
      },
      computed: {
        sisaTugas() {
          return this.daftarTugas.filter(t => !t.selesai).length;
        }
      },
      methods: {
        tambahTugas() {
          if (this.tugasBaru.trim() === "") return;
          this.daftarTugas.push({ teks: this.tugasBaru, selesai: false });
          this.tugasBaru = "";
        },
        tandaiSelesai(index) {
          this.daftarTugas[index].selesai = !this.daftarTugas[index].selesai;
        },
        hapusTugas(index) {
          this.daftarTugas.splice(index, 1);
        }
      }
    }).mount("#app");
  </script>
</body>
</html>
```

Coba bayangkan menulis ini pakai vanilla JS — kamu butuh `getElementById` di banyak tempat dan sinkronisasi manual. Dengan Vue: **ubah data → tampilan ikut.**

---

## Bagian 6: Bootstrap — Tampilan Tanpa Ngoding CSS

Vue mengurus *logika*, tapi tampilan masih polos. **Bootstrap** menyediakan komponen siap pakai supaya kamu tidak perlu menulis CSS dari nol.

### 6.1 Cara Pakai (CDN)

```html
<head>
  <!-- CSS Bootstrap -->
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
  ...
  <!-- JS Bootstrap (untuk komponen interaktif) -->
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

### 6.2 Konsep Dasar Bootstrap

**a) Grid System** — membagi layar jadi 12 kolom:

```html
<div class="container">
  <div class="row">
    <div class="col-md-6">Kiri (setengah layar)</div>
    <div class="col-md-6">Kanan (setengah layar)</div>
  </div>
</div>
```

**b) Utility class** — styling tanpa CSS:

```html
<button class="btn btn-primary">Tombol Biru</button>
<button class="btn btn-danger btn-lg">Tombol Merah Besar</button>
<p class="text-center mt-3">Teks di tengah dengan margin atas</p>
```

**c) Komponen siap pakai:**

```html
<!-- Card -->
<div class="card" style="width: 18rem;">
  <div class="card-body">
    <h5 class="card-title">Judul Card</h5>
    <p class="card-text">Isi card di sini.</p>
    <a href="#" class="btn btn-primary">Tombol</a>
  </div>
</div>

<!-- Alert -->
<div class="alert alert-success">Berhasil disimpan!</div>
<div class="alert alert-danger">Terjadi error!</div>
```

### 6.3 Gabungan: Vue + Bootstrap (To-Do List Versi Rapi) ✨

```html
<!DOCTYPE html>
<html>
<head>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <script src="https://unpkg.com/vue@3/dist/vue.global.js"></script>
</head>
<body class="bg-light">
  <div id="app" class="container py-5">
    <div class="row justify-content-center">
      <div class="col-md-6">

        <div class="card shadow">
          <div class="card-body">

            <h1 class="card-title text-center mb-4">📋 To-Do List</h1>

            <!-- Input group -->
            <div class="input-group mb-3">
              <input v-model="tugasBaru" @keyup.enter="tambahTugas"
                     class="form-control" placeholder="Tulis tugas baru...">
              <button @click="tambahTugas" class="btn btn-primary">Tambah</button>
            </div>

            <!-- Alert jika kosong -->
            <div v-if="daftarTugas.length === 0" class="alert alert-info text-center">
              Belum ada tugas. Selamat bersantai! 🎉
            </div>

            <!-- Daftar tugas -->
            <ul class="list-group">
              <li v-for="(tugas, index) in daftarTugas" :key="index"
                  class="list-group-item d-flex justify-content-between align-items-center">

                <span :class="{ 'text-decoration-line-through text-muted': tugas.selesai }"
                      @click="tandaiSelesai(index)" style="cursor: pointer">
                  {{ tugas.teks }}
                </span>

                <span class="badge" :class="tugas.selesai ? 'bg-success' : 'bg-warning'">
                  {{ tugas.selesai ? 'Selesai' : 'Belum' }}
                </span>

                <button @click="hapusTugas(index)" class="btn btn-sm btn-outline-danger">✕</button>
              </li>
            </ul>

            <!-- Footer -->
            <div class="mt-3 text-center text-muted">
              Sisa tugas: <strong>{{ sisaTugas }}</strong>
            </div>

          </div>
        </div>

      </div>
    </div>
  </div>

  <script>
    Vue.createApp({
      data() {
        return {
          tugasBaru: "",
          daftarTugas: [
            { teks: "Belajar Vue", selesai: false },
            { teks: "Buat proyek", selesai: false }
          ]
        };
      },
      computed: {
        sisaTugas() {
          return this.daftarTugas.filter(t => !t.selesai).length;
        }
      },
      methods: {
        tambahTugas() {
          if (this.tugasBaru.trim() === "") return;
          this.daftarTugas.push({ teks: this.tugasBaru, selesai: false });
          this.tugasBaru = "";
        },
        tandaiSelesai(index) {
          this.daftarTugas[index].selesai = !this.daftarTugas[index].selesai;
        },
        hapusTugas(index) {
          this.daftarTugas.splice(index, 1);
        }
      }
    }).mount("#app");
  </script>
</body>
</html>
```

Simpan sebagai `index.html`, buka di browser — langsung jadi aplikasi yang **fungsional DAN cantik**, tanpa install apa pun. 🚀

---
## Bagian 7: Dari CDN ke Proyek Nyata — App.vue, Component & Composition API

Di Bagian 5–6 kita pakai Vue lewat CDN dalam satu file HTML — bagus untuk paham konsep, tapi aplikasi nyata memecah UI jadi **komponen-komponen** dalam file `.vue` terpisah. Di bagian ini kita buat proyek beneran, lalu ubah `App.vue` step-by-step.

> **Prasyarat:** selesaikan Bagian 1–6, dan install [Node.js](https://nodejs.org) (cek di terminal: `node -v`).

---

### 7.1 Setup Proyek (10 menit)

```bash
npm create vite@latest aplikasi-tim -- --template vue
cd aplikasi-tim
npm install
npm run dev
```

Buka `http://localhost:5173`. Lalu tambahkan Bootstrap ke `index.html` (di dalam `<head>`), biar nyambung dengan Bagian 6:

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
```

> **Catatan:** JS bundle Bootstrap tidak perlu — interaktivitas kita urus pakai Vue.

Struktur proyek:

```
aplikasi-tim/
├── index.html        ← <div id="app"> ada di sini
└── src/
    ├── main.js       ← titik masuk aplikasi
    ├── App.vue       ← ROOT COMPONENT (kerangka aplikasi)
    └── components/   ← tempat komponen anak
```

**Apa yang beda dari CDN?**

| | CDN (Bagian 5) | Vite (sekarang) |
|---|---|---|
| Jumlah file | 1 HTML | Banyak file `.vue` |
| Cara mount | `Vue.createApp({...}).mount('#app')` di HTML | `main.js` → `createApp(App).mount('#app')` |
| Komponen sendiri | ribet | gampang: **1 file = 1 komponen** |
| Update kode | reload penuh | hot reload, detik ini juga |

---

### 7.2 Anatomi App.vue & main.js (5 menit)

`App.vue` adalah **root component** — komponen paling atas, kerangka seluruh UI. Elemen yang menetap (navbar, footer, layout) biasanya tinggal di sini.

Setiap file `.vue` punya 3 blok:

```vue
<script setup>
// 1. LOGIKA — JavaScript di sini
</script>

<template>
  <!-- 2. TAMPILAN — HTML di sini -->
</template>

<style scoped>
/* 3. GAYA — CSS di sini.
   scoped = hanya berlaku untuk komponen ini, tidak bocor ke komponen lain */
</style>
```

Siapa yang menjalankan `App.vue`? `main.js`:

```js
// src/main.js
import { createApp } from 'vue'
import App from './App.vue'

createApp(App).mount('#app')
```

Bandingkan dengan Bagian 5: dulu "aplikasinya" adalah object literal `{ data() {...} }`, sekarang aplikasinya adalah file `App.vue`. Mekanisme mount-nya sama persis.

```
index.html (<div id="app">)
      ▲ mount
main.js (createApp(App))
      ▲ import
App.vue (root component)
      ▲ import
components/*.vue (komponen anak)
```

> **Latihan awal:** coba baca `App.vue` bawaan Vite — sekarang kamu sudah paham 90%-nya! Lalu hapus semua isinya, ganti jadi:

```vue
<template>
  <h1>Halo dari App.vue!</h1>
</template>
```

Simpan → browser update sendiri. Itu hot reload. 🎉

---

### 7.3 State & `ref()` — Pengganti `data()` (5 menit)

> **State = data aplikasi yang bisa berubah, dan saat berubah Vue otomatis update tampilan.** Janji utama Vue dari Bagian 5, tetap berlaku.

Di `<script setup>`, state dibuat pakai `ref()`:

```js
import { ref } from 'vue'

const nama = ref('Budi')
```

Anggap `ref` sebagai **kotak reaktif**. Cara akses isinya:

- di **JavaScript**: `nama.value` ← pakai `.value`
- di **template**: `{{ nama }}` ← tanpa `.value`, Vue yang bongkar otomatis

> ⚠️ Aturan pendek anti-pusing: **di script pakai `.value`, di template tidak.**

**Kamus translasi** dari Options API (Bagian 5) ke Composition API (sekarang):

| Options API (Bagian 5) | `<script setup>` (sekarang) |
|---|---|
| `data() { return { nama: 'Budi' } }` | `const nama = ref('Budi')` |
| `this.nama` | `nama.value` |
| `methods: { sapa() {...} }` | `function sapa() {...}` (tanpa `this`!) |
| `computed: { total() {...} }` | `const total = computed(() => ...)` |
| `mounted() {...}` | `onMounted(() => {...})` |

Kabar baik: `{{ }}`, `v-if`, `v-for`, `v-model`, `@click` — **semuanya sama persis** di template. Yang berubah hanya cara nulis script-nya.

---

### 7.4 Latihan 1: Tampilkan "Budi", Klik Jadi "Andre" (8 menit)

**Step 1 — tampilkan `nama` ke DOM:**

```vue
<script setup>
import { ref } from 'vue'

const nama = ref('Budi')
</script>

<template>
  <h1>Halo, {{ nama }}!</h1>
</template>
```

**Step 2 — klik untuk berubah jadi Andre:**

```vue
<script setup>
import { ref } from 'vue'

const nama = ref('Budi')

function gantiNama() {
  nama.value = 'Andre'   // di script: pakai .value
}
</script>

<template>
  <div class="container py-4">
    <h1>Halo, {{ nama }}!</h1>
    <button @click="gantiNama" class="btn btn-primary">Ganti Nama</button>
  </div>
</template>
```

Di sini **3 konsep inti bertemu**:

1. **State** → `nama` (data reaktif)
2. **Event** → `@click` (interaksi user)
3. **Reactivity** → ubah `nama.value` → `<h1>` update otomatis. Tanpa `getElementById`. Tanpa sentuh DOM. 💪

**Bonus** (pilih sesuai selera):

```js
// Bonus 1: bolak-balik Budi ↔ Andre
function gantiNama() {
  nama.value = nama.value === 'Budi' ? 'Andre' : 'Budi'
}
```

```html
<!-- Bonus 2: live update — ketik apa pun, heading ikut berubah -->
<input v-model="nama" class="form-control">

<!-- Bonus 3: one-liner tanpa function (di template tidak perlu .value) -->
<button @click="nama = 'Andre'">Ganti</button>
```

---

### 7.5 Komponen, Props, Emit — Konsep Inti (12 menit)

**Masalah:** kalau semua HTML menumpuk di `App.vue`, filenya bengkak.
**Solusi Vue: component** — potongan UI (template + logika + style) dalam file sendiri, dipakai ulang seperti tag HTML biasa.

Komunikasi antar komponen punya **aturan arah**:

```
        App.vue  (parent / ortu)
       ↙  PROPS: data TURUN   ↖  EMIT: event NAIK
KartuProfil.vue  (child / anak)
```

| Konsep | Arti | Analogi |
|---|---|---|
| **Component** | tag buatan sendiri, 1 file `.vue` = 1 komponen | blok LEGO |
| **Props** | data yang dikirim **parent → child** | ortu ngasih uang jajan |
| **Emit** | sinyal/kejadian dari **child → parent** | anak lapor ke ortu |
| **State** | data reaktif; bisa lokal (milik 1 komponen) atau di `App.vue` untuk data aplikasi | ingatan |

#### Latihan 2: Komponen pertama + props

Buat file `src/components/KartuProfil.vue`:

```vue
<script setup>
// props = "pintu masuk" data dari parent
// (defineProps bawaan Vue, tidak perlu import)
defineProps({
  nama: String,
  peran: String
})
</script>

<template>
  <div class="card mb-2" style="width: 18rem;">
    <div class="card-body">
      <h5 class="card-title">{{ nama }}</h5>
      <p class="card-text">{{ peran }}</p>
    </div>
  </div>
</template>
```

Pakai di `App.vue`:

```vue
<script setup>
import KartuProfil from './components/KartuProfil.vue'  // 1. IMPORT
</script>

<template>
  <div class="container py-4">
    <!-- 2. PAKAI seperti tag HTML biasa -->
    <KartuProfil nama="Sinta" peran="Frontend Developer" />
    <KartuProfil nama="Andre" peran="Backend Developer" />
  </div>
</template>
```

> Resep membuat komponen cuma dua langkah: **import → pakai sebagai tag**. Selesai. Prop juga bisa dinamis: `:nama="variabel"`.

#### Latihan 3: Emit — anak melapor ke ortu

Ubah `KartuProfil.vue`, tambah tombol:

```vue
<script setup>
defineProps({
  nama: String,
  peran: String
})

// daftarkan event yang bisa dipancarkan ke parent
const emit = defineEmits(['pilih'])
</script>

<template>
  <div class="card mb-2" style="width: 18rem;">
    <div class="card-body">
      <h5 class="card-title">{{ nama }}</h5>
      <p class="card-text">{{ peran }}</p>
      <button class="btn btn-sm btn-primary" @click="emit('pilih', nama)">
        Pilih {{ nama }}
      </button>
    </div>
  </div>
</template>
```

Tangkap di `App.vue`:

```vue
<script setup>
import { ref } from 'vue'
import KartuProfil from './components/KartuProfil.vue'

const namaTerpilih = ref('')

function sambut(nama) {
  namaTerpilih.value = nama
}
</script>

<template>
  <div class="container py-4">
    <h1>{{ namaTerpilih ? 'Kamu memilih: ' + namaTerpilih : 'Silakan pilih!' }}</h1>

    <KartuProfil nama="Sinta" peran="Frontend" @pilih="sambut" />
    <KartuProfil nama="Andre" peran="Backend" @pilih="sambut" />
  </div>
</template>
```

**Alur emit, langkah demi langkah:**

```
1. User klik tombol di KartuProfil
2. KartuProfil memancarkan: emit('pilih', 'Sinta')
3. App.vue menangkap lewat @pilih="sambut"
4. sambut('Sinta') → namaTerpilih.value = 'Sinta'
5. <h1> update otomatis
```

---

### 7.6 Latihan 4: Mini Project — Dropdown, Navigasi Halaman, Cards (15 menit)

Sekarang gabungkan semuanya: state, computed, props, emit, komponen. Targetnya aplikasi **"Tim Kami"**:

```
┌─────────────────────────────────┐
│ [Anggota] [Tentang]   ← navigasi│
│ [Kategori: Semua ▾]  ← dropdown │
│ ┌─────────┐  ┌─────────┐        │
│ │  Card   │  │  Card   │ ← cards│
│ └─────────┘  └─────────┘        │
└─────────────────────────────────┘
```

Buat `src/components/KartuAnggota.vue`:

```vue
<script setup>
defineProps({
  nama: String,
  peran: String,
  kategori: String
})

const emit = defineEmits(['pilih'])
</script>

<template>
  <div class="card h-100">
    <div class="card-body">
      <h5 class="card-title">{{ nama }}</h5>
      <span class="badge bg-secondary mb-2">{{ kategori }}</span>
      <p class="card-text">{{ peran }}</p>
      <button class="btn btn-primary btn-sm" @click="emit('pilih', nama)">
        Pilih
      </button>
    </div>
  </div>
</template>
```

Ganti seluruh `App.vue`:

```vue
<script setup>
import { ref, computed, onMounted } from 'vue'
import KartuAnggota from './components/KartuAnggota.vue'

// ===== STATE =====
const halaman = ref('anggota')      // navigasi: 'anggota' | 'tentang'
const kategori = ref('Semua')       // filter dropdown
const bukaDropdown = ref(false)     // state lokal dropdown (buka/tutup)
const namaTerpilih = ref('')        // diisi dari emit komponen anak

const anggota = ref([
  { nama: 'Budi',  peran: 'Membangun tampilan', kategori: 'Frontend' },
  { nama: 'Sinta', peran: 'Merancang database', kategori: 'Backend' },
  { nama: 'Andre', peran: 'Membangun tampilan', kategori: 'Frontend' },
  { nama: 'Rina',  peran: 'Merancang database', kategori: 'Backend' }
])

// ===== COMPUTED: terfilter ulang otomatis saat kategori berubah =====
const anggotaTampil = computed(() => {
  if (kategori.value === 'Semua') return anggota.value
  return anggota.value.filter(a => a.kategori === kategori.value)
})

// ===== LIFECYCLE: jalan sekali saat aplikasi siap =====
onMounted(() => {
  console.log('App siap! Di aplikasi nyata: cek login / fetch data di sini.')
})

// ===== METHODS =====
function pilihAnggota(nama) {
  namaTerpilih.value = nama
}
</script>

<template>
  <div class="container py-4">

    <!-- NAVIGASI "halaman" (tab) -->
    <ul class="nav nav-pills mb-4">
      <li class="nav-item">
        <button class="nav-link" :class="{ active: halaman === 'anggota' }"
                @click="halaman = 'anggota'">Anggota</button>
      </li>
      <li class="nav-item">
        <button class="nav-link" :class="{ active: halaman === 'tentang' }"
                @click="halaman = 'tentang'">Tentang</button>
      </li>
    </ul>

    <!-- HALAMAN: Anggota -->
    <div v-if="halaman === 'anggota'">

      <p v-if="namaTerpilih" class="alert alert-success">
        Kamu memilih: <strong>{{ namaTerpilih }}</strong>
      </p>

      <!-- DROPDOWN filter -->
      <div class="dropdown mb-3">
        <button class="btn btn-outline-secondary dropdown-toggle"
                @click="bukaDropdown = !bukaDropdown">
          Kategori: {{ kategori }}
        </button>
        <ul v-if="bukaDropdown" class="dropdown-menu show">
          <li v-for="pilihan in ['Semua', 'Frontend', 'Backend']" :key="pilihan">
            <a class="dropdown-item" href="#"
               @click.prevent="kategori = pilihan; bukaDropdown = false">
              {{ pilihan }}
            </a>
          </li>
        </ul>
      </div>

      <!-- CARDS anggota -->
      <div class="row row-cols-1 row-cols-md-2 g-3">
        <div v-for="orang in anggotaTampil" :key="orang.nama" class="col">
          <KartuAnggota :nama="orang.nama" :peran="orang.peran"
                        :kategori="orang.kategori" @pilih="pilihAnggota" />
        </div>
      </div>
    </div>

    <!-- HALAMAN: Tentang -->
    <div v-if="halaman === 'tentang'">
      <div class="card">
        <div class="card-body">
          <h5>Tentang Aplikasi Ini</h5>
          <p>Latihan Bagian 7: state, computed, props, emit, dan komponen.</p>
          <button class="btn btn-outline-primary" @click="halaman = 'anggota'">
            ← Kembali ke Anggota
          </button>
        </div>
      </div>
    </div>

  </div>
</template>
```

**Setiap baris melatih konsep:**

| Bagian kode | Konsep |
|---|---|
| `halaman` + `v-if` | state untuk navigasi antar "halaman" |
| `:class="{ active: ... }"` | class dinamis (`v-bind`, Bagian 5.3d) |
| `bukaDropdown` | state lokal sederhana `true`/`false` |
| `anggotaTampil` | **computed** — filter otomatis saat `kategori` berubah |
| `v-for` + `:key` | render daftar komponen |
| `:nama="orang.nama"` | props dinamis |
| `@pilih="pilihAnggota"` | **emit** child → parent |
| `onMounted` | lifecycle hook |

> **Catatan:** Bootstrap punya dropdown versi JavaScript sendiri, tapi dengan Vue kita cukup `v-if` + state — ini justru cara berpikir Vue: *ubah data, tampilan ikut*.

---

### 7.7 App.vue di Aplikasi Nyata (baca santai, 5 menit)

Di aplikasi besar, `App.vue` berperan sebagai **shell**: state global, tema, user, dan layout yang menetap. Kenali bentuknya (jangan dihafal):

```vue
<script setup>
import { ref, provide, onMounted } from 'vue'
import AppNavbar from './components/AppNavbar.vue'

const tema = ref('light')        // state global sederhana
const user = ref(null)

function gantiTema() {
  tema.value = tema.value === 'light' ? 'dark' : 'light'
}

// provide: kirim data ke SEMUA turunan, tanpa props berantai
provide('temaContext', { tema, gantiTema })

onMounted(async () => {
  user.value = await fetchUserSession()   // misal: cek status login
})
</script>

<template>
  <!-- array syntax: gabung class 'app-container' + isi variabel tema -->
  <div :class="['app-container', tema]">
    <AppNavbar :user="user" />

    <!-- placeholder: isinya ditukar sesuai URL (/about, /dashboard, ...) -->
    <main><RouterView /></main>
  </div>
</template>

<style>
/* GLOBAL: reset & variabel, berlaku ke seluruh aplikasi */
body { margin: 0; font-family: sans-serif; }
</style>

<style scoped>
/* SCOPED: hanya untuk layout App.vue */
.app-container { min-height: 100vh; }
</style>
```

| Konsep | Fungsi |
|---|---|
| `App.vue` sebagai root | kerangka aplikasi: navbar, footer, layout menetap |
| `provide` / `inject` | kirim data ke komponen cucu **tanpa** lewat props di setiap level (anti *"prop drilling"*) |
| `<RouterView />` | navigasi halaman sungguhan via URL (Vue Router) — tab kita di 7.6 adalah simulasinya |
| `<style>` vs `<style scoped>` | global untuk reset/variabel tema; scoped agar CSS tak bocor ke komponen lain |

```
[ App.vue (provide) ] → [ Layout ] → [ Dashboard ] → [ UserCard (inject) ]
                                                        ▲ akses langsung,
                                                          tanpa props menembus
                                                          2 level di atasnya
```

**Checklist skill setelah Bagian 7:** membuat proyek Vite ✓ memahami `App.vue` & `main.js` ✓ `ref()` & `.value` ✓ component ✓ props ✓ emit ✓ computed ✓ `onMounted` ✓ scoped style ✓

---
## Bagian 8: Proyek "Kopi Kita" — Landing Page + Data dari Server Flask

Kita bangun **toko kopi online**: hero section cantik (CSS custom), lalu daftar produk dalam cards — datanya bukan hardcode, tapi **diambil dari server Python (Flask)** yang kita jalankan sendiri.

```
              KOMPUTER KAMU
┌────────────────────────────────────────┐
│  Browser                               │
│    │                                   │
│    ├─ localhost:5173  ← app Vue (Vite) │
│    │      │  fetch (minta JSON)        │
│    │      ▼                            │
│    └─ localhost:5000  ← server Flask   │
│           /api/produk                  │
│           (baca data/produk.json)      │
└────────────────────────────────────────┘

Terminal 1:  npm run dev      → Vue jalan di :5173
Terminal 2:  python app.py    → Flask jalan di :5000
```

> **Kenapa dipisah?** Di dunia nyata, frontend dan backend dikerjakan terpisah — dan satu API bisa dipakai web, mobile, dan aplikasi lain sekaligus. **API** = "jendela pelayanan" server; `/api/produk` adalah **endpoint** (alamat spesifik jendela itu).

---

### 8.1 Setup Proyek + Bootstrap (7 menit)

```bash
npm create vite@latest toko-kopi -- --template vue
cd toko-kopi
npm install
npm run dev
```

Tambahkan Bootstrap (online/CDN — cara tercepat) ke `index.html` dalam `<head>`, lalu kosongkan isi `App.vue`:

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
```

> **Strategi styling di bagian ini:** CSS **custom** untuk hero (biar paham konsep dasarnya), **Bootstrap** untuk cards & grid (biar cepat). Campur keduanya adalah pola yang sangat umum di dunia nyata.

---

### 8.2 Hero Section dengan CSS Custom (15 menit)

Hero = bagian paling atas landing page: judul besar, tagline, tombol ajakan (CTA).

```vue
<template>
  <header class="hero">
    <div class="hero-emoji">☕</div>
    <h1 class="hero-title">Kopi Kita</h1>
    <p class="hero-sub">Kopi pilihan petani lokal, harga bersahabat.</p>
    <a href="#produk" class="btn btn-warning btn-lg">Lihat Produk</a>
  </header>
</template>

<style scoped>
.hero {
  min-height: 75vh;
  display: flex;
  flex-direction: column;
  justify-content: center;   /* pusat vertikal */
  align-items: center;       /* pusat horizontal */
  text-align: center;
  padding: 3rem 1.5rem;
  background: linear-gradient(135deg, #2b1a12, #7f5539);
  color: #ffffff;
}
.hero-emoji  { font-size: 4rem; }
.hero-title  { font-size: 3rem; font-weight: 800; }
.hero-sub    { font-size: 1.25rem; opacity: 0.85; margin-bottom: 1.5rem; }

/* Responsive: layar kecil → font mengecil */
@media (max-width: 576px) {
  .hero-title { font-size: 2rem; }
}
</style>
```

**CSS yang baru kita pakai:**

| Properti | Fungsi |
|---|---|
| `linear-gradient(135deg, a, b)` | background gradasi dua warna, arah diagonal |
| `min-height: 75vh` | tinggi minimal 75% layar (`vh` = viewport height) |
| `display: flex` + `justify-content`/`align-items` | cara modern memusatkan konten |
| `opacity: 0.85` | sedikit transparan |
| `@media (max-width: 576px)` | aturan khusus layar HP — ini kunci **responsive** |

**Cara lain hias hero (pilih selera):**
1. **Vector gratis:** unduh SVG dari [unDraw](https://undraw.co) atau [Heroicons](https://heroicons.com), simpan di `src/assets/`, tampilkan dengan `<img src="...">`
2. **Foto background:** ganti `background` jadi
   ```css
   background: linear-gradient(rgba(43,26,18,0.7), rgba(43,26,18,0.7)),
               url('https://link-foto.jpg') center/cover;
   ```
   (gradasi gelap di atas foto = teks tetap terbaca — trik "overlay")

---

### 8.3 Komponen KartuProduk — Dulu, Baru Data (20 menit)

> **Prinsip penting:** bangun UI dengan **data dummy dulu**, sambungkan ke server belakangan. Kalau data tidak muncul nanti, kita tahu masalahnya di server/koneksi — bukan di komponen. Ini cara kerja developer sungguhan.

Buat `src/components/KartuProduk.vue`. Sekarang props-nya **satu object utuh** (variasi dari Bagian 7 yang pakai props terpisah):

```vue
<script setup>
defineProps({
  produk: {
    type: Object,
    required: true
  }
})

const emit = defineEmits(['beli'])   // rekap emit, Bagian 7.5
</script>

<template>
  <div class="card h-100 shadow-sm">
    <!-- :src = gambar diambil dari data! (v-bind, Bagian 5.3d) -->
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
```

**Yang perlu dicatat:**
- `toLocaleString('id-ID')` → `45000` tampil jadi `45.000` (format Indonesia)
- `mt-auto` → dorong harga & tombol ke dasar card, jadi semua card rapi setinggi
- Ternary di badge → stok habis otomatis jadi merah "Habis"

Sekarang tes dengan 2 produk dummy di `App.vue`:

```vue
<script setup>
import KartuProduk from './components/KartuProduk.vue'

// array biasa, TANPA ref — karena tidak akan berubah
// (ref hanya untuk data yang berubah, ingat Bagian 7.3)
const produkDummy = [
  { id: 1, nama: 'Kopi Gayo', deskripsi: 'Body tebal, aroma rempah.',
    harga: 45000, stok: 12, gambar: 'https://placehold.co/400x300/7f5539/ffffff?text=Kopi+Gayo' },
  { id: 2, nama: 'Kopi Robusta Lampung', deskripsi: 'Kafein tinggi, pahit mantap.',
    harga: 32000, stok: 0, gambar: 'https://placehold.co/400x300/9c6644/ffffff?text=Robusta' }
]
</script>

<template>
  <header class="hero">
    <!-- ... isi hero dari langkah 8.2 ... -->
  </header>

  <main class="container py-5" id="produk">
    <h2 class="mb-4">Produk Kami</h2>

    <div class="row row-cols-1 row-cols-sm-2 row-cols-md-3 g-4">
      <div v-for="item in produkDummy" :key="item.id" class="col">
        <KartuProduk :produk="item" @beli="console.log(item)" />
      </div>
    </div>
  </main>
</template>
```

`row-cols-*` = jumlah kolom per baris menyesuaikan layar (1 kolom di HP, 2 di tablet, 3 di desktop). Simpan, lihat browser — **landing page + 2 cards sudah hidup.** 🎉

---

### 8.4 Flask: Server Data Kita (15 menit)

Di **dalam** folder proyek, buat struktur:

```
toko-kopi/
├── index.html
├── src/            ← dunia Vue
└── backend/        ← dunia Python
    ├── app.py
    └── data/
        └── produk.json
```

**`backend/data/produk.json`** (gambar pakai layanan placeholder; nanti bisa diganti foto sendiri):

```json
[
  { "id": 1, "nama": "Kopi Gayo", "deskripsi": "Body tebal, aroma rempah khas dataran tinggi Gayo.", "harga": 45000, "stok": 12, "kategori": "Arabika", "gambar": "https://placehold.co/400x300/7f5539/ffffff?text=Kopi+Gayo" },
  { "id": 2, "nama": "Kopi Toraja", "deskripsi": "Earthy dengan sentuhan cokelat gelap.", "harga": 52000, "stok": 7, "kategori": "Arabika", "gambar": "https://placehold.co/400x300/432818/e6ccb2?text=Toraja" },
  { "id": 3, "nama": "Kopi Robusta Lampung", "deskripsi": "Kafein tinggi, pahit mantap untuk kopi susu.", "harga": 32000, "stok": 0, "kategori": "Robusta", "gambar": "https://placehold.co/400x300/9c6644/ffffff?text=Robusta" },
  { "id": 4, "nama": "Kopi Kintamani", "deskripsi": "Notes citrus segar khas Bali.", "harga": 55000, "stok": 9, "kategori": "Arabika", "gambar": "https://placehold.co/400x300/d4a373/432818?text=Kintamani" },
  { "id": 5, "nama": "Kopi Flores Bajawa", "deskripsi": "Aroma manis seperti brownies hangat.", "harga": 48000, "stok": 5, "kategori": "Arabika", "gambar": "https://placehold.co/400x300/6f4518/ffffff?text=Bajawa" },
  { "id": 6, "nama": "Green Bean 1kg", "deskripsi": "Biji mentah, untuk kamu yang suka roast sendiri.", "harga": 120000, "stok": 3, "kategori": "Biji", "gambar": "https://placehold.co/400x300/b08968/2b1a12?text=Green+Bean" }
]
```

**`backend/app.py`:**

```python
from flask import Flask, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)   # izinkan app Vue (localhost:5173) mengambil data dari sini

@app.route("/api/produk")
def ambil_produk():
    with open("data/produk.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
```

Jalankan di **terminal kedua**:

```bash
cd backend
pip install flask flask-cors
python app.py
```

Buka `http://localhost:5000/api/produk` di browser. Kalau kamu melihat JSON — **selamat, kamu baru saja membuat API pertamamu!** 🚀

> **Apa itu CORS?** Browser melarang halaman mengambil data dari "asal lain" (beda port = beda asal) tanpa izin. `CORS(app)` = Flask mengirim header "aku izinkan". Tanpa ini, console akan muncul error `blocked by CORS policy`.
>
> **Kenapa bukan `python -m http.server`?** Server statis itu *tidak bisa* mengirim header izin, jadi browser tetap blokir. Flask membuat kita yang pegang kendali.

**Varian CSV (opsional tapi sering dipakai):** tambahkan endpoint ini — backend membaca CSV, frontend tetap menerima JSON:

```python
import csv

@app.route("/api/produk-csv")
def ambil_produk_csv():
    with open("data/produk.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:                 # semua nilai CSV = string!
        r["id"] = int(r["id"])
        r["harga"] = int(r["harga"])
        r["stok"] = int(r["stok"])
    return jsonify(rows)
```

> **Pelajaran:** format antar frontend–backend cukup SATU (JSON). Kalau datamu CSV/Excel, biarkan Python yang mengonversi. Dan hati-hati: teks yang mengandung koma di CSV harus dibungkus tanda kutip.

**Pakai foto sendiri?** Taruh di `backend/static/gambar/kopi-gayo.jpg`, lalu isi field `gambar` dengan `http://localhost:5000/static/gambar/kopi-gayo.jpg` (Flask otomatis menyajikan folder `static`).

---

### 8.5 Vue Mengambil Data: `fetch` + async/await (15 menit)

Sekarang bagian ajaibnya — ganti data dummy di `App.vue` dengan data dari server:

```vue
<script setup>
import { ref, onMounted } from 'vue'
import KartuProduk from './components/KartuProduk.vue'

// state (Bagian 7.3) — sekarang data akan BERUBAH, maka pakai ref
const produk = ref([])       // diisi dari server
const memuat = ref(true)     // sedang memuat?
const pesanError = ref('')   // kalau gagal

onMounted(async () => {
  try {
    const res = await fetch('http://localhost:5000/api/produk')
    if (!res.ok) throw new Error('Server menjawab: ' + res.status)
    produk.value = await res.json()
  } catch (err) {
    pesanError.value = 'Gagal memuat produk. Pastikan Flask jalan. (' + err.message + ')'
  } finally {
    memuat.value = false
  }
})
</script>
```

**Membaca mantra baru:**

| Kode | Arti |
|---|---|
| `fetch(url)` | minta data ke server (mengembalikan "janji" / Promise) |
| `await` | "tunggu sampai janjinya selesai" — jangan lanjut dulu |
| `await res.json()` | ubah badan respons (teks) jadi array/object JavaScript |
| `try / catch / finally` | kalau gagal, tangkap errornya; `finally` jalan apa pun yang terjadi |
| `if (!res.ok)` | server bisa menjawab tapi isinya "404 tidak ada" — cek dulu |

Dan di `<template>`, tampilkan **tiga kemungkinan** (kondisi berantai — rekap `v-if` Bagian 5.3b). Bagian hero tidak berubah, kita ganti isi `<main>`:

```html
<main class="container py-5" id="produk">
  <h2 class="mb-4">Produk Kami</h2>

  <!-- 1. Sedang memuat -->
  <div v-if="memuat" class="text-center py-5">
    <div class="spinner-border text-warning"></div>
    <p class="mt-2">Memuat produk dari server...</p>
  </div>

  <!-- 2. Gagal -->
  <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

  <!-- 3. Sukses -->
  <div v-else class="row row-cols-1 row-cols-sm-2 row-cols-md-3 g-4">
    <div v-for="item in produk" :key="item.id" class="col">
      <KartuProduk :produk="item" @beli="console.log(item)" />
    </div>
  </div>
</main>
```

Refresh browser. Enam produk datang dari Flask → masuk ke `ref` → `v-for` menggilingnya jadi cards. **Kamu baru saja membangun frontend + backend sungguhan.** 💪

> **Tabel penyelamatan (simpan ini):**

| Gejala | Penyebab | Solusi |
|---|---|---|
| Console: `blocked by CORS policy` | `flask-cors` belum terpasang | `pip install flask-cors`, restart Flask |
| `fetch failed` / connection refused | Flask belum jalan | jalankan `python app.py` |
| `Server menjawab: 404` | salah path/URL | cek `/api/produk` langsung di browser |
| Cards kosong tapi tidak error | struktur JSON tidak sesuai | bandingkan nama field (`nama`, `gambar`...) |
| Pengguna Mac: port 5000 dipakai AirPlay | bawaan macOS | ganti `port=5001` di `app.py` + URL fetch |

---

### 8.6 Bonus: Pencarian + Keranjang (10 menit)

**Pencarian** — rekap `v-model` + `computed` (Bagian 5.4, 7.6):

```js
import { ref, computed, onMounted } from 'vue'

const kataKunci = ref('')
const produkTampil = computed(() =>
  produk.value.filter(p =>
    p.nama.toLowerCase().includes(kataKunci.value.toLowerCase())
  )
)
```

```html
<input v-model="kataKunci" class="form-control mb-4" placeholder="Cari kopi...">
<!-- ganti sumber v-for -->
<div v-for="item in produkTampil" :key="item.id" class="col">
```

**Keranjang** — rekap `emit` (tombol Beli di KartuProduk sudah memancarkan `emit('beli', produk)`):

```js
const keranjang = ref([])

function masukkanKeranjang(p) {
  keranjang.value.push(p)
}
```

```html
<h2 class="mb-4">
  Produk Kami
  <span v-if="keranjang.length" class="badge bg-warning text-dark">
    Keranjang: {{ keranjang.length }}
  </span>
</h2>

<!-- ganti handler -->
<KartuProduk :produk="item" @beli="masukkanKeranjang" />
```

Klik "Beli" → child memancarkan event → parent menangkap → state `keranjang` berubah → badge update. Seluruh perjalanan Bagian 5–7 bekerja dalam satu klik. ✨

---

## Ringkasan Perjalanan

| Tahap | Yang Dipelajari | Manfaat |
|-------|----------------|---------|
| JavaScript (Bagian 1) | Variabel, function, array, object | Bahan bakar logika aplikasi |
| HTML (Bagian 2) | Struktur halaman, `id`, `class` | Kerangka tampilan |
| DOM (Bagian 3) | Halaman sebagai "pohon" | Paham cara browser membaca HTML |
| Vanilla JS (Bagian 4) | `getElementById`, `addEventListener` | Paham cara kerja "di balik layar" |
| Vue.js CDN (Bagian 5) | `data`, `methods`, `v-if`, `v-for`, `v-model` | Data berubah → tampilan otomatis ikut |
| Bootstrap (Bagian 6) | Class utility, grid, komponen | Tampilan rapi tanpa nulis CSS |
| Vite + SFC (Bagian 7) | `App.vue`, `main.js`, `<script setup>` | Kode terorganisir per komponen |
| Composition API (Bagian 7) | `ref`, `computed`, `onMounted` | Cara modern menulis Vue |
| Component, Props & Emit (Bagian 7) | komunikasi parent ↔ child | Aliran data jelas, UI reusable |
| Hero + CSS custom (Bagian 8) | flex, gradient, `vh`, `@media` | Landing page buatan sendiri |
| Flask + API (Bagian 8) | endpoint, JSON, CORS | Data dari server sungguhan |
| fetch + async/await (Bagian 8) | `try/catch/finally`, loading/error state | Frontend ↔ backend terhubung |

## Saran Latihan Selanjutnya

1. **Modifikasi to-do list (Bagian 5)** — tambah fitur edit tugas atau filter (semua / selesai / belum)
2. **Counter keranjang belanja (murni Vue)** — daftar produk, tombol +/-, total harga pakai `computed`
3. **Tantangan Bagian 7** — tombol hapus anggota (emit baru), tutup dropdown saat klik di luar *(hint: `onMounted` + `addEventListener` di `document`)*, refactor dropdown jadi komponen `PilihKategori.vue`
4. **Tantangan Bagian 8** — filter kategori dengan dropdown (field `kategori` sudah ada di data), ganti gambar placeholder dengan foto sendiri di `backend/static/`
5. **Arah baru: kirim data balik ke server** — checkout keranjang dengan `fetch` metode POST: `method: 'POST'`, `headers: {'Content-Type': 'application/json'}`, `body: JSON.stringify(keranjang)` — kebalikan dari Bagian 8
6. **Satu server saja** — `npm run build` menghasilkan folder `dist`; suruh Flask menyajikannya → CORS tidak diperlukan
7. **Level framework berikutnya** — Vue Router (URL sungguhan + `<RouterView>`), Pinia (state management), atau `npm create vue@latest` untuk proyek lengkap
8. **Dokumentasi resmi** — [vuejs.org/guide](https://vuejs.org/guide/introduction.html), [getbootstrap.com](https://getbootstrap.com/docs/5.3/getting-started/introduction/), [Flask](https://flask.palletsprojects.com/), [fetch di MDN](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch)

Selamat belajar! Kalau ada bagian yang mau diperdalam (slots, `watch`, lifecycle lengkap, props validation, atau deploy ke internet), tinggal tanya saja. 💪
