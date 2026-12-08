# Nama  : Rafif Raziq Rifqiawan
# NIM   : 22615082
# Soal 3 - Rekap Nilai Praktikum

data = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]

total = 0

print("\n========== REKAP NILAI PRAKTIKUM ==========")
print(f"{'Nama':<12}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 47)

for nama, tugas, kuis in data:
    akhir = 0.60 * tugas + 0.40 * kuis
    total = total + akhir

    print(f"{nama:<12}{tugas:>10}{kuis:>10}{akhir:>15.2f}")

rata = total / len(data)

print("-" * 47)
print(f"{'Rata-rata kelas':<32}{rata:>15.2f}")