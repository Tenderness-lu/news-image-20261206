#!/usr/bin/env python3
"""Draw the 6 Dec 2026 front page: 1024x1024, supersampled 2x."""
from PIL import Image, ImageDraw, ImageFont
import math

S = 2
W = H = 1024 * S
CREAM = (247, 241, 227)
INK = (24, 28, 38)
RED = (178, 34, 44)
TEAL = (0, 105, 110)
GOLD = (201, 138, 20)
NAVY = (18, 42, 74)
GREEN = (28, 110, 62)
PURPLE = (92, 52, 130)
GREY = (86, 90, 98)
WHITE = (255, 253, 248)
ORANGE = (232, 116, 28)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def f(path, size):
    return ImageFont.truetype(path, size * S)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def rect(x, y, w, h, fill=None, outline=None, width=1, radius=0):
    box = [x*S, y*S, (x+w)*S, (y+h)*S]
    if radius:
        d.rounded_rectangle(box, radius=radius*S, fill=fill, outline=outline, width=width*S)
    else:
        d.rectangle(box, fill=fill, outline=outline, width=width*S)

def line(x1, y1, x2, y2, fill=INK, width=2):
    d.line([x1*S, y1*S, x2*S, y2*S], fill=fill, width=width*S)

def text(x, y, s, font, fill=INK, anchor="la", spacing=4):
    d.multiline_text((x*S, y*S), s, font=font, fill=fill, anchor=anchor, spacing=spacing*S)

def wrap(s, font, max_w):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if d.textlength(trial, font=font) <= max_w * S:
            cur = trial
        else:
            lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return "\n".join(lines)

def body(x, y, s, max_w, size=19, fill=(52, 56, 66), lh=25):
    font = f(SANS, size)
    t = wrap(s, font, max_w)
    text(x, y, t, font, fill, spacing=lh - size)
    return y + lh * (t.count("\n") + 1)

# ---------- masthead ----------
rect(0, 0, 1024, 14, fill=RED)
text(512, 26, "SUNDAY  •  6 DECEMBER 2026  •  WORLD NEWS IN ONE PAGE",
     f(SANS_B, 21), RED, anchor="ma")
text(512, 52, "The Sunday World", f(SERIF_B, 74), INK, anchor="ma")
line(36, 142, 988, 142, INK, 4)
line(36, 150, 988, 150, INK, 1)

# ---------- lead: Hormuz ----------
text(36, 164, "GULF WAR  •  STRAIT OF HORMUZ", f(SANS_B, 17), RED)
text(36, 188, wrap("Five tankers burn in Hormuz as Gulf war widens",
                   f(SERIF_B, 42), 590), f(SERIF_B, 42), INK, spacing=4)
y = body(36, 340,
         "Iran says five oil tankers exploded and caught fire on Saturday "
         "evening in the eastern Strait of Hormuz during ship-to-ship crude "
         "transfers on “unauthorised routes”, trackers off. UK monitors "
         "logged four tanker incidents off the UAE in two days. Washington "
         "is probing whether friendly fire downed its F-16 near Hormuz — "
         "the pilot was plucked from the sea by a drone boat.", 590, 17, lh=22)
# illustration: burning tanker + jet
rect(660, 170, 328, 292, fill=(26, 44, 72), radius=10)
rect(660, 392, 328, 70, fill=(16, 92, 120))
for i in range(6):
    x = 678 + i * 52
    d.arc([x*S, 402*S, (x+34)*S, 422*S], 180, 360, fill=(150, 205, 225), width=3*S)
d.polygon([(700*S, 392*S), (948*S, 392*S), (922*S, 424*S), (724*S, 424*S)], fill=(52, 56, 66))
rect(716, 368, 200, 24, fill=(140, 44, 40))
rect(880, 330, 44, 62, fill=(225, 220, 205))
rect(888, 340, 28, 12, fill=NAVY)
for cx, hh, col in [(742, 74, ORANGE), (786, 104, RED), (828, 82, ORANGE), (862, 58, GOLD)]:
    d.polygon([((cx-20)*S, 372*S), (cx*S, (372-hh)*S), ((cx+20)*S, 372*S)], fill=col)
    d.polygon([((cx-10)*S, 372*S), (cx*S, (372-hh*0.55)*S), ((cx+10)*S, 372*S)], fill=(250, 205, 80))
for cx, cy, r in [(770, 238, 26), (812, 214, 32), (858, 196, 24)]:
    d.ellipse([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S], fill=(120, 126, 138))
d.arc([676*S, 176*S, 830*S, 330*S], 200, 320, fill=(240, 190, 60), width=3*S)
d.polygon([(818*S, 252*S), (842*S, 268*S), (812*S, 274*S)], fill=(240, 190, 60))
text(824, 438, "tankers ablaze off Fujairah", f(SANS, 15), (200, 214, 230), anchor="ma")
line(36, 478, 988, 478, INK, 2)

# ---------- 2x2 grid ----------
cards = [
    dict(x=36, y=492, col=NAVY, kick="AMERICAS  •  FORT HOOD, TEXAS",
         head="Fort Hood shooter executed by firing squad",
         txt="Nidal Hasan, who killed 13 soldiers in 2009, was shot at 1:17pm "
             "Saturday by a 14-soldier volunteer squad — the first US military "
             "firing squad since 1945. Trump: “an Act of Justice.”"),
    dict(x=524, y=492, col=TEAL, kick="MIDDLE EAST  •  JERUSALEM",
         head="Eisenkot's deadline: Israel government due today",
         txt="His mandate expires Sunday. Six of Bennett's lawmakers have "
             "defected to Eisenkot's Yashar — 27 seats, level with Netanyahu's "
             "Likud. He is expected to declare a government by tonight."),
    dict(x=36, y=694, col=RED, kick="SPORT  •  ABU DHABI, UAE",
         head="F1 finale today: champion Antonelli chases 11th win",
         txt="Yas Marina, 13:00 UTC. Verstappen hunts a record sixth Abu Dhabi "
             "victory; Red Bull and McLaren start level on 456 points in the "
             "fight for third, worth some €10 million."),
    dict(x=524, y=694, col=GREEN, kick="AFRICA  •  BANJUL, THE GAMBIA",
         head="Counting the marbles: Gambia result due tonight",
         txt="1.15 million voters dropped glass marbles into drums on Saturday. "
             "President Barrow seeks a third term against six rivals, led by "
             "Ousainou Darboe. Official results expected Sunday night."),
]
for c in cards:
    rect(c["x"], c["y"], 464, 188, fill=WHITE, outline=(205, 198, 180), width=1, radius=8)
    rect(c["x"], c["y"], 464, 10, fill=c["col"], radius=4)
    text(c["x"] + 18, c["y"] + 20, c["kick"], f(SANS_B, 15), c["col"])
    hf = f(SERIF_B, 26)
    ht = wrap(c["head"], hf, 428)
    text(c["x"] + 18, c["y"] + 44, ht, hf, INK, spacing=3)
    n = ht.count("\n") + 1
    body(c["x"] + 18, c["y"] + 42 + n * 32 + 4, c["txt"], 428, 16, lh=21)

# ---------- ticker ----------
rect(36, 896, 952, 84, fill=NAVY, radius=8)
text(56, 908, "ALSO TODAY", f(SANS_B, 17), (240, 190, 60))
ticker = ("Doha Forum closes: 6,750 delegates, Iran calls US bases “legitimate targets”  •  "
          "Pakistan mine attack ends: 8 hostages dead  •  26 die in Fujian tunnel fire  •  "
          "150 corgis in Christmas jumpers parade in London")
body(56, 932, ticker, 912, 16, fill=WHITE, lh=21)

img = img.resize((1024, 1024), Image.LANCZOS)
img.quantize(colors=128, method=Image.MEDIANCUT, dither=Image.NONE).save("entry.png", optimize=True)
import os
print("entry.png", img.size, os.path.getsize("entry.png"))
