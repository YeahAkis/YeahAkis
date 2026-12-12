import math
from random import Random

BACK = "#17151e"
PANEL = "#1f1c29"
INK = "#efeafc"
LILAC = "#b18cff"
PURPLE = "#7c4dff"
DEEP = "#46307f"
DIM = "#837c9c"
LIME = "#b5e61d"
BLACK = "#0b0a0f"


class Brush:
    def __init__(self, canvas, boil):
        self.canvas = canvas
        self.boil = boil

    def wobble(self, points, amount):
        rng = Random(f"{self.boil}:{points}")
        out = []
        for (ax, ay), (bx, by) in zip(points, points[1:]):
            steps = max(int(math.hypot(bx - ax, by - ay) / 11), 1)
            for step in range(steps):
                t = step / steps
                out.append((ax + (bx - ax) * t + rng.uniform(-amount, amount), ay + (by - ay) * t + rng.uniform(-amount, amount)))
        out.append((points[-1][0] + rng.uniform(-amount, amount), points[-1][1] + rng.uniform(-amount, amount)))
        return [(round(x), round(y)) for x, y in out]

    def line(self, points, color=INK, size=3, amount=0.9):
        path = self.wobble(points, amount)
        self.canvas.line(path, fill=color, width=size)
        if size > 2:
            r = (size - 1) // 2
            for x, y in path:
                self.canvas.ellipse((x - r, y - r, x + r, y + r), fill=color)

    def shape(self, points, fill=None, color=INK, size=3, amount=0.9):
        closed = [*points, points[0]]
        if fill:
            self.canvas.polygon(self.wobble(closed, amount * 1.8), fill=fill)
        self.line(closed, color, size, amount)

    def oval(self, x, y, rx, ry, fill=None, color=INK, size=3, amount=0.8):
        points = [(x + rx * math.cos(a / 14 * math.tau), y + ry * math.sin(a / 14 * math.tau)) for a in range(14)]
        self.shape(points, fill, color, size, amount)
