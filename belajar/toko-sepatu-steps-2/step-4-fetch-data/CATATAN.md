# Langkah 4 — Vue Mengambil Data dari Server

## Apa yang berubah dari Langkah 2
(Langkah 3 tidak menyentuh Vue — murni backend.)
- Script: `products` kini diisi lewat `onMounted` + `fetch` async/await + try/catch/finally; ditambah state `memuat` dan `pesanError`.
- Template: `.product-section` punya tiga kemungkinan — spinner / alert error / daftar kartu.

## Konsep yang diajarkan
- **`onMounted`** → jalan sekali setelah komponen siap (Bagian 7.3).
- **`fetch` + `await` + `res.json()`** → minta data, tunggu, ubah ke array JavaScript.
- **`if (!res.ok)`** → server bisa menjawab tapi isinya 404 — cek dulu.
- **`try/catch/finally`** → error ditangkap; spinner dimatikan apa pun hasilnya.
- **Rantai `v-if / v-else-if / v-else`** → loading, error, sukses (rekap Bagian 5.3b).
- Kontras penting: `ref([])` yang diisi ulang server vs dummy statis di langkah 2.

## Hasil yang diharapkan
Spinner sebentar → 6 kartu datang dari Flask (sekarang 6, bukan 2 — bukti datanya dari server). "Nike 2" tampil dengan badge merah "Habis".

## Tips presentasi (demo error state)
1. Stop Flask (Ctrl+C) → refresh browser → muncul alert merah.
2. Jalankan Flask lagi → refresh → product kembali.
Bonus: tunjukkan demo CORS dengan mengomentari `CORS(app)` di app.py.
