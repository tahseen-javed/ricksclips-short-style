#!/usr/bin/env python3
"""Assets for video 38: cotton candy began as a dentist's invention (dentist William Morrison + candy maker John Wharton, 1897 electric
machine spinning sugar into fluff; at the World's Fair in Saint Louis sold as Fairy Floss, 68,655 boxes; decades later another dentist
gave it the name cotton candy; dentists built the sweet that keeps dentists busy).
Candy-floss pastel-neon world (new palette): pink-to-baby-blue cloudland (hook + loop), mint 1897 dental office, pink-white striped candy
shop, violet electric lab, rose-gold sugar macro world, baby-blue tooth clinic, navy-gold World's Fair night, lemon-mint fairground day,
peach-turquoise 1920s deco office. Accent hot pink #ff4fc3. Star: the cotton-candy cone with a face.
Cute cast (new): Dr. William Morrison (shiny head mirror, white tunic with a tooth badge, grey part, round glasses, mustache), John Wharton
(straw boater with pink ribbon, candy-stripe vest + blue bow tie, ginger curls), the 1920s dentist (black quiff, teal tunic, glasses).
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from v37_assets import *
from assets_base import bez

ROOT = B.ROOT
HOT, PNK, BABY, MINT, VIO, ROSE, NAVY, GOLD, LEM, PEACH, TURQ, CRM = (255, 79, 195, 255), (255, 160, 210, 255), (150, 210, 255, 255), (120, 220, 190, 255), (130, 80, 210, 255), (240, 160, 150, 255), (30, 40, 90, 255), (240, 190, 70, 255), (250, 240, 140, 255), (255, 190, 150, 255), (40, 190, 190, 255), (255, 248, 236, 255)
LA.NEW.update({
    'morrison': dict(sk=0, style='part', hair=(180, 180, 190, 255), suit=(250, 250, 250, 255), shade=(220, 224, 232, 255), body='dentist', acc=HOT, xhat='headmirror', glasses=1, stache=(170, 170, 180, 255)),
    'wharton': dict(sk=1, style='curly', hair=(220, 110, 50, 255), suit=(255, 120, 190, 255), shade=(220, 90, 160, 255), body='candy', acc=HOT, bow=(60, 160, 230, 255), xhat='boater', hatc=HOT, freckles=1),
    'dent2': dict(sk=2, style='quiff', hair=(30, 26, 30, 255), suit=(40, 190, 190, 255), shade=(30, 160, 160, 255), body='dentist', acc=(255, 200, 60, 255), glasses=1),
})


def puff(d, cx, cy, rx, ry, cols, seed=1):                   # a fluffy cotton-candy cloud of overlapping dots with swirl threads
    r = np.random.RandomState(seed)
    for k in range(60):
        a, rr = r.uniform(0, 6.28), r.uniform(0, 1) ** 0.6; x, y = cx + rx * rr * math.cos(a), cy + ry * rr * math.sin(a); d.dot(x, y, r.uniform(0.22, 0.34) * min(rx, ry), cols[k % len(cols)])
    for k in range(5): d.arc(cx + r.randint(-int(rx * 0.5), int(rx * 0.5)), cy + r.randint(-int(ry * 0.5), int(ry * 0.5)), rx * 0.3, ry * 0.2, 200, 340, (255, 255, 255, 200), 8)


def floss(face='happy'):                                     # the star: a cotton-candy cone with a face (mirror: wearing a dentist's head mirror)
    d = Draw(1100, 1400); d.poly([(400, 760), (700, 760), (560, 1360)], fill=WT, outline=LINE, width=12); [d.stroke([(420 + k * 70, 760), (550 + k * 6, 1340)], HOT, 14) for k in range(5)]
    d.ellipse(550, 500, 430, 380, fill=PNK, outline=LINE, width=14); puff(d, 550, 500, 380, 330, [PNK, (255, 190, 225, 255), (255, 130, 200, 255), (255, 220, 240, 255)])
    eyes5(d, 550, 560, 0.8, {'mirror': 'shocked', 'quiz': 'shocked'}.get(face, face))
    if face == 'mirror':
        d.stroke([(200, 330), (550, 240), (900, 330)], (70, 70, 84, 255), 26); d.dot(550, 230, 110, (226, 236, 246, 255)); d.ellipse(550, 230, 110, 110, outline=LINE, width=14); d.dot(550, 230, 30, (60, 60, 70, 255)); d.ellipse(510, 190, 34, 18, fill=(255, 255, 255, 230))
    if face == 'quiz': d.text(930, 160, '?', 260, HOT, stroke=8, stroke_fill=LINE)
    if face == 'wink': [d.text(x, y, '*', 120, (255, 240, 120, 255), stroke=5, stroke_fill=LINE) for x, y in ((120, 160), (980, 200), (100, 760))]
    return d.out()


def tooth(face='sad'):                                       # a cute molar (sad: with a cavity spot and a bandage)
    d = Draw(1100, 1200); pts = [(220, 300), (330, 160), (550, 220), (770, 160), (880, 300), (860, 700), (780, 1120), (660, 1120), (590, 860), (510, 860), (440, 1120), (320, 1120), (240, 700)]
    d.poly(pts, fill=WT, outline=LINE, width=16); d.ellipse(420, 330, 90, 40, fill=(220, 240, 255, 255)); eyes5(d, 550, 560, 0.75, face if face != 'busy' else 'sad')
    if face in ('sad', 'busy'): d.dot(760, 420, 40, (140, 110, 90, 255)); d.rrect(240, 720, 420, 790, 20, fill=(255, 200, 170, 255), outline=LINE, width=8)
    if face == 'happy': [d.text(x, y, '*', 120, BABY, stroke=5, stroke_fill=LINE) for x, y in ((140, 200), (960, 220))]
    return d.out()


def machine(face='default'):                                 # the 1897 electric machine: spinning bowl, motor, crank, bolts (spin: fluff rising)
    d = Draw(1300, 1300); d.rrect(420, 900, 880, 1260, 40, fill=VIO, outline=LINE, width=14); d.rrect(470, 960, 830, 1060, 20, fill=GOLD, outline=LINE, width=10); d.text(650, 1010, 'ELECTRIC', 64, LINE)
    d.dot(650, 1160, 46, (220, 220, 230, 255)); d.ellipse(650, 1160, 46, 46, outline=LINE, width=8); d.stroke([(650, 1160), (680, 1130)], LINE, 8)
    d.chord(650, 760, 420, 170, 0, 180, fill=(200, 210, 230, 255), outline=LINE, width=14); d.ellipse(650, 760, 420, 60, fill=(160, 170, 200, 255), outline=LINE, width=12); d.rect(610, 780, 690, 900, (150, 150, 170, 255))
    for x, y in ((130, 520), (1170, 480)): d.poly([(x, y - 140), (x - 50, y), (x + 4, y - 6), (x - 30, y + 140), (x + 60, y - 30), (x + 6, y - 24)], fill=(255, 240, 80, 255), outline=LINE, width=8)
    if face == 'spin': puff(d, 650, 520, 360, 240, [PNK, (255, 200, 230, 255), (255, 140, 200, 255)], 3); [d.arc(650, 700, 300 - k * 60, 40, 180, 360, (255, 255, 255, 220), 8) for k in range(4)]
    eyes(d, 650, 1100 if face != 'spin' else 1100, 0.4, 'happy'); return d.out()


def sugar():                                                 # macro: sugar crystals spun into silky threads
    d = Draw(1500, 1000); r = np.random.RandomState(5)
    for k in range(9): x, y = 120 + (k % 3) * 120 + r.randint(-20, 20), 520 + (k // 3) * 120; d.rrect(x, y, x + 100, y + 100, 16, fill=(255, 255, 255, 255), outline=LINE, width=8); d.poly([(x + 14, y + 14), (x + 60, y + 14), (x + 14, y + 60)], fill=(220, 240, 255, 255))
    for k in range(14): d.stroke(bez((480, 640 + k * 6), (800, 300 + k * 20), (1000, 900 - k * 30), (1460, 420 + k * 24)), (PNK, (255, 220, 240, 255), (255, 140, 200, 255))[k % 3], 10)
    eyes(d, 230, 590, 0.35, 'shocked'); return d.out()


def booth(face='default'):                                   # World's Fair booth: striped awning, cones on the counter, a sign (xname: COTTON CANDY crossed out)
    d = Draw(1400, 1500); d.rect(200, 560, 1200, 1460, (250, 236, 220, 255)); d.rrect(200, 560, 1200, 1460, 4, outline=LINE, width=14)
    for k in range(6): d.poly([(170 + k * 180, 480), (350 + k * 180, 480), (330 + k * 180, 640), (190 + k * 180, 640)], fill=(HOT if k % 2 else WT), outline=LINE, width=8)
    d.rrect(120, 100, 1280, 440, 40, fill=NAVY, outline=GOLD, width=18); [d.dot(150 + k * 110, 100, 18, (255, 240, 150, 255)) for k in range(11)]
    txt = {'default': ('FAIRY', 'FLOSS'), 'xname': ('COTTON', 'CANDY'), 'cotton': ('COTTON', 'CANDY')}[face]
    d.text(700, 210, txt[0], 120, (255, 200, 240, 255), stroke=6, stroke_fill=LINE); d.text(700, 340, txt[1], 120, (255, 200, 240, 255) if face != 'cotton' else BABY, stroke=6, stroke_fill=LINE)
    if face == 'xname': d.stroke([(180, 140), (1220, 400)], (230, 40, 60, 255), 34); d.stroke([(1220, 140), (180, 400)], (230, 40, 60, 255), 34)
    if face == 'cotton': [d.text(x, y, '*', 120, (255, 240, 120, 255), stroke=5, stroke_fill=LINE) for x, y in ((80, 80), (1320, 120), (60, 470))]
    d.rect(200, 1000, 1200, 1060, (200, 140, 90, 255)); [d.poly([(330 + k * 180, 860), (390 + k * 180, 860), (360 + k * 180, 1000)], fill=WT, outline=LINE, width=6) for k in range(5)]
    [d.dot(360 + k * 180, 800, 70, (PNK, BABY)[k % 2]) for k in range(5)]; eyes(d, 700, 1240, 0.5, 'happy'); return d.out()


def rush():                                                  # 68,655 boxes: a mountain of little floss boxes + a crowd of happy fans with cones
    d = Draw(1800, 1200); r = np.random.RandomState(7)
    for row in range(6):
        for k in range(7 - row): x, y = 180 + row * 50 + k * 100, 1000 - row * 90; d.rrect(x, y, x + 92, y + 84, 10, fill=(PNK, BABY, LEM)[(k + row) % 3], outline=LINE, width=6); d.dot(x + 46, y + 40, 14, WT)
    for k in range(10):
        x, y = 1000 + (k % 5) * 160, 620 + (k // 5) * 260; col = (HOT, TURQ, VIO, GOLD, BABY)[k % 5]
        d.rrect(x - 50, y + 34, x + 50, y + 190, 34, fill=col, outline=LINE, width=8); d.dot(x, y, 62, (255, 222, 196, 255)); d.ellipse(x, y, 62, 62, outline=LINE, width=8)
        d.arc(x - 20, y + 4, 12, 10, 200, 340, LINE, 6); d.arc(x + 20, y + 4, 12, 10, 200, 340, LINE, 6); d.chord(x, y + 26, 18, 16, 0, 180, fill=(200, 60, 80, 255)); d.chord(x, y - 22, 62, 42, 180, 360, fill=((60, 40, 30, 255), (220, 140, 60, 255), (30, 30, 40, 255))[k % 3])
        d.stroke([(x + 60, y + 90), (x + 80, y - 40)], WT, 10); d.dot(x + 84, y - 80, 52, (PNK, BABY)[k % 2])
    return d.out()


def marquee(face='blank'):                                   # 1920s deco marquee: the name lights up COTTON CANDY
    d = Draw(1400, 800); d.rrect(60, 60, 1340, 740, 60, fill=(250, 190, 150, 255), outline=LINE, width=16); d.rrect(120, 120, 1280, 680, 40, fill=(40, 60, 70, 255), outline=TURQ, width=14)
    [d.dot(90 + k * 82, 90, 16, (255, 240, 150, 255)) for k in range(16)]; [d.dot(90 + k * 82, 710, 16, (255, 240, 150, 255)) for k in range(16)]
    if face == 'cotton': d.text(700, 300, 'COTTON', 170, PNK, stroke=8, stroke_fill=LINE); d.text(700, 500, 'CANDY', 170, BABY, stroke=8, stroke_fill=LINE)
    else: d.text(700, 400, '? ? ?', 200, (120, 140, 150, 255), stroke=6, stroke_fill=LINE)
    return d.out()


def queue():                                                 # dentists kept busy: a line of bandaged little teeth waiting by the chair
    d = Draw(1800, 1000); d.rrect(1300, 520, 1700, 640, 40, fill=TURQ, outline=LINE, width=12); d.rrect(1560, 280, 1680, 640, 40, fill=TURQ, outline=LINE, width=12); d.rect(1480, 640, 1520, 940, (150, 150, 170, 255)); d.rrect(1380, 920, 1620, 970, 20, fill=(150, 150, 170, 255))
    for k in range(5):
        x = 160 + k * 230; p = [(x - 80, 560), (x - 50, 500), (x, 520), (x + 50, 500), (x + 80, 560), (x + 76, 760), (x + 50, 900), (x + 16, 900), (x, 820), (x - 16, 900), (x - 50, 900), (x - 76, 760)]
        d.poly(p, fill=WT, outline=LINE, width=8); d.dot(x - 22, 640, 9, LINE); d.dot(x + 22, 640, 9, LINE); d.arc(x, 700, 18, 12, 200, 340, LINE, 6); d.rrect(x - 70, 560, x - 10, 590, 10, fill=(255, 200, 170, 255))
    return d.out()


def phone():                                                 # send this to your dentist: phone with a paper plane + tooth bubble
    d = Draw(1000, 1300); d.rrect(220, 80, 780, 1220, 90, fill=(40, 40, 60, 255), outline=LINE, width=16); d.rrect(260, 160, 740, 1100, 40, fill=(255, 240, 248, 255))
    d.rrect(300, 220, 700, 520, 40, fill=BABY, outline=LINE, width=8); pts = [(500, 260), (540, 240), (600, 260), (600, 380), (570, 480), (540, 480), (520, 420), (480, 420), (460, 480), (430, 480), (400, 380), (400, 260), (460, 240)]; d.poly(pts, fill=WT, outline=LINE, width=6)
    d.poly([(330, 760), (680, 620), (560, 960), (500, 820)], fill=HOT, outline=LINE, width=10); d.stroke([(500, 820), (680, 620)], LINE, 6); eyes(d, 500, 1040, 0.35, 'happy'); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def cloudland(path):                                         # pink-to-baby-blue sky, puffy candy clouds, sparkles, carnival tents far away
    im = M.sky((150, 200, 255), (255, 180, 220), 1.0); d = Draw(W2, H2)
    for x, y, s_ in ((300, 240, 1.0), (1000, 160, 0.8), (1700, 260, 1.1), (2200, 140, 0.7), (650, 520, 0.7), (1950, 560, 0.8)): puff(d, x, y, 220 * s_, 110 * s_, [(255, 220, 240, 255), (255, 250, 255, 255), (220, 236, 255, 255)], int(x))
    for x in (500, 1300, 2000): d.poly([(x - 160, 940), (x, 700), (x + 160, 940)], fill=(255, 140, 200, 255)); d.poly([(x - 60, 940), (x, 700), (x + 60, 940)], fill=WT)
    r = np.random.RandomState(9); [d.text(r.randint(0, W2), r.randint(40, 600), '*', 60, (255, 255, 255, 220)) for _ in range(18)]
    fl(d, (240, 170, 210, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def office97(path):                                          # mint 1897 dental office: wainscot, framed tooth charts, window, brass lamp
    im = M.sky((120, 220, 190), (210, 250, 235), 1.0); d = Draw(W2, H2); d.rect(0, 640, W2, 940, (90, 170, 150, 255)); [d.rrect(x, 680, x + 260, 900, 10, outline=(70, 140, 124, 255), width=8) for x in range(40, W2, 300)]
    for x in (300, 700): d.rrect(x, 200, x + 260, 520, 10, fill=CRM, outline=(160, 110, 60, 255), width=14); d.poly([(x + 80, 260), (x + 180, 260), (x + 200, 440), (x + 130, 400), (x + 60, 440)], fill=WT, outline=LINE, width=5)
    d.rrect(1500, 140, 2000, 560, 20, fill=(200, 240, 255, 255), outline=WT, width=22); d.stroke([(1750, 140), (1750, 560)], WT, 14); d.stroke([(2200, 0), (2200, 300)], (160, 120, 50, 255), 8); d.chord(2200, 330, 90, 60, 180, 360, fill=GOLD)
    fl(d, (150, 120, 100, 255)); im.alpha_composite(d.out()); CE.glow(im, 2200, 360, 200, (255, 240, 180, 90), 50); im.convert('RGB').save(path)


def candyshop(path):                                         # pink-white striped candy shop: shelves of glass jars with candies, counter
    im = M.sky((255, 200, 225), (255, 236, 244), 1.0); d = Draw(W2, H2); [d.rect(x, 0, x + 60, 940, (255, 170, 210, 255)) for x in range(0, W2, 120)]
    for y in (320, 600):
        d.rect(100, y, 2300, y + 20, (200, 140, 100, 255))
        for k in range(14): x = 160 + k * 155; d.rrect(x, y - 170, x + 110, y, 30, fill=(255, 255, 255, 150), outline=LINE, width=5); r = np.random.RandomState(k + y); [d.dot(x + r.randint(20, 90), y - r.randint(20, 120), 16, (HOT, BABY, LEM, MINT, VIO)[j % 5]) for j in range(7)]
    d.rect(0, 800, W2, 940, (230, 120, 170, 255)); fl(d, (220, 150, 180, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def lab(path):                                               # violet electric workshop: tesla coils with bolts, copper pipes, gears
    im = M.sky((70, 40, 140), (160, 100, 220), 1.0); d = Draw(W2, H2)
    for x in (300, 2100):
        d.rrect(x - 50, 400, x + 50, 940, 20, fill=(200, 130, 70, 255), outline=LINE, width=8); d.dot(x, 380, 90, (220, 220, 235, 255)); d.ellipse(x, 380, 90, 90, outline=LINE, width=8)
        for a in (-0.8, -0.2, 0.5): d.stroke([(x, 380), (x + 120 * math.cos(a - 1.57) + 40, 380 + 120 * math.sin(a - 1.57)), (x + 220 * math.cos(a - 1.57), 380 + 220 * math.sin(a - 1.57))], (200, 240, 255, 255), 8)
    for y in (140, 200): d.stroke([(500, y), (1900, y)], (200, 130, 70, 255), 24)
    for x, y, r_ in ((900, 450, 120), (1500, 380, 90)): d.dot(x, y, r_, (110, 70, 170, 255)); [d.rect(x + r_ * math.cos(a) - 20, y + r_ * math.sin(a) - 20, x + r_ * math.cos(a) + 20, y + r_ * math.sin(a) + 20, (110, 70, 170, 255)) for a in np.linspace(0, 6.28, 9)]
    fl(d, (90, 70, 120, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 380, 240, (200, 230, 255, 110), 50) for x in (300, 2100)]; im.convert('RGB').save(path)


def sugarworld(path):                                        # rose-gold macro world: giant swirling threads, bokeh sparkles
    im = M.sky((240, 150, 150), (255, 220, 190), 1.0); d = Draw(W2, H2)
    for k in range(10): d.stroke(bez((0, 200 + k * 60), (700, -100 + k * 90), (1500, 900 - k * 60), (W2, 300 + k * 50)), ((255, 230, 240, 160), (255, 200, 220, 160), (255, 250, 230, 160))[k % 3], 16)
    r = np.random.RandomState(3); [d.dot(r.randint(0, W2), r.randint(0, 900), r.randint(20, 60), (255, 255, 255, 70)) for _ in range(30)]
    fl(d, (220, 150, 140, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def clinic(path):                                            # baby-blue tooth clinic: tiles, giant toothbrush on the wall, round mirror
    im = M.sky((150, 210, 255), (230, 245, 255), 1.0); d = Draw(W2, H2)
    for x in range(0, W2, 80):
        for y in range(0, 940, 80): d.rrect(x + 4, y + 4, x + 76, y + 76, 10, outline=(200, 230, 255, 255), width=4)
    d.rrect(300, 300, 1100, 380, 40, fill=(255, 140, 200, 255), outline=LINE, width=10); [d.rect(x, 230, x + 26, 300, WT) for x in range(320, 560, 40)]
    d.dot(1800, 400, 220, (220, 240, 255, 255)); d.ellipse(1800, 400, 220, 220, outline=(200, 160, 80, 255), width=26); d.ellipse(1740, 330, 70, 30, fill=(255, 255, 255, 200))
    fl(d, (170, 200, 230, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def fairnight(path):                                         # navy-gold 1904 World's Fair night: ivory palace with domes, string lights, ferris wheel, fireworks
    im = M.sky((20, 30, 80), (80, 70, 150), 1.0); d = Draw(W2, H2); M.stars(d, 40, 400, 5)
    d.rect(700, 480, 1700, 900, (250, 240, 220, 255)); [d.chord(x, 480, 120, 160, 180, 360, fill=(250, 240, 220, 255)) for x in (850, 1200, 1550)]; d.chord(1200, 480, 200, 300, 180, 360, fill=(255, 246, 226, 255))
    [d.rrect(x, 560, x + 50, 760, 25, fill=(255, 220, 140, 255)) for x in range(760, 1660, 90)]
    d.ellipse(300, 520, 240, 240, outline=(255, 220, 140, 255), width=10); [d.stroke([(300, 520), (300 + 240 * math.cos(a), 520 + 240 * math.sin(a))], (255, 220, 140, 255), 4) for a in np.linspace(0, 6.28, 12, endpoint=False)]
    for x, y, c in ((2000, 200, HOT), (1700, 120, BABY), (2250, 360, GOLD)): [d.stroke([(x, y), (x + 120 * math.cos(a), y + 120 * math.sin(a))], c, 8) for a in np.linspace(0, 6.28, 12, endpoint=False)]
    d.stroke([(0, 300), (700, 420)], LINE, 3); [d.dot(x, 300 + x * 0.17, 12, (255, 240, 150, 255)) for x in range(20, 700, 60)]
    fl(d, (60, 60, 110, 255)); im.alpha_composite(d.out()); CE.glow(im, 1200, 600, 500, (255, 230, 160, 80), 60); im.convert('RGB').save(path)


def fairday(path):                                           # lemon-mint fairground day: striped tents, pennant flags, ferris wheel
    im = M.sky((140, 220, 200), (250, 245, 170), 1.0); d = Draw(W2, H2)
    for x, c in ((200, HOT), (900, VIO), (1700, TURQ)):
        d.rect(x, 620, x + 420, 940, WT); [d.rect(x + k * 84, 620, x + k * 84 + 42, 940, c) for k in range(5)]; d.poly([(x - 30, 630), (x + 210, 420), (x + 450, 630)], fill=c, outline=LINE, width=8)
    d.ellipse(1400, 400, 260, 260, outline=WT, width=12); [d.stroke([(1400, 400), (1400 + 260 * math.cos(a), 400 + 260 * math.sin(a))], WT, 5) for a in np.linspace(0, 6.28, 12, endpoint=False)]
    d.stroke([(0, 140), (W2, 200)], LINE, 4); [d.poly([(x, 140 + x * 0.025), (x + 50, 141 + x * 0.025), (x + 25, 210 + x * 0.025)], fill=(HOT, BABY, LEM, MINT)[(x // 80) % 4]) for x in range(0, W2, 80)]
    fl(d, (190, 210, 150, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def deco(path):                                              # peach-turquoise 1920s deco office: sunburst panels, arched windows
    im = M.sky((255, 190, 150), (255, 230, 200), 1.0); d = Draw(W2, H2)
    for x in (400, 2000): [d.stroke([(x, 900), (x + 520 * math.cos(a), 900 - 520 * math.sin(a))], TURQ, 10) for a in np.linspace(0.2, 2.94, 11)]
    for x in (900, 1300): d.rrect(x, 180, x + 260, 700, 130, fill=(200, 240, 240, 255), outline=TURQ, width=16)
    d.rect(0, 120, W2, 150, GOLD); fl(d, (200, 150, 120, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast6(('morrison', 'wharton', 'dent2'), faces=('happy', 'shocked'))
    tw = lambda lines, n, cur=False, ex=None: stopper_units(lines, n, face=(255, 140, 220, 255), side=(160, 30, 120, 255), plate=(40, 40, 90, 255), rim=(120, 210, 255, 255), unit='char', cursor=cur, extra=ex)
    L1 = ['A DENTIST', 'INVENTED IT?!']
    stop = {'k1': tw(L1, 5, True), 'k2': tw(L1, 11, True), 'k3': tw(L1, 17, True), 'k4': tw(L1, 22, True), 'default': tw(L1, 22, ex=burst((255, 230, 90, 255))),
            'esc': tw(['DENTIST-MADE', 'IN 1897?!'], 30, ex=burst((120, 210, 255, 255))), 'wait': tw(['WHAT WAS IT', 'CALLED?! WAIT...'], 40)}
    multi = dict(stop=stop, floss={'default': floss(), 'mirror': floss('mirror'), 'quiz': floss('quiz'), 'wink': floss('wink')}, tooth={'default': tooth('sad'), 'happy': tooth('happy'), 'shocked': tooth('shocked')},
                 machine={'default': machine(), 'spin': machine('spin')}, sugar={'default': sugar()}, booth={'default': booth(), 'xname': booth('xname'), 'cotton': booth('cotton')}, rush={'default': rush()},
                 marq={'default': marquee(), 'cotton': marquee('cotton')}, queue={'default': queue()}, phone={'default': phone()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items()]
    cards = dict(y1897=M.cal('ELECTRIC', '1897', VIO), fluffc=stamp('SUGAR INTO FLUFF!', 900, HOT, 104, -3), idea=M.bigneon("A DENTIST'S", 'IDEA!', 760, YEL, (255, 150, 220, 255)),
                 stl=P_("WORLD'S FAIR", 'SAINT LOUIS', NAVY, 900, 110, 120, YEL), nobody=stamp('NOBODY CALLED IT THAT', 960, (230, 40, 90, 255), 96, 3),
                 decades=stamp('DECADES LATER...', 820, TURQ, 110, -3), busyc=M.bigneon('KEEPS DENTISTS', 'BUSY!', 820, YEL, (120, 220, 255, 255)), sendc=P_('SEND THIS TO', 'YOUR DENTIST', HOT, 900, 110, 120, YEL))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    M.sandtex(T('cloudfl.jpg'), (250, 200, 230), (236, 186, 216)); CE.tiles(T('mintfl.jpg'), (150, 120, 100), (136, 108, 90)); CE.tiles(T('shopfl.jpg'), (255, 236, 244), (230, 120, 170)); M.sandtex(T('labfl.jpg'), (110, 90, 150), (98, 80, 136))
    M.sandtex(T('rosefl.jpg'), (236, 170, 160), (222, 156, 146)); CE.tiles(T('clinfl.jpg'), (210, 235, 255), (190, 220, 245)); M.sandtex(T('fairfl.jpg'), (90, 90, 140), (80, 80, 126)); M.sandtex(T('dayfl.jpg'), (200, 220, 160), (186, 206, 146))
    CE.tiles(T('decofl.jpg'), (230, 180, 150), (40, 160, 160)); B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (240, 190, 220), (226, 176, 206))
    G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(cloudland=cloudland, office97=office97, candyshop=candyshop, lab=lab, sugarworld=sugarworld, clinic=clinic, fairnight=fairnight, fairday=fairday, deco=deco)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
