# display.py
# File ini digunakan untuk mengatur tampilan output data booking
# Tujuannya agar tampilan tidak berantakan dan lebih rapi


def tampilkan_header():
    # Fungsi untuk menampilkan header tabel booking
    print("=" * 70)
    print("ID | Nama Pelanggan | Layanan | Barber | Tanggal | Jam | Status")
    print("=" * 70)


def tampilkan_booking(booking):
    # Fungsi untuk menampilkan satu data booking dalam satu baris rapi

    print(f"{booking['id']:2} | "
          f"{booking['nama']:<14} | "
          f"{booking['layanan']:<7} | "
          f"{booking['barber']:<6} | "
          f"{booking['tanggal']:<10} | "
          f"{booking['jam']:<5} | "
          f"{booking['status']}")


def tampilkan_footer():
    # Fungsi untuk menampilkan garis penutup tabel
    print("=" * 70)
