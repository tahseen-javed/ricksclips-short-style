#!/usr/bin/env python3
"""Assets for video 37: sliced bread was once illegal in America (January 1943 ban on selling sliced loaves; New York shops warned
to stop slicing or face stern measures; families sawed every loaf by hand; the war ate everything - sliced loaves needed extra wax paper;
officials hoped to hold down bread prices; savings tiny, shoppers furious; the ban collapsed after seven weeks, bakers sliced again).
Bakery-breakfast-pop world (new palette): butter-yellow checker kitchen (hook + loop), navy-red 1943 government office, teal-pink dawn
New York bakery street, lilac-plum evening home, steel-blue war factory with orange furnace glow, mint pantry, cream-cherry grocery,
coral-sunset town square, golden brick-oven bakery. Accent hot cobalt #2f8bff. Star: the sliced loaf with a face.
Cute cast (new): baker Gus (pleated toque, baker jacket + flour apron), official Otis (olive garrison cap, 1943 uniform + clipboard),
mom Mae (red polka kerchief, blue polka dress), kid Pip (ginger ponytail, freckles).
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from v37_assets import *

ROOT = B.ROOT
COB, BUT, CRUST, CRUMB, NAVY, PRED, TEAL, PINK, LIL, STEEL, ORG, MINT, CHER, CORAL, GOLD = (47, 139, 255, 255), (255, 214, 90, 255), (196, 120, 50, 255), (255, 236, 190, 255), (30, 50, 110, 255), (220, 50, 60, 255), (40, 180, 170, 255), (255, 140, 170, 255), (150, 110, 200, 255), (70, 100, 140, 255), (255, 140, 40, 255), (150, 230, 200, 255), (210, 40, 70, 255), (255, 130, 100, 255), (240, 190, 70, 255)
LA.NEW.update({
    'gus': dict(sk=1, style='curly', hair=(40, 30, 30, 255), suit=(250, 250, 250, 255), shade=(220, 220, 230, 255), body='baker', acc=COB, xhat='toque', hatc=WT, freckles=1),
    'otis': dict(sk=0, style='slick', hair=(90, 60, 40, 255), suit=(110, 120, 70, 255), shade=(90, 100, 56, 255), body='official', acc=PRED, xhat='garrison', hatc=(100, 110, 64, 255), glasses=1),
    'mae': dict(sk=2, style='bob', hair=(60, 40, 30, 255), suit=(60, 110, 200, 255), shade=(46, 90, 170, 255), body='polka', acc=PRED, band=COB, xhat='kerchief', hatc=PRED),
    'pip': dict(sk=0, style='pony', hair=(230, 120, 50, 255), suit=(120, 210, 170, 255), shade=(96, 180, 144, 255), body='plain', acc=COB, freckles=1),
})


def slices(d, x0, x1, ytop, ybot, n, step=0.16):           # a sliced loaf: classic puffy slice shapes fanned back-right; returns the front slice centre
    sw = (x1 - x0) / (1 + (n - 1) * step); h = ybot - ytop
    for k in range(n - 1, -1, -1):
        xa, yt = x0 + k * sw * step, ytop - k * 14; i = sw * 0.09
        d.rrect(xa, yt + h * 0.28, xa + sw, yt + h, sw * 0.12, fill=CRUST, outline=LINE, width=12); d.ellipse(xa + sw * 0.5, yt + h * 0.3, sw * 0.56, h * 0.3, fill=CRUST, outline=LINE, width=12)
        d.rect(xa + 8, yt + h * 0.28, xa + sw - 8, yt + h * 0.45, CRUST)
        if k == 0: d.rrect(xa + i, yt + h * 0.3, xa + sw - i, yt + h - i, sw * 0.08, fill=CRUMB); d.ellipse(xa + sw * 0.5, yt + h * 0.3 + i * 0.4, sw * 0.56 - i, h * 0.3 - i, fill=CRUMB); [d.dot(xa + sw * a_, yt + h * b_, sw * 0.025, (240, 214, 160, 255)) for a_, b_ in ((0.3, 0.45), (0.6, 0.38), (0.7, 0.7), (0.35, 0.8), (0.5, 0.6))]
        else: d.stroke([(xa + sw * 0.08, yt + h * 0.2), (xa + sw * 0.08, yt + h - 16)], (240, 190, 120, 255), 8)
    return x0 + sw / 2, ytop + h * 0.55


def loaf(face='default'):                                    # the star: a sliced loaf with a face (illegal: tape + handcuffs; crown; sad)
    d = Draw(1500, 1100); fx_, fy_ = slices(d, 120, 1380, 200, 1000, 6); eyes(d, fx_, fy_, 0.85, {'illegal': 'shocked', 'crown': 'happy', 'sad': 'sad'}.get(face, 'happy'))
    if face == 'illegal':
        d.poly([(40, 560), (1460, 330), (1460, 460), (40, 690)], fill=(255, 220, 40, 255), outline=LINE, width=10)
        for k in range(3): d.text(300 + k * 450, 590 - k * 74, 'ILLEGAL', 92, LINE)
        for x in (1080, 1260): d.ellipse(x, 960, 90, 70, outline=(150, 156, 170, 255), width=30); d.ellipse(x, 960, 90, 70, outline=LINE, width=6)
        d.stroke([(1170, 960), (1170, 960)], LINE, 20)
    if face == 'crown':
        d.poly([(fx_ - 190, 170), (fx_ - 150, 30), (fx_ - 70, 120), (fx_, 0), (fx_ + 70, 120), (fx_ + 150, 30), (fx_ + 190, 170)], fill=GOLD, outline=LINE, width=12); [d.text(x, y, '*', 140, (255, 240, 120, 255), stroke=6, stroke_fill=LINE) for x, y in ((140, 200), (1360, 220), (120, 820), (1390, 780))]
    return d.out()


def order(face='default'):                                   # the government order: NO SLICED LOAVES (stamped: BANNED)
    d = Draw(1100, 1400); d.rrect(120, 80, 980, 1320, 24, fill=(250, 246, 232, 255), outline=LINE, width=14); d.dot(550, 230, 90, NAVY); d.text(550, 230, '*', 150, WT)
    d.text(550, 400, 'GOVERNMENT', 96, NAVY); d.text(550, 500, 'ORDER', 120, NAVY); d.stroke([(200, 580), (900, 580)], PRED, 12)
    d.text(550, 700, 'NO SLICED', 110, LINE); d.text(550, 830, 'LOAVES', 120, LINE); d.text(550, 960, 'JAN 1943', 84, PRED); [d.stroke([(220, y), (880, y)], (210, 200, 180, 255), 12) for y in (1060, 1120, 1180)]
    if face == 'stamped': s_ = stamp('BANNED!', 760, PRED, 150, -10); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(170 * 3), int(560 * 3)))
    return d.out()


def letter():                                                # the warning letter to New York shops
    d = Draw(1200, 1300); d.rrect(100, 80, 1100, 1220, 24, fill=WT, outline=LINE, width=14); d.rrect(100, 80, 1100, 280, 24, fill=PRED, outline=LINE, width=14); d.text(600, 180, 'WARNING!', 130, WT, stroke=6, stroke_fill=LINE)
    d.text(600, 420, 'STOP', 150, LINE); d.text(600, 570, 'SLICING', 150, PRED, stroke=5, stroke_fill=LINE); d.text(600, 730, 'OR FACE STERN', 84, NAVY); d.text(600, 840, 'MEASURES!', 100, NAVY)
    eyes(d, 600, 1040, 0.5, 'shocked'); return d.out()


def shop():                                                  # New York bakery storefront with sliced loaves in the window
    d = Draw(1500, 1300); d.rect(120, 300, 1380, 1260, (250, 236, 220, 255)); d.rrect(120, 300, 1380, 1260, 4, outline=LINE, width=14)
    d.rrect(160, 120, 1340, 320, 30, fill=TEAL, outline=LINE, width=14); d.text(750, 220, 'BAKERY', 150, WT, stroke=6, stroke_fill=LINE)
    for k in range(7): d.poly([(120 + k * 180, 330), (300 + k * 180, 330), (270 + k * 180, 460), (150 + k * 180, 460)], fill=(PINK if k % 2 else WT), outline=LINE, width=8)
    d.rrect(200, 560, 900, 1000, 20, fill=(200, 236, 250, 255), outline=LINE, width=12); slices(d, 260, 840, 660, 960, 5); d.rrect(1000, 560, 1300, 1260, 16, fill=(150, 90, 60, 255), outline=LINE, width=12); d.dot(1250, 920, 16, GOLD)
    eyes(d, 550, 820, 0.4, 'shocked'); return d.out()


def saw():                                                   # sawing a whole loaf by hand: big cute bread knife, crumbs flying
    d = Draw(1500, 1000); d.rrect(100, 760, 1400, 900, 30, fill=(200, 150, 100, 255), outline=LINE, width=12)
    d.rrect(260, 380, 1240, 780, 160, fill=CRUST, outline=LINE, width=14); d.stroke([(700, 380), (700, 780)], LINE, 10)
    d.poly([(560, 100), (1320, 300), (1300, 380), (540, 190)], fill=(210, 216, 228, 255), outline=LINE, width=10); [d.poly([(600 + k * 60, 180 + k * 16), (630 + k * 60, 210 + k * 16), (650 + k * 60, 186 + k * 16)], fill=LINE) for k in range(11)]
    d.rrect(1270, 270, 1460, 400, 40, fill=(150, 90, 50, 255), outline=LINE, width=10)
    r = np.random.RandomState(2); [d.dot(r.randint(560, 900), r.randint(200, 360), r.randint(8, 18), CRUMB) for _ in range(24)]; eyes(d, 980, 600, 0.6, 'shocked'); return d.out()


def war(face='default'):                                     # THE WAR: a round hungry machine gulping wax paper rolls, cans and tires (cute)
    d = Draw(1500, 1300); d.rrect(260, 260, 1240, 1180, 200, fill=(120, 140, 170, 255), outline=LINE, width=16); d.rrect(420, 120, 1080, 300, 40, fill=PRED, outline=LINE, width=14); d.text(750, 210, 'THE WAR', 120, WT, stroke=6, stroke_fill=LINE)
    [d.dot(x, 340, 22, (200, 210, 225, 255)) for x in (360, 1140)]; eyes(d, 750, 560, 0.8, 'happy')
    d.ellipse(750, 880, 260, 180 if face == 'eat' else 70, fill=(80, 20, 40, 255), outline=LINE, width=14)
    if face == 'eat':
        for k, (x, y) in enumerate(((560, 860), (750, 820), (940, 870))):
            if k == 0: d.rrect(x - 70, y - 60, x + 70, y + 60, 30, fill=WT, outline=LINE, width=8)
            elif k == 1: d.rrect(x - 60, y - 70, x + 60, y + 70, 14, fill=(200, 200, 210, 255), outline=LINE, width=8)
            else: d.ellipse(x, y, 70, 70, outline=LINE, width=34)
    for x, y in ((130, 700), (1370, 640), (180, 1000), (1330, 980)): d.text(x, y, '*', 120, ORG, stroke=5, stroke_fill=LINE)
    return d.out()


def wax(face='default'):                                     # a roll of wax paper with a face wrapping fresh slices
    d = Draw(1500, 1000); d.poly([(560, 380), (1400, 300), (1400, 820), (560, 760)], fill=(250, 250, 240, 220), outline=LINE, width=10); slices(d, 760, 1300, 360, 760, 4)
    d.poly([(560, 380), (1400, 300), (1400, 560), (560, 560)], fill=(255, 255, 250, 150))
    d.ellipse(400, 570, 220, 220, fill=(250, 250, 240, 255), outline=LINE, width=14); d.ellipse(400, 570, 70, 70, fill=(200, 160, 110, 255), outline=LINE, width=10); eyes(d, 400, 470, 0.45, 'happy')
    if face == 'fresh': [d.text(x, y, '*', 130, (120, 230, 255, 255), stroke=5, stroke_fill=LINE) for x, y in ((700, 220), (1100, 180), (1440, 240), (900, 900))]
    return d.out()


def tag():                                                   # the bread price tag pushed down by a big arrow
    d = Draw(1300, 1200); d.poly([(300, 200), (1100, 200), (1200, 600), (1100, 1000), (300, 1000)], fill=CRUMB, outline=LINE, width=14); d.dot(1060, 600, 46, WT); d.ellipse(1060, 600, 46, 46, outline=LINE, width=10)
    d.text(650, 380, 'BREAD', 130, CRUST); d.text(650, 520, 'PRICES', 130, CRUST); d.poly([(560, 640), (760, 640), (760, 760), (840, 760), (660, 960), (480, 760), (560, 760)], fill=COB, outline=LINE, width=12)
    eyes(d, 360, 800, 0.4, 'happy'); return d.out()


def tiny():                                                  # the savings: a huge magnifying glass over a teeny coin
    d = Draw(1300, 1200); d.stroke([(900, 820), (1200, 1120)], (150, 90, 50, 255), 70); d.dot(600, 520, 420, (210, 240, 255, 200)); d.ellipse(600, 520, 420, 420, outline=LINE, width=40)
    d.ellipse(600, 520, 400, 400, outline=GOLD, width=16); d.dot(600, 600, 46, GOLD); d.ellipse(600, 600, 46, 46, outline=LINE, width=8); d.text(600, 340, 'SAVINGS', 110, LINE)
    d.ellipse(470, 380, 90, 40, fill=(255, 255, 255, 140)); eyes(d, 600, 760, 0.3, 'sad'); return d.out()


def crowd(face='default'):                                   # furious shoppers: tiny chibis with protest signs, cute angry faces + steam
    d = Draw(1800, 1100); r = np.random.RandomState(6)
    for k in range(14):
        x, y = 140 + (k % 7) * 250 + (k // 7) * 110, 560 + (k // 7) * 260 + (k % 2) * 24; col = (COB, PRED, TEAL, LIL, ORG, PINK, MINT)[k % 7]
        if k % 3 == 0: d.stroke([(x + 70, y + 40), (x + 70, y - 250)], (150, 100, 60, 255), 12); d.rrect(x - 30, y - 400, x + 190, y - 240, 14, fill=WT, outline=LINE, width=8); d.text(x + 80, y - 350, 'WE WANT', 40, LINE); d.text(x + 80, y - 290, 'SLICED!', 46, PRED)
        d.rrect(x - 52, y + 34, x + 52, y + 200, 36, fill=col, outline=LINE, width=8); d.dot(x, y, 66, (255, 222, 196, 255)); d.ellipse(x, y, 66, 66, outline=LINE, width=8)
        d.stroke([(x - 34, y - 20), (x - 8, y - 8)], LINE, 8); d.stroke([(x + 34, y - 20), (x + 8, y - 8)], LINE, 8); d.dot(x - 20, y + 6, 9, LINE); d.dot(x + 20, y + 6, 9, LINE)
        d.arc(x, y + 44, 16, 10, 200, 340, LINE, 6); d.dot(x - 40, y + 26, 10, (255, 140, 140, 255)); d.dot(x + 40, y + 26, 10, (255, 140, 140, 255))
        if k % 2: [d.dot(x + 60 + j * 16, y - 70 - j * 22, 14 - j * 3, (255, 255, 255, 220)) for j in range(3)]
    return d.out()


def bansign(face='default'):                                 # the BAN made of bread-slice dominoes (fall: toppled, crumbs, dizzy)
    d = Draw(1600, 1100)
    if face == 'fall':
        for k in range(5): x = 260 + k * 230; d.poly([(x - 20, 900), (x + 220, 760 + k * 6), (x + 260, 840 + k * 6), (x + 20, 980)], fill=CRUST, outline=LINE, width=12)
        d.text(800, 400, 'BAN', 260, (200, 200, 210, 255), stroke=8, stroke_fill=LINE); d.stroke([(560, 300), (1040, 500)], PRED, 30); eyes5(d, 800, 650, 0.6, 'dizzy')
        r = np.random.RandomState(3); [d.dot(r.randint(200, 1400), r.randint(700, 1040), r.randint(8, 18), CRUMB) for _ in range(30)]
    else:
        for k in range(5): x = 260 + k * 250; d.rrect(x, 420, x + 160, 980, 30, fill=CRUST, outline=LINE, width=12); d.rect(x + 18, 440, x + 142, 960, CRUMB)
        d.rrect(420, 120, 1180, 380, 30, fill=PRED, outline=LINE, width=14); d.text(800, 250, 'BAN', 220, WT, stroke=8, stroke_fill=LINE); eyes(d, 800, 700, 0.55, 'happy')
    return d.out()


def flag():                                                  # the government building quietly waving a white flag
    d = Draw(1300, 1300); d.rect(240, 700, 1060, 1200, (240, 236, 226, 255)); d.rrect(240, 700, 1060, 1200, 4, outline=LINE, width=12); [d.rect(x, 760, x + 50, 1160, WT) for x in range(300, 1020, 120)]
    [d.stroke([(x, 760), (x, 1160)], LINE, 6) for x in range(300, 1020, 120)]; d.chord(650, 700, 300, 260, 180, 360, fill=(240, 236, 226, 255), outline=LINE, width=12)
    d.stroke([(650, 440), (650, 120)], (120, 120, 130, 255), 16); d.poly([(650, 130), (1000, 170), (960, 260), (1010, 330), (650, 300)], fill=WT, outline=LINE, width=10); eyes5(d, 650, 1000, 0.5, 'sleepy'); return d.out()


def slicer(face='default'):                                  # bread slicing machine: a loaf goes in, slices fly out (go: confetti)
    d = Draw(1600, 1200); d.rrect(300, 300, 1100, 1000, 60, fill=COB, outline=LINE, width=16); d.rrect(380, 380, 1020, 640, 30, fill=(200, 230, 255, 255), outline=LINE, width=12)
    [d.stroke([(430 + k * 70, 400), (430 + k * 70, 620)], (150, 160, 180, 255), 10) for k in range(9)]; d.rrect(1100, 760, 1560, 840, 20, fill=(70, 70, 80, 255), outline=LINE, width=10)
    eyes(d, 700, 820, 0.6, 'happy'); [d.dot(x, 1040, 50, (60, 60, 70, 255)) for x in (420, 980)]
    for k in range(4): x = 1180 + k * 100; d.rrect(x, 600 - (k * 60 if face == 'go' else 0), x + 60, 760 - (k * 60 if face == 'go' else 0), 20, fill=CRUMB, outline=LINE, width=8)
    if face == 'go': r = np.random.RandomState(4); [d.rrect(x, y, x + 34, y + 18, 6, fill=(COB, PRED, BUT, TEAL)[i % 4]) for i, (x, y) in enumerate(zip(r.randint(100, 1500, 26), r.randint(40, 300, 26)))]
    return d.out()


def trophy():                                                # BEST THING trophy topped by a sliced loaf
    d = Draw(1200, 1400); d.rrect(300, 1100, 900, 1300, 30, fill=(150, 90, 50, 255), outline=LINE, width=14); d.rrect(380, 1000, 820, 1110, 20, fill=GOLD, outline=LINE, width=12)
    d.chord(600, 560, 340, 440, 0, 180, fill=GOLD, outline=LINE, width=14); d.rect(560, 960, 640, 1010, GOLD); d.rrect(270, 540, 930, 600, 20, fill=GOLD, outline=LINE, width=12)
    for sg in (-1, 1): d.ellipse(600 + sg * 360, 700, 80, 120, outline=LINE, width=26)
    slices(d, 380, 820, 220, 540, 4); d.text(600, 760, 'BEST', 110, LINE); d.text(600, 880, 'THING', 100, LINE); eyes(d, 600, 410, 0.4, 'happy'); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def kitchen(path):                                           # butter-yellow kitchen: checker tile band, window with cornflower sky, jars, copper pans
    im = M.sky((255, 214, 90), (255, 240, 190), 1.0); d = Draw(W2, H2)
    for x in range(0, W2, 60):
        for y in (620, 680): d.rect(x, y + (30 if x // 60 % 2 else 0) - 30, x + 60, y + (30 if x // 60 % 2 else 0), (60, 120, 220, 255) if (x // 60 + y // 60) % 2 else WT)
    d.rrect(900, 120, 1500, 520, 20, fill=(120, 190, 255, 255), outline=WT, width=26); [d.dot(1000 + k * 90, 260 + (k % 2) * 30, 60, (255, 255, 255, 230)) for k in range(4)]; d.stroke([(1200, 120), (1200, 520)], WT, 18)
    for x0 in (200, 1700): d.rect(x0, 400, x0 + 500, 418, (180, 110, 60, 255)); [d.rrect(x0 + j * 100, 300, x0 + j * 100 + 70, 400, 16, fill=((255, 140, 170, 255), (120, 230, 200, 255), (255, 200, 80, 255))[j % 3], outline=LINE, width=5) for j in range(5)]
    for x in (300, 420, 2000, 2120): d.stroke([(x, 60), (x, 160)], LINE, 5); d.dot(x, 200, 48, (220, 130, 70, 255)); d.ellipse(x, 200, 48, 48, outline=LINE, width=6)
    fl(d, (230, 180, 120, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 320, 300, (255, 255, 230, 90), 60); im.convert('RGB').save(path)


def capitol(path):                                           # navy-red 1943 government office: poster stripes, star medallion, dome window, flags
    im = M.sky((30, 50, 110), (80, 110, 190), 1.0); d = Draw(W2, H2)
    for x0 in (0, 1960): [d.rect(x0 + k * 88, 0, x0 + k * 88 + 44, 940, PRED) for k in range(5)]
    d.rrect(900, 160, 1500, 640, 30, fill=(150, 190, 240, 255), outline=GOLD, width=20); d.chord(1200, 560, 180, 160, 180, 360, fill=WT); d.rect(1040, 560, 1360, 640, WT); d.stroke([(1200, 400), (1200, 330)], WT, 10)
    d.dot(600, 300, 120, GOLD); d.text(600, 300, '*', 200, NAVY); d.dot(1800, 300, 120, GOLD); d.text(1800, 300, '*', 200, NAVY)
    fl(d, (90, 60, 70, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 400, 260, (255, 240, 200, 80), 50); im.convert('RGB').save(path)


def nystreet(path):                                          # teal-pink dawn New York: skyline, lit windows, striped awnings, lamp posts
    im = M.sky((40, 170, 170), (255, 150, 180), 1.0); d = Draw(W2, H2)
    for x, h in ((0, 520), (260, 700), (520, 460), (760, 780), (1060, 560), (1300, 820), (1600, 520), (1860, 680), (2140, 600)):
        d.rect(x, 940 - h, x + 240, 940, (60, 80, 120, 255)); [d.rect(x + 30 + j * 60, 940 - h + 40 + i * 70, x + 60 + j * 60, 940 - h + 80 + i * 70, (255, 220, 140, 255) if (i + j + x) % 3 else (90, 110, 150, 255)) for i in range(h // 90) for j in range(3)]
    for x in range(100, W2, 600): [d.poly([(x + k * 60, 760), (x + k * 60 + 60, 760), (x + k * 60 + 50, 820), (x + k * 60 + 10, 820)], fill=(PINK if k % 2 else WT)) for k in range(6)]
    for x in (500, 1900): d.stroke([(x, 940), (x, 560)], LINE, 14); d.dot(x, 540, 34, (255, 240, 180, 255))
    fl(d, (120, 110, 130, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 540, 120, (255, 230, 160, 110), 40) for x in (500, 1900)]; im.convert('RGB').save(path)


def home(path):                                              # lilac-plum evening home: moon window, curtains, frames, lamp glow
    im = M.sky((90, 60, 140), (200, 150, 220), 1.0); d = Draw(W2, H2); d.rrect(1500, 140, 2000, 560, 20, fill=(40, 40, 100, 255), outline=WT, width=20); d.dot(1820, 260, 60, (255, 250, 210, 255))
    for x in (1450, 1990): d.rrect(x - 50, 110, x + 50, 600, 40, fill=(255, 140, 170, 255), outline=LINE, width=6)
    for x, y in ((300, 250), (620, 320), (960, 230)): d.rrect(x, y, x + 200, y + 150, 10, fill=(255, 230, 180, 255), outline=(160, 110, 60, 255), width=14)
    d.stroke([(500, 0), (500, 260)], LINE, 5); d.chord(500, 320, 110, 70, 180, 360, fill=(255, 214, 90, 255), outline=LINE, width=6)
    fl(d, (150, 110, 140, 255)); im.alpha_composite(d.out()); CE.glow(im, 500, 360, 260, (255, 230, 150, 110), 60); im.convert('RGB').save(path)


def factory(path):                                           # steel-blue war factory: gears, pipes, conveyor, orange furnace glow
    im = M.sky((40, 60, 100), (100, 140, 190), 1.0); d = Draw(W2, H2)
    for x, y, r in ((300, 300, 160), (620, 200, 100), (1900, 280, 180), (2220, 520, 110)):
        d.dot(x, y, r, (90, 110, 150, 255)); [d.rect(x + r * math.cos(a) - 24, y + r * math.sin(a) - 24, x + r * math.cos(a) + 24, y + r * math.sin(a) + 24, (90, 110, 150, 255)) for a in np.linspace(0, 6.28, 9)]; d.dot(x, y, r * 0.35, (60, 70, 100, 255))
    for y in (120, 180): d.stroke([(800, y), (1700, y)], (130, 150, 180, 255), 30)
    for x in (1000, 1400): d.rrect(x - 110, 520, x + 110, 760, 30, fill=(60, 40, 40, 255), outline=LINE, width=10); d.rrect(x - 70, 600, x + 70, 740, 20, fill=ORG)
    d.rect(0, 820, W2, 860, (60, 60, 80, 255)); fl(d, (80, 90, 110, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 680, 200, (255, 150, 60, 130), 50) for x in (1000, 1400)]; im.convert('RGB').save(path)


def pantry(path):                                            # mint pantry: shelves with jars, bread boxes, paper rolls
    im = M.sky((120, 220, 190), (220, 250, 235), 1.0); d = Draw(W2, H2)
    for y in (300, 560, 800):
        d.rect(100, y, 2300, y + 20, (200, 150, 100, 255))
        for k in range(18): x = 140 + k * 120; (d.rrect(x, y - 130, x + 80, y, 18, fill=((255, 170, 190, 255), (255, 220, 120, 255), WT, (170, 210, 255, 255))[k % 4], outline=LINE, width=5) if k % 3 else d.ellipse(x + 40, y - 60, 40, 60, fill=WT, outline=LINE, width=5))
    fl(d, (140, 190, 170, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def grocery(path):                                           # cream-cherry grocery: aisles of colourful cans, blank hanging signs
    im = M.sky((255, 236, 220), (255, 210, 200), 1.0); d = Draw(W2, H2)
    for x0 in (80, 1460):
        for y in (360, 560, 760):
            d.rect(x0, y, x0 + 860, y + 20, CHER)
            for k in range(12): x = x0 + 20 + k * 70; d.rrect(x, y - 110, x + 56, y, 10, fill=(CHER, COB, BUT, TEAL)[(k + y // 200) % 4], outline=LINE, width=4); d.rect(x, y - 80, x + 56, y - 50, WT)
    for x in (600, 1800): d.stroke([(x, 0), (x, 120)], LINE, 5); d.rrect(x - 140, 120, x + 140, 220, 20, fill=CHER, outline=LINE, width=8)
    fl(d, (230, 200, 190, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def square(path):                                            # coral-sunset town square: clock tower, bunting, shop houses
    im = M.sky((255, 120, 100), (255, 200, 150), 1.0); d = Draw(W2, H2); d.dot(1900, 700, 160, (255, 230, 160, 255))
    d.rect(1060, 160, 1340, 940, (200, 120, 110, 255)); d.poly([(1040, 170), (1200, 40), (1360, 170)], fill=NAVY); d.dot(1200, 320, 90, WT); d.ellipse(1200, 320, 90, 90, outline=LINE, width=10); d.stroke([(1200, 320), (1200, 260)], LINE, 10); d.stroke([(1200, 320), (1250, 330)], LINE, 10)
    for x, h, c in ((0, 420, (240, 200, 160, 255)), (300, 520, (160, 200, 220, 255)), (620, 380, (250, 220, 120, 255)), (1500, 460, (200, 170, 230, 255)), (1840, 360, (160, 220, 180, 255)), (2120, 500, (250, 180, 160, 255))):
        d.rect(x, 940 - h, x + 280, 940, c); [d.rrect(x + 40 + j * 90, 940 - h + 60, x + 100 + j * 90, 940 - h + 140, 10, fill=(255, 240, 200, 255)) for j in range(3)]
    d.stroke([(0, 300), (600, 380), (1060, 300)], LINE, 4); [d.poly([(x, 330 + (x % 3) * 10), (x + 50, 330), (x + 25, 390)], fill=(PRED, WT, COB)[(x // 70) % 3]) for x in range(20, 1040, 70)]
    fl(d, (200, 140, 120, 255)); im.alpha_composite(d.out()); CE.glow(im, 1900, 700, 320, (255, 220, 160, 100), 60); im.convert('RGB').save(path)


def bakery(path):                                            # golden bakery: brick ovens with fire glow, loaf racks, flour sacks
    im = M.sky((230, 150, 60), (255, 220, 150), 1.0); d = Draw(W2, H2)
    for x0 in (200, 1700):
        d.rrect(x0, 300, x0 + 520, 900, 60, fill=(190, 90, 60, 255), outline=LINE, width=10); [d.stroke([(x0, y), (x0 + 520, y)], (150, 70, 50, 255), 6) for y in range(360, 900, 60)]
        d.chord(x0 + 260, 760, 170, 200, 180, 360, fill=(60, 30, 30, 255)); d.chord(x0 + 260, 760, 120, 120, 180, 360, fill=ORG)
    for y in (360, 600): d.rect(900, y, 1500, y + 16, (150, 100, 60, 255)); [d.rrect(920 + k * 120, y - 80, 1020 + k * 120, y, 40, fill=CRUST, outline=LINE, width=5) for k in range(5)]
    fl(d, (200, 150, 100, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 700, 220, (255, 160, 60, 130), 50) for x in (460, 1960)]; im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast6(('gus', 'otis', 'mae', 'pip'), faces=('happy', 'shocked'))
    st = lambda lines, n, drop=0: stopper_units(lines, n, face=(120, 190, 255, 255), side=(20, 60, 160, 255), plate=(255, 236, 190, 255), rim=(255, 120, 40, 255), drop=drop)
    L1 = ['SLICED BREAD', 'BANNED!']
    stop = {'w1': st(L1, 1, 70), 'w2': st(L1, 2, 70), 'w3': st(L1, 3, 90), 'default': st(L1, 3), 'esc': st(['BY THE GOVERNMENT', 'IN 1943?!'], 9), 'wait': st(['FOR HOW LONG?!', 'WAIT FOR IT...'], 9)}
    multi = dict(stop=stop, loaf={'default': loaf(), 'illegal': loaf('illegal'), 'crown': loaf('crown'), 'sad': loaf('sad')}, order={'default': order(), 'stamped': order('stamped')}, letter={'default': letter()},
                 shop={'default': shop()}, saw={'default': saw()}, war={'default': war(), 'eat': war('eat')}, wax={'default': wax(), 'fresh': wax('fresh')}, ptag={'default': tag()}, tiny={'default': tiny()},
                 mob={'default': crowd()}, ban={'default': bansign(), 'fall': bansign('fall')}, wflag={'default': flag()}, slicer={'default': slicer(), 'go': slicer('go')}, trophy={'default': trophy()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(nyc=stamp('NEW YORK SHOPS', 900, TEAL, 110, -3), byhand=stamp('BY HAND!', 700, LIL, 130, 3), eats=M.bigneon('THE WAR WAS', 'EATING EVERYTHING', 900, YEL, (255, 160, 80, 255)),
                 waxc=P_('EXTRA', 'WAX PAPER', TEAL, 900, 110, 130, YEL), fresh=stamp('TO STAY FRESH', 860, (40, 150, 120, 255), 110, -3), hoped=stamp('OFFICIALS HOPED...', 900, NAVY, 104, 3),
                 prices=stamp('HOLD DOWN PRICES', 900, CHER, 104, -3), tinyc=stamp('TINY!', 600, (120, 80, 200, 255), 150, 3), furious=M.bigneon('SHOPPERS WERE', 'FURIOUS!', 820, YEL, (255, 130, 130, 255)),
                 collapse=stamp('THE BAN COLLAPSED', 940, PRED, 100, -3), gaveup=stamp('QUIETLY GAVE UP', 900, (90, 90, 120, 255), 106, 3), again=M.bigneon('SLICE', 'AGAIN!', 700, YEL, (120, 200, 255, 255)),
                 bestc=P_('BEST THING', 'SINCE SLICED BREAD', COB, 980, 110, 96, YEL))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('kitfl.jpg'), (240, 200, 140), (226, 186, 128)); CE.tiles(T('capfl.jpg'), (110, 70, 80), (98, 62, 72)); M.sandtex(T('nyfl.jpg'), (150, 140, 160), (136, 126, 146)); CE.tiles(T('homefl.jpg'), (170, 130, 160), (156, 118, 148))
    M.sandtex(T('facfl.jpg'), (100, 110, 130), (88, 98, 118)); CE.tiles(T('panfl.jpg'), (160, 210, 190), (146, 196, 176)); CE.tiles(T('grofl.jpg'), (240, 220, 210), (210, 60, 80)); M.sandtex(T('sqfl.jpg'), (220, 160, 140), (206, 146, 126))
    CE.tiles(T('bakfl.jpg'), (220, 170, 110), (206, 156, 98)); B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (230, 190, 130), (216, 176, 118))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(kitchen=kitchen, capitol=capitol, nystreet=nystreet, home=home, factory=factory, pantry=pantry, grocery=grocery, square=square, bakery=bakery)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
