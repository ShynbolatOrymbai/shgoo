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

# ---- Данные 8 вариантов ----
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
    },
    3: {
        "p": 31,
        "q": 67,
        "message": "КТС19П",
        "e": 19
    },
    4: {
        "p": 37,
        "q": 71,
        "message": "МГТ20П",
        "e": 23
    },
    5: {
        "p": 41,
        "q": 61,
        "message": "РНГ21П",
        "e": 29
    },
    6: {
        "p": 43,
        "q": 59,
        "message": "СПБ22П",
        "e": 31
    },
    7: {
        "p": 47,
        "q": 53,
        "message": "ТВР23П",
        "e": 37
    },
    8: {
        "p": 17,
        "q": 89,
        "message": "УФМ24П",
        "e": 13
    }
}

# ---- Глобальные переменные для текущих ключей ----
current_variant = 1
current_n = 0
current_phi = 0
current_e = 0
current_d = 0
current_p = 0
current_q = 0

def update_keys(variant_num):
    """Обновляет ключи для выбранного варианта"""
    global current_n, current_phi, current_e, current_d, current_p, current_q
    
    variant = variants[variant_num]
    current_p = variant["p"]
    current_q = variant["q"]
    current_e = variant["e"]
    
    current_n = current_p * current_q
    current_phi = (current_p - 1) * (current_q - 1)
    current_d = mod_inverse(current_e, current_phi)
    
    # Обновляем отображение ключей
    label_variant_info.config(text=f"Вариант {variant_num}: p={current_p}, q={current_q}, e={current_e}")
    label_public_key.config(text=f"Открытый ключ: (e={current_e}, n={current_n})")
    label_private_key.config(text=f"Закрытый ключ: (d={current_d}, n={current_n})")
    label_calc_info.config(text=f"n = {current_p} × {current_q} = {current_n}, φ(n) = ({current_p}-1)×({current_q}-1) = {current_phi}")
    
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
    if not msg:
        messagebox.showwarning("Предупреждение", "Введите сообщение для шифрования!")
        return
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
        n = data['p'] * data['q']
        phi = (data['p'] - 1) * (data['q'] - 1)
        info_text += f"Вариант {num}:\n"
        info_text += f"  p = {data['p']}, q = {data['q']}\n"
        info_text += f"  n = {n}, φ(n) = {phi}\n"
        info_text += f"  e = {data['e']}\n"
        info_text += f"  Сообщение: {data['message']}\n\n"
    
    messagebox.showinfo("Информация о вариантах", info_text)

def show_alphabet_info():
    """Показывает информацию об алфавите"""
    alphabet_info = "Используемый алфавит:\n\n"
    for i, char in enumerate(alphabet):
        alphabet_info += f"{i:2d}: '{char}'"
        if (i + 1) % 8 == 0:
            alphabet_info += "\n"
        else:
            alphabet_info += "   "
    
    alphabet_info += f"\n\nВсего символов: {len(alphabet)}"
    messagebox.showinfo("Алфавит", alphabet_info)

def save_results():
    """Сохраняет результаты в файл"""
    try:
        with open("rsa_results.txt", "w", encoding="utf-8") as f:
            f.write(f"Результаты RSA шифрования (Вариант {current_variant})\n")
            f.write("=" * 50 + "\n")
            f.write(f"Параметры:\n")
            f.write(f"  p = {current_p}, q = {current_q}\n")
            f.write(f"  n = {current_n}, φ(n) = {current_phi}\n")
            f.write(f"  e = {current_e}, d = {current_d}\n")
            f.write(f"  Открытый ключ: ({current_e}, {current_n})\n")
            f.write(f"  Закрытый ключ: ({current_d}, {current_n})\n\n")
            
            original_msg = entry_message.get()
            f.write(f"Исходное сообщение: {original_msg}\n")
            
            cipher_text = text_encrypted.get(1.0, tk.END).strip()
            if cipher_text:
                f.write(f"Зашифрованное сообщение: {cipher_text}\n")
            
            decrypted_text = text_decrypted.get(1.0, tk.END).strip()
            if decrypted_text:
                f.write(f"Расшифрованное сообщение: {decrypted_text}\n")
        
        messagebox.showinfo("Сохранено", "Результаты сохранены в файл 'rsa_results.txt'")
    except Exception as ex:
        messagebox.showerror("Ошибка", f"Ошибка при сохранении: {str(ex)}")

# ---- Создание GUI ----
root = tk.Tk()
root.title("RSA Шифрование/Дешифрование - 8 вариантов")
root.geometry("750x700")

# Заголовок
tk.Label(root, text="RSA Шифровальная система", font=("Arial", 14, "bold")).pack(pady=10)

# Фрейм для выбора варианта
frame_variant = tk.Frame(root)
frame_variant.pack(pady=10, fill=tk.X, padx=20)

tk.Label(frame_variant, text="Выберите вариант:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
combo_variant = ttk.Combobox(frame_variant, 
                            values=[
                                "1 - p=19, q=73", 
                                "2 - p=29, q=73",
                                "3 - p=31, q=67", 
                                "4 - p=37, q=71",
                                "5 - p=41, q=61", 
                                "6 - p=43, q=59",
                                "7 - p=47, q=53", 
                                "8 - p=17, q=89"
                            ], 
                            state="readonly", font=("Arial", 11), width=20)
combo_variant.pack(side=tk.LEFT, padx=5)
combo_variant.set("1 - p=19, q=73")
combo_variant.bind("<<ComboboxSelected>>", on_variant_change)

# Кнопки информации
btn_info_variants = tk.Button(frame_variant, text="ℹ️ Варианты", command=show_variant_info, 
                             font=("Arial", 10), width=12)
btn_info_variants.pack(side=tk.LEFT, padx=5)

btn_info_alphabet = tk.Button(frame_variant, text="🔤 Алфавит", command=show_alphabet_info, 
                             font=("Arial", 10), width=12)
btn_info_alphabet.pack(side=tk.LEFT, padx=5)

# Информация о варианте
label_variant_info = tk.Label(root, text="", font=("Arial", 11, "bold"), fg="blue")
label_variant_info.pack(pady=5)

label_calc_info = tk.Label(root, text="", font=("Arial", 10), fg="darkgreen")
label_calc_info.pack(pady=2)

# Фрейм для отображения ключей
frame_keys = tk.Frame(root)
frame_keys.pack(pady=10, fill=tk.X, padx=20)

label_public_key = tk.Label(frame_keys, text="", font=("Arial", 11))
label_public_key.pack()

label_private_key = tk.Label(frame_keys, text="", font=("Arial", 11))
label_private_key.pack()

# Фрейм для ввода сообщения
frame_input = tk.Frame(root)
frame_input.pack(pady=10, fill=tk.X, padx=20)

tk.Label(frame_input, text="Сообщение для шифрования:", font=("Arial", 11)).pack(anchor=tk.W)
entry_message = tk.Entry(frame_input, width=60, font=("Arial", 12))
entry_message.pack(pady=5, fill=tk.X)

# Фрейм для кнопок
frame_buttons = tk.Frame(root)
frame_buttons.pack(pady=15)

btn_encrypt = tk.Button(frame_buttons, text="🔒 Зашифровать", command=encrypt_message, 
                       bg="lightblue", font=("Arial", 11), width=15)
btn_encrypt.pack(side=tk.LEFT, padx=10)

btn_decrypt = tk.Button(frame_buttons, text="🔓 Расшифровать", command=decrypt_message, 
                       bg="lightgreen", font=("Arial", 11), width=15)
btn_decrypt.pack(side=tk.LEFT, padx=10)

btn_save = tk.Button(frame_buttons, text="💾 Сохранить", command=save_results, 
                    bg="lightyellow", font=("Arial", 11), width=15)
btn_save.pack(side=tk.LEFT, padx=10)

# Фрейм для зашифрованного текста
frame_encrypted = tk.Frame(root)
frame_encrypted.pack(pady=10, fill=tk.BOTH, expand=True, padx=20)

tk.Label(frame_encrypted, text="Зашифрованное сообщение (числа):", font=("Arial", 11)).pack(anchor=tk.W)
text_encrypted = tk.Text(frame_encrypted, height=4, width=80, font=("Courier New", 10))
text_encrypted.pack(pady=5, fill=tk.BOTH, expand=True)

# Фрейм для расшифрованного текста
frame_decrypted = tk.Frame(root)
frame_decrypted.pack(pady=10, fill=tk.BOTH, expand=True, padx=20)

tk.Label(frame_decrypted, text="Расшифрованное сообщение:", font=("Arial", 11)).pack(anchor=tk.W)
text_decrypted = tk.Text(frame_decrypted, height=3, width=80, font=("Arial", 12))
text_decrypted.pack(pady=5, fill=tk.BOTH, expand=True)

# Фрейм для алфавита
frame_alphabet = tk.Frame(root)
frame_alphabet.pack(pady=5, fill=tk.X, padx=20)

tk.Label(frame_alphabet, text=f"Используемый алфавит ({len(alphabet)} символов): {alphabet}", 
         font=("Arial", 9), fg="gray", justify=tk.LEFT).pack()

# ---- Инициализация ----
update_keys(1)  # Инициализируем первый вариант

# Запуск GUI
root.mainloop()