# Sistem Booking Barbershop (CLI)

## Identitas

Nama Lengkap : Aji Nugroho
NRP : 251-111-006
Mata Kuliah : Algoritma dan Pemrograman I  
Program Studi : S1 Informatika

---

## Deskripsi Aplikasi

Aplikasi Sistem Booking Barbershop berbasis Command Line Interface (CLI) ini dibuat untuk membantu pengelolaan data booking pelanggan pada barbershop. Aplikasi ini digunakan oleh admin barbershop untuk mencatat jadwal pelanggan, jenis layanan, barber yang bertugas, serta status booking agar proses pelayanan lebih teratur dan tidak terjadi bentrok jadwal.

Aplikasi ini dibuat sebagai mini project pada mata kuliah Algoritma dan Pemrograman I.

---

## Fitur Aplikasi

Aplikasi ini memiliki beberapa fitur utama, yaitu:

1. Menambahkan data booking pelanggan barbershop.
2. Menampilkan seluruh data booking yang tersimpan.
3. Memperbarui data booking berdasarkan ID booking.
4. Menghapus data booking berdasarkan ID booking.
5. Validasi input agar program tidak mengalami error saat user salah memasukkan data.

---

## Struktur Data

Data booking disimpan menggunakan struktur **List of Dictionary**, di mana setiap booking memiliki data:

- ID Booking
- Nama Pelanggan
- Jenis Layanan
- Nama Barber
- Tanggal Booking
- Jam Booking
- Status Booking

---

## User Guide

Berikut adalah panduan singkat penggunaan aplikasi:

1. Jalankan program melalui file `main.py`.
2. Pilih menu **1** untuk menambahkan data booking baru.
3. Pilih menu **2** untuk menampilkan seluruh data booking.
4. Pilih menu **3** untuk mengupdate data booking berdasarkan ID.
5. Pilih menu **4** untuk menghapus data booking berdasarkan ID.
6. Pilih menu **5** untuk keluar dari program.

---

## Cara Menjalankan Program

1. Pastikan Python sudah terinstall di komputer.
2. Buka folder project melalui terminal atau Visual Studio Code.
3. Jalankan perintah:
