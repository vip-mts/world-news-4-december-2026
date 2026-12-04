#!/usr/bin/env python3
"""Compose the 4 December 2026 world-news poster (1024x1024 PNG).

Deterministic: PIL rendering of fixed text over a fixed photo, so two runs
produce byte-identical output. Run: python3 build_poster.py
Reads assets/caracas-homecoming.png, writes entry.png in this directory.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
HERO = os.path.join(HERE, "assets", "media-generation-caracas-homecoming-0-661da781-0fe1-40b8-9125-f5d61ad1da6c.png")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (20, 20, 20)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GREY = (90, 90, 90)
RULE = (180, 170, 150)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 36  # side margin

    # ---- Masthead band ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((mx, 14), "THE WORLD IN ONE PICTURE",
           font=font(SERIF_B, 44), fill=(255, 255, 255))
    d.text((mx, 72), "FRIDAY  •  4 DECEMBER 2026  •  THE DAY'S WORLD NEWS",
           font=font(SANS_B, 21), fill=(255, 214, 90))
    d.rectangle([0, 118, W, 122], fill=RED)

    # ---- Hero photo ----
    hero = Image.open(HERO).convert("RGB")
    hw, hh = hero.size
    target_w, target_h = W, 280
    scale = max(target_w / hw, target_h / hh)
    hero = hero.resize((int(hw * scale + 0.5), int(hh * scale + 0.5)),
                       Image.LANCZOS)
    left = (hero.width - target_w) // 2
    top = (hero.height - target_h) // 2
    hero = hero.crop((left, top, left + target_w, top + target_h))
    img.paste(hero, (0, 122))
    d.rectangle([0, 402, W, 406], fill=RED)

    # ---- Caption ----
    y = 416
    d.text((mx, y), "Caracas greets Edmundo González, home after two years in exile.",
           font=font(SERIF, 20), fill=GREY)
    y += 30

    # ---- Lead headline ----
    d.text((mx, y), "GONZÁLEZ COMES HOME",
           font=font(SERIF_B, 54), fill=INK)
    y += 66
    y = draw_wrapped(
        d, mx, y,
        "Venezuela's opposition leader returns from Spain to crowds chanting "
        "\u201celections now\u201d, eleven months after U.S. forces removed "
        "Nicolás Maduro. Interim president Delcy Rodríguez faces new "
        "pressure for a vote.",
        font(SANS, 22), W - 2 * mx, INK, 28)
    y += 8
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 14

    # ---- 2x2 story grid ----
    stories = [
        ("WASHINGTON — NVIDIA ON THE HILL",
         "CHIPS SMUGGLED TO CHINA, HUANG ADMITS",
         "Nvidia chief Jensen Huang tells the U.S. Senate that computers "
         "reached China — and faces questions over his affair with a woman "
         "linked to Chinese intelligence."),
        ("KYIV — BERLIN ANSWERS THE DRONE STRIKE",
         "GERMANY SUMMONS MOSCOW ENVOY",
         "A Russian drone damaged Germany's embassy in Kyiv. Berlin summons "
         "the Russian ambassador and sends Ukraine more IRIS-T air-defence "
         "missiles."),
        ("BELGRADE — SERBIA'S RACE RESHAPED",
         "VUČIĆ PARTY QUITS PRESIDENTIAL VOTE",
         "The ex-ruling SNS boycotts the 27 December election, clearing the "
         "way for student-backed chemistry professor Radomir Saičić."),
        ("MARKETS & CLIMATE",
         "GOLD AT $3,756; RECORD EL NIÑO",
         "The Dow slips 100 to 51,157 as oil falls — Brent $92.94. The WMO "
         "says the strongest El Niño since records began in 1950 will run "
         "into 2027."),
    ]
    col_w = (W - 2 * mx - 24) // 2
    row_h = 138
    gx, gy = mx, y
    for i, (kicker, head, body) in enumerate(stories):
        x = gx + (i % 2) * (col_w + 24)
        yy = gy + (i // 2) * row_h
        d.text((x, yy), kicker, font=font(SANS_B, 15), fill=RED)
        yy += 22
        yy = draw_wrapped(d, x, yy, head, font(SANS_B, 20),
                          col_w, INK, 25)
        yy += 2
        draw_wrapped(d, x, yy, body, font(SANS, 15), col_w, (50, 50, 50), 20)
    y = gy + 2 * row_h + 2

    # ---- Also today strip ----
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 10
    d.text((mx, y), "ALSO TODAY", font=font(SANS_B, 16), fill=RED)
    y += 24
    y = draw_wrapped(
        d, mx, y,
        "Prosecutors seek 5 years for ex-Trump adviser John Bolton, sentenced "
        "today  •  Mexico arrests 13 officials in \u201cOperation Enjambre\u201d  •  "
        "UAE quits the Quad on Sudan  •  EU agrees a 30,000-place asylum pool.",
        font(SANS, 16), W - 2 * mx, (50, 50, 50), 21)

    # ---- Footer ----
    d.rectangle([0, H - 44, W, H], fill=NAVY)
    d.text((mx, H - 33),
           "Sources: Reuters • AP • Al Jazeera • Euronews • BBC — all events of 4 Dec 2026",
           font=font(SANS, 15), fill=(220, 220, 220))

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
