
def hitung_ipk(nilai):
    bobot = {
        "A": 4.00,
        "B": 3.00,
        "C": 2.00,
        "D": 1.00,
        "E": 0.00
    }

    total_bobot = sum(bobot[grade] for grade in nilai)

    return total_bobot / len(nilai)
