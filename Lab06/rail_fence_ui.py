import tkinter as tk
from tkinter import messagebox


# =========================
# Rail Fence Encrypt
# =========================
def rail_fence_encrypt(text, key):
    rail = [['\n' for _ in range(len(text))]
            for _ in range(key)]

    dir_down = False
    row, col = 0, 0

    for char in text:
        if row == 0 or row == key - 1:
            dir_down = not dir_down

        rail[row][col] = char
        col += 1

        row += 1 if dir_down else -1

    result = []
    for i in range(key):
        for j in range(len(text)):
            if rail[i][j] != '\n':
                result.append(rail[i][j])

    return "".join(result)


# =========================
# Rail Fence Decrypt
# =========================
def rail_fence_decrypt(cipher, key):
    rail = [['\n' for _ in range(len(cipher))]
            for _ in range(key)]

    dir_down = None
    row, col = 0, 0

    # Đánh dấu vị trí
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        rail[row][col] = '*'
        col += 1

        row += 1 if dir_down else -1

    # Điền cipher vào
    index = 0
    for i in range(key):
        for j in range(len(cipher)):
            if rail[i][j] == '*' and index < len(cipher):
                rail[i][j] = cipher[index]
                index += 1

    # Đọc zig-zag
    result = []
    row, col = 0, 0
    for i in range(len(cipher)):
        if row == 0:
            dir_down = True
        if row == key - 1:
            dir_down = False

        if rail[row][col] != '\n':
            result.append(rail[row][col])
            col += 1

        row += 1 if dir_down else -1

    return "".join(result)


# =========================
# UI Functions
# =========================
def encrypt_text():
    try:
        text = entry_text.get()
        key = int(entry_key.get())

        result = rail_fence_encrypt(text, key)
        result_var.set(result)

    except:
        messagebox.showerror("Lỗi", "Vui lòng nhập key hợp lệ!")


def decrypt_text():
    try:
        text = entry_text.get()
        key = int(entry_key.get())

        result = rail_fence_decrypt(text, key)
        result_var.set(result)

    except:
        messagebox.showerror("Lỗi", "Vui lòng nhập key hợp lệ!")


# =========================
# Tkinter UI
# =========================
root = tk.Tk()
root.title("Rail Fence Cipher")
root.geometry("500x300")

tk.Label(root, text="Nhập văn bản:", font=("Arial", 12)).pack(pady=5)
entry_text = tk.Entry(root, width=50, font=("Arial", 12))
entry_text.pack(pady=5)

tk.Label(root, text="Nhập số Rail (Key):", font=("Arial", 12)).pack(pady=5)
entry_key = tk.Entry(root, width=10, font=("Arial", 12))
entry_key.pack(pady=5)

tk.Button(root, text="Mã hóa", command=encrypt_text,
          width=15, font=("Arial", 12)).pack(pady=5)

tk.Button(root, text="Giải mã", command=decrypt_text,
          width=15, font=("Arial", 12)).pack(pady=5)

result_var = tk.StringVar()
tk.Label(root, text="Kết quả:", font=("Arial", 12)).pack(pady=5)
tk.Entry(root, textvariable=result_var,
         width=50, font=("Arial", 12)).pack(pady=5)

root.mainloop()