
# ==========================================
# PROYEK METODE NUMERIK
# Interpolasi Newton Beda Terbagi
# Kasus: Estimasi Kecepatan Internet
# ==========================================

# Data waktu pengujian (x) dalam menit
x = [0, 1, 3, 6, 10]

# Data kecepatan download (y) dalam Mbps
y = [8, 14, 22, 29, 33]

# Nilai x yang ingin diestimasi
x_target = 4

# Menampilkan data
print("ESTIMASI KECEPATAN INTERNET")
print("METODE INTERPOLASI NEWTON")
print("=" * 45)

print("\nData Pengujian:")
print("-" * 45)
print(f"{'No':<5}{'Waktu (menit)':<20}{'Kecepatan (Mbps)'}")

for i in range(len(x)):
    print(f"{i+1:<5}{x[i]:<20.3f}{y[i]:.3f}")

print("\nNilai waktu yang ingin diestimasi:", x_target, "menit")

# ==========================================
# PERHITUNGAN TABEL BEDA TERBAGI
# ==========================================

n = len(x)

# Membuat tabel kosong
tabel = [[0.0 for j in range(n)] for i in range(n)]

# Mengisi kolom pertama dengan nilai y
for i in range(n):
    tabel[i][0] = y[i]

# Menghitung beda terbagi
for j in range(1, n):
    for i in range(n - j):
        tabel[i][j] = (
            tabel[i + 1][j - 1] - tabel[i][j - 1]
        ) / (x[i + j] - x[i])

# Menampilkan tabel beda terbagi
print("\nTABEL BEDA TERBAGI NEWTON")
print("=" * 85)

print(f"{'x':>10}", end="")
for j in range(n):
    print(f"{'Orde ' + str(j):>15}", end="")
print()

for i in range(n):
    print(f"{x[i]:>10.3f}", end="")

    for j in range(n):
        if i + j < n:
            print(f"{tabel[i][j]:>15.3f}", end="")
        else:
            print(f"{'':>15}", end="")

    print()

# ==========================================
# PERHITUNGAN INTERPOLASI NEWTON
# ==========================================

# Mengambil koefisien dari diagonal atas tabel
koefisien = [tabel[0][j] for j in range(n)]

# Menghitung nilai interpolasi Newton
hasil = koefisien[0]
perkalian = 1.0

for j in range(1, n):
    perkalian *= (x_target - x[j - 1])
    hasil += koefisien[j] * perkalian

# Menampilkan koefisien Newton
print("\nKOEFISIEN POLINOM NEWTON")
print("=" * 45)

for j in range(n):
    print(f"c{j} = {koefisien[j]:.6f}")

# Menampilkan hasil interpolasi
print("\nHASIL INTERPOLASI NEWTON")
print("=" * 45)
print(f"Waktu yang dicari       : {x_target:.3f} menit")
print(f"Estimasi kecepatan      : {hasil:.6f} Mbps")