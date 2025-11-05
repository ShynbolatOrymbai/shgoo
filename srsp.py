import threading
import tkinter as tk
from tkinter import ttk, messagebox
from urllib.parse import urlparse, urljoin
import requests
from bs4 import BeautifulSoup

REQUEST_TIMEOUT = 10

class LinkCheckerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Проверка локальных ссылок")
        self.geometry("950x600")

        # Флаг для остановки
        self.stop_flag = False

        # --- Меню ---
        menu_bar = tk.Menu(self)
        self.config(menu=menu_bar)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        file_menu.add_command(label="Выход", command=self.destroy)
        menu_bar.add_cascade(label="Файл", menu=file_menu)

        help_menu = tk.Menu(menu_bar, tearoff=0)
        help_menu.add_command(label="О программе", command=lambda: messagebox.showinfo("О программе", "Проверка локальных ссылок v3.0"))
        menu_bar.add_cascade(label="Справка", menu=help_menu)

        self.create_widgets()

    def create_widgets(self):
        # --- Верхняя панель ---
        frm_top = ttk.LabelFrame(self, text="Параметры проверки")
        frm_top.pack(fill="x", padx=10, pady=10)

        ttk.Label(frm_top, text="URL документа:").pack(side="left", padx=5)
        self.url_var = tk.StringVar()
        self.entry_url = ttk.Entry(frm_top, textvariable=self.url_var, width=70)
        self.entry_url.pack(side="left", padx=5, pady=5)
        self.entry_url.insert(0, "http://example.com/index.html")

        self.btn_check = ttk.Button(frm_top, text="Проверить", command=self.on_check)
        self.btn_check.pack(side="left", padx=5)

        self.btn_stop = ttk.Button(frm_top, text="Остановить", command=self.on_stop, state="disabled")
        self.btn_stop.pack(side="left", padx=5)

        # --- Индикатор ---
        frm_progress = ttk.LabelFrame(self, text="Статус")
        frm_progress.pack(fill="x", padx=10, pady=5)
        self.progress_var = tk.StringVar(value="Готово")
        self.progress_bar = ttk.Progressbar(frm_progress, mode="indeterminate")
        self.progress_bar.pack(side="left", fill="x", expand=True, padx=5, pady=5)
        ttk.Label(frm_progress, textvariable=self.progress_var).pack(side="left", padx=5)

        # --- Таблица результатов ---
        frm_table = ttk.LabelFrame(self, text="Результаты")
        frm_table.pack(fill="both", expand=True, padx=10, pady=10)

        columns = ("link", "status", "size")
        self.tree = ttk.Treeview(frm_table, columns=columns, show="headings")
        self.tree.heading("link", text="Ссылка")
        self.tree.heading("status", text="Статус")
        self.tree.heading("size", text="Размер (байт)")
        self.tree.column("link", width=600, anchor="w")
        self.tree.column("status", width=150, anchor="center")
        self.tree.column("size", width=120, anchor="e")

        self.tree.tag_configure("odd", background="#f0f8ff")
        self.tree.tag_configure("even", background="#ffffff")

        vsb = ttk.Scrollbar(frm_table, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=vsb.set)
        vsb.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)

    def on_check(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showerror("Ошибка", "Введите URL документа.")
            return

        for i in self.tree.get_children():
            self.tree.delete(i)

        self.stop_flag = False
        self.btn_check.config(state="disabled")
        self.btn_stop.config(state="normal")
        self.progress_var.set("Запрос документа...")
        self.progress_bar.start(10)

        threading.Thread(target=self.run_check, args=(url,), daemon=True).start()

    def on_stop(self):
        self.stop_flag = True
        self.append_progress("Остановка проверки...")

    def run_check(self, url):
        try:
            parsed_root = urlparse(url)
            if not parsed_root.scheme or not parsed_root.netloc:
                raise ValueError("Некорректный URL. Пример: http://example.com/page.html")

            resp = requests.get(url, timeout=REQUEST_TIMEOUT)
            if not resp.ok:
                self.report_error(f"HTTP ошибка: {resp.status_code}")
                return

            soup = BeautifulSoup(resp.text, "html.parser")
            anchors = soup.find_all("a", href=True)

            local_links = set()
            for a in anchors:
                href = a.get("href").strip()
                if href.startswith(("mailto:", "javascript:", "#")):
                    continue
                full = urljoin(url, href)
                if urlparse(full).netloc == parsed_root.netloc:
                    local_links.add(full)

            if not local_links:
                self.append_progress("Локальные ссылки не найдены")
                return

            self.append_progress(f"Найдено {len(local_links)} ссылок")

            for idx, link in enumerate(local_links):
                if self.stop_flag:
                    self.append_progress("Проверка остановлена пользователем.")
                    break
                status, size = self.check_link(link)
                tag = "even" if idx % 2 == 0 else "odd"
                self.tree_insert_safe(link, status, size, tag)

            if not self.stop_flag:
                self.append_progress("Проверка завершена.")
        except Exception as ex:
            self.report_error(str(ex))
        finally:
            self.after(0, lambda: self.btn_check.config(state="normal"))
            self.after(0, lambda: self.btn_stop.config(state="disabled"))
            self.after(0, self.progress_bar.stop)

    def check_link(self, link):
        try:
            r = requests.head(link, allow_redirects=True, timeout=REQUEST_TIMEOUT)
            if r.status_code == 404:
                return "Not Found (404)", "—"
            if not r.ok:
                return f"HTTP {r.status_code}", "—"
            size = r.headers.get("Content-Length", "—")
            return f"OK ({r.status_code})", size
        except Exception as e:
            return f"Ошибка: {e}", "—"

    def tree_insert_safe(self, link, status, size, tag):
        self.after(0, lambda: self.tree.insert("", "end", values=(link, status, size), tags=(tag,)))

    def append_progress(self, text):
        self.after(0, lambda: self.progress_var.set(text))

    def report_error(self, text):
        self.after(0, lambda: messagebox.showerror("Ошибка", text))

if __name__ == "__main__":
    app = LinkCheckerApp()
    app.mainloop()
