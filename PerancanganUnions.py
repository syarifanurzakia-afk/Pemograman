from ctypes import Union, Structure, c_int, c_float, c_char

# Union untuk menampung satu dari beberapa tipe data
class DataUnion(Union):
    _fields_ = [
        ("nilai_int", c_int),
        ("nilai_float", c_float),
        ("nilai_char", c_char)
    ]

# Struktur untuk menggabungkan union dengan atribut lain
class Paket(Structure):
    _fields_ = [
        ("tipe", c_int),   # 1=int, 2=float, 3=char
        ("data", DataUnion)
    ]

# Array untuk menampung banyak data union berstruktur
array_paket = []

# Input jumlah data
n = int(input("Masukkan jumlah data: "))

# Pengisian data
for i in range(n):
    print(f"\nData ke-{i+1}")
    paket = Paket()

    paket.tipe = int(input("Pilih tipe data (1=int, 2=float, 3=char): "))

    if paket.tipe == 1:
        paket.data.nilai_int = int(input("Masukkan nilai integer: "))
    elif paket.tipe == 2:
        paket.data.nilai_float = float(input("Masukkan nilai float: "))
    elif paket.tipe == 3:
        paket.data.nilai_char = input("Masukkan karakter: ").encode('utf-8')
    else:
        print("Tipe tidak valid!")
        continue

    array_paket.append(paket)

# Menampilkan semua data
print("\n=== DATA UNION ===")
for i, paket in enumerate(array_paket):
    print(f"Data ke-{i+1}")
    if paket.tipe == 1:
        print("Integer :", paket.data.nilai_int)
    elif paket.tipe == 2:
        print("Float   :", paket.data.nilai_float)
    elif paket.tipe == 3:
        print("Char    :", paket.data.nilai_char.decode('utf-8'))
