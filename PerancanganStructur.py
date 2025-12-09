# Program perancangan array dengan konsep struktur (struct)

class Mahasiswa:  # Struktur / Struct
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

# Array (list) sebagai penampung data mahasiswa
data_mahasiswa = []

# Input jumlah data yang ingin dimasukkan
n = int(input("Masukkan jumlah mahasiswa: "))

# Mengisi array dengan data ber‐struktur
for i in range(n):
    print(f"\nData mahasiswa ke-{i+1}")
    nama = input("Masukkan Nama     : ")
    nim = input("Masukkan NIM      : ")
    jurusan = input("Masukkan Jurusan  : ")
    
    mhs = Mahasiswa(nama, nim, jurusan)  # buat object struct
    data_mahasiswa.append(mhs)           # masukkan ke dalam array

# Menampilkan data mahasiswa
print("\n=== DATA MAHASISWA ===")
for i, mhs in enumerate(data_mahasiswa):
    print(f"Mahasiswa ke-{i+1}")
    print("Nama    :", mhs.nama)
    print("NIM     :", mhs.nim)
    print("Jurusan :", mhs.jurusan)
    print("------------------------")
