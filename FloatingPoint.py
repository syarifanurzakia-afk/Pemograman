# Deklarasi variabel float
pi = 3.141592653589793
e = 2.718281828459045
nol_float = 0.0

# Operasi aritmatika dasar
penjumlahan = pi + e
pengurangan = pi - e
perkalian = pi * e
pembagian = pi / e
pangkat = pi ** 2  # Kuadrat

print("Pi:", pi)
print("E:", e)
print("Penjumlahan (pi + e):", penjumlahan)
print("Pengurangan (pi - e):", pengurangan)
print("Perkalian (pi * e):", perkalian)
print("Pembagian (pi / e):", pembagian)
print("Pangkat (pi^2):", pangkat)

# Input dari pengguna
input_float = float(input("Masukkan bilangan desimal: "))
print("Bilangan yang dimasukkan:", input_float)
print("Tipe data:", type(input_float))

# Contoh masalah presisi
a = 0.1
b = 0.2
hasil = a + b
print("0.1 + 0.2 =", hasil)  # Mungkin 0.30000000000000004
print("Apakah sama dengan 0.3?", hasil == 0.3)  # False

# Menggunakan decimal untuk presisi tinggi (opsional)
from decimal import Decimal
a_decimal = Decimal('0.1')
b_decimal = Decimal('0.2')
hasil_decimal = a_decimal + b_decimal
print("Dengan Decimal: 0.1 + 0.2 =", hasil_decimal)
