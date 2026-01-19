# main.py
# File utama untuk menjalankan aplikasi Booking Barbershop (CLI)

# Import fungsi CRUD dari booking_service
from services.booking_service import (tambah_booking, tampilkan_booking,
                                      update_booking, hapus_booking)

# Import input_angka untuk validasi input menu
from utils.input_handler import input_angka


def tampilkan_menu():
    # Fungsi untuk menampilkan menu utama
    print("\n===== SISTEM BOOKING BARBERSHOP =====")
    print("1. Tambah Booking")
    print("2. Tampilkan Booking")
    print("3. Update Booking")
    print("4. Hapus Booking")
    print("5. Keluar")


def main():
    # Fungsi utama program
    while True:
        # Tampilkan menu
        tampilkan_menu()

        # Ambil pilihan menu dengan input yang aman
        pilihan = input_angka("Pilih menu (1-5): ")

        # Proses pilihan menu
        if pilihan == 1:
            tambah_booking()
        elif pilihan == 2:
            tampilkan_booking()
        elif pilihan == 3:
            update_booking()
        elif pilihan == 4:
            hapus_booking()
        elif pilihan == 5:
            print("Terima kasih, program selesai.")
            break
        else:
            print("Pilihan menu tidak valid.")


# Menjalankan fungsi main jika file ini dijalankan langsung
if __name__ == "__main__":
    main()
