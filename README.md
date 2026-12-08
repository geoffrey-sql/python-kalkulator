# python calculator
Simple Python Calculator - Group Collaboration Project

## Pendahuluan

Python Calculator merupakan aplikasi kalkulator sederhana
yang dikembangkan menggunakan bahasa pemrograman Python
sebagai proyek kolaborasi kelompok. Proyek ini dibuat untuk membantu pengguna melakukan perhitungan aritmatika dasar dengan mudah melalui program Python. Proyek ini juga dikembangkan melalui kerja sama seluruh anggota kelompok dengan menerapkan konsep modular programming.

## Fitur Utama

Python Calculator memiliki beberapa fitur utama
yang digunakan untuk melakukan operasi aritmatika dasar.

1. **Penjumlahan (+)**
   Menghitung hasil penjumlahan dari dua angka.

2. **Pengurangan (-)**
   Menghitung selisih antara dua angka.

3. **Perkalian (*)**
   Menghitung hasil perkalian dari dua angka.

4. **Pembagian (/)**
   Menghitung hasil pembagian dari dua angka
   dengan penanganan khusus apabila pembagi bernilai nol.

5. **Menu Interaktif**
   Menyediakan pilihan operasi melalui menu
   sehingga pengguna dapat memilih perhitungan
   yang ingin dilakukan.

## Panduan Instalasi

Ikuti langkah-langkah berikut untuk mendapatkan dan menyiapkan Python Calculator.

### Persyaratan

Sebelum melakukan instalasi, pastikan komputer telah memiliki:

Python 3 yang sudah terinstal.

Git yang sudah terinstal.

Koneksi internet untuk mengunduh repository.

### Langkah Instalasi

Buka terminal atau Command Prompt.

Clone repository menggunakan perintah berikut:

git clone https://github.com/geoffrey-sql/python-kalkulator.git

Masuk ke direktori proyek:

cd python-kalkulator

Pastikan file dan folder proyek sudah tersedia, termasuk main.py dan folder features.

Setelah seluruh persiapan selesai, program siap dijalankan.

### Dependensi

Python Calculator menggunakan fitur bawaan Python sehingga tidak memerlukan instalasi library tambahan.


## Panduan Menjalankan Program

Setelah proses instalasi selesai, ikuti langkah berikut untuk menjalankan Python Calculator.

### Langkah Menjalankan:

Buka terminal atau Command Prompt.

Pastikan terminal berada di dalam direktori proyek python-kalkulator.

Jalankan program menggunakan perintah:

python main.py

Setelah program berjalan, menu kalkulator akan ditampilkan.

Pilih operasi matematika yang tersedia.

Masukkan dua angka sesuai instruksi program.

Program akan menampilkan hasil perhitungan.

### Menghentikan Program

Untuk mengakhiri program, pilih menu Keluar (5) pada menu utama kalkulator.

## Dokumentasi Teknis

### Rancangan Sistem (Flowchart)

Flowchart berikut menggambarkan alur kerja program Python Calculator.

```mermaid
flowchart TD
    A([Mulai]) --> B[Tampilkan Menu Kalkulator]
    B --> C[/Masukkan Pilihan/]
    C --> D{Pilihan Operasi}
    D -->|1| E[Penjumlahan]
    D -->|2| F[Pengurangan]
    D -->|3| G[Perkalian]
    D -->|4| H[Pembagian]
    D -->|5| I([Selesai])
    E --> J[/Masukkan Dua Angka/]
    F --> J
    G --> J
    H --> J
    J --> K[Proses Perhitungan]
    K --> L[Tampilkan Hasil]
    L --> B
    D -->|Pilihan Tidak Valid| M[Tampilkan Pesan Kesalahan]
    M --> B
```


### Penjelasan Alur Program

1. Program dimulai dengan menampilkan menu kalkulator.
2. Pengguna memilih operasi matematika.
3. Program memeriksa pilihan pengguna.
4. Pengguna memasukkan dua angka.
5. Program menjalankan fungsi sesuai operasi yang dipilih.
6. Hasil perhitungan ditampilkan.
7. Program kembali ke menu utama.
8. Jika pengguna memilih menu keluar, program berakhir.

## Kontributor

Proyek Python Calculator dikembangkan melalui kolaborasi seluruh anggota kelompok dengan pembagian tugas dan tanggung jawab sebagai berikut.

| No. | Nama Anggota | NIM | Akun GitHub | Peran |
|---|---|---|---|---|
| 1 | Geoffrey Constantin Marthen Watung | 260211060119 | [geoffrey-sql](https://github.com/geoffrey-sql) | Project Maintainer |
| 2 | Pascal Theophilus Faith Neyland | 260211060041 | [wek-kr](https://github.com/wek-kr) | Contributor |
| 3 | Maldini Zefanya Lalenoh | 260211060076 | [Zeff877](https://github.com/Zeff877) | Contributor |
| 4 | Timothy Christian Sandy | 260211060047 | [Davist12](https://github.com/Davist12) | Contributor |
