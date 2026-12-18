# Materi Belajar Vue.js untuk Pemula

Materi ini disusun bertahap: **JavaScript → HTML → DOM → Interaksi JS & DOM → Vue.js → Bootstrap → Vite & Components → Proyek Flask + Vue → Dashboard ala Email → SQLite + Chart**. Konsepnya dibangun satu per satu supaya kamu paham *kenapa* Vue.js itu ada, bukan sekadar *cara pakainya*.

**Peta perjalanan:**

| Bagian | Topik | Estimasi |
|--------|-------|----------|
| 1 | Konsep dasar JavaScript | ±20 menit |
| 2 | HTML dasar | ±10 menit |
| 3 | Apa itu DOM? | ±10 menit |
| 4 | Interaksi JavaScript dengan DOM (cara manual) | ±20 menit |
| 5 | Vue.js — data yang reactive (via CDN) | ±30 menit |
| 6 | Bootstrap — tampilan tanpa ngoding CSS (+ grid row/column detail) | ±35 menit |
| 7 | App.vue, Component & Composition API (Vite) | ±60 menit |
| 8 | Proyek "Aplikasi Vue Luqman" — Flask + Vue | ±90 menit |
| 9 | Bootstrap Grid dalam aksi — dashboard ala email (Bagian 9) | ±40 menit |
| 10 | SQLite → Flask → Chart.js di Vue — dashboard penjualan | ±40 menit |

Target pembaca: **pemula JavaScript** — tidak perlu pengalaman framework apa pun. Cukup komputer, browser, dan rasa penasaran. 👟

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
```

### 6.2 Konsep Dasar Bootstrap

*(Grid `row`/`column` — senjata utama Bootstrap — dibedah tuntas di 6.3 di bawah.)*

**a) Utility class** — styling tanpa CSS:

```html
<button class="btn btn-primary">Tombol Biru</button>
<button class="btn btn-danger btn-lg">Tombol Merah Besar</button>
<p class="text-center mt-3">Teks di tengah dengan margin atas</p>
```

**b) Komponen siap pakai:**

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

### 6.3 Grid: Row & Column Secara Detail 🧱

Kalau satu hal saja yang harus kamu kuasai dari Bootstrap, pilihlah **grid system**. Hampir semua layout di internet — landing page, galeri, dashboard, aplikasi email — pada dasarnya hanyalah **pembagian kolom**. Grid Bootstrap membagi setiap baris menjadi **12 kolom** virtual, dan kita yang menentukan tiap elemen "menyewa" berapa kolom.

**a) Anatomi: `container` → `row` → `col`**

```
container          ← "kanvas" halaman: lebarnya dibatasi & diletakkan di tengah
└── row            ← baris: anak langsungnya WAJIB col (tidak boleh lain)
    ├── col-4      ← menyewa 4 dari 12 kolom (= ⅓ lebar)
    ├── col-4      ← 4 dari 12
    └── col-4      ← 4 dari 12  →  4+4+4 = 12 → pas penuh satu baris
```

Aturan mainnya cuma tiga:
1. `col` harus anak langsung dari `row` (jangan loncat).
2. Angkanya maksimal 12 per baris.
3. Total lebih dari 12? Kelebihannya **turun ke baris baru** — bukan error. Ini justru dipakai untuk galeri (lihat b).

**b) Tiga bentuk penulisan `col`**

| Bentuk | Artinya | Contoh hasil |
|---|---|---|
| `col` (tanpa angka) | semua `col` dalam satu `row` berbagi rata | 3× `col` → masing-masing 4/12 |
| `col-N` | lebar tetap N/12, **di semua ukuran layar** | `col-8` + `col-4` → 8:4 selalu |
| `col-{bp}-N` | N/12 **hanya saat layar ≥ `bp`**; di bawahnya jadi `col-12` (penuh) | `col-md-6` → setengah di tablet ke atas, penuh di HP |

**c) Breakpoint — "mulai ukuran mana aturan ini berlaku"**

| Prefiks | Aktif saat layar ≥ | Kira-kira perangkat |
|---|---|---|
| *(tanpa prefiks)* | semua ukuran | HP |
| `sm` | 576px | HP landscape |
| `md` | 768px | tablet |
| `lg` | 992px | laptop |
| `xl` | 1200px | desktop |
| `xxl` | 1400px | desktop besar |

Bootstrap berpola **mobile-first**: aturan tanpa prefiks berlaku untuk semua ukuran, prefiks "menaikkan" aturan untuk layar yang lebih besar. Pola yang paling sering dipakai di dunia nyata — galeri kartu:

```html
<div class="row g-3">
  <div class="col-12 col-md-6 col-lg-4"> ... kartu 1 ... </div>
  <div class="col-12 col-md-6 col-lg-4"> ... kartu 2 ... </div>
  <div class="col-12 col-md-6 col-lg-4"> ... kartu 3 ... </div>
</div>
```

Dibaca: di HP tiap kartu penuh layar (1 per baris); mulai tablet 2 per baris; mulai laptop 3 per baris. Satu class, tiga perilaku.

**d) Gutter — jarak antar kolom**

| Class | Efek |
|---|---|
| *(tanpa)* | jarak default antar kolom |
| `g-0` s.d. `g-5` | atur jarak antar kolom & baris (0 = menempel) |
| `gx-*` / `gy-*` | jarak horizontal / vertikal saja |

`g-0` sering dipakai untuk shell aplikasi (sidebar menempel ke konten), `g-3` untuk galeri kartu.

**e) Playground — eksperimen 10 menit** 🔬

Simpan sebagai `grid-playground.html`, buka di browser, lalu ikuti daftar eksperimen di bawahnya:

```html
<!DOCTYPE html>
<html>
<head>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    /* kotak berwarna supaya batas tiap kolom TERLIHAT */
    .demo        { background: #ffe08a; border: 1px solid #d3a900; padding: .75rem; text-align: center; }
    .demo-biru   { background: #bde0fe; border-color: #3a86ff; }
    .demo-pink   { background: #ffC8dd; border-color: #d64d9e; }
  </style>
</head>
<body class="py-4">

  <div class="container">

    <!-- Eksperimen 1: col tanpa angka = berbagi rata -->
    <div class="row mb-3">
      <div class="col"><div class="demo">col</div></div>
      <div class="col"><div class="demo">col</div></div>
      <div class="col"><div class="demo">col</div></div>
    </div>

    <!-- Eksperimen 2: pembagian manual 8:4 -->
    <div class="row mb-3">
      <div class="col-8"><div class="demo">col-8</div></div>
      <div class="col-4"><div class="demo demo-biru">col-4</div></div>
    </div>

    <!-- Eksperimen 3: responsive 1 → 2 → 3 kartu per baris -->
    <div class="row g-3 mb-3">
      <div class="col-12 col-md-6 col-lg-4"><div class="demo">col-12 col-md-6 col-lg-4</div></div>
      <div class="col-12 col-md-6 col-lg-4"><div class="demo demo-biru">col-12 col-md-6 col-lg-4</div></div>
      <div class="col-12 col-md-6 col-lg-4"><div class="demo demo-pink">col-12 col-md-6 col-lg-4</div></div>
    </div>

    <!-- Eksperimen 5: nesting — row di dalam col (kunci layout dashboard!) -->
    <div class="row mb-3">
      <div class="col-4"><div class="demo">col-4 (sidebar)</div></div>
      <div class="col-8">
        <div class="demo demo-biru mb-2">col-8 (area utama)</div>
        <div class="row">
          <div class="col-6"><div class="demo demo-pink">col-6 (kiri)</div></div>
          <div class="col-6"><div class="demo demo-pink">col-6 (kanan)</div></div>
        </div>
      </div>
    </div>

  </div>
</body>
</html>
```

Yang harus kamu coba (kecilkan-besarkan jendela browser sambil melihat):
1. **Eksperimen 1:** tambah satu `col` lagi → lima jadi rata semua? Ya, `col` selalu berbagi rata apa pun jumlahnya.
2. **Eksperimen 2:** ganti `col-8` → `col-6` → pembagian jadi 6:4; ada ruang kosong 2 kolom di kanan (kolom tidak wajib total 12).
3. **Eksperimen 3:** kecilkan jendela pelan-pelan → 3 kotak jadi 2 per baris, lalu 1 per baris. Itu `lg` → `md` → dasar bekerja.
4. **Eksperimen 4:** pada Eksperimen 3, tambahkan kotak ke-4 `col-12 col-md-6 col-lg-4` → dia turun baris sendiri (3+1) — total kolom melampaui 12 otomatis wrap.
5. **Eksperimen 5 (nesting):** row boleh berada **di dalam col** — area utama dipecah lagi. Inilah pola yang akan kita pakai di Bagian 9: shell dipecah grid, isinya dipecah grid lagi.

> **Grid vs Flexbox — kapan pakai yang mana?** Grid (`row`/`col`) untuk **kerangka halaman** yang terbagi dua dimensi (kiri-kanan, atas-bawah); flex (`d-flex`, `gap`, `justify-content`) untuk **isi dalam satu arah** (barisan tombol, strip kartu, center konten). Aturan praktis proyek kita: **grid = tulang, flex = otot.** `.product-list` di Bagian 8 itu flex; kerangka dashboard di Bagian 9 nanti grid — dan keduanya sering hidup berdampingan.

### 6.4 Gabungan: Vue + Bootstrap (To-Do List Versi Rapi) ✨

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

**Satu setup kecil lagi** — buka `vite.config.js` dan samakan isinya:

```js
import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
})
```

`resolve.alias` memasang pintasan: **`@` = folder `src`**. Jadi `import KartuProfil from '@/components/KartuProfil.vue'` sama dengan `'./src/components/KartuProfil.vue'` — dari folder sedalam apa pun, import-nya tetap pendek. Restart `npm run dev` setelah mengubah file ini.

> Mulai bagian ini kita juga menulis `<script setup lang="ts">`. Vite memahami TypeScript tanpa setup tambahan — dan selama tidak ada anotasi tipe, kode TypeScript itu sama persis dengan JavaScript. Kita hanya membuka pintunya (dipakai serius di Bagian 8.5).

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
<script setup lang="ts">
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

Di `<script setup lang="ts">`, state dibuat pakai `ref()`:

```js
import { ref } from 'vue'

const nama = ref('Budi')
```

Anggap `ref` sebagai **kotak reaktif**. Cara akses isinya:

- di **JavaScript**: `nama.value` ← pakai `.value`
- di **template**: `{{ nama }}` ← tanpa `.value`, Vue yang bongkar otomatis

> ⚠️ Aturan pendek anti-pusing: **di script pakai `.value`, di template tidak.**

**Kamus translasi** dari Options API (Bagian 5) ke Composition API (sekarang):

| Options API (Bagian 5) | `<script setup lang="ts">` (sekarang) |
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
<script setup lang="ts">
import { ref } from 'vue'

const nama = ref('Budi')
</script>

<template>
  <h1>Halo, {{ nama }}!</h1>
</template>
```

**Step 2 — klik untuk berubah jadi Andre:**

```vue
<script setup lang="ts">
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
<script setup lang="ts">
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
<script setup lang="ts">
import KartuProfil from '@/components/KartuProfil.vue'  // 1. IMPORT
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
<script setup lang="ts">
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
<script setup lang="ts">
import { ref } from 'vue'
import KartuProfil from '@/components/KartuProfil.vue'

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
<script setup lang="ts">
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
<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import KartuAnggota from '@/components/KartuAnggota.vue'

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
<script setup lang="ts">
import { ref, provide, onMounted } from 'vue'
import AppNavbar from '@/components/AppNavbar.vue'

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
## Bagian 8: Proyek "Aplikasi Vue Luqman" — Landing Page + Data dari Server Flask

Kita bangun **toko sepatu online**: hero dengan gambar background, lalu daftar product dalam cards — datanya mula-mula dummy, lalu **diambil dari server Python (Flask)** yang kita jalankan sendiri. Satu kerangka `App.vue` dipakai dari awal sampai akhir — hanya isinya yang tumbuh step demi step:

```
App.vue
├── .hero-section       ← judul besar + tagline (background image)
└── .product-section    ← "List Product"
    └── .product-list   ← barisan <ProductCard> hasil v-for
```

```
              KOMPUTER KAMU
┌────────────────────────────────────────┐
│  Browser                               │
│    │                                   │
│    ├─ localhost:5173  ← app Vue (Vite) │
│    │      │  fetch (minta JSON)        │
│    │      ▼                            │
│    └─ localhost:5000  ← server Flask   │
│           /api/products                │
│           (baca data/products.json)    │
└────────────────────────────────────────┘

Terminal 1:  npm run dev      → Vue jalan di :5173
Terminal 2:  python app.py    → Flask jalan di :5000
```

> **Kenapa dipisah?** Di dunia nyata, frontend dan backend dikerjakan terpisah — dan satu API bisa dipakai web, mobile, dan aplikasi lain sekaligus. **API** = "jendela pelayanan" server; `/api/products` adalah **endpoint** (alamat spesifik jendela itu).

---

### 8.1 Setup Proyek + Bootstrap + Alias `@` (10 menit)

```bash
npm create vite@latest toko-sepatu -- --template vue
cd toko-sepatu
npm install
npm run dev
```

Tambahkan Bootstrap (online/CDN — cara tercepat) ke `index.html` dalam `<head>`:

```html
<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
```

Lalu buka `vite.config.js` dan samakan isinya:

```js
import { fileURLToPath, URL } from 'node:url'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vite.dev/config/
export default defineConfig({
  plugins: [vue()],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
})
```

Dua hal yang terpasang di sini:

| Setup | Fungsi |
|---|---|
| `plugins: [vue()]` | supaya Vite mengerti file `.vue` |
| `resolve.alias` | `@` = folder `src` → `import ProductCard from '@/components/ProductCard.vue'` sama dengan `'./src/components/ProductCard.vue'`, dari folder sedalam apa pun tetap pendek |

Terakhir, siapkan dua folder gambar (file contoh tersedia di bundle pendamping `toko-sepatu-steps`):

```
toko-sepatu/
├── index.html
├── public/              ← foto product — disajikan apa adanya di root URL
│   ├── sepatu_1.jpg
│   ├── ...
│   └── sepatu_6.jpg
├── src/
│   ├── assets/          ← gambar desain — "dimiliki" Vite, dipakai lewat CSS/import
│   │   └── hero-bg.jpg
│   ├── main.js
│   ├── App.vue
│   └── components/
│       └── ProductCard.vue
└── backend/             ← dibuat di langkah 8.4
```

> **`public/` vs `src/assets/` — kapan pakai yang mana?** File di `public/` dilayani apa adanya: `public/sepatu_1.jpg` → `http://localhost:5173/sepatu_1.jpg`. File di `src/assets/` diproses Vite: bisa dipakai di CSS (`url('@/assets/hero-bg.jpg')`) dan ikut dioptimasi saat build. Praktik umum: foto product (banyak, datang dari data) di `public/`; gambar desain (hero, logo) di `assets/`.

> **Kenapa `lang="ts"`?** Sepanjang proyek ini kita menulis `<script setup lang="ts">`. Vite memahami TypeScript langsung, tanpa install tambahan — dan selama kita tidak menulis anotasi tipe, kode TypeScript itu sama persis dengan JavaScript. Kita hanya "membuka pintunya" (contoh manfaatnya muncul di 8.5).

---

### 8.2 Kerangka App.vue + Hero dengan Gambar Background (15 menit)

Hapus seluruh isi `App.vue` bawaan Vite, ganti dengan **kerangka dasar** (step 0):

```vue
<template>

  <div class="hero-section">
    <h1>Ini aplikasi Vue Luqman</h1>
    <p>Ini adalah lorem ipsum</p>

    <div class="product-section">
      <h2>List Product</h2>
      <p class="placeholder">Daftar product akan muncul di sini.</p>
    </div>
  </div>

</template>

<script setup lang="ts">
// Titik awal — belum ada logika apa pun.
// Bagian ini akan terisi di step-step berikutnya.
</script>

<style>
/* GLOBAL (tanpa 'scoped') — berlaku ke SELURUH aplikasi */
body {
  font-family: Arial, Helvetica, sans-serif;
}
</style>

<style scoped>
/* SCOPED — hanya berlaku untuk komponen ini */
.hero-section {
  background-color: rgb(14, 14, 17);
  color: #fff;
  text-align: center;
  padding: 2rem;
  border-radius: 12px;
  margin-bottom: 2rem;
}

.product-section {
  text-align: center;
}

.placeholder {
  color: #aaa;
}
</style>
```

Simpan — browser menampilkan hero gelap dengan judul putih dan teks penanda di bawahnya. Perhatikan kita memakai **dua blok style sekaligus**:

| Blok | Berlaku untuk | Kapan dipakai |
|---|---|---|
| `<style>` | seluruh aplikasi (**global**) | font dasar, reset, variabel tema |
| `<style scoped>` | hanya komponen ini | styling spesifik — CSS-nya tidak bocor ke komponen lain |

> **Eksperimen 1 menit:** tambahkan `color: red;` di dalam `body { ... }` blok global — SEMUA teks aplikasi ikut merah. Hapus lagi, dan coba tambahkan di `.hero-section` (scoped) — hanya hero yang berubah. Itu rasanya global vs scoped.

Sekarang tingkatkan hero dengan **gambar background** (step 1) — pastikan `hero-bg.jpg` sudah ada di `src/assets/`, lalu ubah `.hero-section` menjadi:

```css
.hero-section {
  background-color: rgb(14, 14, 17);  /* warna dasar — terlihat sebelum gambar termuat */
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
```

Kamus CSS barunya:

| Properti | Fungsi |
|---|---|
| `background-image: url(...)` | gambar latar; `@/assets/...` bisa dipakai karena alias `@` sudah diatur di 8.1 |
| `background-size: cover` | gambar memenuhi kontainer (dipotong kalau proporsinya beda) |
| `background-position: center` | bagian tengah gambar yang ditampilkan |
| `background-repeat: no-repeat` | gambar tidak di-tile berkali-kali |
| `border-radius: 12px` | sudut kontainer membulat |

Dan jangan lupa responsivenya — ini kunci di layar HP:

```css
/* Responsive: font judul mengecil di layar HP */
@media (max-width: 576px) {
  .hero-section h1 { font-size: 1.6rem; }
}
```

> **Kalau teks susah dibaca di atas foto:** pakai trik "overlay" — selipkan gradasi gelap sebagai **layer pertama** `background-image`:
> ```css
> background-image: linear-gradient(rgba(14,14,17,0.75), rgba(14,14,17,0.75)),
>                   url('@/assets/hero-bg.jpg');
> ```
> Layer digambar dari depan ke belakang: gradasi semi-transparan menutupi foto → teks tetap kontras. (Properti `cover/center/no-repeat` tetap berlaku untuk layer terakhir.)

---

### 8.3 Komponen ProductCard — Dulu, Baru Data (20 menit)

> **Prinsip penting:** bangun UI dengan **data dummy dulu**, sambungkan ke server belakangan. Kalau nanti data tidak muncul, kita tahu masalahnya di server/koneksi — bukan di komponen. Ini cara kerja developer sungguhan.

Buat `src/components/ProductCard.vue`. Dibanding latihan Bagian 7, ada dua variasi: props-nya **satu field satu prop**, dan sebagian punya **nilai default**:

```vue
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
```

**Yang perlu dicatat:**

| Kode | Artinya |
|---|---|
| `required: true` | wajib dikirim parent — kalau lupa, Vue memberi warning di console |
| `default: 0` / `default: false` | field yang tidak dikirim memakai default — inilah yang membuat data boleh "tidak lengkap" |
| `'★'.repeat(rating)` | method string JavaScript: ulang `"★"` sebanyak `rating` kali |
| `:disabled="stock === 0"` | atribut HTML di-binding dari data — tombol mati saat stok habis |
| `toLocaleString('id-ID')` | `25000` tampil sebagai `25.000` (format Indonesia) |
| `mt-auto` + `d-flex flex-column` | dorong harga & tombol ke dasar card → semua card rapi setinggi |

Sekarang pakai di `App.vue` (step 2) — inilah **bentuk lengkap kerangka kita**:

```vue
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
  // Nanti komponen mengisi field yang hilang dengan nilai default-nya.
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
```

**Baca pelan-pelan bagian yang baru:**

- `import ProductCard from '@/components/ProductCard.vue'` — resep komponen tetap: **import → pakai sebagai tag** (rekap Bagian 7.5).
- `v-for="s in products"` menggiling array menjadi kartu; `:key="s.name"` = pengenal unik tiap kartu agar Vue bisa melacak daftarnya (kalau datamu punya `id`, `:key="s.id"` lebih tepat).
- `:name="s.name"` dan kawan-kawannya = mengirim tiap field sebagai props (`v-bind` singkat `:`).
- `"sepatu_1.jpg"` dibaca dari folder `public/` — browser memintanya sebagai `http://localhost:5173/sepatu_1.jpg`.
- **Item kedua tanpa `stock`/`rating`/`bestSeller`** → justru ini pameran kekuatan `default`: badge merah "Habis", tombol Beli mati, bintang disembunyikan `v-if="rating"`. Data tidak lengkap ≠ aplikasi crash.

Simpan → hero + 2 kartu sudah hidup. 🎉 Coba tambahkan object ketiga ke array — kartu baru muncul seketika; hapus lagi. Itu reaktivitas yang kita kejar sejak Bagian 5.

> **Dua gaya props:** di Bagian 7 kita mengirim satu prop object (`:produk="item"`); sekarang satu field satu prop. Keduanya sah — props terpisah + `default` unggul saat field boleh hilang; satu object unggul saat komponen butuh banyak field yang selalu lengkap.

---

### 8.4 Flask: Server Data Kita (15 menit)

Di **dalam** folder proyek, buat dunia Python:

```
toko-sepatu/
├── index.html
├── src/            ← dunia Vue
└── backend/        ← dunia Python
    ├── app.py
    └── data/
        ├── products.json
        └── products.csv
```

**`backend/data/products.json`** — enam product, field sama persis dengan dummy kita (nama file gambarnya menunjuk ke `public/`):

```json
[
  { "name": "Nike 1", "harga": 25000, "stock": 5, "rating": 4, "bestSeller": true, "image": "sepatu_1.jpg" },
  { "name": "Adidas 1", "harga": 200000, "stock": 12, "rating": 5, "bestSeller": false, "image": "sepatu_2.jpg" },
  { "name": "Nike 2", "harga": 350000, "stock": 0, "rating": 3, "bestSeller": false, "image": "sepatu_3.jpg" },
  { "name": "Adidas 2", "harga": 410000, "stock": 7, "rating": 4, "bestSeller": true, "image": "sepatu_4.jpg" },
  { "name": "Converse 1", "harga": 550000, "stock": 3, "rating": 5, "bestSeller": false, "image": "sepatu_5.jpg" },
  { "name": "Vans 1", "harga": 480000, "stock": 9, "rating": 4, "bestSeller": false, "image": "sepatu_6.jpg" }
]
```

**`backend/app.py`:**

```python
from flask import Flask, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)   # izinkan app Vue (localhost:5173 dst.) mengambil data dari sini

# Endpoint utama: baca products.json, keluarkan sebagai JSON
@app.route("/api/products")
def get_products():
    with open("data/products.json", "r", encoding="utf-8") as f:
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

Buka `http://localhost:5000/api/products` di browser. Kalau kamu melihat JSON — **selamat, kamu baru saja membuat API pertamamu!** 🚀

> **Apa itu CORS?** Browser melarang halaman mengambil data dari "asal lain" (beda port = beda asal) tanpa izin. `CORS(app)` = Flask mengirim header "aku izinkan". Tanpa ini, console akan muncul error `blocked by CORS policy`.
>
> **Kenapa bukan `python -m http.server`?** Server statis itu *tidak bisa* mengirim header izin, jadi browser tetap blokir. Flask membuat kita yang pegang kendali.

**Varian CSV (opsional tapi sering dipakai):** tambahkan endpoint ini — backend membaca CSV, frontend tetap menerima JSON:

```python
import csv

@app.route("/api/products-csv")
def get_products_csv():
    with open("data/products.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:                 # semua nilai CSV = string, konversi dulu!
        r["harga"] = int(r["harga"])
        r["stock"] = int(r["stock"])
        r["rating"] = int(r["rating"])
        r["bestSeller"] = r["bestSeller"] == "true"   # "true" (string) → True (boolean)
    return jsonify(rows)
```

> **Pelajaran:** format antar frontend–backend cukup SATU (JSON). Kalau datamu CSV/Excel, biarkan Python yang mengonversi. Perhatikan cast terakhir: CSV tidak punya tipe boolean — `"true"` di CSV hanyalah teks, jadi kita bandingkan `== "true"` untuk mendapatkan boolean sungguhan. Dan hati-hati: teks yang mengandung koma di CSV harus dibungkus tanda kutip.

> **Kenapa `image` cuma nama file?** Flask mengirim string `"sepatu_1.jpg"` apa adanya; browserlah yang memintanya dari server Vue (`localhost:5173/sepatu_1.jpg` → folder `public/`). Kalau suatu saat gambar ingin dilayani Flask, taruh di `backend/static/gambar/` dan isi field dengan URL lengkap `http://localhost:5000/static/gambar/sepatu_1.jpg` (Flask otomatis menyajikan folder `static`).

---

### 8.5 Vue Mengambil Data: `fetch` + async/await (15 menit)

Sekarang bagian ajaibnya — ganti data dummy dengan data dari server (step 4). `<script setup lang="ts">` berubah total, dan `.product-section` mendapat rantai kondisi:

```vue
<script setup lang="ts">

  import { ref, onMounted } from 'vue';
  import ProductCard from '@/components/ProductCard.vue';

  // state (rekap Bagian 7.3) — sekarang data akan BERUBAH, wajib ref
  const products = ref([])        // diisi dari server
  const memuat = ref(true)        // sedang memuat?
  const pesanError = ref('')      // kalau gagal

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
```

**Membaca mantra baru:**

| Kode | Artinya |
|---|---|
| `fetch(url)` | minta data ke server (mengembalikan "janji" / Promise) |
| `await` | "tunggu sampai janjinya selesai" — jangan lanjut dulu |
| `await res.json()` | ubah badan respons (teks) jadi array/object JavaScript |
| `try / catch / finally` | kalau gagal, tangkap errornya; `finally` jalan apa pun yang terjadi |
| `if (!res.ok)` | server bisa menjawab tapi isinya "404 tidak ada" — cek dulu |

Di `<template>`, hero tidak berubah; **kita ganti isi `.product-section`** — tiga kemungkinan tampilan (kondisi berantai, rekap `v-if` Bagian 5.3b):

```html
<div class="product-section">
  <h2>List Product</h2>

  <!-- 1. Sedang memuat -->
  <div v-if="memuat" class="spinner-border text-light"></div>

  <!-- 2. Gagal -->
  <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

  <!-- 3. Sukses -->
  <div v-else class="product-list">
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
```

Refresh browser. Enam product datang dari Flask → masuk ke `ref` → `v-for` menggilingnya jadi cards (kartu sekarang enam, bukan dua — bukti datanya memang dari server). **Kamu baru saja membangun frontend + backend sungguhan.** 💪

> **Bonus TypeScript (opsional):** inilah buah memasang `lang="ts"` sejak awal — kita bisa "menggambarkan" bentuk product:
> ```ts
> interface Product {
>   image: string
>   name: string
>   harga: number
>   stock?: number      // tanda ? = field boleh tidak ada
>   rating?: number
>   bestSeller?: boolean
> }
> const products = ref<Product[]>([])   // ref berisi "array of Product"
> ```
> Editor langsung bergaris merah kalau kamu salah ketik `s.nmae`. Tidak wajib — tapi manfaatnya besar saat aplikasi membesar.

> **Tabel penyelamatan (simpan ini):**
>
> | Gejala | Penyebab | Solusi |
> |---|---|---|
> | Console: `blocked by CORS policy` | `flask-cors` belum terpasang | `pip install flask-cors`, restart Flask |
> | `fetch failed` / connection refused | Flask belum jalan | jalankan `python app.py` |
> | `Server menjawab: 404` | salah path/URL | cek `/api/products` langsung di browser |
> | Cards kosong tapi tidak error | struktur JSON tidak sesuai | bandingkan nama field (`name`, `image`...) |
> | `Port 5173 is in use, trying another one...` | ada dev server lama yang masih hidup | tidak fatal — Vite pindah port sendiri (5174 dst.), fetch tetap aman; atau matikan proses Node yang lama |
> | Pengguna Mac: port 5000 dipakai AirPlay | bawaan macOS | ganti `port=5001` di `app.py` + URL fetch |

---

### 8.6 Bonus: Pencarian + Keranjang (10 menit)

**Pencarian** — rekap `v-model` + `computed` (Bagian 5.4, 7.6):

```js
import { ref, computed, onMounted } from 'vue'

const kataKunci = ref('')

const productsTampil = computed(() =>
  products.value.filter(s =>
    s.name.toLowerCase().includes(kataKunci.value.toLowerCase())
  )
)
```

```html
<h2>
  List Product
  <span v-if="keranjang.length" class="badge bg-warning text-dark ms-2">
    Keranjang: {{ keranjang.length }}
  </span>
</h2>

<input v-model="kataKunci" class="form-control cari" placeholder="Cari sepatu...">

<!-- dan ganti sumber v-for -->
<ProductCard v-for="s in productsTampil" :key="s.name" ... ></ProductCard>
```

Tambahkan sedikit CSS scoped supaya kolom pencariannya tidak selebar layar:

```css
.cari {
  max-width: 300px;
  margin: 0 auto 1.5rem;
}
```

**Keranjang** — rekap `emit` (tombol Beli di `ProductCard` sudah memancarkan `emit('beli', name)`):

```js
const keranjang = ref([])

function masukkanKeranjang(name) {
  keranjang.value.push(name)
}
```

```html
<!-- ganti handler di ProductCard -->
<ProductCard ... @beli="masukkanKeranjang"></ProductCard>
```

Klik "Beli" → child memancarkan event → parent menangkap → state `keranjang` berubah → badge di judul update. Ketik "nike" → kartu terfilter live tanpa tombol apa pun. Seluruh perjalanan Bagian 5–7 bekerja dalam satu klik dan satu ketikan. ✨

---

## Bagian 9: Bootstrap Grid dalam Aksi — Dashboard ala Email

Di 6.3 kita berlatih grid di halaman mainan. Sekarang pakai sungguhan: kita **merombak `App.vue` dari landing page menjadi dashboard aplikasi** — layout yang mirip aplikasi email (Gmail/Outlook) atau editor kode: ada **sidebar** di kiri, **top bar dengan tabs** di atas, **daftar/galeri di kiri**, dan **panel detail di kanan**. Estimasi ±40 menit, dibangun di atas kondisi akhir Bagian 8 (step-5: data dari Flask + keranjang).

```
┌────────────┬──────────────────────────────────────────────────┐
│            │  [Semua] [Nike] [Adidas] [Converse] [Vans]       │ ← TOPBAR: tabs kategori
│   SIDEBAR  ├──────────────────────────┬───────────────────────┤
│   👟 Toko  │  GALERI (col-lg-8)       │  DETAIL (col-lg-4)    │
│  📦 Product│  [kartu] [kartu] [kartu] │   klik kartu →        │
│  🧾 Pesanan│  [kartu] [kartu]         │   muncul di sini      │
│  🛒 Keranjang (3)                    │   ("inspector")       │
│  ⚙️ Pengaturan                       │                       │
└────────────┴──────────────────────────┴───────────────────────┘
```

Konsepnya identik dengan aplikasi email — cuma isinya yang beda:

| Wilayah | Di aplikasi email | Di toko sepatu kita | Dibangun dengan |
|---|---|---|---|
| Sidebar | folder (Inbox, Sent, Draft) | menu toko | `col-auto` + `nav flex-column` |
| Top bar | toolbar | tabs kategori product | `nav nav-tabs` |
| Kiri | daftar email | galeri kartu product | `col-lg-8` + flex wrap |
| Kanan | isi email yang dibaca | detail product yang diklik | `col-lg-4` + `v-if` |

Pola ini namanya **master–detail**: satu daftar (master) plus satu panel detail yang ikut berubah setiap kali item dipilih. Dipakai di mana-mana — email client, file manager, dashboard admin, bahkan DevTools browser-mu (elements di kiri, styles di kanan).

> **Kenapa layout ini juara untuk belajar grid?** Karena memakai hampir semua kemampuan grid sekaligus: `col-auto` vs `col`, split responsif (`col-lg-8`/`col-lg-4`), gutter (`g-0` vs `g-3`), dan nesting (row di dalam col — lihat Eksperimen 5 playground 6.3).

Di bundle `toko-sepatu-steps`, seluruh hasil Bagian 9 = **step-6-dashboard** (`App.vue`, `ProductCard.vue`, `CATATAN.md`). Kondisi "landing" tetap bisa kembali kapan pun — salin lagi `step-5-search-cart/App.vue`.

---

### 9.1 Kerangka Layout: Sidebar + Topbar + Dua Kolom (10 menit)

Aturan main bangunan: **kerangka dulu, isi belakangan.** Kita pasang dulu "dinding-dindingnya" sebagai kotak berwarna supaya terlihat, baru diisi perabot.

Ganti **seluruh `<template>` dan `<style>`** App.vue dengan ini. **Script jangan disentuh dulu** — masih persis step-5, dan itu tidak apa-apa (state yang belum terpakai tidak bikin error):

```vue
<template>

  <div class="row g-0 dashboard">

    <!-- ===== 1. SIDEBAR (kiri) ===== -->
    <div class="col-auto sidebar">
      <div class="p-3">
        <h5 class="mb-4">👟 Toko Sepatu</h5>
        <ul class="nav flex-column">
          <li class="nav-item"><a class="nav-link text-white aktif" href="#">📦 Product</a></li>
          <li class="nav-item"><a class="nav-link text-white-50" href="#">🧾 Pesanan</a></li>
          <li class="nav-item">
            <a class="nav-link text-white-50" href="#">🛒 Keranjang
              <!-- script step-5 masih hidup: klik "Beli" di kartu → badge ini ikut bertambah -->
              <span v-if="keranjang.length" class="badge bg-warning text-dark ms-1">
                {{ keranjang.length }}
              </span>
            </a>
          </li>
          <li class="nav-item"><a class="nav-link text-white-50" href="#">⚙️ Pengaturan</a></li>
        </ul>
      </div>
    </div>

    <!-- ===== 2. AREA KANAN ===== -->
    <div class="col">

      <!-- 2a. TOPBAR: nanti jadi tabs kategori -->
      <div class="topbar p-2 px-3">
        <span class="text-muted">Tabs kategori akan muncul di sini</span>
      </div>

      <!-- 2b. ISI: galeri kiri + detail kanan -->
      <div class="row g-3 p-3">
        <div class="col-lg-8 zona-galeri">
          <p class="placeholder">GALERI — kartu product muncul di sini</p>
        </div>
        <div class="col-lg-4 zona-detail">
          <p class="placeholder">DETAIL — product yang diklik muncul di sini</p>
        </div>
      </div>

    </div>
  </div>

</template>
```

Blok `<style>` global tetap seperti dulu (`body { font-family: Arial, Helvetica, sans-serif; }`), dan **seluruh CSS hero dibuang** — diganti style scoped baru:

```css
/* SCOPED — hanya untuk App.vue */
.sidebar {
  background-color: #0e0e11;
  width: 220px;
  min-height: 100vh;   /* memanjang sampai bawah layar */
}

.sidebar .nav-link.aktif { color: #ffc107; }   /* menu yang sedang dibuka */

.topbar {
  background-color: #fff;
  border-bottom: 1px solid #dee2e6;   /* garis tipis di bawah topbar */
}

.zona-galeri, .zona-detail {
  min-height: 300px;                   /* biar kotaknya terlihat */
  border: 2px dashed #adb5bd;          /* gaya "wireframe" — sementara */
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.placeholder { color: #888; }
```

Sekarang bedah class Bootstrap-nya satu per satu — ini inti pelajaran gridnya:

| Class | Artinya |
|---|---|
| `row g-0` | baris **tanpa** gutter — sidebar dan konten menempel rapat, tidak ada celah |
| `col-auto` | lebar kolom mengikuti **isi**nya — sidebar jadi ramping, tidak dipaksa memakan 8/12 layar |
| `col` (tanpa angka) | "ambil semua sisa ruang" — pasangan alami `col-auto` |
| `nav flex-column` | daftar menu ditumpuk ke bawah (utility flex Bootstrap, lihat tabel grid-vs-flex di 6.3) |
| `row g-3` | baris dengan gutter sedang — memberi jarak galeri ↔ detail |
| `col-lg-8` + `col-lg-4` | layar ≥992px: dibagi 8:4. Di bawah itu keduanya otomatis jadi penuh (`col-12`) → **menumpuk**: galeri di atas, detail di bawah |

Simpan → kamu melihat wireframe: sidebar gelap kiri, topbar putih dengan garis bawah, dua zona bertepi putus-putus. **Ini kerangka dashboard-mu.**

> **Eksperimen 2 menit (lakukan, jangan cuma dibaca):**
> 1. Ganti `col-lg-8` → `col-lg-6` → zona detail menggembung. Kembalikan.
> 2. Ganti `col-auto` sidebar → `col-2` → lebar sidebar dipaksa 2/12 layar. Kembalikan.
> 3. Kecilkan jendela sampai di bawah 992px (atau F12 → mode device) → zona detail pindah ke **bawah** galeri. Itulah kekuatan prefiks `lg-`.

---

### 9.2 Top Bar: Tabs Kategori Product (10 menit)

Tabs = barisan tombol navigasi; di Bootstrap ditata class `nav nav-tabs`, dan tab yang sedang aktif diberi class `active`. Menariknya: data kita **tidak punya field kategori** — tapi tiap `name` diawali merk ("Nike 1", "Adidas 2", ...), jadi kategori bisa "dipanen" dari situ: `s.name.split(' ')[0]` mengambil kata pertama. (Di dunia nyata kategori biasanya memang field data sendiri — ini hanya trik rapi untuk data kita.)

Tambahkan di script, di bawah state yang sudah ada:

```js
// ===== Bagian 9.2: tabs kategori =====
const kategoriAktif = ref('Semua')

const daftarKategori = computed(() => {
  const brands = products.value.map(s => s.name.split(' ')[0])
  //        → ['Nike', 'Adidas', 'Nike', 'Adidas', 'Converse', 'Vans']
  return ['Semua', ...new Set(brands)]   // Set = buang duplikat; 'Semua' ditaruh di depan
})

// computed lama (pencarian kataKunci) kita ganti tugasnya: filter per tab kategori
const productsTampil = computed(() =>
  kategoriAktif.value === 'Semua'
    ? products.value
    : products.value.filter(s => s.name.split(' ')[0] === kategoriAktif.value)
)
```

| Kode baru | Artinya |
|---|---|
| `s.name.split(' ')[0]` | potong string di tiap spasi, ambil potongan pertama → `"Nike 1"` menjadi `"Nike"` |
| `new Set(brands)` | wadah yang otomatis menolak duplikat → `{Nike, Adidas, Converse, Vans}` |
| `['Semua', ...new Set(brands)]` | spread `...` menuang isi Set ke array, setelah `'Semua'` |
| ternary di `productsTampil` | tab "Semua" → kembalikan semua; selain itu → saring yang merknya sama |

Lalu isi topbar — ganti `<span class="text-muted">...</span>` dari 9.1:

```html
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
```

> **Kenapa `<button>` bukan `<a href="#">`?** Link dengan `#` membuat halaman melompat/menambah riwayat; button murni menjalankan JavaScript. Bootstrap tetap menata `nav-link` apa pun tag-nya.

Terakhir, galeri di kolom kiri mulai diisi sungguhan — ganti placeholder di `.col-lg-8`:

```html
<div class="col-lg-8">
  <div v-if="memuat" class="text-center py-5">
    <div class="spinner-border"></div>
  </div>

  <div v-else-if="pesanError" class="alert alert-danger">{{ pesanError }}</div>

  <div v-else class="product-list">
    <ProductCard
      v-for="s in productsTampil"
      :key="s.name"
      :name="s.name" :image="s.image" :harga="s.harga"
      :stock="s.stock" :rating="s.rating" :bestSeller="s.bestSeller"
      @beli="masukkanKeranjang"
    ></ProductCard>
  </div>

  <p v-if="!memuat && !pesanError && productsTampil.length === 0" class="text-muted">
    Tidak ada product di kategori ini.
  </p>
</div>
```

Galeri kini diisi kartu (bukan wireframe) — hapus `.zona-galeri` dari selector CSS wireframe (sisakan `.zona-detail`), dan tambahkan `.product-list` ke blok scoped (dipindah dari landing):

```css
.product-list {
  gap: 20px;
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-start;   /* di kolom sempit, rata kiri lebih rapi daripada center */
}
```

Simpan → setelah data Flask datang, tabs muncul sendiri (computed dari `products` — rantai reaktif lagi!). Klik **Nike** → tersisa 2 kartu; klik **Semua** → kembali 6.

> **Catatan halus:** sebelum fetch selesai, `daftarKategori` hanya berisi "Semua" — karena `products` masih kosong. Tabs "tumbuh" setelah data datang. Justru itu tanda computed-nya bekerja benar.

---

### 9.3 Klik Kartu → Panel Detail / Inspector (15 menit)

Sekarang bagian paling seru: menghubungkan galeri kiri dengan panel kanan. Pola pikirnya **sama persis dengan keranjang** (7.5 dan 8.6): child memancarkan event, parent yang memegang state.

**a) ProductCard: daftarkan emit `pilih`** — tiga perubahan kecil di `src/components/ProductCard.vue`:

```js
  // props: tambahkan satu prop baru (dengan default — aman kalau tidak dikirim)
  terpilih:   { type: Boolean, default: false },

  // emits: 'pilih' bersebelahan dengan 'beli'
  const emit = defineEmits(['beli', 'pilih'])
```

Di template, elemen paling luar card diberi `@click` dan highlight:

```html
  <div class="card product-card shadow-sm"
       :class="{ 'kartu-terpilih': terpilih }"
       @click="emit('pilih')">
```

Plus dua baris CSS scoped:

```css
.product-card { width: 15rem; cursor: pointer; transition: transform .15s; }  /* pointer = tanda bisa diklik */
.product-card:hover { transform: translateY(-4px); }                          /* efek terangkat saat hover */
.kartu-terpilih { outline: 3px solid #ffc107; }                               /* bingkai kuning saat aktif */
```

**b) App.vue: simpan kartu yang diklik** — tambahkan di script:

```js
// ===== Bagian 9.3: inspector / master–detail =====
const produkTerpilih = ref(null)   // belum ada yang dipilih

function pilihProduk(s) {
  produkTerpilih.value = s         // simpan OBJECT product utuhnya
}
```

Perhatikan: `ref(null)` — isinya bukan angka atau teks, tapi **object utuh** (atau `null` saat belum ada yang dipilih). Satu state ini menggerakkan seluruh panel kanan.

**c) Galeri: dengarkan event + kirim status "aku yang terpilih"** — binding ProductCard ditambah dua hal:

```html
    <ProductCard
      v-for="s in productsTampil"
      :key="s.name"
      :name="s.name" :image="s.image" :harga="s.harga"
      :stock="s.stock" :rating="s.rating" :bestSeller="s.bestSeller"
      :terpilih="produkTerpilih && produkTerpilih.name === s.name"
      @beli="masukkanKeranjang"
      @pilih="pilihProduk(s)"
    ></ProductCard>
```

| Binding baru | Artinya |
|---|---|
| `:terpilih="produkTerpilih && produkTerpilih.name === s.name"` | `true` hanya untuk SATU kartu yang sedang dipilih → bingkai kuning menyala di kartu itu saja |
| `@pilih="pilihProduk(s)"` | kartu ini diklik → object `s` disimpan ke `produkTerpilih` |

**d) Panel kanan: dua wajah dengan `v-if`** — ganti seluruh isi `.col-lg-4` (dan hapus sisa CSS wireframe `.zona-detail`, tugasnya sudah selesai):

```html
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
```

> Perhatikan `produkTerpilih.rating || 0` — artinya "kalau rating tidak ada, pakai 0". Jaga-jaga kecil: kalau suatu saat ada product tanpa `rating` di data, panel detail tidak jadi crash (`'★'.repeat(0)` = string kosong). Idiom `|| nilaiDefault` seperti ini sering muncul di kode nyata.

Satu CSS lagi — foto detail dibikin tingginya seragam untuk semua product:

```css
.detail-img {
  height: 220px;
  object-fit: cover;   /* foto dipotong rapi di tengah, tidak gepeng */
}
```

Simpan, lalu uji alurnya pelan-pelan: **klik kartu** → bingkai kuning menyala + panel kanan penuh detail → **klik kartu lain** → detail berganti → **Tutup Detail** → kembali ke 🔍. Klik tombol **Beli**? Event `click` tombol juga "menggelembung" (bubble) ke root card — kartu ikut terpilih DAN keranjang bertambah; badge di sidebar membuktikannya. Semua saling terhubung. ✨

> **Eksperimen pahami state:** klik Nike 1, lalu pindah tab ke Adidas → panel kanan **tetap** menampilkan Nike 1. Kenapa? `produkTerpilih` menyimpan object-nya; dia tidak ikut terfilter. Perilaku ini mirip email client: email yang sedang dibaca tidak hilang walau daftarnya difilter. (Kalau mau dibersihkan saat pindah tab: `@click="kategoriAktif = k; produkTerpilih = null"`.)

**Rangkuman konsep Baru Bagian 9:**

| Konsep | Dipakai di |
|---|---|
| `col-auto` vs `col` | lebar mengikuti isi vs ambil sisa (sidebar ↔ konten) |
| `col-{bp}-{N}` split responsif | galeri 8 : detail 4 di ≥992px; menumpuk di bawahnya |
| `g-0` / `g-3` | matikan / pasang gutter |
| `nav flex-column`, `nav nav-tabs` + class `active` | menu sidebar & tabs kategori |
| `ref(null)` untuk object terpilih | pola inspector / master–detail |
| emit kedua (`pilih`) + prop status (`terpilih`) | child ↔ parent dua arah: event naik, status turun |
| `h-100`, `object-fit: cover` | tinggi panel seragam, foto terpotong rapi |

**Latihan mandiri** (dari kondisi step-6):
1. Pindahkan pencarian dari step-5 ke **ujung kanan topbar** — hint: topbar dibungkus `d-flex justify-content-between align-items-center`, input search `form-control` diberi `w-auto ms-auto`.
2. Bikin menu sidebar berfungsi: state `menuAktif`; klik "🛒 Keranjang" → panel kanan menampilkan isi keranjang (nama-nama yang di-Beli) — hint: `v-if` bertingkat di panel kanan.
3. Tambah 2 product merk baru di `backend/data/products.json` (mis. "Puma 1") → tab baru muncul **otomatis tanpa mengubah kode** — buah computed dari data.
4. Ganti semua prefiks `lg-` di area isi menjadi `md-` → panel detail sekarang menumpuk lebih cepat. Coba, lalu putuskan sendiri mana yang lebih nyaman.

---

## Bagian 10: SQLite → Flask → Chart.js di Vue — Dashboard Penjualan 📊

Sampai Bagian 9, data product masih datang dari **file JSON**. Sekarang naik satu level: data penjualan disimpan di **database SQLite sungguhan**, diagregasi dengan **SQL**, lalu **dirender sebagai chart interaktif** di Vue. Rantainya:

```
Vue (chart)  ──fetch──▶  Flask /api/sales-chart  ──query SQL──▶  SQLite (sales.db)
```

Kita pakai **`sqlite3` bawaan Python** — tidak perlu install apa pun, tidak ada ORM, jadi kamu belajar **SQL langsung** (SELECT, GROUP BY, SUM, filter). Chart-nya pakai **Chart.js** langsung di Vue (tanpa wrapper). Estimasi ±40 menit, melanjutkan proyek `toko-sepatu`.

> **Kenapa `sqlite3` dan bukan ORM seperti SQLAlchemy?** Karena tujuan bagian ini adalah *paham SQL*: apa itu tabel, `WHERE`, `GROUP BY`. `sqlite3` = modul standar Python, database = satu file `sales.db`, query = string SQL biasa. Setelah paham ini, ORM apa pun tinggal bungkus.

---

### 10.1 Setup Database: SQLite dengan Modul `sqlite3` (15 menit)

SQLite = database **satu file**, tanpa server — pas untuk belajar dan prototipe. Python sudah membawanya di pustaka standar: **tidak ada `pip install`**.

Buat `backend/sales.db` secara otomatis lewat `backend/app.py` versi baru. Endpoint `/api/products` yang lama **tetap jalan**; kita tambah bagian database + endpoint chart:

```python
import sqlite3
import json
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DB_PATH = "sales.db"


def get_db():
    """Buka koneksi SQLite. Row factory → kolom bisa diakses pakai nama (r['bulan'])."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Buat tabel kalau belum ada, lalu isi sampel SEKALI saja (idempoten)."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name TEXT    NOT NULL,
            quantity     INTEGER NOT NULL,
            price        INTEGER NOT NULL,
            sold_at      TEXT    NOT NULL   -- format ISO: 'YYYY-MM-DD'
        )
    """)

    # seed hanya kalau tabel masih kosong
    if conn.execute("SELECT COUNT(*) FROM sales").fetchone()[0] == 0:
        samples = [
            # 2023 — supaya filter tahun di 10.4 punya data beda
            ("Nike 1",     2,  25000, "2023-11-10"),
            ("Vans 1",     3, 480000, "2023-12-05"),
            # 2024
            ("Nike 1",     3,  25000, "2024-01-15"),
            ("Adidas 1",   5, 200000, "2024-01-20"),
            ("Nike 2",     2, 350000, "2024-02-10"),
            ("Adidas 2",   4, 410000, "2024-02-25"),
            ("Converse 1", 1, 550000, "2024-03-05"),
            ("Vans 1",     6, 480000, "2024-03-18"),
            ("Nike 1",     7,  25000, "2024-04-10"),
            ("Adidas 2",   3, 410000, "2024-04-22"),
            ("Nike 2",     5, 350000, "2024-05-08"),
            ("Converse 1", 2, 550000, "2024-05-19"),
            ("Vans 1",     4, 480000, "2024-06-03"),
            ("Adidas 1",   8, 200000, "2024-06-15"),
        ]
        # executemany + placeholder '?' → aman (tidak ada string SQL yang dirakit manual)
        conn.executemany(
            "INSERT INTO sales (product_name, quantity, price, sold_at) "
            "VALUES (?, ?, ?, ?)",
            samples,
        )
    conn.commit()
    conn.close()


BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun",
         "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]


@app.route("/api/sales-chart")
def sales_chart():
    """Agregasi SQL: omzet per bulan → JSON siap-grafik {labels, values}."""
    tahun = request.args.get("tahun", type=int)   # ?tahun=2024 — opsional

    # strftime('%m', sold_at) → '01'..'12' (string), cast jadi integer
    sql = """
        SELECT CAST(strftime('%m', sold_at) AS INTEGER) AS bulan,
               SUM(quantity * price)                   AS total
        FROM sales
    """
    params = []
    if tahun:
        sql += " WHERE strftime('%Y', sold_at) = ?"
        params.append(str(tahun))

    sql += " GROUP BY bulan ORDER BY bulan"

    conn = get_db()
    rows = conn.execute(sql, params).fetchall()
    conn.close()

    return jsonify({
        "labels": [BULAN[r["bulan"] - 1] for r in rows],   # 1 → 'Jan', 2 → 'Feb', ...
        "values": [r["total"] for r in rows],
    })


# ===== endpoint lama tetap jalan (Bagian 8.4) =====
@app.route("/api/products")
def get_products():
    with open("data/products.json", "r", encoding="utf-8") as f:
        return jsonify(json.load(f))


if __name__ == "__main__":
    init_db()          # tabel + seed (sekali saja)
    app.run(debug=True, port=5000)
```

Restart Flask (`Ctrl+C`, lalu `python app.py`), buka **`http://localhost:5000/api/sales-chart`**. Kalau muncul:

```json
{
  "labels": ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Nov", "Des"],
  "values": [1075000, 1940000, 3430000, 1405000, 2850000, 3840000, 1490000, 1440000]
}
```

— **kamu baru saja mengubah tabel SQL jadi JSON siap-grafik.** 🎉

**Bedah 3 hal penting:**

| Bagian | Artinya |
|---|---|
| `CREATE TABLE IF NOT EXISTS` | idempoten: jalan berkali-kali aman, tidak error |
| `SUM(quantity * price)` + `GROUP BY bulan` | agregasi **di database**, bukan loop Python — SQL yang menghitung |
| `?` + `params` | *parameterized query* — nilai disisipkan aman oleh sqlite3, **mencegah SQL injection** |

**Intip isi database tanpa GUI:**

```bash
cd backend
sqlite3 sales.db ".tables"                        # → sales
sqlite3 sales.db "SELECT * FROM sales LIMIT 5;"   # intip baris
sqlite3 sales.db "SELECT product_name, SUM(quantity*price) AS omzet FROM sales GROUP BY product_name ORDER BY omzet DESC;"
```

> **`sqlite3` CLI mungkin belum ada** — tidak wajib; kalau tidak terpasang, semua operasi tetap bisa dari Flask / `python -c "import sqlite3; ..."`.
>
> **Format tanggal `sold_at`:** SQLite tidak punya tipe tanggal — kita simpan sebagai **TEXT ISO `'YYYY-MM-DD'`**. Dengan format ini, `strftime('%m', sold_at)` dan perbandingan `>=` berfungsi urut abjad=urut waktu. Kalau formatnya acak (`'15/01/2024'`), fungsi SQL tanggal akan salah — jadi **disiplin format** adalah kebiasaan baik.

---

### 10.2 Vue: Ambil Data + Render Chart.js (20 menit)

Install Chart.js di proyek Vue (bukan di backend):

```bash
cd ..          # kembali ke root toko-sepatu/
npm install chart.js
```

Buat komponen `src/components/PenjualanChart.vue`:

```vue
<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'
import Chart from 'chart.js/auto'   // 'auto' = semua jenis chart tersedia

const canvasRef  = ref<HTMLCanvasElement | null>(null)
const memuat     = ref(true)
const pesanError = ref('')
let chartInstance: Chart | null = null   // simpan biar bisa di-destroy

onMounted(async () => {
  try {
    const res = await fetch('http://localhost:5000/api/sales-chart')
    if (!res.ok) throw new Error('Server menjawab: ' + res.status)
    const data = await res.json()

    // Chart.js butuh <canvas> yang SUDAH ada di DOM → render di dalam onMounted
    if (!canvasRef.value) return
    chartInstance = new Chart(canvasRef.value, {
      type: 'bar',
      data: {
        labels: data.labels,
        datasets: [{
          label: 'Omzet (Rp)',
          data: data.values,
          backgroundColor: '#0e0e11',
          borderRadius: 6,
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,   // biar tinggi ikut CSS wrapper
        plugins: {
          legend: { display: false },
          tooltip: {
            callbacks: {
              // tooltip: "Rp 1.075.000" bukan angka mentah
              label: (ctx) => 'Rp ' + ctx.parsed.y.toLocaleString('id-ID')
            }
          }
        },
        scales: {
          y: {
            ticks: {
              // sumbu Y: tampil dalam "jt" supaya ringkas
              callback: (v) => 'Rp ' + (Number(v) / 1_000_000).toFixed(1) + 'jt'
            }
          }
        }
      }
    })
  } catch (err: any) {
    pesanError.value = 'Gagal memuat chart: ' + err.message
  } finally {
    memuat.value = false
  }
})

// Penting: lepas canvas dari Chart.js saat komponen di-unmount —
// mencegah memory leak kalau nanti komponen dipasang-lepas berkali-kali.
onBeforeUnmount(() => { chartInstance?.destroy() })
</script>

<template>
  <div class="card shadow-sm">
    <div class="card-body">
      <h5 class="card-title">📊 Penjualan per Bulan</h5>

      <div v-if="memuat" class="text-center py-5">
        <div class="spinner-border"></div>
      </div>
      <div v-else-if="pesanError" class="alert alert-danger mb-0">
        {{ pesanError }}
      </div>
      <div v-else class="chart-wrapper">
        <!-- ref="canvasRef" → script bisa akses elemen ini -->
        <canvas ref="canvasRef"></canvas>
      </div>
    </div>
  </div>
</template>

<style scoped>
.chart-wrapper {
  position: relative;   /* wajib untuk chart responsive */
  height: 300px;        /* tinggi tetap — Chart.js isi sisanya */
}
</style>
```

**Bedah cepat perbedaan dari pola Bagian 8:**

| Kode | Kenapa perlu |
|---|---|
| `import Chart from 'chart.js/auto'` | `auto` mendaftarkan semua jenis chart + komponen — tak perlu setup manual |
| `canvasRef = ref(null)` | Vue template ref: cara mengakses elemen DOM dari script, tanpa `getElementById` |
| render chart di `onMounted` | `<canvas>` harus ada di DOM **dulu** baru Chart.js bisa menggambar |
| `maintainAspectRatio: false` + wrapper `height: 300px` | Chart.js defaultnya mengunci rasio 2:1; mematikan ini = tinggi bebas diatur CSS |
| `chartInstance?.destroy()` | Chart.js menyimpan listener/animasi — kalau komponen hilang tanpa destroy, memory bocor |

---

### 10.3 Pasang di Dashboard (5 menit)

Gampangnya: tambah "halaman" chart di dashboard Bagian 9 lewat state `menuAktif` di sidebar.

**App.vue — script:** tambahkan import + state (biarkan state lama tetap ada):

```ts
import PenjualanChart from '@/components/PenjualanChart.vue'

const menuAktif = ref('product')   // 'product' | 'chart'
```

**Sidebar — dua menu yang kini berfungsi:**

```html
<li class="nav-item">
  <a class="nav-link" href="#" :class="menuAktif === 'product' ? 'text-white aktif' : 'text-white-50'"
     @click.prevent="menuAktif = 'product'">📦 Product</a>
</li>
<li class="nav-item">
  <a class="nav-link" href="#" :class="menuAktif === 'chart' ? 'text-white aktif' : 'text-white-50'"
     @click.prevent="menuAktif = 'chart'">📊 Penjualan</a>
</li>
```

**Area kanan — tukar konten berdasarkan `menuAktif`:**

```html
<!-- area isi di dalam <div class="col"> -->
<div v-if="menuAktif === 'product'">
  <!-- topbar tabs + galeri/detail dari Bagian 9 (tidak berubah) -->
</div>

<div v-else-if="menuAktif === 'chart'" class="p-3">
  <PenjualanChart />
</div>
```

Simpan → klik **📊 Penjualan** di sidebar → chart batang muncul dengan omzet per bulan, tooltip memformat rupiah, sumbu Y dalam "jt". Klik **📦 Product** → semua kembali seperti Bagian 9. **Dua "halaman" tanpa reload, satu state `menuAktif`.**

---

### 10.4 Bonus: Chart Reaktif — Filter Tahun (10 menit)

Chart statis membosankan. Mari bikin **reaktif** — inti kenikmatan Vue + Chart.js: state filter berubah → fetch ulang → chart **beranimasi** mengikuti data baru, bukan render ulang penuh.

Endpoint di 10.1 sudah menerima `?tahun=...`. Sekarang sisi Vue. Ganti seluruh `PenjualanChart.vue` jadi versi ini:

```vue
<script setup lang="ts">
import { ref, watch, onMounted, onBeforeUnmount } from 'vue'
import Chart from 'chart.js/auto'

const canvasRef  = ref<HTMLCanvasElement | null>(null)
const memuat     = ref(true)
const pesanError = ref('')
const tahun      = ref(2024)            // ← state filter
let chartInstance: Chart | null = null

async function muatChart() {
  memuat.value = true
  pesanError.value = ''
  try {
    const res = await fetch(
      `http://localhost:5000/api/sales-chart?tahun=${tahun.value}`
    )
    if (!res.ok) throw new Error('Server menjawab: ' + res.status)
    const data = await res.json()

    if (!chartInstance) {
      // Pertama kali: buat chart dari nol
      if (!canvasRef.value) return
      chartInstance = new Chart(canvasRef.value, {
        type: 'bar',
        data: {
          labels: data.labels,
          datasets: [{
            label: 'Omzet (Rp)',
            data: data.values,
            backgroundColor: '#0e0e11',
            borderRadius: 6,
          }]
        },
        options: {
          responsive: true,
          maintainAspectRatio: false,
          plugins: {
            legend: { display: false },
            tooltip: {
              callbacks: {
                label: (ctx) => 'Rp ' + ctx.parsed.y.toLocaleString('id-ID')
              }
            }
          },
          scales: {
            y: { ticks: {
              callback: (v) => 'Rp ' + (Number(v) / 1_000_000).toFixed(1) + 'jt'
            } }
          }
        }
      })
    } else {
      // Sudah ada: cukup GANTI data — Chart.js menganimasikan perubahannya
      chartInstance.data.labels = data.labels
      chartInstance.data.datasets[0].data = data.values
      chartInstance.update()
    }
  } catch (err: any) {
    pesanError.value = 'Gagal memuat: ' + err.message
  } finally {
    memuat.value = false
  }
}

onMounted(muatChart)
watch(tahun, muatChart)                 // tahun berubah → fetch ulang → chart update
onBeforeUnmount(() => { chartInstance?.destroy() })
</script>

<template>
  <div class="card shadow-sm">
    <div class="card-body">
      <div class="d-flex justify-content-between align-items-center mb-3">
        <h5 class="card-title mb-0">📊 Penjualan per Bulan</h5>
        <select v-model.number="tahun" class="form-select w-auto">
          <option :value="2023">2023</option>
          <option :value="2024">2024</option>
        </select>
      </div>

      <div v-if="memuat" class="text-center py-5">
        <div class="spinner-border"></div>
      </div>
      <div v-else-if="pesanError" class="alert alert-danger mb-0">
        {{ pesanError }}
      </div>
      <div v-else class="chart-wrapper">
        <canvas ref="canvasRef"></canvas>
      </div>
    </div>
  </div>
</template>

<style scoped>
.chart-wrapper { position: relative; height: 300px; }
</style>
```

**Alur yang perlu kamu pahami (baca pelan-pelan):**

1. `tahun = ref(2024)` — state filter, biasa saja
2. Ganti dropdown → `tahun.value` berubah → **`watch(tahun, ...)`** memicu `muatChart()`
3. `fetch` dengan query param → Flask memfilter di SQL (`WHERE strftime('%Y', ...) = ?`) → JSON baru
4. Chart sudah ada? **`chartInstance.data = ...; chartInstance.update()`** — Chart.js menganimasikan transisi batang
5. Chart belum ada? Bikin dari nol (kondisi `onMounted` pertama)

**Kenapa update ≠ recreate?** Karena `new Chart(canvas, ...)` di canvas yang sama akan **menumpuk** instance lama (memory leak + listener ganda). Update via `.data` + `.update()` = perilaku resmi Chart.js untuk data yang berubah.

> **Catatan `v-model.number`:** tanpa `.number`, `tahun.value` jadi string `"2024"`; dengan `.number` jadi number `2024` — dan template literal `${tahun.value}` sama saja hasilnya. Tapi konsistensi tipe penting begitu nilainya dipakai di `computed`/perbandingan.

> **Coba 2023:** data 2023 kita hanya Nov–Des, jadi chart menyusut jadi 2 batang — bukti filter bekerja di SQL, bukan di Vue.

---

### 10.5 Tabel Penyelamatan Tambahan

| Gejala | Penyebab | Solusi |
|---|---|---|
| `no such table: sales` | `init_db()` belum jalan | jalankan `python app.py` sekali; pastikan `init_db()` dipanggil di `__main__` |
| Chart kosong padahal API benar | `tahun` dipilih yang tidak ada datanya | coba `?tahun=2024` di browser |
| `labels`/`values` kosong | `sold_at` bukan format ISO | cek `SELECT sold_at FROM sales LIMIT 3;` |
| Tooltip error `toLocaleString` | `parsed.y` bukan number | pastikan `values` dari API berupa integer (bukan string) |
| Chart dobel saat pindah halaman bolak-balik | `destroy()` tidak dipanggil | pastikan `onBeforeUnmount` ada |
| `Cannot read properties of null (reading 'getContext')` | canvas belum ada saat `new Chart` | jangan render chart di luar `onMounted` / sebelum `v-else` selesai |
| `sqlite3.OperationalError: database is locked` | ada proses lain memegang `sales.db` | tutup `sqlite3` CLI / restart Flask |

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
| Vite + SFC (Bagian 7) | `App.vue`, `main.js`, `<script setup lang="ts">` | Kode terorganisir per komponen |
| Composition API (Bagian 7) | `ref`, `computed`, `onMounted` | Cara modern menulis Vue |
| Component, Props & Emit (Bagian 7) | komunikasi parent ↔ child | Aliran data jelas, UI reusable |
| Hero + CSS custom (Bagian 8) | `background-image`, `cover/center`, flex, `@media` | Landing page buatan sendiri |
| Flask + API (Bagian 8) | endpoint, JSON, CORS | Data dari server sungguhan |
| fetch + async/await (Bagian 8) | `try/catch/finally`, loading/error state | Frontend ↔ backend terhubung |
| Grid deep-dive (Bagian 6) | `container/row/col`, breakpoint, gutter, nesting | Kerangka halaman apa pun bisa dibaca & dirakit |
| Dashboard master–detail (Bagian 9) | `col-auto`, `nav-tabs`, `ref(null)`, emit kedua | Layout ala aplikasi nyata (email/VS Code) |
| SQLite + SQL (Bagian 10) | `CREATE TABLE`, `GROUP BY`, `SUM`, `strftime`, parameterized query | Database sungguhan + agregasi di SQL |
| Chart.js di Vue (Bagian 10) | template ref `<canvas>`, `new Chart`, `update()`, `destroy()` | Data → grafik interaktif |
| `watch` + filter (Bagian 10) | state filter → fetch ulang → chart animasi | Chart **reaktif**, bukan statis |

## Saran Latihan Selanjutnya

1. **Modifikasi to-do list (Bagian 5)** — tambah fitur edit tugas atau filter (semua / selesai / belum)
2. **Counter keranjang belanja (murni Vue)** — daftar produk, tombol +/-, total harga pakai `computed`
3. **Tantangan Bagian 7** — tombol hapus anggota (emit baru), tutup dropdown saat klik di luar *(hint: `onMounted` + `addEventListener` di `document`)*, refactor dropdown jadi komponen `PilihKategori.vue`
4. **Tantangan Bagian 8** — filter "best seller saja" dengan checkbox (hint: gabung `computed` + `v-model` di checkbox), urutkan product termurah → termahal (hint: `computed` + `.sort((a, b) => a.harga - b.harga)`), ganti foto di `public/` dengan foto sepatu sendiri
5. **Dashboard Bagian 9** — pindahkan pencarian ke topbar; hidupkan menu sidebar (klik "Keranjang" → isi keranjang tampil di panel kanan); ganti `col-lg-8/4` → `col-xl-8/4` dan amati kapan panel menumpuk
6. **Tantangan Bagian 10 — chart lain** — ganti `type: 'bar'` → `'line'` (tren), `'pie'` / `'doughnut'` (komposisi per produk). Data sama, tampilan beda.
7. **Chart per produk** — endpoint `/api/sales-by-product` (`GROUP BY product_name`), sumbu X = nama product. Reuse seluruh komponen `PenjualanChart` — hanya URL dan label yang beda.
8. **Dua chart berdampingan** — `<div class="row"><div class="col-lg-6"><PenjualanChart /></div><div class="col-lg-6"><ChartProduk /></div></div>` — rekap grid 6.3 sekaligus.
9. **Upload CSV → chart** — form di Vue POST ke Flask, Flask `executemany` ke tabel `sales`, frontend refetch. Ini melengkapi siklus **tulis → baca → visualisasi**.
10. **Export chart ke PNG** — `chartInstance.toBase64Image()` → tombol "Unduh" di Vue. Satu baris.
11. **Kirim data balik ke server** — checkout keranjang dengan `fetch` metode POST: `method: 'POST'`, `headers: {'Content-Type': 'application/json'}`, `body: JSON.stringify(keranjang)` — kebalikan dari Bagian 8
12. **Satu server saja** — `npm run build` menghasilkan folder `dist`; suruh Flask menyajikannya → CORS tidak diperlukan
13. **Level framework berikutnya** — Vue Router (URL sungguhan + `<RouterView>`), Pinia (state management), atau `npm create vue@latest` untuk proyek lengkap
14. **Dokumentasi resmi** — [vuejs.org/guide](https://vuejs.org/guide/introduction.html), [getbootstrap.com](https://getbootstrap.com/docs/5.3/getting-started/introduction/), [Flask](https://flask.palletsprojects.com/), [fetch di MDN](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch), [Chart.js](https://www.chartjs.org/docs/latest/), [SQLite](https://www.sqlite.org/lang.html)

Selamat belajar! Kalau ada bagian yang mau diperdalam (slots, `watch` mendalam, lifecycle lengkap, props validation, atau deploy ke internet), tinggal tanya saja. 💪
