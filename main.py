from grading import hitung_kelas, hitung_rata_rata

from students import (
    tambah_mahasiswa,
    tampilkan_mahasiswa,
    cari_mahasiswa,
    perbarui_mahasiswa,
    hapus_mahasiswa
)

from utils import tampilkan_header, tampilkan_menu


def main():

    while True:

        tampilkan_header()
        tampilkan_menu()

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            tambah_mahasiswa()

        elif pilihan == "2":
            tampilkan_mahasiswa()

        elif pilihan == "3":
            cari_mahasiswa()

        elif pilihan == "4":
            perbarui_mahasiswa()

        elif pilihan == "5":
            hapus_mahasiswa()

        elif pilihan == "6":
            print("\nTerima kasih telah menggunakan Sistem Manajemen Mahasiswa!")
            break

        else:
            print("\nPilihan tidak valid! Silakan pilih menu 1-6.")


if __name__ == "__main__":
    main()
