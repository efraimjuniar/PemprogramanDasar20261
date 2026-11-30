# SIPLAB — Sistem Inventaris Perangkat Laboratorium

Program Inventaris Perangkat Laboratorium — UAS Dasar Pemrograman

**Nama:** Efraim Juniar Tonda Kala'  
**NIM:** 2609116064  
**Kelas:** B

---

## 1. Deskripsi Program

SIPLAB (Sistem Inventaris Perangkat Laboratorium) adalah program sederhana berbasis terminal yang dibuat menggunakan Python. Program ini digunakan untuk mencatat dan mengelola data perangkat laboratorium, seperti komputer, monitor, router, dan proyektor.

Pengguna dapat melihat dan menambahkan inventaris, mencari perangkat, mengurutkan data, mengubah status perangkat, menghitung nilai buku, serta melihat jumlah stok berdasarkan laboratorium dan kategori.

Data perangkat disimpan dalam bentuk **list yang berisi dictionary**. Setiap perangkat memiliki kode, nama, kategori, laboratorium, harga, tahun pembelian, jumlah unit, dan status perangkat.

## 2. Penjelasan Alur Program

Alur program SIPLAB dimulai ketika program dijalankan. Function `buat_database()` menyiapkan empat data inventaris awal. Setelah itu, function `main()` menampilkan menu utama yang berisi sembilan fitur dan satu pilihan untuk keluar.

Pengguna memilih menu dengan memasukkan angka 0 sampai 9. Program kemudian menjalankan fungsi sesuai pilihan. Setelah proses selesai, program meminta pengguna menekan Enter agar menu utama ditampilkan kembali. Proses ini terus berulang sampai pengguna memilih menu 0.

Berikut penjelasan setiap pilihan menu:

1. **Tampilkan inventaris** — menampilkan seluruh data perangkat yang tersimpan.
2. **Tambah perangkat** — meminta nama, kategori, laboratorium, harga, tahun pembelian, dan jumlah unit. Program membuat kode perangkat secara otomatis lalu menyimpan data baru ke dalam list.
3. **Cari perangkat** — mencari perangkat berdasarkan nama atau kode dengan metode Linear Search.
4. **Urutkan harga** — menampilkan inventaris berdasarkan harga dari yang termurah menggunakan Bubble Sort.
5. **Urutkan nama** — menampilkan inventaris berdasarkan nama dari A sampai Z menggunakan Selection Sort.
6. **Ubah status perangkat** — mengubah status perangkat menjadi dipinjam, dikembalikan, atau rusak dengan operasi bitwise.
7. **Nilai buku** — menghitung nilai buku perangkat berdasarkan harga, tahun pembelian, dan jumlah unit menggunakan rekursi.
8. **Stok per lab** — menampilkan jumlah perangkat berdasarkan laboratorium dan kategori menggunakan matriks 2 dimensi.
9. **Debug dan variabel dinamis** — mengaktifkan atau menonaktifkan mode debug dan menunjukkan perubahan tipe data pada sebuah variabel.
0. **Keluar** — menghentikan program.

## 3. Dokumentasi Program dan Output

Bagian ini berisi dokumentasi tampilan program saat dijalankan. Gambar yang dimasukkan sebaiknya berupa tangkapan layar terminal yang memperlihatkan proses dan hasil dari setiap fitur.

### 3.1 Tampilan Menu Utama

Menu utama menampilkan seluruh pilihan fitur SIPLAB. Pengguna memasukkan angka sesuai menu yang ingin dijalankan.

<img width="303" height="193" alt="image" src="https://github.com/user-attachments/assets/037112db-087d-4f44-802b-692bb6b8f2e7" />

### 3.2 Menampilkan Data Inventaris

Menu ini menampilkan daftar perangkat beserta kode, nama, kategori, laboratorium, harga, tahun pembelian, jumlah unit, dan status perangkat.

<img width="643" height="177" alt="image" src="https://github.com/user-attachments/assets/3d4c4b65-5e15-4c02-baf7-490c04838bdc" />

### 3.3 Menambahkan Perangkat

Pengguna mengisi informasi perangkat baru. Setelah semua input valid, program membuat kode perangkat secara otomatis dan menampilkan pesan bahwa data berhasil ditambahkan.

<img width="269" height="391" alt="image" src="https://github.com/user-attachments/assets/bd9ca3d4-5caf-42f7-bd2c-f0b40e48a3dd" />

### 3.4 Mencari Perangkat

Pengguna memasukkan nama atau kode perangkat. Program memeriksa data satu per satu menggunakan Linear Search. Jika data ditemukan, program menampilkan data perangkat dan jumlah perbandingan.

<img width="557" height="303" alt="image" src="https://github.com/user-attachments/assets/b5cf11fb-2740-471b-a3cc-8b6a927a29d4" />

### 3.5 Mengurutkan Data

SIPLAB menyediakan dua pilihan pengurutan:

- Bubble Sort untuk mengurutkan harga dari yang termurah.
<img width="553" height="334" alt="image" src="https://github.com/user-attachments/assets/4c397a3f-eaec-484c-b9c8-530b6e561e64" />


- Selection Sort untuk mengurutkan nama perangkat dari A sampai Z.
<img width="551" height="334" alt="image" src="https://github.com/user-attachments/assets/0fea4a6e-0e26-42bc-80bb-d28004555fc4" />


### 3.6 Mengubah Status Perangkat

Pengguna memasukkan kode perangkat, kemudian memilih status yang ingin diterapkan: dipinjam, dikembalikan, atau rusak. Program memproses perubahan menggunakan operasi bitwise.

<img width="397" height="417" alt="image" src="https://github.com/user-attachments/assets/8e223734-6c88-4424-b6cd-92e55b2bac62" />

### 3.7 Menghitung Nilai Buku

Program menghitung nilai buku setiap perangkat menggunakan metode penyusutan saldo menurun dengan tarif 20% per tahun. Perhitungan dilakukan melalui function rekursif, kemudian hasil setiap perangkat dan total nilai buku ditampilkan.

<img width="280" height="301" alt="image" src="https://github.com/user-attachments/assets/3a143817-40cd-47c9-9465-88e498da884c" />

### 3.8 Menampilkan Stok per Laboratorium

Menu ini menampilkan jumlah perangkat berdasarkan laboratorium dan kategori. Penghitungan dilakukan menggunakan matriks 2 dimensi.

<img width="396" height="265" alt="image" src="https://github.com/user-attachments/assets/bffc2711-18d6-4514-8f91-22b17d7645e0" />

### 3.9 Debug dan Variabel Dinamis

Menu ini mengubah kondisi mode debug dan menampilkan contoh perubahan tipe data variabel `x`, dari bilangan bulat menjadi string.

<img width="267" height="229" alt="image" src="https://github.com/user-attachments/assets/41389924-c67d-4798-b46e-9252f4eff75f" />

### 3.10 Keluar dari Program

Jika pengguna memilih menu 0, program menampilkan pesan terima kasih dan menghentikan perulangan menu.

<img width="256" height="187" alt="image" src="https://github.com/user-attachments/assets/50687df0-f4cf-4988-a0e9-3a7840f93e26" />

## 4. Struktur Program

Program disusun menggunakan beberapa function agar setiap proses memiliki tugas masing-masing dan kode lebih mudah dibaca.

| Function | Kegunaan |
|---|---|
| `catat()` | Menampilkan pesan debug ketika mode debug aktif. |
| `input_angka()` | Memvalidasi input angka menggunakan `try/except` dan memeriksa rentang nilai. |
| `format_rupiah()` | Mengubah angka menjadi format mata uang Rupiah. |
| `buat_database()` | Membuat data inventaris awal dalam bentuk list berisi dictionary. |
| `tampilkan_data()` | Menampilkan daftar perangkat laboratorium. |
| `tambah_data()` | Menambahkan perangkat baru ke dalam data inventaris. |
| `cari_data()` | Mencari perangkat menggunakan Linear Search. |
| `bubble_sort()` | Mengurutkan perangkat berdasarkan harga. |
| `selection_sort()` | Mengurutkan perangkat berdasarkan nama. |
| `ubah_status()` | Mengubah status perangkat menggunakan operasi bitwise. |
| `susut_rekursif()` | Menghitung penyusutan nilai perangkat secara rekursif. |
| `hitung_nilai_buku()` | Menghitung nilai buku perangkat berdasarkan harga, umur, dan jumlah unit. |
| `menu_nilai_buku()` | Menampilkan nilai buku setiap perangkat dan totalnya. |
| `menu_stok()` | Menghitung dan menampilkan stok berdasarkan laboratorium dan kategori. |
| `menu_debug()` | Mengubah kondisi mode debug dan menunjukkan contoh variabel dinamis. |
| `main()` | Menjalankan menu utama dan mengatur alur program. |

## 5. Data Inventaris Awal

Saat program pertama kali dijalankan, terdapat empat data perangkat contoh:

| Kode | Nama Perangkat | Kategori | Laboratorium |
|---|---|---|---|
| PC-001 | PC Laboratorium | PC | Pemrograman |
| MON-001 | Monitor LG | Monitor | Pemrograman |
| RTR-001 | Router Mikrotik | Router | Jaringan |
| PRJ-001 | Proyektor Epson | Proyektor | Multimedia |

Data tersebut merupakan data awal untuk mencoba fitur program. Pengguna juga dapat menambahkan data perangkat baru melalui menu **Tambah perangkat**.

## 6. Validasi Input dengan Error Handling

Program menggunakan `try/except` di dalam function `input_angka()` untuk menangani kesalahan ketika pengguna memasukkan input yang bukan bilangan bulat.

Jika pengguna memasukkan huruf atau karakter lain saat program meminta angka, Python menghasilkan `ValueError`. Kesalahan tersebut ditangkap oleh bagian `except`, sehingga program tidak langsung berhenti. Program menampilkan pesan bahwa input harus berupa bilangan bulat, kemudian meminta pengguna memasukkan angka kembali.

Function ini juga memeriksa apakah angka yang dimasukkan berada dalam rentang yang diperbolehkan. Contohnya, pilihan menu hanya menerima angka 0 sampai 9.

## 7. Penerapan Fitur dan Konsep Python

| Materi | Implementasi dalam Program |
|---|---|
| Perulangan | `for`, `while`, perulangan bersarang, dan menu utama. |
| Tipe data dan bitwise | Konversi input angka serta operasi bitwise pada status perangkat. |
| Variabel dinamis | Perubahan tipe data variabel dan mode debugging. |
| List, dictionary, string, dan I/O | Penyimpanan data inventaris dan pengolahan teks. |
| Searching dan sorting | Linear Search, Bubble Sort, dan Selection Sort. |
| Fungsi | Penggunaan function, parameter, dan nilai `return`. |
| Rekursi dan array 2D | Perhitungan penyusutan secara rekursif dan matriks stok laboratorium. |

## 8. Penjelasan Perhitungan Nilai Buku

SIPLAB menggunakan metode penyusutan saldo menurun dengan tarif tetap **20% per tahun**. Perhitungan didasarkan pada harga awal perangkat dan umur perangkat sejak tahun pembelian sampai tahun 2026.

Rumus yang digunakan:

```text
Nilai buku per unit = Harga awal × (1 - 0,20)^umur
Total nilai buku = Nilai buku per unit × Jumlah unit
```

Contoh perhitungan untuk perangkat dengan harga awal Rp10.000.000 dan umur 2 tahun:

```text
Tahun ke-0 : Rp10.000.000
Tahun ke-1 : Rp 8.000.000
Tahun ke-2 : Rp 6.400.000
```

Perhitungan dilakukan melalui function `susut_rekursif()`, dengan kondisi dasar atau *base case* ketika umur perangkat mencapai 0 tahun.

## 9. Keterangan Status Bitwise

Status perangkat disimpan menggunakan bilangan bitwise. Setiap status memiliki nilai tersendiri sehingga beberapa status dapat digabungkan dalam satu nilai.

| Status | Nilai | Keterangan |
|---|---:|---|
| `AKTIF` | 1 | Perangkat dalam kondisi aktif. |
| `DIPINJAM` | 2 | Perangkat sedang dipinjam. |
| `RUSAK` | 4 | Perangkat mengalami kerusakan. |
| `SERVIS` | 8 | Perangkat sedang dalam proses servis. |

Operasi bitwise yang digunakan:
- `|` untuk mengaktifkan atau menambahkan status.
- `&` untuk memeriksa status tertentu.
- `& ~` untuk menonaktifkan atau menghapus status tertentu.

## 10. Cara Menjalankan Program

1. Pastikan Python 3 sudah terpasang di komputer.
2. Simpan file program dengan nama `siplab.py`.
3. Buka terminal atau Command Prompt pada folder tempat file disimpan.
4. Jalankan perintah berikut:

```bash
python siplab.py
```

Jika perintah tersebut tidak berhasil, pengguna dapat mencoba:

```bash
python3 siplab.py
```

5. Setelah menu utama muncul, masukkan angka sesuai fitur yang ingin digunakan.

## 11. Batasan Program

- Program dijalankan melalui terminal atau command line, bukan aplikasi berbasis GUI.
- Data inventaris disimpan sementara di dalam list selama program berjalan.
- Data yang ditambahkan atau diubah tidak tersimpan secara permanen. Ketika program ditutup dan dijalankan kembali, data akan kembali ke data awal.
- Jumlah unit perangkat dibatasi dari 1 sampai 255.
- Tahun pembelian dibatasi dari 2000 sampai 2026.
- Tarif penyusutan menggunakan nilai tetap sebesar 20% per tahun.
