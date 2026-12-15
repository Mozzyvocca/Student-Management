
# Menghitung kelas berdasarkan nilai rata-rata
def hitung_kelas(nilai):
    if nilai >= 90:
        return "A"
    elif nilai >= 80:
        return "B"
    elif nilai >= 70:
        return "C"
    elif nilai >= 60:
        return "D"
    else:
        return "E"


# Menghitung nilai rata-rata mahasiswa
def hitung_rata_rata(nilai):
    total = 0

    for skor in nilai:
        total += skor

    return total / len(nilai)
