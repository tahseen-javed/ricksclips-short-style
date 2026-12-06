#!/usr/bin/env python3
"""Assets for video 47: Kinder Surprise eggs are illegal in America (the chocolate is fine, the toy is the crime; a 1938 law bans candy with a
non-food object hidden inside; officials say the small parts can choke young children; border agents treat the eggs like contraband; in one
year officers seized more than 60,000; one traveler was warned of a fine of 2,500 dollars per egg; American stores sell Kinder Joy with the toy
sealed separately). World (new palette): deep-teal customs counter with orange siren glow (hook + loop), olive-mahogany 1938 law library,
lilac toy nursery, magenta-orange desert border checkpoint, indigo seizure warehouse, periwinkle airport terminal, lime-teal store aisle.
Accent hot red #ff2e4d. Cast (new): Officer Pip (kepi, spiky hair, navy-teal uniform), Tia the traveler (pink pigtails, red beret, orange coat),
the official (bald, specs, grey moustache). Hero = a glossy foil egg with a face under an ILLEGAL stamp and hazard tape.
usage: make_assets.py <project> <font>"""
import os, math
import numpy as np
from PIL import Image
import assets_base as B
from assets_base import bez
import gimli_assets as G
import catseyes_assets as CE
import mco_assets as M
from b41_assets import *
from pd_assets import eyes as peyes

ROOT = B.ROOT
HOT, ORA, CHOC, FOIL, CAPS, TEAL, LIL, NAVY, BRN, GRN, HAZ, BLK = (255, 46, 77, 255), (255, 140, 40, 255), (110, 60, 40, 255), (250, 250, 252, 255), (255, 214, 40, 255), (20, 150, 150, 255), (190, 160, 240, 255), (40, 70, 110, 255), (130, 84, 50, 255), (80, 180, 90, 255), (255, 216, 30, 255), (34, 32, 44, 255)
LA.NEW.update({
    'pip': dict(sk=2, style='spiky', hair=(40, 30, 30, 255), suit=NAVY, shade=(30, 54, 90, 255), body='official', acc=HAZ, xhat='kepi', hatc=(30, 50, 90, 255)),
    'tia': dict(sk=1, style='flat', hair=(240, 120, 160, 255), suit=ORA, shade=(220, 116, 30, 255), body='furcoat', acc=WT, add=('pigtails',), ribbon=HOT, xhat='beret', hatc=HOT),
    'ott': dict(sk=0, style='bald', hair=(200, 200, 206, 255), suit=(110, 110, 130, 255), shade=(90, 90, 110, 255), body='suit', acc=HOT, tie=HOT, add=('specs', 'stache'), stachec=(200, 200, 206, 255)),
})


def stampon(d, txt, w, col, size, rot, x, y):                # paste a rubber-stamp label (logical x, y = top-left)
    s_ = stamp(txt, w, col, size, rot); d.im.alpha_composite(s_.resize((s_.width * 3, s_.height * 3)), (int(x * 3), int(y * 3)))


def egg(d, cx, cy, s, face='happy'):                         # glossy foil egg: white foil, orange cap, red ribbon, big eyes
    d.ellipse(cx, cy, 300 * s, 380 * s, fill=FOIL, outline=LINE, width=int(14 * s) + 2); d.chord(cx, cy, 300 * s, 380 * s, 25, 155, fill=ORA, outline=LINE, width=int(12 * s) + 2)
    d.stroke(bez((cx - 290 * s, cy + 60 * s), (cx - 100 * s, cy + 140 * s), (cx + 100 * s, cy + 140 * s), (cx + 290 * s, cy + 60 * s)), HOT, int(30 * s) + 2); d.ellipse(cx - 120 * s, cy - 220 * s, 80 * s, 40 * s, fill=(255, 255, 255, 200))
    peyes(d, cx, cy - 60 * s, 1.2 * s, face); d.ellipse(cx - 170 * s, cy + 10 * s, 50 * s, 28 * s, fill=(255, 150, 160, 120)); d.ellipse(cx + 170 * s, cy + 10 * s, 50 * s, 28 * s, fill=(255, 150, 160, 120))


def tape(d, w, y0, y1, k0=0):                                # yellow-black hazard tape band from (0, y0) to (w, y1)
    d.poly([(0, y0), (w, y1), (w, y1 + 90), (0, y0 + 90)], fill=HAZ, outline=LINE, width=8)
    for x in range(k0, w, 160): ya, yb = y0 + (y1 - y0) * x / w, y0 + (y1 - y0) * min(w, x + 70) / w; d.poly([(x, ya), (min(w, x + 70), yb), (min(w, x + 40), yb + 90), (max(0, x - 30), ya + 90)], fill=BLK)


def capsule(d, cx, cy, s):                                   # the toy capsule with a tiny toy car on top
    d.ellipse(cx, cy, 170 * s, 120 * s, fill=CAPS, outline=LINE, width=int(12 * s) + 2); d.stroke([(cx - 168 * s, cy), (cx + 168 * s, cy)], LINE, int(8 * s) + 2)
    d.rrect(cx - 90 * s, cy - 240 * s, cx + 90 * s, cy - 150 * s, 30 * s, fill=HOT, outline=LINE, width=int(10 * s) + 2); [d.dot(cx + a * s, cy - 140 * s, 28 * s, BLK) for a in (-55, 55)]


def hero(face='default'):                                    # HOOK: the egg under an ILLEGAL stamp and hazard tape (open: cracked, the toy capsule pops out; happy: loop)
    d = Draw(1500, 1500)
    if face == 'open':
        d.chord(750, 1000, 300, 380, 0, 180, fill=CHOC, outline=LINE, width=14); d.chord(750, 1000, 300, 60, 180, 360, fill=(80, 40, 30, 255), outline=LINE, width=10); capsule(d, 750, 780, 1.2); fburst(d, 750, 700, 560, CAPS, 14, 14)
        d.chord(1220, 560, 220, 270, 180, 360, fill=FOIL, outline=LINE, width=12); peyes(d, 750, 1130, 0.9, 'happy')
    else:
        tape(d, 1500, 1060, 900); egg(d, 750, 760, 1.15, 'shocked' if face == 'default' else 'happy')
        if face == 'default': stampon(d, 'ILLEGAL', 900, HOT, 190, -10, 300, 880)
    return d.out()


def choco(face='default'):                                   # the chocolate is fine: a happy chocolate half-shell with a green tick and FINE
    d = Draw(1500, 1300); d.chord(750, 700, 460, 480, 0, 180, fill=CHOC, outline=LINE, width=16); d.ellipse(750, 700, 460, 90, fill=(80, 40, 30, 255), outline=LINE, width=12); d.ellipse(540, 900, 90, 40, fill=(255, 255, 255, 80))
    peyes(d, 750, 930, 1.0, 'happy'); d.stroke([(980, 360), (1080, 470), (1300, 180)], GRN, 60); d.stroke([(980, 360), (1080, 470), (1300, 180)], LINE, 12); d.text(500, 330, 'FINE', 200, GRN, font=SFONT, stroke=8, stroke_fill=LINE); return d.out()


def toy(face='default'):                                     # the toy is the crime: a mugshot with a height chart, the toy capsule holding a CRIME board
    d = Draw(1500, 1500); d.rrect(150, 80, 1350, 1400, 30, fill=(200, 210, 230, 255), outline=LINE, width=14); [d.stroke([(150, y), (1350, y)], (120, 130, 160, 255), 6) for y in range(200, 1400, 150)]
    capsule(d, 750, 700, 1.6); peyes(d, 750, 720, 0.9, 'shocked'); d.rrect(400, 940, 1100, 1260, 20, fill=BLK, outline=LINE, width=12); d.text(750, 1100, 'CRIME', 190, HOT, font=SFONT, stroke=4, stroke_fill=WT); return d.out()


def law(face='default'):                                     # a giant 1938 rule book with a brass year plate and a gavel (slam: burst)
    d = Draw(1500, 1400)
    if face == 'slam': fburst(d, 700, 700, 620, CAPS, 16, 18)
    d.rrect(250, 200, 1150, 1260, 40, fill=(120, 30, 40, 255), outline=LINE, width=18); d.rrect(220, 1180, 1180, 1300, 30, fill=(250, 240, 220, 255), outline=LINE, width=14); d.rect(300, 200, 340, 1260, (90, 20, 30, 255))
    d.text(720, 420, 'LAW', 220, CAPS, font=SFONT, stroke=8, stroke_fill=LINE); d.rrect(420, 620, 1020, 900, 30, fill=CAPS, outline=LINE, width=12); d.text(720, 760, '1938', 210, BRN, font=SFONT)
    d.rrect(1080, 980, 1420, 1100, 40, fill=BRN, outline=LINE, width=12); d.stroke([(1250, 1100), (1250, 1380)], (150, 100, 60, 255), 34); return d.out()


def xray(face='default'):                                    # bans candy with a non-food object hidden inside: an X-ray screen showing the toy in the egg (ban: red NO ring)
    d = Draw(1500, 1400); d.rrect(150, 120, 1350, 1160, 50, fill=(60, 66, 84, 255), outline=LINE, width=18); d.rrect(230, 200, 1270, 1080, 30, fill=(20, 60, 90, 255), outline=LINE, width=10)
    d.ellipse(750, 640, 300, 380, outline=(140, 230, 255, 255), width=18); d.ellipse(750, 640, 160, 110, fill=(255, 240, 120, 220)); d.rrect(670, 520, 830, 600, 26, fill=(255, 240, 120, 220)); d.text(750, 1000, 'HIDDEN INSIDE', 80, (140, 230, 255, 255), font=SFONT) if face == 'default' else None
    d.rrect(560, 1160, 940, 1340, 20, fill=(90, 96, 114, 255), outline=LINE, width=12)
    if face == 'ban': d.ellipse(750, 640, 470, 470, outline=HOT, width=50); d.stroke([(420, 310), (1080, 970)], HOT, 50)
    return d.out()


def warn(face='default'):                                    # small parts can choke young children: a big warning triangle over a tray of tiny toy parts (safe, no people)
    d = Draw(1500, 1400); d.poly([(750, 80), (1340, 1020), (160, 1020)], fill=HAZ, outline=LINE, width=22); d.text(750, 600, '!', 480, BLK, font=SFONT)
    d.rrect(200, 1060, 1300, 1340, 40, fill=(250, 250, 255, 255), outline=LINE, width=14); d.text(750, 1140, 'SMALL PARTS', 110, HOT, font=SFONT)
    for k, (x, c) in enumerate(((330, HOT), (520, CAPS), (700, TEAL), (880, ORA), (1060, LIL), (1200, GRN))): d.dot(x, 1260, 34, c); d.ellipse(x, 1260, 34, 34, outline=LINE, width=8)
    return d.out()


def scan(face='default'):                                    # border agents: an X-ray scanner tunnel, an egg on the belt, a siren on top (alarm: siren burst + CONTRABAND)
    d = Draw(1800, 1200); d.rrect(100, 820, 1700, 960, 50, fill=(70, 70, 86, 255), outline=LINE, width=14); [d.dot(180 + k * 130, 890, 30, (120, 124, 140, 255)) for k in range(12)]
    d.rrect(560, 300, 1240, 840, 60, fill=(150, 170, 200, 255), outline=LINE, width=16); d.rrect(640, 520, 1160, 840, 30, fill=(30, 30, 46, 255)); [d.rect(650 + k * 52, 520, 680 + k * 52, 640, (90, 96, 120, 255)) for k in range(10)]
    egg(d, 380, 640, 0.42, 'shocked'); d.rrect(820, 200, 980, 310, 30, fill=(200, 200, 210, 255), outline=LINE, width=10); d.chord(900, 200, 70, 90, 180, 360, fill=HOT if face == 'alarm' else (150, 60, 70, 255), outline=LINE, width=10)
    if face == 'alarm': fburst(d, 900, 150, 300, HOT, 12, 14); stampon(d, 'CONTRABAND', 900, HOT, 120, -6, 450, 940)
    return d.out()


def pile(face='default'):                                    # officers seized more than 60,000: a mountain of eggs spilling from crates
    d = Draw(1800, 1200); r = np.random.RandomState(6)
    for k in range(3): x = 260 + k * 640; d.rrect(x, 760, x + 480, 1120, 20, fill=(200, 150, 90, 255), outline=LINE, width=14); [d.stroke([(x + 20, y), (x + 460, y)], (150, 100, 60, 255), 10) for y in (880, 1000)]
    for i in range(46):
        x, y = 160 + r.randint(0, 1480), 760 - abs(r.normal(0, 1)) * 260; d.ellipse(x, y, 60, 76, fill=FOIL, outline=LINE, width=8); d.chord(x, y, 60, 76, 25, 155, fill=ORA)
    peyes(d, 900, 560, 0.7, 'shocked'); return d.out()


def ticket(face='default'):                                  # a fine of 2,500 dollars per egg: a big ticket on a suitcase (slam: burst)
    d = Draw(1500, 1300)
    if face == 'slam': fburst(d, 750, 560, 600, HOT, 16, 16)
    d.rrect(300, 760, 1200, 1240, 50, fill=(90, 150, 220, 255), outline=LINE, width=16); d.rrect(620, 680, 880, 780, 30, outline=LINE, width=20); [d.rrect(x, 840, x + 60, 1240, 10, fill=(70, 120, 190, 255)) for x in (440, 1000)]
    d.poly([(260, 120), (1240, 160), (1210, 820), (240, 780)], fill=(255, 250, 236, 255), outline=LINE, width=14); d.rect(262, 124, 1236, 250, HOT)
    d.text(745, 186, 'FINE', 100, WT, font=SFONT); d.text(740, 420, '2,500', 220, HOT, font=SFONT, stroke=8, stroke_fill=LINE); d.text(740, 600, 'DOLLARS PER EGG', 90, BLK, font=SFONT); return d.out()


def joy(face='default'):                                     # Kinder Joy: a two-half pod, sweet side and toy side, sealed separately (split: the halves pull apart, sparkles)
    d = Draw(1700, 1300); g = 120 if face == 'split' else 0
    d.chord(850 - g, 650, 460, 380, 90, 270, fill=(250, 246, 236, 255), outline=LINE, width=16); d.chord(850 + g, 650, 460, 380, 270, 450, fill=ORA, outline=LINE, width=16)
    d.ellipse(640 - g, 650, 160, 220, fill=CHOC, outline=LINE, width=10); capsule(d, 1080 + g, 720, 0.8); d.rect(846 - g, 280, 854 - g, 1020, LINE) if not g else None
    d.text(850, 1170, 'KINDER JOY', 150, HOT, font=SFONT, stroke=6, stroke_fill=LINE); peyes(d, 850, 420, 0.8, 'happy')
    if face == 'split': fburst(d, 850, 650, 520, CAPS, 12, 10)
    return d.out()


def shelf(face='default'):                                   # American stores: a candy shelf with rows of colourful treats and a price rail
    d = Draw(1800, 1200); d.rrect(100, 100, 1700, 1140, 30, fill=(230, 236, 240, 255), outline=LINE, width=16); r = np.random.RandomState(2)
    for j, y in enumerate((180, 480, 780)):
        d.rect(120, y + 230, 1680, y + 260, (150, 160, 180, 255))
        for k in range(8): x = 200 + k * 190; c = (HOT, ORA, TEAL, CAPS, LIL, GRN)[(k + j) % 6]; d.rrect(x, y + 40, x + 150, y + 230, 26, fill=c, outline=LINE, width=8); d.ellipse(x + 75, y + 120, 40, 50, fill=(255, 255, 255, 140))
    return d.out()


def secret(face='default'):                                  # the next everyday treat that breaks a secret law: a cupcake behind a SECRET LAW scroll with a padlock
    d = Draw(1500, 1400); d.poly([(470, 760), (1030, 760), (960, 1200), (540, 1200)], fill=LIL, outline=LINE, width=14); [d.stroke([(560 + k * 90, 780), (590 + k * 80, 1190)], (150, 120, 210, 255), 8) for k in range(5)]
    d.ellipse(750, 680, 330, 170, fill=(255, 190, 210, 255), outline=LINE, width=14); d.dot(750, 520, 60, HOT); d.ellipse(750, 520, 60, 60, outline=LINE, width=8); peyes(d, 750, 980, 0.8, 'shocked')
    d.rrect(200, 120, 1300, 400, 40, fill=(250, 240, 210, 255), outline=LINE, width=14); d.text(750, 260, 'SECRET LAW', 150, BRN, font=SFONT, stroke=4, stroke_fill=WT)
    d.rrect(1160, 320, 1340, 480, 24, fill=CAPS, outline=LINE, width=10); d.arc(1250, 320, 60, 80, 180, 360, LINE, 20); return d.out()


def bag(face='default'):                                     # anyone heading abroad: a suitcase with travel stickers and a little plane
    d = Draw(1500, 1300); d.rrect(260, 400, 1240, 1180, 60, fill=HOT, outline=LINE, width=16); d.rrect(600, 300, 900, 420, 40, outline=LINE, width=24); [d.dot(x, 1220, 50, BLK) for x in (380, 1120)]
    [d.dot(x, y, 70, c) for x, y, c in ((450, 600, CAPS), (800, 700, TEAL), (1050, 560, LIL), (600, 950, GRN))]; egg(d, 950, 920, 0.34, 'happy')
    d.poly([(1000, 120), (1400, 200), (1000, 240)], fill=WT, outline=LINE, width=10); d.poly([(1180, 170), (1120, 60), (1240, 180)], fill=WT, outline=LINE, width=8); return d.out()


# ------------------------------------------------------------------ set pictures (no text on them)
def counter(path):                                           # deep-teal customs hall: orange siren glows, rope posts, a departures board shape
    im = M.sky((0, 80, 96), (20, 170, 160), 1.0); d = Draw(W2, H2); d.rrect(800, 120, 1600, 360, 20, fill=(20, 40, 56, 255), outline=LINE, width=10); [d.rect(840, 150 + j * 50, 1560, 180 + j * 50, (255, 180, 60, 255)) for j in range(4)]
    for x in (300, 2100): d.chord(x, 300, 90, 110, 180, 360, fill=ORA); CE.glow  # siren domes
    for x in range(200, 2300, 300): d.stroke([(x, 900), (x, 700)], (200, 180, 120, 255), 12); d.dot(x, 690, 20, (230, 200, 120, 255))
    d.stroke(bez((200, 740), (350, 800), (350, 800), (500, 740)), HOT, 10); fl(d, (16, 110, 120, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 300, 260, (255, 150, 60, 130), 60) for x in (300, 2100)]; im.convert('RGB').save(path)


def library(path):                                           # 1938 law library: olive walls, mahogany shelves of red/green books, green lamps
    im = M.sky((70, 90, 50), (150, 160, 100), 1.0); d = Draw(W2, H2)
    for x in (100, 1500): d.rect(x, 140, x + 800, 900, (110, 56, 40, 255)); [[d.rect(x + 20 + k * 38, 170 + j * 180, x + 50 + k * 38, 300 + j * 180, ((150, 40, 40, 255), (40, 100, 60, 255), (200, 160, 70, 255))[(k + j) % 3]) for k in range(20)] for j in range(4)]
    for x in (1100, 1300): d.chord(x, 500, 80, 50, 180, 360, fill=(40, 140, 80, 255)); d.stroke([(x, 500), (x, 640)], (200, 160, 70, 255), 10)
    fl(d, (90, 70, 50, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 520, 180, (255, 240, 170, 110), 40) for x in (1100, 1300)]; im.convert('RGB').save(path)


def nursery(path):                                           # lilac toy nursery: star wallpaper, a shelf of blocks, a window with clouds
    im = M.sky((170, 140, 230), (236, 220, 255), 1.0); d = Draw(W2, H2); [star(d, x, y, 22, (255, 255, 255, 120)) for x in range(120, W2, 260) for y in (140, 420)]
    d.rrect(900, 160, 1500, 560, 30, fill=(180, 220, 255, 255), outline=WT, width=20); [d.ellipse(x, 400, 90, 40, fill=WT) for x in (1050, 1300)]; d.rect(150, 640, 700, 670, (150, 100, 60, 255))
    [d.rrect(180 + k * 100, 550, 260 + k * 100, 640, 12, fill=(HOT, CAPS, TEAL, ORA, GRN)[k], outline=LINE, width=6) for k in range(5)]; fl(d, (180, 150, 220, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def border(path):                                            # desert border checkpoint at sunset: magenta-orange sky, mesas, a booth and a striped barrier
    im = M.sky((200, 60, 140), (255, 170, 90), 1.0); d = Draw(W2, H2); d.dot(1700, 520, 160, (255, 230, 150, 255)); d.poly([(0, 900), (0, 560), (300, 560), (380, 700), (700, 700), (760, 900)], fill=(160, 70, 70, 255))
    d.poly([(1900, 900), (1950, 600), (2300, 600), (2400, 700), (2400, 900)], fill=(150, 64, 70, 255)); d.rrect(900, 520, 1200, 900, 20, fill=(240, 236, 226, 255)); d.rect(880, 480, 1220, 540, NAVY); d.rect(960, 600, 1140, 720, (170, 220, 240, 255))
    [d.rect(1220 + k * 60, 760, 1280 + k * 60, 790, (HOT, WT)[k % 2]) for k in range(10)]; fl(d, (200, 120, 90, 255)); im.alpha_composite(d.out()); CE.glow(im, 1700, 520, 300, (255, 220, 150, 110), 60); im.convert('RGB').save(path)


def warehouse(path):                                         # indigo seizure warehouse: tall shelving with crates, hanging lamps
    im = M.sky((40, 40, 110), (110, 100, 190), 1.0); d = Draw(W2, H2)
    for x in (100, 900, 1700): d.rect(x, 200, x + 30, 900, (200, 160, 60, 255)); d.rect(x + 570, 200, x + 600, 900, (200, 160, 60, 255)); [d.rect(x, y, x + 600, y + 20, (200, 160, 60, 255)) for y in (380, 600, 820)]; [d.rect(x + 60 + k * 170, y - 140, x + 200 + k * 170, y, (190, 140, 80, 255)) for k in range(3) for y in (380, 600, 820)]
    for x in (500, 1300, 2100): d.stroke([(x, 0), (x, 120)], LINE, 6); d.chord(x, 150, 70, 40, 180, 360, fill=(250, 230, 140, 255))
    fl(d, (60, 60, 130, 255)); im.alpha_composite(d.out()); [CE.glow(im, x, 170, 220, (255, 236, 150, 110), 50) for x in (500, 1300, 2100)]; im.convert('RGB').save(path)


def terminal(path):                                          # periwinkle airport terminal: tall windows, a plane outside, departure screens
    im = M.sky((110, 130, 230), (210, 220, 255), 1.0); d = Draw(W2, H2); [d.rect(x, 120, x + 360, 760, (190, 220, 255, 255)) for x in range(60, W2, 420)]; [d.rect(x + 360, 120, x + 420, 760, (90, 100, 160, 255)) for x in range(60, W2, 420)]
    d.ellipse(1300, 480, 360, 60, fill=WT); d.poly([(1260, 470), (1120, 330), (1200, 330), (1380, 470)], fill=WT); d.poly([(1600, 470), (1660, 360), (1690, 470)], fill=HOT); fl(d, (120, 130, 200, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


def store(path):                                             # lime-teal store aisle: shelves, price strips, hanging aisle sign shapes
    im = M.sky((40, 160, 150), (170, 230, 170), 1.0); d = Draw(W2, H2)
    for x in (100, 1600): d.rect(x, 200, x + 700, 900, (230, 240, 236, 255)); [d.rect(x, y, x + 700, y + 20, (150, 160, 180, 255)) for y in (380, 560, 740)]; [d.rect(x + 30 + k * 85, y - 120, x + 95 + k * 85, y, (HOT, ORA, CAPS, LIL)[(k + y // 10) % 4]) for k in range(8) for y in (380, 560, 740)]
    d.rrect(980, 80, 1420, 220, 20, fill=HAZ, outline=LINE, width=10); fl(d, (90, 170, 140, 255)); im.alpha_composite(d.out()); im.convert('RGB').save(path)


if __name__ == '__main__':
    for sub in ('puppets', 'textures', 'bg', 'props', 'models', 'audio'): os.makedirs(os.path.join(ROOT, sub), exist_ok=True)
    items = build_cast7(('pip', 'tia', 'ott'), faces=('happy', 'shocked'))
    FACE, SIDE, PLATE, RIM, INK = (255, 255, 255, 255), (170, 20, 40, 255), (16, 60, 70, 255), HOT, HOT
    L1, L2, L3 = ['BANNED IN', 'AMERICA?!'], ['CHOCOLATE: FINE', 'TOY: CRIME!'], ['WHY THE TOY?!', 'WAIT FOR IT']
    pr = lambda L, k: press(L, k, INK, FACE, SIDE, PLATE, RIM)
    stop = {'default': pr(L1, 2), 'a1': pr(L1, 1)}
    for k in range(3): stop['b%d' % k] = pr(L2, k); stop['c%d' % k] = pr(L3, k)
    multi = dict(stop=stop, hero={k: hero(k) for k in ('default', 'open', 'happy')}, choco={'default': choco()}, toy={'default': toy()}, law={'default': law(), 'slam': law('slam')}, xray={'default': xray(), 'ban': xray('ban')},
                 warn={'default': warn()}, scan={'default': scan(), 'alarm': scan('alarm')}, pile={'default': pile()}, ticket={'default': ticket(), 'slam': ticket('slam')}, joy={'default': joy(), 'split': joy('split')},
                 shelf={'default': shelf()}, secret={'default': secret()}, bag={'default': bag()})
    for nm, faces in multi.items(): G.build_card(nm, faces); items += [(nm + ' ' + k, im) for k, im in faces.items() if not (nm == 'stop' and k not in ('default', 'b1', 'b2', 'c2'))]
    cards = dict(y1938=P_('A LAW FROM', '1938', (120, 30, 40, 255), 760, 100, 150, YEL), offc=stamp('OFFICIALS SAY', 800, (110, 110, 130, 255), 110, -3), agentc=stamp('BORDER AGENTS', 820, NAVY, 110, 3),
                 yearc=stamp('IN ONE YEAR', 760, (90, 80, 170, 255), 120, -3), travc=stamp('ONE TRAVELER', 800, ORA, 110, -3), storec=stamp('AMERICAN STORES', 860, TEAL, 100, 3), abroadc=stamp('HEADING ABROAD', 840, HOT, 100, -3))
    cards_out(ROOT, cards, multi, items)
    T = lambda n: os.path.join(ROOT, 'textures', n)
    CE.tiles(T('ctrfl.jpg'), (20, 120, 130), (16, 106, 116)); B.tex_wood(T('libfl.jpg')); CE.tiles(T('nurfl.jpg'), (200, 170, 240), (186, 156, 226)); M.sandtex(T('borderfl.jpg'), (210, 130, 90), (196, 118, 80))
    CE.tiles(T('whfl.jpg'), (70, 70, 140), (60, 60, 126)); CE.tiles(T('termfl.jpg'), (150, 160, 220), (136, 146, 206)); CE.tiles(T('storefl.jpg'), (120, 190, 160), (106, 176, 146))
    B.tex_wood(T('wood.jpg')); CE.tiles(T('pave.jpg'), (200, 190, 180), (186, 176, 166)); G.sky(os.path.join(ROOT, 'bg', 'sky.jpg')); Pp = lambda n: os.path.join(ROOT, 'props', n)
    SETS = dict(counter=counter, library=library, nursery=nursery, border=border, warehouse=warehouse, terminal=terminal, store=store)
    for n, f in SETS.items(): f(Pp(n + '.png')); items.append((n, Image.open(Pp(n + '.png'))))
    B.sheet(items, os.path.join(ROOT, 'assets_preview.jpg'))
    print('assets written to', ROOT, '-', len(items), 'items')
