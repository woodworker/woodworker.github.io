#!/usr/bin/env python3
"""Zeichnet alle Pixelgrafiken nach img/. 1 Bildpixel = 2 CSS-Pixel.

nix-shell -p "python3.withPackages(p: [p.pillow])" --run "python3 tools/pixelart.py"
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).parent.parent / "img"
BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]

DAY = dict(
    sky=["#58b4e6", "#7cc8ee", "#a4dcf4", "#cdeef8"],
    hill="#8cc8b4", hill2="#6fb295",
    back=["#2f7a5c", "#3f8f66", "#27684f"],
    front=["#1d5a3a", "#3c8a44", "#123f2c"],
    birch=["#6fae3c", "#a3d256", "#4b8a30"], bark="#f4f4ec", mark="#3a3a3a",
    trunk="#5a3826",
    grass=["#7cc04a", "#98d45c", "#5ea038"], flowers=["#ffffff", "#ffd84a", "#f47c9c"],
)
NIGHT = dict(
    sky=["#141a44", "#1c2658", "#28366e", "#3a4c86"],
    hill="#2c4470", hill2="#243a62",
    back=["#1b3252", "#234060", "#162844"],
    front=["#10263c", "#1c4050", "#0a1a2c"],
    birch=["#28505a", "#3a6c68", "#1c3c4a"], bark="#a4b4cc", mark="#1a2238",
    trunk="#1c1c30",
    grass=["#1f4a4a", "#2a5c56", "#173a3e"], flowers=["#8ca4c8", "#b4a868", "#8c6c98"],
)
W, H, GROUND = 800, 150, 132


def spruce(px, cx, base, height, pal, rng):
    mid, light, dark = pal[:3]
    tiers = max(3, height // 9)
    for r in range(height):
        pos = r / height * tiers
        tier, inside = int(pos), pos % 1
        half = round((tier + 1) / tiers * height * 0.27 * (0.45 + 0.55 * inside))
        edge = inside + tiers / height >= 1
        for dx in range(-half, half + 1):
            if edge and dx % 3 == 0:
                continue
            color = dark if edge or dx < -half * 0.35 else mid
            if not edge and dx > half * 0.2 and (dx + r) % 2 and rng.random() < 0.8:
                color = light
            px[(cx + dx) % W, base - height + r] = color


def birch(px, cx, base, height, pal, rng):
    mid, light, dark = pal["birch"]
    for y in range(base - height + 8, base + 3):
        for dx in range(3):
            px[(cx + dx) % W, y] = pal["mark"] if (y * 3 + dx * 2) % 11 == 0 else pal["bark"]
    for ox, oy, r in [(0, 0, 9), (-7, 7, 7), (8, 6, 7), (1, 10, 8)]:
        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                if x * x + y * y > r * r + rng.randint(-8, 4):
                    continue
                shade = light if x - y > r * 0.5 and (x + y) % 2 else dark if y - x > r * 0.7 else mid
                px[(cx + 1 + ox + x) % W, base - height + 6 + oy + y] = shade


def rgb(value):
    return tuple(int(value[i:i + 2], 16) for i in (1, 3, 5))


class Canvas:
    """Pixelzugriff mit Hexfarben."""

    def __init__(self, w, h, bg=None):
        self.img = Image.new("RGBA", (w, h), (*rgb(bg), 255) if bg else (0, 0, 0, 0))
        self.raw = self.img.load()

    def __setitem__(self, xy, color):
        if 0 <= xy[0] < self.img.width and 0 <= xy[1] < self.img.height:
            self.raw[xy] = (*rgb(color), 255)

    def save(self, name):
        self.img.save(OUT / name, optimize=True)


def scene(pal, name, stars=False):
    rng = random.Random(7)
    px = Canvas(W, H)
    steps = len(pal["sky"]) - 1
    for y in range(H):
        t = min(y / 92, 0.999) * steps
        for x in range(W):
            px[x, y] = pal["sky"][int(t) + (t % 1 > (BAYER[y % 4][x % 4] + 0.5) / 16)]
    if stars:
        sky_rng = random.Random(11)
        for _ in range(110):
            px[sky_rng.randrange(W), sky_rng.randrange(78)] = sky_rng.choice(["#ffffff", "#9cb0e4", "#ffe9a8"])
    for x in range(W):
        a = 2 * math.pi * x / W
        top = round(88 + 7 * math.sin(2 * a) + 4 * math.sin(5 * a + 1))
        top2 = round(97 + 5 * math.sin(3 * a + 2) + 3 * math.sin(7 * a))
        for y in range(top, H):
            px[x, y] = pal["hill"]
        for y in range(top2 - (x * 7 % 5), H):
            px[x, y] = pal["hill2"]
    x = 0
    while x < W:
        spruce(px, x, GROUND - 4, rng.randint(22, 36), pal["back"], rng)
        x += rng.randint(7, 13)
    x = 4
    while x < W - 6:
        if rng.random() < 0.16:
            birch(px, x, GROUND, rng.randint(32, 40), pal, rng)
        else:
            h = rng.randint(28, 52)
            for y in range(GROUND - 1, GROUND + 3):
                for dx in range(-1, 2):
                    px[x + dx, y] = pal["trunk"]
            spruce(px, x, GROUND, h, pal["front"], rng)
        x += rng.randint(15, 34)
    mid, light, dark = pal["grass"]
    for x in range(W):
        top = GROUND + (x * 5 % 7 in (0, 3)) - (x * 3 % 11 == 0)
        for y in range(top, H):
            px[x, y] = light if y < top + 2 else mid
    px.save(name)


def meadow(pal, name):
    rng = random.Random(3)
    mid, light, dark = pal["grass"]
    px = Canvas(96, 96, mid)
    for i in range(34):
        x, y = rng.randrange(2, 92), rng.randrange(4, 92)
        if i % 9 == 0:
            for dx, dy in [(0, -1), (-1, 0), (1, 0), (0, 1)]:
                px[x + dx, y + dy] = pal["flowers"][i // 9 % 3]
            px[x, y] = dark
        else:
            c = light if i % 2 else dark
            for dx, dy in [(0, 0), (0, -1), (-2, -1), (-1, 0), (2, -2), (1, 0), (2, -1)]:
                px[x + dx, y + dy] = c
    px.save(name)


def log(name, outline, bark, wood, ring, birch_marks=False):
    px = Canvas(16, 16)
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 7.5
            d = math.hypot(dx, dy)
            if d > 8:
                continue
            if d > 6.9:
                c = outline
            elif d > 5.6:
                c = "#3a3a3a" if birch_marks and (x * 5 + y * 3) % 7 == 0 else bark
            elif 3.3 < d < 4.3 or d < 1:
                c = ring
            else:
                c = wood
            px[x, y] = c
    for i in range(3):
        px[10 + i // 2, 6 - i] = ring
    px.save(name)


def chopping_block():
    px = Canvas(44, 44)
    d = ImageDraw.Draw(px.img)
    d.rectangle((6, 28, 33, 40), fill="#7a4a2c")
    d.ellipse((6, 35, 33, 43), fill="#7a4a2c", outline="#3b2318")
    d.rectangle((7, 30, 32, 38), fill="#7a4a2c")
    for x in range(9, 32, 4):
        d.line((x, 33 + x % 3, x, 40 - x % 2), fill="#56311e")
    d.line((6, 28, 6, 39), fill="#3b2318")
    d.line((33, 28, 33, 39), fill="#3b2318")
    d.ellipse((6, 23, 33, 33), fill="#efc378", outline="#3b2318")
    d.ellipse((12, 25, 27, 31), outline="#c98d48")
    for i in range(21):
        for w, c in enumerate(["#3b2318", "#d89a50", "#b0743a", "#3b2318"]):
            px[20 + i + w, 22 - i] = c
    d.polygon([(13, 15), (19, 12), (25, 19), (21, 28), (17, 27)], fill="#9fb0bc", outline="#2a343c")
    d.line((15, 17, 18, 25), fill="#e8f0f4")
    d.line((16, 17, 19, 25), fill="#e8f0f4")
    px.save("hackklotz.png")


def sky_objects():
    sun, moon = Canvas(28, 28), Canvas(28, 28)
    for y in range(28):
        for x in range(28):
            dx, dy = x - 13.5, y - 13.5
            d = math.hypot(dx, dy)
            if d < 8.6:
                sun[x, y] = "#f2a52c" if d > 7.6 else "#fff0a0" if dx + dy < -5 else "#ffd84a"
            if d < 9.6 and math.hypot(dx - 5, dy + 3) > 8:
                moon[x, y] = "#c8b878" if d > 8.6 else "#fbf0bc"
    for a in range(8):
        for r in (10.5, 11.5, 12.5):
            x, y = 13.5 + r * math.cos(a * math.pi / 4), 13.5 + r * math.sin(a * math.pi / 4)
            for ox in (-0.5, 0.5):
                sun[round(x + ox), round(y)] = "#f2a52c"
    sun.save("sonne.png")
    moon.save("mond.png")


def clouds(name, body, shade):
    px = Canvas(400, 60)
    for cx, cy, s in [(60, 22, 1.0), (205, 44, 0.7), (318, 16, 0.85)]:
        for y in range(60):
            for x in range(400):
                blobs = [(-14, 2, 7), (-4, -3, 10), (8, -1, 8), (17, 3, 5)]
                if y <= cy + 6 * s and any(math.hypot(x - cx - bx * s, y - cy - by * s) < r * s for bx, by, r in blobs):
                    px[x, y] = shade if y > cy + 3 * s else body
    px.save(name)


BEAVER = """
...OOO........OOO...
..OBBBOOOOOOOOBBBO..
..OBLBBBBBBBBBBLBO..
...OBBBBBBBBBBBBO...
..OBBBBBBBBBBBBBBO..
..OBBWKBBBBBBWKBBO..
..OBBKKBBBBBBKKBBO..
.OBBBKKBBNNBBKKBBBO.
.OBBBBBBNNNNBBBBBBO.
.OBLLLLLLNNLLLLLLBO.
.OLLLLLLLKKLLLLLLLO.
.OLLLLLKKLLKKLLLLLO.
..OLLLLLWWWWLLLLLO..
..OBLLLLWWWWLLLLBO..
...OBBLLWWWWLLBBO...
....OOBBOOOOBBOO....
..OOBBBBBBBBBBBBOO..
.OBBBBLLLLLLLLBBBBO.
.OBOBBLLLLLLLLBBOBO.
.OBOBBLLLLLLLLBBOBO.
"""


def beaver():
    colors = dict(O="#3b2318", B="#8a5430", L="#c98f5c", W="#ffffff", K="#1c1210", N="#2a1a14")
    px = Canvas(20, 20)
    for y, row in enumerate(BEAVER.split()):
        for x, key in enumerate(row):
            if key in colors:
                px[x, y] = colors[key]
    px.save("biber.png")


if __name__ == "__main__":
    scene(DAY, "wald-tag.png")
    scene(NIGHT, "wald-nacht.png", stars=True)
    meadow(DAY, "wiese-tag.png")
    meadow(NIGHT, "wiese-nacht.png")
    log("birke.png", "#2e3438", "#f4f4ec", "#f7dfa6", "#dcae64", birch_marks=True)
    log("eiche.png", "#2e1b12", "#6e4226", "#e2a75c", "#a86a32")
    log("fichte.png", "#4a1d14", "#b4563a", "#ffd98c", "#e09a4c")
    log("robinie.png", "#1e2c18", "#5c8a3c", "#dcd68c", "#a09a48")
    log("kirsche.png", "#241c24", "#6a5a62", "#e08a6c", "#a84a3c")
    chopping_block()
    sky_objects()
    clouds("wolken-tag.png", "#ffffff", "#d4ecf8")
    clouds("wolken-nacht.png", "#3c4c84", "#30407a")
    beaver()
