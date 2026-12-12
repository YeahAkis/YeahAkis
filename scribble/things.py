import math

from scribble.brush import BACK, BLACK, DEEP, INK, LILAC, PURPLE


def fox(brush, x, y, bob=0):
    brush.shape([(x - 26, y), (x - 20, y - 32), (x + 16, y - 32), (x + 24, y)], fill=PURPLE)
    brush.line([(x + 23, y - 4), (x + 44, y - 8), (x + 48, y - 28), (x + 36, y - 18), (x + 22, y - 18)], size=3)
    top = y - 66 + bob
    brush.shape([(x - 30, top + 16), (x - 27, top - 10), (x - 11, top + 6), (x + 9, top + 6), (x + 25, top - 10), (x + 28, top + 16), (x - 1, top + 40)], fill=LILAC)
    brush.shape([(x - 13, top + 24), (x - 1, top + 19), (x + 11, top + 24), (x - 1, top + 38)], fill=INK, size=1)
    for side in (-13, 11):
        brush.line([(x + side - 5, top + 18), (x + side, top + 14), (x + side + 5, top + 18)], BLACK, 3, 0.4)
    brush.oval(x - 1, top + 36, 3, 2, BLACK, BLACK)
    brush.line([(x - 30, top + 12), (x - 24, top - 8), (x - 1, top - 14), (x + 22, top - 8), (x + 28, top + 12)], INK, 3)
    for side in (-32, 30):
        brush.oval(x + side, top + 17, 7, 11, DEEP)


def note(brush, x, y, color):
    brush.oval(x, y, 4, 3, color, color)
    brush.line([(x + 4, y), (x + 4, y - 17), (x + 12, y - 13)], color, 2, 0.4)


def chest(brush, x, y):
    brush.shape([(x - 30, y), (x - 30, y - 26), (x + 30, y - 26), (x + 30, y)], fill=DEEP)
    brush.shape([(x - 30, y - 26), (x - 24, y - 42), (x + 24, y - 42), (x + 30, y - 26)], fill=PURPLE)
    brush.shape([(x - 5, y - 32), (x + 5, y - 32), (x + 5, y - 18), (x - 5, y - 18)], fill=INK, size=2)


def cloud(brush, x, y, strike, phase, scale=1.0):
    bumps = [(x - 46, y), (x - 50, y - 16), (x - 30, y - 22), (x - 20, y - 40), (x + 6, y - 34), (x + 24, y - 42), (x + 34, y - 22), (x + 52, y - 16), (x + 46, y + 2)]
    brush.shape([(x + (px - x) * scale, y + (py - y) * scale) for px, py in bumps], fill=DEEP)
    for i in range(5):
        drop = (phase * 3 + i * 0.37) % 1
        px, py = x + (i * 17 - 34) * scale, y + 8 + drop * 34
        brush.line([(px, py), (px - 4, py + 8)], LILAC, 2, 0.3)
    if strike:
        brush.line([(x + 6, y + 4), (x - 6, y + 28), (x + 6, y + 28), (x - 8, y + 56)], INK, 4, 0.5)


def desk(brush, x, y, phase):
    brush.line([(x - 56, y - 56), (x + 46, y - 56)], INK, 4)
    for leg in (-48, 36):
        brush.line([(x + leg, y - 56), (x + leg, y)], INK, 3)
    brush.shape([(x - 46, y - 126), (x + 30, y - 122), (x + 28, y - 72), (x - 44, y - 74)], fill=BLACK)
    brush.line([(x - 8, y - 72), (x - 8, y - 58)], INK, 4)
    typed = 6 + int(phase * 12)
    for row, (indent, length) in enumerate(((0, 40), (10, 30), (10, 46), (0, 20))):
        shown = min(length, max(typed - row * 3, 0) * length // 3)
        if shown:
            left, top = x - 36 + indent, y - 114 + row * 10
            brush.line([(left, top), (left + shown, top)], LILAC if row % 2 else PURPLE, 3, 0.3)


def flower(brush, x, y, count, peak, sway, seed):
    lean = (seed * 7) % 5 - 2
    if not count:
        brush.line([(x, y), (x - 2 - lean % 2, y - 5)], STEM, 2, 0.2)
        brush.line([(x, y), (x + 3, y - 4)], STEM, 2, 0.2)
        return
    height = 9 + int(24 * math.sqrt(count / max(peak, 20)))
    tip, top = x + sway + lean, y - height
    brush.line([(x, y), (x - lean, y - height / 2), (tip, top)], STEM, 2, 0.3)
    if count < 3:
        brush.oval(tip, top - 2, 2, 4, PURPLE, PURPLE, 1, 0.3)
        return
    if height > 16:
        leaf = -1 if seed % 2 else 1
        brush.line([(x - lean, y - height / 2), (x - lean + leaf * 6, y - height / 2 - 4)], STEM, 3, 0.2)
    petals, color, reach = (5, LILAC, 5) if count > 9 else (4, PURPLE if seed % 3 else LILAC, 4)
    for petal in range(petals):
        angle = petal / petals * math.tau + seed
        brush.oval(tip + math.cos(angle) * reach, top + math.sin(angle) * reach, 3, 3, color, color, 1, 0.3)
    brush.oval(tip, top, 2, 2, INK, INK, 1, 0.2)


STEM = "#6f659a"


def moon(canvas, brush, x, y, radius, age):
    edge = math.cos(age * math.tau)
    brush.oval(x, y, radius, radius, BACK, DEEP, 2)
    for row in range(-radius + 2, radius - 1):
        limb = math.sqrt(max((radius - 2) ** 2 - row * row, 0))
        left, right = (edge * limb, limb) if age < 0.5 else (-limb, -edge * limb)
        if right - left >= 1:
            canvas.line((x + left, y + row, x + right, y + row), fill=INK)
