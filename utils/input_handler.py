# input_handler.py
# File ini digunakan untuk menangani input dari user dengan aman
# Tujuannya agar program tidak error jika user salah memasukkan input


def input_angka(pesan):
    # Fungsi ini digunakan untuk meminta input angka dari user
    # Jika user memasukkan selain angka, maka akan diminta ulang

    while True:
        try:
            # Meminta input dari user dan mengubahnya ke integer
            nilai = int(input(pesan))
            return nilai
        except ValueError:
            # Jika input bukan angka
            print("Input harus berupa angka. Silakan coba lagi.")


def input_teks(pesan):
    # Fungsi ini digunakan untuk meminta input teks dari user
    # Jika user tidak mengisi apa pun, maka akan diminta ulang

    while True:
        teks = input(pesan)
        if teks.strip() == "":
            # strip() digunakan untuk menghapus spasi di awal dan akhir
            print("Input tidak boleh kosong.")
        else:
            return teks
