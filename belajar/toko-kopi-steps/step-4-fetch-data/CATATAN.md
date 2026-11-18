# Langkah 4 — Vue Mengambil Data dari Server

## Apa yang berubah dari Langkah 2
(Langkah 3 tidak menyentuh Vue — murni backend.)
- Script: `produkDummy` diganti state reaktif: `produk`, `memuat`, `pesanError`.
- Ditambah `onMounted` + `fetch` async/await + try/catch/finally.
- Template: tiga kemungkinan tampilan — spinner / alert error / grid produk.

## Konsep yang diajarkan
- **`ref()`** untuk data yang akan berubah (kontras dengan dummy statis di langkah 2).
- **`onMounted`** → jalan sekali setelah komponen siap (Bagian 7.3).
- **`fetch` + `await` + `res.json()`** → minta data, tunggu, ubah ke array JavaScript.
- **`if (!res.ok)`** → server bisa menjawab tapi isinya 404 — cek dulu.
- **Rantai `v-if / v-else-if / v-else`** → loading, error, sukses (rekap Bagian 5.3b).

## Hasil yang diharapkan
Spinner sebentar → 6 kartu datang dari Flask (kartu sekarang 6, bukan 2 — bukti datanya dari server).

## Tips presentasi (demo error state)
1. Stop Flask (Ctrl+C) → refresh browser → muncul alert merah.
2. Jalankan Flask lagi → refresh → produk kembali.
Bonus: tunjukkan juga demo CORS dengan mengomentari `CORS(app)` di app.py.
