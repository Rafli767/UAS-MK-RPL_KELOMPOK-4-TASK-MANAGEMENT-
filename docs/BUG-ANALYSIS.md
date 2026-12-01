
# Analisis Bug Task Management

| No | Kemungkinan Bug | Penyebab | Solusi |
|---|---|---|---|
| 1 | Nama tugas kosong | Pengguna tidak mengisi nama | Validasi input |
| 2 | Tugas tidak tersimpan | Kesalahan database | Periksa koneksi SQLite |
| 3 | Filter tidak sesuai | Status tidak cocok | Periksa query SQL |
| 4 | Perubahan tidak tersimpan | Kesalahan fungsi update | Periksa parameter update |
| 5 | Tugas tidak terhapus | Kesalahan ID tugas | Periksa ID pada fungsi delete |

## Kesimpulan

Analisis bug dilakukan untuk mengenali kesalahan yang
mungkin terjadi pada aplikasi serta menentukan langkah
perbaikan yang sesuai.

Pengujian otomatis menggunakan Pytest membantu
memastikan fungsi utama aplikasi bekerja sesuai harapan.
