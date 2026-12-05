#!/usr/bin/env python3
"""Draw the World News front page for Saturday, 5 December 2026.

Pure Python + Pillow, no network, no randomness. Every word is set in code,
so the text in the image is exactly the text in this file.
Run:  python3 tools/draw.py   (writes entry.png next to main.ts)
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

W, H = 1024, 1024
PAPER = (248, 244, 236)
INK = (20, 20, 20)
GREY = (90, 86, 78)
RED = (176, 42, 30)
NAVY = (27, 42, 74)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w, draw):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_tracked(draw, cx, y, text, fnt, fill, tracking=0):
    """Draw text centred on cx with extra letter spacing."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + tracking


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def vgrad(size, top, bottom):
    """Vertical gradient image."""
    w, h = size
    img = Image.new("RGB", (1, h))
    px = img.load()
    for yy in range(h):
        t = yy / max(h - 1, 1)
        px[0, yy] = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
    return img.resize((w, h))


# ---------------------------------------------------------------- hero scene
def hero_scene(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    img = vgrad((w, h), (24, 38, 66), (214, 122, 52))
    d = ImageDraw.Draw(img, "RGBA")
    horizon = int(h * 0.68)
    # sun (no glow ring: a plain disc reads cleaner at this size)
    d.ellipse([w * 0.13, horizon - 52, w * 0.13 + 64, horizon + 12],
              fill=(245, 217, 138, 255))
    # sea
    d.rectangle([0, horizon, w, h], fill=(16, 36, 58, 255))
    for i, wy in enumerate([0.74, 0.80, 0.86, 0.92, 0.97]):
        yy = int(h * wy)
        col = (58, 90, 128, 255) if i % 2 == 0 else (42, 67, 100, 255)
        x = int(w * 0.04)
        while x < w * 0.96:
            seg = 46 if i % 2 == 0 else 30
            d.line([(x, yy), (min(x + seg, int(w * 0.96)), yy)],
                   fill=col, width=3)
            x += seg + 26
    # distant tanker silhouette on the sea
    d.rectangle([w * 0.06, horizon - 8, w * 0.20, horizon - 2],
                fill=(10, 16, 26, 255))
    d.rectangle([w * 0.10, horizon - 20, w * 0.13, horizon - 8],
                fill=(10, 16, 26, 255))
    # F-16 silhouette, nose to the right, climbing slightly.
    # Pointed nose, bubble canopy hump, swept tail fin, thin swept wing
    # and small tailplane: each drawn separately so the profile reads.
    ox, oy = int(w * 0.44), int(h * 0.16)
    s = 0.88
    J = (12, 14, 20, 255)

    def pt(x, y):
        return (ox + x * s, oy + y * s)

    fuselage = [(360, 46), (330, 38), (305, 30), (285, 16), (255, 26),
                (170, 30), (150, 30), (55, 36), (34, 46), (55, 54),
                (140, 58), (330, 58), (360, 46)]
    d.polygon([pt(x, y) for x, y in fuselage], fill=J)
    d.polygon([pt(150, 30), pt(118, 0), pt(96, 30)], fill=J)  # tail fin
    d.polygon([pt(285, 58), pt(200, 90), pt(235, 58)], fill=J)  # main wing
    d.polygon([pt(95, 52), pt(60, 72), pt(105, 58)], fill=J)  # tailplane
    # contrail streaming from the tail, away from the sun
    tx, ty = pt(34, 50)
    d.line([(tx, ty), (w * 0.02, ty + 26)], fill=(255, 255, 255, 140),
           width=4)
    d.line([(tx, ty + 4), (w * 0.02, ty + 30)], fill=(255, 255, 255, 60),
           width=9)
    return img


def courthouse(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    img = Image.new("RGB", (w, h), (31, 42, 68))
    d = ImageDraw.Draw(img)
    # pediment
    d.polygon([(w * 0.12, h * 0.42), (w * 0.50, h * 0.12),
               (w * 0.88, h * 0.42)], fill=(232, 226, 210))
    d.rectangle([w * 0.10, h * 0.42, w * 0.90, h * 0.50],
                fill=(232, 226, 210))
    # columns
    for cx in [0.18, 0.38, 0.58, 0.78]:
        x = w * cx
        d.rectangle([x - 13, h * 0.50, x + 13, h * 0.82],
                    fill=(232, 226, 210))
    # door between the middle columns
    d.rectangle([w * 0.46, h * 0.62, w * 0.54, h * 0.82],
                fill=(31, 42, 68))
    # steps
    d.rectangle([w * 0.08, h * 0.82, w * 0.92, h * 0.88],
                fill=(200, 192, 172))
    d.rectangle([w * 0.04, h * 0.88, w * 0.96, h * 0.94],
                fill=(176, 168, 148))
    return img


def mountains(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    img = vgrad((w, h), (198, 90, 46), (232, 163, 76))
    d = ImageDraw.Draw(img, "RGBA")
    d.ellipse([w * 0.66, h * 0.10, w * 0.66 + 44, h * 0.10 + 44],
              fill=(245, 214, 140, 255))
    d.polygon([(0, h * 0.62), (w * 0.22, h * 0.30), (w * 0.42, h * 0.58),
               (w * 0.62, h * 0.26), (w * 0.82, h * 0.55), (w, h * 0.44),
               (w, h), (0, h)], fill=(90, 46, 34, 255))
    d.polygon([(0, h * 0.78), (w * 0.18, h * 0.52), (w * 0.40, h * 0.74),
               (w * 0.60, h * 0.50), (w * 0.80, h * 0.72), (w, h * 0.60),
               (w, h), (0, h)], fill=(51, 32, 26, 255))
    return img


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = 36, 988
    CW = R - L

    # ---- masthead
    d.line([(L, 18), (R, 18)], fill=INK, width=3)
    draw_tracked(d, W // 2, 30, "WORLD NEWS", font(SERIF_B, 92), INK, tracking=4)
    d.line([(L, 138), (R, 138)], fill=INK, width=1)
    draw_tracked(d, W // 2, 148, "SATURDAY, 5 DECEMBER 2026",
                 font(SANS_B, 25), INK, tracking=6)
    d.line([(L, 184), (R, 184)], fill=INK, width=1)

    # ---- hero
    d.text((L, 198), "TOP STORY", font=font(SANS_B, 19), fill=RED)
    d.text((R - d.textlength("THE WORLD IN ONE PAGE", font=font(SANS_B, 15)),
            201), "THE WORLD IN ONE PAGE", font=font(SANS_B, 15), fill=GREY)
    img.paste(hero_scene((L, 226, R, 466)), (L, 226))
    d.rectangle([L, 226, R, 466], outline=INK, width=2)

    d.text((L, 482), "F-16 DOWN IN THE STRAIT OF HORMUZ",
           font=font(SERIF_B, 45), fill=INK)
    hero_dek = ("A US fighter jet went down near the Strait of Hormuz on Friday, "
                "and the pilot was rescued by a US drone boat. President Trump "
                "said the pilot is \u201cin good shape\u201d.")
    draw_lines(d, wrap(hero_dek, font(SERIF, 21), CW, d), L, 536,
               font(SERIF, 21), INK, 28)

    d.line([(L, 612), (R, 612)], fill=INK, width=2)

    # ---- middle row: Bolton (left), Papua (right)
    cols = [(L, 492), (532, 988)]
    stories = [
        ("UNITED STATES", courthouse,
         "BOLTON JAILED FOR SIX MONTHS",
         "Former US national security adviser John Bolton, 78, was sentenced "
         "to six months in federal prison for unlawfully retaining classified "
         "information."),
        ("INDONESIA", mountains,
         "PAPUA RIOTS KILL MORE THAN 60",
         "Two days of riots linked to the Papua independence movement killed "
         "62\u201364 people and displaced thousands across multiple Indonesian "
         "cities."),
    ]
    for (cx0, cx1), (kicker, scene, head, dek) in zip(cols, stories):
        w = cx1 - cx0
        d.text((cx0, 626), kicker, font=font(SANS_B, 16), fill=RED)
        img.paste(scene((cx0, 650, cx1, 750)), (cx0, 650))
        d.rectangle([cx0, 650, cx1, 750], outline=INK, width=1)
        head_lines = wrap(head, font(SERIF_B, 25), w, d)
        draw_lines(d, head_lines, cx0, 760, font(SERIF_B, 25), INK, 29)
        y = 760 + len(head_lines) * 29 + 4
        draw_lines(d, wrap(dek, font(SERIF, 17), w, d), cx0, y,
                   font(SERIF, 17), INK, 22)

    d.line([(L, 890), (R, 890)], fill=INK, width=2)

    # ---- also today
    d.text((L, 902), "ALSO TODAY", font=font(SANS_B, 17), fill=RED)
    items = [
        "Abu Dhabi talks end with no major breakthrough",
        "Blast at Russia\u2019s Sarov nuclear centre kills five",
        "EU approves \u20ac1.8bn air-defence aid for Ukraine",
        "Gaza floods kill a boy, 5; thousands displaced",
        "Tunnel fire in China kills 26",
    ]
    f_item = font(SANS, 16)
    positions = [(L, 930), (532, 930), (L, 956), (532, 956), (L, 982)]
    for (ix, iy), item in zip(positions, items):
        d.text((ix, iy), "\u2022  " + item, font=f_item, fill=INK)

    d.text((W // 2 - d.textlength("World News \u2014 Saturday, 5 December 2026",
                                  font=font(SERIF_I, 13)) / 2, 1008),
           "World News \u2014 Saturday, 5 December 2026",
           font=font(SERIF_I, 13), fill=GREY)

    out = os.path.join(ROOT, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
