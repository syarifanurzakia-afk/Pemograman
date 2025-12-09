def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i  # posisi data ditemukan
    return -1  # data tidak ditemukan

# Contoh penggunaan
data = [10, 25, 30, 45, 50]
cari = 30

hasil = linear_search(data, cari)

if hasil != -1:
    print(f"Data {cari} ditemukan pada index ke-{hasil}")
else:
    print("Data tidak ditemukan")
