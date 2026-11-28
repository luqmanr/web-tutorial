# Langkah 6 — Dashboard ala Email (Bagian 9: Grid dalam Aksi)

## Apa yang berubah dari Langkah 5
- `App.vue` — template dirombak total menjadi shell dashboard:
  - `.row.g-0` → `col-auto` (sidebar gelap) + `col` (area utama).
  - Area utama: topbar (`nav nav-tabs` kategori) + `.row.g-3` → `col-lg-8` (galeri) + `col-lg-4` (detail/inspector).
  - CSS hero dibuang, diganti CSS sidebar/topbar/galeri/detail.
- `App.vue` — script: tambah `kategoriAktif`, `produkTerpilih`, dan computed `daftarKategori` (brand = kata pertama `name`, dipanen dengan `split(' ')[0]` + `new Set`). Computed `productsTampil` kini memfilter per kategori — pencarian `kataKunci` sengaja dilepas dan dijadikan latihan mandiri di tutorial.
- `ProductCard.vue` — **wajib ikut diganti**: tambah prop `terpilih` (default false), tambah emit `pilih`, root card diberi `@click`, `cursor: pointer`, hover terangkat, dan highlight `.kartu-terpilih` (outline kuning). Salin dari folder ini.

## Konsep yang diajarkan
- **Grid Bootstrap sungguhan:** `col-auto` vs `col`, split responsif `col-lg-8`/`col-lg-4` (menumpuk otomatis di bawah 992px), `g-0` vs `g-3`, dan nesting (row di dalam col).
- **Pola master–detail ala email client:** daftar (master) + panel detail yang mengikuti item terpilih.
- **`ref(null)`** menampung object terpilih; panel kanan dua wajah dengan `v-if / v-else` (kosong 🔍 vs terisi).
- **Komunikasi dua arah child ↔ parent:** event `pilih` naik, prop status `terpilih` turun; perbandingan `produkTerpilih.name === s.name` membuat hanya SATU kartu berbingkai.
- **Memanen kategori dari data:** `split(' ')[0]` + `new Set` + spread — tab baru muncul otomatis saat ada merk baru di data.

## Hasil yang diharapkan
Sidebar gelap kiri; tabs kategori muncul setelah data Flask datang; klik tab → galeri terfilter; klik kartu → bingkai kuning + panel kanan terisi detail (badge merk, bintang, stok, harga format id-ID); "Tutup Detail" kembali ke 🔍; klik "Beli" → badge keranjang di sidebar bertambah; jendela < 992px → galeri & detail menumpuk.

## Tips presentasi
- **Live edit grid:** ganti `col-lg-8` → `col-lg-6` → panel detail melebar; kecilkan jendela di bawah 992px → menumpuk. Itulah kekuatan prefiks `lg-`.
- **State vs filter:** klik Nike 1, pindah tab ke Adidas → panel kanan TETAP menampilkan Nike 1 (mirip email yang sedang dibaca).
- **Demo error state:** matikan Flask → alert merah kini hidup di kolom galeri (bukan lagi di tengah hero).
- Untuk demo "dari nol": hapus `src/components/ProductCard.vue` dan salin ulang dari folder ini.
