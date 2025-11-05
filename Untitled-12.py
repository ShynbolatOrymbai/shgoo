# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk

def caesar_cipher(text, k, mode='encrypt'):
    result = ''
    for char in text:
        if 'А' <= char <= 'Я':  # Заглавные буквы
            shift = k if mode == 'encrypt' else -k
            result += chr((ord(char) - ord('А') + shift) % 32 + ord('А'))
        elif 'а' <= char <= 'я':  # Строчные буквы
            shift = k if mode == 'encrypt' else -k
            result += chr((ord(char) - ord('а') + shift) % 32 + ord('а'))
        else:
            result += char
    return result

def process_text():
    text = input_text.get("1.0", tk.END).strip()
    if not text:
        return
    k = int(key_entry.get())

    # Сначала зашифруем
    encrypted = caesar_cipher(text, k, mode='encrypt')
    # Потом расшифруем обратно
    decrypted = caesar_cipher(encrypted, k, mode='decrypt')

    # Обновим вывод
    encrypted_text.delete("1.0", tk.END)
    encrypted_text.insert(tk.END, encrypted)

    decrypted_text.delete("1.0", tk.END)
    decrypted_text.insert(tk.END, decrypted)

# --- GUI ---
root = tk.Tk()
root.title("Шифр Цезаря (русский)")

frame = ttk.Frame(root, padding=10)
frame.pack(fill="both", expand=True)

# Ввод текста
ttk.Label(frame, text="Введите текст:").pack(anchor="w")
input_text = tk.Text(frame, height=3, width=60)
input_text.pack()

# Ключ
ttk.Label(frame, text="Ключ (k):").pack(anchor="w")
key_entry = ttk.Entry(frame)
key_entry.pack()
key_entry.insert(0, "4")

# Кнопка
ttk.Button(frame, text="Зашифровать и расшифровать", command=process_text).pack(pady=5)

# Вывод зашифрованного
ttk.Label(frame, text="Зашифрованный текст:").pack(anchor="w")
encrypted_text = tk.Text(frame, height=3, width=60)
encrypted_text.pack()

# Вывод расшифрованного
ttk.Label(frame, text="Расшифрованный текст:").pack(anchor="w")
decrypted_text = tk.Text(frame, height=3, width=60)
decrypted_text.pack()

root.mainloop()
