# Sistem Pakar Penilaian Beban Pelayanan Rawat Jalan
### Menggunakan Metode Fuzzy Mamdani

## 1. Deskripsi Aplikasi

Sistem Pakar Penilaian Beban Pelayanan Rawat Jalan merupakan aplikasi berbasis web yang dibuat untuk membantu melakukan penilaian tingkat beban pelayanan rawat jalan berdasarkan jumlah pasien dan kapasitas pelayanan dalam satu hari.

Aplikasi ini menggunakan metode **Fuzzy Mamdani** untuk mengolah data masukan menjadi nilai tingkat beban pelayanan. Hasil penilaian dikelompokkan menjadi tiga kategori, yaitu Ringan, Sedang, dan Tinggi.

Aplikasi dibuat sebagai prototipe akademik untuk menerapkan konsep kecerdasan buatan, khususnya logika fuzzy, dalam suatu permasalahan pelayanan kesehatan.

## 2. Identitas Pengembang

- Nama: Fathur Rafi Muhammad
- NIM: 241011402946
- Program Studi: Teknik Informatika
- Universitas: Universitas Pamulang
- Mata Kuliah: Kecerdasan Buatan

## 3. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| Streamlit | Membuat antarmuka aplikasi web |
| NumPy | Operasi numerik dan perhitungan fuzzy |
| Pandas | Pengolahan data dan riwayat penilaian |
| Matplotlib | Visualisasi hasil agregasi fuzzy |
| Unittest | Pengujian fungsi sistem |

## 4. Struktur Folder

```text
Project AI/
│
├── app.py
├── notebook.ipynb
├── README.md
├── requirements.txt
│
├── app/
│   └── main.py
│
├── engine/
│   └── inference_engine.py
│
├── knowledge_base/
│   └── fuzzy_rules.py
│
└── tests/
    └── test_cases.py
```

Keterangan:

- `app/main.py`: Menampilkan antarmuka aplikasi dan hasil penilaian.
- `engine/inference_engine.py`: Menjalankan proses inferensi Fuzzy Mamdani.
- `knowledge_base/fuzzy_rules.py`: Menyimpan fungsi keanggotaan dan aturan fuzzy.
- `tests/test_cases.py`: Menyimpan skenario pengujian sistem.
- `notebook.ipynb`: Notebook untuk dokumentasi atau pengembangan perhitungan.
- `requirements.txt`: Daftar pustaka Python yang dibutuhkan.
- `app.py`: Aplikasi versi sebelumnya yang disimpan sebagai cadangan.

## 5. Cara Instalasi dan Menjalankan Aplikasi

### A. Persiapan

Pastikan Python sudah terinstal di komputer.

Buka terminal pada folder proyek, kemudian jalankan:

```bash
pip install -r requirements.txt
```

### B. Menjalankan Aplikasi

Jalankan perintah:

```bash
streamlit run app/main.py
```

Aplikasi akan terbuka melalui browser.

### C. Menjalankan Pengujian

Untuk menjalankan seluruh pengujian:

```bash
python -m unittest discover -s tests -v
```

## 6. Basis Pengetahuan

Sistem menggunakan dua variabel input dan satu variabel output.

### A. Variabel Input

**1. Jumlah Pasien**

Merupakan jumlah seluruh pasien rawat jalan yang dilayani dalam satu hari.

| Himpunan | Jenis Fungsi | Parameter |
|---|---|---|
| Rendah | Trapesium | (0, 0, 40, 90) |
| Sedang | Segitiga | (60, 100, 140) |
| Tinggi | Trapesium | (110, 160, 200, 200) |

**2. Kapasitas Pelayanan**

Merupakan jumlah maksimum pasien yang dapat dilayani seluruh unit rawat jalan dalam satu hari.

| Himpunan | Jenis Fungsi | Parameter |
|---|---|---|
| Rendah | Trapesium | (0, 0, 40, 90) |
| Sedang | Segitiga | (60, 100, 140) |
| Tinggi | Trapesium | (110, 160, 200, 200) |

Rentang kedua variabel input adalah 0–200 pasien per hari.

### B. Variabel Output

Variabel output adalah tingkat beban pelayanan.

| Himpunan | Jenis Fungsi | Parameter |
|---|---|---|
| Ringan | Segitiga | (0, 25, 50) |
| Sedang | Segitiga | (25, 50, 75) |
| Tinggi | Segitiga | (50, 75, 100) |

Nilai output berada pada rentang 0–100.

## 7. Aturan Fuzzy (IF-THEN)

Sistem menggunakan sembilan aturan fuzzy yang menghubungkan variabel jumlah pasien dan kapasitas pelayanan.

| Kode | Kondisi IF | Kesimpulan THEN |
|---|---|---|
| R1 | Pasien Rendah AND Kapasitas Rendah | Beban Sedang |
| R2 | Pasien Rendah AND Kapasitas Sedang | Beban Ringan |
| R3 | Pasien Rendah AND Kapasitas Tinggi | Beban Ringan |
| R4 | Pasien Sedang AND Kapasitas Rendah | Beban Tinggi |
| R5 | Pasien Sedang AND Kapasitas Sedang | Beban Sedang |
| R6 | Pasien Sedang AND Kapasitas Tinggi | Beban Ringan |
| R7 | Pasien Tinggi AND Kapasitas Rendah | Beban Tinggi |
| R8 | Pasien Tinggi AND Kapasitas Sedang | Beban Tinggi |
| R9 | Pasien Tinggi AND Kapasitas Tinggi | Beban Sedang |

Aturan tersebut merupakan basis pengetahuan yang digunakan dalam prototipe sistem.

## 8. Metode Inferensi Fuzzy Mamdani

Metode Fuzzy Mamdani digunakan untuk mengolah nilai input menjadi hasil penilaian berdasarkan fungsi keanggotaan dan aturan yang telah ditentukan.

Tahapan prosesnya sebagai berikut.

### A. Fuzzifikasi

Mengubah nilai input menjadi derajat keanggotaan pada masing-masing himpunan fuzzy.

### B. Evaluasi Aturan

Menghitung nilai aktivasi setiap aturan menggunakan operator AND dengan metode MIN.

Rumus:

```text
α-predikat = MIN(μA(x), μB(y))
```

### C. Implikasi

Memotong fungsi keanggotaan output berdasarkan nilai aktivasi aturan menggunakan operator MIN.

### D. Agregasi

Menggabungkan seluruh hasil aturan yang aktif menggunakan operator MAX.

### E. Defuzzifikasi

Mengubah hasil fuzzy menjadi nilai tegas menggunakan metode Centroid.

Rumus:

```text
Z = ∫(z × μ(z)) dz / ∫μ(z) dz
```

Nilai akhir kemudian digunakan untuk menentukan kategori tingkat beban pelayanan berdasarkan derajat keanggotaan output yang paling tinggi pada nilai tersebut.

## 9. Contoh Perhitungan

Diketahui:

- Jumlah pasien = 100
- Kapasitas pelayanan = 100

### A. Fuzzifikasi

Berdasarkan fungsi keanggotaan yang digunakan:

- Jumlah pasien 100 memiliki derajat keanggotaan Sedang sebesar 1.
- Kapasitas pelayanan 100 memiliki derajat keanggotaan Sedang sebesar 1.

### B. Evaluasi Aturan

Aturan yang aktif adalah R5:

```text
IF Jumlah Pasien Sedang
AND Kapasitas Pelayanan Sedang
THEN Beban Sedang
```

Nilai aktivasi:

```text
α = MIN(1, 1)
α = 1
```

### C. Implikasi dan Agregasi

Hasil aturan dipotong berdasarkan nilai aktivasi 1, kemudian digabungkan menggunakan operator MAX.

### D. Defuzzifikasi

Proses Centroid menghasilkan nilai akhir:

```text
Z = 50.00
```

Hasil penilaian:

- Nilai akhir: 50.00
- Kategori: Sedang

## 10. Fasilitas Penjelasan Sistem

Aplikasi menyediakan fasilitas penjelasan agar pengguna dapat mengetahui proses yang terjadi di dalam sistem.

Fasilitas tersebut meliputi:

1. **Hasil Fuzzifikasi:** Menampilkan derajat keanggotaan dari setiap variabel input.
2. **Evaluasi Aturan:** Menampilkan aturan IF-THEN yang aktif beserta nilai aktivasi.
3. **Defuzzifikasi:** Menampilkan nilai akhir yang diperoleh melalui metode Centroid.
4. **Visualisasi:** Menampilkan grafik hasil agregasi fuzzy dan posisi nilai centroid.

Dengan fasilitas tersebut, pengguna dapat mengetahui alasan sistem menghasilkan suatu kategori penilaian.

## 11. Pengujian Sistem

Pengujian dilakukan untuk memeriksa kesesuaian hasil perhitungan serta penanganan input yang tidak valid.

### A. Pengujian Hasil Perhitungan

| No. | Jumlah Pasien | Kapasitas | Hasil Aktual | Kategori |
|---|---:|---:|---:|---|
| 1 | 30 | 160 | 25.00 | Ringan |
| 2 | 70 | 80 | 43.89 | Sedang |
| 3 | 100 | 100 | 50.00 | Sedang |
| 4 | 120 | 100 | 57.37 | Sedang |
| 5 | 140 | 100 | 75.00 | Tinggi |
| 6 | 160 | 100 | 75.00 | Tinggi |
| 7 | 180 | 100 | 75.00 | Tinggi |
| 8 | 190 | 50 | 75.00 | Tinggi |

### B. Pengujian Validasi dan Batas Input

| No. | Skenario | Hasil yang Diharapkan | Status |
|---|---|---|---|
| 1 | Jumlah pasien melebihi batas | Input ditolak | Berhasil |
| 2 | Kapasitas melebihi batas | Input ditolak | Berhasil |
| 3 | Kapasitas bernilai nol | Input ditolak | Berhasil |
| 4 | Tidak ditemukan aturan aktif | Sistem memberikan ValueError | Berhasil |

### C. Pengujian Otomatis

Pengujian otomatis dilakukan menggunakan modul `unittest` Python.

Hasil pengujian terakhir:

```text
Ran 12 tests
OK
```

Seluruh 12 pengujian yang tersedia berhasil dijalankan.

## 12. Keterbatasan Sistem

Beberapa keterbatasan pada prototipe ini adalah:

1. Data jumlah pasien dan kapasitas pelayanan masih dimasukkan secara manual.
2. Sistem belum terhubung dengan sistem informasi rumah sakit.
3. Fungsi keanggotaan dan aturan fuzzy merupakan rancangan prototipe yang belum divalidasi oleh pakar pelayanan kesehatan.
4. Nilai hasil penilaian merupakan simulasi berdasarkan parameter yang telah ditentukan.
5. Sistem belum digunakan untuk menentukan keputusan operasional rumah sakit secara langsung.

## 13. Kesimpulan

Sistem Pakar Penilaian Beban Pelayanan Rawat Jalan berhasil dibuat menggunakan metode Fuzzy Mamdani.

Sistem dapat menerima input jumlah pasien dan kapasitas pelayanan, melakukan proses fuzzifikasi, evaluasi aturan, implikasi, agregasi, serta defuzzifikasi untuk menghasilkan nilai dan kategori beban pelayanan.

Aplikasi juga menyediakan visualisasi hasil, penjelasan aturan aktif, proses perhitungan, serta riwayat penilaian.

Berdasarkan pengujian yang telah dilakukan, seluruh 12 skenario pengujian berhasil dijalankan.

## 14. Referensi

1. World Health Organization. (2023). *Workload indicators of staffing need: User's manual, second edition*. World Health Organization.  
   https://www.who.int/publications/i/item/9789240070066

2. Kementerian Kesehatan Republik Indonesia. (2024). *Keputusan Direktur Jenderal Pelayanan Kesehatan Nomor HK.02.02/D/45263/2024*.  
   https://jdih.kemkes.go.id/common/dokumen/2024kepdirjenyankes45263.pdf

**Catatan referensi:** WHO WISN digunakan sebagai referensi konsep beban kerja tenaga kesehatan. Keputusan Dirjen Pelayanan Kesehatan digunakan sebagai referensi konteks indikator pelayanan rawat jalan. Keduanya bukan sumber langsung untuk menentukan angka fungsi keanggotaan maupun sembilan aturan fuzzy dalam aplikasi ini.

## 15. Disclaimer

Aplikasi ini dibuat untuk keperluan pembelajaran dan simulasi akademik. Hasil penilaian tidak dimaksudkan sebagai diagnosis medis, tidak menggantikan penilaian tenaga profesional, dan belum divalidasi untuk digunakan sebagai dasar keputusan operasional fasilitas kesehatan.
