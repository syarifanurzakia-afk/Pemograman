def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2            # menentukan titik tengah
        left_half = arr[:mid]          # membagi array kiri
        right_half = arr[mid:]         # membagi array kanan

        merge_sort(left_half)          # sorting rekursif kiri
        merge_sort(right_half)         # sorting rekursif kanan

        i = j = k = 0

        # proses penggabungan hasil bagian kiri & kanan
        while i < len(left_half) and j < len(right_half):
            if left_half[i] < right_half[j]:
                arr[k] = left_half[i]
                i += 1
            else:
                arr[k] = right_half[j]
                j += 1
            k += 1

        # jika masih ada sisa di kiri
        while i < len(left_half):
            arr[k] = left_half[i]
            i += 1
            k += 1

        # jika masih ada sisa di kanan
        while j < len(right_half):
            arr[k] = right_half[j]
            j += 1
            k += 1


# Contoh penggunaan
data = [38, 27, 43, 3, 9, 82, 10]
print("Data sebelum sorting:", data)

merge_sort(data)
print("Data setelah sorting:", data)
