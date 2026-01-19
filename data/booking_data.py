# booking_data.py
# File ini digunakan untuk mengelola data booking barbershop

# List global untuk menyimpan semua data booking
# Setiap data booking akan disimpan dalam bentuk dictionary
bookings = []

# Variabel global untuk menyimpan ID booking terakhir
# ID akan bertambah setiap kali booking baru ditambahkan
booking_id = 1


def get_all_bookings():
    # Fungsi ini digunakan untuk mengambil seluruh data booking
    # Fungsi mengembalikan list bookings
    return bookings


def get_new_booking_id():
    # Menggunakan keyword global agar bisa mengubah nilai booking_id
    global booking_id

    # Menyimpan ID saat ini ke dalam variabel sementara
    current_id = booking_id

    # Menambah nilai booking_id untuk booking berikutnya
    booking_id += 1

    # Mengembalikan ID booking yang baru
    return current_id


def add_booking(booking):
    # Fungsi ini digunakan untuk menambahkan satu data booking ke dalam list

    # Menambahkan dictionary booking ke dalam list bookings
    bookings.append(booking)


def find_booking_by_id(id_booking):
    # Fungsi ini digunakan untuk mencari booking berdasarkan ID

    # Melakukan perulangan pada setiap data booking
    for booking in bookings:
        # Mengecek apakah ID booking sama dengan ID yang dicari
        if booking["id"] == id_booking:
            # Jika ditemukan, booking dikembalikan
            return booking

    # Jika tidak ditemukan, fungsi mengembalikan None
    return None


def delete_booking(booking):
    # Fungsi ini digunakan untuk menghapus booking dari list

    # Menghapus data booking yang diberikan dari list bookings
    bookings.remove(booking)
