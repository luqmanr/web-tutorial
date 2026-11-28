# Langkah 5 — Bonus: Pencarian + Keranjang

## Apa yang berubah dari Langkah 4
- State baru: `kataKunci` (isi kolom pencarian), `keranjang` (product yang di-"Beli").
- Computed baru: `productsTampil` — filter `s.name`, case-insensitive.
- Method baru: `masukkanKeranjang(name)`.
- Template: input pencarian (`.cari`), badge jumlah keranjang di judul, teks "tidak ada yang cocok", dan handler `@beli` kini menambah keranjang.

## Konsep yang diajarkan
- **`v-model`** → input terhubung state dua arah (rekap Bagian 5.2).
- **`computed`** → terhitung ulang otomatis saat `kataKunci` / `products` berubah — tanpa tombol "cari".
- **Emit → state parent** → klik "Beli" di child menaikkan event, parent menangkap, `keranjang` berubah, badge update otomatis. Rantai lengkap Bagian 5–7 bekerja dalam satu klik.

## Hasil yang diharapkan
- Ketik "nike" → tersisa 2 kartu; ketik "xyz" → muncul teks "tidak ada product yang cocok"; hapus teks → semua kembali.
- Klik "Beli" beberapa kali → badge "Keranjang: N" bertambah. Kartu stok habis? Tombolnya mati.

## Penutup sesi
Di sini seluruh materi terhubung: state → computed → emit → fetch → component.
Lanjutan (Bagian 9): folder `step-6-dashboard/` merombak layout ini menjadi dashboard ala email — baca Bagian 9 tutorial.md dulu, lalu salin `App.vue` + `ProductCard.vue` dari folder itu.
Arahkan peserta ke "Saran Latihan Selanjutnya" di tutorial.md.
