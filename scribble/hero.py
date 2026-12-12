import math
from datetime import datetime, timezone
from random import Random

from PIL import Image, ImageDraw

from scribble import font, me, things
from scribble.brush import BACK, DEEP, DIM, INK, LILAC, PURPLE, Brush

WIDTH, HEIGHT = 640, 360
FRAMES = 24
FLOOR = 302
BED = 348


def season_of(day):
    return ["winter", "winter", "spring", "spring", "spring", "summer", "summer", "summer", "autumn", "autumn", "autumn", "winter"][day.month - 1]


def moon_age(day):
    reference = datetime(2000, 1, 6, 18, 14, tzinfo=timezone.utc)
    noon = datetime(day.year, day.month, day.day, 12, tzinfo=timezone.utc)
    return ((noon - reference).total_seconds() / 86400 / 29.530588) % 1


def weather(brush, season, phase):
    rng = Random(9)
    for i in range({"winter": 46, "spring": 26, "summer": 16, "autumn": 22}[season]):
        x, start, size, offset = rng.uniform(330, 636), rng.random(), rng.random(), rng.random()
        sway = math.sin((phase + offset) * math.tau) * 5
        y = -6 + ((start + phase) % 1) * (FLOOR + 6)
        if season == "winter":
            r = 2 if size < 0.75 else 3
            brush.line([(x + sway - r, y), (x + sway + r, y)], INK, 1, 0)
            brush.line([(x + sway, y - r), (x + sway, y + r)], INK, 1, 0)
        elif season == "summer":
            if math.sin((phase + offset) * math.tau) > -0.2:
                brush.oval(x + sway, 60 + start * 210, 1, 1, LILAC, LILAC, 1, 0)
        else:
            tone = LILAC if season == "spring" else "#b4587e"
            brush.line([(x + sway, y), (x + sway + 4, y + 3)], tone, 3, 0)


def person(image, brush, x, phase, season, blink):
    hip = FLOOR - 44
    for side in (-1, 1):
        brush.line([(x + side * 13, hip), (x + side * 17, FLOOR - 2), (x + side * 28, FLOOR - 2)], INK, 3)
    brush.shape([(x - 26, hip - 62), (x + 26, hip - 62), (x + 30, hip), (x - 30, hip)], fill=INK)
    brush.line([(x - 27, hip - 52), (x - 48, hip - 30), (x - 58, hip - 14)], INK, 3)
    swing = math.sin(phase * math.tau * 2) * 11
    elbow = (x + 58, hip - 50)
    hand = (x + 80 + swing, hip - 90)
    brush.line([(x + 27, hip - 52), elbow, hand], INK, 3)
    for dx, dy in ((-6, -9), (1, -11), (8, -8)):
        brush.line([hand, (hand[0] + dx, hand[1] + dy)], INK, 2, 0.4)
    face = me.head(112, blink)
    bob = round(math.sin(phase * math.tau) * 1.5)
    left, top = x - face.width // 2 - 1, hip - 62 - face.height + 14 + bob
    image.alpha_composite(face, (left, top))
    if season == "winter":
        brim, right = top + 34, left + face.width - 3
        middle = (left + right) // 2 + 3
        brush.shape([(left + 3, brim), (left + 10, top + 14), (left + 34, top - 1), (middle + 8, top - 4), (right - 12, top + 12), (right, brim + 5)], fill=PURPLE)
        brush.shape([(left + 1, brim - 3), (right + 1, brim + 2), (right, brim + 13), (left + 2, brim + 8)], fill=DEEP)
        brush.oval(middle, top - 9, 8, 8, INK)


def frame(day, counts, total, index):
    phase = index / FRAMES
    boil = (index // 2) % 3
    season = season_of(day)
    image = Image.new("RGBA", (WIDTH, HEIGHT), BACK)
    canvas = ImageDraw.Draw(image)
    canvas.fontmode = "1"
    brush = Brush(canvas, boil)

    things.moon(canvas, brush, 598, 40, 22, moon_age(day))
    things.cloud(brush, 558, 100, index in (15, 16, 18), phase)
    brush.line([(286, FLOOR + 1), (380, FLOOR), (460, FLOOR + 2), (560, FLOOR), (642, FLOOR + 1)], INK, 3)
    things.desk(brush, 374, FLOOR, phase)
    person(image, brush, 466, phase, season, index in (9, 10))
    things.fox(brush, 550, FLOOR - 1, round(math.sin(phase * math.tau * 2) * 2))
    for offset, color in ((0.0, LILAC), (0.5, INK)):
        lift = (phase + offset) % 1
        things.note(brush, 580 + offset * 30 + math.sin(lift * math.tau) * 5, 238 - lift * 44, color)
    things.chest(brush, 602, FLOOR - 1)

    brush.line([(292, BED + 1), (380, BED), (460, BED + 2), (560, BED), (636, BED + 1)], DEEP, 3)
    peak = max(counts)
    for i, count in enumerate(counts):
        sway = round(math.sin(phase * math.tau + i * 0.7) * 2)
        things.flower(brush, 300 + i * 12, BED, count, peak, sway, i)
    weather(brush, season, phase)

    font.draw(canvas, "AKIS", 32, 32, INK, 11, PURPLE)
    for row, line in enumerate(("minecraft mods + plugins", "linux tools", "whatever else i feel like")):
        font.draw(canvas, line, 34, 130 + row * 18, LILAC if row == 0 else DIM, 2)
    stamp = f"{day.day} {day.strftime('%b')} {day.year}"
    font.draw(canvas, stamp, 34, 268, DIM)
    font.draw(canvas, f"{total} contributions", 34, 286, INK, 2)
    font.draw(canvas, "in the last year", 34, 304, INK, 2)
    font.draw(canvas, f"a flower for each of the last {len(counts)} days", 34, 328, DIM)
    return image.convert("RGB").resize((WIDTH * 2, HEIGHT * 2), Image.NEAREST)


def save(path, day, counts, total):
    images = [frame(day, counts, total, index) for index in range(FRAMES)]
    images[0].save(path, save_all=True, append_images=images[1:], duration=100, loop=0, lossless=True)
    return images
