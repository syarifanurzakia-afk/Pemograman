# Membuat array 3 dimensi
array3D = [
    [
        [1, 2, 3],
        [4, 5, 6]
    ],
    [
        [7, 8, 9],
        [10, 11, 12]
    ]
]

# Menampilkan seluruh isi array 3D
print("Isi Array 3 Dimensi:")
for layer in array3D:
    print(layer)

# Mengakses elemen tertentu
print("Elemen pada layer 1, baris 2, kolom 3 =", array3D[0][1][2])  # output: 6
