import math

from PIL import Image, ImageDraw

from scribble import font, things
from scribble.brush import DEEP, INK, LILAC, PANEL, PURPLE, Brush

WIDTH, HEIGHT = 320, 110
FRAMES = 24


def storm(brush, phase, index):
    things.cloud(brush, 52, 54, index in (15, 16, 18), phase, 0.8)


def music(brush, phase, index):
    things.fox(brush, 48, 96, round(math.sin(phase * math.tau * 2) * 2))
    things.note(brush, 88, 36 - phase * 14, LILAC)


def treasure(brush, phase, index):
    things.chest(brush, 48, 82)
    for i, (x, y) in enumerate(((16, 38), (83, 32), (50, 22))):
        r = 3 + round(math.sin((phase + i / 3) * math.tau) * 3)
        if r > 0:
            brush.line([(x - r, y), (x + r, y)], INK, 2, 0)
            brush.line([(x, y - r), (x, y + r)], INK, 2, 0)


def letters(brush, phase, index):
    first = round(math.sin(phase * math.tau) * 5)
    second = round(math.sin(phase * math.tau - 2) * 5)
    brush.shape([(14, 84 + first), (32, 30 + first), (46, 30 + first), (64, 84 + first), (50, 84 + first), (46, 70 + first), (32, 70 + first), (28, 84 + first)], fill=PURPLE)
    brush.shape([(35, 58 + first), (39, 44 + first), (43, 58 + first)], fill=PANEL, size=2)
    brush.shape([(68, 52 + second), (94, 50 + second), (96, 84 + second), (70, 86 + second), (66, 70 + second), (84, 66 + second), (83, 61 + second), (68, 62 + second)], fill=LILAC)
    brush.shape([(78, 73 + second), (85, 72 + second), (85, 78 + second), (78, 78 + second)], fill=PANEL, size=2)


TILES = {
    "squall": (storm, "SQUALL", ("mod manager", "for linux")),
    "kitune": (music, "KITUNE", ("music app", "for android")),
    "fastchest": (treasure, "FASTCHEST", ("lag-free chests", "fabric + forge")),
    "text-effects": (letters, "TEXT FX", ("wobble + rainbow", "minecraft text")),
}


def title(canvas, name, text, phase):
    if name != "text-effects":
        x = 104
        for letter in text:
            font.draw(canvas, letter, x, 22, INK, 4, DEEP)
            x += font.width(letter, 4) + (3 if len(text) > 7 else 4)
        return
    x = 104
    for i, letter in enumerate(text):
        wave = math.sin((phase - i / len(text)) * math.tau)
        font.draw(canvas, letter, x, 22 + round(wave * 4), INK if wave > 0 else LILAC, 4, DEEP)
        x += font.width(letter, 4) + 4


def frame(name, index):
    draw, heading, lines = TILES[name]
    phase = index / FRAMES
    image = Image.new("RGBA", (WIDTH, HEIGHT), (0, 0, 0, 0))
    canvas = ImageDraw.Draw(image)
    brush = Brush(canvas, (index // 2) % 3)
    brush.shape([(4, 4), (WIDTH - 5, 5), (WIDTH - 4, HEIGHT - 5), (5, HEIGHT - 4)], fill=PANEL, color=PURPLE, size=2)
    draw(brush, phase, index)
    title(canvas, name, heading, phase)
    font.draw(canvas, lines[0], 105, 63, LILAC, 2)
    font.draw(canvas, lines[1], 105, 82, LILAC, 2)
    return image.resize((WIDTH * 2, HEIGHT * 2), Image.NEAREST)


def save(folder):
    for name in TILES:
        images = [frame(name, index) for index in range(FRAMES)]
        images[0].save(folder / f"{name}.webp", save_all=True, append_images=images[1:], duration=100, loop=0, lossless=True)
        images[0].save(folder / f"{name}.png")
