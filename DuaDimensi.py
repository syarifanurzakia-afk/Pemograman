# Membuat array 2 dimensi
matriks = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Menampilkan isi array 2 dimensi
print("Isi Matriks:")
for baris in matriks:
    print(baris)

# Mengakses elemen tertentu
print("Elemen pada baris 1 kolom 2 =", matriks[0][1])  # nilai 2

# Mengubah elemen
matriks[1][2] = 60
print("Setelah diubah:")
for baris in matriks:
    print(baris)

# Menambah baris baru
matriks.append([10, 11, 12])
print("Setelah menambah baris:")
for baris in matriks:
    print(baris)

# Menambah kolom pada setiap baris
for baris in matriks:
    baris.append(99)

print("Setelah menambah kolom:")
for baris in matriks:
    print(baris)
