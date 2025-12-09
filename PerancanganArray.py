# Program perancangan array 1 dimensi dengan operasi dasar

# Membuat array kosong
array_data = []

# Input jumlah elemen
n = int(input("Masukkan jumlah elemen array: "))

# Mengisi array
for i in range(n):
    nilai = int(input(f"Masukkan elemen ke-{i+1}: "))
    array_data.append(nilai)

# Menampilkan array
print("\nIsi Array:")
for i in range(len(array_data)):
    print(f"Index {i} = {array_data[i]}")

# Mengubah elemen
ubah_index = int(input("\nMasukkan index yang ingin diubah: "))
nilai_baru = int(input("Masukkan nilai baru: "))
array_data[ubah_index] = nilai_baru

print("\nArray setelah diubah:")
print(array_data)

# Menghapus elemen
hapus = int(input("\nMasukkan nilai yang ingin dihapus: "))
array_data.remove(hapus)

print("\nArray setelah dihapus:")
print(array_data)

# Menambahkan elemen baru
tambah = int(input("\nMasukkan nilai yang ingin ditambah ke array: "))
array_data.append(tambah)

print("\nArray final:")
print(array_data)
