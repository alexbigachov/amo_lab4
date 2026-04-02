"""
equation.py
Визначення функції лівої частини рівняння та її похідної.
Рівняння: x^3 - x + 1 = 0  (Варіант 1)
"""
def f(x: float) -> float:
    """Ліва частина рівняння: f(x) = x^3 - x + 1"""
    return x**3 - x + 1
def df(x: float) -> float:
    """Похідна: f'(x) = 3x^2 - 1"""
    return 3 * x**2 - 1
EQUATION_STR = "x³ − x + 1 = 0"
ZERO_LINE_STR = "0"