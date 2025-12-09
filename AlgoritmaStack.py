# Program implementasi algoritma Stack

stack = []       # wadah stack menggunakan list
maks = 5         # kapasitas maksimal stack

def push(data):
    if len(stack) >= maks:
        print("Stack penuh! Push gagal.")
    else:
        stack.append(data)
        print(f"Data '{data}' berhasil di-push ke stack.")

def pop():
    if len(stack) == 0:
        print("Stack kosong! Pop gagal.")
    else:
        data = stack.pop()
        print(f"Data '{data}' berhasil di-pop dari stack.")

def peek():
    if len(stack) == 0:
        print("Stack kosong, tidak ada elemen untuk dilihat.")
    else:
        print("Elemen teratas stack adalah:", stack[-1])

def display():
    if len(stack) == 0:
        print("Stack kosong!")
    else:
        print("Isi stack dari atas ke bawah:")
        for i in range(len(stack)-1, -1, -1):
            print(stack[i])

# Menu utama
while True:
    print("\n=== MENU STACK ===")
    print("1. Push")
    print("2. Pop")
    print("3. Peek")
    print("4. Tampilkan Stack")
    print("5. Keluar")

    pilihan = input("Masukkan pilihan: ")

    if pilihan == "1":
        data = input("Masukkan data untuk push: ")
        push(data)
    elif pilihan == "2":
        pop()
    elif pilihan == "3":
        peek()
    elif pilihan == "4":
        display()
    elif pilihan == "5":
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")
