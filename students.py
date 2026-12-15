
from grading import hitung_ipk

mahasiswa = []


# Input grade mata kuliah
def input_grade():
    mata_kuliah = [
        "dasar_pemrograman",
        "logika_algoritma",
        "bahasa_inggris"
    ]

    nilai = {}

    for matkul in mata_kuliah:
        while True:
            grade = input(
                f"Masukkan grade {matkul.replace('_', ' ').title()} (A-E): "
            ).strip().upper()

            if grade in ["A", "B", "C", "D", "E"]:
                nilai[matkul] = grade
                break

            print("Grade tidak valid! Masukkan A, B, C, D, atau E.")

    return nilai


# Menampilkan detail mahasiswa
def tampilkan_detail(data):
    print("\n" + "-" * 45)
    print(f"NIM                 : {data['nim']}")
    print(f"Nama                : {data['nama']}")
    print(f"Program Studi       : {data['program_studi']}")
    print(f"Dasar Pemrograman   : {data['nilai']['dasar_pemrograman']}")
    print(f"Logika Algoritma    : {data['nilai']['logika_algoritma']}")
    print(f"Bahasa Inggris      : {data['nilai']['bahasa_inggris']}")
    print(f"IPK                 : {data['ipk']:.2f}")
    print("-" * 45)


# Mencari data berdasarkan NIM
def cari_data_nim(nim):
    for data in mahasiswa:
        if data["nim"] == nim:
            return data

    return None


# Menambahkan mahasiswa
def tambah_mahasiswa():
    print("\n===== TAMBAH MAHASISWA =====")

    nim = input("Masukkan NIM: ").strip()

    if not nim:
        print("NIM tidak boleh kosong!")
        return

    if cari_data_nim(nim):
        print("NIM sudah terdaftar!")
        return

    nama = input("Masukkan Nama: ").strip()
    program_studi = input("Masukkan Program Studi: ").strip()

    if not nama or not program_studi:
        print("Nama dan program studi tidak boleh kosong!")
        return

    nilai = input_grade()
    ipk = hitung_ipk(list(nilai.values()))

    data_mahasiswa = {
        "nim": nim,
        "nama": nama,
        "program_studi": program_studi,
        "nilai": nilai,
        "ipk": ipk
    }

    mahasiswa.append(data_mahasiswa)

    print("\nMahasiswa berhasil ditambahkan!")
    tampilkan_detail(data_mahasiswa)


# Menampilkan seluruh mahasiswa
def tampilkan_mahasiswa():
    print("\n===== DAFTAR MAHASISWA =====")

    if not mahasiswa:
        print("Belum ada data mahasiswa.")
        return

    for data in mahasiswa:
        tampilkan_detail(data)


# Mencari mahasiswa
def cari_mahasiswa():
    print("\n===== CARI MAHASISWA =====")

    nim = input("Masukkan NIM: ").strip()

    data = cari_data_nim(nim)

    if data:
        print("\nMahasiswa ditemukan!")
        tampilkan_detail(data)
    else:
        print("Mahasiswa tidak ditemukan!")


# Memperbarui data mahasiswa
def perbarui_mahasiswa():
    print("\n===== PERBARUI MAHASISWA =====")

    nim = input("Masukkan NIM: ").strip()

    data = cari_data_nim(nim)

    if not data:
        print("Mahasiswa tidak ditemukan!")
        return

    # Menampilkan data lama
    print("\nMAHASISWA DITEMUKAN!")
    print("\n===== DATA LAMA =====")
    tampilkan_detail(data)

    # Meminta data baru
    print("\n===== MASUKKAN DATA BARU =====")

    nama_baru = input("Masukkan Nama Baru: ").strip()
    program_studi_baru = input("Masukkan Program Studi Baru: ").strip()

    if not nama_baru or not program_studi_baru:
        print("Nama dan program studi tidak boleh kosong!")
        return

    print("\nMasukkan grade terbaru:")
    nilai_baru = input_grade()

    # Memperbarui data
    data["nama"] = nama_baru
    data["program_studi"] = program_studi_baru
    data["nilai"] = nilai_baru
    data["ipk"] = hitung_ipk(list(nilai_baru.values()))

    print("\nData mahasiswa berhasil diperbarui!")

    # Menampilkan data terbaru
    print("\n===== DATA TERBARU =====")
    tampilkan_detail(data)


# Menghapus mahasiswa
def hapus_mahasiswa():
    print("\n===== HAPUS MAHASISWA =====")

    nim = input("Masukkan NIM: ").strip()

    data = cari_data_nim(nim)

    if not data:
        print("Mahasiswa tidak ditemukan!")
        return

    print("\nDATA MAHASISWA YANG AKAN DIHAPUS:")
    tampilkan_detail(data)

    konfirmasi = input("Yakin ingin menghapus data ini? (y/n): ").strip().lower()

    if konfirmasi == "y":
        mahasiswa.remove(data)
        print("\nData mahasiswa berhasil dihapus!")
    else:
        print("\nPenghapusan dibatalkan!")
