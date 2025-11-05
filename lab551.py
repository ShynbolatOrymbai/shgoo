import math
import sys
import io
import tkinter as tk
from tkinter import ttk, messagebox

# --- Исправляем вывод в UTF-8 для консоли ---
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Проверка взаимной простоты (НОД == 1)
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Поиск обратного числа (d) методом расширенного алгоритма Евклида
def mod_inverse(e, phi):
    def egcd(a, b):
        if a == 0:
            return b, 0, 1
        g, y, x = egcd(b % a, a)
        return g, x - (b // a) * y, y
    g, x, _ = egcd(e, phi)
    if g != 1:
        raise Exception('Обратного числа не существует')
    return x % phi

# Шифрование
def encrypt(message, e, n, alphabet):
    encrypted = []
    for char in message.upper():  # Приводим к верхнему регистру
        if char not in alphabet:
            raise Exception(f"Символ '{char}' отсутствует в алфавите!")
        m = alphabet.index(char)   # индекс символа в алфавите
        c = pow(m, e, n)           # (m^e) mod n
        encrypted.append(c)
    return encrypted

# Дешифрование
def decrypt(cipher, d, n, alphabet):
    decrypted = ""
    for c in cipher:
        m = pow(c, d, n)          # (c^d) mod n
        decrypted += alphabet[m]
    return decrypted

# ---- Алфавит ----
alphabet = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ 0123456789"

# ---- Данные вариантов ----
variants = {
    1: {
        "p": 19,
        "q": 73,
        "message": "ВТБ17П",
        "e": 17
    },
    2: {
        "p": 29,
        "q": 73,
        "message": "ДКБ18П",
        "e": 17
    }
}

# ---- Глобальные переменные для текущих ключей ----
current_variant = 1
current_n = 0
current_phi = 0
current_e = 0
current_d = 0

def update_keys(variant_num):
    """Обновляет ключи для выбранного варианта"""
    global current_n, current_phi, current_e, current_d
    
    variant = variants[variant_num]
    p = variant["p"]
    q = variant["q"]
    current_e = variant["e"]
    
    current_n = p * q
    current_phi = (p - 1) * (q - 1)
    current_d = mod_inverse(current_e, current_phi)
    
    # Обновляем отображение ключей
    label_public_key.config(text=f"Открытый ключ: (e={current_e}, n={current_n})")
    label_private_key.config(text=f"Закрытый ключ: (d={current_d}, n={current_n})")
    
    # Обновляем поле сообщения
    entry_message.delete(0, tk.END)
    entry_message.insert(0, variant["message"])
    
    # Очищаем поля результатов
    text_encrypted.delete(1.0, tk.END)
    text_decrypted.delete(1.0, tk.END)

def on_variant_change(event):
    """Обработчик изменения выбранного варианта"""
    global current_variant
    selected = combo_variant.get()
    variant_num = int(selected.split()[0])
    current_variant = variant_num
    update_keys(variant_num)

def encrypt_message():
    msg = entry_message.get()
    try:
        encrypted = encrypt(msg, current_e, current_n, alphabet)
        text_encrypted.delete(1.0, tk.END)
        text_encrypted.insert(tk.END, " ".join(map(str, encrypted)))
        # Сохраняем в файл
        with open("cipher.txt", "w", encoding="utf-8") as f:
            f.write(" ".join(map(str, encrypted)))
        messagebox.showinfo("Готово", "Сообщение зашифровано и сохранено в cipher.txt")
    except Exception as ex:
        messagebox.showerror("Ошибка", str(ex))

def decrypt_message():
    try:
        cipher_text = text_encrypted.get(1.0, tk.END).strip().split()
        if not cipher_text:
            messagebox.showwarning("Предупреждение", "Нет данных для расшифровки!")
            return
        cipher_numbers = list(map(int, cipher_text))
        decrypted = decrypt(cipher_numbers, current_d, current_n, alphabet)
        text_decrypted.delete(1.0, tk.END)
        text_decrypted.insert(tk.END, decrypted)
    except Exception as ex:
        messagebox.showerror("Ошибка", str(ex))

def show_variant_info():
    """Показывает информацию о вариантах"""
    info_text = "Доступные варианты:\n\n"
    for num, data in variants.items():
        info_text += f"Вариант {num}:\n"
        info_text += f"  p = {data['p']}, q = {data['q']}\n"
        info_text += f"  Сообщение: {data['message']}\n"
        info_text += f"  e = {data['e']}\n\n"
    
    messagebox.showinfo("Информация о вариантах", info_text)

# ---- Создание GUI ----
root = tk.Tk()
root.title("RSA Шифрование/Дешифрование - Выбор варианта")
root.geometry("700x600")

# Фрейм для выбора варианта
frame_variant = tk.Frame(root)
frame_variant.pack(pady=10)

tk.Label(frame_variant, text="Выберите вариант:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
combo_variant = ttk.Combobox(frame_variant, values=["1 - p=19, q=73", "2 - p=29, q=73"], 
                            state="readonly", font=("Arial", 11), width=20)
combo_variant.pack(side=tk.LEFT, padx=5)
combo_variant.set("1 - p=19, q=73")
combo_variant.bind("<<ComboboxSelected>>", on_variant_change)

# Кнопка информации о вариантах
btn_info = tk.Button(frame_variant, text="ℹ️", command=show_variant_info, 
                    font=("Arial", 10), width=3)
btn_info.pack(side=tk.LEFT, padx=5)

# Фрейм для отображения ключей
frame_keys = tk.Frame(root)
frame_keys.pack(pady=10)

label_public_key = tk.Label(frame_keys, text="", font=("Arial", 11))
label_public_key.pack()

label_private_key = tk.Label(frame_keys, text="", font=("Arial", 11))
label_private_key.pack()

# Фрейм для ввода сообщения
frame_input = tk.Frame(root)
frame_input.pack(pady=10)

tk.Label(frame_input, text="Сообщение для шифрования:", font=("Arial", 11)).pack()
entry_message = tk.Entry(frame_input, width=50, font=("Arial", 12))
entry_message.pack(pady=5)

# Фрейм для кнопок
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=10)

btn_encrypt = tk.Button(frame_buttons, text="Зашифровать", command=encrypt_message, 
                       bg="lightblue", font=("Arial", 11), width=15)
btn_encrypt.pack(side=tk.LEFT, padx=10)

btn_decrypt = tk.Button(frame_buttons, text="Расшифровать", command=decrypt_message, 
                       bg="lightgreen", font=("Arial", 11), width=15)
btn_decrypt.pack(side=tk.LEFT, padx=10)

# Фрейм для зашифрованного текста
frame_encrypted = tk.Frame(root)
frame_encrypted.pack(pady=10, fill=tk.BOTH, expand=True)

tk.Label(frame_encrypted, text="Зашифрованное сообщение:", font=("Arial", 11)).pack(anchor=tk.W)
text_encrypted = tk.Text(frame_encrypted, height=5, width=80, font=("Arial", 10))
text_encrypted.pack(pady=5, fill=tk.BOTH, expand=True)

# Фрейм для расшифрованного текста
frame_decrypted = tk.Frame(root)
frame_decrypted.pack(pady=10, fill=tk.BOTH, expand=True)

tk.Label(frame_decrypted, text="Расшифрованное сообщение:", font=("Arial", 11)).pack(anchor=tk.W)
text_decrypted = tk.Text(frame_decrypted, height=3, width=80, font=("Arial", 12))
text_decrypted.pack(pady=5, fill=tk.BOTH, expand=True)

# Фрейм для алфавита
frame_alphabet = tk.Frame(root)
frame_alphabet.pack(pady=5)

tk.Label(frame_alphabet, text=f"Используемый алфавит: {alphabet}", 
         font=("Arial", 9), fg="gray").pack()

# ---- Инициализация ----
update_keys(1)  # Инициализируем первый вариант

# Запуск GUI
root.mainloop()