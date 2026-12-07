#!/usr/bin/env python3
"""Draw the Dec 7 2026 news-image entry: a newspaper front page, 1024x1024 PNG.
Run: python3 build_image.py  -> writes entry.png next to this script.
All artwork is drawn from scratch with PIL primitives; no external images.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = os.path.dirname(os.path.abspath(__file__))

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

PAPER = (247, 243, 232)
INK = (18, 18, 18)
GREY = (90, 90, 90)
RULE = (40, 40, 40)
RED = (178, 34, 34)
SKY = (58, 84, 120)
SEA = (28, 52, 74)
ORANGE = (232, 116, 28)
GOLD = (214, 164, 48)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, f, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(d, x, y, text, f, fill, max_w, leading):
    lines = wrap(d, text, f, max_w)
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


# ---------------- scene illustrations (drawn, no photos) ----------------

def scene_hormuz(d, x, y, w, h):
    """Night sea, two tanker silhouettes, flames and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(16, 26, 40))
    d.ellipse([x + w - 90, y + 12, x + w - 30, y + 72], fill=(232, 220, 170))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
    for tx, tw in ((x + 40, 200), (x + w - 280, 230)):
        ty = y + int(h * 0.52)
        d.rectangle([tx, ty, tx + tw, ty + 34], fill=(8, 12, 18))
        d.rectangle([tx + 20, ty - 26, tx + 44, ty], fill=(8, 12, 18))
        d.rectangle([tx + tw - 60, ty - 18, tx + tw - 40, ty], fill=(8, 12, 18))
        fx = tx + tw // 2
        d.polygon([(fx - 34, ty), (fx - 12, ty - 52), (fx + 6, ty - 22),
                   (fx + 22, ty - 58), (fx + 40, ty)], fill=ORANGE)
        d.polygon([(fx - 20, ty - 46), (fx - 4, ty - 78), (fx + 14, ty - 44)],
                  fill=(240, 200, 60))
    d.rectangle([x, y + int(h * 0.62), x + w, y + int(h * 0.62) + 3],
                fill=(120, 140, 160))


def scene_gaza(d, x, y, w, h):
    """City skyline at dusk with a smoke plume."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 178, 132))
    d.ellipse([x + w - 70, y + 10, x + w - 18, y + 62], fill=(240, 214, 150))
    base = y + h
    for bx, bw, bh in ((x + 6, 46, 58), (x + 58, 34, 84), (x + 98, 52, 66),
                       (x + 156, 30, 96), (x + 192, 48, 60), (x + 246, 36, 80),
                       (x + 288, 54, 70), (x + 348, 30, 88), (x + 384, 44, 62)):
        d.rectangle([bx, base - bh, bx + bw, base], fill=(52, 44, 40))
        for wy in range(base - bh + 10, base - 8, 16):
            d.rectangle([bx + 8, wy, bx + 16, wy + 8], fill=(240, 200, 90))
    sx = x + 150
    d.ellipse([sx - 26, y + 8, sx + 30, y + 52], fill=(96, 92, 96))
    d.ellipse([sx - 8, y - 6, sx + 52, y + 34], fill=(120, 116, 120))
    d.polygon([(sx - 2, y + 78), (sx + 8, y + 46), (sx + 16, y + 64),
               (sx + 26, y + 42), (sx + 36, y + 78)], fill=ORANGE)


def scene_riyadh(d, x, y, w, h):
    """Skyscraper with a glass globe (Faisaliah Tower) under a night sky."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 30, 52))
    for i in range(40):
        px = x + (i * 53) % w
        py = y + (i * 29) % (h // 2)
        d.ellipse([px, py, px + 2, py + 2], fill=(220, 220, 200))
    cx = x + w // 2
    d.polygon([(cx - 52, y + h), (cx - 30, y + 34), (cx + 30, y + 34),
               (cx + 52, y + h)], fill=(70, 78, 96))
    d.ellipse([cx - 34, y + 8, cx + 34, y + 76], fill=(150, 190, 220))
    d.ellipse([cx - 22, y + 20, cx + 22, y + 64], fill=(210, 235, 245))
    d.rectangle([cx - 2, y + 2, cx + 2, y + 10], fill=(200, 200, 200))
    d.polygon([(cx + 70, y + 34), (cx + 80, y + 52), (cx + 96, y + 38),
               (cx + 88, y + 56), (cx + 106, y + 62), (cx + 86, y + 68),
               (cx + 80, y + 86), (cx + 70, y + 68), (cx + 54, y + 72),
               (cx + 64, y + 54)], fill=(240, 170, 60))


def scene_rome(d, x, y, w, h):
    """Colosseum arches under a warm sky, with French and Italian flags."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 196, 140))
    d.rectangle([x, y + int(h * 0.66), x + w, y + h], fill=(120, 96, 70))
    ax, ay, aw = x + 24, y + int(h * 0.30), w - 48
    base = y + h
    d.rectangle([ax, ay, ax + aw, base], fill=(176, 138, 92))
    for i in range(5):
        ex = ax + 12 + i * (aw - 24) // 5
        ew = (aw - 24) // 5 - 10
        d.pieslice([ex, ay + 6, ex + ew, ay + 50], 180, 360, fill=(232, 196, 140))
        d.rectangle([ex, ay + 28, ex + ew, base], fill=(232, 196, 140))
    d.rectangle([ax, ay, ax + aw, ay + 8], fill=(140, 104, 66))
    # flags
    for fx, cols in ((x + w - 96, [(0, 85, 164), (255, 255, 255), (239, 65, 53)]),
                     (x + w - 56, [(0, 146, 70), (255, 255, 255), (206, 43, 55)])):
        for j, c in enumerate(cols):
            d.rectangle([fx + j * 12, y + 8, fx + j * 12 + 12, y + 30], fill=c)


def scene_congo(d, x, y, w, h):
    """Jungle green with a red-cross medical tent and a winding river."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 84, 52))
    d.ellipse([x + 12, y + 6, x + 74, y + 58], fill=(120, 170, 90))
    d.ellipse([x + w - 80, y + 4, x + w - 14, y + 52], fill=(90, 150, 80))
    d.polygon([(x, y + h), (x + w, y + h), (x + int(w * 0.62), y + int(h * 0.42)),
               (x + int(w * 0.34), y + int(h * 0.30))], fill=(96, 140, 190))
    tx, ty = x + int(w * 0.58), y + int(h * 0.52)
    d.polygon([(tx, ty), (tx + 96, ty), (tx + 78, ty + 58), (tx + 18, ty + 58)],
              fill=(240, 238, 225))
    d.rectangle([tx + 42, ty + 12, tx + 54, ty + 40], fill=(200, 30, 30))
    d.rectangle([tx + 32, ty + 22, tx + 64, ty + 32], fill=(200, 30, 30))


def scene_caracas(d, x, y, w, h):
    """Capitol dome over yellow-blue-red bands."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 228, 190))
    d.rectangle([x, y, x + w, y + int(h * 0.34)], fill=(252, 209, 22))
    d.rectangle([x, y + int(h * 0.34), x + w, y + int(h * 0.67)],
                fill=(0, 56, 147))
    d.rectangle([x, y + int(h * 0.67), x + w, y + h], fill=(206, 43, 55))
    cx = x + w // 2
    d.rectangle([cx - 110, y + h - 30, cx + 110, y + h], fill=(70, 60, 52))
    dh = int(h * 0.75)
    d.pieslice([cx - 62, y + h - dh, cx + 62, y + h - 6], 180, 360,
               fill=(120, 100, 80))
    d.rectangle([cx - 4, y + h - dh - 12, cx + 4, y + h - dh + 2],
                fill=(120, 100, 80))
    for sx in (x + 16, x + 52, x + 96, x + 148, x + w - 148, x + w - 96,
               x + w - 52, x + w - 16):
        sy = y + int(h * 0.42) + (6 if (sx // 40) % 2 else -4)
        d.ellipse([sx - 2, sy, sx + 2, sy + 4], fill=(255, 255, 255))


# ---------------- page ----------------

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    CW = W - 2 * M

    # masthead
    f_title = font(SERIF_B, 56)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 20), title, font=f_title, fill=INK)
    f_date = font(SERIF, 26)
    date = "Monday 7 December 2026"
    dw = d.textlength(date, font=f_date)
    d.text(((W - dw) / 2, 88), date, font=f_date, fill=GREY)
    d.line([M, 122, W - M, 122], fill=RULE, width=3)
    d.line([M, 127, W - M, 127], fill=RULE, width=1)

    y = 140
    # ---- lead story: Hormuz ----
    f_kick = font(SANS_B, 17)
    d.text((M, y), "STRAIT OF HORMUZ  •  LEAD STORY", font=f_kick, fill=RED)
    y += 26
    scene_hormuz(d, M, y, CW, 120)
    y += 128
    f_h1 = font(SERIF_B, 36)
    y = draw_text_block(d, M, y, "Two more tankers hit mines in the Strait of Hormuz",
                        f_h1, INK, CW, 42)
    f_s1 = font(SERIF, 20)
    y = draw_text_block(
        d, M, y + 4,
        "Iran claims fresh blasts and fires as the U.S. says it destroyed an "
        "Iranian mine-laying drone boat; Brent crude climbs toward $95.",
        f_s1, GREY, CW, 24) + 8
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 12

    # ---- grid: 2 columns, 2 rows + full-width last story ----
    stories = [
        ("GAZA", scene_gaza,
         "Israel kills Hamas military chief in Gaza strike",
         "Nafiz Sobaih and three commanders die in a pre-dawn raid on Gaza City."),
        ("RIYADH", scene_riyadh,
         "Houthi drone hits Riyadh's Faisaliah Tower",
         "Landmark skyscraper struck a day after the rebels threatened it; no injuries."),
        ("ROME", scene_rome,
         "Le Pen and Meloni meet in Rome after a decade",
         "Europe's right seeks a Paris\u2013Madrid\u2013Rome bloc ahead of 2027 votes."),
        ("EASTERN CONGO", scene_congo,
         "Ebola aid drivers killed in Congo attack",
         "WHO warns fighting is derailing the fastest-growing Ebola outbreak on record."),
    ]
    col_w = (CW - 24) // 2
    cell_h = 195
    f_k2 = font(SANS_B, 15)
    f_h2 = font(SERIF_B, 21)
    f_s2 = font(SERIF, 16)
    for i, (kick, scene, head, summ) in enumerate(stories):
        cx = M + (i % 2) * (col_w + 24)
        cy = y + (i // 2) * (cell_h + 10)
        d.text((cx, cy), kick, font=f_k2, fill=RED)
        scene(d, cx, cy + 20, col_w, 64)
        ty = cy + 92
        ty = draw_text_block(d, cx, ty, head, f_h2, INK, col_w, 25)
        draw_text_block(d, cx, ty + 2, summ, f_s2, GREY, col_w, 20)
    y += 2 * cell_h + 10

    # ---- last story, full width ----
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 10
    d.text((M, y), "CARACAS", font=f_k2, fill=RED)
    scene_caracas(d, M, y + 22, 190, 64)
    tx = M + 210
    ty = draw_text_block(d, tx, y + 24,
                         "Venezuela's leader urges an end to violence",
                         font(SERIF_B, 22), INK, CW - 210, 27)
    draw_text_block(d, tx, ty + 3,
                    "Delcy Rodr\u00edguez appeals for calm after Mar\u00eda Corina "
                    "Machado's convoy is stoned in Guanare.",
                    font(SERIF, 17), GREY, CW - 210, 22)
    y += 104
    d.line([M, y, W - M, y], fill=RULE, width=1)
    f_foot = font(SERIF_I, 15)
    foot = ("Sources: Reuters  •  Associated Press  •  AFP  •  NPR  •  France 24  •  "
            "WHO  •  U.S. Central Command")
    fw = d.textlength(foot, font=f_foot)
    d.text(((W - fw) / 2, y + 8), foot, font=f_foot, fill=GREY)

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
