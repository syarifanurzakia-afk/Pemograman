class Mahasiswa:
    def __init__(self, nama, nim, jurusan):
        self.nama = nama
        self.nim = nim
        self.jurusan = jurusan

# Membuat objek / instance
mhs1 = Mahasiswa("Budi", "220101", "Informatika")

# Menampilkan data
print("Nama     :", mhs1.nama)
print("NIM      :", mhs1.nim)
print("Jurusan  :", mhs1.jurusan)
