import math
import sys
import io

# --- Исправляем вывод в UTF-8 ---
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
    for char in message:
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

# ---- Основная часть программы ----
if __name__ == "__main__":
    # Алфавит: 33 русские буквы, пробел и цифры 0-9 (всего 44 символа)
    alphabet = "АБВГДЕЖЗИЙКЛМНОПРСТУФХЦЧШЩЪЫЬЭЮЯ 0123456789"

    # ДАНО по варианту (вариант 1 из таблицы)
    p = 19
    q = 73
    n = p * q
    phi = (p - 1) * (q - 1)

    # Выбираем e — наибольшее простое число меньше p
    e = 17   # меньше 19 и простое

    # Проверка взаимной простоты
    if gcd(e, phi) != 1:
        raise Exception("e и phi не взаимно просты!")

    # Находим d
    d = mod_inverse(e, phi)

    print(f"Открытый ключ: (e={e}, n={n})")
    print(f"Закрытый ключ: (d={d}, n={n})")

    # Сообщение по варианту
    message = "ВТБ17П"

    print("Исходное сообщение:", message)

    # Шифрование
    encrypted = encrypt(message, e, n, alphabet)
    print("Зашифрованное сообщение:", encrypted)

    # Сохраняем в файл
    with open("cipher.txt", "w", encoding="utf-8") as f:
        f.write(" ".join(map(str, encrypted)))

    # Дешифрование
    decrypted = decrypt(encrypted, d, n, alphabet)
    print("Расшифрованное сообщение:", decrypted)
