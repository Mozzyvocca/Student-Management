
from grading import hitung_kelas, hitung_rata_rata

mahasiswa = []


# CREATE: Menambahkan mahasiswa
def tambah_mahasiswa():
    print("\n===== TAMBAH MAHASISWA =====")

    nim = input("Masukkan NIM: ")

    for data in mahasiswa:
        if data["nim"] == nim:
            print("NIM sudah terdaftar!")
            return

    nama = input("Masukkan Nama: ")
    program_studi = input("Masukkan Program Studi: ")

    try:
        nilai = {
            "dasar_pemrograman": float(input("Nilai Dasar Pemrograman: ")),
            "logika_algoritma": float(input("Nilai Logika Algoritma: ")),
            "bahasa_inggris": float(input("Nilai Bahasa Inggris: "))
        }

        if any(skor < 0 or skor > 100 for skor in nilai.values()):
            print("Nilai harus berada di antara 0-100!")
            return

    except ValueError:
        print("Input tidak valid! Masukkan angka.")
        return

    rata_rata = hitung_rata_rata(list(nilai.values()))
    kelas = hitung_kelas(rata_rata)

    data_mahasiswa = {
        "nim": nim,
        "nama": nama,
        "program_studi": program_studi,
        "nilai": nilai,
        "rata_rata": rata_rata,
        "kelas": kelas
    }

    mahasiswa.append(data_mahasiswa)

    print("Mahasiswa berhasil ditambahkan!")


# READ: Menampilkan semua mahasiswa
def tampilkan_mahasiswa():
    print("\n===== DAFTAR MAHASISWA =====")

    if not mahasiswa:
        print("Belum ada data mahasiswa.")
        return

    for data in mahasiswa:
        print("-------------------------")
        print(f"NIM                 : {data['nim']}")
        print(f"Nama                : {data['nama']}")
        print(f"Program Studi       : {data['program_studi']}")
        print(f"Dasar Pemrograman   : {data['nilai']['dasar_pemrograman']}")
        print(f"Logika Algoritma    : {data['nilai']['logika_algoritma']}")
        print(f"Bahasa Inggris      : {data['nilai']['bahasa_inggris']}")
        print(f"Rata-rata           : {data['rata_rata']:.2f}")
        print(f"Kelas               : {data['kelas']}")


# SEARCH: Mencari mahasiswa
def cari_mahasiswa():
    nim = input("Masukkan NIM: ")

    for data in mahasiswa:
        if data["nim"] == nim:
            print("\nMahasiswa ditemukan!")
            print(f"NIM           : {data['nim']}")
            print(f"Nama          : {data['nama']}")
            print(f"Program Studi : {data['program_studi']}")
            print(f"Rata-rata     : {data['rata_rata']:.2f}")
            print(f"Kelas         : {data['kelas']}")
            return

    print("Mahasiswa tidak ditemukan!")


# UPDATE: Mengubah data mahasiswa
def perbarui_mahasiswa():
    nim = input("Masukkan NIM: ")

    for data in mahasiswa:
        if data["nim"] == nim:

            data["nama"] = input("Masukkan Nama Baru: ")
            data["program_studi"] = input("Masukkan Program Studi Baru: ")

            print("Data mahasiswa berhasil diperbarui!")
            return

    print("Mahasiswa tidak ditemukan!")


# DELETE: Menghapus mahasiswa
def hapus_mahasiswa():
    nim = input("Masukkan NIM: ")

    for data in mahasiswa:
        if data["nim"] == nim:
            mahasiswa.remove(data)
            print("Data mahasiswa berhasil dihapus!")
            return

    print("Mahasiswa tidak ditemukan!")
