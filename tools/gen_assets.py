"""Generate launcher icons and splash screens for the Android app.

The repository stores text files only, so the PNG images the Android
build needs are drawn here during CI: a gold geometric diamond on the
brand navy background (foreground icons use a transparent background).
"""
import os

from PIL import Image, ImageDraw

NAVY = (16, 35, 74, 255)        # #10234a
GOLD = (212, 175, 55, 255)      # #d4af37
TRANSPARENT = (0, 0, 0, 0)

RES = os.path.join("android", "app", "src", "main", "res")


def diamond(draw, cx, cy, r, fill):
    draw.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=fill)


def make_icon(size, background, path):
    img = Image.new("RGBA", (size, size), background)
    d = ImageDraw.Draw(img)
    diamond(d, size / 2, size / 2, size * 0.30, GOLD)
    diamond(d, size / 2, size / 2, size * 0.16, NAVY if background != TRANSPARENT else GOLD)
    if background == TRANSPARENT:
        diamond(d, size / 2, size / 2, size * 0.16, GOLD)
        diamond(d, size / 2, size / 2, size * 0.07, NAVY)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    print("wrote", path)


def make_splash(w, h, path):
    img = Image.new("RGBA", (w, h), NAVY)
    d = ImageDraw.Draw(img)
    r = min(w, h) * 0.16
    diamond(d, w / 2, h / 2, r, GOLD)
    diamond(d, w / 2, h / 2, r * 0.5, NAVY)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    print("wrote", path)


LAUNCHER = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
FOREGROUND = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}

for density, size in LAUNCHER.items():
    folder = os.path.join(RES, f"mipmap-{density}")
    make_icon(size, NAVY, os.path.join(folder, "ic_launcher.png"))
    make_icon(size, NAVY, os.path.join(folder, "ic_launcher_round.png"))
for density, size in FOREGROUND.items():
    folder = os.path.join(RES, f"mipmap-{density}")
    make_icon(size, TRANSPARENT, os.path.join(folder, "ic_launcher_foreground.png"))

SPLASHES = {
    "drawable": (480, 320),
    "drawable-port-mdpi": (320, 480),
    "drawable-port-hdpi": (480, 800),
    "drawable-port-xhdpi": (720, 1280),
    "drawable-port-xxhdpi": (960, 1600),
    "drawable-port-xxxhdpi": (1280, 1920),
    "drawable-land-mdpi": (480, 320),
    "drawable-land-hdpi": (800, 480),
    "drawable-land-xhdpi": (1280, 720),
    "drawable-land-xxhdpi": (1600, 960),
    "drawable-land-xxxhdpi": (1920, 1280),
}
for folder, (w, h) in SPLASHES.items():
    make_splash(w, h, os.path.join(RES, folder, "splash.png"))
