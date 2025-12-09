def bubble_sort(arr):
    n = len(arr)

    # proses pengurutan
    for i in range(n):
        for j in range(0, n - i - 1):
            # jika elemen sekarang lebih besar dari elemen berikutnya, tukar
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

    return arr

# Contoh penggunaan
data = [30, 10, 50, 20, 40]
print("Data sebelum sorting :", data)

hasil = bubble_sort(data)
print("Data setelah sorting :", hasil)
