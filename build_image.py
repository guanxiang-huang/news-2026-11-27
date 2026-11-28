#!/usr/bin/env python3
"""Build entry.png (1024x1024) for make.fun news-image-20261127.
Deterministic: no timestamps, no randomness, no network.
Requires Pillow only for this build step. The submitted main.py
needs only the Python standard library.
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/home/hatch/workspace/makefun/news-image-20261127/entry.png"

REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(draw, xy, text, fnt, max_w, fill, leading=4):
    x, y = xy
    total = 0
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
        total += fnt.size + leading
    return y

def tag(draw, x, y, text, bg):
    f = font(BOLD, 17)
    w = draw.textlength(text, font=f) + 20
    draw.rounded_rectangle([x, y, x + w, y + 28], radius=6, fill=bg)
    draw.text((x + 10, y + 4), text, font=f, fill="white")
    return w

def icon_eu(d, x, y, s):
    d.ellipse([x, y, x + s, y + s], fill="#1D4ED8")
    cx, cy, r = x + s / 2, y + s / 2, s * 0.32
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        d.ellipse([cx + r * math.cos(a) - 4, cy + r * math.sin(a) - 4,
                   cx + r * math.cos(a) + 4, cy + r * math.sin(a) + 4], fill="#FACC15")

def icon_tanker(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#C2410C")
    # hull
    d.polygon([(x + 12, y + 62), (x + s - 12, y + 62), (x + s - 22, y + 82), (x + 22, y + 82)], fill="white")
    d.rectangle([x + 22, y + 34, x + 48, y + 62], fill="white")
    d.rectangle([x + 54, y + 44, x + 78, y + 62], fill="#FED7AA")
    # waves
    for wx in (x + 14, x + 44, x + 74):
        d.arc([wx, y + 86, wx + 24, y + 100], 0, 180, fill="white", width=4)

def icon_drone(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#991B1B")
    cx, cy = x + s / 2, y + s / 2
    d.ellipse([cx - 16, cy - 10, cx + 16, cy + 10], fill="white")
    for dx, dy in ((-32, -28), (32, -28), (-32, 28), (32, 28)):
        d.line([cx, cy, cx + dx, cy + dy], fill="white", width=4)
        d.ellipse([cx + dx - 9, cy + dy - 5, cx + dx + 9, cy + dy + 5], fill="white")
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill="#991B1B")

def icon_storm(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#0F766E")
    d.ellipse([x + 18, y + 26, x + 52, y + 58], fill="white")
    d.ellipse([x + 40, y + 18, x + 78, y + 58], fill="white")
    d.ellipse([x + 26, y + 40, x + 66, y + 66], fill="white")
    d.polygon([(x + 52, y + 62), (x + 40, y + 88), (x + 52, y + 88), (x + 44, y + 104), (x + 64, y + 74), (x + 52, y + 74)], fill="#FACC15")

def icon_ballot(d, x, y, s):
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#166534")
    d.rectangle([x + 24, y + 52, x + s - 24, y + 92], fill="white")
    d.rectangle([x + 38, y + 38, x + s - 38, y + 52], fill="white")
    d.line([x + 40, y + 66, x + 50, y + 78, x + 72, y + 56], fill="#166534", width=6)

def icon_house(d, x, y, s):
    # Ballot box (Spain votes) — clearer at small size than a house glyph.
    d.rounded_rectangle([x, y, x + s, y + s], radius=14, fill="#6D28D9")
    d.rectangle([x + 16, y + 34, x + s - 16, y + s - 8], fill="white")
    d.rectangle([x + 24, y + 22, x + s - 24, y + 34], fill="white")
    d.line([x + 26, y + s - 26, x + 32, y + s - 18, x + 50, y + s - 38], fill="#6D28D9", width=5)

img = Image.new("RGB", (W, H), "#F7F3E8")
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 118], fill="#0F2A44")
d.text((28, 16), "THE WORLD IN ONE PAGE", font=font(BOLD, 46), fill="white")
d.text((28, 72), "FRIDAY  •  27 NOVEMBER 2026  •  WORLD NEWS", font=font(BOLD, 24), fill="#FACC15")
d.text((W - 28 - d.textlength("6 STORIES", font=font(BOLD, 24)), 72),
       "6 STORIES", font=font(BOLD, 24), fill="white")
d.rectangle([0, 118, W, 124], fill="#B42318")

def card(x, y, w, h, tag_text, tag_bg, headline, body, icon_fn, head_size=30, body_size=20):
    d.rounded_rectangle([x, y, x + w, y + h], radius=12, fill="white", outline="#D9D2BD", width=2)
    tag(d, x + 16, y + 14, tag_text, tag_bg)
    ix, iy, isz = x + 16, y + 52, 96
    icon_fn(d, ix, iy, isz)
    tx = x + 128
    tw = x + w - 16 - tx
    y2 = draw_wrapped(d, (tx, y + 52), headline, font(BOLD, head_size), tw, "#111827", leading=3)
    draw_wrapped(d, (tx, y2 + 6), body, font(REG, body_size), tw, "#374151", leading=4)

# Lead: EU
card(28, 140, 968, 208, "EUROPE  •  BRUSSELS", "#1D4ED8",
     "EU summit ends with no deal on the €45bn Ukraine loan",
     "24 of 27 states backed the loan. Talks resume 17–18 Dec. No deal either on the 2028–34 EU budget.",
     icon_eu, head_size=34, body_size=21)

# Row 2
card(28, 364, 476, 218, "MIDDLE EAST  •  HORMUZ", "#C2410C",
     "Tankers hit in the Strait of Hormuz",
     "Mines strike ships; Brent crude nears $96 — its first weekly gain in November.",
     icon_tanker, head_size=28, body_size=19)
card(520, 364, 476, 218, "MIDDLE EAST  •  KUWAIT", "#991B1B",
     "Drone strike in Kuwait kills 2 Italians",
     "Technicians at an air-defence site die. Kuwait and Italy blame Iran; Tehran denies it.",
     icon_drone, head_size=28, body_size=19)

# Row 3
card(28, 598, 476, 218, "AMERICAS  •  USA", "#0F766E",
     "Thanksgiving storm cuts power to 800,000+",
     "East Coast floods and 70 mph winds. Macy's parade postponed — a first in 100 years.",
     icon_storm, head_size=28, body_size=19)
card(520, 598, 476, 218, "PACIFIC  •  NEW ZEALAND", "#166534",
     "New Zealand left with a hung parliament",
     "Final count: Luxon's coalition 65 of 130 seats — one short. Opportunity (7) holds the balance.",
     icon_ballot, head_size=28, body_size=19)

# Bottom strip: Spain
d.rounded_rectangle([28, 832, 996, 962], radius=12, fill="#0F2A44")
tag(d, 44, 846, "EUROPE  •  SPAIN", "#6D28D9")
icon_house(d, 44, 884, 64)
d.text((124, 878), "SPAIN VOTES ON SUNDAY", font=font(BOLD, 24), fill="white")
d.text((124, 912), "Campaign ends 27 Nov; housing is the defining issue. Snap election on 29 Nov.",
       font=font(REG, 19), fill="#D1D5DB")

# Footer
d.text((28, 978), "Sources: Kyiv Post  •  Reuters / CNA  •  Al Jazeera  •  USA TODAY  •  RNZ  •  GeckoKnows",
       font=font(REG, 16), fill="#6B7280")

img.save(OUT, format="PNG", optimize=True)
print("wrote", OUT)
