"""
main.py
Точка входу програми.
Запускає GUI-застосунок методу половинного ділення.

Структура модулів:
    main.py      — точка входу
    equation.py  — функція f(x) та EQUATION_STR
    bisection.py — алгоритм методу (bisection, BisectionResult)
    plotter.py   — побудова графіку (build_canvas)
    gui.py       — головне вікно (MainWindow)
"""
from gui import MainWindow
def main():
    app = MainWindow()
    app.mainloop()
if __name__ == "__main__":
    main()
