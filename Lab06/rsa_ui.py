import tkinter as tk
from tkinter import messagebox
from math import gcd


# =========================
# RSA Functions
# =========================
def mod_inverse(e, phi):
    for d in range(2, phi):
        if (d * e) % phi == 1:
            return d
    return None


def generate_keys(p, q, e):
    n = p * q
    phi = (p - 1) * (q - 1)

    if gcd(e, phi) != 1:
        raise ValueError("e phải nguyên tố cùng nhau với phi(n)")

    d = mod_inverse(e, phi)

    return (e, n), (d, n)


def encrypt(message, public_key):
    e, n = public_key
    cipher = [pow(ord(char), e, n) for char in message]
    return " ".join(map(str, cipher))


def decrypt(cipher_text, private_key):
    d, n = private_key
    cipher_numbers = list(map(int, cipher_text.split()))
    plain = ''.join([chr(pow(num, d, n)) for num in cipher_numbers])
    return plain


# =========================
# UI Functions
# =========================
public_key = None
private_key = None


def create_keys():
    global public_key, private_key
    try:
        p = int(entry_p.get())
        q = int(entry_q.get())
        e = int(entry_e.get())

        public_key, private_key = generate_keys(p, q, e)

        public_var.set(f"Public Key: {public_key}")
        private_var.set(f"Private Key: {private_key}")

    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))


def encrypt_text():
    try:
        if not public_key:
            messagebox.showwarning("Cảnh báo", "Hãy tạo khóa trước!")
            return

        text = entry_text.get()
        result = encrypt(text, public_key)
        result_var.set(result)

    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))


def decrypt_text():
    try:
        if not private_key:
            messagebox.showwarning("Cảnh báo", "Hãy tạo khóa trước!")
            return

        text = entry_text.get()
        result = decrypt(text, private_key)
        result_var.set(result)

    except Exception as ex:
        messagebox.showerror("Lỗi", str(ex))


# =========================
# Tkinter UI
# =========================
root = tk.Tk()
root.title("RSA Cipher UI")
root.geometry("600x500")

tk.Label(root, text="Nhập p:", font=("Arial", 12)).pack()
entry_p = tk.Entry(root, width=20)
entry_p.pack(pady=5)

tk.Label(root, text="Nhập q:", font=("Arial", 12)).pack()
entry_q = tk.Entry(root, width=20)
entry_q.pack(pady=5)

tk.Label(root, text="Nhập e:", font=("Arial", 12)).pack()
entry_e = tk.Entry(root, width=20)
entry_e.pack(pady=5)

tk.Button(root, text="Tạo khóa", command=create_keys,
          width=20).pack(pady=10)

public_var = tk.StringVar()
private_var = tk.StringVar()

tk.Label(root, textvariable=public_var).pack()
tk.Label(root, textvariable=private_var).pack()

tk.Label(root, text="Nhập văn bản / cipher:", font=("Arial", 12)).pack(pady=10)
entry_text = tk.Entry(root, width=60)
entry_text.pack(pady=5)

tk.Button(root, text="Mã hóa", command=encrypt_text,
          width=20).pack(pady=5)

tk.Button(root, text="Giải mã", command=decrypt_text,
          width=20).pack(pady=5)

result_var = tk.StringVar()
tk.Label(root, text="Kết quả:", font=("Arial", 12)).pack(pady=10)
tk.Entry(root, textvariable=result_var, width=70).pack()

root.mainloop()