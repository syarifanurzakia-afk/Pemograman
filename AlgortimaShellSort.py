def shell_sort(arr):
    n = len(arr)
    gap = n // 2  # menentukan jarak awal

    # proses pengurutan berdasarkan jarak (gap)
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]
            j = i

            # bandingkan dan geser elemen
            while j >= gap and arr[j - gap] > temp:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = temp

        gap //= 2  # kurangi gap
    return arr


# Contoh penggunaan
data = [23, 12, 1, 8, 34, 54, 2, 3]
print("Data sebelum sorting :", data)

hasil = shell_sort(data)
print("Data setelah sorting :", hasil)
