"""
plotter.py
Побудова графіку функції f(x) з позначеним коренем.
Повертає віджет FigureCanvasTkAgg для вбудовування у Tkinter-вікно.
"""
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from equation import f, EQUATION_STR, ZERO_LINE_STR

_X_MIN = -2.5
_X_MAX =  1.5
_POINTS = 600

def build_canvas(parent) -> tuple[FigureCanvasTkAgg, callable]:
    """
    Створює та повертає (canvas, redraw_func).

    canvas      — FigureCanvasTkAgg, готовий до pack/grid
    redraw_func — виклик redraw_func(root_x=None) оновлює графік;
                  root_x=None малює тільки криву без кореня.
    """
    fig = Figure(figsize=(7, 3.2), dpi=96, facecolor="#F8F8F6")
    ax  = fig.add_subplot(111)
    canvas = FigureCanvasTkAgg(fig, master=parent)
    xs = np.linspace(_X_MIN, _X_MAX, _POINTS)
    ys = [f(x) for x in xs]
    def redraw(root_x=None):
        ax.clear()
        ax.set_facecolor("#F8F8F6")
        fig.set_facecolor("#F8F8F6")

        # осі
        ax.axhline(0, color="#BBBBBB", linewidth=0.8, zorder=1)
        ax.axvline(0, color="#BBBBBB", linewidth=0.8, zorder=1)

        # крива
        ax.plot(xs, ys, color="#3B8BD4", linewidth=2.0,
                label=f"f(x) = {EQUATION_STR.split('=')[0].strip()}",
                zorder=3)
        ax.plot(xs, np.zeros_like(xs), color="red", linewidth=2.0,
                label=f"f(x) = {ZERO_LINE_STR}",
                zorder=1)

        # корінь
        if root_x is not None:
            ax.axvline(root_x, color="#1D9E75", linewidth=1.2,
                       linestyle="--", zorder=2)
            ax.plot(root_x, f(root_x), "o", color="#1D9E75",
                    markersize=7, zorder=4,
                    label=f"x* ≈ {root_x:.6f}")

        ax.set_xlim(_X_MIN, _X_MAX)
        ax.set_ylim(-4, 6)
        ax.set_xlabel("x", fontsize=10)
        ax.set_ylabel("f(x)", fontsize=10)
        ax.legend(fontsize=9, loc="upper right")
        ax.grid(True, linewidth=0.4, color="#DDDDDD")
        ax.tick_params(labelsize=8)
        fig.tight_layout(pad=1.2)
        canvas.draw()

    redraw()
    return canvas, redraw