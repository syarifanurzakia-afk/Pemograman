class Mahasiswa:
    jumlah = 0  # variabel statis

    def __init__(self, nama, nim):
        self.nama = nama  # variabel dinamis
        self.nim = nim    # variabel dinamis
        Mahasiswa.jumlah += 1

m1 = Mahasiswa("Budi", "2201")
m2 = Mahasiswa("Sari", "2202")

print("Jumlah Mahasiswa :", Mahasiswa.jumlah)
print("Mahasiswa 1:", m1.nama, "-", m1.nim)
print("Mahasiswa 2:", m2.nama, "-", m2.nim)
