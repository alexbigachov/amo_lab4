"""
bisection.py
Реалізація методу половинного ділення (бісекції).
"""
from dataclasses import dataclass
from typing import List
from equation import f

@dataclass
class IterationRow:
    """Один рядок таблиці ітерацій."""
    n:    int
    a:    float
    b:    float
    c:    float       # c = (a + b) / 2
    fa:   float       # f(a)
    fc:   float       # f(c)
    diff: float       # |b - a|


@dataclass
class BisectionResult:
    """Результат роботи методу."""
    root:  float
    f_root: float
    iterations: int
    table: List[IterationRow]


def bisection(a: float, b: float, eps: float,
              max_iter: int = 200) -> BisectionResult:
    """
    Знаходить корінь f(x)=0 на відрізку [a, b] методом половинного ділення.

    Параметри
    ---------
    a, b     : межі відрізку (a < b)
    eps      : точність (умова зупинки: |b - a| < eps)
    max_iter : максимальна кількість ітерацій (захист від зависання)

    Повертає
    --------
    BisectionResult з коренем, значенням f(root), кількістю ітерацій
    та повною таблицею кроків.

    Виключення
    ----------
    ValueError — якщо f(a)·f(b) > 0 (зміна знаку відсутня)
    """
    if a >= b:
        raise ValueError(f"Необхідно a < b, отримано a={a}, b={b}.")
    if eps <= 0:
        raise ValueError(f"Точність ε має бути > 0, отримано ε={eps}.")
    if f(a) * f(b) > 0:
        raise ValueError(
            f"f(a)·f(b) > 0 — функція не змінює знак на [{a}, {b}]. "
            "Оберіть інший відрізок."
        )

    table: List[IterationRow] = []
    n = 0

    while (b - a) > eps and n < max_iter:
        c = (a + b) / 2.0
        fa, fc = f(a), f(c)
        table.append(IterationRow(n=n + 1, a=a, b=b, c=c,
                                  fa=fa, fc=fc, diff=b - a))
        if fa * fc < 0:
            b = c
        else:
            a = c
        n += 1

    root = (a + b) / 2.0
    table.append(IterationRow(n=n + 1, a=a, b=b, c=root,
                              fa=f(a), fc=f(root), diff=b - a))

    return BisectionResult(
        root=root,
        f_root=f(root),
        iterations=n + 1,
        table=table,
    )
