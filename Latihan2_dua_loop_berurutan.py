# =========================================
# PROGRAM: LATIHAN 2 - DUA LOOP BERURUTAN
# Nama    : Yesa Ikbal Mauza
# NIM     : 552010125019
# Tanggal : 24 April 2026
# =========================================

print("PROGRAM: LATIHAN 2 - DUA LOOP BERURUTAN")
print("Nama    : Yesa Ikbal Mauza")
print("NIM     : 552010125019")
print("Tanggal : 24 April 2026")
print("----------------------------------")

n = int(input("Masukkan nilai n: "))
count = 0

for i in range(n):
    count += 1

for j in range(n):
    count += 1

print("Jumlah iterasi:", count)