import tkinter as tk
from tkinter import messagebox, scrolledtext
from urllib.parse import urlparse, urljoin
import requests
from bs4 import BeautifulSoup


def check_links():
    url = entry.get().strip()
    
    if not url:
        messagebox.showerror("Ошибка", "Введите URL!")
        return

    # Проверка формата URL
    parsed = urlparse(url)
    if not parsed.scheme or not parsed.netloc:
        messagebox.showerror("Ошибка", "Некорректный URL!")
        return

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Ошибка HTTP", f"Не удалось загрузить страницу:\n{e}")
        return

    # Парсим HTML
    soup = BeautifulSoup(response.text, "html.parser")
    links = [a.get("href") for a in soup.find_all("a", href=True)]

    base_url = f"{parsed.scheme}://{parsed.netloc}"
    results_box.delete(1.0, tk.END)

    if not links:
        results_box.insert(tk.END, "Ссылок не найдено.\n")
        return

    for link in links:
        # Преобразуем относительные ссылки в абсолютные
        full_link = urljoin(base_url, link)
        link_parsed = urlparse(full_link)

        # Проверяем только локальные ссылки (тот же домен)
        if link_parsed.netloc == parsed.netloc:
            try:
                head = requests.head(full_link, timeout=5)
                if head.status_code == 200:
                    size = head.headers.get("Content-Length", "Неизвестно")
                    results_box.insert(tk.END, f"{full_link} — OK, размер: {size} байт\n")
                else:
                    results_box.insert(tk.END, f"{full_link} — Ошибка {head.status_code}\n")
            except requests.exceptions.RequestException:
                results_box.insert(tk.END, f"{full_link} — Документ не найден\n")


# --- Интерфейс ---
root = tk.Tk()
root.title("Проверка локальных ссылок")
root.geometry("700x500")

frame = tk.Frame(root)
frame.pack(pady=10)

label = tk.Label(frame, text="Введите URL:")
label.pack(side=tk.LEFT)

entry = tk.Entry(frame, width=50)
entry.pack(side=tk.LEFT, padx=5)

btn = tk.Button(frame, text="Проверить", command=check_links)
btn.pack(side=tk.LEFT)

results_box = scrolledtext.ScrolledText(root, width=80, height=25)
results_box.pack(pady=10)

root.mainloop()

