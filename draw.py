#!/usr/bin/env python3
"""Render 'The World in One Day — Saturday 5 December 2026' as a 1024x1024
front page. Deterministic: fixed text and layout, no randomness, no network.
Run: python3 draw.py  -> writes entry.png next to this script."""

import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
NAVY = (24, 48, 88)
GREY = (90, 86, 78)
RULE = (120, 112, 96)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(d, x, y, text, f, max_w, leading, color=INK, max_lines=None):
    lines = wrap(d, text, f, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def rule(d, x0, x1, y, width=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 10], fill=RED)
rule(d, 28, 996, 16, 2)
d.text((28, 26), "THE WORLD IN ONE DAY", font=font(SERIF_B, 62), fill=INK)
d.text((28, 96), "SATURDAY, 5 DECEMBER 2026", font=font(SANS_B, 24), fill=RED)
d.text((640, 100), "THE DAY'S NEWS IN ONE PICTURE", font=font(SANS, 17), fill=GREY)
rule(d, 28, 996, 128, 3)

# ---------------------------------------------------------------- lead story
# Left column: text. Right column: drawn scene.
d.text((28, 144), "UNITED STATES  •  TEXAS", font=font(SANS_B, 19), fill=RED)
y = 172
y = para(d, 28, y, "FIRING SQUAD", font(SERIF_B, 54), 600, 56)
y = para(d, 28, y, "AT FORT HOOD", font(SERIF_B, 54), 600, 56)
y += 6
y = para(d, 28, y,
         "Supreme Court clears the way for today's execution — the first by "
         "the US military in 65 years.",
         font(SERIF_B, 22), 600, 28)
y += 8
y = para(d, 28, y,
         "The Supreme Court refused on Friday to halt the execution of former "
         "Army Maj. Nidal Hasan, clearing the way for a firing squad at 1 p.m. "
         "today at Fort Hood, Texas. Hasan killed 13 soldiers in the 2009 attack "
         "on the base.",
         font(SERIF, 19), 600, 25, max_lines=4)
y += 6
y = para(d, 28, y,
         "First since 1961. First firing squad since 1945.",
         font(SERIF_B, 19), 600, 25, max_lines=1)

# Scene panel, right column: flag, base gate, clock at 1 o'clock.
sx, sy, sw, sh = 664, 144, 332, 316
d.rectangle([sx, sy, sx + sw, sy + sh], outline=INK, width=2)
# sky
d.rectangle([sx + 2, sy + 2, sx + sw - 2, sy + 190], fill=(214, 226, 238))
# sun
d.ellipse([sx + 252, sy + 22, sx + 296, sy + 66], fill=(232, 178, 60))
# distant hills
d.polygon([(sx + 2, sy + 190), (sx + 90, sy + 138), (sx + 180, sy + 190)],
          fill=(158, 172, 150))
d.polygon([(sx + 120, sy + 190), (sx + 230, sy + 128), (sx + 330, sy + 190)],
          fill=(140, 156, 138))
# ground
d.rectangle([sx + 2, sy + 190, sx + sw - 2, sy + sh - 2], fill=(196, 182, 148))
# base buildings
d.rectangle([sx + 16, sy + 148, sx + 96, sy + 190], fill=(120, 110, 96))
d.rectangle([sx + 108, sy + 128, sx + 168, sy + 190], fill=(96, 88, 78))
for wx in (sx + 26, sx + 46, sx + 66):
    d.rectangle([wx, sy + 158, wx + 12, sy + 172], fill=(247, 243, 234))
for wx in (sx + 118, sx + 138):
    d.rectangle([wx, sy + 140, wx + 12, sy + 154], fill=(247, 243, 234))
# flagpole + US flag
d.rectangle([sx + 236, sy + 52, sx + 240, sy + 190], fill=(60, 60, 60))
d.ellipse([sx + 233, sy + 47, sx + 243, sy + 57], fill=(200, 170, 40))
fx, fy = sx + 242, sy + 56
for i in range(7):
    col = (178, 34, 34) if i % 2 == 0 else (247, 243, 234)
    d.rectangle([fx, fy + i * 8, fx + 74, fy + i * 8 + 8], fill=col)
d.rectangle([fx, fy, fx + 32, fy + 32], fill=(24, 48, 88))
for r in range(3):
    for c in range(4):
        d.ellipse([fx + 4 + c * 7, fy + 4 + r * 9, fx + 7 + c * 7, fy + 7 + r * 9],
                  fill=(247, 243, 234))
# clock showing 1 o'clock
cx, cy, cr = sx + 52, sy + 252, 34
d.ellipse([cx - cr, cy - cr, cx + cr, cy + cr], fill=(247, 243, 234),
          outline=INK, width=3)
d.line([(cx, cy), (cx, cy - cr + 8)], fill=INK, width=3)
d.line([(cx, cy), (cx + cr - 12, cy - 6)], fill=INK, width=3)
d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=INK)
d.text((sx + 100, cy - 12), "1 P.M. TODAY", font=font(SANS_B, 22), fill=INK)
d.text((sx + 100, cy + 14), "Fort Hood, Texas", font=font(SERIF, 18), fill=INK)
# caption under scene
d.text((sx, sy + sh + 8), "The base where Hasan killed 13 in 2009.",
       font=font(SERIF, 15), fill=GREY)

rule(d, 28, 996, 500, 2)

# ---------------------------------------------------------------- markets row
d.text((28, 516), "MARKETS", font=font(SANS_B, 19), fill=RED)
para(d, 28, 544, "BITCOIN BELOW", font(SERIF_B, 44), 580, 46)
para(d, 28, 590, "$50,000", font(SERIF_B, 44), 580, 46)
para(d, 28, 648,
     "The coin fell under $50,000 for the first time since August 2024 — down "
     "more than 60% from its October 2025 peak near $126,000 — after US warnings "
     "that AI advances could threaten the cryptography securing digital assets.",
     font(SERIF, 18), 580, 24, max_lines=4)

# Chart panel, right: price plunge from $126k to $49k.
cx0, cy0, cw, ch = 640, 516, 356, 196
d.rectangle([cx0, cy0, cx0 + cw, cy0 + ch], outline=INK, width=2)
d.text((cx0 + 10, cy0 + 8), "$126,000  OCT 2025", font=font(SANS_B, 15), fill=GREY)
d.text((cx0 + 10, cy0 + ch - 26), "$49,000  TODAY", font=font(SANS_B, 15), fill=RED)
pts = [(cx0 + 14, cy0 + 34), (cx0 + 80, cy0 + 52), (cx0 + 150, cy0 + 74),
       (cx0 + 210, cy0 + 96), (cx0 + 260, cy0 + 128), (cx0 + 310, cy0 + 158),
       (cx0 + 342, cy0 + 168)]
d.line(pts, fill=RED, width=4, joint="curve")
for (px, py) in pts:
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED)
d.text((cx0 + 300, cy0 + 40), "–60%", font=font(SANS_B, 20), fill=RED)

rule(d, 28, 996, 730, 2)

# ---------------------------------------------------------------- four stories
def story(x, y, w, kicker, headline, body):
    d.text((x, y), kicker, font=font(SANS_B, 16), fill=RED)
    y2 = para(d, x, y + 24, headline, font(SERIF_B, 23), w, 27, max_lines=2)
    para(d, x, y2 + 4, body, font(SERIF, 16), w, 21, max_lines=3)
    return y


story(28, 746, 460, "MIDDLE EAST  •  LEBANON",
      "Grenade wounds three soldiers in Beirut",
      "A grenade and gunfire hit an army patrol on Beirut's airport road as "
      "Hezbollah supporters rallied for a \"Friday of Rage\" against the "
      "government's drive to disarm the group.")
story(536, 746, 460, "SPORT  •  WORLD CHESS",
      "Gukesh draws again; Sindarov keeps lead",
      "Game 9 of the World Chess Championship ends in a 41-move draw. "
      "Javokhir Sindarov still holds a two-point lead over D Gukesh.")
story(28, 862, 460, "INDIA  •  ECONOMY",
      "Reserve Bank lifts rate to 6%",
      "India's central bank raises its repo rate by 50 basis points to 6% "
      "to tame inflation — a surprise move that jolted markets.")
story(536, 862, 460, "EUROPE  •  UKRAINE WAR",
      "Berlin summons Russia's envoy",
      "Germany summons Moscow's ambassador after a drone strike damaged its "
      "embassy in Kyiv, where Russian airstrikes killed 25 people.")

# ---------------------------------------------------------------- footer ticker
d.rectangle([0, 958, W, H], fill=INK)
ticker = ("ALSO TODAY  •  BOLTON GETS SIX MONTHS  •  GONZÁLEZ BACK IN VENEZUELA  •  "
          "US JOBS FALL  •  FRANCE BACKS TESLA DRIVER TECH")
for tsize in (16, 15, 14, 13):
    tf = font(SANS_B, tsize)
    if d.textlength(ticker, font=tf) <= 968:
        break
d.text((28, 978), ticker, font=tf, fill=(247, 243, 234))

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
