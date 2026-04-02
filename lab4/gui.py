"""
gui.py
Головне вікно програми (Tkinter).
Відповідає лише за інтерфейс — обчислення делегує модулю bisection,
графік — модулю plotter.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from equation import EQUATION_STR
from bisection import bisection, BisectionResult
from plotter import build_canvas

# ── кольори ──
BG       = "#F8F8F6"
GREEN    = "#1D9E75"
BLUE     = "#3B8BD4"
BTN_BG   = "#E8E8E4"
# ── шрифти ──
FONT_SANS  = ("Arial", 10)
FONT_MONO  = ("Courier New", 10)
FONT_BOLD  = ("Arial", 10, "bold")
FONT_TITLE = ("Courier New", 13, "bold")
FONT_BIG   = ("Courier New", 14, "bold")
FONT_SMALL = ("Arial", 9)

class MainWindow(tk.Tk):
    """Головне вікно застосунку."""

    def __init__(self):
        super().__init__()
        self.title("Метод половинного ділення  |  " + EQUATION_STR)
        self.resizable(True, True)
        self.configure(bg=BG)

        self._build_params_panel()
        self._build_metrics_panel()
        self._build_graph_panel()
        self._build_table_panel()

    # Побудова секцій

    def _build_params_panel(self):
        """Панель вводу параметрів і кнопки."""
        frame = tk.Frame(self, bg=BG)
        frame.pack(fill="x", padx=12, pady=(10, 4))

        tk.Label(frame, text=f"f(x) = {EQUATION_STR}",
                 font=FONT_TITLE, bg=BG).grid(
            row=0, column=0, columnspan=8, sticky="w", pady=(0, 8))

        # поля вводу
        fields = [
            ("Ліва межа  a:", "a_var",   "-2.0"),
            ("Права межа b:", "b_var",   "-1.0"),
            ("Точність   ε:", "eps_var", "0.0001"),
        ]
        for col, (label, attr, default) in enumerate(fields):
            tk.Label(frame, text=label, bg=BG,
                     font=FONT_SANS).grid(row=1, column=col * 2, sticky="e")
            var = tk.StringVar(value=default)
            setattr(self, attr, var)
            tk.Entry(frame, textvariable=var, width=10,
                     font=FONT_MONO).grid(row=1, column=col * 2 + 1,
                                          padx=(4, 14))

        # кнопки, статус
        btn_row = tk.Frame(frame, bg=BG)
        btn_row.grid(row=2, column=0, columnspan=8, pady=(8, 0), sticky="w")

        tk.Button(btn_row, text="▶  Обчислити", command=self._on_solve,
                  bg=GREEN, fg="white", relief="flat",
                  font=FONT_BOLD, padx=14, pady=5).pack(side="left", padx=(0, 8))

        tk.Button(btn_row, text="Скинути", command=self._on_reset,
                  relief="flat", bg=BTN_BG,
                  font=FONT_SANS, padx=14, pady=5).pack(side="left")

        self.status_var = tk.StringVar()
        tk.Label(btn_row, textvariable=self.status_var,
                 bg=BG, fg="#888", font=FONT_SMALL).pack(
                     side="left", padx=16)

    def _build_metrics_panel(self):
        """Три картки з ключовими результатами."""
        frame = tk.Frame(self, bg=BG)
        frame.pack(fill="x", padx=12, pady=2)

        self.metric_root = self._metric_card(frame, "Корінь  x*")
        self.metric_fx   = self._metric_card(frame, "f(x*)")
        self.metric_iter = self._metric_card(frame, "Ітерацій")

    def _build_graph_panel(self):
        """Вбудований matplotlib-графік."""
        frame = tk.Frame(self, bg=BG)
        frame.pack(fill="both", padx=12, pady=4)

        self._canvas_widget, self._redraw = build_canvas(frame)
        self._canvas_widget.get_tk_widget().pack(fill="both")

    def _build_table_panel(self):
        """Таблиця ітерацій (ttk.Treeview)."""
        frame = tk.LabelFrame(self, text="  Таблиця ітерацій  ",
                               bg=BG, font=FONT_SMALL)
        frame.pack(fill="both", expand=True, padx=12, pady=(4, 12))

        cols = ("n", "a", "b", "c = (a+b)/2", "f(a)", "f(c)", "|b−a|")
        widths = (40, 110, 110, 120, 110, 110, 100)

        self.tree = ttk.Treeview(frame, columns=cols,
                                  show="headings", height=8)
        for col, w in zip(cols, widths):
            anchor = "center" if col == "n" else "e"
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor=anchor)

        scrollbar = ttk.Scrollbar(frame, orient="vertical",
                                   command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        style = ttk.Style()
        style.configure("Treeview",
                        font=("Courier New", 9),
                        rowheight=20,
                        background="#FFFFFF",
                        fieldbackground="#FFFFFF")
        style.configure("Treeview.Heading", font=("Arial", 9, "bold"))
        self.tree.tag_configure("last",
                                foreground=GREEN,
                                font=("Courier New", 9, "bold"))

    # Обробники подій

    def _on_solve(self):
        """Зчитує параметри, запускає bisection, оновлює інтерфейс."""
        try:
            a   = float(self.a_var.get())
            b   = float(self.b_var.get())
            eps = float(self.eps_var.get())
        except ValueError:
            messagebox.showerror("Помилка вводу",
                                 "Введіть коректні числові значення.")
            return

        try:
            result: BisectionResult = bisection(a, b, eps)
        except ValueError as exc:
            messagebox.showerror("Помилка", str(exc))
            return

        self._update_metrics(result)
        self._update_table(result)
        self._redraw(root_x=result.root)
        self.status_var.set(f"Збіжність за {result.iterations} ітерацій")

    def _on_reset(self):
        """Повертає форму і графік до початкового стану."""
        self.a_var.set("-2.0")
        self.b_var.set("-1.0")
        self.eps_var.set("0.0001")
        self.status_var.set("")

        self.metric_root.config(text="—", fg="black")
        self.metric_fx.config(  text="—")
        self.metric_iter.config(text="—")

        for row in self.tree.get_children():
            self.tree.delete(row)

        self._redraw(root_x=None)

    # Допоміжні методи оновлення UI
    def _update_metrics(self, result: BisectionResult):
        self.metric_root.config(text=f"{result.root:.7f}", fg=GREEN)
        self.metric_fx.config(  text=f"{result.f_root:.2e}")
        self.metric_iter.config(text=str(result.iterations))

    def _update_table(self, result: BisectionResult):
        for row in self.tree.get_children():
            self.tree.delete(row)

        last = len(result.table) - 1
        for i, r in enumerate(result.table):
            tag = ("last",) if i == last else ()
            self.tree.insert("", "end", values=(
                r.n,
                f"{r.a:.7f}",
                f"{r.b:.7f}",
                f"{r.c:.7f}",
                f"{r.fa:.7f}",
                f"{r.fc:.7f}",
                f"{r.diff:.2e}",
            ), tags=tag)

        self.tree.yview_moveto(1.0)

    # Фабрика карток-метрик
    @staticmethod
    def _metric_card(parent, label: str) -> tk.Label:
        """Повертає Label зі значенням всередині сірої картки."""
        card = tk.Frame(parent, bg="#EFEFEA", relief="flat")
        card.pack(side="left", padx=(0, 8), pady=4, ipadx=16, ipady=6)

        tk.Label(card, text=label, bg="#EFEFEA",
                 font=("Arial", 9), fg="#888").pack()
        value = tk.Label(card, text="—", bg="#EFEFEA", font=FONT_BIG)
        value.pack()
        return value