# Membuat array 1 dimensi
angka = [10, 20, 30, 40, 50]

# Menampilkan seluruh isi array
print("Isi array:", angka)

# Mengakses elemen berdasarkan index
print("Elemen pertama:", angka[0])
print("Elemen terakhir:", angka[-1])

# Mengubah nilai elemen tertentu
angka[2] = 100
print("Array setelah diubah:", angka)

# Menambahkan elemen ke dalam array
angka.append(60)
print("Array setelah ditambah:", angka)

# Menghapus elemen
angka.remove(40)
print("Array setelah dihapus:", angka)

# Menghitung panjang array
print("Panjang array:", len(angka))
