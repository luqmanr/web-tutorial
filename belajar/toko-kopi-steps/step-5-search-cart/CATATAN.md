# Langkah 5 — Bonus: Pencarian + Keranjang

## Apa yang berubah dari Langkah 4
- State baru: `kataKunci` (isi kolom pencarian), `keranjang` (produk yang di-"Beli").
- Computed baru: `produkTampil` — filter nama, case-insensitive.
- Method baru: `masukkanKeranjang(p)`.
- Template: input pencarian, badge jumlah keranjang di judul, alert "tidak ada yang cocok", dan handler `@beli` diganti dari `console.log` ke `masukkanKeranjang`.

## Konsep yang diajarkan
- **`v-model`** → input terhubung state dua arah (rekap Bagian 5.2).
- **`computed`** → terhitung ulang otomatis saat `kataKunci` / `produk` berubah — tanpa tombol "cari".
- **Emit → state parent** → klik "Beli" di child menaikkan event, parent menangkap, `keranjang` berubah, badge update otomatis. Rantai lengkap Bagian 5–7 bekerja dalam satu klik.

## Hasil yang diharapkan
- Ketik "gayo" → tersisa 1 kartu; hapus teks → semua kembali.
- Klik "Beli" beberapa kali → badge "Keranjang: N" bertambah.

## Penutup sesi
Di sini seluruh materi terhubung: state → computed → emit → fetch → component.
Arahkan peserta ke "Saran Latihan Selanjutnya" di tutorial.md.
