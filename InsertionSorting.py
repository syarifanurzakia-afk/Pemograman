def insertion_sort(arr):
    # mulai dari indeks 1, karena indeks 0 sudah dianggap terurut
    for i in range(1, len(arr)):
        key = arr[i]        # elemen yang akan disisipkan
        j = i - 1

        # geser elemen yang lebih besar ke kanan
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1

        # tempatkan key pada posisi yang tepat
        arr[j + 1] = key

    return arr


# Contoh penggunaan
data = [12, 11, 13, 5, 6]
print("Data sebelum sorting :", data)

hasil = insertion_sort(data)
print("Data setelah sorting :", hasil)
