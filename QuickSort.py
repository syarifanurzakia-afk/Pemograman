def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    else:
        pivot = arr[len(arr) // 2]  # menentukan pivot
        left = [x for x in arr if x < pivot]
        middle = [x for x in arr if x == pivot]
        right = [x for x in arr if x > pivot]

        return quick_sort(left) + middle + quick_sort(right)


# Contoh penggunaan
data = [10, 7, 8, 9, 1, 5]
print("Data sebelum sorting :", data)

hasil = quick_sort(data)
print("Data setelah sorting :", hasil)
