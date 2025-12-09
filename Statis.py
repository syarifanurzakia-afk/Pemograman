class Mobil:
    # Variabel statis / class variable
    jumlah_mobil = 0

    def __init__(self, merk):
        self.merk = merk   # Variabel dinamis / instance variable
        Mobil.jumlah_mobil += 1

# Membuat objek
m1 = Mobil("Toyota")
m2 = Mobil("Honda")

print("Jumlah Mobil:", Mobil.jumlah_mobil)  # Akses variabel statis
print("Merek Mobil 1:", m1.merk)
print("Merek Mobil 2:", m2.merk)
