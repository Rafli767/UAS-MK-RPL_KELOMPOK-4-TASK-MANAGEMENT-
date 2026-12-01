
# Manajemen Risiko Proyek Task Management

## 1. Identifikasi Risiko

| No | Risiko | Dampak |
|---|---|---|
| 1 | Kesalahan kode aplikasi | Fitur tidak berjalan |
| 2 | Database mengalami kerusakan | Data tugas tidak dapat dibaca |
| 3 | Pengujian otomatis gagal | Kualitas kode belum terjamin |
| 4 | Kesalahan konfigurasi GitHub Actions | Pipeline tidak berjalan |
| 5 | Gangguan koneksi internet | Deployment terganggu |
| 6 | Kesalahan pengelolaan branch | Perubahan kode bermasalah |

## 2. Analisis dan Mitigasi

| Risiko | Mitigasi |
|---|---|
| Kesalahan kode | Melakukan debugging dan pengujian |
| Database rusak | Menyediakan backup database |
| Tes gagal | Memeriksa pesan error dan memperbaiki kode |
| Workflow gagal | Memeriksa file ci.yml |
| Internet terganggu | Mengulangi proses deployment saat koneksi pulih |
| Konflik branch | Melakukan pull dan menyelesaikan konflik |

## 3. Kesimpulan

Manajemen risiko dilakukan untuk mengurangi kemungkinan
terjadinya gangguan selama pengembangan aplikasi.
Setiap risiko diidentifikasi, dianalisis dampaknya,
dan diberikan tindakan mitigasi.
