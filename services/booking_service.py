# booking_service.py
# File ini berisi logika CRUD untuk sistem booking barbershop
# File ini akan menggunakan fungsi-fungsi dari booking_data.py

# Mengimpor fungsi-fungsi yang dibutuhkan dari booking_data.py
from data.booking_data import (get_all_bookings, get_new_booking_id,
                               add_booking, find_booking_by_id, delete_booking)

from utils.input_handler import input_angka, input_teks


def tambah_booking():
    # Fungsi ini digunakan untuk menambahkan data booking baru

    # Meminta input data dari user menggunakan input_handler
    nama = input_teks("Masukkan nama pelanggan: ")
    layanan = input_teks("Masukkan jenis layanan: ")
    barber = input_teks("Masukkan nama barber: ")
    tanggal = input_teks("Masukkan tanggal booking (YYYY-MM-DD): ")
    jam = input_teks("Masukkan jam booking (HH:MM): ")

    # Mengambil ID booking baru secara otomatis
    booking_id = get_new_booking_id()

    # Membuat dictionary data booking
    booking = {
        "id": booking_id,
        "nama": nama,
        "layanan": layanan,
        "barber": barber,
        "tanggal": tanggal,
        "jam": jam,
        "status": "Menunggu"
    }

    # Menyimpan booking ke list
    add_booking(booking)

    print("Booking berhasil ditambahkan.")


def tampilkan_booking():
    # Fungsi ini digunakan untuk menampilkan semua data booking

    # Mengambil seluruh data booking
    bookings = get_all_bookings()

    # Mengecek apakah data booking kosong
    if len(bookings) == 0:
        print("Belum ada data booking.")
        return

    # Import fungsi tampilan
    from utils.display import tampilkan_header, tampilkan_booking, tampilkan_footer

    # Menampilkan header tabel
    tampilkan_header()

    # Menampilkan setiap data booking
    for booking in bookings:
        tampilkan_booking(booking)

    # Menampilkan footer tabel
    tampilkan_footer()


def update_booking():
    # Meminta ID booking menggunakan input_angka
    id_booking = input_angka("Masukkan ID booking yang ingin diupdate: ")

    # Mencari booking berdasarkan ID
    booking = find_booking_by_id(id_booking)

    if booking is None:
        print("Booking tidak ditemukan.")
        return

    # Update data booking menggunakan input_teks
    booking["nama"] = input_teks("Masukkan nama baru: ")
    booking["layanan"] = input_teks("Masukkan layanan baru: ")
    booking["barber"] = input_teks("Masukkan barber baru: ")
    booking["tanggal"] = input_teks("Masukkan tanggal baru: ")
    booking["jam"] = input_teks("Masukkan jam baru: ")
    booking["status"] = input_teks(
        "Masukkan status (Menunggu/Diproses/Selesai): ")

    print("Data booking berhasil diperbarui.")


def hapus_booking():
    # Meminta ID booking menggunakan input_angka
    id_booking = input_angka("Masukkan ID booking yang ingin dihapus: ")

    # Mencari booking berdasarkan ID
    booking = find_booking_by_id(id_booking)

    if booking is None:
        print("Booking tidak ditemukan.")
        return

    # Menghapus booking
    delete_booking(booking)

    print("Booking berhasil dihapus.")
