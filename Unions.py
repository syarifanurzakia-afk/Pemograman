from ctypes import Union, c_int, c_float, c_char

# Membuat class union
class Data(Union):
    _fields_ = [
        ("nilai_int", c_int),
        ("nilai_float", c_float),
        ("nilai_char", c_char)
    ]

# Membuat objek union
data = Data()

# Menyimpan nilai integer
data.nilai_int = 10
print("Nilai sebagai Integer :", data.nilai_int)
print("Nilai sebagai Float   :", data.nilai_float)
print("Nilai sebagai Char    :", data.nilai_char)

# Menyimpan nilai float (akan menimpa yang lain karena 1 memori)
data.nilai_float = 5.75
print("\nSetelah mengubah ke Float:")
print("Nilai sebagai Integer :", data.nilai_int)
print("Nilai sebagai Float   :", data.nilai_float)
print("Nilai sebagai Char    :", data.nilai_char)

# Menyimpan nilai karakter
data.nilai_char = b'A'
print("\nSetelah mengubah ke Char:")
print("Nilai sebagai Integer :", data.nilai_int)
print("Nilai sebagai Float   :", data.nilai_float)
print("Nilai sebagai Char    :", data.nilai_char.decode('utf-8'))
