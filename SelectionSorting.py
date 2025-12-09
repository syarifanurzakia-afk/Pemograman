def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        # anggap elemen terkecil berada pada posisi i
        min_index = i

        # mencari nilai terkecil selanjutnya
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # tukar jika ditemukan elemen lebih kecil
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# Contoh penggunaan
data = [64, 25, 12, 22, 11]
print("Data sebelum sorting :", data)

hasil = selection_sort(data)
print("Data setelah sorting :", hasil)
