from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter

SOURCE = Path(__file__).resolve().parent.parent / "art" / "me.png"
OUTLINE = [(60, 0), (420, 0), (420, 215), (370, 250), (325, 282), (275, 308), (232, 317), (180, 304), (135, 280), (100, 248), (72, 200), (60, 140)]
LENSES = [(133, 164), (270, 183), (327, 183)]


def head(height, blink=False):
    art = Image.open(SOURCE).convert("RGB")
    marker = (255, 0, 254)
    for corner in ((0, 0), (art.width - 1, 0)):
        ImageDraw.floodfill(art, corner, marker, thresh=60)
    art.putdata([(0, 0, 0) if min(pixel) > 200 else pixel for pixel in art.get_flattened_data()])
    for corner in ((0, 0), (art.width - 1, 0)):
        ImageDraw.floodfill(art, corner, (255, 255, 255), thresh=0)
    if blink:
        skin = art.getpixel((200, 230))
        art.putdata([skin if green > 180 and blue < 90 else (red, green, blue) for red, green, blue in art.get_flattened_data()])
        pen = ImageDraw.Draw(art)
        pen.rectangle((122, 150, 146, 188), fill=skin)
        for left, right, y in ((108, 162, 165), (262, 340, 186)):
            pen.line((left, y, right, y), fill=(0, 0, 0), width=8)
    keep = Image.new("L", art.size, 0)
    ImageDraw.Draw(keep).polygon(OUTLINE, fill=255)
    flat = Image.composite(art, Image.new("RGB", art.size, "white"), keep)
    for corner in ((0, 0), (art.width - 1, 0), (0, art.height - 1), (art.width - 1, art.height - 1)):
        ImageDraw.floodfill(flat, corner, marker, thresh=60)
    difference = ImageChops.difference(flat, Image.new("RGB", art.size, marker)).convert("L")
    alpha = difference.point(lambda v: 255 if v else 0)
    cut = art.convert("RGBA")
    cut.putalpha(alpha)
    cut = cut.crop(alpha.getbbox())
    cut = cut.resize((round(cut.width * height / cut.height), height), Image.NEAREST)
    padded = Image.new("RGBA", (cut.width + 6, cut.height + 6), (0, 0, 0, 0))
    padded.paste(cut, (3, 3))
    rim = padded.getchannel("A").filter(ImageFilter.MaxFilter(5))
    sticker = Image.new("RGBA", padded.size, (239, 234, 252, 0))
    sticker.putalpha(rim)
    sticker.alpha_composite(padded)
    return sticker
